"""Campur suara + muzik + kesan bunyi -> satu wav, -14 LUFS."""
import os, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000
def ff(*c): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, c)], check=True)
def lufs(f): return float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(["ffmpeg", "-nostdin", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
def campur(R, KIT, FX, TOTAL, GO, out):
    T = f"{R}/work/a"; os.makedirs(T, exist_ok=True); n = int(TOTAL * SR)
    def load(f, name):
        p = f"{T}/{name}.wav"
        if not os.path.exists(p): ff("-i", f, "-ar", SR, "-ac", 2, p)
        return sf.read(p)[0]
    fit = lambda y: np.pad(y, ((0, max(0, n - len(y))), (0, 0)))[:n]
    v = sf.read(f"{R}/work/voice.wav")[0]; v = np.stack([v, v], 1) if v.ndim == 1 else v; v = fit(v)
    # muzik: penuh dari GO; sebelum itu bar yang sama ditapis (macam dengar dari luar litar), senyap sekejap sebelum GO
    ff("-i", f"{KIT}/punchy.mp3", "-af", "acompressor=threshold=-22dB:ratio=3:attack=8:release=160,loudnorm=I=-17:TP=-2:LRA=6", "-ar", SR, "-ac", 2, f"{T}/bgm_n.wav"); m = sf.read(f"{T}/bgm_n.wav")[0]
    bar = 60 / 117.5 * 4; g = int(GO * SR); s0 = int((bar * 4 - GO) * SR); a = m[s0:s0 + g].copy(); a = sosfilt(butter(4, 420, fs=SR, output="sos"), a, axis=0) * 1.5
    ramp = np.linspace(.75, 1.15, g)[:, None]; a = a * ramp; h = int(.2 * SR); a[-h:] *= np.linspace(1, 0, h)[:, None] ** 2
    b = np.zeros((n, 2)); b[:g] = a; k = m[:n - g]; b[g:g + len(k)] = k; f = int(1.1 * SR); b[-f:] *= np.linspace(1, 0, f)[:, None]
    sf.write(f"{T}/bgm_m.wav", b, SR); sf.write(f"{T}/v.wav", v, SR); subprocess.run(["python3", f"{KIT}/duck.py", f"{T}/bgm_m.wav", f"{T}/v.wav", f"{T}/bgm.wav", "2.5"], check=True); b = sf.read(f"{T}/bgm.wav")[0]
    t = np.arange(int(.26 * SR)) / SR; bip = (np.sin(2 * np.pi * 880 * t) + .35 * np.sin(2 * np.pi * 1760 * t)) * np.minimum(1, t / .004) * np.exp(-t * 9); BIP = np.stack([bip, bip], 1)
    fx = np.zeros((n, 2)); last = {}
    for name, at, vol, off, d, fo in sorted(FX, key=lambda x: x[1]):
        if at - last.get(name, -9) < .05: continue
        last[name] = at; own = f"{R}/audio/sfx/{name}.mp3"; y = BIP if name == "bip" else load(own if os.path.exists(own) else f"{KIT}/sfx/{name}.mp3", name); y = y / (np.abs(y).max() + 1e-9); y = y[int(off * SR):]; y = y[:int(d * SR)] if d else y; y = y.copy()
        if fo: q = min(len(y), int(fo * SR)); y[-q:] *= np.linspace(1, 0, q)[:, None]
        i = int(at * SR); y = y[:n - i]; fx[i:i + len(y)] += y * vol
    # kesan bunyi beralah bila suara bercakap, supaya setiap perkataan jelas
    hop = SR // 100; r = np.sqrt(np.convolve((v ** 2).mean(1), np.ones(2400) / 2400, "same"))[::hop]; on = np.convolve((20 * np.log10(r + 1e-9) > -36).astype(float), np.ones(13) / 13, "same") > .05; g_ = np.ones(len(on)); c = 1.
    for i, q in enumerate(on): c += ((.34 if q else 1) - c) * (.35 if q else .06); g_[i] = c
    fx[:int(10 * SR)] *= .78   # hook paling sesak
    fx *= np.interp(np.arange(n), np.arange(len(g_)) * hop, g_)[:, None]
    mix = (v + b + fx * .8) * .5; sf.write(f"{T}/mix0.wav", mix, SR); G = -14 - lufs(f"{T}/mix0.wav")
    for _ in range(3): ff("-i", f"{T}/mix0.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=60:level=0,aresample={SR}", out); G += -14 - lufs(out)
    print("audio", round(lufs(out), 2), "LUFS", round(len(sf.read(out)[0]) / SR, 2), "s")
