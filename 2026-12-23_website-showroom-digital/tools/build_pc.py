"""Versi 16:9 (laptop 3D): jana projek HyperFrames pc-bm/ dan pc-en/. Guna semula teks, harga, kesan bunyi dan sari kata daripada build.py.
guna: python3 tools/build_pc.py <folder laman> <folder node_modules> [bm|en]"""
import json, os, re, shutil, sys, glob, numpy as np, soundfile as sf
from build import arab, L, PRICE, ORD, KIT, NM, SITE, R, ff, caps, audio, acara

L["bm"].update(H1="Showroom", H2="Kini Di", H3="Skrin Anda", HS1=176, HS2=150, HS3=232, PS=48, i2x=-430); L["en"].update(H1="The Showroom", H2="Is Now On", H3="Your Screen", HS1=164, HS2=150, HS3=214, PS=43, i2x=-430)
L["ar"].update(H1="المعرض", H2="الآن على", H3="شاشتك", HS1=190, HS2=150, HS3=220, PS=43, i2x=430)
L["bm"]["k"]["intro"]["hook"] = [0, 1, 3]; L["en"]["k"]["intro"]["hook"] = [0, 2, 5]
LB = dict(banding=1760, kira=1920, semak=1880)   # lebar video ikut zum
SZ = dict(bm=dict(pusing=74, banding=92, kira=100, gaji=88, semak=88, cta=100), en=dict(pusing=66, banding=92, kira=92, gaji=74, semak=88, cta=100), ar=dict(pusing=92, banding=108, kira=112, gaji=112, semak=104, cta=108))
KANAN = ("pusing", "kira", "semak")   # skrin di kanan, teks di kiri; babak lain sebaliknya
def scene(l, k, S):
    d, (kk, h1), t0, t1 = L[l], L[l]["t"][k], S["t0"], S["t1"]; r = k in (("banding", "gaji") if l == "ar" else KANAN); x = 684 if r else 52; kx = 60 if r else 1300
    h1 = h1.replace(" <span class='g'>", "<br/><span class='g'>").replace("Ikut<br/>", "Ikut<br/>")
    vid = f'<video id="v-{k}" class="clip vd" src="assets/{k}.mp4" data-start="{t0}" data-duration="{round(t1 - t0 + (.06 if k == "semak" else .46), 3)}" data-track-index="{ORD.index(k)}" muted playsinline></video>'
    lp = f'<div class="full z"><div class="lp" style="left:{x}px" data-layout-ignore><div class="in"></div></div><div class="sk" style="left:{x + 12}px"><div class="zz" style="position:absolute;inset:0">{vid}</div></div><div class="tp" style="left:{x - 40}px" data-layout-ignore><i></i></div></div>'
    c = dict(
      pusing=f'''<div class="co" id="p-sw"><div class="a">{d["warna"]}</div><div class="sw"><i style="background:#a3161c"></i><i style="background:#1d4e9b"></i><i style="background:#5b6070"></i><i style="background:#c9ccd1"></i><i style="background:#f6f6f6"></i></div></div><div class="co gold" id="p-hr"><div class="a">Proton Saga · {d["hdr"].lower()}</div><div class="b" style="font-size:84px">{PRICE["saga"]}</div></div>''',
      banding=f'''<div class="br"><div class="co" id="b-l"><div class="a"><bdi dir="ltr">Myvi 1.3 G</bdi></div><div class="b" style="font-size:58px">{PRICE["g"]}</div><div class="c">{d["seb"]}</div></div><div class="co" id="b-r"><div class="a"><bdi dir="ltr">Myvi 1.5 AV</bdi></div><div class="b g" style="font-size:58px">{PRICE["av"]}</div><div class="c">{d["seb"]}</div></div></div><div class="co gold" id="b-b"><div class="a">{d["beza"]}</div><div class="b" style="font-size:104px">{PRICE["beza"]}</div></div>''',
      kira=f'''<div class="co" id="k-c"><div class="a">{d["dep"]}</div><div class="b" id="k-d">10%</div><div style="height:2px;background:rgba(243,220,164,.3);margin:16px 0 18px"></div><div class="a">{d["ans"]}</div><div class="b g" style="font-size:118px" id="k-kb">RM436</div><div class="c">{d["seb"]}</div></div>''',
      gaji=f'''<div class="br"><div class="co" id="g-1" style="padding-right:10px"><div class="a">{d["gaji"]}</div><div class="b" style="font-size:50px">RM3,000</div></div><div class="co" id="g-2" style="padding-right:10px"><div class="a" style="font-size:24px">{d["baj"]}</div><div class="b g" style="font-size:50px">{PRICE["bajet"]}</div><div class="c">{d["seb"]}</div></div></div><div class="co gold" id="g-3"><div class="b" style="font-size:88px">{d["model"]}</div><div class="a" style="font-size:30px">{d["mod"]}</div></div>''',
      semak=f'''<div style="display:flex;margin-top:16px"><div class="co gold" id="s-p" style="padding:18px 38px 20px"><div class="b" style="font-size:80px">{d["free"]}</div></div></div><div class="co" id="s-h" style="display:flex;align-items:center;gap:26px"><svg width="92" height="92" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#e0b766"/><path d="M6.500 12.500l3.700 3.700 7.300-8" fill="none" stroke="#1b1407" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg><div><div class="a">{d["hub1"]}</div><div class="b" style="font-size:50px">{d["hub2"]}</div></div></div>''',
      cta=f'''<div id="url"><div><svg width="30" height="34" viewBox="0 0 15 17"><rect x="1" y="7" width="13" height="9" rx="2" fill="#e0b766"/><path d="M4 7V5a3.500 3.500 0 0 1 7 0v2" fill="none" stroke="#e0b766" stroke-width="2"/></svg>salamautomobile.github.io</div></div><div style="position:relative"><div id="pil"><div><svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#1b1407" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.500.5l3-3a5 5 0 0 0-7-7l-1.700 1.700"/><path d="M14 11a5 5 0 0 0-7.500-.5l-3 3a5 5 0 0 0 7 7l1.700-1.700"/></svg>{d["cta"]}</div></div><svg id="jari" data-layout-ignore viewBox="0 0 18 23" style="filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))"><path d="M1.500 1.500v16.500l4.300-4 2.900 6.800 3.100-1.300-2.900-6.700h6z" fill="#fff" stroke="#111" stroke-width="1.400" stroke-linejoin="round"/></svg></div>''')[k]
    ex = '<img class="kr" id="c1" src="assets/car/myvi.webp" alt="" style="left:10px;top:618px;width:440px"/><img class="kr" id="c2" src="assets/car/s70.webp" alt="" style="left:800px;top:606px;width:470px"/>' if k == "cta" else ""
    return f'  <div class="full sc" id="{k}">\n    {lp}{ex}\n    <div class="kol" style="left:{kx}px"><div class="ttl"><div class="kick">{kk}</div><div class="h1" style="font-size:{SZ[l][k]}px">{h1}</div></div>\n    {c}</div>\n  </div>'
