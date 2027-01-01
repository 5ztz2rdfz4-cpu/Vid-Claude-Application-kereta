# Salam Automobile AD engine: hard-sell video ads (same house theme as gen.py, stronger motion design).
# Usage: python3 _kit/ads.py <project_dir> [--audio]     project_dir holds spec.py, vo.txt, times.json, voice.mp3
#        word numbers for cues: python3 _kit/gen.py <project_dir> --words
# spec.py defines: BGM, OUTRO, GOLD, RED, NOTE and build(A) which calls A.scene(...) and the Scene helpers below.
# Cue format everywhere: int = word index, float = seconds from scene start, (int, off) = word + offset seconds.
import sys, os, json, re, shutil, subprocess, math, html as H
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(KIT, "base"); ADS = os.path.join(KIT, "ads")
P = os.path.abspath(sys.argv[1])
RAW = open(os.path.join(P, "vo.txt")).read().strip(); TIMES0 = json.load(open(os.path.join(P, "times.json")))
CLIPS = json.load(open(os.path.join(P, "clips.json"))) if os.path.exists(os.path.join(P, "clips.json")) else []   # customer footage cards made by clip.py
PAUSE = 0.0 if CLIPS else 0.30; OUTRO_D = 3.4
SPOKEN = re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", RAW).split(); assert len(SPOKEN) == len(TIMES0), (len(SPOKEN), len(TIMES0))
INSERTS = []; shift = 0.0; T2 = []
for i, (a, b) in enumerate(TIMES0):
    T2.append([round(a + shift, 3), round(b + shift, 3)])
    if i + 1 < len(TIMES0) and SPOKEN[i][-1] in ".?!":
        g = TIMES0[i + 1][0] - b
        if g < PAUSE: INSERTS.append((round(b + g / 2, 3), round(PAUSE - g, 3))); shift += PAUSE - g
TIMES0 = T2; W = []; k = 0
for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}(\S*)|(\S+)", RAW):
    if m.group(4): W.append({"text": m.group(4), "start": TIMES0[k][0], "end": TIMES0[k][1]}); k += 1
    else:
        n = len(m.group(2).split()); W.append({"text": m.group(1) + m.group(3), "start": TIMES0[k][0], "end": TIMES0[k + n - 1][1]}); k += n
VEND = W[-1]["end"]; CTA_END = round(VEND + 0.45, 3); TOTAL = round(CTA_END + OUTRO_D, 3)
SP = {}; exec(open(os.path.join(P, "spec.py")).read(), SP); assert TOTAL <= min(60, SP.get("MAXD", 40)), TOTAL   # 40 s; customer reviews may set MAXD up to 60
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
for d in ["compositions", "assets/audio", "assets/img", "renders"]: os.makedirs(os.path.join(P, d), exist_ok=True)
for f in ["hyperframes.json", "package.json", ".gitignore"]: shutil.copy(os.path.join(BASE, f), P)
for d in ["assets/logo", "assets/sfx"]: shutil.copytree(os.path.join(BASE, d), os.path.join(P, d), dirs_exist_ok=True)
CAR_H = json.load(open(os.path.join(ADS, "cars/h.json")))
def asset(sub, name):
    src = name if os.path.isabs(name) else os.path.join(ADS, sub, name); dst = os.path.join(P, "assets/img", os.path.basename(src))
    if not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst): shutil.copy(src, dst)
    return "assets/img/" + os.path.basename(src)
def mk(s):  # *gold* !red! ~green~ | = line break
    s = H.escape(s, quote=False)
    for a, c in ((r"\*(.+?)\*", "g-text"), (r"!(.+?)!", "r-text"), (r"~(.+?)~", "gr-text")): s = re.sub(a, rf'<span class="{c}">\1</span>', s)
    return s.replace("|", "<br />")
IC = {
 "check": '<path d="M5 12l5 5 9-10"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>', "chat": '<path d="M4 5h16v11H9l-5 4z"/>', "warn": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 "money": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/>', "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
 "bank": '<path d="M3 21h18M4 18h16M6 18v-7M10 18v-7M14 18v-7M18 18v-7M3 9l9-5 9 5z"/>', "car": '<path d="M3 16v-4l2-5h14l2 5v4z"/><path d="M4 12h16"/><circle cx="7.5" cy="17" r="1.8"/><circle cx="16.5" cy="17" r="1.8"/>',
 "wrench": '<path d="M14.5 6a4 4 0 0 0 5 5l-9 9-3.5-3.5 9-9"/><path d="M14.5 6l2.5-2.5"/>', "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>', "fuel": '<path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16M3 21h12M6.5 7h5v4h-5z"/><path d="M14 11h2a2 2 0 0 1 2 2v3a1.6 1.6 0 0 0 3 0V9l-3-3"/>',
 "park": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M10 17V8h3a2.6 2.6 0 0 1 0 5.3h-3"/>', "gear": '<circle cx="6" cy="5" r="1.8"/><circle cx="12" cy="5" r="1.8"/><circle cx="18" cy="5" r="1.8"/><path d="M6 7v10M12 7v12M18 7v5H6"/>',
 "engine": '<path d="M5 9h3l2-2h5v2h2l2 3v5h-3l-2 2H9l-2-3H5z"/><path d="M2 10v6M11 4h4M13 4v3M21 11v5"/>', "airbag": '<circle cx="9" cy="5" r="2.2"/><path d="M8 9c-2 3-2 6 0 9h5l3 3"/><circle cx="16" cy="11" r="4.4"/>',
 "screen": '<rect x="2.5" y="5" width="19" height="13" rx="2"/><path d="M9 21h6M7 9h3M7 13h6M15 9h2v4h-2z"/>', "led": '<path d="M3 7c7-3 11-2 11 5s-4 8-11 5c2-3 2-7 0-10z"/><path d="M17 8h4M17 12h4M17 16h4"/>', "meter": '<path d="M4 18a9 9 0 1 1 16 0"/><path d="M12 14l4-5"/><circle cx="12" cy="14" r="1.4"/>',
 "key": '<circle cx="8" cy="8" r="4.5"/><path d="M11.5 11.5L20 20M16 16l2.5-2.5M18 18l2-2"/>', "boot": '<path d="M3 10h18v9H3z"/><path d="M8 10V7a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v3M3 14h18"/>', "home": '<path d="M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6"/>',
 "road": '<path d="M8 3L3 21M16 3l5 18M12 4v3M12 10v4M12 17v4"/>', "seat": '<path d="M8 4c-1 5 0 9 1 11h8M8 4h3l1 8h4v8M9 15l-1 5"/>', "brake": '<circle cx="12" cy="12" r="6"/><path d="M12 9v4M12 15.4v.1M4 6a10 10 0 0 0 0 12M20 6a10 10 0 0 1 0 12"/>', "eye": '<path d="M2 12c4-6 16-6 20 0-4 6-16 6-20 0z"/><circle cx="12" cy="12" r="3"/>',
 "family": '<circle cx="8" cy="7" r="2.6"/><circle cx="16" cy="7" r="2.6"/><circle cx="12" cy="13" r="2"/><path d="M3 20c0-5 2-8 5-8M21 20c0-5-2-8-5-8M8.5 20c0-3 1.5-4.500 3.500-4.500s3.500 1.500 3.500 4.500"/>', "rain": '<path d="M6 13a4 4 0 0 1 1-8 5.500 5.500 0 0 1 10.500 1.500A3.500 3.500 0 0 1 17.500 13z"/><path d="M8 16l-1 4M12.500 16l-1 4M17 16l-1 4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>', "phone": '<rect x="7" y="2.500" width="10" height="19" rx="2.500"/><path d="M11 18.500h2"/>', "coffee": '<path d="M4 9h13v5a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6z"/><path d="M17 11h2a2.500 2.500 0 0 1 0 5h-2M8 3v3M12 3v3"/>', "rice": '<path d="M3 12h18a9 9 0 0 1-18 0z"/><path d="M6 12c0-6 12-6 12 0M9 21h6"/>', "search": '<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21M7.800 10.600l2 2 3.400-3.800"/>', "wa": '<path d="M12 3a9 9 0 0 0-7.800 13.500L3 21l4.700-1.200A9 9 0 1 0 12 3z"/><path d="M9 8.500c0 4 3 6.500 6.500 6.500l.5-2-2-1-1 1c-1-.5-2-1.500-2.300-2.500l1-1-.8-2z"/>',
}
from PIL import ImageFont
_F = ImageFont.truetype(os.path.join(ADS, "font/Montserrat-900.ttf"), 200)
def tw(t, ls=-.02): t = re.sub(r"[*!~]", "", t) if len(t) > 2 else t; return max(_F.getlength(q) / 200 + ls * len(q) for q in t.split("|"))
def ico(n, s=96, st=""): return f'<div class="ic" style="width:{s}px;height:{s}px;{st}"><svg viewBox="0 0 24 24">{IC[n]}</svg></div>'

