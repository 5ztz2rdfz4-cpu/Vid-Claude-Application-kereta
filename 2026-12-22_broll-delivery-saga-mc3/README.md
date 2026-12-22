# B-Roll Delivery · Proton Saga MC3 1.5 Executive (22 Dis 2026)

33.6 s, 1080x1920, tanpa suara. Lagu dari `_rujukan/broll-delivery/video-rujukan/ref1` (115 BPM, drop 1.801 s,
beat 0.5217 s; disambung pada gelung 4 bar, jingle TikTok di hujung dibuang).

Footage mentah: folder Drive "1YtB4qNlSzXH62Ab3KGMPKHeJx3SWFWP3" (12 klip 4K60 HLG + 2 HEIC + logo).

1. `tools/tm.sh IMG_xxxx` – HLG ke SDR 1296x2304 @60
2. `tools/track.py` – jejak nombor plat (LK + SIFT) ke `data/plate_*.json`
3. `tools/music.py` – lagu; `tools/mklogo.py`, `tools/mktext.py` – logo dan huruf jadi poligon untuk 3D
4. `tools/edit.py` – potongan ikut beat, transition (whip, zoom, spin, wipe rim), gred, blur plat -> `assets/footage.mp4`
5. `npm run render` – HyperFrames: teks 3D, logo 3D (three.js `text3d.js`), bar, CTA

Senarai shot ada dalam `SH` di `tools/edit.py`; teks 3D dalam `block(...)` di `text3d.js`.
Skrip guna folder kerja: `raw/`, `sdr/`, `ref/`, `hf/`.
`assets/footage.mp4` dalam repo ialah versi mampat.
