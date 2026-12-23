# Bake ad assets: car renders with curved reflection + contact shadow, feature photos (resized), light rays.
# Usage: python3 _kit/tools/bake_ads.py <website_repo_dir>   -> _kit/ads/cars/*.webp, _kit/ads/img/*.webp, _kit/ads/rays.webp
import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
W = sys.argv[1] + "/assets/"; K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ads")
CARS = "axia-lava-red axia-coral-blue axia-ivory-white saga-ruby-red saga-marine-blue saga-snow-white bezza-ocean-blue bezza-garnet-red bezza-ivory-white myvi-cranberry-red myvi-electric-blue myvi-ivory-white myvi-granite-grey myvi-glittering-silver ativa-pearl-delima-red ativa-pearl-diamond-white traz-cranberry-red traz-ivory-white x50-snow-white x50-teal-bayou-green alza-ivory-white alza-garnet-red alza-vintage-brown s70-marine-blue s70-snow-white s70-armour-silver".split()
IMG = "axia-kabin-0 axia-dash-0 saga-kabin-0 saga-kabin-1 saga-kabin-2 f-saga-rim f-saga-key f-saga-cam f-saga-airbag bezza-dash-0 bezza-kabin-0 f-bezza-key f-saga-aeb f-alza-360 alza-meter-0 alza-kabin-1 myvi-dash-0 myvi-kabin-0 myvi-meter-0 ativa-dash-0 ativa-kabin-0 alza-kabin-0 alza-dash-0 traz-kabin-0 x50-skrin-0 x50-kabin-0 s70-na-kabin-0 s70-na-kabin-1".split()
DEL = [2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17, 18, 20]
def hull(xs, ys):  # lower envelope on screen (largest y) = upper convex hull in y-down coords
    h = []
    for p in zip(xs, ys):
        while len(h) >= 2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) >= 0: h.pop()
        h.append(p)
    return h
def car(n, w=1200):
    im = Image.open(W + "car/" + n + ".webp").convert("RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); a = im.getchannel("A")
    rgb = ImageEnhance.Color(im.convert("RGB")).enhance(1.16); rgb = ImageEnhance.Contrast(rgb).enhance(1.07); rgb = ImageEnhance.Brightness(rgb).enhance(1.05)
    im = rgb.convert("RGBA"); im.putalpha(a); h = im.height; A = np.array(a)
    xs = [x for x in range(0, w, 2) if (A[:, x] > 90).any()]; ys = [int(np.where(A[:, x] > 90)[0].max()) for x in xs]
    # hull of the wheels' contact points
    H = hull(xs, ys); hx, hy = zip(*H); line = np.interp(np.arange(w), hx, hy)
    ext = int(h * 0.34); src = np.array(im); out = np.zeros((h + ext, w, 4), np.uint8)
    for x in range(w):
        b = int(line[x]); n_ = min(ext + h - b - 1, b)
        col = src[b - n_ + 1:b + 1, x][::-1].copy(); f = np.clip(1 - np.arange(n_) / (h * 0.36), 0, 1) ** 1.6 * 0.34
        col[:, 3] = (col[:, 3] * f).astype(np.uint8); out[b + 1:b + 1 + n_, x] = col
    ref = Image.fromarray(out).filter(ImageFilter.GaussianBlur(3.2))
    sh = Image.new("RGBA", ref.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    pts = [(x, y + 10) for x, y in H]; mid = [(x, y - h * 0.10) for x, y in H][::-1]
    d.polygon([p for p in pts if w * .03 < p[0] < w * .97] + [p for p in mid if w * .03 < p[0] < w * .97], fill=(0, 0, 0, 215)); sh = sh.filter(ImageFilter.GaussianBlur(13))
    full = Image.alpha_composite(ref, sh); full.alpha_composite(im); full.save(f"{K}/cars/{n}.webp", quality=88, method=4)
    im.save(f"{K}/cars/{n}_m.webp", quality=70, method=4)
    return n, h
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import json
    os.makedirs(K + "/cars", exist_ok=True); os.makedirs(K + "/img", exist_ok=True)
    with ProcessPoolExecutor(4) as ex: json.dump(dict(ex.map(car, CARS)), open(K + "/cars/h.json", "w"))
    for n in IMG:
        im = Image.open(W + "spek/" + n + ".webp").convert("RGB"); im.thumbnail((1400, 1100), Image.LANCZOS); im = ImageEnhance.Contrast(im).enhance(1.1); im = ImageEnhance.Color(im).enhance(1.25); a = np.asarray(im, np.float32) / 255; l = a.mean(2, keepdims=True); a = a * (1 + (np.array([1.07, 1.0, .9]) - 1) * (.35 + .65 * l)); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"{K}/img/{n}.webp", quality=86)
    for i in DEL:
        im = Image.open(W + f"img/delivery/delivery-{i:02d}.webp").convert("RGB"); im.thumbnail((900, 1300), Image.LANCZOS); im.save(f"{K}/img/del-{i:02d}.webp", quality=84)
    s = 1700; yy, xx = np.mgrid[0:s, 0:s]; dx, dy = xx - s / 2, yy - s / 2; r = np.hypot(dx, dy) / (s / 2); th = np.arctan2(dy, dx)
    rng = np.random.RandomState(4); ray = np.zeros_like(r)
    for k in range(26):
        c = k * 2 * np.pi / 26 + rng.uniform(-.05, .05); wd = rng.uniform(.03, .075); dd = np.angle(np.exp(1j * (th - c))); ray += np.exp(-(dd / wd) ** 2) * rng.uniform(.5, 1)
    al = np.clip(ray, 0, 1) * np.clip(1 - r, 0, 1) ** 1.1 * np.clip(r / .12, 0, 1)
    o = np.zeros((s, s, 4), np.uint8); o[..., 0], o[..., 1], o[..., 2] = 238, 196, 112; o[..., 3] = (al * 92).astype(np.uint8)
    Image.fromarray(o).resize((1100, 1100), Image.LANCZOS).save(f"{K}/rays.webp", quality=80)