class Scene:
    def __init__(s, sid, s0, s1, tr): s.id, s.s0, s.s1, s.tr = sid, s0, s1, tr; s.D = round((s1 if s1 is not None else s0 + 3) - s0, 3); s.tw = []; s.sfx = []; s.h = []; s.n = 0; s.bg = []; s.kw = {}
    def L(s, a):
        if isinstance(a, tuple): return round(max(0.0, s.L(a[0]) + a[1]), 3)
        if isinstance(a, int): return round(max(0.0, W[a]["start"] - s.s0 - .06), 3)
        return round(float(a), 3)
    def nid(s): s.n += 1; return f"{s.id}-{s.n}"
    def add(s, js): s.tw.append(js)
    def ft(s, sel, a, b, d, t, ease="power3.out", extra=""): s.add(f'tl.fromTo("{sel}",{{{a}}},{{{b},duration:{d},ease:"{ease}"{extra}}},{t});')
    def to(s, sel, b, d, t, ease="power2.out"): s.add(f'tl.to("{sel}",{{{b},duration:{d},ease:"{ease}"}},{round(t,3)});')
    def fx(s, name, at, vol=.35, **k): s.sfx.append((name, round(s.s0 + s.L(at), 3), vol, k))
    def out(s, sel, until, mode="fade"):
        if until is None: return
        t = max(0, s.L(until) - .04)
        s.to(sel, {"fade": "opacity:0,scale:.92", "up": "opacity:0,y:-70", "left": "opacity:0,x:-220", "right": "opacity:0,x:220", "drop": "opacity:0,y:90"}[mode], .16, t, "power2.in")
    # ---- backdrop ----
    def stage(s, y=1010, halo=(540, 760, 1050), rays=True, tone="", hz=True, spin=26, grid=True, speed=1.0):
        hx, hy, hw = halo; r = s.nid()
        if rays:
            s.bg.append(f'<img class="rays" id="{r}r" src="{asset("", "rays.webp")}" alt="" style="left:{hx-850}px;top:{hy-850}px" />'); s.ft(f"#{r}r", "rotation:0", f"rotation:{spin}", s.D, 0, "none")
        s.bg.append(f'<div class="halo {tone}" id="{r}h" style="left:{hx-hw/2:.0f}px;top:{hy-hw/2:.0f}px;width:{hw}px;height:{hw}px"></div>'); s.ft(f"#{r}h", "scale:.7,opacity:.3", "scale:1,opacity:1", .5, 0)
        s.add(f'tl.fromTo("#{r}h",{{scale:1}},{{scale:1.12,duration:{max(.6,(s.D-.5)/4):.2f},yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},.5);')
        s.bg.append(f'<div class="floor {tone}" style="top:{y}px"></div>' + (f'<div class="hz {tone}" style="top:{y}px"></div>' if hz else ""))
        if grid:
            fh = 1920 - y; c = "255,90,110" if tone == "red" else "236,196,116"; rl = "".join(f'<line x1="{540+k*46}" y1="0" x2="{540+k*330}" y2="{fh}" stroke="rgba({c},.2)" stroke-width="2"/>' for k in range(-7, 8))
            s.bg.append(f'<div class="fgrid" style="top:{y}px;height:{fh}px"><svg width="1080" height="{fh}" viewBox="0 0 1080 {fh}" style="position:absolute;inset:0">{rl}</svg>' + "".join(f'<div class="fl" id="{r}l{k}" style="background:rgba({c},.34)"></div>' for k in range(6)) + '</div>')
            for k in range(6): s.add(f'tl.fromTo("#{r}l{k}",{{y:0}},{{y:{fh},duration:{s.D},ease:function(p){{const q=(p*{max(1, round(s.D / 2.2 * speed, 2))}+{k}/6)%1;return q*q*q;}}}},0);')
    def back(s, text, y=470, size=330, drift=-90):
        i = s.nid(); s.bg.append(f'<div class="back" id="{i}" style="top:{y}px;font-size:{size}px">{H.escape(text)}</div>'); s.ft("#" + i, f"x:{-drift},opacity:0", "opacity:1", .3, 0); s.add(f'tl.fromTo("#{i}",{{x:{-drift}}},{{x:{drift},duration:{s.D},ease:"none"}},0);')
    # ---- car ----
    def car(s, name, x=40, y=560, w=1000, at=0.0, enter="left", until=None, exit="fade", sweep=.75, float_=True, z=2, snd=True, dark=None, css=""):
        i = s.nid(); t = s.L(at); h = CAR_H[name] / 1200 * w; src = asset("cars", name + ".webp"); m = asset("cars", name + "_m.webp")
        s.h.append(f'<div class="carw" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;z-index:{z}"><img src="{src}" alt="" /><div class="sweep" id="{i}s" style="height:{h:.0f}px;-webkit-mask-image:url({m});mask-image:url({m})"></div></div>')
        E = {"left": ("x:-1250,opacity:1", "x:0", .55, "power4.out"), "right": ("x:1250,opacity:1", "x:0", .55, "power4.out"), "drop": ("y:-900,opacity:1", "y:0", .5, "bounce.out"), "zoom": ("scale:.25,opacity:0", "scale:1,opacity:1", .4, "back.out(1.5)"), "punch": ("scale:1.8,opacity:0", "scale:1,opacity:1", .3, "power4.out"), "up": ("y:420,opacity:0", "y:0,opacity:1", .45, "power4.out"), "cut": ("opacity:0", "opacity:1", .01, "none")}[enter]
        s.ft("#" + i, E[0], E[1], E[2], t, E[3])
        if dark is not None:   # silhouette until the cue, then the lights come on
            c = s.L(dark); s.add(f'tl.set("#{i} img",{{filter:"brightness(.13) contrast(1.25) drop-shadow(0 0 9px rgba(243,220,164,.5))"}},0);' + (f'tl.set("#{i} img",{{filter:"none"}},{c});' if c < s.D - .05 else "")); c < s.D - .05 and (s.flash(c, .8), s.fx("impact-bass-1", c, .45))
        if enter in ("left", "right"):  # speed streaks + small brake settle
            sg = 1 if enter == "left" else -1
            for j in range(7):
                k = f"{i}k{j}"; yy = y + h * (.18 + j * .12); wd = 300 + (j * 97) % 260
                s.h.append(f'<div class="streak" id="{k}" style="left:{200+(j*131)%420}px;top:{yy:.0f}px;width:{wd}px;opacity:0;transform:scaleX({sg})"></div>')
                s.add(f'tl.fromTo("#{k}",{{x:{-1300*sg},opacity:.9,scaleX:{sg}}},{{x:{1100*sg},opacity:0,scaleX:{sg},duration:{.42+j%3*.07:.2f},ease:"power2.out",immediateRender:false}},{t+.02*j:.3f});')
            s.add(f'tl.fromTo("#{i}",{{rotation:0}},{{rotation:{1.1*sg},duration:.12,yoyo:true,repeat:1,ease:"sine.out",transformOrigin:"75% 90%",immediateRender:false}},{t+.36:.3f});')
            if snd: s.fx("car-pass", max(0.0, t - .12), .42)
        elif enter == "drop":
            if snd: s.fx("impact-bass-2", t + .17, .5)
            s.shake(t + .18, 16); s.dust(x + w * .5, y + h * .97, t + .18)
        elif enter in ("punch", "zoom") and snd: s.fx("impact-bass-1", t, .4); s.fx("whoosh", t, .3)
        if sweep is not None: s.add(f'tl.fromTo("#{i}s",{{backgroundPosition:"130% 0"}},{{backgroundPosition:"-40% 0",duration:.75,ease:"power2.inOut"}},{t+sweep:.3f});')
        s.out("#" + i, until, exit); return i
    def swap(s, names, cues, x=40, y=560, w=1000, until=None):  # colour/model swap on cuts with a light pop
        for j, (n, c) in enumerate(zip(names, cues)):
            t = s.L(c); nx = cues[j + 1] if j + 1 < len(cues) else until
            i = s.car(n, x, y, w, c, "cut" if j else "left", None, sweep=.05 if j else .7, snd=not j)
            if j: s.add(f'tl.fromTo("#{i}",{{scale:1.07}},{{scale:1,duration:.25,ease:"power3.out",immediateRender:false}},{t});'); s.flash(c, .35); s.fx("whoosh-short", c, .3)
            if nx is not None: s.add(f'tl.set("#{i}",{{opacity:0}},{s.L(nx)});')
    # ---- text ----
    def txt(s, text, y, size=100, at=0.0, fx="slam", x=0, w=1080, align="center", cls="", until=None, exit="fade", rot=0, snd=True, z=5, ls=None):
        pad = {"box": .68, "rbox": .68, "dbox": 1.0}.get(cls, 0); size = round(min(size, min(w, 905) / (tw(text, -.02 if ls is None else ls) + pad)), 1)
        i = s.nid(); t = s.L(at); st = f"left:{x}px;top:{y}px;width:{w}px;text-align:{align};font-size:{size}px;z-index:{z}" + (f";letter-spacing:{ls}em" if ls is not None else "")
        s.h.append(f'<div class="tx {cls} {"msk" if fx=="up" else ""}" id="{i}" style="{st}"><span class="in" id="{i}i">{mk(text)}</span></div>')
        r = f",rotation:{rot}"
        if fx == "slam": s.ft(f"#{i}i", f"scale:2.3,opacity:0{r}", f"scale:1,opacity:1{r}", .24, t, "power4.in"); s.add(f'tl.fromTo("#{i}i",{{scale:1}},{{scale:1.06,duration:.08,yoyo:true,repeat:1,ease:"power1.out",immediateRender:false}},{t+.24:.3f});'); snd and s.fx("impact-bass-1", max(0, t + .16), .34)
        elif fx == "up": s.ft(f"#{i}i", "yPercent:115", "yPercent:0", .38, t, "power4.out"); snd and s.fx("whoosh-short", t, .2)
        elif fx == "pop": s.ft(f"#{i}i", f"scale:.3,opacity:0{r}", f"scale:1,opacity:1{r}", .32, t, "back.out(2.2)"); snd and s.fx("pop", t, .36)
        elif fx == "left": s.ft(f"#{i}i", f"x:-520,opacity:0,skewX:18{r}", f"x:0,opacity:1,skewX:0{r}", .34, t, "power4.out"); snd and s.fx("whoosh-short", t, .24)
        elif fx == "right": s.ft(f"#{i}i", f"x:520,opacity:0,skewX:-18{r}", f"x:0,opacity:1,skewX:0{r}", .34, t, "power4.out"); snd and s.fx("whoosh-short", t, .24)
        elif fx == "in": s.ft(f"#{i}i", f"opacity:1,scale:1.12{r}", f"opacity:1,scale:1{r}", .3, t, "power3.out")
        elif fx == "fade": s.ft(f"#{i}i", "opacity:0,y:18", "opacity:1,y:0", .3, t)
        s.out("#" + i, until, exit); return i
    def kin(s, words, y, size=150, x=0, w=1080, until=None, fx="slam", gap=1.05):  # [(cue, "TEXT"), ...] stacked kinetic lines
        for j, (c, tx) in enumerate(words): s.txt(tx, y + int(j * size * gap), size, c, fx if j % 2 == 0 or fx != "side" else fx, x, w, until=until, snd=True)
    # ---- price odometer ----
    def odo(s, num, y, size=200, at=0.0, dur_=.85, pre="RM", suf="", x=0, w=1080, until=None, exit="fade", hit=True, snd=True, cls="g-text", z=6, fly=True):
        ems = sum(.5 if c == "1" else .665 if c.isdigit() else .3 for c in num) + (.46 * 1.62 + .06 if pre else 0) + (.3 * .66 * len(suf) + .06 if suf else 0); size = int(min(size, min(w, 905) / ems))
        i = s.nid(); t = s.L(at); cols = ""; j = 0
        for ch in num:
            if ch.isdigit():
                n = 10 * (1 + j % 2) + int(ch); cells = "".join(f'<span class="{cls}">{q % 10}</span>' for q in range(n + 1)); one = " one" if ch == "1" else ""
                cols += f'<span class="dg{one}"><span class="st" id="{i}d{j}">{cells}</span></span>'
                s.add(f'tl.fromTo("#{i}d{j}",{{y:0}},{{y:{-n*size*1.12:.1f},duration:{dur_*(.62+.38*j/max(1,sum(c.isdigit() for c in num)-1)):.2f},ease:"power3.out"}},{t});'); j += 1
            else: cols += f'<span class="sp {cls}">{ch}</span>'
        p = f'<span class="pre {cls}">{pre}</span>' if pre else ""; q = f'<span class="suf">{mk(suf)}</span>' if suf else ""
        s.h.append(f'<div class="odo" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;z-index:{z}"><div class="in" id="{i}i">{p}{cols}{q}</div></div>')
        s.ft(f"#{i}i", "scale:.6,opacity:0", "scale:1,opacity:1", .25, t, "back.out(1.6)")
        if snd: s.fx("counter", t, .3)
        if hit:
            e = t + dur_; s.add(f'tl.fromTo("#{i}i",{{scale:1}},{{scale:1.13,duration:.09,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{e:.3f});')
            s.burst(x + w / 2, y + size * .56, e, size * 1.9); s.shake(e, 9)
            if snd: s.fx("cash", e - .02, .4); s.fx("impact-bass-1", e, .34)
        s.out("#" + i, until, exit); return i
    def strike(s, text, y, size=96, at=0.0, cut=None, x=0, w=1080, until=None):
        size = round(min(size, 850 / tw(text, 0))); i = s.nid(); t = s.L(at); s.h.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;display:flex;justify-content:center;z-index:5" id="{i}"><div class="strike" style="position:relative;font-size:{size}px">{mk(text)}<div class="ln" id="{i}l"></div></div></div>')
        s.ft("#" + i, "opacity:0,y:40", "opacity:1,y:0", .28, t); c = s.L(cut) if cut is not None else t + .5; s.add(f'tl.fromTo("#{i}l",{{scaleX:0,rotation:-5}},{{scaleX:1,rotation:-5,duration:.2,ease:"power4.out"}},{c});'); s.fx("whoosh-short", c, .34); s.fx("wrong", c + .02, .16); s.out("#" + i, until); return i
    # ---- blocks ----
    def photo(s, img, x=70, y=420, w=940, h=760, at=0.0, until=None, frm="right", label="", sub="", icon=None, pos="50% 50%", rot=0, snd=True, exit="left", z=3, lsize=62, zoom=1.16):
        i = s.nid(); t = s.L(at); src = asset("img", img + ".webp") if not img.startswith("/") else asset("img", img)
        bar = f'<div class="bar">{ico(icon, 104) if icon else ""}<div><div class="t" style="font-size:{lsize}px">{mk(label)}</div>' + (f'<div class="s">{mk(sub)}</div>' if sub else "") + "</div></div>" if label else ""
        s.h.append(f'<div class="pcard" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><img id="{i}m" src="{src}" alt="" style="object-position:{pos}" />{bar}</div>')
        F = {"right": "x:1260,rotation:9", "left": "x:-1260,rotation:-9", "up": "y:1700,rotation:4", "zoom": "scale:1.7,opacity:0,rotation:0", "small": "scale:.2,opacity:0,rotation:-14"}[frm]
        s.ft("#" + i, F, f"x:0,y:0,scale:1,opacity:1,rotation:{rot}", .36, t, "power4.out"); d = max(.6, (s.L(until) if until is not None else s.D) - t)
        s.add(f'tl.fromTo("#{i}m",{{scale:{zoom}}},{{scale:1,duration:{d:.2f},ease:"none"}},{t});')
        if snd: s.fx("whoosh-short", t, .32); s.fx("pop", t + .14, .26)
        s.out("#" + i, until, exit); return i
    def pill(s, text, x, y, at=0.0, icon="check", until=None, frm="left", size=36, z=6):
        i = s.nid(); t = s.L(at); s.h.append(f'<div class="pill" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;z-index:{z}">{ico(icon, 66)}<span>{mk(text)}</span></div>')
        s.ft("#" + i, {"left": "x:-260,opacity:0", "right": "x:260,opacity:0", "up": "y:80,opacity:0"}[frm], "x:0,y:0,opacity:1", .34, t, "back.out(1.5)"); s.fx("pop", t, .36); s.out("#" + i, until); return i
    def star(s, l1, l2, x, y, d=300, at=0.0, until=None, tone="red", s1=30, s2=54, l3="", s3=28):
        s2 = int(min(s2, d * .78 / (.66 * max(1, len(l2))))); s1 = int(min(s1, d * .7 / (.70 * max(1, len(l1))))); s3 = int(min(s3, d * .66 / (.66 * max(1, len(l3)))))
        i = s.nid(); t = s.L(at); pts = " ".join(f"{50+ (49 if k%2==0 else 42)*math.cos(math.pi*k/16):.2f},{50+(49 if k%2==0 else 42)*math.sin(math.pi*k/16):.2f}" for k in range(32))
        g = ("#ff6a7b", "#d1203a", "#8f0f22", "#ffd9de", "#fff") if tone == "red" else ("#fbe9b9", "#e0b05c", "#a87430", "#fff6da", "#1b1407")
        s.h.append(f'<div class="star" id="{i}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:7"><svg viewBox="0 0 100 100" id="{i}s"><defs><radialGradient id="{i}g" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="{g[0]}"/><stop offset=".55" stop-color="{g[1]}"/><stop offset="1" stop-color="{g[2]}"/></radialGradient></defs><polygon points="{pts}" fill="url(#{i}g)" stroke="{g[3]}" stroke-width="1"/></svg>'
                   f'<div class="tt" style="color:{g[4]}"><div style="font-size:{s1}px;letter-spacing:.06em">{mk(l1)}</div><div style="font-size:{s2}px;margin-top:4px;letter-spacing:-.02em">{mk(l2)}</div>' + (f'<div style="font-size:{s3}px;margin-top:4px">{mk(l3)}</div>' if l3 else "") + '</div></div>')
        s.ft("#" + i, "scale:3,opacity:0,rotation:-40", "scale:1,opacity:1,rotation:0", .3, t, "power4.in"); s.add(f'tl.fromTo("#{i}",{{scale:1}},{{scale:1.09,duration:.32,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{t+.34:.3f});')
        s.ft(f"#{i}s", "rotation:0", "rotation:26", max(1, s.D - t), t, "none"); s.fx("impact-bass-1", t + .22, .4); s.fx("sparkle", t + .26, .16); s.shake(t + .3, 8); s.out("#" + i, until); return i
    def stamp(s, text, x, y, size=90, at=0.0, rot=-11, until=None, color=None, z=8):
        size = round(min(size, (1015 - x) / (tw(text, .04) + .95))); i = s.nid(); t = s.L(at); c = f";color:{color};border-color:{color}" if color else ""
        s.h.append(f'<div class="stampx" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;z-index:{z}{c}">{mk(text)}</div>'); s.ft("#" + i, f"scale:2.6,opacity:0,rotation:{rot+14}", f"scale:1,opacity:1,rotation:{rot}", .2, t, "power4.in"); s.fx("impact-bass-1", t + .14, .4); s.shake(t + .2, 12); s.out("#" + i, until); return i
    def el(s, inner, x, y, w=None, h=None, at=0.0, fx="up", until=None, exit="fade", css="", cls="", z=5, rot=0, snd="pop", vol=.34, d=.36):
        i = s.nid(); t = s.L(at); dim = (f"width:{w}px;" if w else "") + (f"height:{h}px;" if h else "")
        s.h.append(f'<div class="{cls}" id="{i}" style="position:absolute;left:{x}px;top:{y}px;{dim}z-index:{z};{css}">{inner.replace("%%", i)}</div>')
        F = {"up": ("y:120,opacity:0", "power4.out"), "down": ("y:-160,opacity:0", "power4.out"), "left": ("x:-700,opacity:0", "power4.out"), "right": ("x:700,opacity:0", "power4.out"), "pop": ("scale:.3,opacity:0", "back.out(1.9)"), "slam": ("scale:2.4,opacity:0", "power4.in"), "fade": ("opacity:0", "power2.out"), "cut": ("opacity:0", "none")}[fx]
        s.ft("#" + i, F[0] + f",rotation:{rot}", f"x:0,y:0,scale:1,opacity:1,rotation:{rot}", {"cut": .01, "slam": .22}.get(fx, d), t, F[1])
        if snd: s.fx("impact-bass-1" if fx == "slam" else snd, t + (.12 if fx == "slam" else 0), vol)
        s.out("#" + i, until, exit); return i
    def zoom(s, at, k=1.12, d=.22, ease="power3.out"): s.to(f"#{s.id}-cam", f"scale:{k}", d, s.L(at), ease)
    def html(s, h): i = s.nid(); s.h.append(h.replace("%%", i)); return i
    # ---- energy ----
    def shake(s, at, a=10):
        t = s.L(at) if not isinstance(at, float) else round(at, 3); s.add(f'tl.to("#{s.id}-cam",{{keyframes:[{{x:{-a},y:{a*.6:.1f},duration:.045}},{{x:{a*.8:.1f},y:{-a*.5:.1f},duration:.05}},{{x:{-a*.45:.1f},y:{a*.3:.1f},duration:.05}},{{x:0,y:0,duration:.07}}]}},{t:.3f});')
    def burst(s, x, y, at, r=360, n=14):
        i = s.nid(); t = s.L(at); s.h.append(f'<div class="ringx" id="{i}" style="left:{x-r/2:.0f}px;top:{y-r/2:.0f}px;width:{r:.0f}px;height:{r:.0f}px;opacity:0;z-index:4"></div>')
        s.add(f'tl.fromTo("#{i}",{{scale:.25,opacity:.95}},{{scale:1.9,opacity:0,duration:.55,ease:"power2.out",immediateRender:false}},{t});')
        for k in range(n):
            a = 2 * math.pi * k / n + .2; d0, d1 = r * .42, r * (1.0 + (k * 7 % 5) * .11); q = f"{i}p{k}"; deg = math.degrees(a) + 90
            s.h.append(f'<div class="spark" id="{q}" style="left:{x-5:.0f}px;top:{y-22:.0f}px;opacity:0;z-index:4"></div>')
            s.add(f'tl.fromTo("#{q}",{{x:{d0*math.cos(a):.0f},y:{d0*math.sin(a)*.62:.0f},rotation:{deg:.0f},scaleY:1,opacity:1}},{{x:{d1*math.cos(a):.0f},y:{d1*math.sin(a)*.62:.0f},rotation:{deg:.0f},scaleY:.15,opacity:0,duration:{.4+(k%3)*.08:.2f},ease:"power2.out",immediateRender:false}},{t});')
    def dust(s, x, y, at):
        t = s.L(at)
        for k in range(8):
            i = s.nid(); d = 110 + k * 17 % 60; sg = -1 if k % 2 else 1; s.h.append(f'<div id="{i}" style="position:absolute;left:{x-d/2:.0f}px;top:{y-d/2:.0f}px;width:{d}px;height:{d}px;border-radius:50%;background:radial-gradient(closest-side,rgba(240,214,160,.5),rgba(212,168,86,0));opacity:0;z-index:3"></div>')
            s.add(f'tl.fromTo("#{i}",{{x:{sg*120},scale:.4,opacity:.9}},{{x:{sg*(330+k*42)},y:{-20-k*9},scale:1.7,opacity:0,duration:.7,ease:"power2.out",immediateRender:false}},{t});')
    def flash(s, at, a=.6):
        i = s.nid(); t = s.L(at); s.h.append(f'<div id="{i}" style="position:absolute;inset:0;background:radial-gradient(900px 1000px at 50% 40%,rgba(255,244,214,.95),rgba(236,190,104,.25) 70%,rgba(0,0,0,0));opacity:0;z-index:30"></div>')
        s.add(f'tl.fromTo("#{i}",{{opacity:{a}}},{{opacity:0,duration:.32,ease:"power2.out",immediateRender:false}},{t});')
    # ---- closing call to action ----
    def cta(s, car, w_klik, w_link, w_now, w_semak, w_free, kicker="NAK TAHU LAYAK KE TAK?", form="Semak kelayakan", f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Axia / Bezza / Saga"), ("NO. WHATSAPP", "01_-___ ____")), btn="SEMAK KELAYAKAN", carw=760, carx=12, l2="*SEKARANG*", free="PERCUMA!", shot=None, foot="LINK KAT BIO&nbsp; / &nbsp;BUTANG KAT BAWAH"):
        s.stage(y=985, halo=(400, 800, 980)); s.txt(kicker, 300, 34, .0, "fade", ls=.2, cls="", snd=False)
        s.txt("KLIK LINK", 346, 138, w_klik); s.txt(l2, 482, 146, w_now, "slam")
        if car: h = CAR_H[car] / 1200 * carw; s.car(car, carx, int(1040 - h), carw, .12, "left", sweep=1.0)
        p = s.nid(); fs = "".join(f'<div class="f" id="{p}f{j}"><div class="l">{a}</div><div class="v">{b}</div></div>' for j, (a, b) in enumerate(f))
        inner = f'<img src="{asset("img", shot)}" alt="" style="position:absolute;left:0;top:0;width:100%;height:auto" />' if shot else f'<div class="nt"></div><div class="fm"><div class="ft">SALAM AUTO</div><div class="fh" style="font-size:31px">{mk(form)}</div>{fs}</div>'
        s.h.append(f'<div class="phn" id="{p}" style="left:668px;top:640px;width:340px;height:462px;z-index:6">{inner}</div>')
        s.ft("#" + p, "y:760,rotation:18", "y:0,rotation:5", .5, .18, "back.out(1.3)"); s.fx("whoosh", .18, .3)
        if not shot: s.add(f'tl.fromTo("#{p} .f",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.22,ease:"power3.out",stagger:.12}},.55);')
        b = s.nid(); ts = s.L(w_semak); tf = s.L(w_free)
        s.h.append(f'<div class="btn" id="{b}" style="left:90px;top:1106px;width:900px;height:124px;font-size:{min(66, int(800/(.70*len(btn))))}px;z-index:8">{btn}<div class="sh" id="{b}h"></div></div><div class="tx rbox" style="left:560px;top:1050px;width:400px;text-align:center;font-size:52px;z-index:10"><span class="in" id="{b}f">{free}</span></div>')
        s.ft("#" + b, "scale:.4,opacity:0", "scale:1,opacity:1", .3, max(.35, ts - .1), "back.out(1.9)"); s.fx("pop", max(.35, ts - .1), .4)
        s.ft(f"#{b}f", "scale:0,rotation:-24", "scale:1,rotation:6", .28, tf, "back.out(2.4)"); s.fx("cash", tf, .36)
        s.add(f'tl.fromTo("#{b}h",{{x:-260}},{{x:1100,duration:.7,repeat:3,repeatDelay:.25,ease:"power1.inOut"}},{max(.6,ts+.1):.3f});')
        s.add(f'tl.fromTo("#{b}",{{scale:1}},{{scale:1.035,duration:.26,yoyo:true,repeat:7,ease:"sine.inOut",immediateRender:false}},{ts+.35:.3f});')
        c = s.nid(); tt = min(s.D - .55, ts + .55)
        s.h.append(f'<svg id="{c}" viewBox="0 0 48 48" style="position:absolute;left:850px;top:1172px;width:104px;height:104px;z-index:9;filter:drop-shadow(0 8px 12px rgba(0,0,0,.6))"><path d="M17 5c2 0 3.500 1.500 3.500 3.500V21l1.500-.3c1-.2 2 .2 2.600 1l.4.6 1.600-.4c1.200-.3 2.400.2 3 1.200l.3.6 1.200-.2c2-.3 3.900 1.200 3.900 3.300V33c0 6-4.500 11-10.500 11h-2c-3.500 0-6.700-1.700-8.700-4.600L7.600 30.500c-1-1.500-.5-3.500 1-4.400 1.300-.8 3-.5 4 .6l.9 1V8.500C13.500 6.500 15 5 17 5z" fill="#fff" stroke="#1b1407" stroke-width="1.800"/></svg><div class="ringx" id="{c}r" style="left:798px;top:1088px;width:180px;height:180px;opacity:0;z-index:9"></div>')
        s.ft("#" + c, "x:220,y:320,opacity:0", "x:0,y:0,opacity:1", .4, max(.2, tt - .45), "power3.out"); s.add(f'tl.fromTo("#{c}",{{scale:1}},{{scale:.8,duration:.1,yoyo:true,repeat:1,transformOrigin:"30% 10%",immediateRender:false}},{tt:.3f});'); s.add(f'tl.fromTo("#{c}r",{{scale:.2,opacity:1}},{{scale:1.7,opacity:0,duration:.5,ease:"power2.out",immediateRender:false}},{tt+.08:.3f});'); s.fx("click-soft", tt + .08, .8)
        v = s.nid(); s.h.append(f'<div id="{v}" style="position:absolute;left:0;top:1340px;width:1080px;text-align:center;font-size:30px;font-weight:800;letter-spacing:.05em;color:#f3dca4">{foot}</div><svg id="{v}a" viewBox="0 0 60 40" style="position:absolute;left:512px;top:1390px;width:56px;height:36px"><path d="M8 6l22 14L52 6M8 20l22 14 22-14" fill="none" stroke="#f3dca4" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        s.ft("#" + v, "opacity:0", "opacity:1", .3, s.L(w_link)); s.add(f'tl.fromTo("#{v}a",{{y:-5,opacity:.4}},{{y:7,opacity:1,duration:.32,yoyo:true,repeat:9,ease:"sine.inOut"}},{s.L(w_link)});')

import figures; figures.attach(Scene)   # s.who(...) characters, s.obj(...) 3D gold icons
class Ad:
    def __init__(a): a.defs = []
    def scene(a, at, tr="slash", id=None):
        s0 = 0.0 if not a.defs else round(max(0, (W[at]["start"] - .10) if isinstance(at, int) else float(at) if not isinstance(at, tuple) else W[at[0]]["start"] + at[1]), 3)
        s = Scene(id or f"a{len(a.defs)}", s0, None, tr); a.defs.append(s); return s
A = Ad(); SP.update(ASSET=asset, ICO=ico, IC=IC, WORDS=W, tw=tw)
# two passes: the first collects scene starts, the second builds with real durations
_starts = []
class _Probe(Ad):
    def scene(a, at, tr="slash", id=None): s = Ad.scene(a, at, tr, id); _starts.append(s.s0); s.s1 = s.s0 + 3; s.D = 3.0; return s
SP["build"](_Probe()); ENDS = _starts[1:] + [CTA_END]
class _Real(Ad):
    def scene(a, at, tr="slash", id=None):
        s = Ad.scene(a, at, tr, id); s.s1 = ENDS[len(a.defs) - 1]; s.D = round(s.s1 - s.s0, 3); assert s.D > .3, (s.id, s.D); return s
A = _Real(); SP["build"](A); SCN = A.defs; SFX = []
for f in os.listdir(os.path.join(P, "compositions")): os.remove(os.path.join(P, "compositions", f))
TRI = {"slash": "", "flash": ("scale:1.14", "scale:1", .35), "zoom": ("scale:.72", "scale:1", .32), "whip": ("x:700,skewX:7", "x:0,skewX:0", .26), "whipl": ("x:-700,skewX:-7", "x:0,skewX:0", .26), "drop": ("y:-700", "y:0", .3), "shutter": ("scale:1.08", "scale:1", .35), "cut": ""}
for n, s in enumerate(SCN):
    nx = SCN[n + 1].tr if n + 1 < len(SCN) else "outro"; r = f"#{s.id}-drf"
    if n and TRI.get(s.tr): a, b, d = TRI[s.tr]; s.add(f'tl.fromTo("#{s.id}-wrap",{{{a}}},{{{b},duration:{d},ease:"power3.out"}},0);')
    if nx in ("whip", "whipl", "zoom", "drop"): s.add(f'tl.to("#{s.id}-wrap",{{{ {"whip":"x:-900,skewX:8","whipl":"x:900,skewX:-8","zoom":"scale:1.35,opacity:.2","drop":"y:700"}[nx] },duration:.13,ease:"power2.in"}},{s.D-.13:.3f});')
    s.add(f'tl.fromTo("{r}",{{scale:1}},{{scale:{1+min(.03,s.D*.010):.3f},duration:{s.D},ease:"none"}},0);')
    open(os.path.join(P, "compositions", s.id + ".html"), "w").write(f'''<template>
  <style>#{s.id}-root{{position:absolute;inset:0}}</style>
  <div id="{s.id}-root" data-composition-id="{s.id}" data-width="1080" data-height="1920">
    <div class="sr" id="{s.id}-wrap"><div class="cam" id="{s.id}-cam"><div class="drf" id="{s.id}-drf">
{chr(10).join(s.bg)}
{chr(10).join(s.h)}
    </div></div></div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10)+"      ").join(s.tw)}
      window.__timelines["{s.id}"] = tl;
    }})();
  </script>
</template>
'''); SFX += s.sfx
# ---------- overlay: logo header, note, transitions ----------
hs = SCN[1].s0; ov = '''<div id="hd-wrap" style="position:absolute;left:84px;top:214px;display:flex;align-items:center;gap:18px;opacity:0"><img src="assets/logo/mark_ondark.png" style="height:50px;width:auto" alt="" />
<div style="display:flex;flex-direction:column;gap:4px"><div style="font-size:26px;font-weight:800;letter-spacing:.3em;color:#fff">SALAM</div><div style="font-size:13.500px;font-weight:600;letter-spacing:.42em;color:#d4a856">AUTOMOBILE</div></div></div>'''
ot = [f'tl.fromTo("#hd-wrap",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{hs+.15:.3f});tl.to("#hd-wrap",{{opacity:0,duration:.2}},{CTA_END-.25:.3f});']
for j, (t0, t1, tx) in enumerate(SP.get("NOTE", [])):
    a = W[t0]["start"]; b = W[t1]["end"] if t1 is not None else CTA_END - .05
    ov += f'<div id="ov-n{j}" style="position:absolute;left:90px;top:1452px;width:900px;text-wrap:balance;text-align:center;font-size:22px;font-weight:600;line-height:1.35;color:#a4a4ad;opacity:0">{mk(tx)}</div>'; ot.append(f'tl.fromTo("#ov-n{j}",{{opacity:0}},{{opacity:1,duration:.3}},{a:.3f});tl.to("#ov-n{j}",{{opacity:0,duration:.15}},{b:.3f});')
if SP.get("PART"):   # series chip, top right, same line as the logo header
    ov += f'<div id="ov-part" style="position:absolute;right:84px;top:212px;height:52px;padding:0 24px;border-radius:26px;border:2px solid rgba(226,184,104,.75);background:rgba(20,15,7,.85);display:flex;align-items:center;font-size:25px;font-weight:800;letter-spacing:.12em;color:#f3dca4;opacity:0">{mk(SP["PART"])}</div>'
    ot.append(f'tl.fromTo("#ov-part",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{hs+.15:.3f});tl.to("#ov-part",{{opacity:0,duration:.2}},{CTA_END-.25:.3f});')
for j, (t0, d0, kind, tx) in enumerate(SP.get("POPS", [])):   # small pill between captions and note: kind "follow" or "link"
    a = W[t0]["start"]; b = a + d0; dot = '<span style="width:40px;height:40px;border-radius:50%;background:#fe2c55;color:#fff;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:800">+</span>' if kind == "follow" else ""
    ov += f'<div style="position:absolute;left:0;top:1374px;width:1080px;display:flex;justify-content:center"><div id="ov-p{j}" style="display:flex;align-items:center;gap:14px;height:58px;padding:0 {28 if not dot else 26}px 0 {28 if not dot else 10}px;border-radius:29px;border:2px solid rgba(226,184,104,.7);background:rgba(16,12,6,.92);font-size:29px;font-weight:700;color:#fff;opacity:0">{dot}<span>{mk(tx)}</span></div></div>'
    ot.append(f'tl.fromTo("#ov-p{j}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{a:.3f});tl.to("#ov-p{j}",{{opacity:0,duration:.2}},{b:.3f});'); SFX.append(("pop", round(a, 3), .3, {}))
for j, s in enumerate(SCN[1:]):
    t = s.s0; q = f"tr{j}"
    if s.tr == "slash":
        d = -1 if j % 2 else 1; ov += (f'<div id="{q}" style="position:absolute;left:-560px;top:-60px;width:2200px;height:2040px;visibility:hidden"><div style="position:absolute;inset:0;transform:skewX(-16deg)"><div style="position:absolute;left:-190px;top:0;width:70px;height:100%;background:#f7e2ad"></div><div style="position:absolute;left:-90px;top:0;width:60px;height:100%;background:#8f1424"></div>'
               f'<div style="position:absolute;inset:0;background:linear-gradient(90deg,#b9883d 0%,#f7e2ad 12%,#dcb064 30%,#1a140a 31%,#0d0b08 69%,#dcb064 70%,#f7e2ad 88%,#b9883d 100%)"></div><div style="position:absolute;right:-90px;top:0;width:60px;height:100%;background:#8f1424"></div><div style="position:absolute;right:-190px;top:0;width:70px;height:100%;background:#f7e2ad"></div></div></div>')
        ot.append(f'tl.set("#{q}",{{visibility:"visible"}},{max(0,t-.2):.3f});tl.fromTo("#{q}",{{x:{-2500*d}}},{{x:{-120*d},duration:.18,ease:"power1.in"}},{max(0,t-.2):.3f});tl.to("#{q}",{{x:{2500*d},duration:.24,ease:"power1.out"}},{t-.02:.3f});tl.set("#{q}",{{visibility:"hidden"}},{t+.23:.3f});'); SFX.append(("whoosh", round(max(0, t - .2), 3), .42, {}))
    elif s.tr == "shutter":
        for b in range(6): ov += f'<div id="{q}b{b}" style="position:absolute;left:0;top:{b*320}px;width:1080px;height:322px;transform:scaleX(0);background:{"linear-gradient(90deg,#f7e2ad,#b9883d)" if b%2 else "#0d0b08"}"></div>'
        for b in range(6): ot.append(f'tl.fromTo("#{q}b{b}",{{scaleX:0,transformOrigin:"{"0%" if b%2 else "100%"} 50%"}},{{scaleX:1,duration:.13,ease:"power2.in"}},{t-.19+b*.01:.3f});tl.set("#{q}b{b}",{{transformOrigin:"{"100%" if b%2 else "0%"} 50%"}},{t:.3f});tl.to("#{q}b{b}",{{scaleX:0,duration:.16,ease:"power2.out"}},{t+.01+b*.01:.3f});')
        SFX.append(("whoosh", round(max(0, t - .16), 3), .4, {}))
    elif s.tr in ("flash", "zoom", "drop"):
        ov += f'<div id="{q}" style="position:absolute;inset:0;background:radial-gradient(1000px 1200px at 50% 42%,#fffaf0,#f0cf8a 60%,#b9883d);opacity:0"></div>'; ot.append(f'tl.fromTo("#{q}",{{opacity:0}},{{opacity:{.95 if s.tr=="flash" else .7},duration:.06}},{t-.06:.3f});tl.to("#{q}",{{opacity:0,duration:.26,ease:"power2.out"}},{t+.01:.3f});')
        SFX.append(("impact-bass-1", round(t, 3), .3, {})); SFX.append(("whoosh-short", round(max(0, t - .1), 3), .32, {}))
    elif s.tr in ("whip", "whipl"):
        d = -1 if s.tr == "whip" else 1; bars = "".join(f'<div style="position:absolute;left:0;top:{(b*83)%1920}px;width:3200px;height:{[6,26,3,60,10,120][b%6]}px;background:linear-gradient(90deg,rgba(0,0,0,0),{["#f7e2ad","rgba(212,168,86,.75)","#fff6da","rgba(143,20,36,.8)","#e0b766","rgba(60,42,18,.95)"][b%6]} {20+(b*17)%40}%,rgba(0,0,0,0))"></div>' for b in range(30))
        ov += f'<div id="{q}" style="position:absolute;left:-1060px;top:0;width:3200px;height:1920px;visibility:hidden">{bars}</div>'
        ot.append(f'tl.set("#{q}",{{visibility:"visible"}},{max(0,t-.13):.3f});tl.fromTo("#{q}",{{x:{-1500*d},opacity:.2}},{{x:0,opacity:1,duration:.13,ease:"none"}},{max(0,t-.13):.3f});tl.to("#{q}",{{x:{1700*d},opacity:0,duration:.2,ease:"power1.out"}},{t:.3f});tl.set("#{q}",{{visibility:"hidden"}},{t+.21:.3f});'); SFX.append(("whoosh", round(max(0, t - .14), 3), .42, {}))
open(os.path.join(P, "compositions/header.html"), "w").write(f'''<template>
  <style>#ov-root{{position:absolute;inset:0;pointer-events:none;overflow:hidden}}</style>
  <div id="ov-root" data-composition-id="header" data-width="1080" data-height="1920">
{ov}
  </div>
  <script>(function () {{ const tl = gsap.timeline({{ paused: true }});
      {(chr(10)+"      ").join(ot)}
      window.__timelines["header"] = tl; }})();</script>
</template>''')
open(os.path.join(P, "compositions/bg.html"), "w").write(open(os.path.join(BASE, "compositions/bg.html")).read().replace("%%D%%", f"{CTA_END+.5:.2f}"))
topic, sub = SP.get("OUTRO", ("PROTON & PERODUA", "#SalamAutomobile")); open(os.path.join(P, "compositions/outro.html"), "w").write(open(os.path.join(BASE, "compositions/outro.html")).read().replace("%%TOPIC%%", H.escape(topic)).replace("%%SUB%%", H.escape(sub)).replace("duration: 1.8, ease", "duration: 1.7, ease"))
SFX += [("whoosh-cinematic", CTA_END - .01, .3, {"fo": .4, "dur": 3.0}), ("impact-bass-1", CTA_END + .37, .4, {}), ("pop", CTA_END + .8, .28, {}), ("pop", CTA_END + 1.1, .28, {}), ("sparkle", CTA_END + 1.95, .22, {"dur": 1.3})]
# ---------- captions ----------
GOLD = {x.lower() for x in SP.get("GOLD", [])}; RED = {x.lower() for x in SP.get("RED", [])}
def key(t): return t.lower().strip(".,?!:;\"'")
groups = []; cur = []
for i, w in enumerate(W):
    cur.append(w); endp = w["text"][-1] in ".?!"; comma = w["text"][-1] in ",:;"; gp = W[i + 1]["start"] - w["end"] if i + 1 < len(W) else 9
    nxl = len(W[i + 1]["text"]) + 1 if i + 1 < len(W) else 0
    if endp or len(cur) >= 4 or (comma and len(cur) >= 2) or gp > .35 or sum(len(q["text"]) + 1 for q in cur) + nxl > 23: groups.append(cur); cur = []
if cur: groups.append(cur)
out = []; js = []
for gi, g in enumerate(groups):
    st = max(0.0, g[0]["start"] - .08); nx = groups[gi + 1][0]["start"] - .08 if gi + 1 < len(groups) else CTA_END; en = min(nx, g[-1]["end"] + .9)
    sp = [f'<span class="cw{" kg" if key(w["text"]) in GOLD or w["text"].startswith("RM") else ""}{" kr" if key(w["text"]) in RED else ""}" id="cp-g{gi}w{wi}">{H.escape(w["text"].rstrip(",;:"))}</span>' for wi, w in enumerate(g)]
    out.append(f'    <div class="cp-group" id="cp-g{gi}">{"".join(sp)}</div>'); js.append({"g": gi, "s": round(st, 3), "e": round(en, 3), "w": [round(w["start"], 3) for w in g]})
cap = open(os.path.join(BASE, "captions.tpl.html")).read().replace("%%GROUPS%%", "\n".join(out)).replace("%%DATA%%", json.dumps(js)).replace("font-size: 54px", "font-size: 58px").replace("0 4px 18px rgba(0, 0, 0, 0.65)", "0 0 10px rgba(0,0,0,.9), 0 4px 20px rgba(0,0,0,.85)").replace("rgba(255, 255, 255, 0.38)", "rgba(255, 255, 255, 0.55)").replace("rgba(255,255,255,0.38)", "rgba(255,255,255,0.55)")
open(os.path.join(P, "compositions/captions.html"), "w").write(cap)
# ---------- audio ----------
AU = os.path.join(P, "assets/audio")
if not os.path.exists(f"{AU}/bgm.wav") or "--audio" in sys.argv:
    import numpy as np, soundfile as sf
    run(f'ffmpeg -nostdin -loglevel error -y -i "{P}/voice.mp3" -ar 48000 -ac 1 "{AU}/v_raw.wav"'); x, sr = sf.read(f"{AU}/v_raw.wav"); parts = []; last = 0
    for at, d in INSERTS: c = int(at * sr); parts += [x[last:c], np.zeros(int(d * sr))]; last = c
    parts.append(x[last:]); sf.write(f"{AU}/v_pad.wav", np.concatenate(parts), sr)
    run(f'ffmpeg -nostdin -loglevel error -y -i "{AU}/v_pad.wav" -af "highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120,loudnorm=I=-14.5:TP=-1.5:LRA=8" -ar 48000 -ac 2 "{AU}/voice.wav"')
    bed, off = SP.get("BGM", "ads_punchy.mp3"), SP.get("BGM_OFF", 0.0)
    run(f'ffmpeg -nostdin -loglevel error -y -stream_loop 1 -ss {off} -i "{KIT}/bgm/{bed}" -t {TOTAL} -af "acompressor=threshold=-22dB:ratio=3:attack=8:release=160,loudnorm=I=-17:TP=-2:LRA=6,afade=t=out:st={TOTAL-1.6:.2f}:d=1.6" -ar 48000 -ac 2 "{AU}/bgm_n.wav"')
    run(f'python3 "{KIT}/tools/duck.py" "{AU}/bgm_n.wav" "{AU}/voice.wav" "{AU}/bgm.wav" {SP.get("BGM_DB", -1.5)}')
    for f in ("v_raw.wav", "v_pad.wav", "bgm_n.wav"): os.remove(os.path.join(AU, f))
VD = dur(f"{AU}/voice.wav"); sfx_d = {}
def sd(n):
    if n not in sfx_d: sfx_d[n] = dur(os.path.join(P, "assets/sfx", n + ".mp3"))
    return sfx_d[n]
tracks = {}; aud = []; lastn = {}
for k, (n, t, v, kw) in enumerate(sorted(SFX, key=lambda x: x[1])):
    if t < 0 or t > TOTAL - .1 or t - lastn.get(n, -9) < .07: continue
    lastn[n] = t; d = min(kw.get("dur", sd(n) - kw.get("ms", 0)), TOTAL - t); tr = next(q for q in range(12, 60) if tracks.get(q, -1) <= t); tracks[tr] = t + d + .01
    ex = (f' data-media-start="{kw["ms"]}"' if "ms" in kw else "") + (f' data-fade-out="{kw["fo"]}"' if "fo" in kw else ""); aud.append(f'      <audio id="sfx-{k:03d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-volume="{v}"{ex}></audio>')
# ---------- index ----------
def comp(cid, s, d, tr, z, kind="graphics"): return f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-track-kind="{kind}" data-width="1080" data-height="1920" style="z-index:{z}"></div>'
rows = [comp("bg", 0, CTA_END + .5, 0, 1)] + [f'      <video id="cl{j}" src="{f}" data-start="{t:.3f}" data-duration="{min(d, CTA_END - t):.3f}" data-media-start="0" data-track-index="{5 + j % 2}" muted playsinline style="position:absolute;left:70px;top:285px;width:940px;height:890px;object-fit:cover;border-radius:34px;border:3px solid rgba(226,184,104,.85);box-shadow:0 30px 70px rgba(0,0,0,.6);z-index:2"></video>' for j, (f, t, d) in enumerate(CLIPS)] + [comp(s.id, s.s0, s.D, 1, 3) for s in SCN] + [comp("outro", CTA_END, OUTRO_D, 1, 6), comp("header", 0, CTA_END, 2, 4), comp("captions", 0, CTA_END, 3, 5, "captions")]
rows += [f'      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0.000" data-duration="{min(VD, TOTAL):.3f}" data-track-index="10" data-volume="1"></audio>', f'      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0.000" data-duration="{TOTAL:.3f}" data-track-index="11" data-volume="1" data-timeline-role="music"></audio>']
hd = open(os.path.join(BASE, "head.html")).read().replace("    </style>\n  </head>", open(os.path.join(KIT, "ads.css")).read() + "    </style>\n  </head>")
NL = chr(10)
open(os.path.join(P, "index.html"), "w").write(hd + f'''  <body>
    <div id="root" data-composition-id="main" data-start="0.000" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920">
{NL.join(rows)}
{NL.join(aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
json.dump({"id": os.path.basename(P), "name": os.path.basename(P), "createdAt": "2026-12-23T00:00:00.000Z"}, open(os.path.join(P, "meta.json"), "w"))
print(f"OK {os.path.basename(P)} total={TOTAL}s cta_end={CTA_END} " + " ".join(f"{s.id}@{s.s0:.2f}+{s.D:.2f}" for s in SCN) + f" sfx={len(aud)}")
