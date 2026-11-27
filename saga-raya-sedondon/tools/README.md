# Pipeline scripts (audio + captions + logo layers)

These made the assets in `../assets`. Source files (raw `IMG_1201.MOV`, photos, logos) live in Google Drive, not in git.

1. `transcribe.py` – Whisper large-v3 (faster-whisper) transcript of the raw voice.
2. `denoise.py` – spectral noise reduction using a noise profile from silent gaps; then ffmpeg chain:
   `highpass 75 → EQ (+1.5 dB @180, −3 dB @350, +3 dB @3.2k, +2.5 dB shelf @9k) → de-esser → compressor 3.2:1 → soft gate → limiter → loudnorm −15 LUFS`.
3. `align.py` + `words.py` – CTC forced alignment (wav2vec2 Indonesian/Malay) for exact word timings.
4. `edl.py` – cuts (tightened pauses, removed "Korang boleh tengok" and the extra "Jadi,") → `voice.wav` + `words.json`.
5. `captions.py` + `captions.tpl.html` – builds `compositions/captions.html` (karaoke captions).
6. `logo.py` – splits the Salam Automobile logo into transparent layers for the closing animation.
7. `musicgen.py` – MusicGen-small background music candidates; candidate 2 looped on a 16-beat boundary, EQ'd and side-chain ducked under the voice → `bgm.wav`.
