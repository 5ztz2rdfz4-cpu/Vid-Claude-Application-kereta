# Bakes die-cut "sticker" cars (white outline) and the round logo badge into kit/. Run once: python3 kit/mk_assets.py <salam_kit_dir> <logo.jpg>
import sys, os, json, glob, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as nd
K = os.path.dirname(os.path.abspath(__file__)); S, LOGO = sys.argv[1], sys.argv[2]; OUT = os.path.join(K, "stk"); os.makedirs(OUT, exist_ok=True)
H = {}
def smooth(m, r): return np.clip((nd.gaussian_filter(m.astype(float), r) - .5) * r * 1.6 + .5, 0, 1)  # rounds off small steps, keeps a 1-2 px soft edge
def bake(name, im):
    """Sticker from the photo's own alpha: car (reflection/soft shadow dropped), dark ground fill between the tyres, smooth white outline, ground shadow."""
    im = im.convert("RGBA"); al = np.array(im.getchannel("A")).astype(float); solid = al > 232
    lab, n = nd.label(solid); sz = nd.sum(solid, lab, range(1, n + 1)); solid = nd.binary_fill_holes(lab == 1 + int(np.argmax(sz))); solid = nd.binary_opening(solid, iterations=3)
    ys, xs = np.where(solid); bb = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1); W, pad, Q = 1000, 26, 2; k = W * Q / (bb[2] - bb[0]); H_ = round((bb[3] - bb[1]) * k); P = pad * Q
    rgb = Image.fromarray(np.array(im)[..., :3]).crop(bb).resize((W * Q, H_), Image.LANCZOS); m = np.array(Image.fromarray((solid * 255).astype("uint8")).crop(bb).resize((W * Q, H_), Image.BICUBIC)) > 127
    M = np.pad(m, P); M = smooth(M, 4); core = M > .5; hh, ww = core.shape
    low = np.array([(np.where(core[:, x])[0].max() if core[:, x].any() else -1) for x in range(ww)]); hull = []
    for x in range(ww):  # lower hull = the line the tyres stand on
        if low[x] < 0: continue
        while len(hull) > 1 and (hull[-1][0] - hull[-2][0]) * (low[x] - hull[-2][1]) - (hull[-1][1] - hull[-2][1]) * (x - hull[-2][0]) >= 0: hull.pop()
        hull.append((x, low[x]))
    G = np.zeros_like(core); gs = []
    for (x0, y0), (x1, y1) in zip(hull, hull[1:]):
        if x1 - x0 < 160 * Q / 2 or abs(y1 - y0) / (x1 - x0) > .3: continue
        gs.append((x0, y0, x1, y1))
        for x in range(x0, x1 + 1): G[low[x] - 6:round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)) - 5 * Q, x] = True
    body = core | G; X = 40 * Q; d = nd.distance_transform_edt(~np.pad(body, X)); clo = (nd.distance_transform_edt(d < 32 * Q) > 32 * Q - 13.5 * Q)[X:-X, X:-X]  # close notches, then 13.5 px outline
    O = smooth(clo, 5); Z = np.zeros((hh, ww, 4), float); R = np.pad(np.array(rgb).astype(float), ((P, P), (P, P), (0, 0)), mode="edge")
    sh = Image.new("L", (ww, hh), 0)
    if gs:
        pts = [(gs[0][0], gs[0][1])] + [(g[2], g[3]) for g in gs]; a, b = pts[0], pts[-1]; dr = ImageDraw.Draw(sh); e = 24 * Q
        dr.polygon([(a[0] - 40 * Q, a[1] - 4 * Q)] + [(x, y + e) for x, y in pts] + [(b[0] + 50 * Q, b[1] - 4 * Q)], fill=255); sh = sh.filter(ImageFilter.GaussianBlur(5 * Q))
    sh = np.array(sh) / 255 * .42
    def over(c, a): Z[..., :3] = np.where((a + Z[..., 3] * (1 - a))[..., None] > 0, (c * a[..., None] + Z[..., :3] * (Z[..., 3] * (1 - a))[..., None]) / np.maximum(a + Z[..., 3] * (1 - a), 1e-6)[..., None], 0); Z[..., 3] = a + Z[..., 3] * (1 - a)
    over(np.zeros(3), sh); over(np.full(3, 255.), O); over(np.array([14., 17., 23.]), smooth(G | (core & nd.binary_dilation(G, iterations=8)), 3) if G.any() else np.zeros((hh, ww))); over(R, M)
    C = Image.fromarray((np.clip(Z, 0, 255) * np.array([1, 1, 1, 255])).clip(0, 255).astype("uint8"), "RGBA").resize((ww // Q, hh // Q), Image.LANCZOS)
    C.save(os.path.join(OUT, name + ".webp"), quality=92, method=6); z = Image.new("RGBA", C.size, (255, 255, 255, 0)); z.putalpha(Image.fromarray((M * 255).astype("uint8")).resize(C.size, Image.LANCZOS)); z.save(os.path.join(OUT, name + "_m.webp"), quality=60); H[name] = round(C.height / C.width, 4)
def job(a): bake(a[0], Image.open(a[1])); return H
from multiprocessing import Pool
J = [(os.path.basename(f)[:-5], f) for f in sorted(glob.glob(S + "/ads/cars/*.webp")) if not f.endswith("_m.webp") and os.path.basename(f).startswith(("saga", "s70", "x50"))] + [(os.path.basename(f)[7:-5], f) for f in sorted(glob.glob(K + "/cars/proton-*.webp"))]
with Pool(4) as po: [H.update(r) for r in po.map(job, J, 1)]
json.dump(H, open(os.path.join(OUT, "h.json"), "w"), indent=0); print(H)
L = Image.open(LOGO).convert("RGB"); a = np.array(L).astype(int); cx, cy, r = 645, 600, 549
m = Image.new("L", (L.width * 2, L.height * 2), 0); ImageDraw.Draw(m).ellipse([2 * (cx - r), 2 * (cy - r), 2 * (cx + r), 2 * (cy + r)], fill=255); m = m.resize(L.size, Image.LANCZOS)
B = L.convert("RGBA"); B.putalpha(m); B = B.crop((cx - r, cy - r, cx + r, cy + r)); B.resize((900, 900), Image.LANCZOS).save(K + "/logo.png"); B.resize((200, 200), Image.LANCZOS).save(K + "/logo_s.png")
