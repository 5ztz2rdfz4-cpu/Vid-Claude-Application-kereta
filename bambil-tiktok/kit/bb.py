# BAM BIL JUAL PROTON video engine (HyperFrames): black/yellow comic-sticker look, fully animated, max 40 s including the logo closing.
# Usage: python3 bambil/kit/bb.py <project_dir> [--audio]     project_dir holds spec.py, vo.txt, times.json, voice.mp3
# spec.py: BGM, HOT (caption words in yellow), NOTE [(cue0, cue1|None, "small print")], COVER, CTA dict, build(A). Cue = word text ("raya", "raya#2" = 2nd time), int word index,
#          float seconds from scene start, or (cue, offset). Text markup: *yellow* !red box! ^blue box^ ~green box~ _yellow box_ | = new line.
import sys, os, json, re, shutil, subprocess, math, html as H
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT); import art
from art import K, Y, W as WH, R, B, G
P = os.path.abspath(sys.argv[1]); RAW = open(os.path.join(P, "vo.txt")).read().strip(); T0 = json.load(open(os.path.join(P, "times.json")))
SPOKEN = re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", RAW).split(); assert len(SPOKEN) == len(T0), (len(SPOKEN), len(T0))
CLIPS = json.load(open(os.path.join(P, "clips.json"))) if os.path.exists(os.path.join(P, "clips.json")) else []   # real footage (made by _kit/clip.py or by hand): [file, start, seconds, "full"?]; scene tone "c" is see-through
TAIL = .35; OUT_D = 3.0; LIMIT = float((re.search(r"^MAXD *= *([0-9.]+)", open(os.path.join(P, "spec.py")).read(), re.M) or [0, 39.7])[1]); CTA_MIN = 3.4
def pads(ps):  # lengthen short gaps after sentences to `ps` seconds
    ins = []; sh = 0.0; o = []
    for i, (a, b) in enumerate(T0):
        o.append([round(a + sh, 3), round(b + sh, 3)])
        if i + 1 < len(T0) and SPOKEN[i][-1] in ".?!":
            g = T0[i + 1][0] - b
            if g < ps: ins.append((round(b + g / 2, 3), round(ps - g, 3))); sh += ps - g
    return ins, o
for ps in (0,) if CLIPS else (.36, .33, .30, .26, .22, .18, .14, 0):
    INSERTS, TM = pads(ps)
    kl = [i for i, q in enumerate(SPOKEN) if q.lower().strip(".,?!") == "klik"]   # BB_CTA=2.8 asks for that many seconds of call to action, taken from the pauses
    if max(TM[-1][1] + TAIL, (TM[kl[-1]][0] if kl else 0) + float(os.environ.get("BB_CTA", 0))) + OUT_D <= LIMIT: break
W = []; k = 0
for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}(\S*)|(\S+)", RAW):
    n = 1 if m.group(4) else len(m.group(2).split()); W.append({"text": m.group(4) or m.group(1) + m.group(3), "eos": SPOKEN[k + n - 1][-1] in ".?!", "start": TM[k][0], "end": TM[k + n - 1][1]}); k += n
CTA_END = round(min(LIMIT - OUT_D, max(W[-1]["end"] + TAIL, [w["start"] for w in W if w["text"].lower() == "klik"][-1] + CTA_MIN)), 3); TOTAL = round(CTA_END + OUT_D, 3); assert TOTAL <= min(60, LIMIT + .3), TOTAL
key = lambda t: t.lower().strip(".,?!:;\"'")
def widx(q, after=-1.0):  # "raya" = first time it is said after `after` (the scene start); "raya#2" = 2nd time in the whole script
    if isinstance(q, int): return q
    w, _, n = q.partition("#"); hit = [i for i, x in enumerate(W) if key(x["text"]) == w.lower() and (n or x["start"] > after)]; assert len(hit) >= int(n or 1), f"cue '{q}' not in script"; return hit[int(n or 1) - 1]
def wt(q, after=-1.0): return W[widx(q[0], after)]["start"] + q[1] if isinstance(q, tuple) else W[widx(q, after)]["start"]
SP = {}; exec(open(os.path.join(P, "spec.py")).read(), SP)
def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))
for d in ("compositions", "assets/audio", "assets/img", "assets/fonts", "renders"): os.makedirs(os.path.join(P, d), exist_ok=True)
for d in ("sfx", "fonts"): shutil.copytree(os.path.join(KIT, d), os.path.join(P, "assets", d), dirs_exist_ok=True)
shutil.copy(os.path.join(KIT, "gsap.min.js"), os.path.join(P, "assets"))
json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, open(os.path.join(P, "hyperframes.json"), "w"))
CH = json.load(open(os.path.join(KIT, "stk/h.json")))
def asset(sub, name):
    s = os.path.join(KIT, sub, name); d = os.path.join(P, "assets/img", os.path.basename(name))
    if not os.path.exists(d) or os.path.getmtime(s) > os.path.getmtime(d): shutil.copy(s, d)
    return "assets/img/" + os.path.basename(name)
def mk(s):
    s = H.escape(s, quote=False)
    for a, c in ((r"\*(.+?)\*", "hy"), (r"!(.+?)!", "hr"), (r"\^(.+?)\^", "hb"), (r"~(.+?)~", "hg"), (r"_(.+?)_", "hl"), (r"`(.+?)`", "hk")): s = re.sub(a, rf'<span class="{c}">\1</span>', s)
    return s.replace("|", "<br/>")
from PIL import ImageFont
_A = ImageFont.truetype(os.path.join(KIT, "fonts/Anton.ttf"), 200); _M = ImageFont.truetype(os.path.join(KIT, "fonts/Montserrat.ttf"), 200); _M.set_variation_by_axes([900]); _B = ImageFont.truetype(os.path.join(KIT, "fonts/Knewave.ttf"), 200)
def tw(t, F=_A):
    o = 0
    for q in t.split("|"): b = len(re.findall(r"[!^~_`].+?[!^~_`]", q)); o = max(o, F.getlength(re.sub(r"[*!^~_`]", "", q).upper()) / 200 + .32 * b)
    return o + .05
