# Showroom Digital: promo website baru Salam Automobile (23 Dis 2026)

Dua video 1080x1920, 38.8 saat, animasi penuh HyperFrames, suara ElevenLabs "Nabil Ahnaf".

| Bahasa | Video |
|---|---|
| Bahasa Melayu | `renders/2026-12-23_showroom-digital-bm.mp4` |
| English | `renders/2026-12-23_showroom-digital-en.mp4` |

Aliran: tirai (hook 3 saat) → telefon 3D (Three.js) → pameran kereta → banding varian → kira bulanan → ikut gaji → semak kelayakan → link di bio → logo.

- Skrin telefon ialah rakaman laman web sebenar (`tools/capture.cjs`). Nama dan nombor dalam borang adalah contoh, tiada lead dihantar.
- `src/` ialah templat, `bm/` dan `en/` ialah projek HyperFrames yang dijana oleh `tools/build.py`.
- Bina semula: `tools/timing.py` → `tools/capture.cjs` → `tools/build.py <folder laman> <node_modules>` → `tools/render.sh bm` / `en`.
