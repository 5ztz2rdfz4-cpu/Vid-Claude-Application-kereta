"""Masa perkataan (ElevenLabs) + rehat antara babak -> work/masa.json, work/voice.wav. guna: python3 tools/masa.py"""
import json, os, subprocess, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000; W = f"{R}/work"; os.makedirs(W, exist_ok=True)
IDS = ["hook", "pameran", "banding", "kira", "gaji", "semak", "cta", "outro"]; LEAD = .08; GAP = [.14, .26, .26, .26, .26, .24, .95]; TOTAL = 39.4
L = [[(a, float(b), float(c)) for a, b, c in (w.split("|") for w in ln.split())] for ln in open(f"{R}/audio/perkataan.txt").read().strip().split("\n")]
def run(c): subprocess.run(c, shell=True, check=True)
run(f'ffmpeg -nostdin -v error -y -i "{R}/audio/voice.mp3" -ar {SR} -ac 1 "{W}/raw.wav"'); v, _ = sf.read(f"{W}/raw.wav"); rms = uniform_filter1d(v ** 2, int(.02 * SR)); cuts = [0]
for a, b in zip(L, L[1:]): i, j = int((a[-1][2] - .1) * SR), int((b[0][1] + .03) * SR); cuts.append(i + int(np.argmin(rms[i:j])))   # potong pada titik paling senyap
cuts.append(len(v)); parts = [np.zeros(int(LEAD * SR))]; pos = len(parts[0]); S = []
for k, ln in enumerate(L):
    off = (pos - cuts[k]) / SR; seg = v[cuts[k]:cuts[k + 1]].copy(); f = int(.006 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    S.append(dict(id=IDS[k], words=[[w, round(s + off, 3), round(e + off, 3)] for w, s, e in ln])); parts.append(seg); pos += len(seg)
    if k < len(L) - 1: g = int(GAP[k] * SR); parts.append(np.zeros(g)); pos += g
y = np.concatenate(parts); n = int(TOTAL * SR); print("suara tamat", S[-1]["words"][-1][2], "panjang", round(len(y) / SR, 2)); y = np.pad(y, (0, max(0, n - len(y))))[:n]; sf.write(f"{W}/v.wav", y, SR)
run(f'ffmpeg -nostdin -v error -y -i "{W}/v.wav" -af "highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120,loudnorm=I=-14.5:TP=-1.5:LRA=8" -ar {SR} -ac 2 "{W}/voice.wav"')
for k, s in enumerate(S): s["t0"] = 0 if k == 0 else round(s["words"][0][1] - (.5 if s["id"] == "outro" else .24), 3)
for k, s in enumerate(S): s["t1"] = S[k + 1]["t0"] if k < len(S) - 1 else TOTAL
json.dump(dict(total=TOTAL, scenes=S), open(f"{W}/masa.json", "w"), indent=0, ensure_ascii=False); [print(s["id"], s["t0"], s["t1"], [(w[0], w[1]) for w in s["words"]]) for s in S]