class Scene:
    def __init__(s, sid, s0, s1, tr, tone): s.id, s.s0, s.tr, s.tone = sid, s0, tr, tone; s.D = round((s1 if s1 is not None else s0 + 3) - s0, 3); s.tw, s.sfx, s.h, s.bg = [], [], [], []; s.n = 0; s.lt = tone in ("y", "w")
    def L(s, a): return round(max(0.0, (float(a) if isinstance(a, float) else wt(a, s.s0 - .05) - s.s0 - .05)), 3) if not (isinstance(a, tuple) and isinstance(a[0], float)) else a[0] + a[1]
    def nid(s): s.n += 1; return f"{s.id}-{s.n}"
    def add(s, js): s.tw.append(js)
    def ft(s, sel, a, b, d, t, ease="power3.out", ir=True): s.add(f'tl.fromTo("{sel}",{{{a}}},{{{b},duration:{d},ease:"{ease}"{"" if ir else ",immediateRender:false"}}},{round(t,3)});')
    def to(s, sel, b, d, t, ease="power2.out"): s.add(f'tl.to("{sel}",{{{b},duration:{d},ease:"{ease}"}},{round(t,3)});')
    def fx(s, name, at, vol=.35, **k): s.sfx.append((name, round(s.s0 + s.L(at), 3), vol, k))
    def yo(s, sel, a, b, d, t, ease="sine.inOut", ex=""):  # finite yo-yo loop until the scene ends
        n = max(1, math.ceil((s.D - t) / d)); s.add(f'tl.fromTo("{sel}",{{{a}}},{{{b},duration:{d},ease:"{ease}",yoyo:true,repeat:{n},immediateRender:false{ex}}},{round(t,3)});')
    def out(s, sel, until, mode="pop"):
        if until is None: return
        s.to(sel, {"pop": "opacity:0,scale:.6", "up": "opacity:0,y:-120", "left": "opacity:0,x:-500", "right": "opacity:0,x:500", "drop": "opacity:0,y:220", "cut": "opacity:0"}[mode], .01 if mode == "cut" else .16, max(0, s.L(until) - .05), "power2.in")
    # ---- backgrounds ----
    def plain(s, dots=True):  # slanted racing streaks + halftone corner
        T = art.TN[s.tone]; q = s.nid(); c = [T["a"], T["b"], T["a"], T["b"], T["ac"] if s.tone in ("k", "n") else WH]
        for k in range(9):
            wd = 260 + (k * 173) % 420; y = 160 + k * 205 % 1500; s.bg.append(f'<div class="stk" id="{q}s{k}" style="left:0;top:{y}px;width:{wd}px;height:{[34,16,60,22,12][k%5]}px;background:{c[k%5]};opacity:{.55 if k%5==4 else 1}"></div>')
            v = 1 + k % 3 * .45; s.add(f'tl.fromTo("#{q}s{k}",{{x:{-600+(k*311)%900},skewX:-24}},{{x:{int(-600+(k*311)%900+s.D*230*v)},skewX:-24,duration:{s.D},ease:"none"}},0);')
        if dots:
            for a, b, z in ((760, 200, 1), (-140, 1260, -1)): s.bg.append(f'<div class="ab" style="left:{a}px;top:{b}px;width:480px;height:480px;background-image:radial-gradient({T["b"]} 34%,transparent 36%);background-size:34px 34px;-webkit-mask-image:radial-gradient(closest-side,#000 30%,transparent);mask-image:radial-gradient(closest-side,#000 30%,transparent)"></div>')
    def env(s, kind, drift=70, drive=0, sun=(860, 420, 110), ground=1080, dy=0):
        T = art.TN[s.tone]; q = s.nid(); far, near = art.env(kind, s.tone); dy = dy or (80 if kind in ("showroom", "bank", "school") else 0); sun = sun and (sun[0], max(sun[1], 790), sun[2] + 20)
        if sun: s.bg.append(f'<div class="ab" id="{q}u" style="left:{sun[0]-sun[2]}px;top:{sun[1]-sun[2]}px;width:{2*sun[2]}px;height:{2*sun[2]}px;border-radius:50%;background:{T["sun"]}"></div>'); s.ft(f"#{q}u", "scale:.2", "scale:1", .5, 0, "back.out(1.6)")
        for nm, svg, v in (("f", far, .4), ("n", near, 1.0)):
            n = 2 if drive else 1; s.bg.append(f'<div class="ab" id="{q}{nm}" style="left:-160px;top:{dy}px;width:{1400*n}px;height:1920px">' + "".join(f'<svg class="ab" style="left:{1400*k}px;top:0" width="1400" height="1920" viewBox="0 0 1400 1920">{svg}</svg>' for k in range(n)) + "</div>")
            s.add(f'tl.fromTo("#{q}{nm}",{{x:{0 if drive else drift*v}}},{{x:{-min(1380, drive*v*s.D*.42) if drive else -drift*v:.0f},duration:{s.D},ease:"none"}},0);')
        s.bg.append(f'<div class="ab" style="left:0;top:{ground+dy}px;width:1080px;height:{1920-ground-dy}px;background:{T["gr"]}"></div><div class="ab" style="left:0;top:{ground+dy}px;width:1080px;height:9px;background:{T["ac"]}"></div>')
        if drive: s.dash(ground + dy + 150, drive)
    def dash(s, y, v=500):
        q = s.nid(); s.bg.append(f'<div class="ab" id="{q}" style="left:-40px;top:{y}px;width:6000px;height:16px;background:repeating-linear-gradient(90deg,{Y} 0 120px,transparent 120px 230px)"></div>'); L = 230 * round(v * s.D / 230); s.ft("#" + q, "x:0", f"x:{-max(230,min(L,4830))}", s.D, 0, "none")
    # ---- text ----
    def txt(s, text, y, size=120, at=0.0, fx="slam", x=60, w=960, align="center", cls="", until=None, exit="pop", rot=0, snd=True, z=6):
        F = _M if "sm" in cls else _B if "brush" in cls else _A; pad = .85 if "bx" in cls else .1; size = round(min(size, min(w, 940) / (tw(text, F) + pad)), 1); i = s.nid(); t = s.L(at)
        s.h.append(f'<div class="tx {cls}" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font-size:{size}px;z-index:{z}"><span class="in" id="{i}i"><span class="sk">{mk(text)}</span></span></div>'); r = f",rotation:{rot}"; q = f"#{i}i"
        if fx == "slam": s.ft(q, f"scale:2.5,opacity:0{r}", f"scale:1,opacity:1{r}", .2, t, "power4.in"); s.ft(q, "scale:1", "scale:1.07", .07, t + .2, "power1.out", False); s.to(q, "scale:1", .08, t + .27); snd and s.fx("impact-bass-1", t + .13, .34)
        elif fx == "pop": s.ft(q, f"scale:.2,opacity:0{r}", f"scale:1,opacity:1{r}", .34, t, "back.out(2.4)"); snd and s.fx("pop", t, .36)
        elif fx in ("left", "right"): d = -1 if fx == "left" else 1; s.ft(q, f"x:{900*d},opacity:0{r}", f"x:0,opacity:1{r}", .34, t, "back.out(1.2)"); snd and s.fx("whoosh-short", t, .24)
        elif fx == "up": s.ft(q, f"y:130,opacity:0{r}", f"y:0,opacity:1{r}", .3, t, "back.out(1.6)"); snd and s.fx("whoosh-short", t, .2)
        elif fx == "now": s.ft(q, f"scale:1.16{r}", f"scale:1{r}", .3, t, "power3.out")
        s.out("#" + i, until, exit); return i
    def odo(s, num, y, size=230, at=0.0, dur_=.8, pre="RM", suf="", x=60, w=960, until=None, z=6, hit=True):
        em = sum(.345 if c == "1" else .47 if c.isdigit() else .24 for c in num) + (.56 * .95 + .08 if pre else 0) + (.34 * .46 * len(suf) + .16 if suf else 0); size = int(min(size, min(w, 930) / em)); i = s.nid(); t = s.L(at); cols = ""; j = 0; nd = max(1, sum(c.isdigit() for c in num) - 1)
        for ch in num:
            if ch.isdigit():
                n = 10 * (1 + j % 2) + int(ch); cols += f'<span class="dg{" one" if ch=="1" else ""}"><span class="st" id="{i}d{j}">' + "".join(f"<span>{q%10}</span>" for q in range(n + 1)) + "</span></span>"; s.add(f'tl.fromTo("#{i}d{j}",{{y:0}},{{y:{-n*size*1.16:.1f},duration:{dur_*(.62+.38*j/nd):.2f},ease:"power3.out"}},{t});'); j += 1
            else: cols += f"<span>{ch}</span>"
        s.h.append(f'<div class="odo" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;z-index:{z}"><div id="{i}i"><div class="in">{f"<span class=pre>{pre}</span>" if pre else ""}{cols}{f"<span class=suf>{mk(suf)}</span>" if suf else ""}</div></div></div>'); s.ft(f"#{i}i", "scale:.5,opacity:0", "scale:1,opacity:1", .25, t, "back.out(1.8)"); s.fx("counter", t, .3)
        if hit: e = t + dur_; s.ft(f"#{i}i", "scale:1", "scale:1.14", .08, e, "power2.out", False); s.to(f"#{i}i", "scale:1", .1, e + .08); s.burst(x + w / 2, y + size * .58, e, size * 1.8); s.shake(e, 9); s.fx("cash", e - .02, .4)
        s.out("#" + i, until); return i
    # ---- stickers ----
    IN = {"up": ("y:500,opacity:0", .4, "back.out(1.5)"), "drop": ("y:-1750,opacity:1", .42, "bounce.out"), "left": ("x:-1100,opacity:1", .45, "back.out(1.1)"), "right": ("x:1100,opacity:1", .45, "back.out(1.1)"), "pop": ("scale:0,opacity:0", .36, "back.out(2)"), "slam": ("scale:3,opacity:0", .2, "power4.in"), "cut": ("opacity:0", .01, "none"), "fade": ("opacity:0", .25, "power2.out"), "spin": ("scale:0,opacity:0,rotation:-200", .45, "back.out(1.5)")}
    def el(s, inner, x, y, w=None, h=None, at=0.0, fx="pop", until=None, exit="pop", rot=0, z=5, snd="pop", vol=.32, idle=None, css="", cls="ab"):
        i = s.nid(); t = s.L(at); dim = (f"width:{w}px;" if w else "") + (f"height:{h}px;" if h else ""); s.h.append(f'<div class="{cls}" id="{i}" style="left:{x}px;top:{y}px;{dim}z-index:{z};{css}"><div id="{i}b" style="width:100%;height:100%;position:relative">{inner.replace("@@", i).replace("%%", i)}</div></div>'); a, d, e = s.IN[fx]
        s.ft("#" + i, a + (f",rotation:{rot}" if "rotation" not in a else ""), f"x:0,y:0,scale:1,opacity:1,rotation:{rot}", d, t, e)
        if snd: s.fx({"drop": "impact-bass-2", "slam": "impact-bass-1", "left": "whoosh-short", "right": "whoosh-short"}.get(fx, snd), t + {"drop": .13, "slam": .13}.get(fx, 0), vol)
        if fx == "slam": s.shake(t + .2, 10)
        t2 = t + d
        if idle == "bob": s.yo(f"#{i}b", "y:0", "y:-14", .5, t2)
        elif idle == "swing": s.yo(f"#{i}b", "rotation:-6", "rotation:6", .45, t2, ex=',transformOrigin:"50% 10%"')
        elif idle == "pulse": s.yo(f"#{i}b", "scale:1", "scale:1.09", .3, t2)
        elif idle == "jit": s.yo(f"#{i}b", "rotation:-2.5", "rotation:2.5", .08, t2, "none")
        elif idle == "spin": s.add(f'tl.fromTo(".{i}-spin",{{rotation:0,svgOrigin:"100 100"}},{{rotation:{int(420*s.D)},duration:{s.D},ease:"none"}},0);')
        s.out("#" + i, until, exit); return i
    def prop(s, name, x, y, w, at=0.0, fx="pop", until=None, rot=0, idle="bob", z=5, exit="pop", snd="pop", vol=.32):
        i = s.el(art.stick(art.PR[name], (0, 0, 200, 200), "@@", w, w), x, y, w, w, at, fx, until, exit, rot, z, snd, vol, idle)
        if name == "pelita": s.yo(f".{i}-fl", "scaleY:1,scaleX:1", "scaleY:1.16,scaleX:.9", .13, 0.0, "none", ',svgOrigin:"100 82"')
        if name == "clock": s.add(f'tl.fromTo(".{i}-m",{{rotation:0,svgOrigin:"100 100"}},{{rotation:{int(360*s.D*.6)},duration:{s.D},ease:"none"}},0);tl.fromTo(".{i}-h",{{rotation:0,svgOrigin:"100 100"}},{{rotation:{int(30*s.D)},duration:{s.D},ease:"none"}},0);')
        return i
    def who(s, kind, x, y, h, at=0.0, fx="up", armL="down", armR="down", mouth="smile", act="", until=None, exit="pop", z=4, flip=False, skin="a", snd="whoosh-short"):
        w = round(h * 320 / 660); inner = art.stick(art.person(kind, armL, armR, mouth, skin), (0, 0, 320, 660), "@@", w, h); inner = f'<div style="transform:scaleX(-1)">{inner}</div>' if flip else inner
        i = s.el(inner, x, y, w, h, at, fx, until, exit, 0, z, snd, .22); t = s.L(at) + .4
        s.yo(f".{i}-top", "y:0,scaleY:1", "y:3,scaleY:.985", .55, t, ex=',svgOrigin:"160 420"')
        for k in range(int((s.D - t) / 1.7) + 1): s.add(f'tl.to(".{i}-eye",{{scaleY:.1,svgOrigin:"160 116",duration:.06,yoyo:true,repeat:1}},{t+.5+k*1.7:.2f});')
        if mouth == "talk": s.yo(f".{i}-mouth", "scaleY:.35", "scaleY:1", .11, t, "none", ',svgOrigin:"160 154"')
        for a in act.split():
            if a in ("waveR", "waveL"): X = 226 if a == "waveR" else 94; s.yo(f".{i}-arm{a[-1]}", "rotation:-8", "rotation:16", .24, t, ex=f',svgOrigin:"{X} 250"')
            elif a == "nod": s.yo(f".{i}-head", "rotation:-4", "rotation:4", .5, t, ex=',svgOrigin:"160 185"')
            elif a == "jump": s.yo(f"#{i}b", "y:0", "y:-46", .24, t, "power2.out")
            elif a == "walk": s.yo(f"#{i}b", "rotation:-3,y:0", "rotation:3,y:-12", .2, 0.0)
            elif a == "shake": s.yo(f".{i}-head", "rotation:-7", "rotation:7", .13, t, ex=',svgOrigin:"160 185"')
        return i
    def car(s, name, x=60, y=620, w=960, at=0.0, enter="left", until=None, exit="pop", sweep=.6, bob=True, z=5, snd=True, flip=False, rumble=False, dark=None):
        i = s.nid(); t = s.L(at); h = round(CH[name] * w); src = asset("stk", name + ".webp"); m = asset("stk", name + "_m.webp"); fl = "transform:scaleX(-1);" if flip else ""
        dk = "" if dark is None else f'<div id="{i}d" style="position:absolute;inset:0;filter:drop-shadow(8px 0 0 #fff) drop-shadow(-8px 0 0 #fff) drop-shadow(0 8px 0 #fff) drop-shadow(0 -8px 0 #fff)"><div style="position:absolute;inset:0;background:#10141B;-webkit-mask:url({m}) 0 0/100% 100% no-repeat;mask:url({m}) 0 0/100% 100% no-repeat"></div></div>'
        s.h.append(f'<div class="car" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><div id="{i}b" style="position:absolute;inset:0;transform-origin:50% 92%"><div style="position:absolute;inset:0;{fl}"><img id="{i}g" src="{src}" alt=""/><div class="sweep" id="{i}s" style="-webkit-mask-image:url({m});mask-image:url({m})"></div>{dk}</div></div></div>')
        E = {"left": ("x:-1300", "x:0", .5, "back.out(.9)"), "right": ("x:1300", "x:0", .5, "back.out(.9)"), "drop": ("y:-1200", "y:0", .5, "bounce.out"), "pop": ("scale:0", "scale:1", .4, "back.out(1.7)"), "punch": ("scale:2.4,opacity:0", "scale:1,opacity:1", .24, "power4.in"), "up": ("y:700,opacity:0", "y:0,opacity:1", .42, "back.out(1.3)"), "cut": ("opacity:0", "opacity:1", .01, "none")}[enter]; s.ft("#" + i, E[0], E[1], E[2], t, E[3])
        if enter in ("left", "right"):
            g = 1 if enter == "left" else -1
            for j in range(7): q = f"{i}k{j}"; s.h.append(f'<div class="spd" id="{q}" style="left:{180+(j*131)%420}px;top:{y+h*(.2+j*.11):.0f}px;width:{260+(j*97)%260}px;opacity:0;z-index:{z-1}"></div>'); s.ft("#" + q, f"x:{-1300*g},opacity:1", f"x:{1200*g},opacity:0", round(.4 + j % 3 * .08, 2), t + .02 * j, "power2.out", False)
            snd and s.fx("car-pass", max(0.0, t - .1), .4)
        elif enter == "drop": s.dust(x + w / 2, y + h * .95, t + .19); s.shake(t + .2, 15); snd and s.fx("impact-bass-2", t + .16, .5)
        elif snd and enter != "cut": s.fx("impact-bass-1", t, .34)
        if dark is not None: d = s.L(dark); s.add(f'tl.set("#{i}g",{{opacity:0}},0);tl.set("#{i}s",{{opacity:0}},0);tl.set("#{i}g",{{opacity:1}},{d});tl.set("#{i}s",{{opacity:1}},{d});tl.set("#{i}d",{{opacity:0}},{d});'); s.flash(d, .85); s.fx("impact-bass-1", d, .45)
        if sweep is not None: s.ft(f"#{i}s", 'backgroundPosition:"130% 0"', 'backgroundPosition:"-40% 0"', .7, t + sweep, "power2.inOut")
        if rumble: s.yo(f"#{i}b", "y:0,rotation:-.35", "y:-6,rotation:.35", .09, 0.0, "none")
        elif bob: s.yo(f"#{i}b", "scaleY:1", "scaleY:.985", .5, t + E[2])
        s.out("#" + i, until, exit); return i
    def photo(s, img, x=110, y=560, w=860, h=600, at=0.0, until=None, frm="right", label="", sub="", pos="50% 50%", rot=0, exit="left", z=5, ls=54):
        t = s.L(at); src = asset("img", img + ".webp"); i = s.nid(); s.h.append(f'<div class="pc" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z}"><img id="{i}m" src="{src}" alt="" style="object-position:{pos}"/>' + (f'<div class="bar" style="font-size:{ls}px">{mk(label)}{f"<small style=font-size:28px>{mk(sub)}</small>" if sub else ""}</div>' if label else "") + "</div>")
        F = {"right": "x:1200,rotation:10", "left": "x:-1200,rotation:-10", "up": "y:1500,rotation:4", "pop": "scale:0,rotation:-14"}[frm]; s.ft("#" + i, F, f"x:0,y:0,scale:1,rotation:{rot}", .38, t, "back.out(1.1)"); s.ft(f"#{i}m", "scale:1.18", "scale:1", max(.8, round((s.L(until) if until is not None else s.D) - t, 2)), t, "none"); s.fx("whoosh-short", t, .3); s.out("#" + i, until, exit); return i
    def row(s, n, text, y, at=0.0, sub="", x=80, w=920, h=132, size=62, inv=False, until=None, frm="left", tick=None, col=None):
        i = s.nid(); t = s.L(at); size = min(size, (w - h - 70 - (h if h >= 170 and n.isdigit() else 100 if tick else 0)) / tw(text)); nb = n if n.startswith("<") else f'<div class="n" style="width:{h-34}px;height:{h-34}px;font-size:{h*.56:.0f}px{";background:"+col if col else ""}">{n}</div>'
        s.h.append(f'<div class="rw {"inv" if inv else ""}" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:5">{nb}<div class="w" style="font-size:{size:.0f}px">{mk(text)}{f"<small style=font-size:29px>{mk(sub)}</small>" if sub else ""}</div>' + (f'<div id="{i}t" style="position:absolute;right:20px;top:{(h-14-86)/2:.0f}px">{art.stick(art.PR[tick],(0,0,200,200),i,86,86,sh=False)}</div>' if tick else "") + "</div>")
        s.ft("#" + i, f"x:{-1100 if frm=='left' else 1100}", "x:0", .38, t, "back.out(1.1)"); s.fx("whoosh-short", t, .28); s.fx("pop", t + .16, .25)
        if tick: s.ft(f"#{i}t", "scale:0,rotation:-60", "scale:1,rotation:0", .3, t + .28, "back.out(2.2)")
        s.out("#" + i, until, "left"); return i
    def crowd(s, at=0.0, y=700, h=560, kinds="red mak blue abah girl", act="jump", step=.09):
        A_ = (("up", "down", "o"), ("hold", "up", "o"), ("up", "up", "angry"), ("down", "up", "talk"), ("up", "down", "o")); ks = kinds.split(); t = s.L(at)
        for j, k in enumerate(ks): a, b, m = A_[j % 5]; s.who(k, round(20 + j * (1040 - h * .485) / max(1, len(ks) - 1)), y + (j % 2) * 40, h, t + j * step, "up", a, b, m, act)
    def slots(s, ys, h=132, x=80, w=920):  # empty numbered rows, filled later by row(): viewer sees how many points are coming
        for j, y in enumerate(ys): i = s.nid(); s.h.append(f'<div class="ab" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:7px dashed {K if s.lt else "#fff"};border-radius:30px;opacity:0;z-index:2;font-family:Anton;font-size:{h*.56:.0f}px;padding:{h*.05:.0f}px 0 0 44px;color:{K if s.lt else "#fff"}">{j+1}</div>'); s.ft("#" + i, "opacity:0,scaleX:.8", "opacity:.3,scaleX:1", .25, .06 + j * .05)
    def bubble(s, text, x, y, w, at=0.0, size=60, tail=.3, until=None, red=False, z=7):
        size = min(size, (w - 80) / tw(text)); i = s.nid(); t = s.L(at); tx = w * tail; c = R if red else WH; s.h.append(f'<div class="bub" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size:.0f}px;z-index:{z};{"background:"+R+";color:#fff" if red else ""}">{mk(text)}<svg style="left:{tx:.0f}px" width="80" height="62" viewBox="0 0 80 62"><path d="M4 4 L20 56 L70 4" fill="{c}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><path d="M4 0 H76" stroke="{c}" stroke-width="12"/></svg></div>')
        s.add(f'tl.set("#{i}",{{transformOrigin:"{tail*100+5:.0f}% 110%"}},0);'); s.ft("#" + i, "scale:0", "scale:1", .32, t, "back.out(2)"); s.fx("pop", t, .34); s.out("#" + i, until); return i
    def stamp(s, text, x, y, size=110, at=0.0, rot=-10, until=None, col=R, z=9):
        size = min(size, (1045 - x) / (tw(text) + .85)); i = s.nid(); t = s.L(at); s.h.append(f'<div class="stp" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;z-index:{z};color:{col};border-color:{col}">{mk(text)}</div>'); s.ft("#" + i, f"scale:3,opacity:0,rotation:{rot+14}", f"scale:1,opacity:1,rotation:{rot}", .19, t, "power4.in"); s.fx("impact-bass-1", t + .13, .42); s.shake(t + .19, 12); s.out("#" + i, until); return i
    # ---- energy ----
    def shake(s, at, a=10): t = s.L(at); s.add(f'tl.to("#{s.id}-cam",{{keyframes:[{{x:{-a},y:{a*.6:.1f},duration:.045}},{{x:{a*.8:.1f},y:{-a*.5:.1f},duration:.05}},{{x:{-a*.45:.1f},y:{a*.3:.1f},duration:.05}},{{x:0,y:0,duration:.07}}]}},{t:.3f});')
    def zoom(s, at, k=1.1, d=.25): s.to(f"#{s.id}-cam", f"scale:{k}", d, s.L(at), "power3.out")
    def burst(s, x, y, at, r=360, n=14):
        i = s.nid(); t = s.L(at); s.h.append(f'<div class="ring" id="{i}" style="left:{x-r/2:.0f}px;top:{y-r/2:.0f}px;width:{r:.0f}px;height:{r:.0f}px;opacity:0;z-index:4"></div>'); s.ft("#" + i, "scale:.25,opacity:1", "scale:1.8,opacity:0", .5, t, "power2.out", False)
        for k in range(n): a = 2 * math.pi * k / n + .2; d0, d1 = r * .45, r * (1 + k * 7 % 5 * .1); q = f"{i}p{k}"; g = math.degrees(a) + 90; s.h.append(f'<div class="spk" id="{q}" style="left:{x-6:.0f}px;top:{y-23:.0f}px;opacity:0;z-index:4"></div>'); s.ft("#" + q, f"x:{d0*math.cos(a):.0f},y:{d0*math.sin(a)*.62:.0f},rotation:{g:.0f},scaleY:1,opacity:1", f"x:{d1*math.cos(a):.0f},y:{d1*math.sin(a)*.62:.0f},rotation:{g:.0f},scaleY:.15,opacity:0", round(.4 + k % 3 * .08, 2), t, "power2.out", False)
    def dust(s, x, y, at):
        t = s.L(at)
        for k in range(8): i = s.nid(); d = 80 + k * 17 % 60; g = -1 if k % 2 else 1; s.h.append(f'<div class="ab" id="{i}" style="left:{x-d/2:.0f}px;top:{y-d/2:.0f}px;width:{d}px;height:{d}px;border-radius:50%;background:#fff;opacity:0;z-index:3"></div>'); s.ft("#" + i, f"x:{g*160},scale:.3,opacity:.9", f"x:{g*(340+k*42)},y:{-20-k*9},scale:1.4,opacity:0", .6, t, "power2.out", False)
    def flash(s, at, a=.7): i = s.nid(); s.h.append(f'<div class="ab" id="{i}" style="inset:0;background:#fff;opacity:0;z-index:30"></div>'); s.ft("#" + i, f"opacity:{a}", "opacity:0", .26, s.L(at), "power2.out", False)
    def rain(s, n=26):
        q = s.nid()
        for k in range(n): x = (k * 197) % 1120; L = 60 + k % 4 * 22; s.h.append(f'<div class="ab" id="{q}r{k}" style="left:{x}px;top:-120px;width:7px;height:{L}px;border-radius:6px;background:#8FC1FF;opacity:.85;z-index:8"></div>'); d = .55 + k % 5 * .07; s.add(f'tl.fromTo("#{q}r{k}",{{y:0,x:60,rotation:12}},{{y:1340,x:-200,rotation:12,duration:{d:.2f},ease:"none",repeat:{math.ceil(s.D/d)}}},{(k*.13)%d-d if False else round((k*.13)%d,2)});')
    # ---- call to action (same frame in every video): Bam Bil profile, tap the link in bio, form opens ----
    def cta(s, car, last, tag="PERCUMA!", model="Saga", form="SEMAK KELAYAKAN", lastq=None):
        s.plain(); s.txt("KLIK LINK", 244, 205, 0.0, "slam"); s.txt("^KAT BIO^", 466, 165, ("kat", 0.0), "slam"); tb = max(.55, s.L("bio")); asset("", "logo_s.png")
        i = s.nid(); s.h.append(f'<div class="ph" id="{i}" style="left:70px;top:690px;width:470px;height:600px;z-index:6"><div class="scr"><div class="nt"></div><img src="assets/img/logo_s.png" width="150" height="150" alt=""/><div class="nm">Bam Bil Jual Proton</div><div class="us">@bambiljualproton</div><div class="bt"><span class="fo">Ikut</span><span>Mesej</span></div><div class="lk" id="{i}l">{art.stick(art.PR["link"],(0,0,200,200),i,50,50,False,False)}{form}</div><div class="gd"><i></i><i></i><i></i></div></div></div>')
        s.ft("#" + i, "y:900,rotation:-12", "y:0,rotation:-3", .42, .12, "back.out(1.3)"); s.fx("whoosh", .1, .3); s.yo(f"#{i}l", "scale:1", "scale:1.07", .2, .55)
        h = s.nid(); s.h.append(f'<div class="ab" id="{h}" style="left:330px;top:1128px;width:210px;height:210px;z-index:14">{art.stick(art.PR["hand"],(0,0,200,200),h,210,210)}</div>'); s.ft("#" + h, "x:420,y:320,opacity:0", "x:0,y:0,opacity:1", .3, max(.3, tb - .3), "power2.out"); s.ft("#" + h, "scale:1", "scale:.82", .08, tb + .02, "power2.in", False); s.to("#" + h, "scale:1", .14, tb + .1); s.fx("click-soft", tb + .04, .9); s.burst(300, 1130, tb + .06, 420, 12)
        q = s.nid(); f = s.nid(); tk = lambda j: f'<svg id="{f}k{j}" width="46" height="46" viewBox="0 0 200 200">{art.PR["tick"]}</svg>'
        s.h.append(f'<div class="fm" id="{f}" style="left:596px;top:676px;width:400px;height:360px;z-index:5"><div class="h">{form}</div>' + "".join(f'<div class="f" id="{f}f{j}">{a}<b>{v}</b>{tk(j)}</div>' for j, (a, v) in enumerate((("Nama", "Ahmad"), ("No. telefon", "01X-XXX XXXX"), ("Model", model)))) + "</div>")
        s.ft("#" + f, "x:-330,y:260,scale:0,rotation:-14", "x:0,y:0,scale:1,rotation:4", .4, tb + .2, "back.out(1.4)"); s.fx("whoosh-short", tb + .2, .3)
        for j in range(3): s.ft(f"#{f}k{j}", "scale:0", "scale:1", .2, tb + .55 + j * .2, "back.out(2.4)"); s.fx("key-press", tb + .55 + j * .2, .4)
        ch = CH[car] * 470 if car else 235; s.car(car, 575, int(1290 - ch), 470, .3, "right", sweep=1.2, z=8) if car else s.el(art.stick(art.cover_car(), (0, 0, 600, 300), "cc", 470, 235), 585, 1055, 470, 235, .3, "right", z=8)
        if tag: z = min(92, 440 / tw(tag)); s.stamp(tag, 585, 970, z, lastq or last, -7, col=G, z=12)
