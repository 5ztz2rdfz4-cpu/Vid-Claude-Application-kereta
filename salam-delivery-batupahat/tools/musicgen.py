import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
model_id, prompt, out, total = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
torch.manual_seed(int(sys.argv[5]) if len(sys.argv)>5 else 7)
torch.set_num_threads(4)
proc = AutoProcessor.from_pretrained(model_id)
model = MusicgenForConditionalGeneration.from_pretrained(model_id)
sr = model.config.audio_encoder.sampling_rate
fr = model.config.audio_encoder.frame_rate
inp = proc(text=[prompt], padding=True, return_tensors="pt")
audio = model.generate(**inp, do_sample=True, guidance_scale=3.0, max_new_tokens=int(29*fr))[0].numpy()  # (ch, n)
print("seed", audio.shape, flush=True)
while audio.shape[-1] < total*sr:
    ctx = audio[..., -int(10*sr):]
    inp = proc(text=[prompt], audio=[ctx.squeeze() if ctx.shape[0]==1 else ctx], sampling_rate=sr, padding=True, return_tensors="pt")
    new = model.generate(**inp, do_sample=True, guidance_scale=3.0, max_new_tokens=int(29*fr))[0].numpy()
    new = new[..., ctx.shape[-1]:]
    audio = np.concatenate([audio, new], axis=-1)
    print("len", audio.shape[-1]/sr, flush=True)
    sf.write(out, audio.T, sr)
sf.write(out, audio.T, sr)
print("done", out, audio.shape[-1]/sr)
