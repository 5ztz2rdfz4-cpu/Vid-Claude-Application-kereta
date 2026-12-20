# Salam Automobile TikTok generator: spec.py (+ ElevenLabs voice.mp3 & times.json) -> HyperFrames project.
# Usage: python3 _kit/gen.py <project_dir>      (project_dir holds spec.py, vo.txt, times.json, voice.mp3)
#        python3 _kit/gen.py <project_dir> --words   (print numbered words to pick cue indices)
# Theme is fixed (house style from the reference videos); only the content comes from spec.py.
import sys, os, json, re, shutil, subprocess, html as H
KIT = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(KIT, "base")
P = os.path.abspath(sys.argv[1])
# vo.txt: plain words; {38,990|tiga puluh lapan ribu sembilan ratus sembilan puluh} = shown as 38,990, spoken as words
RAW = open(os.path.join(P, "vo.txt")).read().strip()
TIMES0 = json.load(open(os.path.join(P, "times.json")))  # [[start,end],...] one per whitespace word of the spoken text
# natural pauses: after a sentence end, make the gap at least PAUSE s (silence inserted, voice speed untouched)
PAUSE = 0.30
SPOKEN = re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", RAW).split()
assert len(SPOKEN) == len(TIMES0), (len(SPOKEN), len(TIMES0))
INSERTS = []; shift = 0.0; T2 = []
for i, (a, b) in enumerate(TIMES0):
    T2.append([round(a + shift, 3), round(b + shift, 3)])
    if i + 1 < len(TIMES0) and SPOKEN[i][-1] in ".?!":
        g = TIMES0[i + 1][0] - b
        if g < PAUSE: INSERTS.append((round(b + g / 2, 3), round(PAUSE - g, 3))); shift += PAUSE - g
TIMES0 = T2
TOK, TIMES = [], []; k = 0
for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}(\S*)|(\S+)", RAW):
    if m.group(4): TOK.append(m.group(4)); TIMES.append(TIMES0[k]); k += 1
    else:
        n = len(m.group(2).split()); TOK.append(m.group(1) + m.group(3)); TIMES.append([TIMES0[k][0], TIMES0[k + n - 1][1]]); k += n
assert k == len(TIMES0), (k, len(TIMES0))
if "--words" in sys.argv:
    for i, (t, (s, e)) in enumerate(zip(TOK, TIMES)): print(f"{i}:{t}@{s:.2f}", end="  ")
    print(); sys.exit()
SP = {}; exec(open(os.path.join(P, "spec.py")).read(), SP)
W = [{"text": t, "start": s, "end": e} for t, (s, e) in zip(TOK, TIMES)]
def T(i): return W[i]["start"] if isinstance(i, int) else float(i[1:])  # int = word index, "t12.3" = seconds
VEND = W[-1]["end"]

def run(cmd): subprocess.run(cmd, shell=True, check=True)
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{f}"', shell=True))

# ---------- project skeleton ----------
for d in ["compositions", "assets/audio", "assets/img", "renders"]: os.makedirs(os.path.join(P, d), exist_ok=True)
for f in ["hyperframes.json", "package.json", ".gitignore", "CLAUDE.md", "AGENTS.md"]: shutil.copy(os.path.join(BASE, f), P)
for d in ["assets/logo", "assets/sfx"]:
    if not os.path.exists(os.path.join(P, d)): shutil.copytree(os.path.join(BASE, d), os.path.join(P, d))

# ---------- timing ----------
SC = SP["SCENES"]
starts = [0.0] + [max(0.0, T(s["at"]) - 0.12) for s in SC[1:]]
CTA_END = round(VEND + SP.get("CTA_TAIL", 0.45), 3)
OUTRO = SP.get("OUTRO_D", 4.0)
TOTAL = round(CTA_END + OUTRO, 3)
assert TOTAL <= 40.0, f"too long: {TOTAL}"
ends = starts[1:] + [CTA_END]

# ---------- small markup helpers ----------
def mk(s):  # *gold* !red! ~green~  ->spans
    s = H.escape(s, quote=False)
    s = re.sub(r"\*(.+?)\*", r'<span class="g-text">\1</span>', s)
    s = re.sub(r"!(.+?)!", r'<span class="r-text">\1</span>', s)
    s = re.sub(r"~(.+?)~", r'<span class="gr-text">\1</span>', s)
    return s.replace("|", "<br />")
def img(src):  # copy image into project assets
    if not src: return ""
    if not os.path.exists(src if os.path.isabs(src) else os.path.join(KIT, src)): print("MISSING IMAGE", src); return ""
    b = os.path.basename(src); dst = os.path.join(P, "assets/img", b)
    if not os.path.exists(dst): shutil.copy(src if os.path.isabs(src) else os.path.join(KIT, src), dst)
    return "assets/img/" + b
ICONS = {
 "check": '<path d="M5 12l5 5 9-10" />',
 "chat": '<path d="M4 5h16v11H9l-5 4z" />',
 "warn": '<path d="M12 3l10 18H2z" /><path d="M12 10v5M12 18v.5" />',
 "money": '<rect x="2" y="6" width="20" height="12" rx="2" /><circle cx="12" cy="12" r="3" />',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2" /><path d="M3 10h18M8 3v4M16 3v4" />',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z" /><path d="M8.5 12l2.5 2.5 4.5-5" />',
 "doc": '<path d="M6 3h9l4 4v14H6z" /><path d="M14 3v5h5M9 13h7M9 17h7" />',
 "bank": '<path d="M3 21h18M4 18h16M6 18v-7M10 18v-7M14 18v-7M18 18v-7M3 9l9-5 9 5z" />',
 "car": '<path d="M3 15l2-6h14l2 6v4H3z" /><circle cx="7.5" cy="17" r="1.6" /><circle cx="16.5" cy="17" r="1.6" />',
 "wrench": '<path d="M14 6a4 4 0 0 0 5 5l-9 9-3-3 9-9a4 4 0 0 0-2-2z" />',
 "tyre": '<circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="4" /><path d="M12 3v5M12 16v5M3 12h5M16 12h5" />',
 "drop": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z" />',
 "lamp": '<path d="M4 8c6-3 10-3 10 4s-4 7-10 4z" /><path d="M16 8h5M16 12h5M16 16h5" />',
 "triangle": '<path d="M12 3l10 18H2z" /><path d="M12 9l5 9H7z" />',
 "torch": '<path d="M7 3h10l-2 6v12H9V9z" /><path d="M7 3l-1-1M17 3l1-1" />',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z" />',
 "plus": '<rect x="3" y="6" width="18" height="14" rx="2" /><path d="M12 9v8M8 13h8M9 6V4h6v2" />',
 "search": '<circle cx="11" cy="11" r="6" /><path d="M20 20l-4.5-4.5" />',
}
def icon(n, cls="icon-box"): return f'<div class="{cls}"><svg viewBox="0 0 24 24">{ICONS[n]}</svg></div>'

class Scene:
    def __init__(self, sid, s0, s1): self.id, self.s0, self.s1, self.tw, self.sfx = sid, s0, s1, [], []
    def L(self, i): return round(max(0.02, T(i) - self.s0 - 0.05), 3)  # local time just before the word
    def add(self, js): self.tw.append(js)
    def fx(self, name, t, vol, **kw): self.sfx.append((name, round(self.s0 + t, 3), vol, kw))

