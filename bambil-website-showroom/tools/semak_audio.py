"""semak_audio.py <mix.wav> : suara lawan bunyi lain dalam jalur pertuturan 300-4000 Hz, setiap 2 saat"""
import sys, numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt
v, sr = sf.read("work/a/v.wav"); m0 = sf.read("work/a/mix0.wav")[0]; r = m0 * 2 - v; q = butter(4, [300, 4000], "band", fs=sr, output="sos"); v = sosfilt(q, v.mean(1)); r = sosfilt(q, r.mean(1)); on = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, "same")) > 10 ** (-36 / 20); db = lambda x: 10 * np.log10((x ** 2).mean() + 1e-12)
print(" ".join(f"{a}s:{db(v[a*sr:(a+2)*sr][on[a*sr:(a+2)*sr]]) - db(r[a*sr:(a+2)*sr][on[a*sr:(a+2)*sr]]):+.0f}" for a in range(0, 38, 2)), "dB (sasaran >= +4)")
