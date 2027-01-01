# Extra drawings for tip videos: dashboard lamps, tyre sidewall, frame-0 fix.   spec.py: import tips as T
RD, YL, GN, BL = "#FF3B30", "#FFC629", "#2ECC71", "#4FA3FF"
def f0(s): s.tw = [q.replace("{opacity:0", "{opacity:1", 1) if "duration:0.01" in q else q for q in s.tw]   # fx="cut" at 0.0 -> already visible on frame 0
_p = lambda d, w=11, f="none": f'<path d="{d}" fill="{f}" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
_t = lambda t, x=100, y=118, z=52: f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Anton" font-size="{z}" fill="currentColor">{t}</text>'
GL = {
 "suhu": _p("M88 36 a14 14 0 0 1 28 0 V104 a26 26 0 1 1 -28 0z") + _p("M102 70 V122", 13) + _p("M116 52 H142 M116 76 H142") + _p("M30 164 q17 -15 35 0 t35 0 t35 0 t35 0"),
 "minyak": _p("M52 82 H118 L166 60 L176 72 L136 138 H52z") + _p("M52 92 L24 78 V104 L52 118") + _p("M84 82 V62 M68 60 H100") + _p("M178 100 q12 20 0 26 q-12 -6 0 -26", 5, "currentColor"),
 "brek": '<circle cx="100" cy="100" r="50" fill="none" stroke="currentColor" stroke-width="12"/>' + _p("M100 72 V106", 14) + '<circle cx="100" cy="127" r="8" fill="currentColor"/>' + _p("M38 54 Q10 100 38 146 M162 54 Q190 100 162 146", 12),
 "enjin": _p("M44 80 H66 L82 62 H128 L142 80 H158 V96 H178 V138 H158 V150 H76 L56 128 H44z") + _p("M88 62 V44 M70 44 H116 M22 84 V126 M22 104 H44"),
 "abs": '<circle cx="100" cy="100" r="54" fill="none" stroke="currentColor" stroke-width="11"/>' + _t("ABS", y=116, z=44) + _p("M36 50 Q6 100 36 150 M164 50 Q194 100 164 150", 12),
 "tayar": _p("M58 40 Q22 92 52 146 H148 Q178 92 142 40") + _p("M58 146 V162 M80 146 V162 M100 146 V162 M120 146 V162 M142 146 V162", 9) + _p("M100 58 V98", 14) + '<circle cx="100" cy="122" r="8" fill="currentColor"/>',
 "signal": _p("M86 58 L30 100 L86 142 V118 H96 V82 H86z", 9, "currentColor") + _p("M114 58 L170 100 L114 142 V118 H104 V82 H114z", 9, "currentColor"),
 "esc": _p("M64 78 L76 46 H124 L136 78 M50 78 H150 V112 H50z") + _p("M62 112 V124 M138 112 V124", 14) + _p("M58 136 q-16 12 0 24 t0 24 M132 136 q-16 12 0 24 t0 24", 10) + _t("OFF", x=160, y=178, z=0),
 "tinggi": _p("M104 48 Q178 48 178 100 Q178 152 104 152 Q122 100 104 48z") + _p("M22 56 H82 M22 85 H88 M22 115 H88 M22 144 H82", 12)}
def lamp(k, col, z=300):  # one lit dashboard lamp in a black tile
    return f'<div style="position:absolute;inset:0;background:#10141B;border:8px solid #fff;border-radius:{z*.16:.0f}px;box-shadow:0 10px 0 rgba(0,0,0,.45),inset 0 0 {z*.3:.0f}px {col}55"></div><svg style="position:absolute;inset:9%;width:82%;height:82%;color:{col};filter:drop-shadow(0 0 {z*.05:.0f}px {col})" viewBox="0 0 200 200">{GL[k]}</svg>'
def lamps(s, items, y, w=290, gap=30):  # [(glyph, label, cue)], colour set by s._lc
    n = len(items); x0 = 540 - (n * w + (n - 1) * gap) / 2
    for j, (g, lab, c) in enumerate(items):
        x = x0 + j * (w + gap); s.el(lamp(g, s._lc, w), x, y, w, w, c, "slam", idle="pulse", z=6); s.txt(lab, y + w + 26, 50, c, "pop", x=x - 12, w=w + 24, cls="bx yb", snd=False)
def blink(s, sel, t0=0.0, p=.32):
    k = 0; t = t0
    while t < s.D: s.add(f'tl.set("{sel}",{{opacity:{1 if k % 2 == 0 else .12}}},{t:.3f});'); t += p; k += 1