CSS_COMMON = """
.r-text{color:#ff5a6e}.gr-text{color:#5fd38a}
.sc-head{position:absolute;left:110px;top:318px;width:860px;}
.sc-head.center{left:0;width:1080px;text-align:center}
.sc-title{margin-top:10px;font-size:68px;font-weight:900;line-height:1.02;letter-spacing:-0.015em}
.numbox{width:110px;height:110px;border-radius:26px;background:linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%);box-shadow:0 0 0 1px rgba(255,240,200,.5) inset,0 14px 40px rgba(212,168,86,.35);display:flex;align-items:center;justify-content:center;font-size:54px;font-weight:900;color:#1b1407;flex:0 0 auto}
.stamp{position:absolute;padding:10px 26px;border:6px solid #ff5a6e;color:#ff5a6e;font-size:58px;font-weight:900;letter-spacing:.06em;border-radius:14px;transform:rotate(-10deg);background:rgba(20,8,10,.55)}
.badge{position:absolute;padding:14px 30px;border-radius:18px;background:linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%);color:#1b1407;font-size:46px;font-weight:900;letter-spacing:.02em;box-shadow:0 14px 40px rgba(212,168,86,.45);transform:rotate(-6deg);white-space:nowrap}
.photo-card{position:absolute;overflow:hidden;border-radius:28px;border:2px solid rgba(212,168,86,.6);box-shadow:0 0 0 1px rgba(212,168,86,.15),0 26px 60px rgba(0,0,0,.5);background:#111}
.photo-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.studio img.fit{position:absolute;left:6%;top:8%;width:88%;height:80%;object-fit:contain;z-index:1}
.lbl{font-size:22px;font-weight:800;letter-spacing:.24em;color:#d4a856;text-transform:uppercase}
"""

def head(sc, o, center=False):
    k = f'<div class="kicker">{mk(o.get("kicker",""))}</div>' if o.get("kicker") else ""
    cls = "sc-head center" if center else "sc-head"
    sc.add(f'tl.fromTo("#{sc.id}-hd > *",{{opacity:0,y:26}},{{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.08}},.02);')
    return f'<div class="{cls}" id="{sc.id}-hd">{k}<div class="sc-title">{mk(o["title"])}</div></div>'

def vis_block(sc, v, x, y, w, h, key):
    """v = {"img": path, "kind": "studio"|"photo"} or {"icon": name}"""
    if not v: return ""
    if "icon" in v:
        return (f'<div class="card card-gold" id="{key}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:center">'
                f'<div class="icon-box" style="width:{min(w,h)*0.5:.0f}px;height:{min(w,h)*0.5:.0f}px;border-radius:40px"><svg viewBox="0 0 24 24" style="width:60%;height:60%">{ICONS[v["icon"]]}</svg></div></div>')
    src = img(v["img"])
    if v.get("kind", "photo") == "studio":
        return f'<div class="studio" id="{key}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img class="fit" src="{src}" alt="" /></div>'
    pos = v.get("pos", "50% 50%")
    return f'<div class="photo-card" id="{key}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{src}" alt="" style="object-position:{pos}" /></div>'

def pop_extras(sc, o, base_y):
    out = ""
    for j, b in enumerate(o.get("badges", [])):  # {"text","at","x","y","kind":"badge"|"stamp"}
        cls = b.get("kind", "badge"); bid = f"{sc.id}-b{j}"
        rot = b.get("rot", -10 if cls == "stamp" else -6)
        if b.get("center"):
            out += (f'<div style="position:absolute;left:0;top:{b.get("y",base_y)}px;width:1080px;display:flex;justify-content:center">'
                    f'<div class="{cls}" id="{bid}" style="position:relative;transform:rotate({rot}deg)">{mk(b["text"])}</div></div>')
        else:
            out += f'<div class="{cls}" id="{bid}" style="left:{b.get("x",600)}px;top:{b.get("y",base_y)}px;transform:rotate({rot}deg)">{mk(b["text"])}</div>'
        t = sc.L(b["at"])
        sc.add(f'tl.fromTo("#{bid}",{{opacity:0,scale:2.2,rotation:{rot}}},{{opacity:1,scale:1,rotation:{rot},duration:.28,ease:"back.out(1.8)"}},{t});')
        sc.fx("impact-bass-1" if cls == "stamp" else "pop", t, .32 if cls == "stamp" else .4)
        if cls == "badge": sc.fx("sparkle", t, .15)
    return out

# ---------- scene builders ----------
def s_hook(sc, o):
    chip = f'<div class="chip" style="font-size:24px;padding:10px 22px">{mk(o["chip"])}</div>' if o.get("chip") else ""
    hh = f'<div class="sc-head center" id="{sc.id}-hd" style="top:{o.get("ty",300)}px">{chip}<div style="margin-top:22px;font-size:{o.get("size",92)}px;font-weight:900;line-height:1.02;letter-spacing:-0.02em">{mk(o["title"])}</div></div>'
    sc.add(f'tl.fromTo("#{sc.id}-hd > *",{{opacity:0,y:30,scale:1.08}},{{opacity:1,y:0,scale:1,duration:.35,ease:"power3.out",stagger:.1}},0);')
    vy = o.get("vy", 700); vh = o.get("vh", 430)
    body = hh
    if not (o.get("visuals") or o.get("visual")):
        sc.add(f'tl.fromTo("#{sc.id}-hd",{{scale:1}},{{scale:1.05,duration:{max(1.0, sc.s1-sc.s0-.8):.2f},ease:"sine.inOut",immediateRender:false}},.45);')
    vs = o.get("visuals") or ([o["visual"]] if o.get("visual") else [])
    n = len(vs); gap = 30; w = (860 - gap * (n - 1)) // max(n, 1)
    for j, v in enumerate(vs):
        key = f"{sc.id}-v{j}"
        body += vis_block(sc, v, 110 + j * (w + gap), vy, w, vh, key)
        frm = "x:-80" if (n == 2 and j == 0) else ("x:80" if n == 2 else "y:60")
        sc.add(f'tl.fromTo("#{key}",{{opacity:0,{frm},scale:.94}},{{opacity:1,x:0,y:0,scale:1,duration:.45,ease:"power3.out"}},{.15+j*.1});')
        sc.add(f'tl.fromTo("#{key}",{{scale:1}},{{scale:1.04,duration:{max(1.0, sc.s1-sc.s0-.6):.2f},ease:"sine.inOut",immediateRender:false}},.6);')
    if n == 2 and o.get("vs", True):
        body += f'<div id="{sc.id}-vs" style="position:absolute;left:480px;top:{vy+vh/2-60}px;width:120px;height:120px;border-radius:60px;background:linear-gradient(180deg,#f7e2ad,#b9883d);display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;color:#1b1407;box-shadow:0 0 40px rgba(212,168,86,.6);z-index:3">VS</div>'
        sc.add(f'tl.fromTo("#{sc.id}-vs",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}},.5);')
    body += pop_extras(sc, o, vy - 40)
    sc.fx("impact-bass-2", 0, .42); sc.fx("whoosh", .04, .36); sc.fx("pop", .5, .3)
    return body