class Ad:
    def __init__(a): a.defs = []
    def scene(a, at=None, tr="bars", tone="k"): s0 = 0.0 if not a.defs else round(max(0, wt(at, a.defs[-1].s0 + .1) - .08), 3); s = Scene(f"a{len(a.defs)}", s0, None, tr, tone); a.defs.append(s); return s
    def cta(a, car, last, tr="bars", tone="y", **k): s = a.scene("klik", tr, tone); s.cta(car, last, **k); return s
SP.update(art=art, WORDS=W, Y=Y, K=K, R=R, B=B, G=G); PB = Ad(); SP["build"](PB); ENDS = [s.s0 for s in PB.defs][1:] + [CTA_END]
class Real(Ad):
    def scene(a, at=None, tr="bars", tone="k"): s = Ad.scene(a, at, tr, tone); s.D = round(ENDS[len(a.defs) - 1] - s.s0, 3); assert s.D > .35, (s.id, s.D); return s
A = Real(); SP["build"](A); SCN = A.defs; SFX = []
for f in os.listdir(os.path.join(P, "compositions")): os.remove(os.path.join(P, "compositions", f))
TRI = {"zoom": ("scale:.7", "scale:1", .32), "whip": ("x:800", "x:0", .26), "whipl": ("x:-800", "x:0", .26), "drop": ("y:-900", "y:0", .3)}
def comp(name, inner, js, root=""): open(os.path.join(P, "compositions", name + ".html"), "w").write(f'<template>\n<style>#{name}-root{{position:absolute;inset:0;overflow:hidden}}</style>\n<div id="{name}-root" {root} data-composition-id="{name}" data-width="1080" data-height="1920">\n{inner}\n</div>\n<script>(function(){{const tl=gsap.timeline({{paused:true}});\n{js}\nwindow.__timelines["{name}"]=tl;}})();</script>\n</template>\n')
for n, s in enumerate(SCN):
    nx = SCN[n + 1].tr if n + 1 < len(SCN) else ""
    if n and s.tr in TRI: a, b, d = TRI[s.tr]; s.ft(f"#{s.id}-wrap", a, b, d, 0)
    if nx in TRI: s.to(f"#{s.id}-wrap", {"whip": "x:-1000", "whipl": "x:1000", "zoom": "scale:1.4", "drop": "y:900"}[nx], .13, s.D - .13, "power2.in")
    s.ft(f"#{s.id}-drf", "scale:1", f"scale:{1+min(.035, s.D*.011):.3f}", s.D, 0, "none")
    comp(s.id, f'<div class="sr {"lt" if s.lt else "dk"}{" wt" if s.tone == "w" else ""}" id="{s.id}-wrap" style="background:{"transparent" if s.tone == "c" else art.TN[s.tone]["sky"]}"><div class="cam" id="{s.id}-cam"><div class="cam" id="{s.id}-drf">\n' + "\n".join(s.bg + s.h) + "\n</div></div></div>", "\n".join(s.tw)); SFX += s.sfx
