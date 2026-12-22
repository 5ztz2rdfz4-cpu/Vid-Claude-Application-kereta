"""SFX + lagu Montagem Gloria. Keluar: mix.wav (lagu+SFX), sfx.wav (SFX sahaja)"""
import numpy as np,subprocess,sys,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100; BEAT=60/98; DUR=30.7; v=lambda b:(b+17)*BEAT; NS=int(DUR*SR); rng=np.random.default_rng(3)
def load(f,ss=0,t=None):
    a=['ffmpeg','-v','error','-ss',str(ss),'-i',f]+(['-t',str(t)] if t else [])+['-f','f32le','-ac','2','-ar',str(SR),'-']; return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def filt(x,k,f,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR
norm=lambda x:x/np.abs(x).max()
st=lambda x,w=0.:np.stack([x*(1-w),x*(1+w)],1) if x.ndim==1 else x
def verb(x,d=1.4,mix=.3,lo=300,hi=7000):
    n=int(d*SR); ir=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR/(d/5))[:,None]; ir=filt(filt(ir,'highpass',lo),'lowpass',hi); ir/=np.sqrt((ir**2).sum(0)); x=st(x); w=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1); w[:len(x)]+=0; o=w*mix; o[:len(x)]+=x; return o
# ---- bunyi dibina sendiri
def sub(d=1.1,f0=95,f1=34,k=.12):
    t=T(d); f=f1+(f0-f1)*np.exp(-t/k); p=2*np.pi*np.cumsum(f)/SR; return np.tanh(1.8*np.sin(p))*np.exp(-t/(d*.32))*np.minimum(1,t/.002)
def metal(p=1.,d=1.2,br=1.):
    t=T(d); o=0
    for f,a,k in((187,1,.30),(311,.85,.26),(523,.8,.22),(842,.7,.20),(1287,.6,.17),(1853,.5,.15),(2741,.42,.12),(3918,.35,.09),(5477,.25,.07),(7311,.16,.05)): f=f*p*rng.uniform(.985,1.015); o=o+a*np.sin(2*np.pi*f*t+rng.uniform(0,6))*np.exp(-t/k*.9)*(1+.3*np.sin(2*np.pi*rng.uniform(5,14)*t))
    n=rng.normal(0,1,len(t)); cl=filt(n,'highpass',1800)*np.exp(-t/.012)*1.7*br+filt(n,'bandpass',[180,1400])*np.exp(-t/.05)*2.2; return norm(np.tanh(1.3*(o*.42+cl)))
def slam(p=1.,big=1.):
    a=metal(p); s=sub(1.3,120,36,.07); n=max(len(a),len(s)); o=np.zeros(n); o[:len(a)]+=a*.62; o[:len(s)]+=s*.9*big; t=T(.35); c=filt(rng.normal(0,1,len(t)),'lowpass',420)*np.exp(-t/.07); o[:len(t)]+=norm(c)*.7; return norm(verb(np.tanh(1.5*o),1.6,.28))
def spin(d,r0,r1,f=900):
    """whirr logam: laju r0 -> r1 pusingan/s"""
    t=T(d); r=r1+(r0-r1)*(1-t/d)**1.6; ph=np.cumsum(r)/SR; n=filt(rng.normal(0,1,len(t)),'bandpass',[f*.6,f*5]); am=(.5+.5*np.cos(2*np.pi*ph*2))**3; tone=np.sin(2*np.pi*np.cumsum(260+r*38)/SR)*.25; o=(n*.8+tone)*am; pan=np.sin(2*np.pi*ph); e=np.minimum(1,t/.08)*np.minimum(1,(d-t)/.03); return norm(np.stack([o*(1-.55*pan)*e,o*(1+.55*pan)*e],1))
