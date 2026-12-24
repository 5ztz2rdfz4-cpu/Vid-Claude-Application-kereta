# Salam Automobile: ujian gaya "watak premium"

Tema Salam kekal (hitam-emas, Montserrat, logo closing krim). Yang ditambah cuma watak separuh badan dan ikon emas 3D dari `_kit/figures.py`. Ia sengaja tak sama dengan sticker Bam Bil: tiada outline tebal, ada cahaya emas atau merah di tepi.

`satu-sa-v2/` guna suara dan skrip yang sama dengan `ads-hardsell/ads14-satu-sa-cukup` (branch `claude/magical-carson-9vh1qy`), supaya boleh dibanding terus.

```
python3 _kit/ads.py salam-watak/satu-sa-v2 --audio                       # bina projek
_kit/tools/qa_fast.sh salam-watak/satu-sa-v2 /tmp/semak.jpg              # helaian semakan (3 proses serentak)
(cd salam-watak/satu-sa-v2 && npx hyperframes@0.9.103 render --quality looks -w 4 -o renders/satu-sa-v2.mp4)
python3 _kit/figures.py /tmp/watak.html                                  # helaian semua watak dan ikon
```

Dalam `spec.py`:

- `s.who("sa", x, y, w, cue, kiri, kanan, emosi, masuk)`: watak `sa`, `kau`, `bank`, `sa1`-`sa5`. Tukar emosi: letak dua watak di tempat sama, yang pertama `until=cue, exit="swap"`, yang kedua masuk `"cut"`.
- `s.obj("bank", x, y, w, cue)`: ikon `bank doc folder chat clock mag key check alert teh phone`.