# ---------- overlay: progress bar, brand tag, small print, transitions ----------
shutil.copy(os.path.join(KIT, "logo_s.png"), os.path.join(P, "assets/img")); shutil.copy(os.path.join(KIT, "logo.png"), os.path.join(P, "assets/img")); hs = SCN[1].s0
ov = f'<div class="ab" style="left:0;top:0;width:1080px;height:16px;background:rgba(0,0,0,.35);z-index:50"></div><div class="ab" id="ov-pb" style="left:0;top:0;width:1080px;height:16px;background:{Y};transform-origin:0 50%;z-index:51"></div><div class="ab" id="ov-hd" style="left:60px;top:136px;display:flex;align-items:center;gap:14px;background:{K};border-radius:60px;padding:6px 28px 6px 6px;border:4px solid #fff;z-index:40"><img src="assets/img/logo_s.png" width="74" height="74" alt=""/><div style="font-family:Anton;font-size:31px;line-height:1.1;transform:skewX(-8deg);text-transform:uppercase"><span style="color:#fff">Bam Bil</span><br/><span style="color:{Y};font-size:24px">Jual Proton</span></div></div>'
ot = [f'tl.fromTo("#ov-pb",{{scaleX:0}},{{scaleX:{CTA_END/TOTAL:.4f},duration:{CTA_END},ease:"none"}},0);tl.fromTo("#ov-hd",{{x:-500}},{{x:0,duration:.4,ease:"back.out(1.3)"}},{hs+.1:.3f});']
for j, (t0, t1, tx) in enumerate(SP.get("NOTE", [])):
    a = wt(t0); b = wt(t1) if t1 is not None else CTA_END - .05; ov += f'<div class="ab" id="ov-n{j}" style="left:110px;top:1470px;width:800px;text-align:center;text-wrap:balance;font-size:23px;font-weight:700;line-height:1.32;color:#fff;-webkit-text-stroke:5px {K};paint-order:stroke fill;opacity:0;z-index:45">{H.escape(tx)}</div>'; ot.append(f'tl.fromTo("#ov-n{j}",{{opacity:0}},{{opacity:1,duration:.25}},{a:.3f});tl.to("#ov-n{j}",{{opacity:0,duration:.12}},{b:.3f});')
