# Bam Bil Jual Proton: video "Showroom Dalam Phone"

Video promosi TikTok 9:16 (1080x1920, 30 fps, 39.4 saat) untuk https://bambil-proton.github.io

| Fail | Isi |
|---|---|
| `video.mp4` | Video siap |
| `cover.jpg` | Cover 3:4 (1080x1440) |
| `caption.txt` | Caption + hashtag |

## Babak

| Masa | Babak |
|---|---|
| 0 – 10 s | Hook: malas, jem, panas, parking penuh, lima lampu merah, lepas tu GO dan showroom keluar dalam phone |
| 10 – 15.5 s | 9 model Proton, pilih model, tukar warna |
| 15.5 – 19.5 s | Banding X50 Executive dengan Flagship |
| 19.5 – 23.7 s | Laras deposit, ansuran berubah |
| 23.7 – 26.9 s | Taip gaji, keluar model yang masuk bajet |
| 26.9 – 31.2 s | Isi form semak kelayakan |
| 31.2 – 35.6 s | Klik link kat bio |
| 35.6 – 39.4 s | Penutup logo |

## Bina semula

Perlu Node, Chromium (Playwright), ffmpeg, Python 3 (numpy, scipy, soundfile, Pillow), `hyperframes@0.9.103`, `three` dan `gsap`.

```bash
python3 tools/masa.py                            # masa setiap perkataan
node tools/rakam.cjs mula,pameran,banding,kira,gaji,semak <folder laman>
python3 tools/bina.py <node_modules>             # hasilkan projek/
HF=<node_modules>/.bin tools/render.sh           # hasilkan work/out/penuh.mp4
python3 tools/cover.py
```

Rakaman menggunakan kod sebenar laman web. Data dalam form ialah contoh, dan penghantaran ditahan supaya tiada lead palsu masuk ke sistem.
