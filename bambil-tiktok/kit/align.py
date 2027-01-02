# Word times for a known Malay script: forced alignment with the English acoustic model + a rule-based Malay -> ARPAbet dictionary.
# Usage: python3 align.py voice.mp3 vo.txt times.json      (or import align)
import re, sys, json, subprocess, tempfile, os
from pocketsphinx import Decoder
V = {"a": "AA", "e": "AH", "i": "IY", "o": "AO", "u": "UW"}; D = {"ng": "NG", "ny": "N Y", "sy": "SH", "kh": "K", "ai": "AY", "au": "AW"}
C = {"b": "B", "c": "CH", "d": "D", "f": "F", "g": "G", "h": "HH", "j": "JH", "k": "K", "l": "L", "m": "M", "n": "N", "p": "P", "q": "K", "r": "R", "s": "S", "t": "T", "v": "V", "w": "W", "x": "K S", "y": "Y", "z": "Z"}
X = {"premium": "P R IY M IY AH M", "executive": "EH G Z EH K Y UW T IH V", "car": "K AA R", "play": "P L EY", "lite": "L AY T", "update": "AH P D EY T", "check": "CH EH K", "team": "T IY M", "baby": "B EY B IY", "stroller": "S T R OW L ER", "boot": "B UW T", "slip": "S L IH P", "aircond": "EH R K AO N", "hybrid": "HH AY B R IH D", "z": "Z EH T", "a": "EY", "standard": "S T AE N D ER D", "bluetooth": "B L UW T UW TH", "ei": "EY", "racing": "R EY S IH NG", "sport": "S P AO R T", "refined": "R IH F AY N D", "sportiness": "S P AO R T IY N EH S", "sporty": "S P AO R T IY", "coolray": "K UW L R EY", "seat": "S IY T", "drive": "D R AY V", "sign": "S AY N", "blacklist": "B L AE K L IH S T", "loan": "L OW N", "airbag": "EH R B AE G", "dashboard": "D AE SH B AO R D", "mexico": "M EH K S IH K OW", "china": "CH AY N AH", "tag": "T AE G", "x": "EH K S"}
def ph(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if w in X: return X[w]
    o = []; i = 0
    while i < len(w):
        t = w[i:i + 2]
        if t in ("ai", "au") and i + 2 < len(w): o += [V[t[0]], V[t[1]]]; i += 2; continue
        if t in D: o.append(D[t]); i += 2; continue
        o.append(V.get(w[i]) or C[w[i]]); i += 1
    return " ".join(o)
def spoken(raw): return re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", raw).split()
def align(audio, words):
    pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-i", audio, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"])
    d = Decoder(lm=None, loglevel="FATAL", beam=1e-80, wbeam=1e-60, pbeam=1e-80); keys = []
    for i, w in enumerate(words): k = f"w{i:03d}"; d.add_word(k, ph(w), i == len(words) - 1); keys.append(k)
    d.set_align_text(" ".join(keys)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt(); T = {}
    for s in d.seg():
        if s.word in keys: T[s.word] = (s.start_frame / 100, (s.end_frame + 1) / 100)
    return [T.get(k) for k in keys]
if __name__ == "__main__":
    w = spoken(open(sys.argv[2]).read()); t = align(sys.argv[1], w); assert None not in t, [w[i] for i, x in enumerate(t) if x is None]
    json.dump(t, open(sys.argv[3], "w")); print(len(w), "words, last ends", t[-1][1])
