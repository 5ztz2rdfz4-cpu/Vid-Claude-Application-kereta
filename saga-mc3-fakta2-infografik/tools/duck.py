# Duck the music bed under the voice: -9 dB while speaking, smooth attack/release; set bed level.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
m, sr = sf.read(sys.argv[1]); v, sr2 = sf.read(sys.argv[2]); out = sys.argv[3]
assert sr == sr2
if v.ndim > 1: v = v.mean(1)
v = np.pad(v, (0, max(0, len(m) - len(v))))[: len(m)]
hop = int(0.01 * sr)
rms = np.sqrt(np.maximum(uniform_filter1d(v ** 2, size=int(0.05 * sr))[::hop], 0))
active = (20 * np.log10(rms + 1e-9) > -38).astype(float)
# hold speech state across short gaps so the bed doesn't pump between words
active = (uniform_filter1d(active, size=45) > 0.02).astype(float)
duck_db = -9.0
target = active * duck_db
g = np.zeros_like(target); cur = 0.0
for i, t in enumerate(target):
    k = 0.18 if t < cur else 0.025   # fast attack (~50 ms), slow release (~400 ms)
    cur += (t - cur) * k; g[i] = cur
gain = 10 ** (np.repeat(g, hop)[: len(m)] / 20)
gain = np.pad(gain, (0, len(m) - len(gain)), mode="edge")
base = 10 ** (float(sys.argv[4]) / 20)
y = m * (gain * base)[:, None]
sf.write(out, y, sr, subtype="PCM_24")
