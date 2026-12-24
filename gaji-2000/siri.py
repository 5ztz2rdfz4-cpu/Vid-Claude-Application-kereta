# Siri Gaji RM2,000 (Part 2-4): babak yang dikongsi. Setiap spec.py bagi data D dan nombor perkataan (cue).
# D = dict(a=Side, b=Side) ; Side = dict(car, name, var, otr, dep, ins, srv, sim, loan, jum, baki)
GR, RD = "#5fd38a", "#ff5a6e"
def lab(t, size=34, c="#d8d8de", w=800, ex=""): return f'<div style="font-size:{size}px;font-weight:{w};color:{c};white-space:nowrap;line-height:1.1;{ex}">{t}</div>'
def ring(s, x, y, w, h, at, until=None, c="#f7d98c", r=34, z=9): return s.el("", x, y, w, h, at, "cut", until=until, css=f"border-radius:{r}px;border:7px solid {c};box-shadow:0 0 46px {c}88;box-sizing:border-box", z=z, snd=None)
def pulse(s, sel, at, k=1.1, n=1): s.add(f'tl.fromTo("{sel}",{{scale:1}},{{scale:{k},duration:.16,yoyo:true,repeat:{2*n-1},ease:"sine.inOut",immediateRender:false}},{s.L(at):.3f});')
def vs(s, y, at, x=540, d=150):
    s.el('<div style="width:100%;height:100%;border-radius:50%;background:linear-gradient(180deg,#fbe9b9,#dcb064 55%,#a87430);display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:900;color:#1b1407;box-shadow:0 0 0 8px rgba(16,12,6,.9),0 18px 50px rgba(0,0,0,.6)">VS</div>', x - d / 2, y, d, d, at, "slam", z=8)
def loan(s, D, first, at0, ca, cb, tag, tagat):   # dua panel: kereta + LOAN SEBULAN ; first = kereta yang disebut dulu
    s.stage(y=1150, halo=(540, 760, 1200), speed=1.4); s.txt("LOAN BANK *SEBULAN*", 288, 82, at0, "slam")
    order = (("a", ca), ("b", cb)) if first == "a" else (("b", cb), ("a", ca))
    for k, (w, c) in enumerate(order):
        d = D[w]; y = 420 + k * 380
        s.el("", 70, y, 940, 346, .08 + k * .14, "left" if k == 0 else "right", cls="panel", snd="whoosh-short", z=3)
        s.el(lab(d["name"], 46, "#fff", 900) + lab(d["var"], 28, "#e3c58a", 700, "margin-top:6px"), 560, y + 46, 420, 100, .2 + k * .14, "fade", z=6, snd=None)
        s.car(d["car"], 92, y + 78, 440, .2 + k * .14, "left" if k == 0 else "right", z=5, sweep=.5, snd=False)
        s.odo(d["loan"], y + 160, 148, c, dur_=.6, x=535, w=460, z=7)
    k = [q for q, (w, _) in enumerate(order) if w == tag][0]; y = 420 + k * 380
    ring(s, 70, y, 940, 346, tagat); s.el('<div class="tx box" style="position:relative;font-size:38px"><span class="in">LAGI RENDAH</span></div>', 640, y - 30, 360, 62, tagat, "pop", z=10, snd="ping")
COLA, COLB, CW = 420, 722, 288
def heads(s, D, y=392, at=.05):   # tajuk lajur: kereta + nama atas kad cerah
    for k, (w, x) in enumerate((("a", COLA), ("b", COLB))):
        d = D[w]; s.el("", x, y, CW, 206, at + k * .08, "down", z=3, snd=None, css="border-radius:26px;background:linear-gradient(180deg,#fbf8f0,#e2d8c2);box-shadow:0 14px 34px rgba(0,0,0,.45)")
        s.car(d["car"], x + 34, y + 14, CW - 68, at + .08 + k * .08, "zoom", z=5, snd=False, sweep=.5)
        s.el(lab(d["name"], 27, "#1b1407", 900, "text-align:center") + lab(d["var"], 20, "#6b5a34", 800, "text-align:center;margin-top:3px"), x, y + 148, CW, 52, at + .1 + k * .08, "fade", z=6, snd=None)
