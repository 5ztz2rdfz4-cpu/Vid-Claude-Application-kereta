# Generates index.html, compositions/{intro,r1,r2,gov,hook,cta,captions,header}.html and the SFX list
# from tools/timeline.json (made by edl.py). bg.html and outro.html are hand-written.
#
#   python3 tools/build.py      (from the project root)
import json, html

TL = json.load(open("tools/timeline.json"))
PARTS = {p["id"]: p for p in TL["parts"]}
WORDS = TL["words"]
ORDER = ["hook", "intro", "r1", "r2", "gov", "cta"]
OUTRO_DUR = 4.4
GOVSRC = 47.35
HOLD = 0.5  # CTA holds a beat after the last word before the logo
END = round(TL["voice"], 3)
OSTART = round(PARTS["cta"]["start"] + PARTS["cta"]["dur"] + HOLD, 3)
TOTAL = round(OSTART + OUTRO_DUR, 3)


# scene windows: each scene owns its part plus half of the gaps around it
def win(pid):
    i = ORDER.index(pid)
    p = PARTS[pid]
    s = 0.0 if i == 0 else round((PARTS[ORDER[i - 1]]["start"] + PARTS[ORDER[i - 1]]["dur"] + p["start"]) / 2, 3)
    if i == len(ORDER) - 1:
        e = OSTART
    else:
        n = PARTS[ORDER[i + 1]]
        e = round((p["start"] + p["dur"] + n["start"]) / 2, 3)
    return s, round(e - s, 3)


def cue(pid, word, nth=0):
    """absolute time of a word's start (word compared without punctuation, case-insensitive)"""
    hits = [w for w in WORDS if w["part"] == pid and w["text"].strip(".,?!").lower() == word.lower()]
    if len(hits) <= nth:
        raise SystemExit(f"cue {word!r} not in {pid}")
    return hits[nth]["start"]


def rel(pid, word, nth=0):
    return round(cue(pid, word, nth) - win(pid)[0], 3)


# ---------------------------------------------------------------- icons (24x24 stroke)
ICONS = {
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.6"/>',
    "truck": '<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "smile": '<circle cx="12" cy="12" r="9"/><path d="M8 14.5c1 1.4 2.4 2 4 2s3-.6 4-2M9 9.5h.01M15 9.5h.01"/>',
    "hand": '<path d="M7 11l3-3 3 1 3-3 5 5-6 6-2-2-2 2-2-2-1 1-3-3z"/><path d="M3 10l4 1M21 10l-4-1"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "cap": '<path d="M2 9.5L12 5l10 4.5L12 14z"/><path d="M6 11.6V16c1.6 1.6 3.6 2.3 6 2.3s4.4-.7 6-2.3v-4.4M22 9.5V15"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h4"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.6-3 8-7 10-4-2-7-5.4-7-10V6z"/><path d="M9 12l2.2 2.2L15.2 10"/>',
    "nurse": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.5v7M8.5 12h7"/>',
    "car": '<path d="M5 16l1.6-5.2A2 2 0 0 1 8.5 9.4h7a2 2 0 0 1 1.9 1.4L19 16"/><rect x="3" y="15" width="18" height="4" rx="1.5"/><circle cx="7.5" cy="19.5" r="1.5"/><circle cx="16.5" cy="19.5" r="1.5"/>',
    "play": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l2 2M15 8l2 2"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
}
STAR_PATH = '<path d="M12 2.6l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.1l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/>'
STAR_FILL = f'<svg viewBox="0 0 24 24">{STAR_PATH}</svg>'
TICK = f'<div class="tick"><svg viewBox="0 0 24 24">{ICONS["check"]}</svg></div>'


def num(n):
    return f"<small data-layout-ignore>REVIEW</small><b>{n}</b>"


