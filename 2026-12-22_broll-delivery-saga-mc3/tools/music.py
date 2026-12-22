import numpy as np,sys,scipy.io.wavfile as w,scipy.signal as sg
S=sys.argv[1]; sr,x=w.read(f"{S}/ref/ref1.wav"); x=x.astype(np.float64)/32768
sf=lambda p:w.read(p)
LAG=8.3479; DROP=1.801; BEAT=LAG/16; bar=BEAT*4
m=x.mean(1)
# refine lag near joint
def lag(t):
    a=m[int((t-.6)*sr):int((t+.6)*sr)]; best=(-9,0)
    for d in range(-300,301):
        o=int((t-.6-LAG)*sr)+d; b=m[o:o+a.size]; c=(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())
        if c>best[0]: best=(c,d)
    return best
J=DROP+6*bar-.012   # just before downbeat
c,d=lag(J); print('joint corr',c,d)
j=int(J*sr); back=int((J-LAG)*sr)+d; end=int(16.405*sr)
seg=[x[:j],x[back:back+(j-back)],x[back:end]]
cf=int(.010*sr); out=seg[0].copy()
for i,s in enumerate(seg[1:],1):
    pre=x[back-cf:back]; r=np.linspace(0,1,cf)[:,None]
    out[-cf:]=out[-cf:]*np.sqrt(1-r)+pre*np.sqrt(r); out=np.vstack([out,s])
N=int(33.6*sr); o=np.zeros((N,2)); n=min(N,len(out)); o[:n]=out[:n]
print('music len',len(out)/sr,'expect',DROP+15*bar)
# gentle fade at end
f=int(.35*sr); o[n-f:n]*=np.linspace(1,0,f)[:,None]
g=10**(-1.5/20)/np.abs(o).max(); print('gain',g); o*=min(g,1.0)
w.write(f"{S}/hf/assets/music.wav",sr,(o*32767).astype(np.int16))
mm=np.abs(o.mean(1)); print([round(float(np.sqrt((o[int((DROP+k*bar)*sr):int((DROP+(k+1)*bar)*sr)]**2).mean())),3) for k in range(15)])