for j, s in enumerate(SCN[1:]):
    t = s.s0; q = f"tr{j}"
    if s.tr == "bars":
        d = -1 if j % 2 else 1; cs = [WH, Y, K, Y, R]
        for b, c in enumerate(cs): ov += f'<div class="ab" id="{q}b{b}" style="left:-500px;top:-60px;width:{[2000,2100,2000,1500,300][b]}px;height:2040px;background:{c};visibility:hidden;z-index:{60+b}"></div>'; dl = b * .035; X = 2900 * d; ot.append(f'tl.set("#{q}b{b}",{{visibility:"visible"}},{max(0,t-.24+dl):.3f});tl.fromTo("#{q}b{b}",{{x:{-X},skewX:-16}},{{x:{X},skewX:-16,duration:.46,ease:"none"}},{max(0,t-.24+dl):.3f});tl.set("#{q}b{b}",{{visibility:"hidden"}},{t+.24+dl:.3f});')
        SFX.append(("whoosh", round(max(0, t - .22), 3), .4, {}))
    elif s.tr == "check":
        for r_ in range(10):
            for c_ in range(6): e = f"{q}c{r_}-{c_}"; ov += f'<div class="ab" id="{e}" style="left:{c_*180-1}px;top:{r_*192-1}px;width:182px;height:194px;background:{K if (r_+c_)%2 else WH};transform:scale(0);z-index:60"></div>'; dl = (r_ + c_) * .009; ot.append(f'tl.fromTo("#{e}",{{scale:0}},{{scale:1,duration:.1,ease:"power2.in"}},{max(0,t-.23+dl):.3f});tl.to("#{e}",{{scale:0,duration:.13,ease:"power2.out"}},{t+.0+dl:.3f});')
        SFX.append(("whoosh", round(max(0, t - .2), 3), .4, {}))
    elif s.tr == "brush":
        for b in range(5): ov += f'<svg class="ab" id="{q}b{b}" style="left:-1400px;top:{b*384-60}px;z-index:60;visibility:hidden" width="2600" height="510" viewBox="0 0 2600 510" preserveAspectRatio="none"><path d="M0 60 L120 20 L90 70 L2400 0 L2560 60 L2420 110 L2600 180 L2440 240 L2580 330 L2420 380 L2520 470 L200 510 L60 440 L160 380 L20 300 L140 240 L30 150z" fill="{Y if b%2==0 else K}"/></svg>'; g = 1 if b % 2 else -1; dl = b * .025; ot.append(f'tl.set("#{q}b{b}",{{visibility:"visible"}},{max(0,t-.24+dl):.3f});tl.fromTo("#{q}b{b}",{{x:{-2700*g}}},{{x:{700},duration:.2,ease:"power2.in"}},{max(0,t-.24+dl):.3f});tl.to("#{q}b{b}",{{x:{3000*g},duration:.24,ease:"power2.out"}},{t+dl*.6:.3f});tl.set("#{q}b{b}",{{visibility:"hidden"}},{t+.32:.3f});')
        SFX.append(("whoosh", round(max(0, t - .22), 3), .42, {}))
    else: ov += f'<div class="ab" id="{q}" style="inset:0;background:{Y if s.tone not in ("y",) else WH};opacity:0;z-index:60"></div>'; ot.append(f'tl.fromTo("#{q}",{{opacity:0}},{{opacity:.85,duration:.06}},{t-.06:.3f});tl.to("#{q}",{{opacity:0,duration:.2,ease:"power2.out"}},{t+.01:.3f});'); SFX.append(("whoosh-short", round(max(0, t - .1), 3), .36, {})); s.tr != "cut" and SFX.append(("impact-bass-1", round(t, 3), .26, {}))
