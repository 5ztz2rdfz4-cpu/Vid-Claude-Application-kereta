import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.set_num_threads(4)
mdir, outp, secs = sys.argv[1], sys.argv[2], float(sys.argv[3])
prompts = sys.argv[4:]
proc = AutoProcessor.from_pretrained(mdir); model = MusicgenForConditionalGeneration.from_pretrained(mdir).eval()
sr = model.config.audio_encoder.sampling_rate
for i,p in enumerate(prompts):
    torch.manual_seed(1234+i)
    inp = proc(text=[p], padding=True, return_tensors="pt")
    with torch.inference_mode():
        a = model.generate(**inp, do_sample=True, guidance_scale=3.5, max_new_tokens=int(secs*50))
    a = a[0,0].numpy()
    sf.write(f"{outp}_{i}.wav", a, sr); print("wrote", f"{outp}_{i}.wav", len(a)/sr, flush=True)
