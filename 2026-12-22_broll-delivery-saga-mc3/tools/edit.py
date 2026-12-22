"""Potong b-roll ikut beat + transition + blur plat. Guna: edit.py S f0 f1 out.mp4 | edit.py S track"""
import cv2,sys,json,math,numpy as np,subprocess
cv2.setNumThreads(1)
S=sys.argv[1]; W,H,FPS=1080,1920,30; DROP,BEAT=1.801,8.3479/16
b=lambda n:DROP+n*BEAT
# mula,tamat(beat) klip, src in/out (s), zoom a->b, fokus(0-1), transition masuk
SH=[(None,0,'4080',4.0,5.7,1.22,1.08,(.5,.45),None),
 (0,4,'4090',2.7,6.9,1.02,1.06,(.5,.5),'zoom'),
 (4,6,'4081',0.0,1.75,1.0,1.04,(.5,.5),'whipL'),
 (6,8,'4083',3.0,7.2,1.03,1.10,(.6,.45),'spin'),
 (8,12,'4084',2.2,5.0,1.0,1.05,(.5,.6),'rim'),
 (12,14,'4086',1.0,5.5,1.03,1.12,(.6,.6),'whipU'),
 (14,16,'4087',1.6,5.0,1.0,1.05,(.5,.5),'zoom'),
 (16,20,'4088',1.7,6.4,1.0,1.04,(.5,.5),'whipL'),
 (20,22,'4085',3.0,6.3,1.0,1.05,(.5,.5),'whipR'),
 (22,24,'4082',0.0,1.75,1.0,1.1,(.5,.45),'spin'),
 (24,28,'4092',1.9,4.5,1.0,1.04,(.5,.5),'zoom'),
 (28,32,'4094',2.8,6.7,1.0,1.16,(.5,.5),'zoom'),
 (32,33,'4080',0.5,2.4,1.05,1.15,(.4,.5),'whipL'),
 (33,34,'4084',5.4,7.2,1.05,1.12,(.5,.6),'spin'),
 (34,35,'4087',3.4,5.6,1.05,1.12,(.5,.5),'whipR'),
 (35,36,'4090',5.6,6.9,1.15,1.05,(.5,.5),'zoom'),
 (36,40,'P4067',0,1,1.10,1.0,None,'zoom'),
 (40,44,'P4099',0,1,1.0,1.06,None,'flash'),
 (44,48,'P4099b',0,1,1.0,1.07,None,'punch'),
 (48,64,'END',0,1,1,1,None,'zoom')]
T0=lambda s:0. if s[0] is None else b(s[0]); T1=lambda s:b(s[1])
Q={n:np.float32(json.load(open(f"{S}/plate_{n}.json"))) for n in('4090','4088')}
PQ={'4067':[(492+.896*x,2284+.896*y) for x,y in((122,100),(882,128),(876,346),(120,308))],
    '4099':[(1227+.717*x,3001+.717*(y-451)) for x,y in((104,532),(746,536),(746,712),(104,706))]}
def blurplate(f,q,grow=1.05):
    q=np.float32(q); c=q.mean(0); q=(q-c)*grow+c; x0,y0=np.floor(q.min(0)-30).astype(int); x1,y1=np.ceil(q.max(0)+30).astype(int)
    h,w=f.shape[:2]; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(w,x1),min(h,y1)
    if X1-X0<4 or Y1-Y0<4: return f
    size=np.linalg.norm(q[1]-q[0]); r=f[Y0:Y1,X0:X1]
    m=np.zeros(r.shape[:2],np.uint8); cv2.fillConvexPoly(m,np.round(q-[X0,Y0]).astype(np.int32),255)
    # purata hanya dalam plat, sigma besar: huruf tak boleh dibaca semula
    s=size/9; ds=max(1,int(s/6)); rr=cv2.resize(r,None,fx=1/ds,fy=1/ds,interpolation=cv2.INTER_AREA).astype(np.float32); mm=cv2.resize(m,(rr.shape[1],rr.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    n=cv2.GaussianBlur(rr*mm[...,None],(0,0),s/ds); d=cv2.GaussianBlur(mm,(0,0),s/ds)+1e-3; bl=cv2.resize(n/d[...,None],(r.shape[1],r.shape[0]))
    a=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),max(1.2,size/260)).astype(np.float32)[...,None]/255
    f[Y0:Y1,X0:X1]=np.clip(r*(1-a)+bl*a,0,255).astype(np.uint8); return f
