# Salam Automobile — Delivery KL ➜ Batu Pahat (TikTok 9:16)

**Length:** 79.4 s (1:19) · 1080×1920 · 30 fps · HyperFrames 0.9.99
**Render:** `renders/salam-delivery-kl-batupahat.mp4` (not in git; re-render with `npm run render`)

## Story (10 beats)
| # | Abs time | Beat | Source |
|---|---|---|---|
| 1 | 0.0–4.4 | **Hook** — "Customer di BATU PAHAT, kereta di KL?" → "Takpe. KAMI HANTAR sampai depan rumah." + KL━━BATU PAHAT ±250 KM | IMG_0888 (2× speed) |
| 2 | 4.4–11.0 | Intro talk, word-by-word captions, "UNIT HARI INI · Proton Saga MC3" card | IMG_0890 0–6.6 s |
| 3 | 11.0–17.4 | **2D map** KL ➜ Batu Pahat: route draws, car rides the route, KM counter, R&R Yong Peng waypoint, stat cards (±250 KM · ±3 JAM · E2 PLUS). Voice continues as J-cut. | Natural Earth (world-atlas) outline, real lon/lat |
| 4 | 17.4–35.3 | Highway b-roll montage (music up) + journey tracker overlay | IMG_0884/0886/0885/0887/0888 |
| 5 | 35.3–39.7 | R&R Yong Peng stop, captions | IMG_0890 11–15.4 s |
| 6 | 39.7–53.4 | Exit tol ➜ trunk road ➜ kampung road | IMG_0891/0892/0894/0895 |
| 7 | 53.4–57.4 | **SAMPAI!** stamp, tracker hits 250/250 | IMG_0897 |
| 8 | 57.4–68.2 | Serah kereta & walkthrough, headlamp-levelling tip card, "Customer faham ✓ baru kami balik." | IMG_0900/0898/0901 |
| 9 | 68.2–73.4 | CTA card + **ISI FORM DI BAWAH** button, tap, iris into the brand world (as in the reference) | still from IMG_0890 |
| 10 | 73.4–79.4 | Cream logo closing: mark wipe, SALAM rise, AUTOMOBILE, tagline, shine sweep, "Kami guide anda dari A hingga Z" | Logo_SalamAuto_Light.png |

Cut from the footage: IMG_0893 and IMG_0896 (repeats of other road shots), the camera swing at the end of IMG_0890, "So check it out", and the unclear speech in IMG_0901.

## Treatments
- **Plate privacy:** QDF plate on the Proton is blurred with hand-keyed boxes every 1 s plus padding (`tools/blurkeys.py`), baked into `talk_intro.mp4` / `talk_rnr.mp4`. Checked every 0.5 s across the clip. Plates of other cars in the b-roll are too small to read at 1080p.
- **HDR ➜ SDR:** iPhone footage is HLG BT.2020; every segment is tone-mapped (zscale + reinhard, npl 203) to BT.709 with a light contrast/saturation lift (`tools/cutsdr.sh`).
- **Speed:** highway shots 1.5–2×, baked into the segment files.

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
