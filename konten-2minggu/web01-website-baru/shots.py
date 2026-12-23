# Potong tangkapan skrin website (412x892 @2.4x) kepada bahagian yang ditunjuk dalam video -> shots/x-*.webp
from PIL import Image
import os, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots"); K = 989 / 412
def cut(src, y0, y1, out, x0=0, x1=412):
    Image.open(f"{D}/{src}.png").convert("RGB").crop((round(x0 * K), round(y0 * K), round(x1 * K), round(y1 * K))).save(f"{D}/x-{out}.webp", quality=92, method=6)
for k in ("u-saga0", "u-saga1", "u-saga4", "u-m1", "u-m3", "u-p0", "u-p1"): cut(k, 200, 790, k)
cut("u-saga0", 0, 892, "home")
for k in ("c-14", "c-86"): cut(k, 86, 448, k, 14, 398)
cut("b-spek", 70, 520, "spek")
for v in (10, 14, 18, 22, 26, 30): cut(f"k-t{v}", 300, 448, f"t{v}", 4, 408); cut(f"k-r{v}", 108, 372, f"r{v}", 14, 398)
for k in ("g-0", "g-2500"): cut(k, 78, 452, k, 8, 404)
cut("g-list", 64, 790, "glist")
# objek cover: telefon + kereta
from PIL import ImageDraw, ImageFilter
W, H = 1000, 600; S = 2; o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); pw, ph = 280 * S, 555 * S
scr = Image.open(f"{D}/u-saga0.png").convert("RGB").resize((pw - 24 * S, round((pw - 24 * S) * 2141 / 989)), Image.LANCZOS).crop((0, 0, pw - 24 * S, ph - 24 * S))
ph_ = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(ph_); d.rounded_rectangle((0, 0, pw - 1, ph - 1), 46 * S, fill=(236, 190, 104, 255)); d.rounded_rectangle((5 * S, 5 * S, pw - 5 * S, ph - 5 * S), 42 * S, fill=(18, 18, 22, 255))
m = Image.new("L", scr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, scr.size[0] - 1, scr.size[1] - 1), 34 * S, fill=255); ph_.paste(scr, (12 * S, 12 * S), m)
r = ph_.rotate(7, Image.BICUBIC, expand=True); o.alpha_composite(r, ((W * S - r.size[0]) // 2 + 235 * S, 4 * S), (0, 0, r.size[0], min(r.size[1], H * S - 6 * S)))
c = Image.open("/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/saga-ruby-red_m.webp").convert("RGBA"); cw = 800 * S; c = c.resize((cw, round(c.size[1] * cw / c.size[0])), Image.LANCZOS); o.alpha_composite(c, (0, H * S - c.size[1] - 40 * S))
o.resize((W, H), Image.LANCZOS).save(f"{D}/cover-obj.png")
for f in glob.glob(D + "/x-*.webp"): print(os.path.basename(f), Image.open(f).size)
