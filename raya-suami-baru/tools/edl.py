import json, sys, numpy as np, soundfile as sf
W=sys.argv[1]
START,END=0.85,59.80
CUTS=[(3.66,4.62),(6.66,7.62),(11.56,12.24),(13.12,13.82),(15.22,15.56),(17.54,18.14),(20.72,21.98),
      (24.66,25.40),(26.58,27.90),(31.10,31.58),(34.00,34.86),(38.30,38.62),(39.98,40.66),(41.72,42.22),
      (45.92,46.38),(48.48,48.70),(50.22,52.42),(58.56,58.86)]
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
x,sr=sf.read(f"{W}/voice_clean.wav")
fade=int(0.012*sr); parts=[]
for k0,k1 in keeps:
    seg=x[int(k0*sr):int(k1*sr)].copy(); r=np.linspace(0,1,fade)
    seg[:fade]*=r; seg[-fade:]*=r[::-1]; parts.append(seg)
y=np.concatenate(parts)
sf.write(f"{W}/voice_edit.wav",y,sr,subtype="PCM_24")
words=json.load(open(f"{W}/words_aligned.json"))
cut_words=[]
out=[]
for w in words:
    inside=any(c0<=w["start"]<c1 for c0,c1 in CUTS)
    if inside: cut_words.append(w["text"]); continue
    out.append({**w,"start":round(m(w["start"]),3),"end":round(m(w["end"]),3)})
json.dump(out,open(f"{W}/words_out.json","w"),ensure_ascii=False,indent=0)
print("dropped:",cut_words); print("voice length",len(y)/sr)
json.dump({"keeps":keeps},open(f"{W}/edl.json","w"))
