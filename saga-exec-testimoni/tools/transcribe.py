# Whisper large-v3 (faster-whisper) word-level transcript of the raw clip. Feed 16 kHz mono audio:
#   ffmpeg -i RAW.mov -vn -ac 1 -ar 16000 a16.wav && python3 tools/transcribe.py a16.wav tools/transcript.json
import sys, json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel

m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
aud, _ = sf.read(sys.argv[1])
segs, _ = m.transcribe(aud.astype(np.float32), language="ms", word_timestamps=True, beam_size=5, vad_filter=False,
                       initial_prompt="Salam Automobile. Proton Saga. Kereta, customer, review, delivery, TikTok.")
out = []
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
    out.append({"start": s.start, "end": s.end, "text": s.text,
                "words": [{"w": w.word, "s": w.start, "e": w.end} for w in s.words]})
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
