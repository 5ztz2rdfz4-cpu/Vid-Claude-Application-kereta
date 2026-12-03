# Blur the number plate in the raw clip (streams frames; tracker runs at half resolution).
#   pass 1: OpenCV CSRT tracks the plate forward from hand-placed key boxes (re-seeded at each key)
#   pass 2: full-res frames, feathered pixelate+blur over the smoothed box, H.264 out (silent)
#
#   python3 tools/plates.py RAW.mov OUT.mp4 [--debug SHEET.jpg]
import sys, subprocess, numpy as np, cv2

W, H, FPS = 1080, 1920, 30
T0, T1 = 0.0, 55.5
# frame -> plate box [x, y, w, h] at full res (read off grid crops of the raw frames)
KEYS = {0: [305, 1385, 340, 95], 810: [365, 1400, 345, 95], 1635: [310, 1500, 350, 100]}
PAD = 0.22


def frames(scale=1):
    w, h = W // scale, H // scale
    cmd = ["ffmpeg", "-v", "error", "-ss", str(T0), "-to", str(T1), "-i", SRC, "-an",
           "-vf", f"fps={FPS},scale={w}:{h}:flags=area,format=bgr24", "-f", "rawvideo", "-"]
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
                tiles.append(cv2.resize(im[560:900], (270, 170)))
        cv2.imwrite(sys.argv[sys.argv.index("--debug") + 1],
                    np.vstack([np.hstack(tiles[r * 4:r * 4 + 4]) for r in range(4)]))
        sys.exit()
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-g", "15", OUT], stdin=subprocess.PIPE)
    for i, im in enumerate(frames(1)):
        blur(im, tr[min(i, len(tr) - 1)], PAD)
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    print("wrote", OUT)