def ratchet(d,r0,r1,teeth=10):
    t=T(d); r=r1+(r0-r1)*(1-t/d)**1.5; ph=np.cumsum(r)/SR*teeth; hits=np.flatnonzero(np.diff(np.floor(ph))>0); o=np.zeros(len(t)+4000); c=T(.03); k=filt(rng.normal(0,1,len(c)),'bandpass',[1400,6500])*np.exp(-c/.004)+.5*np.sin(2*np.pi*2300*c)*np.exp(-c/.006)
    for h in hits: o[h:h+len(k)]+=k*rng.uniform(.6,1)
    return norm(st(o))
def zap(d=.5,f=58):
    t=T(d); g=(rng.uniform(0,1,int(d*45)+2)>.35).astype(float); g=np.interp(t*45,np.arange(len(g)),g); b=np.sign(np.sin(2*np.pi*f*2*t))*.5+np.sin(2*np.pi*f*4*t)*.4; cr=filt(rng.normal(0,1,len(t)),'highpass',3200)*(rng.uniform(0,1,len(t))>.86)*2.4; o=(filt(b,'highpass',200)*.6+cr)*g*np.exp(-t/(d*.55)); return norm(verb(o,.6,.2,600,10000))
def tick(p=1.): t=T(.06); return norm(np.sin(2*np.pi*1750*p*t)*np.exp(-t/.0035)+filt(rng.normal(0,1,len(t)),'bandpass',[2200,8000])*np.exp(-t/.0025)*1.2+.8*np.sin(2*np.pi*420*p*t)*np.exp(-t/.008))
def rev(d,pts,cyl=1.5):
    """enjin turbo 3 silinder: rpm ikut titik (s,rpm)"""
    t=T(d); rpm=np.interp(t,*zip(*pts)); rpm=rpm*(1+.006*np.cumsum(rng.normal(0,1,len(t)))/np.sqrt(np.arange(1,len(t)+1))); f=rpm/60*cyl; ph=np.cumsum(f)/SR; o=0; 
    for h,a in((.5,.5),(1,1),(1.5,.45),(2,.75),(3,.5),(4,.36),(5,.24),(6,.18),(8,.1)): o=o+a*np.sin(2*np.pi*ph*h+h*1.7)
    pulse=np.exp(-((ph%1)*5))*2.2; n=rng.normal(0,1,len(t)); load_=np.interp(t,*zip(*[(a,b/6500) for a,b in pts])); o=np.tanh(1.5*(o*.6+pulse*.7+filt(n,'bandpass',[120,900])*pulse*.5)); o=filt(o,'lowpass',2600)+.18*filt(o,'highpass',900); tb=np.sin(2*np.pi*np.cumsum(2200+rpm*.75)/SR)*.07*load_**2+filt(n,'bandpass',[2500,7000])*.12*load_**2; return norm(verb((o*(.35+.65*load_)+tb)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.02),.7,.16))
