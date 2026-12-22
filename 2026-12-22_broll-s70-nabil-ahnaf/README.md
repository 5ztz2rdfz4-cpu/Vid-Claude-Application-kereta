# B-roll Proton S70 (kereta personal Nabil Ahnaf)

Video menegak 1080x1920, 30 fps, 30.7 saat. Lagu: Montagem Gloria (98 BPM).

Kereta personal: **tiada logo, bar atau CTA Salam Automobile**. No plate sengaja dibiarkan nampak.

## Susunan (beat dikira dari drop, b0 = 10.41 s)

| Beat | Babak | Klip |
|---|---|---|
| -17 | Lampu isyarat menyala dalam gelap | 5506 |
| -16 | Emblem Proton 3D berpusing, mengunci atas badge sebenar | 5517 |
| -12 | PROTON S70 3D di belakang kereta, garis neon | 5502 |
| -8 | NABIL AHNAF 3D jatuh satu-satu dan berdiri atas jalan | 5488 |
| -4 | Meter digital hidup, enjin start, lepas tu gelap | 5524 |
| 0 | Drop: muka depan | 5499 |
| 2 | Sisi, velg berpusing lalu terkunci jadi close-up | 5490, 5497 |
| 5 | Tiga cutout kereta dengan garis neon | 5488, 5508, 5489 |
| 8 | Potongan ikut beat: lampu belakang, badge S70 Turbo, lampu depan, cermin, sisi | 5512, 5496, 5505, 5511, 5515 |
| 14 | Emblem stereng bertukar jadi emblem 3D, mendarat atas badge depan | 5522, 5516 |
| 18 | Konsol, meter | 5521, 5524 |
| 20 | Potongan laju setiap beat | 5501, 5503, 5497, 5508, 5512, 5489, 5490 |
| 28 | Penutup 3 hentaman: emblem, S70, nama | 5488 |

## Fail

- Video siap tidak disimpan di sini sebab repo ini public (no plate + lagu berhak cipta)
- `g3/` : geometri logo + teks dan babak three.js (perlu `g3/lib/three.module.js` dan `three.core.js` dari pakej npm `three`)
- `tools/` : `tm2.sh` (HDR ke SDR), `track.py` (tracking + stabilize), `seg.py` (mask kereta, BiRefNet-lite ONNX), `shot3.mjs` (render 3D), `sfx.py` (SFX + mix), `edit.py` (compositor)
- `sfx/` : bunyi asas. Hentaman logam, enjin, neon dan ratchet dijana terus dalam `sfx.py`

Mask bonet 5508 dibaiki dari mask bingkai 12 + tracking `car08` (bonet memantul langit, model tersilap).

Fail lagu diambil dari video TikTok: lagu habis pada 59.92 s, selepas itu bunyi closing TikTok (jangan guna). Penutup guna semula drop pada 19.68 s.

Klip mentah dan fail lagu tidak disimpan dalam repo (saiz dan hak cipta lagu).
