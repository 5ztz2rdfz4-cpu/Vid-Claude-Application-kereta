# Bam Bil Jual Proton: video TikTok

Gaya seragam hitam-kuning untuk akaun TikTok Bam Bil Jual Proton. Ini kit video sahaja, bukan website.

Setiap video ada satu folder dalam `videos/<tarikh>-<tajuk>/`:

- `vo.txt`: skrip suara. `{teks|sebutan}` bermaksud paparan dan cara sebut berbeza
- `voice.mp3`, `times.json`: suara Nabil Ahnaf dan masa setiap perkataan
- `spec.py`: babak animasi
- `cover.jpg`, `caption.txt`: siap untuk upload

## Arahan

```
python3 kit/bb.py videos/<slug>            # bina projek HyperFrames (tambah --audio kalau suara berubah)
kit/qa.sh videos/<slug> /tmp/semak.jpg     # helaian semakan
kit/render.sh <slug> [<slug> ...]          # render + mampat (~6.3 MB, -13.5 LUFS)
python3 kit/cover.py [tarikh ...]          # cover 1080x1440
python3 kit/captions.py                    # caption + jadual post
```

## Peraturan

- Maksimum 40 saat termasuk logo closing, hook dalam 3 saat pertama.
- CTA hanya "Klik link kat bio".
- Sticker kereta dibuat daripada alpha asal gambar (`kit/mk_assets.py`). Jangan guna fail `_m.webp` dari kit Salam sebagai mask: saiznya lain dan kereta jadi terpotong.
- Harga ditulis "bermula" atau "anggaran" dengan nota kecil. Jangan janji loan lulus atau tarikh delivery.