comp("over", ov, "\n".join(ot))
# ---------- logo closing ----------
bars = "".join(f'<div class="ab" id="ou-b{k}" style="left:-300px;top:{140+k*190}px;width:{700+(k*317)%700}px;height:{[70,24,110,36,18,84,28,60,20][k]}px;background:{[Y,WH,Y,"#2A3240",Y,"#2A3240",Y,WH,Y][k]}"></div>' for k in range(9))
ou = f'<div class="ab" style="inset:0;background:{K}"></div><div class="ab" style="left:-10px;top:380px;width:1100px;height:1100px;background-image:radial-gradient(#242D3B 34%,transparent 36%);background-size:38px 38px;-webkit-mask-image:radial-gradient(closest-side,#000 40%,transparent);mask-image:radial-gradient(closest-side,#000 40%,transparent)"></div>{bars}<svg class="ab" id="ou-ring" style="left:120px;top:360px" width="840" height="840" viewBox="0 0 840 840"><circle cx="420" cy="420" r="404" fill="none" stroke="{Y}" stroke-width="16" stroke-dasharray="2540" stroke-dashoffset="2540" id="ou-c" transform="rotate(-90 420 420)"/></svg><img class="ab" id="ou-logo" src="assets/img/logo.png" style="left:150px;top:390px;width:780px;height:780px" alt=""/><div class="ab" id="ou-sh" style="left:150px;top:390px;width:780px;height:780px;border-radius:50%;background:linear-gradient(110deg,rgba(255,255,255,0) 42%,rgba(255,255,255,.6) 50%,rgba(255,255,255,0) 58%);background-size:280% 100%"></div><div class="ab" id="ou-1" style="left:140px;top:1246px;width:800px;height:128px;border-radius:70px;background:{B};border:9px solid #fff;font-family:Anton;font-size:62px;display:flex;align-items:center;justify-content:center;gap:18px;color:#fff;white-space:nowrap">{art.stick(art.PR["link"],(0,0,200,200),"ob",74,74,False,False)}KLIK LINK KAT BIO</div><div class="ab" id="ou-2" style="left:0;top:1400px;width:1080px;text-align:center;font-size:44px;font-weight:900;color:{Y}">@bambiljualproton</div>'
oj = "".join(f'tl.fromTo("#ou-b{k}",{{x:{-1900 if k%2 else 1900},skewX:-22}},{{x:{1900 if k%2 else -1900},skewX:-22,duration:.7,ease:"power1.inOut"}},{.0+k*.02:.2f});' for k in range(9)) + 'tl.fromTo("#ou-logo",{scale:3.2,opacity:0,rotation:-24},{scale:1,opacity:1,rotation:0,duration:.42,ease:"power4.in"},.1);tl.to("#ou-logo",{scale:1.05,duration:.08},.52);tl.to("#ou-logo",{scale:1,duration:.12},.6);tl.to("#ou-c",{strokeDashoffset:0,duration:.6,ease:"power2.inOut"},.5);tl.fromTo("#ou-sh",{backgroundPosition:"130% 0"},{backgroundPosition:"-60% 0",duration:.8,ease:"power2.inOut"},1.0);tl.fromTo("#ou-1",{scale:0},{scale:1,duration:.34,ease:"back.out(2)"},.8);tl.fromTo("#ou-1",{scale:1},{scale:1.05,duration:.28,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false},1.2);tl.fromTo("#ou-2",{opacity:0,y:30},{opacity:1,y:0,duration:.3},1.05);tl.fromTo("#ou-ring",{rotation:0},{rotation:8,duration:3,ease:"none"},0);'
ou += f'<div class="ab" id="ou-pb" style="left:0;top:0;width:1080px;height:16px;background:{Y};transform-origin:0 50%"></div>'; oj += f'tl.fromTo("#ou-pb",{{scaleX:{CTA_END/TOTAL:.4f}}},{{scaleX:1,duration:{OUT_D},ease:"none"}},0);'; comp("outro", ou, oj)
SFX += [("whoosh-cinematic", CTA_END, .26, {"dur": 2.6, "fo": .4}), ("impact-bass-2", CTA_END + .44, .55, {}), ("sparkle", CTA_END + 1.05, .24, {"dur": 1.4}), ("pop", CTA_END + .82, .35, {})]
# ---------- captions: active word in a yellow box ----------
HOT = {x.lower() for x in SP.get("HOT", [])}; groups = []; cur = []
for i, w in enumerate(W):
    cur.append(w); nl = len(W[i + 1]["text"]) + 1 if i + 1 < len(W) else 0; gp = W[i + 1]["start"] - w["end"] if i + 1 < len(W) else 9
    if w["eos"] or len(cur) >= 4 or (w["text"][-1] in ",:;" and len(cur) >= 2) or gp > .4 or sum(len(q["text"]) + 1 for q in cur) + nl > 19: groups.append(cur); cur = []
