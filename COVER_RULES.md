# Saiz wajib (Nabil, 19 Dis 2026)

- Video TikTok: **9:16**, 1080x1920.
- Cover foto: **3:4**, 1080x1440. JANGAN buat cover 1080x1920.

Cara buat cover: guna cover_kit (Drive 133ybzw5j-FxGqUmCe0XhfjLVgTZt32dC): `plate.png` (1088x1446, 3:4)
+ `cover.html` (tajuk putih, kapsul emas, kapsul biru gelap, kereta bawah). Render dengan Playwright
pada 1088x1446, kemudian resize ke 1080x1440. Contoh: `2026-12-19_*/cover/`.
Semak saiz sebelum upload: `python3 -c "from PIL import Image;print(Image.open('x-cover.png').size)"` mesti (1080, 1440).
