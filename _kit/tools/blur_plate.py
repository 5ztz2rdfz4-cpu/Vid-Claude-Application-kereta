# plate.py in.mp4 out.mp4 x y w h : follow one plate by template matching (box given on frame 0) and blur it
import sys, cv2, subprocess, numpy as np
src, out = sys.argv[1:3]; x, y, w, h = map(int, sys.argv[3:]); c = cv2.VideoCapture(src); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
H, W = F[0].shape[:2]; T = F[0][y:y+h, x:x+w].copy(); p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","fast","-crf","14","-g","15","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE); lo = 1
for f in F:
    a, b = max(0, x-60), max(0, y-60); R = f[b:y+h+60, a:x+w+60]; m = cv2.matchTemplate(R, T, cv2.TM_CCOEFF_NORMED); _, v, _, q = cv2.minMaxLoc(m); lo = min(lo, v); x, y = a+q[0], b+q[1]
    T = f[y:y+h, x:x+w].copy(); g = 6; X, Y_, X2, Y2 = max(0,x-g), max(0,y-g), min(W,x+w+g), min(H,y+h+g); z = f[Y_:Y2, X:X2]; s = cv2.resize(z, (6, 2), interpolation=cv2.INTER_AREA); f[Y_:Y2, X:X2] = cv2.GaussianBlur(cv2.resize(s, (X2-X, Y2-Y_), interpolation=cv2.INTER_CUBIC), (0,0), 5); p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(len(F), "frames, lowest match", round(lo, 2))
