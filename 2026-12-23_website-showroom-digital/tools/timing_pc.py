"""Versi 16:9: ganti ayat pembuka sahaja ("... di skrin anda"), semua masa lain kekal sama dengan versi 9:16. -> work/<lang>/voice-pc.wav, timing-pc.json"""
import json, os, subprocess, sys, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000
N = dict(bm=(.08, 2.38, "Showroom|.24|.64 kini|.72|1.12 di|1.2|1.28 skrin|1.36|1.6 anda.|1.68|2.28"), en=(.05, 2.42, "The|.27|.32 showroom|.44|.8 is|.88|1.12 now|1.2|1.36 on|1.4|1.44 your|1.52|1.68 screen.|1.76|2.3"),
  ar=(.06, 2.33, "المعرض|.08|.56 الآن|.64|1.04 على|1.16|1.28 شاشتك.|1.36|2.24"))
for l, (off, cut, words) in N.items():
    if sys.argv[1:] and l not in sys.argv[1:]: continue
    diam = 0 if l == "ar" else .2   # senyapkan bunyi kecil sebelum perkataan pertama (BM/EN sahaja)
    o = f"{R}/work/{l}"; subprocess.run(f'ffmpeg -nostdin -v error -y -i "{R}/audio-asal/voice-pc-{l}.mp3" -af "highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120" -ar {SR} -ac 1 "{o}/p.wav"', shell=True, check=True)
    p, _ = sf.read(f"{o}/p.wav"); v, _ = sf.read(f"{o}/voice.wav"); n = int(cut * SR); q = np.concatenate([np.zeros(int(off * SR)), p])[:n].copy(); k = max(1920, int((diam + off) * SR)); q[:k] *= np.clip((np.arange(k) - (k - 1920)) / 960, 0, 1)
    f = int(.02 * SR); q[-f:] *= np.linspace(1, 0, f); a = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); q *= a(v[:n].mean(1)) / a(q); q = np.clip(q, -.84, .84)
    w = v.copy(); w[:n] = q[:, None]; w[n:n + f] *= np.linspace(0, 1, f)[:, None]; sf.write(f"{o}/voice-pc.wav", w, SR); print(l, "puncak", np.abs(q).max())
    J = json.load(open(f"{o}/timing.json")); W = [[x.split("|")[0], round(float(x.split("|")[1]) + off, 3), round(float(x.split("|")[2]) + off, 3)] for x in words.split()]; J["scenes"][0]["words"][:len(W)] = W; json.dump(J, open(f"{o}/timing-pc.json", "w"), ensure_ascii=False)
