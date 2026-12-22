"""B-roll S70 personal: potong ikut beat 98 BPM + stabilize + logo/teks 3D di belakang kereta.
Guna: edit.py f0 f1 out.mp4   |   edit.py still out.jpg t1 t2 ..."""
import cv2,sys,json,math,os,subprocess,numpy as np
from collections import OrderedDict
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30; BEAT=60/98; DUR=30.7; N=int(DUR*FPS)
v=lambda b:(b+17)*BEAT                      # beat -> saat video (drop = b0)
C=lambda x,a=0.,b=1.:min(b,max(a,x))
outC=lambda x:1-(1-C(x))**3
outQ=lambda x:1-(1-C(x))**5
sm=lambda x:C(x)**2*(3-2*C(x))
def back(x,c=1.4): x=C(x); return 1+(c+1)*(x-1)**3+c*(x-1)**2
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# ---------- matriks
def mul(*m):
    r=np.eye(3)
    for a in m: r=r@np.vstack([a,[0,0,1]])
    return r[:2]
def inv(a): return cv2.invertAffineTransform(np.float64(a))
def aff(sc=1,rot=0,dx=0,dy=0,c=(W/2,H/2)):
    co,si=math.cos(rot)*sc,math.sin(rot)*sc; return np.float64([[co,-si,c[0]-co*c[0]+si*c[1]+dx],[si,co,c[1]-si*c[0]-co*c[1]+dy]])
R0=np.float64([[W/1296,0,0],[0,W/1296,0]])  # sdr -> output
def warp(im,M,bm=cv2.BORDER_REFLECT_101,size=(W,H)):
    k=math.hypot(M[0,0],M[1,0]); return cv2.warpAffine(im,M,size,flags=cv2.INTER_AREA if k<.5 else cv2.INTER_LINEAR,borderMode=bm)
# ---------- sumber
caps={}; cache=OrderedDict()
def src(n,k):
    c=caps.setdefault(n,cv2.VideoCapture(f'sdr/{n}.mp4')); k=int(C(round(k),0,int(c.get(7))-1))
    if (n,k) in cache: return cache[(n,k)]
    pos=int(c.get(1))
    if not(pos<=k<pos+30): c.set(1,k)
    else:
        for _ in range(k-pos): c.grab()
    ok,f=c.read()
    if not ok: return src(n,k-1)
    cache[(n,k)]=f
    if len(cache)>16: cache.popitem(last=False)
    return f
TR={}
def trk(name):
    if name not in TR:
        d=json.load(open(f'trk/{name}.json')); ks=sorted(map(int,d['M'])); TR[name]=(ks[0],ks[-1],np.float64([d['M'][str(k)] for k in ks]))
    return TR[name]
def T(name,k): a,b,m=trk(name); return m[int(C(round(k),a,b))-a]
ST={}
def stab(name,k,sig=26,mx=46):
    """pembetulan supaya gerakan kamera licin (frame k -> frame stabil)"""
    if name not in ST:
        a,b,m=trk(name); c=np.float64([648,1152,1]); p=np.stack([m[:,0]@c,m[:,1]@c,np.log(np.hypot(m[:,0,0],m[:,1,0])),np.arctan2(m[:,1,0],m[:,0,0])],1)
        w=int(sig*3); q=np.pad(p,((w,w),(0,0)),mode='reflect',reflect_type='odd'); g=np.exp(-.5*(np.arange(-w,w+1)/sig)**2); g/=g.sum()
        s=np.stack([np.convolve(q[:,i],g,'valid') for i in range(4)],1); d=s-p; d[:,:2]=mx*np.tanh(d[:,:2]/mx); ST[name]=(a,b,p,d)
    a,b,p,d=ST[name]; i=int(C(round(k),a,b))-a; dx,dy,ds,dr=d[i]; cx,cy=p[i,0],p[i,1]
    return aff(math.exp(ds),dr,dx,dy,(cx,cy))