def row(s, y, h, t, a, b, ca, cb, at, hi=None, tone=""):   # satu baris jadual: label + dua nilai ; hi = lajur yang lebih tinggi (merah)
    bg = {"": "linear-gradient(180deg,#1c1c21,#141417)", "red": "linear-gradient(180deg,#4a1019,#2b0a10)", "gold": "linear-gradient(180deg,#4b3813,#2a1f0b)"}[tone]; bd = {"": "rgba(212,168,86,.32)", "red": "#ff5a6e", "gold": "#f0cf8a"}[tone]; vs_ = 46 if not tone else 54
    r = s.el(f'<div style="position:absolute;left:28px;top:0;width:330px;height:100%;display:flex;align-items:center"><div style="font-size:{30 if not tone else 33}px;font-weight:800;line-height:1.12;color:{"#e6e6ea" if not tone else "#fff"}">{t}</div></div>', 70, y, 940, h, at, "left", z=4, snd="whoosh-short", css=f"border-radius:22px;background:{bg};border:2px solid {bd};box-sizing:border-box")
    out = []
    for k, (v, c, x) in enumerate(((a, ca, COLA), (b, cb, COLB))):
        col = {"": "#fff", "red": "#ff8c9a", "gold": "#f7e2ad"}[tone]
        if hi is not None and hi == "ab"[k]: col = "#ff6b7d"
        out.append(s.el(f'<div style="height:100%;display:flex;align-items:center;justify-content:center;font-size:{vs_}px;font-weight:900;letter-spacing:-.02em;color:{col}">RM{v}</div>', x, y, CW, h, c, "pop", z=6, snd="pop"))
    if hi is not None: ring(s, (COLA, COLB)["ab".index(hi)] + 14, y + 7, CW - 28, h - 14, (cb if hi == "b" else ca, .02) if not isinstance(cb if hi == "b" else ca, tuple) else (cb if hi == "b" else ca), c="#ff5a6e", r=18, z=7)
    return r, out
