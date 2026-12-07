# Explicit EDL on the cleaned raw voice, then tighten pauses inside kept ranges, then mild tempo.
import json, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
x, sr = sf.read(sys.argv[1] if len(sys.argv)>1 else '../voice_clean.wav')
# raw ranges kept (boundaries sit in pauses or energy dips)
KEEPS = [(0.92,5.62),          # Gear 4AT. Gear CVT. Apa beza kedua gear ni?
         (5.95,8.75),          # Kalau 4AT, dia ada gear tetap.   (drop: Kau boleh rasa ... 1, 2, 3, 4.)
         (15.50,25.15),        # Tapi kalau CVT ni pula ... lebih jimat minyak.   (drop: Sebagai contoh,)
         (26.27,42.25),        # Axia dengan Myvi ... D-CVT. Bezza ... 4AT. Kalau Saga MC3 ... gear CVT.
         (46.38,53.40)]        # (drop: Jadi korang geng mana satu?) Nak semak varian ... A sampai Z.
fade=int(0.012*sr); parts=[]; seglog=[]
for k0,k1 in KEEPS:
    seg=x[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
y=np.concatenate(parts)
# tighten pauses in the joined track
h=int(0.01*sr)
db=20*np.log10(np.sqrt(uniform_filter1d(y**2,h)[::h])+1e-9)
q=db<-31; runs=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=20 and i>0 and j<len(q): runs.append((i/100,j/100))
        i=j
    else: i+=1
KEEP_P=0.17
cuts=[]
for a,b in runs:
    c=(b-a-KEEP_P)/2
    if c>0.02: cuts.append((a+c,b-c))
keeps=[];a=0.0
for c0,c1 in cuts: keeps.append((a,c0)); a=c1
keeps.append((a,len(y)/sr))
parts=[]
for k0,k1 in keeps:
    seg=y[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
z=np.concatenate(parts); fo=int(0.15*sr); z[-fo:]*=np.linspace(1,0,fo)
z=np.concatenate([np.zeros(int(0.10*sr)), z])  # tiny lead-in
sf.write('voice_cut.wav', z, sr, subtype="PCM_24")
print(len(cuts),'pause cuts;', round(len(y)/sr,2),'->',round(len(z)/sr,2))
