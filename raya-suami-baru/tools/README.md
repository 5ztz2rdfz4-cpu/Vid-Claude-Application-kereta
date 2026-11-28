# Pipeline scripts (audio + captions + logo layers)

These made the assets in `../assets`. Source files (raw `IMG_1270.MOV`, photos `IMG_1271.JPG`/`IMG_1273.PNG`, logos) live in Google Drive, not in git.

1. `transcribe.py` – Whisper large-v3 (faster-whisper) transcript of the raw voice.
2. `denoise.py` – spectral noise reduction using a noise profile from silent gaps; then ffmpeg chain:
   `highpass 75 → EQ (+1.5 dB @180, −3 dB @350, +3 dB @3.2k, +2.5 dB shelf @9k) → de-esser → compressor 3.2:1 → soft gate → limiter → loudnorm −15 LUFS`.
3. `align.py` + `words.py` – CTC forced alignment (wav2vec2 Indonesian/Malay) for exact word timings.
4. `edl.py` – cuts (every long pause tightened to ~0.35–0.45 s) → `voice.wav` + `words.json`.
5. `captions.py` + `captions.tpl.html` – builds `compositions/captions.html` (karaoke captions).
6. `logo.py` – splits the Salam Automobile logo into transparent layers for the closing animation.
7. `musicgen.py` – MusicGen-small background music candidates (3 prompts); candidate 0 chosen.
8. `bgm_loop.py` – loops it on a 32-beat boundary to 48 s with a tail fade; then ffmpeg EQ (−4 dB @2.8k for voice space) + loudnorm −20 LUFS.
9. `duck.py` – −9 dB envelope duck under the voice (fast attack, slow release) → `bgm.wav`.
