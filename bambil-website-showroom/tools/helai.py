"""helai.py <keluar.jpg> <lajur> <lebar> <gambar...> : susun gambar jadi satu helaian semakan"""
import sys; from PIL import Image, ImageDraw
o, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); im = []
for f in sys.argv[4:]:
    a = Image.open(f).convert("RGB"); a = a.resize((w, round(a.height * w / a.width)), Image.LANCZOS); ImageDraw.Draw(a).text((6, 4), f.split("/")[-1][:-4], fill=(255, 0, 160)); im.append(a)
h = max(a.height for a in im); s = Image.new("RGB", (c * (w + 4), -(-len(im) // c) * (h + 4)), (90, 0, 90)); [s.paste(a, (i % c * (w + 4), i // c * (h + 4))) for i, a in enumerate(im)]; s.save(o, quality=88)
