---
name: salam-testimoni
description: Edit style for Salam Automobile customer TESTIMONIAL videos (TikTok 9:16, HyperFrames). Use whenever the user asks for a "video testimoni" / "review customer" / delivery-day review for Salam Automobile, usually a Drive folder with a phone video of the salesman (Abang Nabil) interviewing a customer beside the car, plus a handover photo. Builds a <=40 s 2D infographic edit with the footage in gold-framed cards, numbered review cards, karaoke captions, blurred plate, cleaned voice, music, SFX and the Salam Automobile logo closing.
---

# Salam Automobile — video testimoni (house style)

Approved reference build: **`saga-exec-testimoni/`** on branch `claude/youthful-hopper-3o4xdt`
(Saga Executive delivery, Batu Pahat; render `saga-exec-testimoni/renders/salam-testimoni-saga-batu-pahat.mp4`,
35.8 s). **Copy that project and swap the content.** Do not redesign from scratch.

```bash
git fetch origin claude/youthful-hopper-3o4xdt
git checkout FETCH_HEAD -- saga-exec-testimoni && git reset -q
cp -r saga-exec-testimoni <new-name>   # then remove renders/*, assets/audio/*, tools/timeline.json, tools/transcript.json
```

Talk to the user in casual Malay. They want: cantik, kemas, infografik, profesional,
"tak over sangat, tak sikit sangat". Max **40 s including the logo closing**.

## Input

A Google Drive folder with a `.mov`/`.MOV` (1080×1920 phone video: host + customer + car) and often a
handover photo (`IMG_xxxx.PNG`, may actually be JPEG). Logo layers are already in `assets/logo/`.
Files > 10 MB do not come through the Drive connector: list ids with the Drive search tool, then
`curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` into the scratchpad.
Sessions need the **"Vid-Claude-Application-kereta"** environment (Drive + Hugging Face allowed).

Python deps: `pip install faster-whisper noisereduce soundfile scipy opencv-contrib-python-headless torch transformers librosa`
(plain PyPI torch; download.pytorch.org is blocked). Set `HF_HUB_DISABLE_XET=1`.

## Workflow (scripts in `tools/`, see `tools/README.md`)

1. **Transcribe** (`transcribe.py` pattern: faster-whisper large-v3, `language="ms"`, 16 kHz input).
   Whisper word times are loose: for cut points, look at the 20 ms loudness envelope of the cleaned voice
   and re-transcribe short windows. Confirm unclear names with the user; if a name is unclear, leave it
   off screen.
2. **Plate blur**: read the plate box off a grid crop of frame 0 (and 1–2 later frames as re-seed keys),
   set `KEYS` in `plates.py`, run `--debug sheet.jpg` and look at it, then render `assets/video/footage.mp4`
   (git-ignored, ~100 MB).
3. **Cut list** in `edl.py` `PARTS`: `(id, [(src_start, src_end), …], "exact caption text")`. Keep only
   the strongest lines. Typical parts:
   - `hook`: the customer's best one-liner (cold open, ~3 s), e.g. how they found Salam Automobile.
   - `intro`: host "hari ni kita deliver … dekat <tempat> … jom review".
   - `r1`…`r4`: customer answers (feelings, first meeting / trust, process, message to viewers).
     Drop the host's questions unless the answer needs one for context.
   - `cta`: host "kalau korang nak cari kereta … isi form kat bawah".
   Drop: "okey", "boleh pegang dulu", self-introductions with full names, "hmm", repeated thank-yous, the
   camera-moving tail. `edl.py` denoises + masters (−15 LUFS), tightens pauses > 0.30 s to 0.16 s, and
   force-aligns captions per part with `align.py` (MMS-300m forced aligner).
   Spelling fixes in captions: "see form" → "isi form", "saga" → "Saga".
