"""Bina projek HyperFrames (projek/) daripada rakaman skrin, kit Bam Bil dan suara. Audio dicampur siap ke assets/mix.wav.
guna: python3 tools/bina.py <folder node_modules> [--tanpa-audio]"""
import glob, json, math, os, re, shutil, subprocess, sys
from PIL import ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NM = sys.argv[1]; KIT = f"{R}/src/kit"; P = os.environ.get("PROJEK", f"{R}/projek"); A = f"{P}/assets"; sys.path.insert(0, KIT); import art
K, Y, W, RD, B, G = art.K, art.Y, art.W, art.R, art.B, art.G; SK = f"{R}/work/skrin"
M = json.load(open(f"{R}/work/masa.json")); TOTAL = M["total"]; S = {s["id"]: s for s in M["scenes"]}; CH = json.load(open(f"{KIT}/stk/h.json"))
def w(s, q, n=0):   # masa mula perkataan
    c = [x for x in S[s]["words"] if x[0].lower().startswith(q.lower())]; assert c, (s, q); return c[n][1]
def ff(*c): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, c)], check=True)
_A = ImageFont.truetype(f"{KIT}/fonts/Anton.ttf", 200); _M = ImageFont.truetype(f"{KIT}/fonts/Montserrat.ttf", 200); _M.set_variation_by_axes([900])
tw = lambda s, f=_A: f.getlength(re.sub(r"[\^*~|]", "", s).upper()) / 200
def mk(s):   # ^kotak kuning/hitam^  *merah*  ~huruf kuning~
    for a, c in (("^", "hx"), ("*", "hr"), ("~", "hy")): s = re.sub(re.escape(a) + "(.+?)" + re.escape(a), rf'<span class="{c}">\1</span>', s)
    return s
