# Salam Automobile — Delivery KL ➜ Batu Pahat (TikTok 9:16)

**Length:** 75.9 s (1:16) · 1080×1920 · 30 fps · HyperFrames 0.9.99
**Render:** `renders/salam-delivery-kl-batupahat.mp4` (not in git; re-render with `npm run render`)

## Story (10 beats) and transitions
| # | Abs time | Beat | Out-transition |
|---|---|---|---|
| 1 | 0.0–4.4 | **Hook**: "Customer di BATU PAHAT, kereta di KL?" → "Takpe. KAMI HANTAR sampai depan rumah." | whip pan |
| 2 | 4.4–11.0 | Intro talk with word-by-word captions and the "Proton Saga MC3" card | **gold brand wipe + SA mark** |
| 3 | 11.0–18.0 | **2D map** KL ➜ Batu Pahat: route draw, car marker, KM counter, R&R Yong Peng, stat cards | zoom dive into the map |
| 4 | 18.0–32.0 | Highway: open road (IMG_0884) → *whip* → overtake (0886) → *light leak* → big sky (0888) + journey tracker | gold brand wipe |
| 5 | 32.0–36.4 | R&R Yong Peng stop, captions | whip pan |
| 6 | 36.4–48.5 | Toll exit (0891) → *zoom* → flyover (0892) → *light leak* → palm road (0894) | zoom-through |
| 7 | 48.5–53.1 | **SAMPAI!** stamp on the kampung road (0897), tracker 250/250 | gold brand wipe |
| 8 | 53.1–64.2 | Handover: *whip* and *zoom* between clips, headlamp tip card, "Customer faham ✓ baru kami balik." | whip pan |
| 9 | 64.2–69.4 | CTA card + **ISI FORM DI BAWAH**, tap | iris into cream |
| 10 | 69.4–75.9 | Cream logo closing (mark wipe, SALAM rise, shine, "Kami guide anda dari A hingga Z") | end |

B-roll used is the six strongest shots only: 0884, 0886, 0888, 0891, 0892, 0894, plus 0897 for the arrival. Dropped: 0885, 0887, 0893, 0895, 0896 (repeats or flat shots), the camera swing at the end of 0890, "So check it out", and the unclear speech in 0901. The highway shots run at 1.25–1.5× so each one breathes.

The transition kinds are all built with GSAP in `tools/build_hf.py`:
- whip pan (x 170 px + scale 1.3 + 22 px blur);
- zoom-through (out to 1.7×, in from 1.35×);
- warm light leak (screen-blended amber/gold layers with a short cream flash);
- gold brand wipe (skewed gold/dark bars with the SA mark on the hold, in `compositions/fx.html`);
- iris.

Each one has a whoosh placed by its measured peak.

## Treatments
- **Plate privacy:** QDF plate on the Proton is blurred with hand-keyed boxes every 1 s plus padding (`tools/blurkeys.py`), baked into `talk_intro.mp4` / `talk_rnr.mp4`. Checked every 0.5 s across the clip. Plates of other cars in the b-roll are too small to read at 1080p.
- **HDR ➜ SDR:** iPhone footage is HLG BT.2020; every segment is tone-mapped (zscale + reinhard, npl 203) to BT.709 with a light contrast/saturation lift (`tools/cutsdr.sh`).
- **Speed:** b-roll at 1.25–1.5× (hook shot 2×), baked into the segment files.

## Sound
- **Music:** generated locally with MusicGen (facebook/musicgen-small) from "upbeat modern funky pop road trip… 112 bpm". The first 51.6 s plus a bar-aligned repeat of 6.55–34.45 s (111 BPM) are used, normalised to −16 LUFS. It is ducked to ~0.15 under speech and goes to 0.95 on the b-roll.
- **Voice:** each speech clip was cleaned up (high-pass, FFT denoise) and normalised to −16 LUFS.
- **SFX:** bundled HyperFrames/Pixabay set: whoosh on the cuts, pop on the pins and cards, an impact on the hook, a swell into "SAMPAI!", a click on the CTA tap, an impact and a shine on the logo. Each is placed by its measured peak.
- The levels were **measured, not heard**.

## Warnings kept on purpose
- `text_below_floor`: these are small eyebrow labels (UNIT HARI INI, TIP CUSTOMER, map town names, tracker sub-labels, 23–27 px). They follow the reference's design language, and the main text is large.
- `contrast_aa_failure`: these are caption words not yet spoken, kept grey for the karaoke effect.
- `line_unread`: caption groups follow the speaker's own pace.
- `outside_safe_zone` on a few caption lines and on "Johor Bahru": they are within a few px of the TikTok rail edge.

## Weakest shot / next steps
- MusicGen quality is "decent". Swap in a licensed track from the TikTok library or the HeyGen catalog for a more polished feel (replace `assets/music/bed.wav`, keep the automation).
- The distance (±250 KM) and time (±3 JAM) are rounded estimates for KL ➜ Batu Pahat via E2. Change them in `compositions/map.html` and `hook.html` if your actual figures differ.