# ---------------------------------------------------------------- scene specs
def scenes():
    out = []
    # ---- intro: who the customer is (the host's own school teacher)
    mv, cu, cg = rel("intro", "Myvi"), rel("intro", "customer"), rel("intro", "cikgu")
    out.append({
        "pid": "intro", "cid": "intro", "num": f'<svg viewBox="0 0 24 24">{ICONS["cap"]}</svg>', "idx": -1, "prog": "",
        "t1": "Customer istimewa", "t2": "Cikgu sekolah aku!", "icon": "car", "cart": mv - 0.05, "t2size": 52,
        "css": """
    #pn-now { top: 1150px; display: flex; align-items: center; justify-content: space-between; }
    .nw { width: 400px; height: 146px; border-radius: 26px; padding: 0 24px; display: flex; align-items: center; gap: 18px;
      background: rgba(18, 18, 21, 0.94); border: 1.5px solid rgba(212, 168, 86, 0.55); box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
    .nw svg { width: 62px; height: 62px; stroke: #f0cf8a; fill: none; stroke-width: 1.9; stroke-linecap: round; stroke-linejoin: round; flex: 0 0 auto; }
    .nw small { display: block; font-size: 28px; font-weight: 800; letter-spacing: 0.14em; color: #e0b766; }
    .nw b { display: block; margin-top: 4px; font-size: 38px; font-weight: 900; line-height: 1.1; white-space: nowrap; }
    .nw.gold { background: linear-gradient(180deg, #f7e2ad 0%, #dcb064 55%, #b9883d 100%); color: #1a1307; border-color: #f7e2ad; }
    .nw.gold svg { stroke: #1a1307; } .nw.gold small { color: #5c4214; }
    #nw-a { width: 44px; height: 44px; flex: 0 0 auto; }
    #nw-a path { fill: none; stroke: #f0cf8a; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
    #pn-photo { left: 736px; top: 508px; width: 236px; height: 290px; padding: 10px 10px 48px; border-radius: 10px;
      background: #fbf8f1; box-shadow: 0 24px 50px rgba(0,0,0,0.55); }
    #pn-photo img { display: block; width: 216px; height: 232px; object-fit: cover; object-position: 50% 72%; border-radius: 4px; }
    #pn-photo span { position: absolute; left: 0; right: 0; bottom: 8px; text-align: center; font-size: 28px; font-weight: 900;
      letter-spacing: 0.08em; color: #9a6b22; }
""",
        "html": f"""    <div class="pn" id="pn-now">
      <div class="nw" id="nw0"><svg viewBox="0 0 24 24">{ICONS["cap"]}</svg><div><small>DULU</small><b>Cikgu aku</b></div></div>
      <svg id="nw-a" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" /></svg>
      <div class="nw gold" id="nw1"><svg viewBox="0 0 24 24">{ICONS["key"]}</svg><div><small>SEKARANG</small><b>Customer</b></div></div>
    </div>
    <div class="pn" id="pn-photo"><img src="assets/img/delivery.jpg" alt="" /><span>MYVI &#10003;</span></div>
""",
        "js": f"""      tl.fromTo("#pn-photo", {{ opacity: 0, scale: 0.6, rotation: 14, y: 40 }}, {{ opacity: 1, scale: 1, rotation: 5, y: 0, duration: 0.5, ease: "back.out(1.7)" }}, {mv + 0.1:.2f});
      tl.fromTo("#nw1", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "back.out(1.7)" }}, {cu - 0.08:.2f});
      tl.fromTo("#nw0", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "back.out(1.7)" }}, {cg - 0.08:.2f});
      tl.fromTo("#nw-a", {{ opacity: 0, x: -14 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {cg + 0.22:.2f});
      tl.fromTo("#nw0 b", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", transformOrigin: "0% 50%", immediateRender: false }}, {rel("intro", "sekolah"):.2f});""",
    })
    # ---- r1: the process, three praises on the spoken words
    pr, s1 = rel("r1", "proses"), rel("r1", "sangat")
    steps = [("Booking", "chat"), ("Proses", "list"), ("Dapat kereta", "key")]
    stp = "".join(f'<div class="sp" id="sp{i}"><div class="sp-dot"><svg viewBox="0 0 24 24">{ICONS[ic]}</svg></div><span>{t}</span></div>'
                  for i, (t, ic) in enumerate(steps))
    rows = [("Sangat mudah", ("mudah",)), ("Sangat mesra", ("mesra",)), ("Sangat menyenangkan", ("sangat", 2))]
    chk = "".join(f'<div class="ck" id="ck{i}">{TICK}<span>{t}</span></div>' for i, (t, _) in enumerate(rows))
    out.append({
        "pid": "r1", "cid": "r1", "num": num("01"), "idx": 0, "prog": "<i></i>" * 2,
        "t1": "Macam mana urusan?", "t2": "Sangat mudah!", "icon": "list", "cart": 0.7,
        "css": """
    #pn-steps { top: 1150px; height: 150px; }
    #sp-track { position: absolute; left: 80px; top: 44px; width: 720px; height: 6px; border-radius: 3px; background: rgba(255,255,255,0.18); }
    #sp-fill { position: absolute; left: 0; top: 0; width: 720px; height: 6px; border-radius: 3px; background: linear-gradient(90deg, #b9883d, #f3dca4); transform-origin: 0% 50%; }
    .sp { position: absolute; top: 0; width: 220px; margin-left: -110px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
    #sp0 { left: 80px; } #sp1 { left: 440px; } #sp2 { left: 780px; }
    .sp-dot { width: 92px; height: 92px; border-radius: 50%; background: #141416; border: 3px solid #e0b766; display: flex; align-items: center; justify-content: center;
      box-shadow: 0 0 24px rgba(212, 168, 86, 0.35); }
    .sp-dot svg { width: 44px; height: 44px; stroke: #f3dca4; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
    .sp span { font-size: 28px; font-weight: 800; color: #fff; white-space: nowrap; }
    #pn-check { top: 1112px; display: flex; flex-direction: column; gap: 12px; }
    .ck { display: flex; align-items: center; gap: 16px; font-size: 40px; font-weight: 800; color: #fff; text-shadow: 0 3px 12px rgba(0,0,0,0.6); }
""",
        "html": f"""    <div class="pn" id="pn-steps"><div id="sp-track"><div id="sp-fill"></div></div>{stp}</div>
    <div class="pn" id="pn-check">{chk}</div>
""",
        "js": f"""      tl.fromTo("#pn-steps", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0.4);
      tl.fromTo(S + ".sp", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, stagger: {min(.6, max(.2, (pr - 0.7) / 2)):.2f}, ease: "back.out(2)" }}, 0.6);
      tl.fromTo("#sp-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.3, ease: "power1.inOut" }}, 0.75);
      tl.to("#pn-steps", {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {s1 - 0.25:.2f});
      tl.set("#pn-check", {{ opacity: 1 }}, 0);
""" + "\n".join(
            f"""      tl.fromTo("#ck{i}", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(1.8)" }}, {rel('r1', *w) - 0.08:.2f});
      tl.fromTo("#ck{i} .tick", {{ scale: 0 }}, {{ scale: 1, duration: 0.28, ease: "back.out(2.6)" }}, {rel('r1', *w):.2f});"""
            for i, (_, w) in enumerate(rows)),
    })
    # ---- r2: the teacher's message
    nb, tm, kr = rel("r2", "Nabil"), rel("r2", "team"), rel("r2", "kereta")
    out.append({
        "pid": "r2", "cid": "r2", "num": num("02"), "idx": 1, "prog": "<i></i>" * 2, "t2size": 50,
        "t1": "Nak cari kereta?", "t2": "Cari Nabil & team!", "icon": "chat", "cart": 0.7,
        "css": """
    #pn-prof { top: 1150px; height: 140px; display: flex; align-items: center; gap: 22px; padding: 0 26px; border-radius: 28px;
      background: rgba(18, 18, 21, 0.94); border: 1.5px solid rgba(212, 168, 86, 0.55); box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
    #pf-av { width: 96px; height: 96px; border-radius: 50%; background: #0b0b0d; border: 3px solid #e0b766; display: flex; align-items: center; justify-content: center; flex: 0 0 auto; }
    #pf-av img { width: 66px; height: auto; }
    #pf-name { font-size: 42px; font-weight: 900; line-height: 1.05; white-space: nowrap; }
    #pf-co { font-size: 28px; font-weight: 700; letter-spacing: 0.04em; color: #e0b766; margin-top: 6px; white-space: nowrap; }
    #pf-badge { margin-left: auto; font-size: 28px; letter-spacing: 0.02em; padding: 10px 18px 10px 10px; }
    #pf-badge .tick { width: 40px; height: 40px; }
    #pn-follow { left: 496px; top: 512px; width: auto; display: flex; align-items: center; gap: 12px; padding: 10px 22px 10px 10px; border-radius: 999px;
      background: rgba(12, 12, 14, 0.86); border: 1.5px solid rgba(255, 45, 85, 0.75); font-size: 28px; font-weight: 700; white-space: nowrap; }
    #pn-follow i { width: 40px; height: 40px; border-radius: 50%; background: #ff2d55; display: flex; align-items: center; justify-content: center; font-style: normal; font-weight: 900; font-size: 32px; line-height: 1; }
""",
        "html": f"""    <div class="pn" id="pn-prof">
      <div id="pf-av"><img src="assets/logo/mark_ondark.png" alt="" /></div>
      <div><div id="pf-name">Nabil &amp; team</div><div id="pf-co">SALAM AUTOMOBILE</div></div>
      <div class="pn-stamp" id="pf-badge">{TICK}<span class="g-text">CIKGU SUGGEST</span></div>
    </div>
    <div class="pn" id="pn-follow"><i>+</i>Follow, ada cerita lain</div>
""",
        "js": f"""      tl.fromTo("#pn-prof", {{ opacity: 0, y: 30, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, {kr:.2f});
      tl.fromTo("#pf-av", {{ scale: 0.4, rotation: -30 }}, {{ scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, {kr + 0.1:.2f});
      tl.fromTo("#pf-name", {{ color: "#ffffff" }}, {{ color: "#f0cf8a", duration: 0.25 }}, {nb:.2f});
      tl.fromTo("#pf-badge", {{ opacity: 0, scale: 2, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.3, ease: "back.out(1.9)" }}, {nb + 0.1:.2f});
      tl.fromTo("#pn-follow", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "back.out(1.7)" }}, 1.1);
      tl.to("#pn-follow", {{ opacity: 0, x: 40, duration: 0.25, ease: "power2.in" }}, 4.2);""",
    })
    # ---- gov: government staff (Nabil's closing voice over quiet footage)
    kj, sg = rel("gov", "kerajaan"), rel("gov", "senang")
    jobs = "".join(f'<div class="jb" id="jb{i}"><svg viewBox="0 0 24 24">{ICONS[ic]}</svg>{n}</div>' for i, (n, ic) in enumerate((("Cikgu", "cap"), ("Nurse", "nurse"), ("Polis", "shield"))))
    out.append({
        "pid": "gov", "cid": "gov", "num": f'<svg viewBox="0 0 24 24">{ICONS["doc"]}</svg>', "idx": -1, "prog": "", "t2size": 48,
        "t1": "Kakitangan kerajaan?", "t2": "Loan biasanya senang", "icon": "check", "cart": 0.7,
        "css": """
    #pn-jobs { top: 1130px; display: flex; justify-content: space-between; }
    .jb { width: 280px; height: 104px; border-radius: 26px; display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 40px; font-weight: 900;
      background: rgba(18, 18, 21, 0.94); border: 1.5px solid rgba(212, 168, 86, 0.65); box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
    .jb svg { width: 52px; height: 52px; stroke: #f0cf8a; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
    #pn-tnc { top: 1262px; text-align: center; font-size: 28px; font-weight: 600; color: #d5d5dc; }
""",
        "html": f"""    <div class="pn" id="pn-jobs">{jobs}</div>
    <div class="pn" id="pn-tnc">Tertakluk kepada bank &amp; profil</div>
""",
        "js": f"""      tl.set("#pn-jobs", {{ opacity: 1 }}, 0);
      tl.fromTo(S + ".jb", {{ opacity: 0, y: 40, scale: 0.7 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, stagger: 0.2, ease: "back.out(2)" }}, {kj:.2f});
      tl.fromTo("#pn-tnc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {kj + 0.7:.2f});
      tl.fromTo(S + ".jb", {{ borderColor: "rgba(212,168,86,0.65)" }}, {{ borderColor: "rgba(247,226,173,1)", duration: 0.2, stagger: 0.08, immediateRender: false }}, {sg:.2f});""",
    })
    return out


