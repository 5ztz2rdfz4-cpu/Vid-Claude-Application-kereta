import sys, json, numpy as np, torch, soundfile as sf, scipy.signal as ss
from transformers import Wav2Vec2ForCTC, AutoTokenizer, AutoFeatureExtractor
torch.set_num_threads(3)
M="/root/.cache/huggingface/hub/models--MahmoudAshraf--mms-300m-1130-forced-aligner/snapshots/49402e9577b1158620820667c218cd494cc44486"
tok=AutoTokenizer.from_pretrained(M); model=Wav2Vec2ForCTC.from_pretrained(M).eval()
# (display, spoken-romanized)
WORDS=[('Bayangkan,', 'bayangkan'), ('gaji', 'gaji'), ('korang', 'korang'), ('sama', 'sama'), ('RM2,000', 'ringgit dua ribu'), ('tapi', 'tapi'), ('ambil', 'ambil'), ('kereta', 'kereta'), ('lain-lain', 'lain lain.'), ('Siapa', 'siapa'), ('yang', 'yang'), ('betul?', 'betul'), ('Ini', 'ini'), ('Amir,', 'amir'), ('seorang', 'seorang'), ('bujang,', 'bujang'), ('kerja', 'kerja'), ('tengah', 'tengah'), ('KL.', 'kel el'), ('Dia', 'dia'), ('ambil', 'ambil'), ('Axia.', 'aksia'), ('Kecil,', 'kecil'), ('senang', 'senang'), ('parking,', 'parking'), ('bulanan', 'bulanan'), ('pun', 'pun'), ('murah.', 'murah'), ('Yang', 'yang'), ('ni', 'ni'), ('pula', 'pula'), ('Hafiz.', 'hafiz'), ('Dia', 'dia'), ('dah', 'dah'), ('kahwin,', 'kahwin'), ('kampung', 'kampung'), ('pula', 'pula'), ('jauh.', 'jauh'), ('Dia', 'dia'), ('ambil', 'ambil'), ('Saga', 'saga'), ('MC3,', 'em si tri'), ('kereta', 'kereta'), ('sedan,', 'sedan'), ('boot', 'but'), ('berasingan,', 'berasingan'), ('lagi', 'lagi'), ('selesa', 'selesa'), ('nak', 'nak'), ('jalan', 'jalan'), ('jauh.', 'jauh'), ('Dua-dua', 'dua dua'), ('sebenarnya', 'sebenarnya'), ('betul.', 'betul'), ('Kereta', 'kereta'), ('yang', 'yang'), ('paling', 'paling'), ('terbaik', 'terbaik'), ('ialah', 'ialah'), ('kereta', 'kereta'), ('yang', 'yang'), ('ngam', 'ngam'), ('dengan', 'dengan'), ('kehidupan', 'kehidupan'), ('kau.', 'kau'), ('Bukan', 'bukan'), ('ikut', 'ikut'), ('pilihan', 'pilihan'), ('member.', 'member'), ('Jadi,', 'jadi'), ('cuba', 'cuba'), ('korang', 'korang'), ('komen', 'komen'), ('kat', 'kat'), ('bawah.', 'bawah'), ('Axia', 'aksia'), ('ataupun', 'ataupun'), ('Saga?', 'saga'), ('Meh', 'meh'), ('saya', 'saya'), ('tolong,', 'tolong'), ('kita', 'kita'), ('buat', 'buat'), ('semak', 'semak'), ('kelayakan.', 'kelayakan')]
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