def s_steps(sc, o):
    """progress boxes 1..N + big photo card that swaps per step + caption strip"""
    items = o["items"]; N = len(items)
    body = head(sc, o)
    bw = min(110, (860 - 14 * (N - 1)) // N)
    row = f'<div id="{sc.id}-row" style="position:absolute;left:110px;top:{o.get("rowy",500)}px;width:860px;display:flex;gap:14px">'
    for j in range(N):
        row += f'<div class="numbox" id="{sc.id}-n{j}" style="width:{bw}px;height:{bw}px;font-size:{bw*0.48:.0f}px;background:linear-gradient(180deg,#1d1d22,#141417);color:#f3dca4;border:2px solid rgba(212,168,86,.45);box-shadow:none">{items[j].get("n", j+1)}</div>'
    body += row + "</div>"
    sc.add(f'tl.fromTo("#{sc.id}-row .numbox",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25,ease:"back.out(2)",stagger:.06}},.2);')
    cy = o.get("rowy", 500) + bw + 30; ch = o.get("ch", 1180 - cy)
    for j, it in enumerate(items):
        cid = f"{sc.id}-c{j}"; t = sc.L(it["at"]); t_end = sc.L(items[j+1]["at"]) if j + 1 < N else None
        v = it.get("visual"); src = img(v["img"]) if v and "img" in v else ""
        kind = (v or {}).get("kind", "photo")
        if src and kind == "studio":
            inner = f'<div class="studio" style="position:absolute;inset:0;border:none;border-radius:0"><img class="fit" src="{src}" alt="" style="top:4%;height:66%" /></div>'
        elif src:
            inner = f'<img src="{src}" alt="" style="object-position:{v.get("pos","50% 50%")}" />'
        else:
            inner = f'<div style="position:absolute;left:0;top:0;width:100%;height:72%;display:flex;align-items:center;justify-content:center;background:radial-gradient(500px 300px at 50% 50%,rgba(212,168,86,.14),rgba(0,0,0,0))"><div class="icon-box" style="width:220px;height:220px;border-radius:50px"><svg viewBox="0 0 24 24" style="width:58%;height:58%">{ICONS[(v or {}).get("icon","check")]}</svg></div></div>'
        strip = (f'<div style="position:absolute;left:0;right:0;bottom:0;padding:26px 34px 28px;background:linear-gradient(180deg,rgba(10,10,12,0) 0%,rgba(10,10,12,.92) 38%);display:flex;align-items:flex-end;gap:22px;z-index:2">'
                 f'<div class="numbox" style="width:92px;height:92px;font-size:46px">{it.get("n", j+1)}</div><div><div class="lbl">{mk(it.get("label",""))}</div>'
                 f'<div style="margin-top:6px;font-size:50px;font-weight:900;line-height:1.05">{mk(it["text"])}</div></div></div>')
        body += f'<div class="photo-card" id="{cid}" style="left:110px;top:{cy}px;width:860px;height:{ch}px;opacity:0">{inner}{strip}</div>'
        sc.add(f'tl.fromTo("#{cid}",{{opacity:0,x:90,scale:.96}},{{opacity:1,x:0,scale:1,duration:.32,ease:"power3.out"}},{t});')
        sc.add(f'tl.fromTo("#{sc.id}-n{j}",{{background:"linear-gradient(180deg,#1d1d22,#141417)",color:"#f3dca4",scale:1}},{{background:"linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%)",color:"#1b1407",scale:1.12,duration:.22,ease:"back.out(2)",immediateRender:false}},{t});')
        sc.add(f'tl.to("#{sc.id}-n{j}",{{scale:1,duration:.2}},{t+.3});')
        if t_end is not None:
            sc.add(f'tl.to("#{cid}",{{opacity:0,x:-90,duration:.24,ease:"power2.in"}},{t_end-.02});')
        sc.fx("whoosh-short", t - .05, .22); sc.fx("pop", t + .02, .34)
    body += pop_extras(sc, o, cy + 40)
    sc.fx("click-soft", .05, .6)
    return body

def s_list(sc, o):
    """stacked cards (reference 'Buat macam ni'): number box + label + text, optional thumb"""
    items = o["items"]; N = len(items)
    body = head(sc, o)
    y0 = o.get("y0", 480); rh = o.get("rh", min(150, (1190 - y0 - 18 * (N - 1)) // N))
    for j, it in enumerate(items):
        rid = f"{sc.id}-r{j}"; t = sc.L(it["at"])
        thumb = ""
        if it.get("img"):
            thumb = f'<div class="studio" style="position:absolute;right:12px;top:10px;width:{int(rh*1.5)}px;height:{rh-20}px;border-radius:18px"><img class="fit" src="{img(it["img"])}" alt="" /></div>'
        nb = it.get("n", j + 1)
        nbox = (f'<div class="numbox" style="width:{rh-36}px;height:{rh-36}px;font-size:{(rh-36)*0.5:.0f}px;border-radius:20px">{nb}</div>' if nb != "" else icon(it.get("icon", "check")))
        col = it.get("color")
        cls = "card card-gold" if not col else "card"
        sty = f"border-color:{col};" if col else ""
        body += (f'<div class="{cls}" id="{rid}" style="position:absolute;left:110px;top:{y0+j*(rh+18)}px;width:860px;height:{rh}px;display:flex;align-items:center;gap:24px;padding:0 26px;{sty}">{nbox}'
                 f'<div style="max-width:{560 if thumb else 700}px"><div class="lbl" style="font-size:20px">{mk(it.get("label",""))}</div><div style="margin-top:4px;font-size:{it.get("size",44)}px;font-weight:900;line-height:1.05">{mk(it["text"])}</div></div>{thumb}</div>')
        sc.add(f'tl.fromTo("#{rid}",{{opacity:0,x:70}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{t});')
        sc.fx("pop", t + .02, .34)
    body += pop_extras(sc, o, y0)
    sc.fx("whoosh-short", 0, .24)
    return body

def s_compare(sc, o):
    """two columns: image card + name, then value rows appearing at cues; optional winner"""
    A, B = o["a"], o["b"]
    body = head(sc, o, center=o.get("center", False))
    y0 = o.get("y0", 480)
    for side, c, x in (("a", A, 110), ("b", B, 560)):
        cid = f"{sc.id}-{side}"
        body += f'<div class="card" id="{cid}" style="position:absolute;left:{x}px;top:{y0}px;width:410px;height:{o.get("h",700)}px">'
        if c.get("img"):
            body += f'<div class="studio" style="position:absolute;left:16px;top:16px;width:378px;height:220px;border-radius:20px"><img class="fit" src="{img(c["img"])}" alt="" /></div>'
        elif c.get("icon"):
            body += f'<div style="position:absolute;left:16px;top:16px;width:378px;height:220px;display:flex;align-items:center;justify-content:center"><div style="transform:scale(2.3)">{icon(c["icon"])}</div></div>'
        body += f'<div style="position:absolute;left:0;top:252px;width:410px;text-align:center"><div class="lbl">{mk(c.get("label",""))}</div><div style="margin-top:6px;font-size:{c.get("nsize",44)}px;font-weight:900">{mk(c["name"])}</div></div>'
        for j, r in enumerate(c.get("rows", [])):
            rid = f"{cid}-r{j}"
            body += (f'<div id="{rid}" style="position:absolute;left:0;top:{370+j*o.get("rstep",112)}px;width:410px;text-align:center">'
                     f'<div style="font-size:{r.get("size",64)}px;font-weight:900;line-height:1" class="{r.get("cls","g-text")}">{mk(r["v"])}</div>'
                     f'<div style="margin-top:6px;font-size:24px;font-weight:700;color:#9a9aa3">{mk(r.get("s",""))}</div></div>')
            t = sc.L(r["at"])
            sc.add(f'tl.fromTo("#{rid}",{{opacity:0,y:24,scale:.8}},{{opacity:1,y:0,scale:1,duration:.28,ease:"back.out(2)"}},{t});')
            sc.fx("pop", t + .02, .36)
        body += "</div>"
        sc.add(f'tl.fromTo("#{cid}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.38,ease:"power3.out"}},{.12 if side=="a" else .22});')
    if o.get("win"):
        w = o["win"]; side = w["side"]; t = sc.L(w["at"]); x = 110 if side == "a" else 560; lose = "b" if side == "a" else "a"
        body += f'<div class="badge" id="{sc.id}-win" style="left:{x+90}px;top:{y0-34}px">{mk(w.get("text","MENANG!"))}</div>'
        sc.add(f'tl.to("#{sc.id}-{side}",{{borderColor:"rgba(212,168,86,.9)",boxShadow:"0 0 50px rgba(212,168,86,.35)",duration:.3}},{t});')
        sc.add(f'tl.to("#{sc.id}-{lose}",{{opacity:.45,duration:.3}},{t});')
        sc.add(f'tl.fromTo("#{sc.id}-win",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.28,ease:"back.out(1.8)"}},{t});')
        sc.fx("impact-bass-1", t, .3); sc.fx("sparkle", t + .02, .15)
    body += pop_extras(sc, o, y0)
    sc.fx("whoosh-short", 0, .24); sc.fx("pop", .14, .3)
    return body

def s_table(sc, o):
    """2-model cost table: header cars, rows label|A|B appear at cues; last rows highlighted"""
    A, B = o["a"], o["b"]
    body = head(sc, o)
    y0 = o.get("y0", 470)
    for side, c, x in (("a", A, 430), ("b", B, 710)):
        body += (f'<div id="{sc.id}-h{side}" style="position:absolute;left:{x}px;top:{y0}px;width:260px">'
                 f'<div class="studio" style="width:260px;height:150px;border-radius:18px"><img class="fit" src="{img(c["img"])}" alt="" /></div>'
                 f'<div style="margin-top:8px;text-align:center;font-size:30px;font-weight:900">{mk(c["name"])}</div></div>')
        sc.add(f'tl.fromTo("#{sc.id}-h{side}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{.1 if side=="a" else .2});')
    ry = y0 + 220; rh = o.get("rh", 74)
    for j, r in enumerate(o["rows"]):
        rid = f"{sc.id}-r{j}"; t = sc.L(r["at"]); hl = r.get("hl")
        bg = {"red": "rgba(255,90,110,.16)", "gold": "rgba(212,168,86,.18)"}.get(hl, "rgba(255,255,255,.035)")
        bd = {"red": "#ff5a6e", "gold": "#d4a856"}.get(hl, "rgba(255,255,255,.08)")
        vc = {"red": "color:#ff7b8b", "gold": ""}.get(hl, "color:#fff")
        vcl = "g-text" if hl == "gold" else ""
        fs = 40 if hl else 34
        body += (f'<div id="{rid}" style="position:absolute;left:110px;top:{ry+j*(rh+10)}px;width:860px;height:{rh}px;border-radius:16px;background:{bg};border:1.5px solid {bd};display:flex;align-items:center">'
                 f'<div style="width:320px;padding-left:22px;font-size:24px;font-weight:800;letter-spacing:.04em;color:#cfcfd6;text-transform:uppercase">{mk(r["l"])}</div>'
                 f'<div class="{vcl}" style="width:280px;text-align:center;font-size:{fs}px;font-weight:900;{vc}">{mk(r["a"])}</div>'
                 f'<div class="{vcl}" style="width:260px;text-align:center;font-size:{fs}px;font-weight:900;{vc}">{mk(r["b"])}</div></div>')
        sc.add(f'tl.fromTo("#{rid}",{{opacity:0,x:-50}},{{opacity:1,x:0,duration:.26,ease:"power3.out"}},{t});')
        sc.fx("pop" if not hl else "ping", t + .02, .34 if not hl else .24)
    body += pop_extras(sc, o, ry)
    sc.fx("whoosh-short", 0, .24)
    return body

def s_big(sc, o):
    """kicker+title, optional visual card, big value lines appearing at cues"""
    body = head(sc, o, center=True)
    y = o.get("y0", 500)
    if o.get("visual"):
        vh = o.get("vh", 380)
        body += vis_block(sc, o["visual"], 110, y, 860, vh, f"{sc.id}-v")
        sc.add(f'tl.fromTo("#{sc.id}-v",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},.15);')
        y += vh + 30
    for j, ln in enumerate(o.get("lines", [])):
        lid = f"{sc.id}-l{j}"; t = sc.L(ln["at"]) if "at" in ln else .3 + j * .15
        cls = ln.get("cls", "g-text")
        body += f'<div id="{lid}" style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-size:{ln.get("size",96)}px;font-weight:900;line-height:1.02"><span class="{cls}">{mk(ln["t"])}</span></div>'
        y += int(ln.get("size", 96) * 1.15) + ln.get("gap", 14)
        sc.add(f'tl.fromTo("#{lid}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(1.8)"}},{t});')
        sc.fx(ln.get("sfx", "pop"), t, .36)
    body += pop_extras(sc, o, 600)
    sc.fx("whoosh-short", 0, .24)
    return body

def s_cta_bio(sc, o):
    k = mk(o.get("kicker", "Nak tahu layak kereta apa?")); models = mk(o.get("models", "Axia / Bezza / Saga"))
    perks = o.get("perks", [("KOS", "PERCUMA"), ("MASA", "1 MINIT"), ("DAPAT", "ANGGARAN")])
    pk = "".join(f'<div class="card card-gold ct-pk" id="{sc.id}-p{j}"><div class="check"><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10" /></svg></div><div><div class="t1">{a}</div><div class="t2">{b}</div></div></div>' for j, (a, b) in enumerate(perks))
    body = f'''<div id="{sc.id}-hd" class="sc-head center"><div class="kicker">{k}</div><div style="margin-top:12px;font-size:92px;font-weight:900;line-height:1.02;letter-spacing:-0.02em">KLIK LINK<br /><span class="g-text" id="{sc.id}-gl">KAT BIO</span></div></div>
<div id="{sc.id}-ph" class="ct-phone"><div class="ct-notch"></div><div class="ct-form"><div class="ct-ft">SALAM AUTOMOBILE</div><div class="ct-fh">{mk(o.get("form","Semak kelayakan"))}</div>
<div class="ct-f"><div class="l">GAJI BULANAN</div><div class="v">RM ____</div></div><div class="ct-f"><div class="l">MODEL IDAMAN</div><div class="v">{models}</div></div><div class="ct-f"><div class="l">NO. WHATSAPP</div><div class="v">01_-_______</div></div><div class="ct-send" id="{sc.id}-send">HANTAR</div></div></div>
<div class="ct-perks">{pk}</div>'''
    tl = sc.L(o["at_link"]) if "at_link" in o else .6
    sc.add(f'tl.fromTo("#{sc.id}-hd > *",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.1}},.03);')
    sc.add(f'tl.fromTo("#{sc.id}-ph",{{opacity:0,y:80,rotation:-4}},{{opacity:1,y:0,rotation:0,duration:.5,ease:"power3.out"}},.25);')
    sc.add(f'tl.fromTo("#{sc.id}-ph .ct-f",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.25,ease:"power3.out",stagger:.1}},.55);')
    sc.add(f'tl.fromTo("#{sc.id}-send",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},.9);')
    sc.add(f'tl.fromTo("#{sc.id}-gl",{{scale:1}},{{scale:1.1,duration:.14,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{tl});')
    sc.add(f'tl.fromTo("#{sc.id}-send",{{scale:1}},{{scale:1.06,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut",immediateRender:false}},{tl+.3});')
    sc.add(f'tl.fromTo(".ct-pk",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.3,ease:"power3.out",stagger:.2}},{tl+.2});')
    sc.fx("whoosh", 0, .36); sc.fx("click-soft", .05, .6); sc.fx("ping", tl, .22)
    for j in range(3): sc.fx("pop", tl + .2 + j * .2, .3)
    return body

def s_cta_komen(sc, o):
    kw = H.escape(o["keyword"])
    body = f'''<div id="{sc.id}-hd" class="sc-head center"><div class="kicker">{mk(o.get("kicker","Nak senarai penuh?"))}</div><div style="margin-top:12px;font-size:92px;font-weight:900;line-height:1.02">KOMEN</div></div>
<div id="{sc.id}-kw" style="position:absolute;left:0;top:540px;width:1080px;display:flex;justify-content:center"><div style="padding:22px 54px;border-radius:30px;background:linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%);color:#1b1407;font-size:{o.get("ksize",96)}px;font-weight:900;letter-spacing:.04em;box-shadow:0 0 60px rgba(212,168,86,.45)">{kw}</div></div>
<div class="card card-gold" id="{sc.id}-bub" style="position:absolute;left:150px;top:{760}px;width:780px;padding:34px 40px;display:flex;gap:26px;align-items:center">{icon("chat")}<div><div class="lbl">AKU REPLY</div><div style="margin-top:6px;font-size:42px;font-weight:900;line-height:1.1">{mk(o["perk"])}</div></div></div>
<svg id="{sc.id}-ar" viewBox="0 0 200 120" style="position:absolute;left:760px;top:990px;width:220px;height:130px"><path d="M10 20 C 90 20, 150 40, 170 100" fill="none" stroke="#d4a856" stroke-width="7" stroke-linecap="round"/><path d="M146 86 L172 108 L186 76" fill="none" stroke="#d4a856" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div id="{sc.id}-small" style="position:absolute;left:0;top:1150px;width:1080px;text-align:center;font-size:26px;font-weight:700;color:#9a9aa3;letter-spacing:.06em">{mk(o.get("small",""))}</div>'''
    t = sc.L(o["at_kw"]) if "at_kw" in o else .2
    sc.add(f'tl.fromTo("#{sc.id}-hd > *",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.1}},.03);')
    sc.add(f'tl.fromTo("#{sc.id}-kw",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.32,ease:"back.out(1.8)"}},{t});')
    sc.add(f'tl.fromTo("#{sc.id}-kw > div",{{scale:1}},{{scale:1.06,duration:.35,yoyo:true,repeat:5,ease:"sine.inOut",immediateRender:false}},{t+.5});')
    sc.add(f'tl.fromTo("#{sc.id}-bub",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{t+.5});')
    sc.add(f'tl.fromTo("#{sc.id}-ar",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{t+.9});')
    sc.add(f'tl.fromTo("#{sc.id}-small",{{opacity:0}},{{opacity:1,duration:.3}},{t+1.1});')
    sc.fx("whoosh", 0, .36); sc.fx("impact-bass-1", t, .3); sc.fx("pop", t + .5, .34); sc.fx("sparkle", t + .05, .15)
    return body

AR_CSS = """
.ar{font-family:'Amiri',serif;direction:rtl;unicode-bidi:isolate}
.dw{display:inline-block;margin:0 .14em;color:rgba(255,255,255,.28)}
.doa-card{position:absolute;left:90px;width:900px;padding:46px 40px 40px;border-radius:34px;background:linear-gradient(180deg,rgba(30,28,24,.92),rgba(16,16,19,.94));border:2px solid rgba(212,168,86,.55);box-shadow:0 0 0 1px rgba(212,168,86,.12),0 30px 80px rgba(0,0,0,.55),0 0 90px rgba(212,168,86,.12)}
.doa-ln{text-align:center}.doa-ln+.doa-ln{margin-top:34px}
.doa-ar{font-size:76px;font-weight:700;line-height:1.5}
.doa-rm{margin-top:12px;font-size:30px;font-weight:600;font-style:italic;letter-spacing:.01em;color:#b89a62}
.mn-wrap{position:absolute;left:110px;width:860px;display:flex;flex-direction:column;gap:22px}.mn-card{position:relative;width:860px;padding:24px 34px 26px;border-radius:28px}
.mn-ar{font-size:40px;font-weight:700;line-height:1.45;color:#e8c77f;text-align:right}
.mn-ms{margin-top:4px;font-size:42px;font-weight:900;line-height:1.1}
"""
def s_doa(sc, o):
    """Arabic doa: lines of Arabic words light up gold as they are recited; rumi under each line"""
    chip = f'<div class="chip" style="font-size:24px;padding:10px 24px">{mk(o.get("chip","DOA NAIK KENDERAAN"))}</div>'
    body = (f'<div class="sc-head center" id="{sc.id}-hd" style="top:{o.get("hy",330)}px">{chip}'
            f'<div style="margin-top:16px;font-size:30px;font-weight:700;letter-spacing:.14em;color:#8f8f98">{mk(o.get("src",""))}</div></div>')
    sc.add(f'tl.fromTo("#{sc.id}-hd > *",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.35,ease:"power3.out",stagger:.1}},.02);')
    lines = ""; k = 0
    for li, ln in enumerate(o["lines"]):
        ws = ""
        for w in ln["ar"].split():
            wid = f"{sc.id}-w{k}"; ws += f'<span class="dw" id="{wid}">{H.escape(w)}</span>'
            i = o["w0"] + k; t0 = round(max(0.02, T(i) - sc.s0 - 0.04), 3); d = max(0.12, W[i]["end"] - W[i]["start"])
            sc.add(f'tl.fromTo("#{wid}",{{color:"rgba(255,255,255,.28)",textShadow:"0 0 0 rgba(0,0,0,0)"}},{{color:"#f3dca4",textShadow:"0 0 26px rgba(212,168,86,.55)",duration:{min(.25,d):.2f},ease:"power2.out",immediateRender:false}},{t0});')
            sc.add(f'tl.fromTo("#{wid}",{{y:0}},{{y:-8,duration:{d/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},{t0});')
            k += 1
        lid = f"{sc.id}-ln{li}"
        lines += f'<div class="doa-ln" id="{lid}"><div class="doa-ar ar">{ws}</div><div class="doa-rm">{mk(ln["rm"])}</div></div>'
        t_line = round(max(0.02, T(o["w0"] + ln["first"]) - sc.s0 - 0.04), 3)
        sc.add(f'tl.fromTo("#{lid} .doa-rm",{{color:"#6f6450"}},{{color:"#e3c27f",duration:.3,immediateRender:false}},{t_line});')
    body += f'<div class="doa-card" id="{sc.id}-card" style="top:{o.get("cy",500)}px">{lines}</div>'
    sc.add(f'tl.fromTo("#{sc.id}-card",{{opacity:0,y:60,scale:.95}},{{opacity:1,y:0,scale:1,duration:.5,ease:"power3.out"}},.1);')
    sc.add(f'tl.fromTo("#{sc.id}-card",{{boxShadow:"0 0 0 1px rgba(212,168,86,.12),0 30px 80px rgba(0,0,0,.55),0 0 60px rgba(212,168,86,.10)"}},{{boxShadow:"0 0 0 1px rgba(212,168,86,.30),0 30px 80px rgba(0,0,0,.55),0 0 140px rgba(212,168,86,.30)",duration:{max(1.0,(sc.s1-sc.s0)/2-.3):.2f},yoyo:true,repeat:1,ease:"sine.inOut",immediateRender:false}},.6);')
    # no SFX over the recitation (and gen leaves music to the spec: see BGM_MUTE)
    return body

def s_meaning(sc, o):
    """MAKSUDNYA: stacked cards, Arabic fragment (gold, rtl) over its Malay meaning, each on its cue"""
    body = head(sc, o, center=True)
    N = len(o["items"]); body += f'<div class="mn-wrap" style="top:{o.get("y0", 500)}px">'
    for j, it in enumerate(o["items"]):
        cid = f"{sc.id}-m{j}"; t = sc.L(it["at"])
        body += (f'<div class="card mn-card" id="{cid}">'
                 f'<div class="mn-ar ar">{H.escape(it["ar"])}</div><div class="mn-ms">{mk(it["ms"])}</div></div>')
        sc.add(f'tl.fromTo("#{cid}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.34,ease:"power3.out"}},{t});')
        sc.add(f'tl.fromTo("#{cid}",{{borderColor:"rgba(255,255,255,.09)"}},{{borderColor:"rgba(212,168,86,.85)",duration:.25,immediateRender:false}},{t});')
        if j + 1 < N:
            tn = sc.L(o["items"][j + 1]["at"])
            sc.add(f'tl.to("#{cid}",{{borderColor:"rgba(255,255,255,.09)",opacity:.55,duration:.3}},{tn});')
        sc.fx("whoosh-short", t - .04, .2); sc.fx("pop", t + .02, .3)
    body += "</div>" + pop_extras(sc, o, 600)
    return body

def s_bless(sc, o):
    """closing wish: kicker + big lines revealed on their cue words, floating cut-out image below (no card)"""
    y = o.get("y0", 330)
    body = f'<div id="{sc.id}-k" style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center"><span class="kicker">{mk(o.get("kicker",""))}</span></div>'
    sc.add(f'tl.fromTo("#{sc.id}-k",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},.03);')
    y += 64
    for j, ln in enumerate(o["lines"]):
        lid = f"{sc.id}-l{j}"; t = sc.L(ln["at"]); sz = ln.get("size", 72)
        body += f'<div id="{lid}" style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-size:{sz}px;font-weight:900;line-height:1.05;letter-spacing:-.01em"><span class="{ln.get("cls","")}">{mk(ln["t"])}</span></div>'
        sc.add(f'tl.fromTo("#{lid}",{{opacity:0,y:30,scale:1.12}},{{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(1.6)"}},{t});')
        sc.fx(ln.get("sfx", "pop"), t, .3)
        y += int(sz * 1.08) + ln.get("gap", 10)
    if o.get("img"):
        vy = o.get("vy", y + 40); vh = o.get("vh", 1360 - vy)
        body += (f'<div id="{sc.id}-v" style="position:absolute;left:0;top:{vy}px;width:1080px;height:{vh}px;-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 100%);mask-image:linear-gradient(180deg,#000 72%,transparent 100%)">'
                 f'<div style="position:absolute;left:50%;top:40%;width:620px;height:620px;margin:-310px 0 0 -310px;border-radius:50%;background:radial-gradient(circle,rgba(212,168,86,.30),rgba(212,168,86,0) 65%)"></div>'
                 f'<img src="{img(o["img"])}" alt="" style="position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;object-position:50% 0%" /></div>')
        sc.add(f'tl.fromTo("#{sc.id}-v",{{opacity:0,y:80}},{{opacity:1,y:0,duration:.6,ease:"power3.out"}},.1);')
        sc.add(f'tl.fromTo("#{sc.id}-v",{{y:0}},{{y:-24,duration:{max(1.0, sc.s1-sc.s0-.8):.2f},ease:"sine.inOut",immediateRender:false}},.7);')
    sc.fx("whoosh-short", 0, .24)
    if o.get("sparkle_at") is not None: sc.fx("sparkle", sc.L(o["sparkle_at"]), .22)
    return body

BUILD = {"hook": s_hook, "steps": s_steps, "list": s_list, "compare": s_compare, "table": s_table, "big": s_big, "cta_bio": s_cta_bio, "cta_komen": s_cta_komen, "doa": s_doa, "meaning": s_meaning, "bless": s_bless}
CTA_CSS = """
.ct-phone{position:absolute;left:130px;top:590px;width:420px;height:600px;border-radius:52px;background:#0d0d10;border:3px solid rgba(212,168,86,.7);box-shadow:0 0 0 8px #1b1b20,0 30px 70px rgba(0,0,0,.6),0 0 50px rgba(212,168,86,.2);overflow:hidden}
.ct-notch{position:absolute;left:150px;top:14px;width:120px;height:26px;border-radius:14px;background:#1b1b20}
.ct-form{position:absolute;left:30px;top:64px;width:360px}.ct-ft{font-size:20px;font-weight:800;letter-spacing:.22em;color:#d4a856}
.ct-fh{margin-top:6px;font-size:38px;font-weight:900;line-height:1.05}
.ct-f{margin-top:18px;height:74px;border-radius:16px;background:#18181c;border:1.5px solid rgba(255,255,255,.12);padding:10px 18px}
.ct-f .l{font-size:17px;font-weight:700;letter-spacing:.12em;color:#8f8f98}.ct-f .v{margin-top:4px;font-size:26px;font-weight:800;color:#fff;white-space:nowrap}
.ct-send{margin-top:22px;height:76px;border-radius:18px;background:linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%);color:#1b1407;font-size:30px;font-weight:900;letter-spacing:.08em;display:flex;align-items:center;justify-content:center}
.ct-perks{position:absolute;left:590px;top:620px;width:380px;display:flex;flex-direction:column;gap:22px}
.ct-pk{height:118px;display:flex;align-items:center;gap:18px;padding:0 20px}.ct-pk .t1{font-size:18px;font-weight:800;letter-spacing:.22em;color:#8f8f98}.ct-pk .t2{margin-top:4px;font-size:34px;font-weight:900;color:#f3dca4}
"""

scenes = []; SFX = []
for i, (o, s0, s1) in enumerate(zip(SC, starts, ends)):
    sid = o.get("id", f"s{i}")
    sc = Scene(sid, s0, s1)
    body = BUILD[o["type"]](sc, o)
    D = round(s1 - s0, 3)
    if o["type"] not in ("cta_bio", "cta_komen"):
        sc.add(f'tl.to("#{sid}-root > *",{{opacity:0,y:-40,duration:.2,ease:"power2.in",stagger:.02}},{max(.3, D-.24):.3f});')
    css = CSS_COMMON + (CTA_CSS if o["type"] == "cta_bio" else "") + (AR_CSS if o["type"] in ("doa", "meaning") else "")
    comp = f'''<template>
  <style>#{sid}-root{{position:absolute;inset:0}}{css}</style>
  <div id="{sid}-root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in sc.tw).strip()}
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
'''
    open(os.path.join(P, "compositions", sid + ".html"), "w").write(comp)
    scenes.append((sid, s0, D)); SFX += sc.sfx

# ---------- overlay: header logo + follow pop + chips + disclaimer + flashes ----------
OV = SP.get("OVERLAY", {})
hdr_start = scenes[1][1] if len(scenes) > 1 else 0
ov_tw = [f'tl.fromTo("#hd-wrap",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:.6,ease:"power3.out"}},{hdr_start+.1:.3f});',
         f'tl.to("#hd-wrap",{{opacity:0,duration:.2}},{CTA_END-.25:.3f});']
ov_html = '''<div id="hd-wrap" style="position:absolute;left:110px;top:228px;display:flex;align-items:center;gap:18px;opacity:0"><img src="assets/logo/mark_ondark.png" style="height:46px;width:auto" alt="" />
<div style="display:flex;flex-direction:column;gap:4px"><div style="font-size:25px;font-weight:800;letter-spacing:.3em;color:#fff">SALAM</div><div style="font-size:13px;font-weight:600;letter-spacing:.42em;color:#d4a856">AUTOMOBILE</div></div></div>'''
if OV.get("part"):
    ov_html += f'<div id="ov-part" class="chip" style="position:absolute;right:110px;top:226px;font-size:22px;padding:8px 20px;opacity:0">{mk(OV["part"])}</div>'
    ov_tw.append(f'tl.fromTo("#ov-part",{{opacity:0}},{{opacity:1,duration:.4}},{hdr_start+.2:.3f});tl.to("#ov-part",{{opacity:0,duration:.2}},{CTA_END-.25:.3f});')
if "follow" in OV:
    f = OV["follow"]; t = T(f["at"]); txt = mk(f.get("text", "Follow untuk tips kereta setiap hari"))
    ov_html += (f'<div id="ov-fol" style="position:absolute;left:0;top:1350px;width:1080px;display:flex;justify-content:center;opacity:0"><div style="display:flex;align-items:center;gap:18px;padding:16px 30px 16px 18px;border-radius:999px;background:rgba(20,20,24,.92);border:2px solid rgba(212,168,86,.7);box-shadow:0 14px 40px rgba(0,0,0,.5)">'
                f'<div style="width:62px;height:62px;border-radius:31px;background:#ff3b5c;display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:900;color:#fff;line-height:1">+</div>'
                f'<div style="font-size:32px;font-weight:800;color:#fff">{txt}</div></div></div>')
    ov_tw.append(f'tl.fromTo("#ov-fol",{{opacity:0,y:40,scale:.8}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2)"}},{t:.3f});tl.to("#ov-fol",{{opacity:0,y:20,duration:.25}},{t+f.get("dur",2.8):.3f});')
    SFX.append(("pop", round(t, 3), .4, {})); SFX.append(("click-soft", round(t + .05, 3), .6, {}))
for j, c in enumerate(OV.get("chips", [])):  # {"t","at","dur"}
    t = T(c["at"])
    ov_html += f'<div id="ov-c{j}" style="position:absolute;left:0;top:{c.get("y",1350)}px;width:1080px;display:flex;justify-content:center;opacity:0"><div class="chip" style="font-size:26px;letter-spacing:.08em;text-transform:none;background:rgba(20,20,24,.92)">{mk(c["t"])}</div></div>'
    ov_tw.append(f'tl.fromTo("#ov-c{j}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},{t:.3f});tl.to("#ov-c{j}",{{opacity:0,duration:.25}},{t+c.get("dur",3.0):.3f});')
    SFX.append(("ping", round(t, 3), .2, {}))
if OV.get("note"):
    n = OV["note"]; t0 = T(n["from"]); t1 = T(n["to"]) if "to" in n else CTA_END - .3
    ov_html += f'<div id="ov-note" style="position:absolute;left:110px;top:{n.get("y",1455)}px;width:860px;text-align:center;font-size:22px;font-weight:600;line-height:1.35;color:#8f8f98;opacity:0">{mk(n["t"])}</div>'
    ov_tw.append(f'tl.fromTo("#ov-note",{{opacity:0}},{{opacity:1,duration:.4}},{t0:.3f});tl.to("#ov-note",{{opacity:0,duration:.2}},{t1:.3f});')
for j, fl in enumerate(OV.get("flash", [])):  # pattern interrupt
    t = T(fl)
    ov_html += f'<div id="ov-fl{j}" style="position:absolute;inset:0;background:radial-gradient(900px 900px at 50% 40%,rgba(255,226,150,.55),rgba(212,168,86,.0) 70%);opacity:0"></div>'
    ov_tw.append(f'tl.fromTo("#ov-fl{j}",{{opacity:0}},{{opacity:1,duration:.08}},{t-.04:.3f});tl.to("#ov-fl{j}",{{opacity:0,duration:.35}},{t+.06:.3f});')
    SFX.append(("riser", round(max(0, t - 0.9), 3), .15, {"dur": .9, "ms": 1.95, "fo": .2})); SFX.append(("impact-bass-1", round(t, 3), .32, {})); SFX.append(("ping", round(t + .02, 3), .22, {}))
open(os.path.join(P, "compositions", "header.html"), "w").write(f'''<template>
  <style>#ov-root{{position:absolute;inset:0;pointer-events:none}}.r-text{{color:#ff5a6e}}</style>
  <div id="ov-root" data-composition-id="header" data-width="1080" data-height="1920">
{ov_html}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in ov_tw).strip()}
      window.__timelines["header"] = tl;
    }})();
  </script>
</template>
''')

# ---------- bg + outro ----------
open(os.path.join(P, "compositions/bg.html"), "w").write(open(os.path.join(BASE, "compositions/bg.html")).read().replace("%%D%%", f"{CTA_END+.5:.2f}"))
topic, sub = SP.get("OUTRO", ("SALAM AUTOMOBILE", "#SalamAutomobile"))
open(os.path.join(P, "compositions/outro.html"), "w").write(open(os.path.join(BASE, "compositions/outro.html")).read().replace("%%TOPIC%%", H.escape(topic)).replace("%%SUB%%", H.escape(sub)))
SFX += [("whoosh-cinematic", CTA_END - .01, .3, {"fo": .4}), ("impact-bass-1", CTA_END + .37, .4, {}), ("pop", CTA_END + .8, .28, {}), ("pop", CTA_END + 1.1, .28, {}), ("sparkle", CTA_END + 2.25, .25, {})]

# ---------- captions ----------
GOLD = {x.lower() for x in SP.get("GOLD", [])}; RED = {x.lower() for x in SP.get("RED", [])}
def key(t): return t.lower().strip(".,?!:;\"'")
NOCAP = [(T(a), T(b)) for a, b in SP.get("NOCAP", [])]
groups = []; cur = []
for i, w in enumerate(W):
    if any(a - .01 <= w["start"] <= b + .01 for a, b in NOCAP):
        if cur: groups.append(cur); cur = []
        continue
    cur.append(w)
    endp = w["text"][-1] in ".?!"; comma = w["text"][-1] in ",:;"
    nxt_gap = W[i + 1]["start"] - w["end"] if i + 1 < len(W) else 9
    if endp or len(cur) >= 4 or (comma and len(cur) >= 2) or nxt_gap > 0.35:
        groups.append(cur); cur = []
if cur: groups.append(cur)
out = []; js = []
for gi, g in enumerate(groups):
    st = max(0.0, g[0]["start"] - 0.08)
    nx = groups[gi + 1][0]["start"] - 0.08 if gi + 1 < len(groups) else CTA_END
    en = min([nx, g[-1]["end"] + 0.9] + [a - .1 for a, b in NOCAP if a > g[-1]["end"]])
    spans = []
    for wi, w in enumerate(g):
        k = key(w["text"]); cls = "cw" + (" kg" if k in GOLD else "") + (" kr" if k in RED else "")
        spans.append(f'<span class="{cls}" id="cp-g{gi}w{wi}">{H.escape(w["text"].rstrip(",;:"))}</span>')
    out.append(f'    <div class="cp-group" id="cp-g{gi}">{"".join(spans)}</div>')
    js.append({"g": gi, "s": round(st, 3), "e": round(en, 3), "w": [round(w["start"], 3) for w in g]})
open(os.path.join(P, "compositions/captions.html"), "w").write(open(os.path.join(BASE, "captions.tpl.html")).read().replace("%%GROUPS%%", "\n".join(out)).replace("%%DATA%%", json.dumps(js)))

# ---------- audio ----------
A = os.path.join(P, "assets/audio")
MUTE = [(T(a) - .1, W[b]["end"] + .25) for a, b in SP.get("BGM_MUTE", [])]
SFX = [x for x in SFX if not any(a - .2 <= x[1] <= b for a, b in MUTE)]
if not os.path.exists(os.path.join(A, "voice.wav")) or not os.path.exists(os.path.join(A, "bgm.wav")) or "--audio" in sys.argv:
    run(f'ffmpeg -nostdin -loglevel error -y -i "{P}/voice.mp3" -ar 48000 -ac 1 "{A}/v_raw.wav"')
    import numpy as np, soundfile as sf
    x, sr = sf.read(f"{A}/v_raw.wav"); parts = []; last = 0
    for at, d in INSERTS:
        c = int(at * sr); parts += [x[last:c], np.zeros(int(d * sr))]; last = c
    parts.append(x[last:]); sf.write(f"{A}/v_pad.wav", np.concatenate(parts), sr)
    run(f'ffmpeg -nostdin -loglevel error -y -i "{A}/v_pad.wav" -af "highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -ac 2 "{A}/voice.wav"')
    for f in ("v_raw.wav", "v_pad.wav"): os.remove(os.path.join(A, f))
    bed = os.path.join(KIT, "bgm", SP.get("BGM", "bed0.wav"))
    run(f'python3 "{KIT}/tools/bgm_loop.py" "{bed}" "{A}/bgm_loop.wav" {TOTAL}')
    run(f'ffmpeg -nostdin -loglevel error -y -i "{A}/bgm_loop.wav" -af "loudnorm=I=-20:TP=-2" -ar 48000 -ac 2 "{A}/bgm_n.wav"')
    run(f'python3 "{KIT}/tools/duck.py" "{A}/bgm_n.wav" "{A}/voice.wav" "{A}/bgm.wav" {SP.get("BGM_DB",-2.5)}')
    for f in ("bgm_loop.wav", "bgm_n.wav"): os.remove(os.path.join(A, f))
    if MUTE:  # silence the music bed (with short fades) over e.g. a Quran/doa recitation
        x, sr = sf.read(f"{A}/bgm.wav"); g = np.ones(len(x))
        for a, b in MUTE:
            i0, i1, i2, i3 = (int(max(0, v) * sr) for v in (a - .45, a, b, b + .6))
            g[i0:i1] = np.minimum(g[i0:i1], np.linspace(1, 0, i1 - i0)); g[i1:i2] = 0; g[i2:i3] = np.minimum(g[i2:i3], np.linspace(0, 1, i3 - i2))
        sf.write(f"{A}/bgm.wav", x * (g[:, None] if x.ndim == 2 else g), sr)
VD = dur(os.path.join(A, "voice.wav"))
sfx_d = {}
def sd(n):
    if n not in sfx_d: sfx_d[n] = dur(os.path.join(P, "assets/sfx", n + ".mp3"))
    return sfx_d[n]
tracks = {}; aud = []
for k, (n, t, v, kw) in enumerate(sorted(SFX, key=lambda x: x[1])):
    if t < 0 or t > TOTAL - .1: continue
    d = min(kw.get("dur", sd(n) - kw.get("ms", 0)), TOTAL - t)
    tr = next(tr for tr in range(12, 40) if tracks.get(tr, -1) <= t)
    tracks[tr] = t + d + 0.01
    extra = (f' data-media-start="{kw["ms"]}"' if "ms" in kw else "") + (f' data-fade-out="{kw["fo"]}"' if "fo" in kw else "")
    aud.append(f'      <audio id="sfx-{k:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-volume="{v}"{extra}></audio>')

# ---------- index.html ----------
def comp(cid, s, d, tr, z, kind="graphics"):
    return (f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"\n        data-start="{s:.3f}" data-duration="{d:.3f}" data-track-index="{tr}" data-track-kind="{kind}"\n'
            f'        data-width="1080" data-height="1920" style="z-index:{z}"></div>')
rows = [comp("bg", 0, CTA_END + .5, 0, 1)]
rows += [comp(sid, s, d, 1, 3) for sid, s, d in scenes]
rows += [comp("outro", CTA_END, OUTRO, 1, 6), comp("header", 0, CTA_END, 2, 4), comp("captions", 0, CTA_END, 3, 5, "captions")]
rows.append(f'      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0.000" data-duration="{min(VD, TOTAL):.3f}" data-track-index="10" data-volume="1"></audio>')
rows.append(f'      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0.000" data-duration="{TOTAL:.3f}" data-track-index="11" data-volume="1" data-timeline-role="music"></audio>')
idx = open(os.path.join(BASE, "head.html")).read() + f'''  <body>
    <div id="root" data-composition-id="main" data-start="0.000" data-duration="{TOTAL:.3f}" data-width="1080" data-height="1920">
{chr(10).join(rows)}
{chr(10).join(aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(os.path.join(P, "index.html"), "w").write(idx)
json.dump({"id": os.path.basename(P), "name": os.path.basename(P), "createdAt": "2026-12-19T00:00:00.000Z"}, open(os.path.join(P, "meta.json"), "w"))
print(f"OK total={TOTAL}s voice_end={VEND:.2f} cta_end={CTA_END} scenes=" + ", ".join(f"{s}@{a:.2f}" for s, a, _ in scenes) + f" sfx={len(aud)} captions={len(groups)}")