# ---------- mask kereta (kunci setiap 12 bingkai, disambung guna tracking)
MK={}
def mask(n,k,track):
    if n not in MK: MK[n]=sorted(int(f[:-4]) for f in os.listdir(f'msk/{n}'))
    ks=MK[n]; lo=max([q for q in ks if q<=k],default=ks[0]); hi=min([q for q in ks if q>=k],default=ks[-1]); o=None
    for q,w in ((lo,(hi-k)/(hi-lo) if hi>lo else 1.),(hi,(k-lo)/(hi-lo) if hi>lo else 0.)):
        if w<=0: continue
        key=('m',n,q)
        if key not in cache:
            cache[key]=cv2.imread(f'msk/{n}/{q:05d}.png',0).astype(np.float32)/255
            if len(cache)>16: cache.popitem(last=False)
        m=cache[key]; A=mul(T(track,k),inv(T(track,q))); A[:,2]/=2; m=cv2.warpAffine(m,A,(648,1152),borderMode=cv2.BORDER_REPLICATE); o=m*w if o is None else o+m*w
    return np.clip((o-.12)/.76,0,1)
# ---------- gred
x=np.arange(256)/255.
def lut(g,co,kb=1.,kg=1.,kr=1.,lift=(0.012,.004,0),top=1.):
    y=x**g; y=y+co*(y-.5)*4*y*(1-y); return np.dstack([np.clip(y*k*top+l*(1-x)**2,0,1)*255 for k,l in((kb,lift[0]),(kg,lift[1]),(kr,lift[2]))]).astype(np.uint8)
GR={'day':lut(1.22,.14,1.01,.985,.95,(.03,.018,.012),top=.96),'dark':lut(1.5,.16,1.02,.98,.93,(.026,.014,.008),top=.88),'int':lut(1.12,.16,1.02,.99,.97,(.02,.012,.008)),'tease':lut(1.9,.24,.98,.96,1.,(.02,.01,.006),top=.86),'car':lut(1.04,.16,1.02,.99,.96,(.02,.012,.008),top=1.),'bg':lut(1.75,.1,1.16,.96,.80,top=.52)}
def hue(f,green=.62,warm=.55,vib=1.16):
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); a=h[...,0].astype(np.float32); s=h[...,1].astype(np.float32); vv=h[...,2].astype(np.float32)
    sw=np.clip((s-38)/60,0,1); g=np.clip(1.6-np.abs(a-45)/16,0,1)*sw; y=np.clip(1.5-np.abs(a-19)/9,0,1)*np.clip((190-s)/60,0,1)       # hijau pokok, jalan kekuningan (lampu amber kekal)
    b=np.clip(1.5-np.abs(a-112)/16,0,1); s=s*(1-green*g)*(1-warm*y)*(1+(vib-1)*b); vv=vv*(1-.30*g)
    h[...,1]=np.clip(s,0,255).astype(np.uint8); h[...,2]=np.clip(vv,0,255).astype(np.uint8); return cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
def grade(f,k): return hue(cv2.LUT(f,GR[k]))
vig=np.clip(1-.5*np.clip(((xx-W/2)/(W*.74))**2+((yy-H/2)/(H*.62))**2,0,1.5)**1.4,0,1).astype(np.float32)[...,None]
# ---------- lapisan 3D
pc=OrderedDict()
def png(f):
    if f not in pc:
        a=cv2.imread(f,-1).astype(np.float32); a[...,3]/=255; a[...,:3]*=a[...,3:]; pc[f]=a
        if len(pc)>10: pc.popitem(last=False)
    return pc[f]
def emb(a):
    a%=360; a=a-180 if 90<a<270 else a      # syiling dua muka: tak pernah nampak belakang kosong
    return png(f'd3/emb/{int(round((a%360)/4))%90*4:03d}.png')
