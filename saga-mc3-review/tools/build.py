# Generates index.html, compositions/review-N.html, compositions/captions.html and the
# SFX list from tools/timeline.json (made by edl.py). Hand-written scenes (bg, hook, cta,
# outro, header) are left alone.
#
#   python3 tools/build.py      (from the project root)
import json, html

TL = json.load(open("tools/timeline.json"))
PARTS = {p["id"]: p for p in TL["parts"]}
WORDS = TL["words"]
OUTRO_DUR = 6.4
HOLD = 0.45  # CTA holds a beat after the last word before the logo
END = round(TL["voice"], 3)
OSTART = round(END + HOLD, 3)
TOTAL = round(OSTART + OUTRO_DUR, 3)
for _s in [TL["parts"][-1]["subs"][-1]]:
    _s["dur"] = round(_s["dur"] + HOLD, 3)
TL["parts"][-1]["dur"] = round(TL["parts"][-1]["dur"] + HOLD, 3)

# ---------------------------------------------------------------- review copy
ICONS = {
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "thumb": '<path d="M7 11v9H4v-9zM7 11l4-8a2.5 2.5 0 0 1 3 2.6L13.4 10H19a2 2 0 0 1 2 2.3l-1.2 6.5A2 2 0 0 1 17.8 20H7"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "car": '<path d="M5 16l1.6-5.2A2 2 0 0 1 8.5 9.4h7a2 2 0 0 1 1.9 1.4L19 16"/><rect x="3" y="15" width="18" height="4" rx="1.5"/><circle cx="7.5" cy="19.5" r="1.5"/><circle cx="16.5" cy="19.5" r="1.5"/>',
}

REVIEWS = [
    {"id": "r1", "n": "01", "icon": "brief", "t1": "Kerja susah", "t2": "nak apply loan?",
     "sub": "Dapat kereta sebelum Raya", "car": "Saga Premium • Space Grey",
     "stamp": "SEMUA DIURUSKAN", "cue": "uruskan", "pos": "50% 50%"},
    {"id": "r2", "n": "02", "icon": "chat", "t1": "Proses", "t2": "amat mudah",
     "sub": "Sentiasa follow up setiap soalan", "car": "Saga 1.5 Premium",
     "stamp": "SENTIASA FOLLOW UP", "cue": "follow", "pos": "50% 70%"},
    {"id": "r3", "n": "03", "icon": "bolt", "t1": "Servis laju", "t2": "& smooth",
     "sub": "Loan lulus, proses lancar", "car": "Saga 1.5 Executive • Snow White",
     "stamp": "LOAN LULUS", "cue": "lulus,", "pos": "50% 56%"},
    {"id": "r4", "n": "04", "icon": "clock", "t1": "Setel", "t2": "tak sampai sebulan",
     "sub": "Lepas loan, seminggu kereta sampai", "car": "Saga Premium S",
     "stamp": "SEMINGGU KERETA SAMPAI", "cue": "seminggu", "pos": "50% 46%"},
    {"id": "r5", "n": "05", "icon": "thumb", "t1": "Semua", "t2": "dipermudahkan",
     "sub": "Layanan baik dari awal", "car": "Saga Standard",
     "stamp": "MUDAH DAPAT SAGA", "cue": "dapatkan", "pos": "50% 70%"},
]

# ---------------------------------------------------------------- captions
DROP = {("r2", "ni?"), ("r1", "belajar"), ("r5", "Okey,")}
FIX = {"permudahan": "permudahkan", "MC3": "MC3"}
GOLD = {"skip", "kereta", "baru", "raya", "saga", "mc3", "salam", "automobile", "nabil", "mudah", "follow", "up",
        "laju", "smooth", "lulus", "sebulan", "seminggu", "dipermudahkan", "form", "bawah", "a", "z", "guide",
        "susah", "apply", "uruskan", "bank", "sampai", "baik", "bagus", "sentiasa", "permudahkan", "plan", "planning"}
RED = {"jangan"}


def key(t):
    return t.lower().strip(".,?!")


