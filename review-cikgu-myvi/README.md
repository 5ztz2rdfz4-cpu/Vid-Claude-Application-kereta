# Salam Automobile – Testimoni Cikgu + Perodua Myvi (TikTok 9:16)

HyperFrames, gaya testimoni Salam (charcoal + gold, caption karaoke, penutup logo krim).
Slot: **Ahad 27 Dis 2026, 7.00 malam**. CTA: "Komen CIKGU".

## Struktur (37.4 s)
| Masa | Bahagian | Isi |
|---|---|---|
| 0.0–3.1s | Hook | "Cikgu ni pilih **MYVI**" – "Urusan macam mana?" → "Sangat mudah!" (suara cikgu) |
| 3.1–9.7s | Intro | Customer = cikgu sekolah: "Dulu: Cikgu aku → Sekarang: Customer", polaroid gambar serah kereta |
| 9.7–17.9s | Review 01 | Booking → Proses → Dapat kereta, kemudian "mudah, mesra, menyenangkan" |
| 17.9–23.1s | Review 02 | "Cari Nabil & team!" – cop CIKGU SUGGEST |
| 23.1–26.9s | Kakitangan kerajaan | Cikgu, nurse, polis: loan biasanya senang (tertakluk bank & profil) |
| 26.9–33.0s | CTA | Kotak komen menaip CIKGU → Salam balas "Senarai dokumen loan" |
| 33.0–37.4s | Closing | Logo Salam Automobile |

## Nota
- Suara cikgu dan Nabil dari rakaman asal; dua ayat akhir ElevenLabs (suara Nabil), `tools/vo.mp3`.
- Plat nombor dan nama sekolah pada baju dikaburkan (`tools/plates.py`). Nama penuh cikgu dan kawasan rumah tak ditunjukkan.
- Rakaman iPhone HDR ditukar ke warna biasa dalam `plates.py`.
- Footage tak disimpan dalam git. Bina semula: `plates.py RAW assets/video/footage.mp4` → `edl.py RAW` → `bgm_loop.py` + `duck.py` → `build.py` →
  `npx hyperframes@0.9.103 render`. Cover: `python3 ../_kit/cover.py "$PWD"` (dari folder ni).
- Pastikan cikgu izinkan sebelum post.
