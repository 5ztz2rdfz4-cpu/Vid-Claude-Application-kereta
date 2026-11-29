# Cut one footage segment to 1080x1920@30 and blur every number plate in it.
# Plates are tracked with OpenCV CSRT from hand-placed boxes; extra keyframe boxes
# re-seed the tracker (occlusion, fast pans). Output: silent H.264 mp4.
#
#   python3 plates.py SPEC.json NAME            -> assets/video/NAME.mp4
#   python3 plates.py SPEC.json NAME --debug    -> debug contact sheet with boxes
#
# SPEC[NAME] = {"src": path, "t0": s, "t1": s,
#               "plates": [{"keys": {"0": [x,y,w,h], "45": [...]}, "pad": 0.25}],
#               "zoom": 1.0, "cx": 0.5, "cy": 0.5}
import sys, json, subprocess, numpy as np, cv2

W, H, FPS = 1080, 1920, 30


def frames(src, t0, t1, zoom, cx, cy):
    zw, zh = int(W * zoom), int(H * zoom)
    ox, oy = int((zw - W) * cx), int((zh - H) * cy)
    vf = (f"fps={FPS},scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=lanczos,"
          f"crop={W}:{H}:{ox}:{oy},format=bgr24")
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-an", "-vf", vf,
           "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()


def interp(n, plate):
    # hand keyframes (seconds -> box), linear in between; for occluded plates
    ks = sorted((float(k), v) for k, v in plate["keyt"].items())
    ts = np.array([k for k, _ in ks]) * FPS
    vs = np.array([v for _, v in ks], float)
    return np.stack([np.interp(np.arange(n), ts, vs[:, q]) for q in range(4)], 1)


def track(fr, plate):
    if "keyt" in plate:
        return interp(len(fr), plate)
    keys = {int(k): v for k, v in plate["keys"].items()}
    n = len(fr)
    boxes = [None] * n
    order = sorted(keys)
    # forward pass from every key until the next key; backward from the first key
    for ki, k in enumerate(order):
        end = order[ki + 1] if ki + 1 < len(order) else n
        t = cv2.TrackerCSRT_create()
        t.init(fr[k], tuple(int(v) for v in keys[k]))
        boxes[k] = list(keys[k])
        last = keys[k]
        for i in range(k + 1, end):
            ok, b = t.update(fr[i])
            if ok:
                last = list(b)
            boxes[i] = list(last)
        # blend into next key over the last 6 frames to avoid a jump
        if ki + 1 < len(order):
            nk = keys[order[ki + 1]]
            for j in range(1, 7):
                i = end - j
                if i <= k:
                    break
                a = j / 7
                boxes[i] = [boxes[i][q] * a + nk[q] * (1 - a) for q in range(4)]
    if order[0] > 0:
        t = cv2.TrackerCSRT_create()
        t.init(fr[order[0]], tuple(int(v) for v in keys[order[0]]))
        last = keys[order[0]]
        for i in range(order[0] - 1, -1, -1):
            ok, b = t.update(fr[i])
            if ok:
                last = list(b)
            boxes[i] = list(last)
    a = np.array(boxes, float)
    # temporal smoothing (centred moving average)
    k = 5
    pad = np.pad(a, ((k, k), (0, 0)), mode="edge")
    sm = np.stack([pad[i:i + 2 * k + 1].mean(0) for i in range(n)])
    return sm


def blur(img, box, padf):
    # core = box grown by padf (fully blurred); a feather ring outside it fades back
    x, y, w, h = box
    cx0, cy0 = x - w * padf, y - h * padf
    cx1, cy1 = x + w * (1 + padf), y + h * (1 + padf)
    f = max(6.0, 0.22 * (cy1 - cy0))
    x0, y0 = int(max(0, cx0 - 2 * f)), int(max(0, cy0 - 2 * f))
    x1, y1 = int(min(W, cx1 + 2 * f)), int(min(H, cy1 + 2 * f))
    if x1 - x0 < 4 or y1 - y0 < 4 or w < 2:
        return
    roi = img[y0:y1, x0:x1].astype(np.float32)
    s = max(2, int((cx1 - cx0) / 10))
    small = cv2.resize(roi, (max(1, (x1 - x0) // s), max(1, (y1 - y0) // s)), interpolation=cv2.INTER_AREA)
    pix = cv2.resize(small, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    k = int(max(9, (cx1 - cx0) / 4)) | 1
    pix = cv2.GaussianBlur(pix, (k, k), 0)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    cv2.rectangle(m, (int(cx0 - x0 - f * 0.5), int(cy0 - y0 - f * 0.5)), (int(cx1 - x0 + f * 0.5), int(cy1 - y0 + f * 0.5)), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), f / 2.2)
    m = np.clip(m * 1.6, 0, 1)[..., None]
    img[y0:y1, x0:x1] = (pix * m + roi * (1 - m)).astype(np.uint8)


def main():
    spec = json.load(open(sys.argv[1]))[sys.argv[2]]
    name = sys.argv[2]
    debug = "--debug" in sys.argv
    fr = list(frames(spec["src"], spec["t0"], spec["t1"], spec.get("zoom", 1.0), spec.get("cx", 0.5), spec.get("cy", 0.5)))
    print(name, len(fr), "frames", flush=True)
    tracks = [(track(fr, p), p.get("pad", 0.25)) for p in spec.get("plates", [])]
    if debug:
        idx = np.linspace(0, len(fr) - 1, 12).astype(int)
        tiles = []
        for i in idx:
            im = fr[i].copy()
            for tr, pf in tracks:
                x, y, w, h = tr[i]
                cv2.rectangle(im, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 6)
            cv2.putText(im, str(i), (30, 120), cv2.FONT_HERSHEY_SIMPLEX, 4, (0, 255, 255), 8)
            tiles.append(cv2.resize(im, (270, 480)))
        sheet = np.vstack([np.hstack(tiles[0:6]), np.hstack(tiles[6:12])])
        cv2.imwrite(f"/home/user/work/dbg_{name}.jpg", sheet)
        return
    out = f"assets/video/{name}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-g", "15", out], stdin=subprocess.PIPE)
    for i, im in enumerate(fr):
        for tr, pf in tracks:
            blur(im, tr[i], pf)
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    print("wrote", out)


if __name__ == "__main__":
    main()
