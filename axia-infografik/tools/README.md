# Pipeline scripts: Perodua Axia 5 fakta

Source recording `IMG_2198.MOV` (voice only, black picture, 45.9 s) and the Axia photo `IMG_0023.WEBP`
are in the user's Drive folder; they are not stored in git.

1. `transcribe.py raw16.wav large-v3 out.json`: Whisper large-v3 (feed 16 kHz audio).
2. `denoise.py raw48.wav voice_dn.wav`: spectral noise reduction, noise profile from the quietest gaps;
   then `highpass=85, lowpass=14k, EQ -3 dB @250 / +3 dB @3.2k / +1.5 dB high shelf, deesser, acompressor 3.5:1,
   agate, alimiter, loudnorm -15 LUFS` → `voice_clean.wav`.
3. `greedy_decode.py`: MMS CTC character decode; confirmed "bukan 4AT" (Whisper heard "480") and "SE dan AV".
4. `align.py voice_clean.wav words_raw.py raw_words.json`: forced alignment on the raw track to place cut points.
5. `edl.py voice_clean.wav voice.wav 0.14 1.08`: keep-list (dropped filler "Yang" before "keempat" and "Dan"
   before "yang nombor 5"), pauses tightened to 0.14 s, tempo 1.08× → `voice.wav` (35.23 s).
6. `align.py voice.wav words_cut.py words.json`: word times on the final track → `assets/audio/words.json`.
7. `captions.py` + `captions.tpl.html` → `compositions/captions.html` (karaoke; key specs gold, "bukan 4AT"/"biasa je" red).
8. `musicgen.py facebook/musicgen-small mg 24 "<prompt>"` (candidate 0, 117 bpm) → looped on beats 18–34 (steady section)
   to 39.9 s → EQ −4 dB @2.8k, −2 dB @1.2k, loudnorm −20 → `duck.py ... -1.5` → `bgm.wav`.
9. `build_index.py .`: writes `index.html` (scene timings + all SFX cues; risers use data-media-start so the build-up is audible).
10. Car cut-out: `cutout.py` (BiRefNet ONNX) → `assets/cars/axia.png`.
Set HF_HUB_DISABLE_XET=1 for Hugging Face downloads.

Scenes: hook 0 · gear (D-CVT vs 4AT) 4.30 · enjin (3 silinder 1.0L 67 hp) 8.28 · ecoidle (SE & AV) 13.46 ·
jimat (27.4 km/L) 19.64 · laris (no. 3, #1/#2 hidden) 25.68 · cta (siapa no. 1?) 31.31 · outro logo 35.9–39.9.