def caption_groups():
    ws = [w for w in WORDS if (w["part"], w["text"]) not in DROP]
    groups, cur = [], []
    for i, w in enumerate(ws):
        if cur:
            prev = cur[-1]
            dur = w["end"] - cur[0]["start"]
            brk = (len(cur) >= 4 or prev["text"][-1] in ".,?!" or w["start"] - prev["end"] > 0.45
                   or w["part"] != prev["part"] or dur > 1.9)
            if brk:
                groups.append(cur)
                cur = []
        cur.append(w)
    groups.append(cur)
    return groups


def build_captions():
    groups = caption_groups()
    out, js = [], []
    for gi, g in enumerate(groups):
        st = max(0.04, g[0]["start"] - 0.06)
        nx = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else END
        pp = PARTS[g[0]["part"]]
        en = min(nx, g[-1]["end"] + 0.6, pp["start"] + pp["dur"] - 0.02)
        spans = []
        for wi, w in enumerate(g):
            t = FIX.get(w["text"].strip(".,?!"), w["text"].strip(","))
            if w["text"].endswith((".", "?", "!")) and not t.endswith((".", "?", "!")):
                t = t + w["text"][-1]
            t = t.rstrip(".")
            k = key(t)
            cls = "cw" + (" kg" if k in GOLD else "") + (" kr" if k in RED else "")
            spans.append(f'<span class="{cls}" id="cp-g{gi}w{wi}">{html.escape(t)}</span>')
        out.append(f'    <div class="cp-group" id="cp-g{gi}">{"".join(spans)}</div>')
        js.append({"g": gi, "s": round(st, 3), "e": round(en, 3), "w": [round(w["start"], 3) for w in g]})
    tpl = open("tools/captions.tpl.html").read()
    open("compositions/captions.html", "w").write(
        tpl.replace("%%GROUPS%%", "\n".join(out)).replace("%%DATA%%", json.dumps(js)))
    return len(groups)


# ---------------------------------------------------------------- review scene
def cue_time(part, word):
    for w in WORDS:
        if w["part"] == part and w["text"] == word:
            return round(w["start"] - PARTS[part]["start"], 3)
    raise SystemExit(f"cue {word} not in {part}")


def build_review(r, idx):
    p = PARTS[r["id"]]
    D = p["dur"]
    cue = cue_time(r["id"], r["cue"])
    pid = r["id"]
    stamp_icon = ICONS["check"]
    src = open("tools/review.tpl.html").read()
    rep = {
        "%%ID%%": pid, "%%N%%": r["n"], "%%T1%%": r["t1"], "%%T2%%": r["t2"], "%%SUB%%": r["sub"],
        "%%CAR%%": r["car"], "%%STAMP%%": r["stamp"], "%%ICON%%": ICONS[r["icon"]],
        "%%CARICON%%": ICONS["car"], "%%CHECK%%": stamp_icon, "%%CUE%%": str(cue), "%%D%%": str(D),
        "%%OUT%%": str(round(D - 0.22, 3)), "%%IDX%%": str(idx),
    }
    for k, v in rep.items():
        src = src.replace(k, v)
    open(f"compositions/review-{pid}.html", "w").write(src)
    return cue


# ---------------------------------------------------------------- index
def video_tags(part, cls, pos=None):
    p = PARTS[part]
    tags = []
    for i, s in enumerate(p["subs"]):
        style = f' style="object-position:{pos}"' if pos else ""
        tags.append(
            f'<video id="v-{part}-{i}" class="fv" src="assets/video/{part}.mp4" data-start="{s["start"]}" '
            f'data-duration="{s["dur"]}" data-media-start="{s["mstart"]}" muted playsinline{style}></video>')
    return tags


