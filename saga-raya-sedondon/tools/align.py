import sys, json, numpy as np, torch, soundfile as sf
sys.path.insert(0, sys.argv[3]); from words import WORDS
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
torch.set_num_threads(4)
mdir=sys.argv[1]; proc=Wav2Vec2Processor.from_pretrained(mdir); model=Wav2Vec2ForCTC.from_pretrained(mdir).eval()
x,sr=sf.read(sys.argv[2]); 
if x.ndim>1: x=x.mean(1)
import scipy.signal as ss
x16=ss.resample_poly(x,1,3).astype(np.float32) if sr==48000 else x.astype(np.float32)
with torch.inference_mode():
    iv=proc(x16,sampling_rate=16000,return_tensors="pt").input_values
    lp=torch.log_softmax(model(iv).logits[0],-1).numpy()
T=lp.shape[0]; fdur=len(x16)/16000/T; print("frames",T,"fdur",fdur)
vocab=proc.tokenizer.get_vocab(); blank=vocab["[PAD]"]; sep=vocab["|"]
tokens=[];wid=[]
for i,(disp,sp) in enumerate(WORDS):
    if i>0: tokens.append(sep); wid.append(-1)
    for ch in sp:
        tokens.append(vocab[ch]); wid.append(i)
N=len(tokens)
# CTC trellis (torchaudio tutorial style)
tr=np.full((T+1,N+1),-np.inf); tr[0,0]=0
tr[1:,0]=np.cumsum(lp[:,blank])
for t in range(T):
    stay=tr[t,1:]+lp[t,blank]; move=tr[t,:-1]+lp[t,tokens]
    tr[t+1,1:]=np.maximum(stay,move)
# backtrack
j=N; t=T; path=[]
while j>0 and t>0:
    stay=tr[t-1,j]+lp[t-1,blank]; move=tr[t-1,j-1]+lp[t-1,tokens[j-1]]
    if move>stay: path.append((j-1,t-1)); j-=1
    else: pass
    t-=1
path=path[::-1]
starts={};ends={}
for ti,(j,t) in enumerate(path):
    w=wid[j]
    if w<0: continue
    starts.setdefault(w,t); ends[w]=t+1
out=[]
for i,(disp,sp) in enumerate(WORDS):
    s=starts[i]*fdur; e=ends[i]*fdur
    out.append({"id":f"w{i}","text":disp,"start":round(s,3),"end":round(e,3)})
json.dump(out,open(sys.argv[4],"w"),ensure_ascii=False,indent=0)
for o in out: print(f"{o['start']:6.2f} {o['end']:6.2f} {o['text']}")
