# Edit decision list -> cleaned voice track + timeline + word timings.
#
# Each part is one footage clip (rendered by plates.py from source time A) with one or more
# keep-ranges in source time. Inside every range, pauses longer than MAXGAP are tightened to
# KEEPGAP (cut at the quietest point), so the talk stays punchy. Audio for a part is denoised
# and mastered once over its whole range (voice.py), then the kept pieces are joined with
# 15 ms fades.
#
#   python3 tools/edl.py            (run from the project root)
#   -> assets/audio/voice.wav, tools/timeline.json
import json, sys, numpy as np, soundfile as sf

sys.path.insert(0, "tools")
from voice import load, denoise, master, SR

MAXGAP, KEEPGAP = 0.36, 0.18
TX_MAIN = "/home/user/work/tx_main.json"
TX_REV = "/home/user/work/tx_rev.json"
RAW = "/home/user/dl/raw/"
REV = "/home/user/dl/review/"

PARTS = [
    {"id": "hook", "src": RAW + "IMG_1111.MOV", "tx": (TX_MAIN, "IMG_1111.wav"), "A": 0.0,
     "keep": [(0.0, 8.66)], "nr": 0.8},
    {"id": "r1", "gap": 0.6, "src": REV + "IMG_6176.MOV", "tx": (TX_REV, "rev/IMG_6176.wav"), "A": 39.5,
     "keep": [(40.10, 47.05), (47.76, 49.58), (55.56, 57.20)], "nr": 0.85},
    {"id": "r2", "gap": 0.3, "src": REV + "IMG_4887.MOV", "tx": (TX_REV, "rev/IMG_4887.wav"), "A": 28.9,
     "keep": [(29.04, 35.34)], "nr": 0.85},
    {"id": "r3", "gap": 0.3, "src": REV + "IMG_6320.MOV", "tx": (TX_REV, "rev/IMG_6320.wav"), "A": 32.4,
     "keep": [(32.62, 36.22), (37.14, 42.80)], "nr": 0.85, "pre": 2.0},
    {"id": "r4", "gap": 0.3, "src": REV + "0109100c.mp4", "tx": (TX_REV, "rev/0109100c.wav"), "A": 27.7,
     "keep": [(27.80, 30.46), (37.94, 40.92), (42.28, 44.42)], "nr": 0.85},
    {"id": "r5", "gap": 0.3, "src": REV + "ace941c8.mp4", "tx": (TX_REV, "rev/ace941c8.wav"), "A": 26.6,
     "keep": [(26.90, 33.26), (43.00, 47.46)], "nr": 0.85},
    {"id": "cta", "gap": 0.45, "src": RAW + "IMG_1124.MOV", "tx": (TX_MAIN, "IMG_1124.wav"), "A": 0.0,
     "keep": [(0.0, 8.52)], "nr": 0.8},
]


def env(x):
    hop = int(0.01 * SR)
    n = len(x) // hop
    e = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1))
    return 20 * np.log10(e + 1e-9)


def tighten(x, base, r0, r1):
    """split [r0,r1] (source s) into sub-ranges with long pauses tightened"""
    seg = x[int((r0 - base) * SR): int((r1 - base) * SR)]
    db = env(seg)
    sm = np.convolve(db, np.ones(5) / 5, mode="same")
    speech = np.percentile(sm, 85)
    quiet = sm < speech - 17
    out = []
    a = 0
    i = 0
    n = len(quiet)
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            g = (j - i) * 0.01
            if g > MAXGAP and i > 0 and j < n:
                keep_half = KEEPGAP / 2
                out.append((a, i * 0.01 + keep_half))
                a = j * 0.01 - keep_half
            i = j
        else:
            i += 1
    out.append((a, (r1 - r0)))
    return [(r0 + s, r0 + e) for s, e in out if e - s > 0.08]


def main():
    tl = {"parts": [], "words": []}
    voice = []
    t = 0.0
    for p in PARTS:
        pre = p.get("pre", 0.8)
        base = max(0.0, p["keep"][0][0] - pre)
        end = p["keep"][-1][1] + 0.3
        x = load(p["src"], base, end)
        x = denoise(x, p["nr"])
        x = master(x)
        txf, key = p["tx"]
        words = [w for s in json.load(open(txf))[key] for w in s["words"]]
        gap = p.get("gap", 0.0)
        if gap:
            voice.append(np.zeros(int(gap * SR), np.float32))
            t += gap
        part = {"id": p["id"], "start": round(t - gap, 3), "gap": gap, "subs": []}
        for r0, r1 in p["keep"]:
            for s0, s1 in tighten(x, base, r0, r1):
                piece = x[int((s0 - base) * SR): int((s1 - base) * SR)].copy()
                f = int(0.015 * SR)
                ramp = np.linspace(0, 1, f)
                piece[:f] *= ramp
                piece[-f:] *= ramp[::-1]
                voice.append(piece)
                d = len(piece) / SR
                part["subs"].append({"start": round(t, 3), "dur": round(d, 3), "mstart": round(s0 - p["A"], 3),
                                     "src0": round(s0, 3)})
                for w in words:
                    if s0 - 0.08 <= w["s"] < s1 - 0.04:
                        tl["words"].append({"part": p["id"], "text": w["w"].strip(),
                                            "start": round(t + max(0, w["s"] - s0), 3),
                                            "end": round(t + min(s1, w["e"]) - s0, 3)})
                t += d
        # footage of the part starts during the lead-in gap (earlier media, same clip)
        # (only as far back as the clip has footage; the rest holds the previous clip)
        lead = min(gap, part["subs"][0]["mstart"])
        part["subs"][0]["start"] = round(part["subs"][0]["start"] - lead, 3)
        part["subs"][0]["dur"] = round(part["subs"][0]["dur"] + lead, 3)
        part["subs"][0]["mstart"] = round(part["subs"][0]["mstart"] - lead, 3)
        if gap - lead > 0.001:
            prev = tl["parts"][-1]
            prev["subs"][-1]["dur"] = round(prev["subs"][-1]["dur"] + gap - lead, 3)
            prev["dur"] = round(prev["dur"] + gap - lead, 3)
            part["start"] = round(part["start"] + gap - lead, 3)
        part["dur"] = round(t - part["start"], 3)
        tl["parts"].append(part)
        print(p["id"], part["start"], part["dur"], len(part["subs"]), "subs", flush=True)
    y = np.concatenate(voice)
    sf.write("assets/audio/voice.wav", y, SR, subtype="PCM_24")
    tl["voice"] = round(len(y) / SR, 3)
    json.dump(tl, open("tools/timeline.json", "w"), ensure_ascii=False, indent=1)
    print("voice total", tl["voice"])


if __name__ == "__main__":
    main()