def main():
    ng = build_captions()
    cues = {}
    for i, r in enumerate(REVIEWS):
        cues[r["id"]] = PARTS[r["id"]]["start"] + build_review(r, i)

    H, C = PARTS["hook"], PARTS["cta"]
    R1, R5 = PARTS["r1"], PARTS["r5"]
    body = []
    body.append(f'''      <div id="bg" data-composition-id="bg" data-composition-src="compositions/bg.html"
        data-start="0" data-duration="{OSTART}" data-track-index="0" data-width="1080" data-height="1920" style="z-index:1"></div>''')
    # full-bleed footage: hook
    body.append('      <div id="wrap-hook" class="fwrap" style="z-index:2">')
    body += ["        " + t for t in video_tags("hook", "full")]
    body.append("      </div>")
    # framed footage: reviews
    for r in REVIEWS:
        p = PARTS[r["id"]]
        body.append(f'      <div id="wrap-{r["id"]}" class="cwrap" style="z-index:2; visibility:hidden">')
        body += ["        " + t for t in video_tags(r["id"], "card", r["pos"])]
        body.append("      </div>")
    body.append('      <div id="wrap-cta" class="fwrap" style="z-index:2; visibility:hidden">')
    body += ["        " + t for t in video_tags("cta", "full")]
    body.append("      </div>")
    # scene overlays
    body.append(f'''      <div id="hook" data-composition-id="hook" data-composition-src="compositions/hook.html"
        data-start="0" data-duration="{H["dur"]}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:3"></div>''')
    for r in REVIEWS:
        p = PARTS[r["id"]]
        body.append(f'''      <div id="rv-{r["id"]}" data-composition-id="review-{r["id"]}" data-composition-src="compositions/review-{r["id"]}.html"
        data-start="{p["start"]}" data-duration="{p["dur"]}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:3"></div>''')
    body.append(f'''      <div id="cta" data-composition-id="cta" data-composition-src="compositions/cta.html"
        data-start="{C["start"]}" data-duration="{C["dur"]}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:3"></div>''')
    body.append(f'''      <div id="outro" data-composition-id="outro" data-composition-src="compositions/outro.html"
        data-start="{OSTART}" data-duration="{OUTRO_DUR}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:6"></div>''')
    hd0, hd1 = R1["start"], round(R5["start"] + R5["dur"], 3)
    body.append(f'''      <div id="header" data-composition-id="header" data-composition-src="compositions/header.html"
        data-start="{hd0}" data-duration="{round(hd1 - hd0, 3)}" data-track-index="3" data-width="1080" data-height="1920" style="z-index:4"></div>''')
    body.append(f'''      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{END}" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:5"></div>''')
    body.append(f'''      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="1"></audio>''')

    # ------------------------------------------------------------ sfx
    S = []

    def sfx(name, f, t, vol, tr=12, mstart=None, dur=None):
        d = dur or {"click-soft": 0.36, "impact-bass-1": 2.1, "impact-bass-2": 2.55, "ping": 1.3, "pop": 0.72,
                    "sparkle": 1.8, "whoosh": 0.57, "whoosh-short": 0.57, "whoosh-cinematic": 3.0, "key-press": 0.43}[f]
        ms = f' data-media-start="{mstart}"' if mstart is not None else ""
        S.append(f'      <audio id="sfx-{name}" class="clip" src="assets/sfx/{f}.mp3" data-start="{round(t, 3)}" '
                 f'data-duration="{d}"{ms} data-track-index="{tr}" data-volume="{vol}"></audio>')

    sfx("hk-whoosh", "whoosh", 0.0, 0.45)
    sfx("hk-skip", "impact-bass-1", 0.06, 0.4, 13)
    sfx("hk-skip-pop", "pop", 0.08, 0.5, 14)
    sfx("hk-a2", "whoosh-short", 2.88, 0.3)
    sfx("hk-raya", "pop", 3.45, 0.5, 13)
    sfx("hk-raya-sp", "sparkle", 3.5, 0.2, 14)
    sfx("hk-b1", "whoosh-short", 4.08, 0.3)
    sfx("hk-saga", "impact-bass-2", 6.35, 0.38, 13)
    sfx("hk-brk", "whoosh-short", 6.55, 0.25, 14)
    sfx("hk-lbl", "click-soft", 6.95, 0.7)
    sfx("hk-salam", "ping", 7.6, 0.28, 12)
    for r in REVIEWS:
        p = PARTS[r["id"]]
        t0 = p["start"]
        sfx(f'{r["id"]}-cut', "whoosh", t0 - 0.08, 0.45, 12)
        sfx(f'{r["id"]}-num', "pop", t0 + 0.2, 0.45, 13)
        sfx(f'{r["id"]}-title', "click-soft", t0 + 0.42, 0.6, 14)
        sfx(f'{r["id"]}-stars', "key-press", t0 + 0.75, 0.5, 15)
        sfx(f'{r["id"]}-stamp', "pop", cues[r["id"]] - 0.02, 0.5, 13)
        sfx(f'{r["id"]}-stamp-p', "ping", cues[r["id"]] + 0.06, 0.25, 14)
    c0 = C["start"]
    cw = {w["text"]: w["start"] for w in WORDS if w["part"] == "cta"}
    sfx("ct-cut", "whoosh", c0 - 0.08, 0.45)
    sfx("ct-head", "pop", c0 + 0.3, 0.4, 13)
    sfx("ct-saga", "pop", cw["Saga"], 0.45, 14)
    sfx("ct-btn", "pop", cw["isi"] + 0.02, 0.55, 13)
    sfx("ct-tap", "click-soft", cw["bawah"] + 0.05, 1.0, 14)
    sfx("ct-az", "whoosh-short", cw["Kita"] + 0.02, 0.3, 12)
    sfx("ct-a", "pop", cw["A"], 0.5, 13)
    sfx("ct-z", "ping", cw["Z."], 0.35, 14)
    sfx("riser", "whoosh-cinematic", OSTART - 1.6, 0.3, 15, mstart=0.0, dur=2.4)
    sfx("logo-impact", "impact-bass-1", OSTART + 0.85, 0.42, 12)
    sfx("logo-pop", "pop", OSTART + 0.55, 0.4, 13)
    sfx("logo-a", "pop", OSTART + 1.84, 0.4, 14)
    sfx("logo-z", "pop", OSTART + 2.72, 0.45, 14)
    sfx("logo-spark", "sparkle", OSTART + 3.0, 0.25, 13)
    body += S

    # ------------------------------------------------------------ root timeline (footage moves)
    js = []
    # wrappers are untimed (videos inside carry the timing); show each only in its window
    for pid in ["hook"] + [r["id"] for r in REVIEWS] + ["cta"]:
        p = PARTS[pid]
        if p["start"] > 0:
            js.append(f'tl.set("#wrap-{pid}", {{ visibility: "visible" }}, {p["start"]});')
        js.append(f'tl.set("#wrap-{pid}", {{ visibility: "hidden" }}, {round(p["start"] + p["dur"], 3)});')
    js.append(f'tl.fromTo("#wrap-hook", {{ scale: 1 }}, {{ scale: 1.13, duration: {H["dur"]}, ease: "none" }}, 0);')
    for r in REVIEWS:
        p = PARTS[r["id"]]
        t0 = p["start"]
        js.append(f'tl.fromTo("#wrap-{r["id"]}", {{ clipPath: "inset(46% 48% 46% 48% round 34px)" }}, '
                  f'{{ clipPath: "inset(0% 0% 0% 0% round 34px)", duration: 0.5, ease: "power3.inOut" }}, {t0});')
        for i, s in enumerate(p["subs"]):
            z0, z1 = (1.0, 1.045) if i % 2 == 0 else (1.09, 1.12)
            js.append(f'tl.fromTo("#v-{r["id"]}-{i}", {{ scale: {z0} }}, {{ scale: {z1}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    for i, s in enumerate(C["subs"]):
        z0, z1 = (1.0, 1.05) if i % 2 == 0 else (1.1, 1.13)
        js.append(f'tl.fromTo("#v-cta-{i}", {{ scale: {z0} }}, {{ scale: {z1}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    js.append(f'tl.fromTo("#wrap-cta", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {C["start"]});')

    idx = open("tools/index.tpl.html").read()
    idx = (idx.replace("%%TOTAL%%", str(TOTAL)).replace("%%BODY%%", "\n".join(body))
           .replace("%%JS%%", "\n      ".join(js)))
    open("index.html", "w").write(idx)
    print("total", TOTAL, "caption groups", ng, "cues", cues)


if __name__ == "__main__":
    main()
