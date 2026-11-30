import json, numpy as np, soundfile as sf
START,END=1.54,38.30
SIL=[(5.56,6.17,.34),(8.26,8.67,.28),(10.07,10.43,.24),(12.16,12.60,.28),(14.72,15.01,.24),(16.69,17.03,.28),
     (19.41,19.76,.26),(23.12,23.57,.26),(24.63,25.03,.26),(26.22,26.80,.32),(29.40,29.91,.28),(32.31,32.81,.34)]
CUTS=[]
for a,b,keep in SIL:
    c=(b-a-keep)/2
    if c>0.01: CUTS.append((round(a+c,3),round(b-c,3)))
keeps=[];a=START
for c0,c1 in CUTS: keeps.append((a,c0)); a=c1
keeps.append((a,END))
def m(t):
    o=0
    for k0,k1 in keeps:
        if t<k0: return o
        if t<=k1: return o+(t-k0)
        o+=k1-k0
    return o
x,sr=sf.read("voice_clean.wav")
fade=int(0.015*sr); parts=[]
for k0,k1 in keeps:
    seg=x[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
y=np.concatenate(parts)
fo=int(0.25*sr); y[-fo:]*=np.linspace(1,0,fo)
sf.write("voice_edit.wav",y,sr,subtype="PCM_24")
json.dump({"keeps":keeps},open("edl.json","w"))
print("cuts",CUTS); print("voice length",len(y)/sr)