4. **Music**: `musicgen.py` (musicgen-small, 3 prompts, upbeat warm corporate pop / acoustic guitar,
   ~105–110 BPM, no vocals) → pick by steady tempo + even loudness → `bgm_loop.py` to film length →
   ffmpeg `equalizer=f=2800:t=q:w=1.2:g=-4,equalizer=f=250:t=q:w=1:g=-1.5,loudnorm=I=-20:TP=-2:LRA=8`
   → `duck.py loop.wav voice.wav assets/audio/bgm.wav -2`.
5. **Scenes**: edit the scene specs in `build.py` `scenes()` (titles, icons, panel HTML/CSS/JS keyed
   to cue words with `rel(part, word)`), then `python3 tools/build.py`.
6. **Check & look**: `npx hyperframes@0.9.103 check` (no errors; safe-zone warnings for captions at
   y≈1372 are accepted), `snapshot --at …` across every scene and read the frames, then
   `render -o renders/<name>.mp4 --quality delivery`. Look at frames from the MP4, send it, commit + push.

## Look (keep exactly)

- Charcoal ground `#0b0b0d` with gold glow, faint songket lattice, gold dust (`bg.html`). Montserrat.
  Gold gradient text `.g-text` (#f8e6b4 → #e0b766 → #a87b36). Header: SA mark + "SALAM / AUTOMOBILE"
  top-left (y 228) from the intro to the CTA.
- **Hook (≈3 s)**: full-bleed footage moved down (`top:260px`), dark top band with chip
  "★ TESTIMONI PELANGGAN", big headline readable on frame 0, gold payoff pill on the cue word,
  thin gold frame, slow push-in.
- **Intro (delivery)**: title card (gold pin box, "Hari ni delivery ke / <Tempat>"), footage in the
  **gold-framed card** (70,486 940×850, radius 34, clip-path iris reveal), route infographic
  "SALAM AUTOMOBILE ● - - 🚗 - - 📍 <TEMPAT>" with the car moving to the pin on the place name,
  handover photo as a tilted polaroid "DELIVERED ✓", car pill "Proton <model>", chip "★ Jom review customer".
- **Reviews 01–04**: same card; gold number box "REVIEW 0n", t1 white question + t2 gold answer,
  4-dot progress, gold wipe on the cut. One infographic panel per review over the bottom of the footage
  (dark shade): 5 stars + stamp, journey chips (LIVE TikTok → 1st jumpa → Dapat <model>), step track
  → ✓ checklist on the spoken words, profile card "Abang Nabil · SALAM AUTOMOBILE" + stamp.
  Pick panels that match what the customer actually says; never invent claims.
- **Captions**: karaoke, 54 px ExtraBold, centred at y≈1372 under the card, 4 words max per group,
  key words gold (car, place, TikTok, happy, senang, berurusan, Nabil, isi form, bawah).
- **CTA (≈4 s)**: full-bleed footage (`top:130px`, faces visible), "Giliran korang pula" chip,
  "Nak cari kereta? / Kami uruskan!", two ✓ chips taken from the testimonial, gold pill button
  **ISI FORM KAT BAWAH** landing on "isi", tap hand + bouncing chevrons on "bawah". Footage holds
  0.5 s after the last word.
- **Closing (4.4 s, `outro.html`)**: cream iris, Salam Automobile logo assembles from layers
  (gold S sweep, A rises, SALAM, rules, AUTOMOBILE, tagline, shine), "Kita guide korang dari A sampai Z",
  a short gold line (e.g. "SENANG BERURUSAN") + #SalamAutomobile.
- **SFX** (`assets/sfx`): whoosh on every cut, pop on number boxes / chips / photo, click-soft on titles
  and ticks, key-press for stars, ping on reveals, impact-bass on stamps and the logo, cinematic riser into
  the logo. `build.py` assigns Studio lanes so clips never overlap.

## HyperFrames gotchas

- Never put a timed `<video>` inside a timed wrapper: wrappers are untimed, toggled with `tl.set(visibility)`.
- Stretch the first/last video sub of each part over the scene window (already in `video_tags`) or the
  cut shows black; the hook's first sub must start at 0.
- Text ≥ 28 px (check's type floor); put `data-layout-ignore` on decorative text.
