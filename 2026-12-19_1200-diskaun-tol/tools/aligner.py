import json, numpy as np, torch, soundfile as sf, scipy.signal as ss
from transformers import Wav2Vec2ForCTC, AutoTokenizer
torch.set_num_threads(4)
M="MahmoudAshraf/mms-300m-1130-forced-aligner"
_tok=_model=None
def align(path, WORDS, t0=0.0, t1=None):
    global _tok,_model
    if _model is None:
        _tok=AutoTokenizer.from_pretrained(M); _model=Wav2Vec2ForCTC.from_pretrained(M).eval()
    x,sr=sf.read(path); x=x.mean(1) if x.ndim>1 else x
    x=x[int(t0*sr): int(t1*sr) if t1 else None]
    x16=ss.resample_poly(x,16000,sr).astype(np.float32)
    x16=(x16-x16.mean())/(x16.std()+1e-7)
    with torch.inference_mode():
        lp=torch.log_softmax(_model(torch.from_numpy(x16)[None]).logits[0],-1).numpy()
    T=lp.shape[0]; fdur=len(x16)/16000/T
    vocab=_tok.get_vocab(); blank=vocab["<blank>"]
    tokens=[];wid=[]
    for i,(d,sp) in enumerate(WORDS):
        for ch in sp.replace(" ",""):
            if ch in vocab: tokens.append(vocab[ch]); wid.append(i)
    N=len(tokens)
    tr=np.full((T+1,N+1),-np.inf); tr[0,0]=0; tr[1:,0]=np.cumsum(lp[:,blank])
    for t in range(T):
        tr[t+1,1:]=np.maximum(tr[t,1:]+lp[t,blank], tr[t,:-1]+lp[t,tokens])
    j=N;t=T;path=[]
    while j>0 and t>0:
        if tr[t-1,j-1]+lp[t-1,tokens[j-1]] > tr[t-1,j]+lp[t-1,blank]: path.append((j-1,t-1)); j-=1
        t-=1
    starts={};ends={}
    for j,t in path[::-1]:
        w=wid[j]; starts.setdefault(w,t); ends[w]=t+1
    return [{"text":d,"start":round(t0+starts[i]*fdur,3),"end":round(t0+ends[i]*fdur,3)} for i,(d,sp) in enumerate(WORDS)]
