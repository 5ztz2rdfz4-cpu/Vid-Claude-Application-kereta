# Pipeline scripts: Saga MC3 fakta bahagian 2

Source recording `IMG_2045.MOV` (voice only, black picture, 55.7 s) and the Saga photo `IMG_2046.JPG`
are in the user's Drive folder; they are not stored in git.

1. `transcribe.py raw16.wav large-v3 out.json`: Whisper large-v3 (feed 16 kHz audio).
2. `denoise.py raw48.wav voice_dn.wav`: spectral noise reduction, noise profile taken automatically from the quietest gaps;
   then `highpass=85, lowpass=14k, EQ -3 dB @250 / +3 dB @3.2k / +1.5 dB high shelf, deesser, acompressor 3.5:1,
   agate, alimiter, loudnorm -15 LUFS` → `voice_clean.wav`.
3. `greedy_decode.py`: MMS CTC character decode, used to hear how numbers were spoken (satu/kedua/…, "kilometer").
4. `align.py voice_clean.wav words_raw.py raw_words.json`: forced alignment on the raw track to place cut points.
5. `edl.py voice_clean.wav voice.wav 0.14 1.07`: keep-list (dropped "yang saya nak share dengan korang",
   "Model Proton akan datang pun guna platform ni", "Untuk Saga MC3 ni,", "Jangan teka, jom semak"),
   pauses tightened to 0.14 s, tempo 1.07× → `voice.wav` (36.77 s).
6. `align.py voice.wav words_cut.py words.json`: word times on the final track → `assets/audio/words.json`.
7. `captions.py` + `captions.tpl.html` → `compositions/captions.html` (karaoke; 4AT/Standard/Executive blue, "tak tahu"/"bukan 1,000" red).
8. `musicgen.py facebook/musicgen-small mg 24 "<prompt>"` (candidate 0) → `bgm_loop.py` 39.9 s → EQ −4 dB @2.8k, −2 dB @1.2k,
   loudnorm −20 → `duck.py ... -1.5` → `bgm.wav`.
9. `build_index.py .`: writes `index.html` (scene timings + all SFX cues; adds `fx_head.css`).
10. Car cut-out: `cutout.py` (BiRefNet ONNX). The wireframe `saga_mc3_wire.png` comes from Canny edges of the cut-out.
Set HF_HUB_DISABLE_XET=1 for Hugging Face downloads.
