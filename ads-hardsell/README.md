# Iklan hard sell Salam Automobile (15 video, fokus Raya)

- `adsNN-*/spec.py` + `vo.txt` + `times.json` + `voice.mp3` = sumber setiap iklan.
- `adsNN-*/renders/` = cover 3:4 (1080x1440) + caption. `video/` = MP4 1080x1920 (~6.5 MB). `AD-COPY.md` = semua caption & ad copy.

Bina semula satu iklan:

    python3 _kit/ads.py ads-hardsell/ads01-axia-rm33900 --audio      # jana projek HyperFrames
    _kit/tools/qa.sh ads-hardsell/ads01-axia-rm33900 /tmp/qa.jpg     # contact sheet
    (cd ads-hardsell/ads01-axia-rm33900 && npx hyperframes@0.9.103 render --quality looks -o renders/ads01-axia-rm33900.mp4)
    python3 _kit/cover.py ads-hardsell/ads01-axia-rm33900            # cover 3:4
    python3 _kit/tools/ads_copy.py                                   # caption & ad copy

Elemen Raya (kampung senja, ketupat, pelita, bunga api): `_kit/raya.py`. Harga ikut laman web Disember 2026; semak semula sebelum guna.