def dash(col="#2B3340"):  # dark instrument cluster behind the big lamp
    tick = lambda cx: "".join(f'<path d="M{cx} 118 V146" stroke="#fff" stroke-width="{9 if a % 60 == 0 else 5}" transform="rotate({a} {cx} 330)"/>' for a in range(-120, 121, 20))
    g = lambda cx, r: f'<circle cx="{cx}" cy="330" r="236" fill="#0B0E13" stroke="{col}" stroke-width="16"/>' + tick(cx) + f'<path d="M{cx} 330 L{cx} 160" stroke="#F43B30" stroke-width="13" stroke-linecap="round" transform="rotate({r} {cx} 330)"/><circle cx="{cx}" cy="330" r="30" fill="#39424F"/>'
    return f'<svg viewBox="0 0 1080 660" width="1080" height="660"><path d="M-20 660 V240 Q60 40 540 30 Q1020 40 1100 240 V660z" fill="#171C24" stroke="#39424F" stroke-width="10"/>{g(262,-118)}{g(818,-60)}</svg>'
def tyre(code="3522", hot=False):  # tyre sidewall, the DOT code runs along the rubber
    tr = "".join(f'<path d="M540 -28 L560 34 L520 34z" fill="#0A0C10" transform="rotate({a} 540 900)"/>' for a in range(-60, 61, 6))
    q = f'<tspan fill="{"#FFC629" if hot else "#E8ECF2"}">{code}</tspan>'
    return (f'<svg viewBox="0 0 1080 760" width="1080" height="760" style="overflow:hidden"><defs><path id="%%c" d="M-190 900 A730 730 0 0 1 1270 900"/><path id="%%d" d="M20 900 A520 520 0 0 1 1060 900"/></defs>'
            f'<circle cx="540" cy="900" r="912" fill="#1C2129"/>{tr}<circle cx="540" cy="900" r="858" fill="#2A313C"/><circle cx="540" cy="900" r="826" fill="none" stroke="#1A1F27" stroke-width="10"/><circle cx="540" cy="900" r="560" fill="none" stroke="#1A1F27" stroke-width="10"/><circle cx="540" cy="900" r="470" fill="#C9CFD8"/><circle cx="540" cy="900" r="430" fill="#8D96A3"/><circle cx="540" cy="900" r="250" fill="#C9CFD8"/>'
            f'<text font-family="Anton" font-size="104" letter-spacing="9" fill="#E8ECF2"><textPath href="#%%c" startOffset="50%" text-anchor="middle">DOT XX XXXX {q}</textPath></text></svg>')
def boxes(s, digits, y, z=225, at=0.0, fx="pop", cols=("#FFC629",) * 4, cues=None):  # four big number tiles
    x0 = 540 - (4 * z + 3 * 18 + 30) / 2
    for j, d in enumerate(digits):
        s.el(f'<div style="position:absolute;inset:0;background:{cols[j]};border:9px solid #10141B;border-radius:28px;box-shadow:0 10px 0 #10141B;font-family:Anton;font-size:{z*.8:.0f}px;line-height:{z*1.12:.0f}px;color:#10141B;text-align:center">{d}</div>', x0 + j * (z + 18) + (30 if j > 1 else 0), y, z, z * 1.2, (at + j * .07) if cues is None else cues[j], fx, z=6)
def lab(s, text, x, y, w, size, at=0.0, col="#10141B", fx="pop", idle="bob", z=8, until=None):  # plain words on top of a blank prop
    s.el(f'<div style="font-family:Anton;font-size:{size}px;line-height:1.12;text-align:center;color:{col}">{text}</div>', x, y, w, None, at, fx, until, z=z, snd=None, idle=idle)
def head(s, n, text, tone="yb"):
    s.el(f'<div style="position:absolute;inset:0;background:#FFC629;border:9px solid #10141B;border-radius:50%;font-family:Anton;font-size:150px;line-height:188px;text-align:center;color:#10141B">{n}</div>', 70, 236, 210, 210, 0.0, "slam", z=7); s.txt(text, 262, 150, .1, "pop", x=300, w=720, align="left")
def clutch(hot=False):  # two friction plates, ids pa / pb
    c1, c2 = ("#F43B30", "#FFC629") if hot else ("#8D96A3", "#C9CFD8")
    pl = lambda x, c, i: f'<g id="%%{i}"><rect x="{x}" y="60" width="74" height="380" rx="30" fill="{c}" stroke="#10141B" stroke-width="11"/><rect x="{x+18}" y="96" width="38" height="308" rx="16" fill="#10141B" opacity=".28"/></g>'
    return f'<svg viewBox="0 0 800 500" width="100%" height="100%" style="overflow:visible"><rect x="20" y="216" width="300" height="68" rx="20" fill="#39424F" stroke="#10141B" stroke-width="10"/><rect x="480" y="216" width="300" height="68" rx="20" fill="#39424F" stroke="#10141B" stroke-width="10"/>{pl(296, c1, "pa")}{pl(430, c2, "pb")}</svg>'