def build_scene(sc):
    s, D = win(sc["pid"])
    src = open("tools/review.tpl.html").read()
    css = sc["css"]
    if sc.get("t2size"):
        css += f"    .rc-t2 {{ font-size: {sc['t2size']}px; }}\n"
    rep = {
        "%%CID%%": sc["cid"], "%%NUMHTML%%": sc["num"], "%%T1%%": sc["t1"], "%%T2%%": sc["t2"],
        "%%ICON%%": ICONS[sc["icon"]], "%%CARICON%%": ICONS["car"], "%%PROG%%": sc["prog"],
        "%%PANELCSS%%": css, "%%PANEL%%": sc["html"], "%%PANELJS%%": sc["js"], "%%D%%": str(D),
        "%%OUT%%": str(round(D - 0.2, 3)), "%%IDX%%": str(sc["idx"]), "%%CART%%": f'{sc["cart"]:.2f}',
    }
    for k, v in rep.items():
        src = src.replace(k, v)
    open(f"compositions/{sc['cid']}.html", "w").write(src)


# ---------------------------------------------------------------- captions
GOLD = {"mudah", "perodua", "myvi", "x", "cikgu", "sekolah", "menengah", "mesra", "menyenangkan", "nabil", "team", "kereta",
        "kerajaan", "senang", "komen", "senarai", "dokumen"}
