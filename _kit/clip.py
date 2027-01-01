# Customer clip + Nabil VO -> one timeline the ad engine can use.   <python with noisereduce+opencv> _kit/clip.py <project_dir> <raw.mp4> <raw_words.json>
# edl.json: {"crop":[x,y,w,h], "sign":bool, "parts":[["c",[[w0,w1],...],zoom], ["v",w0,w1,raw_start|null,zoom], ...]}
#   c = customer speaks (raw word index ranges, joined), v = Nabil VO words; raw_start = muted footage under it, null = graphics only
#   v may end with a 6th item, B-roll: [[file, start, seconds|null, [x,y,w,h]], ...]
# reads nabil.txt/.mp3/.json (VO take), writes vo.txt times.json voice.mp3 clips.json assets/video/c*.mp4 (card size 940x890)
import sys, os, json, re, subprocess, numpy as np, soundfile as sf, noisereduce as nr, cv2
P, RAW, WJ = os.path.abspath(sys.argv[1]), sys.argv[2], json.load(open(sys.argv[3])); E = json.load(open(P + "/edl.json")); SR = 48000; GAP = .2; PRE, POST = .06, .12; CW, CH = 940, 890
def pcm(f, af="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-af", af + f",aresample={SR}", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
x = pcm(RAW); hop = int(.05 * SR); fr = [x[i:i + hop] for i in range(0, len(x) - hop, hop)]; e = [float((f ** 2).mean()) for f in fr]; noise = np.concatenate([fr[i] for i in sorted(np.argsort(e)[:max(8, len(e) // 12)])])
y = nr.reduce_noise(y=x, sr=SR, y_noise=noise, stationary=True, prop_decrease=.86, n_std_thresh_stationary=1.5, freq_mask_smooth_hz=400, time_mask_smooth_ms=60, n_fft=2048); sf.write(P + "/_c.wav", y, SR)
CH_ = "highpass=f=85,lowpass=f=13500,equalizer=f=380:t=q:w=1.4:g=-3,equalizer=f=3200:t=q:w=1:g=3,deesser=i=0.35,acompressor=threshold=-21dB:ratio=3.2:attack=6:release=120:makeup=3,alimiter=limit=0.89,loudnorm=I=-15:TP=-1.5:LRA=7"
cust = pcm(P + "/_c.wav", CH_); nab = pcm(P + "/nabil.mp3", "loudnorm=I=-15:TP=-1.5:LRA=7"); NT = json.load(open(P + "/nabil.json"))
raw_n = re.findall(r"\{[^}]+\}\S*|\S+", open(P + "/nabil.txt").read()); ND = []; k = 0
for t in raw_n:
    n = len(t.strip("{}").split("|")[1].split()) if t[0] == "{" else 1; ND.append((t, NT[k:k + n])); k += n
assert k == len(NT), (k, len(NT))
def cutx(a, s, t): b = a[max(0, int(s * SR)):int(t * SR)].copy(); f = int(.012 * SR); b[:f] *= np.linspace(0, 1, f); b[-f:] *= np.linspace(1, 0, f); return b
aud = []; T = 0.0; words = []; times = []; vids = []; idx = []
for p in E["parts"]:
    t0 = T; i0 = len(words); segs = []
    if p[0] == "c":
        for a, b in p[1]:
            s, t = WJ[a]["start"] - PRE, WJ[b]["end"] + POST
            if b + 1 < len(WJ): t = min(t, WJ[b + 1]["start"] + .02) if WJ[b + 1]["start"] - WJ[b]["end"] < POST else t
            for w in WJ[a:b + 1]: words.append(w["text"]); times.append([round(T + w["start"] - s, 3), round(T + w["end"] - s, 3)])
            aud.append(cutx(cust, s, t)); segs.append([s, t]); T += len(aud[-1]) / SR
        z = p[2]
    else:
        ws = ND[p[1]:p[2] + 1]; s = max(0, ws[0][1][0][0] - PRE); t = ws[-1][1][-1][1] + POST
        for d, tt in ws:
            words.append(d); times += [[round(T + a - s, 3), round(T + b - s, 3)] for a, b in tt]
        aud.append(cutx(nab, s, t)); T += len(aud[-1]) / SR; z = p[4]; segs = [[p[3], p[3] + T - t0]] if p[3] is not None else []
        if len(p) > 5:  # B-roll under the VO: [[file, start, seconds (last one: null = until the line ends), [x,y,w,h]], ...]
            L = T - t0 + GAP; used = 0.0; segs = []
            for q, (src, st, ln, cr) in enumerate(p[5]): ln = ln if ln is not None else L - used; segs.append([st, st + ln, src, cr]); used += ln
            segs[-1][1] -= GAP
    aud.append(np.zeros(int(GAP * SR), np.float32)); T += GAP; idx.append(i0)
    if segs: segs[-1][1] += GAP; vids.append([segs, t0, T - t0, z])
open(P + "/vo.txt", "w").write(" ".join(words) + "\n"); json.dump(times, open(P + "/times.json", "w")); sf.write(P + "/_v.wav", np.concatenate(aud), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", P + "/_v.wav", "-b:a", "256k", P + "/voice.mp3"], check=True)
os.makedirs(P + "/assets/video", exist_ok=True); W0, H0 = map(int, subprocess.check_output(["ffmpeg", "-v", "error", "-i", RAW, "-frames:v", "1", "-f", "image2pipe", "-c:v", "ppm", "-"])[:15].split()[1:3]); cx, cy, cw, ch = E["crop"]; out = []
FACE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml") if E.get("sign") else None
def face(im): q = FACE.detectMultiScale(cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), None, fx=.5, fy=.5), 1.1, 5, minSize=(55, 55)); return max(q, key=lambda t: t[2]).astype(float) * 2 if len(q) else np.full(4, np.nan)
def med(B, i, k): return np.nanmedian(B[max(0, i - k):i + k + 1], 0)
def sign(A):  # portrait-mode background above the shoulders (hides shop signs); head ellipse follows the face and stays sharp
    F = np.array([face(im) for im in A]); out = []; H, W = A[0].shape[:2]; Y, X = np.mgrid[0:H, 0:W].astype(np.float32); C = F[:, :2] + F[:, 2:] / 2; R = np.array([med(np.hstack([C, F[:, 2:3]]), i, 20) for i in range(len(A))]); ok = (np.hypot(*(C - R[:, :2]).T) < R[:, 2] * .30) & (np.abs(F[:, 2] / R[:, 2] - 1) < .25); ix = np.arange(len(A)); F = np.stack([np.interp(ix, ix[ok], F[ok, c]) for c in range(4)], 1)
    for i, im in enumerate(A):
        x, y, w, h = med(F, i, 4) * .5 + F[max(0, i - 4):i + 5].mean(0) * .5; d = np.sqrt(((X - x - w / 2) / (w * .60)) ** 2 + ((Y - y - h * .42) / (h * .84)) ** 2); m = np.clip((d - 1) / .10, 0, 1) * np.clip((y + h * .92 - Y) / (h * .18), 0, 1)
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 2.3), (W, H), interpolation=cv2.INTER_LINEAR); out.append(cv2.blendLinear(b, im, m.astype(np.float32), (1 - m).astype(np.float32)))
    print("faces", int(ok.sum()), "/", len(A)); return out
for j, (segs, t0, d, z) in enumerate(vids):
    f = f"assets/video/c{j}.mp4"; enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{cw}x{ch}", "-r", "30", "-i", "-", "-vf", f"scale={CW}:{CH}:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.06", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", P + "/" + f], stdin=subprocess.PIPE); need = int(round(d * 30)) + 2; n = 0; last = None
    for si, (s, t, *br) in enumerate(segs):
        src, (bx, by, bw, bh) = br if br else (RAW, E["crop"]); zz = z * (1.1 if si % 2 and not br else 1); w, h = int(bw / zz), int(bh / zz); ox, oy = bx + (bw - w) // 2, by + int((bh - h) * .3)
        W0, H0 = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip().strip(",").split(","))
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, s):.3f}", "-i", src, "-t", f"{t - s + .07:.3f}", "-an", "-vf", "fps=30", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout; A = np.frombuffer(b, np.uint8).reshape(-1, H0, W0, 3); q = min(len(A), int(round((t - s) * 30))) if si + 1 < len(segs) else len(A)
        A = sign(A) if E.get("sign") and not br else A
        for im in A[:q]:
            if n >= need: break
            last = cv2.resize(im[oy:oy + h, ox:ox + w], (cw, ch), interpolation=cv2.INTER_LANCZOS4).tobytes(); enc.stdin.write(last); n += 1
    while n < need: enc.stdin.write(last); n += 1
    enc.stdin.close(); enc.wait(); out.append([f, round(t0, 3), round(d, 3)])
json.dump(out, open(P + "/clips.json", "w")); [os.remove(P + q) for q in ("/_c.wav", "/_v.wav")]
D = [re.sub(r"\{([^|]+)\|[^}]+\}", r"\1", w) for w in words]; print("T", round(T, 2), "parts at", idx); print(" ".join(f"{i}:{w}" for i, w in enumerate(D)))
