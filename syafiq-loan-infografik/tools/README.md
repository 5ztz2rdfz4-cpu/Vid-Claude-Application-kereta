# Pipeline scripts

Source recording `IMG_1938.MOV` (voice only, black picture, 52 s) is in the user's Drive folder; not stored in git.

1. `transcribe.py` – Whisper large-v3 transcript (feed 16 kHz audio) → `transcript_raw.json`.
2. `denoise.py raw48.wav voice_dn.wav` – spectral noise reduction from the quiet gaps; then the ffmpeg chain in the
   template comment (highpass, EQ, de-ess, compressor, gate, limiter, loudnorm −15 LUFS) → `voice_clean.wav`.
3. `edl2.py` – explicit keep-list on `voice_clean.wav` (filler lines removed), pause tightening → `voice.wav` (38.2 s).
4. `run_align_cut.py` (+ `aligner.py`, `words_cut.py`) – MMS-300m CTC forced alignment → `assets/audio/words.json`.
5. `captions.py` + `captions.tpl.html` → `compositions/captions.html` (karaoke, ends before the logo closing).
6. `musicgen.py` (candidate 0) → `bgm_loop.py` 39.9 s → EQ −4 dB @2.8k + loudnorm −20 → `duck.py ... -1.5` → `bgm.wav`.
7. `build_index.py <dir with template index.html>` – writes `index.html` (scene timings + all SFX cues).
8. `logo.py` – (house template) Salam Automobile logo layers for the closing.
Set HF_HUB_DISABLE_XET=1 for Hugging Face downloads.
