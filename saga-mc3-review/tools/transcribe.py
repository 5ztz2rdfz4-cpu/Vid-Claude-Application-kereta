import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=4)
res={}
for f in sys.argv[3:]:
    import soundfile as sf; a,_=sf.read(f,dtype="float32"); a=a if a.ndim==1 else a.mean(1)
    segs, info = m.transcribe(a, language="ms", word_timestamps=True, beam_size=5,
        initial_prompt="Salam Automobile. Proton Saga. Kereta, bayaran bulanan, deposit, loan, Raya.")
    out=[]
    print("==",f,flush=True)
    for s in segs:
        print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
        out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end} for w in s.words]})
    res[f]=out
json.dump(res, open(sys.argv[1],"w"), ensure_ascii=False, indent=1)
