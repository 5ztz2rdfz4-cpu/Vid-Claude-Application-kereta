# Siri Gaji RM2,000: Part 2, 3 dan 4

Sambungan Part 1 (`2026-12-22_1900-gaji-2000-saga-vs-bezza`, branch `claude/amazing-sagan-mywqam`). Harga dan insurans ikut kalkulator laman web Salam pada 24 Dis 2026 (Axia SE RM43,000, Axia AV RM49,000). Bank Content Bahagian J masih guna harga Axia lama, jadi skrip Part 2 dan 4 ditulis semula.

| Folder | Slot | Perbandingan |
|---|---|---|
| `part2-saga-vs-axia` | 26 Dis 2026, 19:00 | Saga 1.5 Executive vs Axia 1.0 SE CVT |
| `part3-saga-vs-bezza` | 30 Dis 2026, 19:00 | Saga 1.5 Premium vs Bezza 1.3 Advance Auto |
| `part4-saga-vs-axia-av` | 3 Jan 2027, 19:00 | Saga 1.5 Premium vs Axia 1.0 AV CVT |

`siri.py` pegang babak yang dikongsi (loan, jadual, jumlah, beza, pilih). Kalau harga berubah, tukar `D` dalam `spec.py`, `vo.txt` dan suara.

```
python3 _kit/ads.py gaji-2000/part2-saga-vs-axia --audio
_kit/tools/qa_fast.sh gaji-2000/part2-saga-vs-axia /tmp/semak.jpg
(cd gaji-2000/part2-saga-vs-axia && npx hyperframes@0.9.103 render --quality looks -w 4 -o renders/raw.mp4)
python3 _kit/cover.py gaji-2000/part2-saga-vs-axia
```

`_kit/ads.py`: `PART="PART 2/4"` letak cip siri di kanan atas, `POPS=[(cue, saat, "follow"|"link", teks)]` letak pil kecil bawah sari kata.
