# Showroom Digital: promo website baru Salam Automobile (23 Dis 2026)

Dua video 1080x1920, 38.8 saat, animasi penuh HyperFrames, suara ElevenLabs "Nabil Ahnaf".

| Bahasa | Video |
|---|---|
| Bahasa Melayu | `renders/2026-12-23_showroom-digital-bm.mp4` |
| English | `renders/2026-12-23_showroom-digital-en.mp4` |

Versi komputer 1920x1080 (laptop 3D), panjang sama:

| Bahasa | Video |
|---|---|
| Bahasa Melayu | `renders/2026-12-23_showroom-digital-16x9-bm.mp4` |
| English | `renders/2026-12-23_showroom-digital-16x9-en.mp4` |

Versi bahasa Arab, suara "Nabil Ahnaf (Arab Saudi)":

| Saiz | Video |
|---|---|
| 1080x1920 (telefon 3D) | `renders/2026-12-23_showroom-digital-ar.mp4` |
| 1920x1080 (laptop 3D) | `renders/2026-12-23_showroom-digital-16x9-ar.mp4` |

Aliran: tirai (hook 3 saat) → telefon 3D (Three.js) → pameran kereta → banding varian → kira bulanan → ikut gaji → semak kelayakan → link di bio → logo.

- Skrin telefon ialah rakaman laman web sebenar (`tools/capture.cjs`). Nama dan nombor dalam borang adalah contoh, tiada lead dihantar.
- `src/` ialah templat, `bm/` dan `en/` ialah projek HyperFrames yang dijana oleh `tools/build.py`.
- Bina semula: `tools/timing.py` → `tools/capture.cjs` → `tools/build.py <folder laman> <node_modules>` → `tools/render.sh bm` / `en`.


Versi 16:9: ayat pembuka diganti ("... di skrin anda", `audio-asal/voice-pc-*.mp3`), masa lain sama. Bina semula: `tools/timing_pc.py` → `tools/capture-pc.cjs` → `tools/build_pc.py <folder laman> <node_modules>` → `tools/render.sh pc-bm` / `pc-en`. Templat: `src/pc.tpl.html`, laptop: `src/laptop3d.js`. `bm/` dan `en/` mesti dijana dahulu.

Versi Arab: susun atur kanan ke kiri, font Cairo (`@fontsource/cairo`). Skrin memakai laman versi English sebab laman belum ada bahasa Arab. Bina semula: sama seperti di atas dengan `ar` (`timing.py ar`, `timing_pc.py ar`, `capture*.cjs ar`, `build.py <laman> <node_modules> ar`, `build_pc.py <laman> <node_modules> ar`, `render.sh ar` / `pc-ar`).