# ---- gred warna
x=np.arange(256)/255.; 
def curve(x): y=x**1.22; y=y+0.16*(y-.5)*4*y*(1-y); return np.clip(y,0,1)
base=curve(x); LUT=np.dstack([np.clip(base*k+o*(1-x)**2,0,1)*255 for k,o in((.955,.012),(.985,.004),(1.0,0.))]).astype(np.uint8)  # BGR
sat=1.04; L=np.float32([.114,.587,.299]); CM=np.float32(np.eye(3)*sat+(1-sat)*np.tile(L,(3,1)))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vig=1-.34*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.62))**2),0,1.4)**1.5; vig=np.clip(vig,0,1).astype(np.float32)[...,None]
def grade(f,muted=False):
    f=cv2.transform(cv2.LUT(f,LUT),CM); hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)   # biru langit pada badan silver dikurangkan
    h=hsv[...,0].astype(np.float32); w=np.clip(1-np.abs(h-110)/16,0,1)*np.clip((hsv[...,2].astype(np.float32)-110)/80,0,1); hsv[...,1]=(hsv[...,1]*(1-.55*w)).astype(np.uint8)
    g=np.clip(1-np.abs(h-38)/16,0,1); hsv[...,1]=(hsv[...,1]*(1-.38*g)).astype(np.uint8)
    if muted: o=np.clip(1-np.abs(((h+90)%180)-97)/20,0,1); hsv[...,1]=(hsv[...,1]*(1-.72*o)).astype(np.uint8)
    return cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
# ---- sumber
caps={}; cache={}
def src(n,k):
    c=caps.setdefault(n,cv2.VideoCapture(f"{S}/sdr/IMG_{n}.mp4")); N=int(c.get(7)); k=int(min(max(k,0),N-1))
    if (n,k) in cache: return cache[(n,k)]
    pos=int(c.get(1))
    if not(pos<=k<pos+25): c.set(1,k)
    else:
        for _ in range(k-pos): c.grab()
    ok,f=c.read()
    if not ok: return src(n,k-1)
    if n in Q: f=blurplate(f,Q[n][k])
    cache[(n,k)]=f
    if len(cache)>14: cache.pop(next(iter(cache)))
    return f
imgs={}
def photo(n):
    if n not in imgs:
        f=cv2.imread(f"{S}/raw/IMG_{n}.jpg"); g=grade(blurplate(f,PQ[n],1.02)); gm=.70 if n=='4067' else .86; imgs[n]=cv2.LUT(g,(np.clip((np.arange(256)/255)**gm*(1.04),0,1)*255).astype(np.uint8))
    return imgs[n]