if cur: groups.append(cur)
co = ""; cj = []
for gi, g in enumerate(groups):
    st = max(0.0, g[0]["start"] - .06); nx = groups[gi + 1][0]["start"] - .06 if gi + 1 < len(groups) else CTA_END; en = min(nx, g[-1]["end"] + .8); tx = [H.escape(w["text"].rstrip(",.;:").upper()) for w in g]; lt = [q for q in SCN if q.s0 <= g[0]["start"] + .05][-1].lt; fs = min(72, 860 / (_M.getlength(" ".join(tx)) / 200 + .22 * len(tx))); co += f'<div class="ab" id="cg{gi}" style="left:90px;top:1318px;width:900px;text-align:center;font-weight:900;font-size:{fs:.0f}px;line-height:1.25;white-space:nowrap;visibility:hidden">' + "".join(f'<span style="position:relative;display:inline-block;margin:0 .11em;padding:0 .13em"><span style="color:{Y if not lt and (key(w["text"]) in HOT or w["text"].startswith("RM")) else "#fff"};-webkit-text-stroke:14px {K};paint-order:stroke fill">{x}</span><span id="cg{gi}w{wi}" style="position:absolute;inset:0;background:{K if lt else Y};color:{Y if lt else K};border-radius:.2em;opacity:0;text-align:center">{x}</span></span>' for wi, (w, x) in enumerate(zip(g, tx))) + "</div>"
    cj.append(f'tl.set("#cg{gi}",{{visibility:"visible"}},{st:.3f});tl.fromTo("#cg{gi}",{{scale:.86}},{{scale:1,duration:.14,ease:"back.out(2)"}},{st:.3f});tl.set("#cg{gi}",{{visibility:"hidden"}},{en:.3f});')
    for wi, w in enumerate(g): e = g[wi + 1]["start"] if wi + 1 < len(g) else en; cj.append(f'tl.set("#cg{gi}w{wi}",{{opacity:1}},{w["start"]:.3f});tl.set("#cg{gi}w{wi}",{{opacity:0}},{e:.3f});tl.fromTo("#cg{gi}w{wi}",{{scale:1}},{{scale:1.08,duration:.1,ease:"power2.out",immediateRender:false}},{w["start"]:.3f});')
