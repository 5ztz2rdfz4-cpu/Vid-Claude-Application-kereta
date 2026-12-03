# Pipeline scripts (audio + captions + scenes + index)

Source recording `IMG_1720.MOV` (voice only, black picture) and the Axia / Saga photos come from the user's Drive
folder; the MOV is not stored in git. Car photos: `assets/img/axia_src.png`, `assets/img/saga_src.png`.

1. `transcribe.py` – Whisper large-v3 (faster-whisper) transcript of the raw voice (feed it 16 kHz audio).
2. `denoise.py` – spectral noise reduction (noise profile from the quiet gaps) + ffmpeg EQ/de-ess/compress/limit, −15 LUFS.
   Gap noise −46 dB → −59…−78 dB; voice RMS −22 → −15.5 dB.
3. `edl.py` – tightens every pause (< −40 dB runs) to 0.17 s inside a sentence / 0.27 s after a full stop → `voice.wav`
   (41.3 → 35.6 s, no lines dropped).
4. `align.py` – CTC forced alignment (MMS-300m forced aligner) → `assets/audio/words.json` ("RM2,000" timing hand-fixed).
5. `captions.py` + `captions.tpl.html` – builds `compositions/captions.html` (karaoke captions).
6. `musicgen.py` – MusicGen-small, 3 candidates; candidate 0 (upbeat corporate pop, plucked synth, 110 BPM) chosen.
7. `bgm_loop.py` – loops it on a 32-beat boundary to 39.9 s; ffmpeg EQ (−4 dB @2.8k for voice space) + loudnorm −20 LUFS.
8. `duck.py` – −9 dB duck under the voice, bed level −1.5 dB → `bgm.wav`.
9. `persona.py` – writes the matching `amir.html` / `hafiz.html` persona scenes.
10. `build_index.py` – writes `index.html` (scene timings + all SFX cues).
11. `logo.py` – (house template) splits the Salam Automobile logo into layers for the closing animation.
Axia cut-out: white background removed by border flood-fill (`assets/img/axia_cut.png`).