def seq(d,t,n): return png(f'd3/{d}/{int(C(round(t*30),0,n-1)):03d}.png')
def over(bg,L,M,gain=1.,glow=0.,gcol=(255,130,30),front=None,op=1.,gs=34,bloom=.0):
    l=cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_AREA if math.hypot(M[0,0],M[1,0])<.5 else cv2.INTER_LINEAR,borderValue=0); a=l[...,3:]*op; o=bg
    if glow>0: g=cv2.resize(cv2.GaussianBlur(cv2.resize(l[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),gs/4),(W,H))[...,None]; o=o+g*np.float32(gcol)*glow*op
    o=o*(1-a)+l[...,:3]*op*gain
    if bloom>0: g=cv2.resize(cv2.GaussianBlur(cv2.resize(l[...,:3],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)); o=o+g*bloom*op
    if front is not None: o=bg_front(o,bg,front)
    return o
def bg_front(o,bg,m): m=m[...,None]; return o*(1-m)+bg*m
# ---------- cahaya
def ring(o,c,r,w,amp,col=(255,170,60)):
    d=np.abs(np.hypot(xx-c[0],yy-c[1])-r); return o+(np.exp(-(d/w)**2)*amp)[...,None]*np.float32(col)
def flare(o,c,amp,col=(255,190,110),sx=420,sy=7):
    dx,dy=np.abs(xx-c[0]),np.abs(yy-c[1]); g=np.exp(-(dx/sx)-(dy/sy))+.55*np.exp(-np.hypot(dx,dy)/70); return o+(g*amp)[...,None]*np.float32(col)
def sweep(o,p,m=None,amp=120,w=110,ang=.5,col=(255,235,215)):
    d=(xx-W/2)*math.cos(ang)+(yy-H/2)*math.sin(ang); g=np.exp(-((d-(-1100+2200*p))/w)**2)*amp
    if m is not None: g=g*m
    lum=o.mean(2)/255; return o+(g*(.25+1.1*lum))[...,None]*np.float32(col)/255
def neon(o,m,amp,th=5,col=(255,190,20),swp=None,c=None):
    """garis neon di tepi mask; swp 0..1 = garis dilukis mengelilingi kereta"""
    if amp<=0: return o
    q=cv2.resize(m,(W//2,H//2),interpolation=cv2.INTER_AREA) if m.shape!=(H//2,W//2) else m
    u=(cv2.GaussianBlur(q,(0,0),1.6)>.5).astype(np.uint8); e=(cv2.dilate(u,np.ones((th,th),np.uint8))-u).astype(np.float32); e[:2]=0; e[-2:]=0; e[:,:2]=0; e[:,-2:]=0
    if swp is not None:
        cx,cy=c or (W/2,H/2); a=(np.arctan2(yy[::2,::2]-cy,xx[::2,::2]-cx)/(2*math.pi)+1.25)%1; e=e*np.clip((swp*1.12-a)/.06,0,1)
    g=cv2.GaussianBlur(e,(0,0),5)*1.5+cv2.GaussianBlur(e,(0,0),20)*2.2; e2=cv2.GaussianBlur(e,(0,0),.8); g,e2=(cv2.resize(z,(W,H)) for z in(g,e2)); return o+(g*amp)[...,None]*np.float32(col)*.8+(e2*amp)[...,None]*np.float32((255,245,215))
# ---------- shot asas
def ramp(p): return .45*p+.55*(1-(1-p)**2.1)
def base(n,k,st,gr,z=1.,c=(.5,.5),blur=0,raw=False,extra=None):
    f=src(n,k)
    if blur: f=((f.astype(np.uint16)+src(n,k+blur)+src(n,k+2*blur))//3).astype(np.uint8)
    M=R0
    if st: M=mul(R0,stab(st,k))
    M=mul(aff(1.05*z,c=(c[0]*W,c[1]*H)),M)
    if extra is not None: M=mul(extra,M)
    o=warp(f,M); return (o if raw else grade(o,gr).astype(np.float32)),M
def carsplit(n,k,st,track,z=1.,c=(.5,.5),dim=1.):
    f,M=base(n,k,st,None,z,c,raw=True); m=mask(n,k,track); Mm=M.copy(); Mm=mul(M,np.float64([[2,0,0],[0,2,0]])); m=cv2.warpAffine(m,Mm,(W,H),borderMode=cv2.BORDER_REPLICATE)
    car=grade(f,'car').astype(np.float32); bg=grade(f,'bg').astype(np.float32)*dim; return car,bg,m,M
def P(M,p): return M@np.float64([p[0],p[1],1])
def simple(n,t0,t1,st,gr,z0,z1,c=(.5,.5)):
    def f(t,p):
        k=(t0+(t1-t0)*ramp(p))*60; sp=(t1-t0)/max(.1,f.len); return base(n,k,st,gr,z0+(z1-z0)*p,c)[0]
    return f
# ---- 1 tease lampu isyarat
def s_tease(t,p):
    o,_=base('5506',(.36+.44*p)*60,None,'tease',1.25-.1*p,(.6,.42)); return o*(.12+.88*sm(p/.16))
# ---- 2 emblem 3D mendarat atas badge sebenar
BC,BR=(665,1270),468
def s_badge(t,p):
    k=(1.0+2.35*p)*60; o,M=base('5517',k,'st5517','dark',1.12-.1*p); c=P(M,P(T('badge17',k),BC)); r=BR*math.hypot(M[0,0],M[1,0])*math.hypot(*T('badge17',k)[:,0])
    A=T('badge17',k); rot=math.atan2(A[1,0],A[0,0])+math.atan2(M[1,0],M[0,0]); tl=v(-14); u=C((t-v(-16))/(tl-v(-16))); e=u**2.2*(3-2*u) if u<1 else 1; e=1-(1-u)**2.4
    d=np.hypot(xx-c[0],yy-c[1]); sock=np.clip((r*1.0-d)/5+.5,0,1)[...,None]; after=t-tl
    keep=1-sm((after-.55)/.5); o=o*(1-sock*.93*keep)
    if after<0: o=ring(o,c,r*1.0,10,.35+.25*math.sin(t*22),(255,150,30))
    s=(1+3.6*(1-e)**1.6)*r/400; pos=(c[0]+(1-e)*330,c[1]-(1-e)*900); L=emb(-1080*(1-e));
    X=mul(aff(s,rot*e+(1-e)*-.5,c=(0,0)),np.float64([[1,0,-500],[0,1,-500]])); X[:,2]+=pos
    if keep>0:
        real=o; o=over(o,L,X,1.0+.35*math.exp(-max(after,0)/.12)*(after>=0),glow=.22+.8*math.exp(-max(after,0)/.25)*(after>=0),op=keep,bloom=.12)
    if after>=0:
        o=ring(o,c,r+1900*after,34+90*after,1.1*math.exp(-after/.22)); o=flare(o,(c[0]-r*.62,c[1]-r*.72),1.5*math.exp(-after/.3)+.25*math.exp(-after/1.2)); q=(after-.62)/.75
        if 0<q<1: o=sweep(o,q,np.clip((r*1.05-d)/6,0,1),amp=210,w=80)
    return o
# ---- 3 PROTON S70 gergasi belakang kereta
def s_s70(t,p):
    k=(3.25+2.3*p)*60; car,bg,m,M=carsplit('5502',k,'st5502','car02',1.0+.05*p,(.5,.6),.95); q=t-v(-12); hit=sum(math.exp(-(q-h)/.16) for h in(.17,BEAT*.5+.17,BEAT+.17,BEAT*2+.15) if q>=h)
    bg=bg*(1+.5*min(hit,1)); par=P(M,P(T('st5502',k),(648,700))); par0=(W/2,700*W/1296)
    L=seq('s70',q,76); s=1.0; X=np.float64([[s,0,W/2-540*s+ (par[0]-par0[0])*.25+6],[0,s,512-900*s+(par[1]-par0[1])*.35]])
    o=over(bg,L,X,1.0,glow=.55+.5*min(hit,1),gcol=(255,110,20),gs=46,bloom=.10); o=sweep(o,(q-1.75)/.6,None,amp=150) if q>1.75 else o
    sh=cv2.warpAffine(m,np.float64([[1,0,0],[0,1,-14]]),(W,H)); o=o*(1-.45*cv2.GaussianBlur(sh,(0,0),22)[...,None]); o=bg_front(o,car,m); w=(q-BEAT*2)/.7
    if w>0: o=neon(o,m,.9*(1-sm((q-2.05)/.35)),swp=C(w),c=(W*.62,H*.62))
    return o
# ---- 4 NABIL AHNAF berdiri atas jalan
def s_name(t,p):
    k=(4.12+2.25*p)*60; car,bg,m,M=carsplit('5488',k,'st5488','car88',1.0+.05*p,(.5,.7),.9); q=t-v(-8); g=P(M,P(T('road88',k),(660,1840)))
    road=np.clip((yy-1130)/260,0,1)[...,None]; o=bg*(1+.35*road); o=bg_front(o,car,m)
    hit=sum(math.exp(-(q-h)/.10) for h in(.3+.05*i for i in range(10)) if q>=h); o=o*(1+.10*min(hit,1.5)*road)
    s=.80; X=np.float64([[s,0,g[0]-731*s],[0,s,g[1]-470*s]]); o=over(o,seq('nm',q,76),X,1.0+.25*math.exp(-max(q-.85,0)/.15)*(q>.85),glow=.40,gcol=(255,120,20),gs=40,bloom=.10)
    if q>1.25: o=sweep(o,(q-1.25)/.7,None,amp=95)
    if q>1.4: o=neon(o,m,.8*(1-sm((q-2.1)/.3)),swp=C((q-1.4)/.6),c=(W*.5,H*.42))
    return o
# ---- 5 meter digital hidup
def s_clus(t,p):
    o,M=base('5524',(1.5+2.0*p)*60,'st5524','int',.99+.10*p+.34*p**4,(.49,.5)); y0=P(M,(0,1010))[1]; o=o*(.10+.90*np.clip((yy-(y0-420))/420,0,1))[...,None]*1.06
    return o*(1-sm((t-v(-.62))/.10))
# ---- 6 hadapan (drop)
f_front=simple('5499',3.3,5.2,'st5499','day',1.10,1.02,(.5,.55))
# ---- 7 sisi -> 8 rim: velg berpusing lalu terkunci
RC,RR=(531,1623),265; WC,WR=(766,1710),800
def rimc(t):
    p=C((t-v(2))/(3*BEAT)); k=(.15+1.6*p)*60; return k
def s_side(t,p):
    k=rimc(t); return base('5490',k,'st5490','day',1.02,(.5,.6))[0]
def s_rim(t,p):
    u=C((t-v(2.55))/(v(3.35)-v(2.55))); e=sm(u); k5=(1.0+1.7*C((t-v(2.55))/(v(5)-v(2.55))))*60; full,Mw=base('5497',k5,'st5497','day',1.04-.03*p,(.55,.7))
    if u>=1: q=(t-v(3.95))/.6; return sweep(full,q,None,amp=230,w=120) if 0<q<1 else full
    k=rimc(t); f,Ms=base('5490',k,'st5490','day',1.02,(.5,.6)); A=T('rim90',k); c=P(Ms,P(A,RC)); r=RR*math.hypot(Ms[0,0],Ms[1,0])*math.hypot(*A[:,0]); wc=P(Mw,P(T('st5497',k5),WC)) if False else P(Mw,WC); wr=WR*math.hypot(Mw[0,0],Mw[1,0])
    z=math.exp(math.log(wr*1.35/r)*e); cx,cy=c[0]+(wc[0]-c[0])*e,c[1]+(wc[1]-c[1])*e; big=mul(aff(z,c=(0,0)),np.float64([[1,0,-c[0]],[0,1,-c[1]]])); big[:,2]+=(cx,cy)
    a=warp(f,big); s=r*z/wr; s=s+(1-s)*C((e-.86)/.14) if e>.86 else s; ro=-4.2*(1-outC(u)); inn=0
    for j in range(9):
        G=mul(aff(s,ro-.045*(1-u)*j,c=(0,0)),np.float64([[1,0,-wc[0]],[0,1,-wc[1]]])); G[:,2]+=(cx,cy); inn=inn+warp(full,G)/9
    d=np.hypot(xx-cx,yy-cy); m=np.clip((r*z*1.0-d)/(3+3*z)+.5,0,1); o=a*(1-m[...,None])+inn*m[...,None]; return ring(o,(cx,cy),r*z*1.01,5+4*z,.75*(1-e),(255,190,40))
# ---- 9 cutout bertindan + garis neon
def cut(n,k,track,M,flip=False):
    f=src(n,k); m=mask(n,k,track); f=warp(f,M,cv2.BORDER_CONSTANT); m=cv2.warpAffine(m,mul(M,np.float64([[2,0,0],[0,2,0]])),(W,H)); return grade(f,'car').astype(np.float32),m
def plate(t):
    g=np.float32((70,30,8))*np.exp(-((xx-W/2)/700)**2-((yy-H*.5)/900)**2)[...,None]+np.float32((14,9,6)); w=((yy+xx*.35-t*520)%190)<3; return g+(w*16.)[...,None]*np.float32((1,.6,.2))
LAY=[(5,'5488','car88',5.0,(560,1080),1.02,(0,1)),(6,'5508','car08',.35,(740,900),1.03,(0,-1)),(7,'5489','car89',3.55,(560,1300),.92,(0,1))]
def s_stack(t,p):
    o=plate(t); q=(t-v(5))/BEAT
    for i in(1,2,0):
        b,n,tr,t0,c,s,di=LAY[i]; a=t-v(b)
        if a<0: continue
        e=back(a/.34,1.1); k=(t0+a*.75)*60; s2=s*(1+.03*a)*(W/1296)*(1 if i else (1.18-.26*sm((t-v(6))/.3)))*(1.0+.35*(1-e)*(i==0)); ox,oy=[(-6,1050-1140*s2),(W-1296*s2+8,830-1960*s2),(-8,1180-430*s2)][i]; M=np.float64([[s2,0,ox],[0,s2,oy+di[1]*(1-e)*1100*(i>0)]])   # tepi klip sentiasa di luar skrin
        car,m=cut(n,k,tr,M); hit=math.exp(-a/.2); o=o*(1-.6*cv2.GaussianBlur(m,(0,0),30)[...,None]); o=neon(o,m,1.05+.8*hit); o=bg_front(o,car*(1+.35*hit),m)
    return o
def s_rear(t,p):
    k=(4.35+2.95*(sm(p)*.6+p*.4))*60; o,M=base('5496',k,'st5496','day',1.06,(.5,.5)); A=mul(M,T('st5496',k),inv(T('st5496',384)))   # pantulan orang pada but digelapkan, huruf S70/TURBO kekal terang
    q=np.float64([(440,1000),(930,880),(1010,960),(1010,1160),(990,1300),(640,1430),(570,1200)]); q=(q@A[:,:2].T+A[:,2]).astype(np.int32); m=np.zeros((H//4,W//4),np.float32); cv2.fillPoly(m,[q//4],1.); m=cv2.resize(cv2.GaussianBlur(m,(0,0),6),(W,H))
    mx=o.max(2); red=np.clip((o[...,2]-o[...,1]*1.0-70)/40,0,1); kp=np.maximum(np.clip((mx-150)/50,0,1),red); g=(m*(1-kp)*.80)[...,None]; return o*(1-g)+np.float32((26,12,7))*g
# ---- stereng -> emblem 3D -> badge depan
SC,SR=(0,0),0
def s_steer(t,p):
    k=(2.1+2.3*p)*60; A=T('badge22',k); z=1.05+.05*p; o,M=base('5522',k,'st5522','int',z,(.5,.5)); y0=P(M,(0,620))[1]; o=o*(.22+.78*np.clip((yy-(y0-260))/330,0,1))[...,None]; c=P(M,P(A,(633,1286))); u=C((t-v(15.3))/(.7*BEAT)); e=u**2.6
    if e>0: B=mul(aff(1+7*e,c=(0,0)),np.float64([[1,0,-c[0]],[0,1,-c[1]]])); B[:,2]+=(c[0]+(W/2-c[0])*e,c[1]+(H/2-c[1])*e); o=warp(o,B); c=(c[0]+(W/2-c[0])*e,c[1]+(H/2-c[1])*e)
    if t>v(15): s=(118*W/1296*(1+7*e)*1.0)/400; s=min(s,1.05); X=mul(aff(s,c=(0,0)),np.float64([[1,0,-500],[0,1,-500]])); X[:,2]+=c; o=over(o*(1-.5*u),emb(720*sm((t-v(15))/(1.6*BEAT))),X,1.05,glow=.5*u+.15,op=sm((t-v(15))/.10),bloom=.12)
    return o
BC2,BR2=(655,1265),612
def s_badge2(t,p):
    k=(2.0+2.2*p)*60; o,M=base('5516',k,'st5516','dark',1.02,(.5,.5)); A=T('st5516',k); c=P(M,P(A,BC2)); r=BR2*math.hypot(M[0,0],M[1,0])*math.hypot(*A[:,0]); a=t-v(16); e=back(a/.42,1.0); d=np.hypot(xx-c[0],yy-c[1]); keep=1-sm((a-.62)/.35)
    o=o*(1-np.clip((r-d)/5+.5,0,1)[...,None]*.93*keep); s=(1.05+(r/400-1.05)*e); rot=math.atan2(A[1,0],A[0,0])+math.atan2(M[1,0],M[0,0]); X=mul(aff(s,rot*C(e),c=(0,0)),np.float64([[1,0,-500],[0,1,-500]])); X[:,2]+=(W/2+(c[0]-W/2)*C(e),H/2+(c[1]-H/2)*C(e))
    if keep>0: o=over(o,emb(720*sm((t-v(15))/(1.6*BEAT))),X,1.05,glow=.35,op=keep,bloom=.12)
    b=t-v(16.7)
    if b>0: o=ring(o,c,r+1700*b,30+80*b,.9*math.exp(-b/.2)); o=sweep(o,(b-.1)/.7,np.clip((r*1.02-d)/6,0,1),amp=190,w=90) if b>.1 else o
    return o
# ---- penutup: emblem, S70 belakang kereta, nama atas jalan
def s_end(t,p):
    q=t-v(28); f,M=base('5488',408,None,None,1.0,raw=True); z=1+.05*q/3.1; m=cache.get('mE')
    if 'E' not in ST: mm=cv2.warpAffine(mask('5488',408,'car88'),mul(M,np.float64([[2,0,0],[0,2,0]])),(W,H),borderMode=cv2.BORDER_REPLICATE); ST['E']=(grade(f,'car').astype(np.float32),grade(f,'bg').astype(np.float32)*.62,mm)
    car,bg,m=ST['E']; o=warp(bg,aff(1+.025*q/3.1,c=(W/2,H*.45))); fo=(W*.5,H*.55); cz=aff(z,c=fo); car=warp(car,cz); m=warp(m,cz); h1,h2=q-BEAT,q-1.168
    if h1>0:
        o=over(o,seq('s70e',h1,78),np.float64([[1.0,0,W/2-540],[0,1.0,580-900]]),1.0,glow=.5+.6*math.exp(-max(h1-.15,0)/.2),gcol=(255,110,20),gs=46,bloom=.10)
        sh=cv2.warpAffine(m,np.float64([[1,0,0],[0,1,-14]]),(W,H)); o=o*(1-.45*cv2.GaussianBlur(sh,(0,0),22)[...,None])
    o=bg_front(o,car,m); o=neon(o,m,.75*math.exp(-max(h1-.1,0)/.55)*(h1>0))
    e=back(q/.45,1.2); s=.36*e+1.5*(1-C(q/.3))**2; X=mul(aff(s,c=(0,0)),np.float64([[1,0,-500],[0,1,-500]])); X[:,2]+=(W/2,238); o=over(o,emb(-540*(1-outC(q/.62))+ (14*math.sin((q-.6)*1.6) if q>.6 else 0)),X,1.05,glow=.45+.7*math.exp(-q/.25),bloom=.14)
    if h2>0:
        L=seq('nme',h2,62); s=.80; o=over(o,L,np.float64([[s,0,W/2-731*s],[0,s,1640-470*s]]),1.0+.3*math.exp(-max(h2-.4,0)/.15)*(h2>.4),glow=.42,gcol=(255,120,20),gs=40,bloom=.10)
        if h2>.55: o=sweep(o,(h2-.55)/.8,None,amp=130)
    return o*(1-sm((t-(DUR-.45))/.42))
# (mula,tamat,fungsi,transition masuk)
SH=[(-17,-16,s_tease,None),(-16,-12,s_badge,'flash'),(-12,-8,s_s70,'zoom'),(-8,-4,s_name,'whipU'),(-4,0,s_clus,'zoom'),
 (0,2,f_front,'flash'),(2,2.55,s_side,'whipL'),(2.55,5,s_rim,None),(5,8,s_stack,'flash'),
 (8,9,simple('5512',.15,1.7,'st5512','dark',1.12,1.02,(.6,.5)),'whipL'),(9,11,s_rear,'whipL'),(11,12,simple('5505',2.56,2.97,'st5505','dark',1.02,1.12,(.5,.4)),'spin'),(12,13,simple('5511',.74,1.32,'st5511','day',1.10,1.03,(.4,.45)),'whipR'),
 (13,14,simple('5515',.1,1.7,'st5515','day',1.03,1.08,(.4,.65)),'whipR'),(14,16,s_steer,'zoom'),(16,18,s_badge2,None),
 (18,19,simple('5521',2.6,4.7,'st5521','int',1.04,1.10,(.5,.6)),'whipU'),(19,20,simple('5524',3.3,4.4,'st5524','int',1.62,1.75,(.49,.5)),'zoom'),
 (20,22,simple('5501',.35,3.0,None,'day',1.0,1.06,(.5,.55)),'whipD'),(22,23,simple('5503',.3,2.2,'st5503','day',1.10,1.02,(.4,.4)),'spin'),(23,24,simple('5497',3.0,4.2,'st5497','day',1.03,1.12,(.6,.7)),'whipR'),
 (24,25,simple('5508',2.5,4.7,'st5508','day',1.02,1.08,(.6,.4)),'whipL'),(25,26,simple('5512',1.2,2.35,'st5512','dark',1.02,1.14,(.5,.5)),'zoom'),(26,27,simple('5489',5.4,6.85,'st5489','day',1.04,1.10,(.4,.65)),'whipR'),(27,28,simple('5490',5.6,7.6,None,'day',1.04,1.0,(.5,.6)),'whipR'),
 (28,99,s_end,'flash')]
for s in SH: s[2].len=(min(s[1],33.2)-s[0])*BEAT
OUT,IN=.13,.24
def trans(kind,d,side):
    u=C((d+OUT)/OUT)**2.6 if side==0 else (1-C(d/IN))**3.2
    if u<=0: return aff()
    s=1 if side==0 else -1
    if kind=='whipL': return aff(1+.08*u,dx=-s*W*1.15*u)
    if kind=='whipR': return aff(1+.08*u,dx=s*W*1.15*u)
    if kind=='whipU': return aff(1+.08*u,dy=-s*H*.8*u)
    if kind=='whipD': return aff(1+.08*u,dy=s*H*.8*u)
    if kind=='zoom': return aff(1+1.1*u if side==0 else 1+.0*u) if side==0 else aff(1+.55*u)
    if kind=='spin': return aff(1+.45*u,rot=s*1.15*u)
    if kind=='flash': return aff(1+.16*u) if side else aff()
    return aff()
IMP=[(-14,1.),(-8,.8),(0,1.2),(5,.7),(6,.5),(7,.6),(16.7,.8),(28,1.),(29,.8),(29.91,1.)]+[(-12+x+.28,.5) for x in(0,.5,1)]
def shake(t):
    dx=dy=r=0
    for b,a in IMP:
        d=t-v(b)
        if 0<=d<.5: e=a*math.exp(-d/.10); dx+=18*e*math.sin(d*92); dy+=26*e*math.cos(d*78); r+=.010*e*math.sin(d*70)
    b=t/BEAT-17
    if -2.4<b<-.6: e=((b+2.4)/1.8)**2*7; dx+=e*math.sin(t*131); dy+=e*math.cos(t*117)      # getaran enjin
    return dx,dy,r
def punch(t):
    b=t/BEAT-17
    if b<0 or b>28: return 1.
    n=b%1; return 1+(.040 if int(b+1e-6)%4==0 else .020)*math.exp(-n*BEAT/.085)
FL=[(-16,.9,.10),(-14,.55,.08),(-8,.35,.07),(0,1.,.10),(5,.5,.07),(16.7,.4,.07),(28,.85,.10),(29,.35,.07),(29.91,.5,.08)]
rng=np.random.default_rng(7); GN=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(5)]
def render(t):
    i=max(k for k,s in enumerate(SH) if v(s[0])<=t+1e-6); s=SH[i]; nx=SH[i+1] if i+1<len(SH) else None; a=v(s[0]); L=s[2].len; o=np.clip(s[2](t,C((t-a)/L)),0,255).astype(np.uint8)
    di=t-a; do=v(s[1])-t; kin=s[3] if di<IN else None; kout=nx[3] if nx and nx[3] and do<OUT else None; dx,dy,r=shake(t); X0=mul(aff(1.0+.02*min(1,abs(dy)/14),r,dx,dy),aff(punch(t)))
    if (kin and kin!='flash') or (kout and kout!='flash'):
        n=45 if (kin or kout)[:4] in('whip','spin') else 21; acc=np.zeros((H,W,3),np.float32)
        for q in range(n):
            w=(q/(n-1)-.5)*.030; X=trans(kin,max(di+w,0),1) if kin and kin!='flash' else trans(kout,min(-do+w,0),0); acc+=warp(o,mul(X,X0))
        o=acc/n
    else: o=warp(o,mul(trans('flash',di,1),X0) if kin=='flash' else X0).astype(np.float32)
    o=o*(vig if s[2] is not s_end else np.sqrt(vig))
    for b,am,tau in FL:
        d=t-v(b)
        if 0<=d<.6: e=am*math.exp(-d/tau); o=o*(1+2.6*e)+34*e; w=C((e-.45)/.5); o=o+(np.float32((255,246,235))-o)*w
    e=max([math.exp(-(t-v(b))/.09)*a for b,a in IMP if 0<=t-v(b)<.4],default=0)      # pecah RGB pada hentaman
    if e>.08: q=int(round(12*e)); o=np.dstack([np.roll(o[...,0],q,1),o[...,1],np.roll(o[...,2],-q,1)])
    o=o+(GN[int(t*FPS+.5)%5]*2.0)[...,None]; return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        r=[cv2.resize(render(float(t)),(432,768),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]; c=5; rows=[np.hstack(r[j:j+c]+[np.zeros_like(r[0])]*(c-len(r[j:j+c]))) for j in range(0,len(r),c)]; cv2.imwrite(sys.argv[2],np.vstack(rows)); sys.exit()
    f0,f1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(render(f/FPS).tobytes())
    p.stdin.close(); p.wait()
