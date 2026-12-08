# usage: edl.py in.wav out.wav keep_pause tempo  (KEEPS edited below; raw times)
import sys, json, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
x, sr = sf.read(sys.argv[1])
KEEPS = [(0.54,3.32),    # Ramai yang ingat Axia ni kereta murah yang biasa je.
         (3.70,5.58),    # Tapi kau tunggu sampai poin nombor 5.
         (5.90,10.48),   # Satu, Axia ada guna gear auto D-CVT, bukan 4AT.
         (10.84,17.02),  # Kedua, enjin dia pakai 3 silinder, 1.0 liter, menjanakan 67 HP.
         (17.38,21.46),  # Ketiga, untuk varian SE dan AV dah ada eco idle.
         (21.72,24.70),  # Bila berhenti dekat traffic light, enjin akan mati sendiri.
         (25.57,27.94),  # keempat, mengikut angka rasmi Perodua,  (drop: Yang)
         (28.08,32.49),  # untuk fuel consumption boleh sampai 27.4 km seliter.
         (33.23,35.51),  # yang nombor 5, sehingga Oktober,  (drop: Dan)
         (35.91,39.93),  # Axia adalah kereta ketiga paling laris di Malaysia untuk tahun ni.
         (40.35,42.97),  # Korang cuba teka, siapa kereta jatuh nombor 1?
         (43.31,45.32)]  # Comment kat bawah, esok aku jawab.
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
