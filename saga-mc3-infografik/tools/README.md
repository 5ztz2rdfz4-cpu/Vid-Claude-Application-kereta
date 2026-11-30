# Pipeline scripts (audio + captions + index)

Source recording `IMG_1449.mov` (voice only, black picture) and the Saga photo were uploaded in chat, not stored in git.

1. `transcribe.py` – Whisper large-v3 (faster-whisper) transcript of the raw voice.
2. `denoise.py` – spectral noise reduction (−46 → −60 dB noise floor) + ffmpeg EQ/de-ess/compress/limit, −15 LUFS.
3. `edl.py` – cuts the opening "Hmm" (0–1.54 s) and tightens every long pause to ~0.24–0.34 s → `voice.wav` (39.1 → 33.4 s).
4. `align.py` – CTC forced alignment (MMS-300m forced aligner) on the edited voice → `assets/audio/words.json`.
5. `captions.py` + `captions.tpl.html` – builds `compositions/captions.html` (karaoke captions).
6. `musicgen.py` – MusicGen-small, 3 candidates; candidate 2 (light acoustic, ukulele/piano, 104 BPM) chosen.
7. `bgm_loop.py` – loops it on a 32-beat boundary to 39.6 s; ffmpeg EQ (−4 dB @2.8k for voice space) + loudnorm −20 LUFS.
8. `duck.py` – −9 dB duck under the voice, bed level −1.5 dB → `bgm.wav`.
9. `build_index.py` – writes `index.html` (scene timings + all SFX cues).
10. `logo.py` – (from the house template) splits the Salam Automobile logo into layers for the closing animation.