if not SP.get("CAPS", True): co, cj = "", []
comp("captions", co, "\n".join(cj))
if CLIPS: BD = Scene("bgc", 0.0, CTA_END, "", "k"); BD.plain(); comp("bgc", f'<div class="sr dk" style="background:{art.TN["k"]["sky"]}">' + "\n".join(BD.bg + BD.h) + "</div>", "\n".join(BD.tw))
# ---------- audio ----------
AU = os.path.join(P, "assets/audio")
if not os.path.exists(f"{AU}/bgm.wav") or "--audio" in sys.argv:
    import numpy as np, soundfile as sf
    run(f'ffmpeg -nostdin -loglevel error -y -i "{P}/voice.mp3" -ar 48000 -ac 1 "{AU}/v_raw.wav"'); x, sr = sf.read(f"{AU}/v_raw.wav"); parts = []; last = 0
    for at, d in INSERTS: c = int(at * sr); parts += [x[last:c], np.zeros(int(d * sr))]; last = c
    parts.append(x[last:]); sf.write(f"{AU}/v_pad.wav", np.concatenate(parts), sr); run(f'ffmpeg -nostdin -loglevel error -y -i "{AU}/v_pad.wav" -af "highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=2.2,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120,loudnorm=I=-14.5:TP=-1.5:LRA=8" -ar 48000 -ac 2 "{AU}/voice.wav"')
    if SP.get("SILENT"): run(f'ffmpeg -nostdin -loglevel error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t {CTA_END} "{AU}/voice.wav"')
    run(f'ffmpeg -nostdin -loglevel error -y -stream_loop 1 -i "{KIT}/bgm/{SP.get("BGM","punchy")}.mp3" -t {TOTAL} -af "acompressor=threshold=-22dB:ratio=3:attack=8:release=160,loudnorm=I=-17:TP=-2:LRA=6,afade=t=out:st={TOTAL-1.4:.2f}:d=1.4" -ar 48000 -ac 2 "{AU}/bgm_n.wav"'); run(f'python3 "{KIT}/duck.py" "{AU}/bgm_n.wav" "{AU}/voice.wav" "{AU}/bgm.wav" {SP.get("BGM_DB", -2.0)}')
    for f in ("v_raw.wav", "v_pad.wav", "bgm_n.wav"): os.remove(os.path.join(AU, f))
VD = dur(f"{AU}/voice.wav"); sfd = {}; tracks = {}; aud = []; lastn = {}
for k, (n, t, v, kw) in enumerate(sorted(SFX, key=lambda x: x[1])):
    if t < 0 or t > TOTAL - .1 or t - lastn.get(n, -9) < .07: continue
    sfd.setdefault(n, None); sfd[n] = sfd[n] or dur(f"{KIT}/sfx/{n}.mp3"); lastn[n] = t; d = min(kw.get("dur", sfd[n]), TOTAL - t); tr = next(q for q in range(12, 70) if tracks.get(q, -1) <= t); tracks[tr] = t + d + .01; aud.append(f'<audio id="sfx-{k:03d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-volume="{v}"' + (f' data-fade-out="{kw["fo"]}"' if "fo" in kw else "") + "></audio>")
def cm(cid, s, d, tr, z, kind="graphics"): return f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-track-kind="{kind}" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:{z}"></div>'
CS = {0: "left:70px;top:250px;width:940px;height:890px;border-radius:38px;border:12px solid #fff;box-shadow:14px 16px 0 rgba(0,0,0,.4)", 1: "left:0;top:0;width:1080px;height:1920px"}
rows = ([cm("bgc", 0, CTA_END, 4, 1)] if CLIPS else []) + [f'<video id="cl{j}" src="{f}" data-start="{t:.3f}" data-duration="{min(d, CTA_END - t):.3f}" data-media-start="0" data-track-index="{5 + j % 2}" muted playsinline style="position:absolute;{CS[len(x)]};object-fit:cover;z-index:2"></video>' for j, (f, t, d, *x) in enumerate(CLIPS)] + [cm(s.id, s.s0, s.D, 1, 3) for s in SCN] + [cm("outro", CTA_END, OUT_D, 1, 6), cm("over", 0, CTA_END, 2, 4), cm("captions", 0, CTA_END, 3, 5, "captions"), f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0.000" data-duration="{min(VD, TOTAL):.3f}" data-track-index="10" data-volume="1"></audio>', f'<audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0.000" data-duration="{TOTAL:.3f}" data-track-index="11" data-volume="1" data-timeline-role="music"></audio>']
NL = "\n"; open(os.path.join(P, "index.html"), "w").write(f'<!doctype html>\n<html lang="ms">\n<head>\n<meta charset="UTF-8"/>\n<meta name="viewport" content="width=1080, height=1920"/>\n<script src="assets/gsap.min.js"></script>\n<style>\n{open(os.path.join(KIT, "bb.css")).read()}</style>\n</head>\n<body>\n<div id="root" data-composition-id="main" data-start="0.000" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920">\n{NL.join(rows + aud)}\n</div>\n<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script>\n</body>\n</html>\n')
json.dump({"id": os.path.basename(P), "name": os.path.basename(P)}, open(os.path.join(P, "meta.json"), "w"))
print(f"OK {os.path.basename(P)} total={TOTAL}s pause={ps} " + " ".join(f"{s.id}@{s.s0:.2f}+{s.D:.2f}" for s in SCN) + f" sfx={len(aud)}")