RED = set()
BREAK = {("r2", "dengan"), ("intro", "cikgu"), ("gov", "biasanya")}   # start a new caption here so no word is left alone


def caption_groups():
    groups, cur = [], []
    for w in WORDS:
        if cur:
            prev = cur[-1]
            dur = w["end"] - cur[0]["start"]
            if (len(cur) >= 4 or prev["text"][-1] in ".,?!" or w["start"] - prev["end"] > 0.45
                    or w["part"] != prev["part"] or dur > 1.9 or (w["part"], w["text"]) in BREAK):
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
        p = PARTS[g[0]["part"]]
        en = min(nx, g[-1]["end"] + 0.6, p["start"] + p["dur"] + 0.1)
        spans = []
        for wi, w in enumerate(g):
            t = w["text"].rstrip(",.")
            k = t.lower().strip("?!")
            cls = "cw" + (" kg" if k in GOLD else "") + (" kr" if k in RED else "")
            spans.append(f'<span class="{cls}" id="cp-g{gi}w{wi}">{html.escape(t)}</span>')
        out.append(f'    <div class="cp-group" id="cp-g{gi}">{"".join(spans)}</div>')
        js.append({"g": gi, "s": round(st, 3), "e": round(en, 3), "w": [round(w["start"], 3) for w in g]})
    tpl = open("tools/captions.tpl.html").read()
    open("compositions/captions.html", "w").write(tpl.replace("%%GROUPS%%", "\n".join(out)).replace("%%DATA%%", json.dumps(js)))
    return len(groups)


