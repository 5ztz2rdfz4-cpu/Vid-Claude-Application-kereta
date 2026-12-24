# Pipeline (audio + plate blur + scenes + index)

Source: `copy_BA39FB2B-….mov` (58.8 s, 1080×1920 HEVC) and `IMG_0938.PNG` (handover photo → `assets/img/delivery.jpg`)
from the user's Google Drive folder. The raw MOV is not stored in git.

0. `transcribe.py` – faster-whisper large-v3 word transcript (16 kHz input) → `tools/transcript.json`.
1. `plates.py RAW.mov assets/video/footage.mp4` – CSRT-tracks the number plate (QDF ····) from 3 hand-placed key
   boxes and pixelate+blurs it on every frame (0–55.5 s). `--debug sheet.jpg` draws the tracked boxes instead.
   `footage.mp4` is ~98 MB, so it is git-ignored: run this first to re-render.
2. `edl.py RAW.mov` – denoise (noisereduce, profile from the clip's quietest frames) → EQ / de-ess / compressor /
   gate / limiter / −15 LUFS; cuts the 7 parts listed in `PARTS` (unneeded lines dropped, pauses > 0.30 s
   tightened to 0.16 s) → `assets/audio/voice.wav`, `tools/timeline.json`. Caption words are force-aligned with
   `align.py` (MMS-300m forced aligner) on the finished track.
3. `musicgen.py` (MusicGen-small, candidate 0: upbeat warm corporate pop, plucked synth + acoustic guitar, ~108 BPM)
   → `bgm_loop.py` (32-beat loop to 35.78 s) → ffmpeg EQ (−4 dB @2.8 kHz, −1.5 dB @250 Hz) + loudnorm −20 LUFS
   → `duck.py … -2` (−9 dB under the voice) → `assets/audio/bgm.wav`.
4. `build.py` – writes `index.html`, `compositions/{hook,intro,r1..r4,cta,captions,header}.html` from the
   `*.tpl.html` templates + scene specs, and places every SFX. `bg.html` and `outro.html` are hand-written.
