import json, sys, numpy as np, soundfile as sf
W=sys.argv[1]
START,END=0.30,64.40
CUTS=[(9.75,10.25),(12.70,13.05),(15.25,15.60),(17.95,18.32),(20.80,22.25),(28.50,28.75),(31.88,32.15),
      (35.15,35.50),(37.85,38.08),(40.42,40.90),(43.45,43.70),(48.00,48.40),(49.32,49.52),(54.05,55.45),(59.25,59.58)]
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