# ---------------------------------------------------------------- hook / cta / header from templates
def fill(tpl, outp, rep):
    src = open(tpl).read()
    for k, v in rep.items():
        src = src.replace(k, str(v))
    open(outp, "w").write(src)


def video_tags(part, pos=None):
    """footage for one part; the first/last sub stretch over the scene window so the cut never shows black"""
    p = PARTS[part]
    s0, d0 = win(part)
    if part == "gov":   # quiet moment after the last praise (nobody is talking), under the closing voice
        p["subs"] = [{"start": s0, "dur": d0, "mstart": GOVSRC}]
    s1 = s0 + d0
    st = f' style="object-position:{pos}"' if pos else ""
    tags = []
    n = len(p["subs"])
    for i, s in enumerate(p["subs"]):
        a, b, ms = s["start"], s["start"] + s["dur"], s["mstart"]
        if i == 0:
            ms -= a - s0
            a = s0
        if i == n - 1:
            b = s1
        tags.append(f'<video id="v-{part}-{i}" class="fv" src="assets/video/footage.mp4" data-start="{round(a, 3)}" '
                    f'data-duration="{round(b - a, 3)}" data-media-start="{round(max(0, ms), 3)}" muted playsinline{st}></video>')
    return tags


def main():
    ng = build_captions()
    for sc in scenes():
        build_scene(sc)
    hs, hd = win("hook")
    cs, cd = win("cta")
    fill("tools/hook.tpl.html", "compositions/hook.html", {"%%D%%": hd, "%%MUDAH%%": round(cue("hook", "semuanya") - hs, 2)})
    fill("tools/cta.tpl.html", "compositions/cta.html", {
        "%%D%%": cd, "%%CIKGU%%": round(cue("cta", "CIKGU") - cs, 2), "%%REPLY%%": round(cue("cta", "reply") - cs, 2),
        "%%DOK%%": round(cue("cta", "dokumen") - cs, 2), "%%KAKI%%": round(cue("cta", "kakitangan") - cs, 2)})
    i0 = win("intro")[0]
    hdur = round(cs - i0, 3)
    fill("tools/header.tpl.html", "compositions/header.html", {"%%OUT%%": round(hdur - 0.3, 3)})

    body = []

    def comp(cid, start, dur, z, track=2, src=None):
        body.append(f'''      <div id="sc-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{src or cid}.html"
        data-start="{start}" data-duration="{dur}" data-track-index="{track}" data-width="1080" data-height="1920" style="z-index:{z}"></div>''')

    comp("bg", 0, OSTART, 1, 0)
    # footage: full-bleed hook / CTA, framed card for intro + reviews (wrappers untimed; videos carry timing)
    for pid in ORDER:
        cls = "fwrap" if pid in ("hook", "cta") else "cwrap"
        vis = "" if pid == "hook" else "; visibility:hidden"
        top = {"hook": "; top:190px", "cta": "; top:-70px; height:1990px"}.get(pid, "")
        body.append(f'      <div id="wrap-{pid}" class="{cls}" style="z-index:2{top}{vis}">')
        if pid == "cta":   # the handover photo (plates blurred) behind the closing card
            body.append('        <img id="v-cta-0" class="fv" src="assets/img/delivery.jpg" alt="" />')
        else:
            body += ["        " + t for t in video_tags(pid, None if cls == "fwrap" else "50% 47%")]
        body.append("      </div>")
    for pid in ORDER:
        s, d = win(pid)
        comp(pid, s, d, 3)
    comp("outro", OSTART, OUTRO_DUR, 6)
    comp("header", i0, hdur, 4, 3)
    body.append(f'''      <div id="sc-captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="{OSTART}" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:5"></div>''')
    body.append(f'''      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{END}" data-track-index="10" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="1" data-timeline-role="music"></audio>''')

    # ------------------------------------------------------------ sfx
    S = []
    busy = {}

    def sfx(name, f, t, vol, tr=12, mstart=None, dur=None):
        d = dur or {"click-soft": 0.36, "impact-bass-1": 2.1, "impact-bass-2": 2.55, "ping": 1.3, "pop": 0.72,
                    "sparkle": 1.8, "whoosh": 0.57, "whoosh-short": 0.57, "whoosh-cinematic": 3.0, "key-press": 0.43,
                    "riser": 2.0}[f]
        ms = f' data-media-start="{mstart}"' if mstart is not None else ""
        t0 = round(max(0, t), 3)
        tr = 12  # first Studio lane free over [t0, t0+d]
        while any(a < t0 + d and t0 < b for a, b in busy.get(tr, [])):
            tr += 1
        busy.setdefault(tr, []).append((t0, t0 + d))
        S.append(f'      <audio id="sfx-{name}" class="clip" src="assets/sfx/{f}.mp3" data-start="{round(max(0, t), 3)}" '
                 f'data-duration="{d}"{ms} data-track-index="{tr}" data-volume="{vol}"></audio>')

    # hook
    sfx("hk-hit", "impact-bass-1", 0.0, 0.38)
    sfx("hk-whoosh", "whoosh", 0.0, 0.4)
    sfx("hk-q", "pop", 0.35, 0.4)
    sfx("hk-ans", "ping", cue("hook", "semuanya") + 0.02, 0.32)
    sfx("hk-sp", "sparkle", cue("hook", "semuanya") + 0.05, 0.18)
    # scene cuts + title cards
    for pid in ORDER[1:]:
        s, _ = win(pid)
        sfx(f"{pid}-cut", "whoosh", s - 0.1, 0.42)
        if pid != "cta":
            sfx(f"{pid}-num", "pop", s + 0.16, 0.4)
            sfx(f"{pid}-t2", "click-soft", s + 0.42, 0.55)
    # intro
    sfx("in-photo", "pop", cue("intro", "Myvi") + 0.1, 0.45)
    sfx("in-now", "whoosh-short", cue("intro", "customer") - 0.08, 0.28)
    sfx("in-dulu", "whoosh-short", cue("intro", "cikgu") - 0.08, 0.28)
    sfx("in-cikgu", "ping", cue("intro", "sekolah"), 0.28)
    # r1 steps + praises
    r1s, pr = win("r1")[0], rel("r1", "proses")
    for i in range(3):
        sfx(f"r1-sp{i}", "pop", r1s + 0.6 + i * min(.6, max(.2, (pr - 0.7) / 2)), 0.3)
    for i, w in enumerate([("mudah",), ("mesra",), ("sangat", 2)]):
        sfx(f"r1-ck{i}", "click-soft", cue("r1", *w), 0.75)
    sfx("r1-ckp", "ping", cue("r1", "sangat", 2) + 0.05, 0.25)
    # r2 profile + badge
    sfx("r2-fol", "pop", win("r2")[0] + 1.1, 0.35)
    sfx("r2-prof", "whoosh-short", cue("r2", "kereta"), 0.3)
    sfx("r2-badge", "impact-bass-2", cue("r2", "Nabil") + 0.05, 0.28)
    # gov chips
    for i in range(3):
        sfx(f"gv-jb{i}", "pop", cue("gov", "kerajaan") + i * 0.2, 0.36)
    # cta: typing, send, reply
    ck = cue("cta", "CIKGU")
    for i in range(5):
        sfx(f"ct-key{i}", "key-press", ck + i * 0.09, 0.4)
    sfx("ct-send", "click-soft", ck + 0.62, 0.9)
    sfx("ct-reply", "ping", cue("cta", "reply") + 0.1, 0.32)
    sfx("ct-head", "pop", cs + 0.3, 0.4)
    # outro
    sfx("riser", "whoosh-cinematic", OSTART - 1.4, 0.28, 17, mstart=0.0, dur=2.2)
    sfx("logo-pop", "pop", OSTART + 0.5, 0.4, 13)
    sfx("logo-impact", "impact-bass-1", OSTART + 0.7, 0.42, 12)
    sfx("logo-a", "pop", OSTART + 1.0, 0.38, 14)
    sfx("logo-z", "pop", OSTART + 1.4, 0.42, 15)
    sfx("logo-spark", "sparkle", OSTART + 2.4, 0.25, 16)
    body += S

    # ------------------------------------------------------------ root timeline (footage moves)
    js = []
    for pid in ORDER:
        p, (s, d) = PARTS[pid], win(pid)
        if s > 0:
            js.append(f'tl.set("#wrap-{pid}", {{ visibility: "visible" }}, {s});')
        js.append(f'tl.set("#wrap-{pid}", {{ visibility: "hidden" }}, {round(s + d, 3)});')
    hs_, hd_ = win("hook")
    js.append(f'tl.fromTo("#wrap-hook", {{ scale: 1.14 }}, {{ scale: 1.26, duration: {hd_}, ease: "none" }}, 0);')
    for pid in ORDER[1:-1]:
        s, d = win(pid)
        js.append(f'tl.fromTo("#wrap-{pid}", {{ clipPath: "inset(46% 48% 46% 48% round 34px)" }}, '
                  f'{{ clipPath: "inset(0% 0% 0% 0% round 34px)", duration: 0.5, ease: "power3.inOut" }}, {s});')
    for pid in ORDER[1:]:
        s0, d0 = win(pid)
        subs = PARTS[pid]["subs"] or [{"start": s0, "dur": d0, "mstart": 0}]
        for i, sb in enumerate(subs):
            a = s0 if i == 0 else sb["start"]
            b = s0 + d0 if i == len(subs) - 1 else sb["start"] + sb["dur"]
            z0, z1 = (1.0, 1.045) if i % 2 == 0 else (1.09, 1.12)
            js.append(f'tl.fromTo("#v-{pid}-{i}", {{ scale: {z0} }}, {{ scale: {z1}, duration: {round(b - a, 3)}, ease: "none" }}, {round(a, 3)});')
    js.append(f'tl.fromTo("#wrap-cta", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {cs});')

    idx = open("tools/index.tpl.html").read()
    idx = idx.replace("%%TOTAL%%", str(TOTAL)).replace("%%BODY%%", "\n".join(body)).replace("%%JS%%", "\n      ".join(js))
    open("index.html", "w").write(idx)
    print("total", TOTAL, "outro at", OSTART, "caption groups", ng)
    for pid in ORDER:
        print(pid, win(pid))


if __name__ == "__main__":
    main()
