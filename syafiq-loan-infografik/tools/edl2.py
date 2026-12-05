# Explicit EDL on the cleaned raw voice, then tighten pauses inside kept ranges, then mild tempo.
import json, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
x, sr = sf.read('../voice_clean.wav')
# raw ranges kept (boundaries sit in pauses or energy dips)
KEEPS = [(0.92,2.25),          # Bayangkan, ini Syafiq.   (needs end of Syafiq at 2.99)
]
KEEPS = [(0.92,3.06),          # Bayangkan, ini Syafiq.
         (4.90,8.45),          # Gaji dia pun besar. RM5,000 sebulan.
         (8.62,13.50),         # Tapi kenapa bila dia apply kereta, loan dia kena reject?
         (15.21,19.40),        # kawan dia lagi seorang ni gaji kecil daripada dia. RM2,800.
         (19.42,21.62),        # Tapi lepas loan kereta.
         (25.13,27.72),        # Syafiq ni dia punya komitmen dah tinggi.
         (27.76,30.85),        # Ada personal loan, ada credit card,
         (31.60,34.16),        # dia pernah ada record late payment dengan pihak bank.
         (35.55,39.10),        # dia baru tukar kerja dan belum dapat confirmation lagi.
         (40.95,45.20),        # gaji besar ni sebenarnya tak menentukan kelulusan korang semata-mata.
         (45.30,47.40),        # Semak dulu sebelum apply.
         (47.45,51.62)]        # Komen semak kat bawah sekarang. Kita akan guide korang daripada A sampai Z.
fade=int(0.012*sr); parts=[]; seglog=[]
for k0,k1 in KEEPS:
    seg=x[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
y=np.concatenate(parts)
# tighten pauses in the joined track
h=int(0.01*sr)
db=20*np.log10(np.sqrt(uniform_filter1d(y**2,h)[::h])+1e-9)
q=db<-40; runs=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=20 and i>0 and j<len(q): runs.append((i/100,j/100))
        i=j
    else: i+=1
KEEP_P=0.19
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