def total(s, D, at0, ca, cb, cbaki, win=None):   # JUMLAH KOS SEBULAN besar + baki gaji ; win = (cue, "AXIA JIMAT *RM40*")
    s.stage(y=1170, halo=(540, 760, 1250), tone="", speed=1.6); s.txt("JUMLAH KOS *SEBULAN*", 288, 82, at0, "slam", until=win[0] if win else None)
    if win: s.txt(win[1], 280, 96, win[0], "slam")
    for k, (w, c) in enumerate((("a", ca), ("b", cb))):
        d = D[w]; x = 70 + k * 480; w_ = 460
        s.el("", x, 412, w_, 800, .06 + k * .12, "up", cls="panel", snd="whoosh-short", z=3)
        s.car(d["car"], x + 30, 440, w_ - 60, .18 + k * .12, "left" if k == 0 else "right", z=5, snd=False, sweep=.5)
        s.el(lab(d["name"], 42, "#fff", 900, "text-align:center") + lab(d["var"], 27, "#e3c58a", 700, "text-align:center;margin-top:6px"), x, 664, w_, 90, .2 + k * .12, "fade", z=6, snd=None)
        s.odo(d["jum"], 772, 170, c, dur_=.7, x=x + 30, w=w_ - 60, z=7, cls="r-text")
        s.el(lab("loan + insurans + roadtax", 23, "#a9a9b2", 700, "text-align:center") + lab("+ servis, dibahagi sebulan", 23, "#a9a9b2", 700, "text-align:center;margin-top:4px"), x, 974, w_, 60, (c, .3), "fade", z=6, snd=None)
        s.el(f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center">{lab("BAKI GAJI", 25, "#1b1407", 800, "letter-spacing:.12em")}{lab("RM" + d["baki"], 56, "#1b1407", 900, "letter-spacing:-.02em;margin-top:2px")}</div>', x + 28, 1056, w_ - 56, 126, cbaki if k == 0 else ((cbaki[0], cbaki[1] + .14) if isinstance(cbaki, tuple) else (cbaki, .14)), "pop", z=7, snd="cash" if k == 0 else "pop", css="border-radius:24px;background:linear-gradient(180deg,#f7e2ad 0%,#dcb064 55%,#b9883d 100%);box-shadow:0 14px 34px rgba(212,168,86,.4)")
def beza(s, D, n, at0, cn, cj):   # RM besar + dua kereta
    s.stage(y=1130, halo=(540, 660, 1300), speed=1.8); s.txt("BEZA", 292, 130, at0, "slam"); s.odo(n, 400, 430, cn, dur_=.45, z=7)
    s.txt("*SEBULAN* JE!", 880, 104, cj, "slam", cls="rbox", rot=-3, z=9)
    s.car(D["a"]["car"], 30, 1000, 480, .05, "left", z=4, sweep=.6, snd=False); s.car(D["b"]["car"], 570, 1000, 480, .12, "right", z=4, sweep=.6, snd=False)
def pilih(s, D, title, at0, items, until=None):   # items = [(side, icon, "TEKS BESAR", "teks kecil", cue_teks, cue_nama)]
    s.stage(y=1150, halo=(540, 760, 1200), speed=1.4); s.txt(title, 288, 84, at0, "slam", until=until)
    for k, (w, ic, t, sm, c, cn) in enumerate(items):
        d = D[w]; y = 420 + k * 390
        s.el("", 70, y, 940, 356, (c, -.12) if k else .06, "left" if k == 0 else "right", cls="panel", snd="whoosh-short", z=3)
        s.pill(t, 100, y + 28, c, ic, size=42); s.el(lab(sm, 28, "#cfcfd6", 700), 104, y + 134, 420, 40, (c, .2), "fade", z=6, snd=None)
        s.el(lab(d["name"].upper(), 76, "#f7e2ad", 900, "letter-spacing:-.02em") + lab(d["var"], 28, "#e3c58a", 700, "margin-top:6px"), 104, y + 196, 420, 130, cn, "pop", z=6, snd="ping")
        s.car(d["car"], 528, y + 84, 462, cn, "right", z=5, sweep=.45)
def hook_loan(s, D, n, cn, cj, ca, cb, dark=False):   # LOAN BEZA RMx SEBULAN JE
    s.stage(y=1130, halo=(540, 640, 1300)); s.txt("LOAN BEZA", 250, 134, 0.0, "in"); s.odo(n, 392, 340, cn, dur_=.6, z=7); s.txt("SEBULAN JE", 778, 110, cj, "slam", cls="box", rot=-2)
    k = dict(sweep=None) if dark else dict(sweep=.6)
    s.car(D["a"]["car"], 14, 934, 540, .1 if dark else ca, "left", z=5, dark=ca if dark else None, **k); s.car(D["b"]["car"], 550, 934, 516, .22 if dark else cb, "right", z=4, dark=cb if dark else None, **k)
def hook_kos(s, D, n, ct, cb, cn):   # TAPI KOS SEBENAR BEZA RMxx!
    s.stage(y=1130, halo=(540, 660, 1300), tone="red", speed=1.7); s.txt("KOS *SEBENAR*", 292, 112, ct, "slam"); s.txt("BEZA", 424, 92, cb, "slam")
    s.odo(n, 512, 340, cn, dur_=.55, z=7, cls="r-text"); s.txt("SEBULAN!", 896, 96, (cn, .6), "slam", cls="rbox", rot=-3, z=9)
    s.car(D["a"]["car"], 30, 1000, 480, .05, "cut", z=4, sweep=None, snd=False); s.car(D["b"]["car"], 570, 1000, 480, .05, "cut", z=4, sweep=None, snd=False)
