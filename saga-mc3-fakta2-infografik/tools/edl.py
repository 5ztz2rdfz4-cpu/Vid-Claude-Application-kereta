# usage: edl.py in.wav out.wav keep_pause tempo  (KEEPS edited below; raw times)
import sys, json, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
x, sr = sf.read(sys.argv[1])
KEEPS = [(0.96,5.25),    # Hari tu, ramai orang tengok video pasal 5 fakta Saga MC3.
         (5.45,7.31),    # Kali ni, ada lagi 5 fakta   (drop: yang saya nak share dengan korang)
         (8.98,11.47),   # dan nombor 5 tu paling ramai yang tak tahu.
         (11.85,19.70),  # Satu. Saga MC3 guna enjin baru 1.5 i-GT menjanakan 118 hp.
         (19.98,24.76),  # Kedua. Dia dibina atas platform AMA, platform Proton sendiri.  (drop: Model Proton akan datang pun guna platform ni.)
         (28.08,35.22),  # Tiga. ... CVT.
         (35.55,40.92),  # Keempat. Waranti ... km.
         (41.66,42.62),  # Dan yang kelima.   (drop: Untuk Saga MC3 ni,)
         (44.24,49.90),  # dia punya first service bukan 1,000 tapi 10,000 km yang pertama.
         (50.34,53.30)]  # Korang baru tahu yang nombor berapa? Cuba komen kat bawah.  (drop: Jangan teka, jom semak.)
KEEP_P=float(sys.argv[3]); TEMPO=float(sys.argv[4])
fade=int(0.012*sr)
def join(ranges, src, gap=0.0):
    parts=[]
    for k0,k1 in ranges:
        seg=src[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
        seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
        if gap: parts.append(np.zeros(int(gap*sr)))
    return np.concatenate(parts)
y=join(KEEPS,x)
h=int(0.01*sr)
db=20*np.log10(np.sqrt(uniform_filter1d(y**2,h)[::h])+1e-9)
q=db<-34; runs=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=int(KEEP_P*100)+3 and i>0 and j<len(q): runs.append((i/100,j/100))
        i=j
    else: i+=1
keeps=[];a=0.0
for r0,r1 in runs:
    keeps.append((a,r0+KEEP_P/2)); a=r1-KEEP_P/2
keeps.append((a,len(y)/sr))
z=join(keeps,y)
fo=int(0.12*sr); z[-fo:]*=np.linspace(1,0,fo)
sf.write('tmp_cut.wav', z, sr, subtype="PCM_24")
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp_cut.wav','-af',f'atempo={TEMPO}','-ar',str(sr),'-c:a','pcm_s24le',sys.argv[2]],check=True)
n=sf.info(sys.argv[2]).duration
print(len(runs),'pause cuts;', round(len(y)/sr,2),'->',round(len(z)/sr,2),'-> tempo',round(n,2))
