# Pipeline scripts

Source recording `IMG_1966.MOV` (voice only, black picture, 53.4 s) is in the user's Drive folder; not stored in git.
Car photos (Axia, Myvi, Bezza, Saga) were supplied by the user in chat; cut-outs are in `assets/cars/`.

1. `transcribe.py` – Whisper large-v3 transcript (feed 16 kHz audio).
2. `denoise.py raw48.wav voice_dn.wav` – spectral noise reduction from the quiet gaps; then
   `highpass=85, lowpass=14k, EQ -3 dB @250 / +3 dB @3.2k / +1.5 dB high shelf, deesser, acompressor 3.5:1,
   agate, alimiter, loudnorm -15 LUFS` → `voice_clean.wav`.
3. `edl2.py voice_clean.wav` – explicit keep-list (dropped: the noisy lead-in, "Kau boleh rasa … 1, 2, 3, 4",
   "Sebagai contoh", "Jadi korang geng mana satu? 4AT ke CVT?"), pauses tightened → `voice.wav` (36.85 s).
4. `run_align_cut.py` (+ `aligner.py`, `words_cut.py`) – MMS-300m CTC forced alignment → `assets/audio/words.json`.
5. `captions.py` + `captions.tpl.html` → `compositions/captions.html` (karaoke; 4AT words blue, CVT words gold).
6. `musicgen.py` (musicgen-small, candidate 1) → `bgm_loop.py` 39.4 s → EQ −4 dB @2.8k + loudnorm −20 → `duck.py ... -1.5` → `bgm.wav`.
7. `build_index.py <dir with template index.html>` – writes `index.html` (scene timings + all SFX cues).
8. Car cut-outs: BiRefNet via `onnx-community/BiRefNet-ONNX` + onnxruntime (no trust_remote_code needed);
   run one image per process, the model needs a few GB of RAM.
Set HF_HUB_DISABLE_XET=1 for Hugging Face downloads.
