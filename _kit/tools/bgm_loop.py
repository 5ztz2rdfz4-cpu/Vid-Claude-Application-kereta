# Loop a MusicGen candidate on a 32-beat boundary to the film length, then fade the tail.
import sys, numpy as np, soundfile as sf, librosa
src, out, total = sys.argv[1], sys.argv[2], float(sys.argv[3])
y, sr = librosa.load(src, sr=48000, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="samples")
bt = beats.astype(int)
a_i = 2; b_i = a_i + 32
while b_i >= len(bt): b_i -= 16
A, B = (bt[a_i], bt[b_i]) if 0 <= b_i < len(bt) and b_i > a_i else (0, 0)
if B - A < 6 * sr:  # beat tracking failed: loop the whole bed minus edges
    h = sr // 2; r = np.array([np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(0, len(y) - h, h)])
    good = np.where(r > 0.6 * np.median(r))[0]
    A, B = int(1.0 * sr), int(good[-1] * h)  # stop before the bed's own fade-out
print("tempo", tempo, "loop", A / sr, "->", B / sr)
xf = int(0.08 * sr)
need = int(total * sr)
outbuf = y[:B].copy()
seg = y[A:B]
while len(outbuf) < need + xf:
    r = np.linspace(0, 1, xf)
    tail = outbuf[-xf:] * (1 - r) + seg[:xf] * r
    outbuf = np.concatenate([outbuf[:-xf], tail, seg[xf:]])
outbuf = outbuf[:need]
fo = int(2.4 * sr)
outbuf[-fo:] *= np.linspace(1, 0, fo) ** 1.5
fi = int(0.4 * sr)
outbuf[:fi] *= np.linspace(0, 1, fi)
sf.write(out, np.stack([outbuf, outbuf], 1), sr, subtype="PCM_24")
