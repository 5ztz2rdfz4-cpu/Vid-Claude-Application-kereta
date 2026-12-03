# Tighten pauses: find quiet runs (< -40 dB, 10 ms frames) in the cleaned voice, shrink each to
# KEEP_IN (inside a sentence) or KEEP_END (after . ? ,-ends per transcript), crossfade the joins.
import json, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
x, sr = sf.read(sys.argv[1]); tr = json.load(open(sys.argv[2]))
START, END, KEEP_IN, KEEP_END = 0.38, 40.62, 0.17, 0.27
h = int(0.01*sr)
db = 20*np.log10(np.sqrt(uniform_filter1d(x**2, h)[::h])+1e-9)
q = db < -40
ends = [w["e"] for s in tr for w in s["words"] if w["w"].strip()[-1:] in ".?"]
runs=[]; i=0
while i < len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        a,b=i/100,j/100
        if b-a>=0.22 and a>START and b<END: runs.append((a,b))
        i=j
    else: i+=1
cuts=[]
for a,b in runs:
    keep = KEEP_END if any(a-0.35<=e<=b+0.1 for e in ends) else KEEP_IN
    c=(b-a-keep)/2
    if c>0.02: cuts.append((round(a+c,3),round(b-c,3)))
keeps=[];a=START
for c0,c1 in cuts: keeps.append((a,c0)); a=c1
keeps.append((a,END))
fade=int(0.012*sr); parts=[]
for k0,k1 in keeps:
    seg=x[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
y=np.concatenate(parts); fo=int(0.2*sr); y[-fo:]*=np.linspace(1,0,fo)
sf.write(sys.argv[3], y, sr, subtype="PCM_24")
json.dump({"keeps":keeps}, open(sys.argv[4],"w"))
print(len(cuts),"cuts; voice", round(len(x)/sr,2), "->", round(len(y)/sr,2))