for l in (sys.argv[3:] or ("bm", "en")):
    J = json.load(open(f"{R}/work/{l}/timing-pc.json")); S = {s["id"]: s for s in J["scenes"]}; d = L[l]; at = lambda s, i: S[s]["words"][i][1]; D = f"{R}/pc-{l}"; A = f"{D}/assets"; PCW = f"{R}/work/{l}/pc"
    shutil.rmtree(A, ignore_errors=True); [os.makedirs(f"{A}/{x}") for x in ("intro",)]; os.makedirs(f"{D}/lib", exist_ok=True)
    for x in ("logo", "car", "fonts"): shutil.copytree(f"{R}/{l}/assets/{x}", f"{A}/{x}")
    for x in ("gsap.min.js", "three.module.js", "three.core.js"): shutil.copy(f"{R}/{l}/lib/{x}", f"{D}/lib/")
    shutil.copy(f"{R}/src/laptop3d.js", D)
    for k in ORD:
        e = f"{PCW}/{k}.web.mp4"; src = f"{PCW}/{k}.mp4"
        if not (os.path.exists(e) and os.path.getmtime(e) > os.path.getmtime(src)): ff("-i", src, "-vf", f"scale={LB.get(k, 1280)}:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-g", "15", "-an", e)
        shutil.copy(e, f"{A}/{k}.mp4")
    ff("-i", f"{PCW}/intro.mp4", "-vf", "scale=1160:725:flags=lanczos", "-q:v", "3", "-start_number", "0", f"{A}/intro/%04d.jpg")
    nf = len(glob.glob(f"{A}/intro/*.jpg")); O = 2.08; W = {n: at(s, i) for s, q in d["k"].items() if s != "intro" for n, i in q.items()}; I = d["k"]["intro"]; e = l == "en"
    H, C = caps(l, S); a, b = sorted((at("intro", I["i1a"]), at("intro", I["i1b"])))
    T = dict(s={i: [s["t0"], s["t1"]] for i, s in S.items()}, w=W, open=O, lag=.35, frames=nf, badge=at("intro", I["badge"]), h=[at("intro", i) for i in I["hook"]], i1=at("intro", dict(bm=5, en=7, ar=4)[l]), left=52 if l == "ar" else 684, i1a=a - .12 * e, i1b=b - .12 * e, i2=at("intro", I["i2"]), car=at("intro", I["i2"]) - 1.0, i2x=d["i2x"], caps=C)
    x = open(f"{R}/src/pc.tpl.html").read(); h = 262; rep = {**{q: str(v) for q, v in d.items() if isinstance(v, (str, int))}, "SCENES": "\n".join(scene(l, q, S[q]) for q in ORD), "CAPS": H, "T": json.dumps(T), "KIRA": open(f"{PCW}/kira.json").read(), "HT1": str(h), "HT2": str(h + d["HS1"] + 14), "HT3": str(h + d["HS1"] + d["HS2"] + (52 if l == "ar" else 26))}
    if l == "ar": x = arab(x).replace("</style>", "#badge{left:230px;justify-content:flex-end}.kick{font-size:32px}.ttl{margin-bottom:0}#i1{top:92px}#i1 .kick{line-height:1.3}#i1 .big{font-size:92px;margin-top:0!important}#g-1,#g-2{padding:22px 22px 24px 8px!important}#g-1 .b,#g-2 .b{font-size:47px!important}</style>", 1)
    if e: x = x.replace('<span id="i1a" style="display:inline-block">Showroom</span>&nbsp;<span id="i1b" class="g" style="display:inline-block;padding:0 .06em .14em 0">Digital</span>', '<span id="i1a" style="display:inline-block">Digital</span>&nbsp;<span id="i1b" class="g" style="display:inline-block;padding:0 .06em .14em 0">Showroom</span>')
    x = re.sub(r"%%(\w+)%%", lambda m: rep[m[1]], x); assert "%%" not in x; open(f"{D}/index.html", "w").write(x)
    shutil.copy(f"{R}/{l}/hyperframes.json", D); json.dump({"name": f"showroom-digital-16x9-{l}", "private": True, "type": "module"}, open(f"{D}/package.json", "w"), indent=1)
    w = f"{R}/work/{l}"; os.makedirs(f"{R}/work/pc-{l}", exist_ok=True); shutil.copy(f"{w}/voice-pc.wav", f"{R}/work/pc-{l}/voice.wav"); shutil.copy(f"{w}/bgm.wav", f"{R}/work/pc-{l}/bgm.wav")
    audio(f"pc-{l}", acara(l, S, W, T, I, O, at), f"{A}/mix.wav"); print(l, "siap", nf, T["h"], T["badge"])
