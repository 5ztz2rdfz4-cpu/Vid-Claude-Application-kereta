# Join the ElevenLabs clips (hook BM, doa Arab, maksud+CTA BM) into voice.mp3 + times.json + vo.txt.
# Word times come from ElevenLabs' own word timestamps, shifted by each cut.
import json, os, subprocess, numpy as np, soundfile as sf
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(P, "src_audio")
W = json.load(open(os.path.join(P, "tools/words.json")))  # {"a2":[[w,s,e],...], "b":..., "c":...}
SR = 44100
def load(n):
    subprocess.run(f'ffmpeg -nostdin -loglevel error -y -i "{S}/{n}.mp3" -ar {SR} -ac 1 "{S}/{n}.wav"', shell=True, check=True)
    return sf.read(f"{S}/{n}.wav")[0]
X = {n: load(n) for n in ("a2", "b", "c", "d")}
# (clip, t0, t1, silence_after)
PLAN = [("a2", 0.0, 4.98, 0.30), ("b", 0.0, 9.56, 0.30),
        ("c", 1.18, 5.45, 0.30), ("c", 5.78, 8.50, 0.30), ("c", 8.85, 12.02, 0.30),
        ("d", 0.0, 5.19, 0.30),                     # added line: Semoga perjalanan kita dipermudahkan...
        ("c", 12.46, 13.40, 0.30), ("c", 13.68, 16.92, 0.0)]
out = []; times = []; words = []; t = 0.0; F = int(0.012 * SR)
for clip, a, b, gap in PLAN:
    seg = X[clip][int(a * SR):int(b * SR)].copy()
    seg[:F] *= np.linspace(0, 1, F); seg[-F:] *= np.linspace(1, 0, F)
    for w, s, e in W[clip]:
        if s >= a - 0.02 and s < b:
            words.append(w); times.append([round(t + s - a, 3), round(t + min(e, b) - a, 3)])
    out += [seg, np.zeros(int(gap * SR))]; t += (b - a) + gap
y = np.concatenate(out)
sf.write(f"{S}/voice.wav", y, SR)
subprocess.run(f'ffmpeg -nostdin -loglevel error -y -i "{S}/voice.wav" -b:a 192k "{P}/voice.mp3"', shell=True, check=True)
json.dump(times, open(os.path.join(P, "times.json"), "w"))
open(os.path.join(P, "vo.txt"), "w").write(" ".join(words) + "\n")
print("voice", round(len(y) / SR, 2), "words", len(words), "last end", times[-1][1])
