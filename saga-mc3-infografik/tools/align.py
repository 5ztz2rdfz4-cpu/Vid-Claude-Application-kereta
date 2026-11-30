import sys, json, numpy as np, torch, soundfile as sf, scipy.signal as ss
from transformers import Wav2Vec2ForCTC, AutoTokenizer, AutoFeatureExtractor
torch.set_num_threads(3)
M="/root/.cache/huggingface/hub/models--MahmoudAshraf--mms-300m-1130-forced-aligner/snapshots/49402e9577b1158620820667c218cd494cc44486"
tok=AutoTokenizer.from_pretrained(M); model=Wav2Vec2ForCTC.from_pretrained(M).eval()
# (display, spoken-romanized)
WORDS=[("Gaji","gaji"),("RM2,500","ringgit dua ribu lima ratus"),("ni","ni"),("lepas","lepas"),("ke","ke"),("nak","nak"),("apply","aplai"),("Saga","saga"),("MC3?","em si tri"),
("Aina","aina"),("selalu","selalu"),("skip","skip"),("video","video"),("pasal","pasal"),("kereta.","kereta"),
("Dia","dia"),("dah","dah"),("putuskan","putuskan"),("sendiri,","sendiri"),("gaji","gaji"),("aku","aku"),("ni","ni"),("tak","tak"),("cukup.","cukup"),
("Setahun","setahun"),("dia","dia"),("tunggu","tunggu"),("ulang-alik","ulang alik"),("naik","naik"),("bas,","bas"),("tak","tak"),("pernah","pernah"),("sekali","sekali"),("pun","pun"),("dia","dia"),("tanya.","tanya"),
("Padahal","padahal"),("bank","bank"),("bukan","bukan"),("tengok","tengok"),("gaji","gaji"),("je,","je"),("bank","bank"),("tengok","tengok"),("juga","juga"),("tiga","tiga"),("benda","benda"),("lain.","lain"),
("Gaji","gaji"),("bersih,","bersih"),("komitmen","komitmen"),("bulanan,","bulanan"),("rekod","rekod"),("bayaran","bayaran"),("kau.","kau"),
("Ramai","ramai"),("yang","yang"),("sebenarnya","sebenarnya"),("ingat","ingat"),("dia","dia"),("tak","tak"),("layak,","layak"),("tapi","tapi"),("sebenarnya","sebenarnya"),("tak","tak"),("pernah","pernah"),("nak","nak"),("semak.","semak"),
("Korang","korang"),("komen","komen"),("SAGA","saga"),("kat","kat"),("bawah","bawah"),("sekarang,","sekarang"),("aku","aku"),("tolong","tolong"),("korang","korang"),("kita","kita"),("buat","buat"),("semak","semak"),("kelayakan","kelayakan"),("percuma.","percuma")]
x,sr=sf.read(sys.argv[1]); x=x.mean(1) if x.ndim>1 else x
x16=ss.resample_poly(x,1,3).astype(np.float32)
x16=(x16-x16.mean())/(x16.std()+1e-7)
with torch.inference_mode():
    lp=torch.log_softmax(model(torch.from_numpy(x16)[None]).logits[0],-1).numpy()
T=lp.shape[0]; fdur=len(x16)/16000/T
vocab=tok.get_vocab(); blank=vocab["<blank>"]
star=vocab.get("<star>")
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
out=[{"text":d,"start":round(starts[i]*fdur,3),"end":round(ends[i]*fdur,3)} for i,(d,sp) in enumerate(WORDS)]
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False,indent=0)
for o in out: print(f"{o['start']:6.2f} {o['end']:6.2f} {o['text']}")