TL, FX, OV = [], [], []; SC = []
def ft(q, a, b, d, t, e="power3.out", ir=True): TL.append(f'tl.fromTo("{q}",{{{a}}},{{{b},duration:{d},ease:"{e}"{"" if ir else ",immediateRender:false"}}},{t:.3f});')
def to(q, b, d, t, e="power2.out"): TL.append(f'tl.to("{q}",{{{b},duration:{d},ease:"{e}"}},{t:.3f});')
def st(q, b, t): TL.append(f'tl.set("{q}",{{{b}}},{t:.3f});')
def fx(n, t, v=.35, off=0, d=None, f=None): FX.append((n, round(max(0, t), 3), v, off, d, f))
class Sc:
    def __init__(s, i, t0, t1, tone, sky=None):
        s.id, s.t0, s.t1, s.tone = i, t0, t1, tone; s.lt = tone in "yw"; s.n = 0; s.h = []; s.T = art.TN[tone]; s.sky = sky or s.T["sky"]; SC.append(s)
        if t0 > 0: st(f"#{i}", 'visibility:"visible"', t0)
        st(f"#{i}", 'visibility:"hidden"', t1); ft(f"#{i}-drf", "scale:1", f"scale:{1+min(.04,(t1-t0)*.012):.3f}", round(t1 - t0, 3), t0, "none", False)
    def nid(s): s.n += 1; return f"{s.id}-{s.n}"
    def yo(s, q, a, b, d, t, e="sine.inOut", ex=""): TL.append(f'tl.fromTo("{q}",{{{a}}},{{{b},duration:{d},ease:"{e}",yoyo:true,repeat:{max(1, math.ceil((s.t1-t)/d))},immediateRender:false{ex}}},{t:.3f});')
    def out(s, q, t, how="pop"): t and to(q, {"pop": "opacity:0,scale:.6", "up": "opacity:0,y:-120", "left": "opacity:0,x:-500", "right": "opacity:0,x:500", "drop": "opacity:0,y:220", "zoom": "opacity:0,scale:2.2"}[how], .15, t, "power2.in")
    def raw(s, h): s.h.append(h)
    def streaks(s, dots=True):
        q = s.nid(); c = [s.T["a"], s.T["b"], s.T["a"], s.T["b"], s.T["ac"] if s.tone in "kn" else W]; D = s.t1 - s.t0
        for k in range(9): s.h.append(f'<div class="stk" id="{q}s{k}" style="left:0;top:{160+k*205%1500}px;width:{260+(k*173)%420}px;height:{[34,16,60,22,12][k%5]}px;background:{c[k%5]};opacity:{.55 if k%5==4 else 1}"></div>'); x = -600 + (k * 311) % 900; ft(f"#{q}s{k}", f"x:{x},skewX:-24", f"x:{x+D*230*(1+k%3*.45):.0f},skewX:-24", round(D, 3), s.t0, "none", False)
        if dots:
            for a, b in ((760, 200), (-140, 1260)): s.h.append(f'<div class="ab" style="left:{a}px;top:{b}px;width:480px;height:480px;background-image:radial-gradient({s.T["b"]} 34%,transparent 36%);background-size:34px 34px;-webkit-mask-image:radial-gradient(closest-side,#000 30%,transparent);mask-image:radial-gradient(closest-side,#000 30%,transparent)"></div>')
    def txt(s, text, y, size, t, how="slam", x=60, wd=960, until=None, out="pop", rot=0, z=12, snd=True, cls=""):
        size = round(min(size, min(wd, 905) / (tw(text) + .12 + .32 * (text.count("^") // 2 + text.count("*") // 2))), 1); i = s.nid(); q = f"#{i}i"; r = f",rotation:{rot}"
        s.h.append(f'<div class="tx {cls}" id="{i}" style="left:{x}px;top:{y}px;width:{wd}px;text-align:center;font-size:{size}px;z-index:{z}"><span class="in" id="{i}i"><span class="sk">{mk(text)}</span></span></div>')
        if how == "slam": ft(q, f"scale:2.5,opacity:0{r}", f"scale:1,opacity:1{r}", .2, t, "power4.in"); ft(q, "scale:1", "scale:1.07", .07, t + .2, "power1.out", False); to(q, "scale:1", .08, t + .27); snd and fx("impact-bass-1", t + .13, .34)
        elif how == "pop": ft(q, f"scale:.2,opacity:0{r}", f"scale:1,opacity:1{r}", .34, t, "back.out(2.4)"); snd and fx("pop", t, .3)
        elif how == "up": ft(q, f"y:130,opacity:0{r}", f"y:0,opacity:1{r}", .3, t, "back.out(1.6)"); snd and fx("whoosh-short", t, .2)
        elif how == "now": ft(q, f"scale:1.1{r}", f"scale:1{r}", .34, t, "power3.out")
        s.out("#" + i, until, out); return i
    IN = {"up": ("y:500,opacity:0", .4, "back.out(1.5)"), "drop": ("y:-1700,opacity:1", .42, "bounce.out"), "left": ("x:-1100,opacity:1", .45, "back.out(1.1)"), "right": ("x:1100,opacity:1", .45, "back.out(1.1)"), "pop": ("scale:0,opacity:0", .36, "back.out(2)"), "slam": ("scale:3,opacity:0", .2, "power4.in"), "spin": ("scale:0,opacity:0,rotation:-200", .45, "back.out(1.5)")}
    def el(s, inner, x, y, wd=None, h=None, t=0.0, how="pop", until=None, out="pop", rot=0, z=6, snd="pop", vol=.28, idle=None, css="", cls="ab"):
        i = s.nid(); dim = (f"width:{wd}px;" if wd else "") + (f"height:{h}px;" if h else ""); s.h.append(f'<div class="{cls}" id="{i}" style="left:{x}px;top:{y}px;{dim}z-index:{z};{css}"><div id="{i}b" style="width:100%;height:100%;position:relative">{inner.replace("@@", i)}</div></div>')
        if how == "now": ft("#" + i, f"scale:1.04,rotation:{rot}", f"scale:1,rotation:{rot}", .3, t); d = .3
        else: a, d, e = s.IN[how]; ft("#" + i, a + (f",rotation:{rot}" if "rotation" not in a else ""), f"x:0,y:0,scale:1,opacity:1,rotation:{rot}", d, t, e)
        if snd and how != "now": fx({"drop": "impact-bass-2", "slam": "impact-bass-1", "left": "whoosh-short", "right": "whoosh-short"}.get(how, snd), t + {"drop": .13, "slam": .13}.get(how, 0), vol)
        b = f"#{i}b"; u = t + d
        if idle == "bob": s.yo(b, "y:0", "y:-14", .5, u)
        elif idle == "pulse": s.yo(b, "scale:1", "scale:1.08", .3, u)
        elif idle == "jit": s.yo(b, "rotation:-2.5", "rotation:2.5", .08, u, "none")
        elif idle == "swing": s.yo(b, "rotation:-6", "rotation:6", .45, u, ex=',transformOrigin:"50% 10%"')
        s.out("#" + i, until, out); return i
    def prop(s, name, x, y, wd, t, how="pop", until=None, rot=0, idle="bob", z=6, snd="pop", vol=.28): return s.el(art.stick(art.PR[name], (0, 0, 200, 200), "@@", wd, wd), x, y, wd, wd, t, how, until, "pop", rot, z, snd, vol, idle)
    def who(s, kind, x, y, h, t, how="up", armL="down", armR="down", mouth="smile", act="", until=None, z=5, rot=0, snd="whoosh-short"):
        wd = round(h * 320 / 660); i = s.el(art.stick(art.person(kind, armL, armR, mouth), (0, 0, 320, 660), "@@", wd, h), x, y, wd, h, t, how, until, "pop", rot, z, snd, .2); u = t + .4
        s.yo(f".{i}-top", "y:0,scaleY:1", "y:3,scaleY:.985", .55, u, ex=',svgOrigin:"160 420"')
        for k in range(int((s.t1 - u) / 1.3) + 1): TL.append(f'tl.to(".{i}-eye",{{scaleY:.1,svgOrigin:"160 116",duration:.06,yoyo:true,repeat:1}},{u+.25+k*1.3:.2f});')
        for a in act.split():
            if a == "shake": s.yo(f".{i}-head", "rotation:-6", "rotation:6", .16, u, ex=',svgOrigin:"160 185"')
            if a == "nod": s.yo(f".{i}-head", "rotation:-4", "rotation:4", .5, u, ex=',svgOrigin:"160 185"')
        return i
    def car(s, name, x, y, wd, t, how="left", until=None, z=6, snd=True, flip=False, rot=0):
        h = round(CH[name] * wd); i = s.nid(); s.h.append(f'<div class="ab" id="{i}" style="left:{x}px;top:{y}px;width:{wd}px;height:{h}px;z-index:{z}"><div id="{i}b" style="width:100%;height:100%;transform-origin:50% 92%"><img src="assets/stk/{name}.webp" alt="" style="width:100%;height:100%;display:block;{"transform:scaleX(-1)" if flip else ""}"/></div></div>'); STK.add(name)
        a, d, e = {"left": ("x:-1300", .5, "back.out(.9)"), "right": ("x:1300", .5, "back.out(.9)"), "pop": ("scale:0", .4, "back.out(1.7)"), "drop": ("y:-1300", .5, "bounce.out")}[how]; ft("#" + i, a + f",rotation:{rot}", f"x:0,y:0,scale:1,rotation:{rot}", d, t, e)
        if snd: fx("car-pass" if how in ("left", "right") else "pop", t - (.1 if how != "pop" else 0), .3 if how != "pop" else .22)
        s.yo(f"#{i}b", "scaleY:1", "scaleY:.985", .5, t + d); s.out("#" + i, until); return i
    def stamp(s, text, x, y, size, t, rot=-8, col=RD, z=16, until=None, wd=None):
        size = round(min(size, ((wd or 1010 - x) - 34) / (tw(text) + .66))); i = s.nid(); s.h.append(f'<div class="stp" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;z-index:{z};color:{col};border-color:{col}{f";width:{wd}px;text-align:center" if wd else ""}">{mk(text)}</div>'); ft("#" + i, f"scale:3,opacity:0,rotation:{rot+14}", f"scale:1,opacity:1,rotation:{rot}", .19, t, "power4.in"); fx("impact-bass-1", t + .13, .42); s.shake(t + .19, 12); s.out("#" + i, until); return i
    def card(s, x, y, wd, t, html, cls="", how="pop", rot=0, z=14, until=None, snd="pop"): return s.el(html, x, y, wd, None, t, how, until, "pop", rot, z, snd, .3, None, "", "ab kd " + cls)
    def shake(s, t, a=10): TL.append(f'tl.to("#{s.id}-cam",{{keyframes:[{{x:{-a},y:{a*.6:.1f},duration:.045}},{{x:{a*.8:.1f},y:{-a*.5:.1f},duration:.05}},{{x:{-a*.45:.1f},y:{a*.3:.1f},duration:.05}},{{x:0,y:0,duration:.07}}]}},{t:.3f});')
    def burst(s, x, y, t, r=360, n=14):
        i = s.nid(); s.h.append(f'<div class="ring" id="{i}" style="left:{x-r/2:.0f}px;top:{y-r/2:.0f}px;width:{r:.0f}px;height:{r:.0f}px;opacity:0;z-index:15"></div>'); ft("#" + i, "scale:.25,opacity:1", "scale:1.8,opacity:0", .5, t, "power2.out", False)
        for k in range(n): a = 2 * math.pi * k / n + .2; d0, d1 = r * .45, r * (1 + k * 7 % 5 * .1); q = f"{i}p{k}"; g = math.degrees(a) + 90; s.h.append(f'<div class="spk" id="{q}" style="left:{x-6:.0f}px;top:{y-23:.0f}px;opacity:0;z-index:15"></div>'); ft("#" + q, f"x:{d0*math.cos(a):.0f},y:{d0*math.sin(a)*.62:.0f},rotation:{g:.0f},scaleY:1,opacity:1", f"x:{d1*math.cos(a):.0f},y:{d1*math.sin(a)*.62:.0f},rotation:{g:.0f},scaleY:.15,opacity:0", round(.4 + k % 3 * .08, 2), t, "power2.out", False)
    def flash(s, t, a=.75, col="#fff"): i = s.nid(); s.h.append(f'<div class="ab" id="{i}" style="inset:0;background:{col};opacity:0;z-index:30"></div>'); ft("#" + i, f"opacity:{a}", "opacity:0", .28, t, "power2.out", False)
    def phone(s, vid, how="right", t=None, x=240, y=434):   # telefon 2D gaya pelekat, video rakaman di dalam
        t = s.t0 if t is None else t; q = f"ph-{vid}"; d = round(s.t1 - s.t0 + .1, 3); VID.append(vid)
        s.h.append(f'<div class="ab" id="{q}" style="left:{x}px;top:{y}px;width:600px;height:1290px;z-index:5"><div class="hp"></div><div class="bar">10:00<i></i><b></b></div><div class="skr"><video id="v-{vid}" class="clip" src="assets/{vid}.mp4" data-start="{s.t0}" data-duration="{d}" data-track-index="{len(VID)}" muted playsinline></video></div></div>')
        if how: a = {"right": "x:900,rotation:14", "left": "x:-900,rotation:-14", "up": "y:1400,rotation:6"}[how]; ft("#" + q, a, "x:0,y:0,rotation:0", .5, t, "back.out(1.1)")
        return q
STK, VID = set(), []
exec(open(f"{R}/src/babak.py").read())
# ---------- telefon & fail ----------
shutil.rmtree(A, ignore_errors=True); [os.makedirs(f"{A}/{x}") for x in ("img", "stk", "fonts", "mula")]; os.makedirs(f"{P}/lib", exist_ok=True)
for f in ("logo.png", "logo_s.png"): shutil.copy(f"{KIT}/{f}", f"{A}/img/")
for f in ("Anton", "Montserrat"): shutil.copy(f"{KIT}/fonts/{f}.ttf", f"{A}/fonts/")
for n in STK: shutil.copy(f"{KIT}/stk/{n}.webp", f"{A}/stk/")
shutil.copy(f"{NM}/gsap/dist/gsap.min.js", f"{P}/lib/"); [shutil.copy(f"{NM}/three/build/{x}", f"{P}/lib/") for x in ("three.module.js", "three.core.js")]; shutil.copy(f"{R}/src/telefon3d.js", P)
for f in sorted(glob.glob(f"{SK}/f_mula/*.jpg")): shutil.copy(f, f"{A}/mula/")
LEBAR = {"pameran": 1236}
def enc(k):
    e = f"{R}/work/{k}.mp4"; src = sorted(glob.glob(f"{SK}/f_{k}/*.jpg")); need = int((S[k]["t1"] - S[k]["t0"] + .1) * 30); lama = os.path.exists(e) and len(src) < need   # rakaman sedang berjalan: guna video lama
    assert lama or len(src) >= need, (k, len(src), need)
    if not lama and (not os.path.exists(e) or os.path.getmtime(e) < os.path.getmtime(src[-1])): ff("-framerate", 30, "-i", f"{SK}/f_{k}/%04d.jpg", "-vf", f"scale={LEBAR.get(k, 824)}:-2:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", 14, "-g", 15, "-an", e)
    shutil.copy(e, f"{A}/{k}.mp4")
for k in VID: enc(k)
for n, src in GAMBAR.items(): ff("-i", src, "-q:v", 2, f"{A}/img/{n}.jpg")
# ---------- kapsyen: perkataan aktif dalam kotak ----------
hc = []
for gi, (s, words, lt) in enumerate(CAPS):
    i0 = w(s, words[0]); ix = next(k for k, x in enumerate(S[s]["words"]) if x[1] == i0); g = S[s]["words"][ix:ix + len(words)]; assert [x[0].strip(",.!?").lower() for x in g] == [x.strip(",.!?").lower() for x in words], (g, words)
    a = g[0][1] - .06; nx = [w(c[0], c[1][0]) - .06 for c in CAPS[gi + 1:gi + 2]]; e = min([g[-1][2] + .5] + nx); tx = [x[0].rstrip(",.").upper() for x in g]; fs = min(74, 880 / (_M.getlength(" ".join(tx)) / 200 + .24 * len(tx)))
    hc.append(f'<div class="cg {"lt" if lt else "dk"}" id="cg{gi}" style="font-size:{fs:.0f}px">' + "".join(f'<span class="wd"><span class="o">{x}</span><span class="v" id="cg{gi}w{n}">{x}</span></span>' for n, x in enumerate(tx)) + "</div>")
    st(f"#cg{gi}", 'visibility:"visible"', a); ft(f"#cg{gi}", "scale:.86", "scale:1", .14, a, "back.out(2)"); st(f"#cg{gi}", 'visibility:"hidden"', e)
    for n, x in enumerate(g): st(f"#cg{gi}w{n}", "opacity:1", x[1]); st(f"#cg{gi}w{n}", "opacity:0", g[n + 1][1] if n + 1 < len(g) else e); ft(f"#cg{gi}w{n}", "scale:1", "scale:1.08", .1, x[1], "power2.out", False)
# ---------- halaman ----------
body = "\n".join(f'<div class="sr {"lt" if s.lt else "dk"}" id="{s.id}" style="background:{s.sky};visibility:{"visible" if s.t0 == 0 else "hidden"}"><div class="cam" id="{s.id}-cam"><div class="cam" id="{s.id}-drf">\n' + "\n".join(s.h) + "\n</div></div></div>" for s in SC)
x = open(f"{R}/src/index.tpl.html").read(); rep = dict(BODY=body, OVER="\n".join(OV), CAPS="\n".join(hc), TL="\n".join(TL), TOTAL=str(TOTAL), DATA=json.dumps(DATA))
x = re.sub(r"%%(\w+)%%", lambda m: rep[m[1]], x); open(f"{P}/index.html", "w").write(x)
json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, open(f"{P}/hyperframes.json", "w")); json.dump({"name": "bambil-website-showroom", "private": True, "type": "module"}, open(f"{P}/package.json", "w"))
if "--tanpa-audio" in sys.argv: ff("-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", TOTAL, f"{A}/mix.wav")
else: import audio; audio.campur(R, KIT, FX, TOTAL, GO, f"{A}/mix.wav")
print("siap", len(SC), "babak", len(TL), "gerakan", len(FX), "bunyi")
