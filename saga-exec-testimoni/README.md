# Salam Automobile – Testimoni Delivery Saga Executive, Batu Pahat (TikTok 9:16)

HyperFrames project, gaya house-style Salam Automobile (charcoal + gold, kad infografik 2D, caption karaoke,
penutup logo atas latar krim "A sampai Z").

- **Video siap:** `renders/salam-testimoni-saga-batu-pahat.mp4` (1080×1920, 30 fps, 35.8 s)
- Preview / edit: `cd saga-exec-testimoni && npx hyperframes@0.9.103 preview`
- Render semula: jalankan `tools/plates.py` dulu (footage tak disimpan dalam git), kemudian
  `npx hyperframes@0.9.103 render -o renders/out.mp4 --quality delivery`

## Struktur video
| Masa | Bahagian | Isi |
|---|---|---|
| 0.0–3.1s | Hook | Footage penuh, "Kenal kat **LIVE TIKTOK**" + pil emas "Terus bawa balik SAGA!" (suara customer: "Saya kenal dekat TikTok…") |
| 3.1–10.9s | Delivery | Kad lokasi "Hari ni delivery ke **Batu Pahat, Johor**", peta laluan Salam Automobile → Batu Pahat (kereta bergerak), polaroid gambar serah kunci "DELIVERED ✓", label Proton Saga Executive |
| 10.9–13.1s | Review 01 | "Perasaan dapat kereta? **HAPPY!**" – 5 bintang + cop CUSTOMER HAPPY |
| 13.1–15.4s | Review 02 | "Kenal dari Live TikTok – **Kali pertama jumpa!**" – aliran LIVE TikTok → 1st jumpa → Dapat Saga |
| 15.4–22.0s | Review 03 | "Proses dari awal? **Takde masalah!**" – trek Tempah → Proses → Delivery, kemudian senarai semak ✓ |
| 22.0–27.3s | Review 04 | "Nak cari kereta? **Cari Abang Nabil!**" – kad profil + cop SENANG URUS |
| 27.3–31.4s | CTA | "Nak cari kereta? **Kami uruskan!**", butang **ISI FORM KAT BAWAH** + anak panah |
| 31.4–35.8s | Closing | Logo Salam Automobile dipasang atas latar krim, "Kita guide korang dari A sampai Z", "SENANG BERURUSAN" |

## Apa yang dibuat
- **Scene dibuang:** "Okey" pembuka, "boleh pegang dulu", soalan kenalkan diri + nama penuh, "kenal saya dekat mana?",
  "Hmm", soalan "last kata-kata", "terima kasih Tuan Azim" berulang, penutup kamera. 58.8 s → 31 s suara.
- **Plat nombor di-blur** sepanjang footage (tracking OpenCV CSRT).
- **Audio suara:** noise reduction spektral + EQ (−3 dB @380 Hz, +3 dB @3.2 kHz, air @9 kHz), de-esser, compressor,
  gate, limiter, −15 LUFS; jeda panjang dipendekkan.
- **Muzik latar:** dijana MusicGen (bebas hak cipta), di-loop ikut beat, duck −9 dB bawah suara.
- **SFX:** whoosh setiap potongan, pop/klik pada kad & chip, bintang, ping, impact bass pada cop/logo, riser sebelum logo.