def ramp(p): return .5*p+.5*(1-(1-p)**2.2)
def frame(s,t):
    """(imej, affine asas ke output) shot s pada masa t"""
    a,e=T0(s),T1(s); p=(t-a)/(e-a); pc=min(max(p,0),1.); n=s[2]
    if n=='END': return cv2.resize(np.full((8,8,3),(225,237,244),np.uint8),(W,H)),np.float64([[1,0,0],[0,1,0]]),(.5,.5)
    if n[0]=='P':
        im=photo(n[1:5]); u=4032/900
        if n=='P4067': cx=(30+80*pc+253.5)*u; cy=2016+60*pc; vw=507*u*(1-.0*pc)
        elif n=='P4099': cx=(308)*u; cy=2016+160*pc; vw=507*u*.98
        else: cx=(305.5)*u; cy=2560; vw=507*u*.925
        k=W/vw; cy=min(max(cy,960/k),4032-960/k); return im,np.float64([[k,0,W/2-cx*k],[0,k,H/2-cy*k]]),(.5,.5)
    st=s[3]+(s[4]-s[3])*(ramp(pc)+min(p,0)*.6+max(p-1,0)*.5); sp=(s[4]-s[3])/(e-a)
    k=st*60; fr=src(n,round(k))
    if sp>1.4:   # motion blur semulajadi utk klip laju
        g=max(1,int(sp*.6)); fr=((fr.astype(np.uint16)+src(n,round(k)+g)+src(n,round(k)+2*g))//3).astype(np.uint8)
    r=W/1296; return grade(fr,n in('4081','4082','4083')),np.float64([[r,0,0],[0,r,0]]),s[7]
def mul(A,B): A3=np.vstack([A,[0,0,1]]);B3=np.vstack([B,[0,0,1]]); return (A3@B3)[:2]
def aff(sc=1,rot=0,dx=0,dy=0,c=(W/2,H/2)):
    co,si=math.cos(rot)*sc,math.sin(rot)*sc; return np.float64([[co,-si,c[0]-co*c[0]+si*c[1]+dx],[si,co,c[1]-si*c[0]-co*c[1]+dy]])
OUT,IN=.15,.26
def trans(kind,t,tb,side):
    """gerakan transition; side 0=keluar 1=masuk"""
    d=t-tb
    if side==0: u=min(max((d+OUT)/OUT,0),1)**2.6
    else: u=(1-min(max(d/IN,0),1))**3.2
    if u<=0: return aff()
    s=1 if side==0 else -1
    if kind=='whipL': return aff(1+.08*u,dx=-s*W*1.15*u)
    if kind=='whipR': return aff(1+.08*u,dx=s*W*1.15*u)
    if kind=='whipU': return aff(1+.08*u,dy=-s*H*.8*u)
    if kind=='zoom': return aff(1+1.1*u if side==0 else 1-.42*u)
    if kind=='spin': return aff(1+.45*u,rot=s*1.15*u)
    if kind=='punch': return aff(1+.10*u) if side else aff()
    return aff()
def punch(t):
    if t<DROP-.001 or t>b(48): return 1.
    n=(t-DROP)/BEAT; d=(n%1)*BEAT; return 1+(.036 if int(n+1e-6)%4==0 else .016)*math.exp(-d/.085)
def warp(im,M):
    k=math.hypot(M[0,0],M[1,0])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if k<.55 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
rimc=lambda st:(np.interp(st,[1,2,3,4],[756,726,681,624]),np.interp(st,[1,2,3,4],[1398,1350,1338,1311]),np.interp(st,[1,2,3],[398,402,411]))
def shotM(s,t,A,foc,extra):
    a,e=T0(s),T1(s); p=min(max((t-a)/(e-a),0),1); z=(s[5]+(s[6]-s[5])*p)*punch(t)
    return mul(extra,mul(aff(z,c=(foc[0]*W,foc[1]*H)),A))
def render(t):
    i=max(k for k,s in enumerate(SH) if T0(s)<=t+1e-6); s=SH[i]; nx=SH[i+1] if i+1<len(SH) else None
    RS,RE=-.26,.20  # tetingkap wipe rim relatif beat
    ri=next((k for k,q in enumerate(SH) if q[8]=='rim' and T0(q)+RS<=t<T0(q)+RE),None)
    if ri is not None:
        w,pv=SH[ri],SH[ri-1]; tb=T0(w); u=(t-tb-RS)/(RE-RS); z=1+3.0*(1-u)**2.4
        im,A,fo=frame(w,t); st=w[3]+(w[4]-w[3])*(ramp(min(max((t-tb)/(T1(w)-tb),0),1))+min((t-tb)/(T1(w)-tb),0)*.6)
        M0=shotM(w,t,A,fo,aff()); cx,cy,r=rimc(st); c=M0@[cx,cy,1]; r=r*math.hypot(M0[0,0],M0[1,0])
        tgt=(c[0]+(W/2-c[0])*min(1,(z-1)/2),c[1]+(H/2-c[1])*min(1,(z-1)/2))
        acc=0
        for q in (0,.5,1): 
            zz=z*(1+.035*q*(z-1)); M=mul(aff(zz,c=tuple(c),dx=tgt[0]-c[0],dy=tgt[1]-c[1]),M0); acc=acc+warp(im,M).astype(np.float32)/3
        ip,Ap,fp=frame(pv,min(t,tb-.01)); pr=warp(ip,shotM(pv,min(t,tb-.01),Ap,fp,aff())).astype(np.float32)
        d=np.hypot(xx-tgt[0],yy-tgt[1]); m=np.clip((r*z*.985-d)/(5+4*(z-1))+.5,0,1)*(1-min(max((u-.72)/.28,0),1)); m=m[...,None]
        out=acc*(1-m)+pr*m
    else:
        ino=s[8] and t-T0(s)<IN; outo=nx is not None and nx[8] not in('rim',) and T1(s)-t<OUT
        im,A,fo=frame(s,t)
        if ino or outo:
            n=25 if (s[8] if ino else nx[8])[:4] in('whip','spin') else 17; acc=np.zeros((H,W,3),np.float32)
            for q in range(n):
                tt=t+(q/(n-1)-.5)*.030; tt=max(tt,T0(s)) if ino else min(tt,T1(s))
                X=trans(s[8],tt,T0(s),1) if ino else trans(nx[8],tt,T1(s),0)
                acc+=warp(im,shotM(s,t,A,fo,X))
            out=acc/n
        else: out=warp(im,shotM(s,t,A,fo,aff())).astype(np.float32)
    if s[2]!='END': out=out*vig
    if i==0: out=out*(.66+.20*(t/DROP))          # hook gelap, naik ke drop
    # kilat pada downbeat
    n=(t-DROP)/BEAT
    if 0<=n<48:
        d=(n%4)*BEAT; g=.34*math.exp(-d/.055); out=out*(1+g)+g*26
    if s[8]=='flash': d=t-T0(s); g=math.exp(-d/.10); out=out*(1-g)+255*g
    if s[2]=='END' or (nx is not None and nx[2]=='END' and T1(s)-t<OUT):
        d=abs(t-b(48)); g=min(1,math.exp(-d/.05)) if s[2]!='END' else 0; out=out*(1-g)+np.float32([225,237,244])*g
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[2]=='track':
        o={}
        for s,key in((SH[1],'4090'),(SH[7],'4088'),(SH[4],'4084'),(SH[16],'4067')):
            n=int((T1(s)-T0(s))*FPS)+2; P=[]
            for i in range(n):
                p=min(i/FPS/(T1(s)-T0(s)),1); st=s[3]+(s[4]-s[3])*ramp(p)
                if key in Q: c=Q[key][min(int(st*60),len(Q[key])-1)].mean(0)
                elif key=='4084': c=np.array(rimc(st)[:2])
                else: c=np.array([-80*p*4,0])
                P.append(c*W/1296)
            P=np.array(P); P=(P-P[len(P)//2])*(.16 if key in Q else .3); P=np.clip(P,-70,70); o[key]=dict(t0=T0(s),x=P[:,0].round(2).tolist(),y=(-P[:,1]).round(2).tolist())
        json.dump(o,open(f"{S}/hf/assets/track.json",'w')); sys.exit()
    if sys.argv[2]=='sheet':
        fs=[float(v) for v in sys.argv[4:]]; r=[cv2.resize(render(t),(216,384),interpolation=cv2.INTER_AREA) for t in fs]
        while len(r)%8: r.append(r[0]*0)
        cv2.imwrite(sys.argv[3],cv2.vconcat([cv2.hconcat(r[i:i+8]) for i in range(0,len(r),8)])); sys.exit()
    f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','2','-preset','veryfast','-crf','12','-g','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for i in range(f0,f1): p.stdin.write(render(i/FPS).tobytes())
    p.stdin.close(); p.wait()
