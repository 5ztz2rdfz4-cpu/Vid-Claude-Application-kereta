# Blur the number plate and the school name on the shirt in the raw clip (streams frames; tracker runs at half resolution).
#   pass 1: OpenCV CSRT tracks the plate forward from hand-placed key boxes (re-seeded at each key)
#   pass 2: full-res frames, feathered pixelate+blur over the smoothed box, H.264 out (silent)
#
#   python3 tools/plates.py RAW.mov OUT.mp4 [--debug SHEET.jpg]
import sys, subprocess, numpy as np, cv2

W, H, FPS = 1080, 1920, 30
T0, T1 = 0.0, 66.4
# iPhone HLG (bt2020) -> SDR bt709, matched by eye to the handover photo
TM = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.4:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.93,")
# frame -> plate box [x, y, w, h] at full res (read off grid crops of the raw frames)
KEYS = {0: [332, 1443, 272, 72], 330: [379, 1462, 272, 72], 900: [385, 1442, 272, 72], 1400: [404, 1441, 272, 72], 1900: [402, 1442, 272, 72]}
PAD = 0.22
# school name printed on the shirt hem: centre (second, x, y) read off 1-second crops of the parts the film uses;
# straight lines in between are close enough for a soft 64x46 patch
_H = """4.3 107 163|5.14 115 168|5.97 130 162|6.81 140 152|7.65 185 147|8.49 200 140|9.32 162 138|10.16 163 137|11 155 130
32.1 152 92|32.88 158 88|33.66 169 88|34.44 178 86|35.22 178 86|36 177 88|41.1 140 118|42.05 140 108|43 143 92|43.95 145 82
44.9 150 80|45.85 162 85|46.8 170 102|47.3 172 103|48.1 163 112|48.9 133 122|49.7 90 130|50.5 28 145|51.3 40 135
56.3 131 100|57.2 132 97|58.1 132 90|59 138 90|59.9 151 92|60.8 160 100|61.7 163 100|62.6 169 98
62.9 172 98|63.73 165 98|64.55 171 98|65.38 170 100|66.2 167 105"""
HEM = np.array([[float(v) for v in k.split()] for line in _H.split("\n") for k in line.split("|")])
HEM[:, 1] = 250 + HEM[:, 1] / 1.25
HEM[:, 2] = 1220 + HEM[:, 2] / 1.25


def hem(i):
    s = T0 + i / FPS
    return [np.interp(s, HEM[:, 0], HEM[:, 1]) - 32, np.interp(s, HEM[:, 0], HEM[:, 2]) - 23, 64, 46]


def frames(scale=1):
    w, h = W // scale, H // scale
    cmd = ["ffmpeg", "-v", "error", "-ss", str(T0), "-to", str(T1), "-i", SRC, "-an",
           "-vf", f"fps={FPS},{TM if scale == 1 else ''}scale={w}:{h}:flags=area,format=bgr24", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3).copy()


def track():
    s = 2
    boxes, t, last = [], None, None
    for i, im in enumerate(frames(s)):
        if i in KEYS:
            k = KEYS[i]
            t = cv2.TrackerCSRT_create()
            t.init(im, tuple(int(v / s) for v in k))
            last = list(k)
        else:
            ok, b = t.update(im)
            if ok:
                last = [v * s for v in b]
        boxes.append(list(last))
    a = np.array(boxes, float)
    # blend into each later key over 8 frames so a re-seed never jumps
    for k in sorted(KEYS)[1:]:
        for j in range(1, 9):
            i = k - j
            f = j / 9
            a[i] = a[i] * f + np.array(KEYS[k]) * (1 - f)
    k = 4
    pad = np.pad(a, ((k, k), (0, 0)), mode="edge")
    return np.stack([pad[i:i + 2 * k + 1].mean(0) for i in range(len(a))])


def blur(img, box, padf):
    x, y, w, h = box
    cx0, cy0 = x - w * padf * 0.5, y - h * padf
    cx1, cy1 = x + w * (1 + padf * 0.5), y + h * (1 + padf)
    f = max(6.0, 0.22 * (cy1 - cy0))
    x0, y0 = int(max(0, cx0 - 2 * f)), int(max(0, cy0 - 2 * f))
    x1, y1 = int(min(W, cx1 + 2 * f)), int(min(H, cy1 + 2 * f))
    roi = img[y0:y1, x0:x1].astype(np.float32)
    s = max(2, int((cx1 - cx0) / 10))
    small = cv2.resize(roi, (max(1, (x1 - x0) // s), max(1, (y1 - y0) // s)), interpolation=cv2.INTER_AREA)
    pix = cv2.resize(small, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    k = int(max(9, (cx1 - cx0) / 4)) | 1
    pix = cv2.GaussianBlur(pix, (k, k), 0)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    cv2.rectangle(m, (int(cx0 - x0), int(cy0 - y0)), (int(cx1 - x0), int(cy1 - y0)), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), f / 2.2)
    m = np.clip(m * 1.6, 0, 1)[..., None]
    img[y0:y1, x0:x1] = (pix * m + roi * (1 - m)).astype(np.uint8)


if __name__ == "__main__":
    SRC, OUT = sys.argv[1], sys.argv[2]
    tr = track()
    np.save(OUT + ".boxes.npy", tr)
    print("tracked", len(tr), "frames", flush=True)
    if "--debug" in sys.argv:
        idx = set(np.linspace(0, len(tr) - 1, 16).astype(int).tolist())
        tiles = []
        for i, im in enumerate(frames(2)):
            if i in idx:
                x, y, w, h = (tr[i] / 2).astype(int)
                cv2.rectangle(im, (x, y), (x + w, y + h), (0, 0, 255), 3)
                cv2.putText(im, str(i), (20, 60), 0, 2, (0, 255, 255), 4)
                tiles.append(cv2.resize(im[640:860, 90:430], (440, 285)))
        cv2.imwrite(sys.argv[sys.argv.index("--debug") + 1],
                    np.vstack([np.hstack(tiles[r * 4:r * 4 + 4]) for r in range(4)]))
        sys.exit()
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-g", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
    for i, im in enumerate(frames(1)):
        blur(im, tr[min(i, len(tr) - 1)], PAD)
        blur(im, hem(i), 0.1)
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    print("wrote", OUT)
