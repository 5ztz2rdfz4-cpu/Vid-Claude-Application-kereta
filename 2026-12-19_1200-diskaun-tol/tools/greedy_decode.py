import numpy as np, torch, soundfile as sf, scipy.signal as ss
from transformers import Wav2Vec2ForCTC, AutoTokenizer
M="MahmoudAshraf/mms-300m-1130-forced-aligner"
tok=AutoTokenizer.from_pretrained(M); model=Wav2Vec2ForCTC.from_pretrained(M).eval()
x,sr=sf.read('voice_clean.wav'); x16=ss.resample_poly(x,16000,sr).astype(np.float32); x16=(x16-x16.mean())/(x16.std()+1e-7)
with torch.inference_mode(): ids=model(torch.from_numpy(x16)[None]).logits[0].argmax(-1).numpy()
inv={v:k for k,v in tok.get_vocab().items()}; fd=len(x16)/16000/len(ids)
out=[];prev=None
for t,i in enumerate(ids):
    if i!=prev and inv[i]!='<blank>': out.append((t*fd,inv[i]))
    prev=i
line="";t0=None
for t,c in out:
    if t0 is None: t0=t
    line+=c
    if len(line)>60 and c==' ' : print(f"{t0:6.2f} {line}"); line="";t0=None
print(f"{t0:6.2f} {line}")