def power(d=.9): t=T(d); f=180*np.exp(np.log(6.5)*(t/d)**1.4); p=2*np.pi*np.cumsum(f)/SR; return norm(verb((np.sin(p)+.4*np.sin(2.01*p)+.2*np.sin(3*p))*np.sin(np.pi*np.minimum(1,t/d))**.8*np.exp(-t*.6),1.,.35))
def suck(d=.5): t=T(d); n=rng.normal(0,1,(len(t),2)); return norm(filt(n,'bandpass',[300,6000])*((t/d)**4)[:,None])
F={n:norm(load(f'sfx/{n}.mp3')) for n in('impact-bass-1','impact-bass-2','whoosh','whoosh-short','whoosh-low','whoosh-cinematic','sparkle','ping')}
EL={f[:-4]:norm(load('sfx/el/'+f)) for f in sorted(os.listdir('sfx/el'))} if os.path.isdir('sfx/el') else {}
X=np.zeros((NS+SR*3,2)); DK=[]
def put(x,b,g,pan=0.,at=None,peak=False):
    """letak pada beat b; peak=True: puncak bunyi tepat pada masa itu"""
    x=st(x); t=v(b) if at is None else at; i=int(t*SR)
    if peak: i-=int(np.argmax(np.convolve(np.abs(x).sum(1),np.ones(400)/400,'same')))
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(X)-i); X[i:i+n]+=x[:n]*g*np.float64([1-max(0,pan),1+min(0,pan)])
def wh(b,g=.5,pan=0,k='whoosh'): put(F[k],b,g,pan,peak=True)
# 1 lampu isyarat + tarikan
put(tick(1.),0,.5,at=.08); put(tick(.8),0,.42,at=.545); put(suck(.5),0,.30,at=v(-16)-.5)
# 2 emblem terbang, berpusing, mengunci
put(F['impact-bass-1'],-16,.55); put(spin(2*BEAT,7,1.2),-16,.34); wh(-14.6,.45,.2,'whoosh-low'); put(slam(1.),-14,.95); put(F['impact-bass-2'],-14,.45); DK.append((-14,.5)); put(F['sparkle'],0,.30,at=v(-14)+.62)
# 3 S 7 0 menghempas + PROTON + neon
wh(-12,.5,-.3)
for i,(h,p) in enumerate(((0,1.06),(.5,.97),(1,.86))): put(slam(p),0,.72+.1*i,(-.3,0,.3)[i],at=v(-12+h)+.17); DK.append((-12+h+.28,.35))
for i in range(6): put(tick(1.2+.06*i),0,.24,-.25+.1*i,at=v(-10)+.12+i*.045)
put(zap(.75),0,.30,at=v(-10)); put(F['sparkle'],0,.20,at=v(-12)+1.75)
# 4 nama jatuh satu-satu atas jalan
wh(-8,.55,0,'whoosh-low'); put(F['impact-bass-2'],-8,.6)
for i in range(10): t=T(.22); th=np.tanh(2*(np.sin(2*np.pi*np.cumsum(60+150*np.exp(-t/.02))/SR)*np.exp(-t/.05)+.5*metal(1.15+.03*i,.22)*np.exp(-t/.05))); put(norm(th),0,.40+.03*i,-.45+.1*i,at=v(-8)+.20+.05*i)
put(slam(.8),0,.62,at=v(-8)+.80); put(F['sparkle'],0,.2,at=v(-8)+1.25); put(zap(.6),0,.24,at=v(-8)+1.4); DK.append((-8+.8/BEAT,.35))
# 5 start enjin + rev, senyap, sedut
wh(-4,.45); put(tick(.7),-4,.6); put(norm(load('au/5524.wav',2.35,2.0)),-4,.22); put(power(.9),-4,.24)
put(rev(1.98,[(0,250),(.16,300),(.30,1900),(.55,1200),(.75,1150),(.95,3900),(1.12,2300),(1.30,2600),(1.90,6400),(1.98,6500)]),0,.62,at=v(-4)+.14); put(suck(.30),0,.55,at=v(0)-.30)
# 6 DROP
put(F['impact-bass-1'],0,1.); put(slam(.72,1.2),0,.85); put(sub(1.7,150,30,.16),0,.55); DK.append((0,.45))
# 7-8 velg berpusing & terkunci
wh(2,.55,-.4); put(ratchet(.8*BEAT,9,1.2),2.55,.36); put(spin(.8*BEAT,9,2),2.55,.26); put(slam(1.25,.6),3.35,.62)
# 9 cutout + neon
for b,p,pn in((5,.9,0),(6,1.05,.3),(7,.98,-.3)): wh(b,.4,pn,'whoosh-short'); put(slam(p,.9),b,.62,pn); put(zap(.4),b,.34,pn)
# 10+ potongan laju
for b,pn,k in((8,-.4,'whoosh'),(9,-.4,'whoosh-short'),(11,.3,'whoosh-low'),(12,.4,'whoosh'),(13,.4,'whoosh-short'),(14,0,'whoosh'),(18,0,'whoosh-low'),(19,0,'whoosh-short'),(20,0,'whoosh-low'),(22,.3,'whoosh'),(23,.4,'whoosh-short'),(24,-.4,'whoosh'),(25,0,'whoosh-short'),(26,.4,'whoosh'),(27,.4,'whoosh-short')): wh(b,.5,pn,k)
put(F['ping'],10.3,.16); put(tick(1),11.05,.42); put(tick(.8),12.05,.38); put(spin(1.7*BEAT,2,7),15,.32); put(slam(.95),16.7,.9); put(F['impact-bass-2'],16.7,.4); DK.append((16.7,.45)); put(F['sparkle'],0,.24,at=v(16.7)+.1)
put(power(.5),19,.2); put(rev(BEAT*2,[(0,1500),(.5,4600),(.62,3100),(1.22,6300)]),18,.34)
# rev panjang + sedut masuk penutup
put(rev(BEAT*3.9,[(0,1800),(.7,5200),(.82,3300),(1.55,6000),(1.68,4000),(2.35,6700),(2.4,6700)]),24,.36); put(suck(.45),0,.45,at=v(28)-.45)
# penutup 3 hentaman
put(F['impact-bass-1'],28,.95); put(slam(1.),28,.9); put(slam(.88),0,.85,at=v(29)+.12); put(slam(.74,1.2),0,.95,at=v(28)+1.168+.16); put(sub(1.8,130,30,.2),0,.55,at=v(28)+1.168+.16); put(F['sparkle'],0,.28,at=v(28)+1.168+.6)
X=X[:NS]
# ---- lagu: b-17 -> b28, sambung ke 3 hentaman akhir lagu
song=load('song.wav')[:int(59.90*SR)]      # selepas 59.92 s = bunyi closing TikTok, JANGAN guna
s0=19.685-17*BEAT; cut=int(45*BEAT*SR); M=np.zeros((NS,2)); i0=int(s0*SR); xf=int(.012*SR); M[:cut]=song[i0:i0+cut]
e=int(19.682*SR); n=int((4*BEAT+.16)*SR); tail=song[e-xf:e+n].copy(); q=int(.07*SR); tail[-q:]*=np.linspace(1,0,q)[:,None]     # penutup: 1 bar drop sebenar + hentaman, lepas tu gema
w=np.linspace(0,1,xf)[:,None]; M[cut-xf:cut]=M[cut-xf:cut]*(1-w)+tail[:xf]*w; M[cut:cut+n]=tail[xf:]
z=tail[-int(.9*SR):]; wet=verb(z,1.8,.42)[:]; wet[:len(z)]-=z; p=cut+n-len(z); k=min(len(wet),NS-p); r=np.clip(np.arange(k)/len(z),0,1)[:,None]**3; M[p:p+k]+=wet[:k]*r
M[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None]
fo=int(.5*SR); 
g=np.ones(NS); t=np.arange(NS)/SR
for b,a in DK: d=t-v(b); g*=1-a*np.where((d>=-.004)&(d<.6),np.exp(-np.maximum(d,0)/.11),0)
def lim(x,c=.86,rel=.07):
    """limiter: pandang depan 5 ms, lepas perlahan supaya bass tak pecah"""
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    r=np.minimum(1,c/np.maximum(np.abs(x).max(1),1e-9)); w=int(.005*SR); q=minimum_filter1d(r,2*w+1); B=64; m=len(q)//B+1; d=np.pad(q,(0,m*B-len(q)),constant_values=1).reshape(m,B).min(1); k=np.exp(-B/SR/rel); g=np.ones(m); y=1.
    for i in range(m): y=min(d[i],1-(1-y)*k); g[i]=y
    g=np.minimum(g,np.r_[g[1:],1]); e=np.interp(np.arange(len(x)),(np.arange(m)+.5)*B,g); e=uniform_filter1d(np.minimum(e,1),w); return np.clip(x*e[:,None],-.89,.89)
def save(x,f): x=x.copy(); x[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-',f],input=x.astype(np.float32).tobytes(),check=True)
mus=M/1.0000*.74; fx=X*.54
save(lim(mus*g[:,None]+fx),'mix.wav'); save(lim(fx*1.25),'sfx.wav'); r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); print('RMS lagu',round(r(mus),1),'SFX',round(r(fx),1),'puncak jumlah',round(np.abs(mus*g[:,None]+fx).max(),2))