def gap(s, y, at, x=400, w=280): s.el(f'<svg viewBox="0 0 280 90" width="{w}" height="{w*90/280:.0f}"><path d="M46 45 H234" stroke="#2ECC71" stroke-width="20"/><path d="M8 45 L62 8 V82z M272 45 L218 8 V82z" fill="#2ECC71" stroke="#10141B" stroke-width="6" stroke-linejoin="round"/></svg>', x, y, w, w * 90 / 280, at, "pop", z=8, idle="pulse")
def oldsaga(col="#B3261E"):  # boxy 1980s sedan, our own drawing (not a photo)
    wh = lambda x: f'<circle cx="{x}" cy="330" r="66" fill="#10141B"/><circle cx="{x}" cy="330" r="38" fill="#C9CFD8" stroke="#10141B" stroke-width="7"/><circle cx="{x}" cy="330" r="13" fill="#10141B"/>'
    return (f'<svg viewBox="0 0 1000 420" width="100%" height="100%" style="overflow:visible"><g stroke="#10141B" stroke-width="11" stroke-linejoin="round"><path d="M30 196 L62 178 L268 166 L368 52 Q378 40 396 40 H664 Q682 40 692 54 L768 166 L938 178 Q966 182 970 206 V316 H30z" fill="{col}"/>'
            f'<path d="M300 164 L386 66 H516 V164z M536 164 V66 H656 L724 164z" fill="#BFE0F2"/><path d="M526 60 V310 M742 172 V230" fill="none" stroke-width="7"/><path d="M30 246 H970" stroke-width="8"/><rect x="18" y="268" width="150" height="38" rx="10" fill="#39424F"/><rect x="842" y="268" width="142" height="38" rx="10" fill="#39424F"/><rect x="34" y="196" width="62" height="44" rx="6" fill="#FFF3C4"/><rect x="916" y="196" width="50" height="44" rx="6" fill="#F43B30"/><path d="M462 200 h46 M668 200 h46" stroke-width="10" stroke-linecap="round"/></g>{wh(220)}{wh(780)}</svg>')
def escbtn(off=True, z=460):  # the ESC OFF switch: skidding car + OFF
    return f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,#39424F,#171C24);border:10px solid #fff;border-radius:{z*.15:.0f}px;box-shadow:0 14px 0 rgba(0,0,0,.5)"></div><svg style="position:absolute;left:14%;top:4%;width:72%;height:72%;color:{YL if off else "#E8ECF2"};overflow:visible;filter:drop-shadow(0 0 18px {YL if off else "transparent"})" viewBox="0 0 200 200">{GL["esc"]}</svg><div style="position:absolute;left:0;right:0;bottom:5%;text-align:center;font-family:Anton;font-size:{z*.2:.0f}px;line-height:1.1;color:{YL if off else "#E8ECF2"}">OFF</div>'
def wave(s, y, at=0.0, x=190, w=700, h=170, n=17, col=YL, until=None):  # voice bars that move while the assistant listens
    i = s.el("".join(f'<div class="@@v" style="position:absolute;left:{k*w/n:.0f}px;top:0;width:{w/n*.56:.0f}px;height:{h}px;border-radius:30px;background:{col};border:5px solid #10141B;transform:scaleY(.2)"></div>' for k in range(n)), x, y, w, h, at, "pop", until=until, snd=None)
    t = s.L(at); s.add(f'tl.fromTo(".{i}v",{{scaleY:.16}},{{scaleY:1,duration:.2,ease:"sine.inOut",yoyo:true,repeat:{int((s.D-t)/.2)+1},stagger:{{each:.043,from:"center"}},immediateRender:false}},{t:.3f});'); return i
def door():  # car door, glass group %%gs slides down
    return '<svg viewBox="0 0 760 620" width="100%" height="100%" style="overflow:visible"><clipPath id="%%cp"><path d="M90 300 L190 70 Q204 40 240 40 H660 V300z"/></clipPath><path d="M60 300 L172 50 Q190 10 236 10 H700 V590 H110 Q60 590 60 540z" fill="#1E8A7A" stroke="#10141B" stroke-width="14"/><path d="M90 300 L190 70 Q204 40 240 40 H660 V300z" fill="#39424F" stroke="#10141B" stroke-width="12"/><g clip-path="url(#%%cp)"><g id="%%gs"><path d="M60 330 V24 H700 V330z" fill="#BFE0F2"/><path d="M250 24 L150 330 M330 24 L230 330" stroke="#fff" stroke-width="18"/><path d="M60 26 H700" stroke="#10141B" stroke-width="12"/></g></g><path d="M60 318 H700" stroke="#10141B" stroke-width="18"/><rect x="510" y="356" width="130" height="38" rx="19" fill="#fff" stroke="#10141B" stroke-width="9"/><path d="M110 470 H650" stroke="#10141B" stroke-width="10"/></svg>'
def follow(s, at, y=1120, text="FOLLOW UNTUK TIPS LAGI", cls="bx yb"): s.txt(text, y, 92, at, "slam", cls=cls)
