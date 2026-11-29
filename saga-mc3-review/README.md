# Salam Automobile – "5 Sebab Miliki All New Saga MC3" (TikTok 9:16)

HyperFrames project, gaya house-style Salam Automobile (charcoal + gold, kad infografik 2D,
caption karaoke, penutup logo atas latar krim "A sampai Z").

- **Video siap:** `renders/salam-saga-mc3-review.mp4` (1080×1920, 30 fps, ~69 s)
- Preview / edit: `cd saga-mc3-review && npx hyperframes@0.9.103 preview`
- Render semula: `npx hyperframes@0.9.103 render -o renders/out.mp4 --quality delivery`

## Struktur video
| Masa | Bahagian | Isi |
|---|---|---|
| 0.0–8.5s | Hook | Footage penuh + push-in, sticker **JANGAN SKIP!**, "Kereta baru RAYA?", "ALL NEW **SAGA MC3** dengan Salam Automobile" |
| 8.5–19.4s | Sebab 01 | Review: *Kerja susah nak apply loan?* → "Semua diuruskan", dapat kereta sebelum Raya (Saga Premium) |
| 19.4–25.4s | Sebab 02 | *Proses amat mudah* – sentiasa follow up (Saga 1.5 Premium) |
| 25.4–35.1s | Sebab 03 | *Servis laju & smooth* – loan lulus (Saga 1.5 Executive) |
| 35.1–42.5s | Sebab 04 | *Setel tak sampai sebulan* – seminggu kereta sampai (Saga Premium S) |
| 42.5–54.1s | Sebab 05 | *Semua dipermudahkan* (Saga Standard) |
| 54.1–62.4s | CTA | "Plan nak ambil SAGA untuk Raya?", butang **ISI FORM DI BAWAH**, kad perjalanan A → Z |
| 62.4–68.8s | Closing | Logo Salam Automobile dipasang atas latar krim, "Kita guide korang dari A sampai Z" |

## Apa yang dibuat
- **Scene dibuang:** intro/penutup "Assalamualaikum… follow…", soalan interviewer, jeda panjang
  (dipendekkan automatik ke ~0.18 s), ayat berulang. 10 video review (~11 min) → 5 petikan terbaik (semua Saga).
- **Plat nombor di-blur** pada setiap klip (hook, CTA, 5 review) – tracking OpenCV CSRT / keyframe manual
  untuk plat yang terlindung (`tools/plates.py`, `tools/segments.json`).
- **Audio suara:** noise reduction spektral (profil bunyi dari bahagian paling senyap setiap klip),
  high-pass, EQ (−3 dB @380 Hz, +3 dB @3.2 kHz, air @9 kHz), de-esser, compressor, gate, limiter,
  loudness setiap klip diseragamkan ke −15 LUFS (`tools/voice.py`, `tools/edl.py`).
- **Muzik latar:** dijana MusicGen (pop festive gaya kompang + gitar akustik + piano, 110 BPM) – bebas hak cipta,
  di-loop ikut beat, EQ beri ruang suara, duck ~17 dB bawah suara, naik semula masa logo.
- **SFX:** whoosh setiap potongan, impact bass pada hook/SAGA MC3/logo, pop & ping pada kad/stamp, klik pada butang.

## Pipeline (`tools/`)
1. `plates.py` + `segments.json` – potong footage ke 1080×1920 dan blur plat → `assets/video/*.mp4`
2. `edl.py` (guna `voice.py`) – pilih petikan, ketatkan jeda, bersihkan suara → `assets/audio/voice.wav`, `tools/timeline.json`
3. `musicgen.py`, `bgm_loop.py`, `duck.py` – muzik latar → `assets/audio/bgm.wav`
4. `build.py` (+ `index.tpl.html`, `review.tpl.html`, `captions.tpl.html`) – jana `index.html`,
   `compositions/review-r*.html`, `compositions/captions.html` dan senarai SFX.
   Scene tulisan tangan: `bg.html`, `hook.html`, `header.html`, `cta.html`, `outro.html`.

Fail sumber (MOV mentah, video review) ada dalam Google Drive, bukan dalam git.
