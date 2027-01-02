# Drawings for the 12 noon videos (Jan 2027): side mirror, pedals, legs on the dashboard, exhaust tips, caliper, compare cards.   spec.py: import noon as N
K, Y, R, G, B = "#10141B", "#FFC629", "#F43B30", "#2ECC71", "#2F6BFF"
def card(s, x, y, w, h, html, at=0.0, fx="pop", bg="#fff", col=K, z=5, until=None, idle=None, rot=0):  # rounded card with centred words (html)
    return s.el(f'<div style="position:absolute;inset:0;background:{bg};border:9px solid {K};border-radius:34px;box-shadow:0 12px 0 rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Anton;color:{col};text-align:center;line-height:1.16;text-transform:uppercase">{html}</div>', x, y, w, h, at, fx, until, z=z, idle=idle, rot=rot)
sp = lambda t, z, c=None: f'<div style="font-size:{z}px{";color:"+c if c else ""}">{t}</div>'
def mirror(body=.42, hit=False):  # right-hand door mirror; body = share of the glass filled by your own car, group %%bd
    w = 620; bx = 90 + w * body
    return (f'<svg viewBox="0 0 800 560" width="100%" height="100%" style="overflow:visible"><defs><clipPath id="%%cp"><path d="M120 70 H640 Q720 70 716 150 L690 400 Q682 460 620 460 H170 Q100 460 96 400 L84 120 Q82 70 120 70z"/></clipPath></defs>'
            f'<path d="M20 250 L70 210 V330 L20 350z" fill="#39424F" stroke="{K}" stroke-width="12"/><path d="M104 30 H660 Q772 30 766 150 L736 420 Q726 510 626 510 H160 Q62 510 58 414 L44 110 Q42 30 104 30z" fill="#39424F" stroke="{K}" stroke-width="14"/>'
            f'<g clip-path="url(#%%cp)"><rect x="60" y="50" width="700" height="210" fill="#BFE0F2"/><path d="M60 262 Q200 190 340 250 T760 240 V290 H60z" fill="#5B8F5A"/><rect x="60" y="262" width="700" height="260" fill="#5C6675"/><path d="M330 262 L230 480 M430 262 L760 430" stroke="#fff" stroke-width="12" stroke-dasharray="46 26"/>'
            f'<g id="%%nb"><rect x="410" y="300" width="170" height="92" rx="20" fill="{R}" stroke="{K}" stroke-width="9"/><path d="M436 304 L458 252 H532 L554 304z" fill="#DCEBF5" stroke="{K}" stroke-width="9"/><circle cx="436" cy="346" r="13" fill="#FFF3C4"/><circle cx="554" cy="346" r="13" fill="#FFF3C4"/><rect x="424" y="386" width="36" height="28" rx="6" fill="{K}"/><rect x="530" y="386" width="36" height="28" rx="6" fill="{K}"/></g>'
            f'<g id="%%bd"><path d="M-600 40 H{bx-40:.0f} Q{bx+20:.0f} 200 {bx:.0f} 300 L{bx-30:.0f} 520 H-600z" fill="#F4F6FA" stroke="{K}" stroke-width="10"/><path d="M-600 250 H{bx:.0f}" stroke="{K}" stroke-width="7"/><rect x="{bx-90:.0f}" y="206" width="56" height="20" rx="8" fill="{K}"/></g></g>'
            f'<path d="M120 70 H640 Q720 70 716 150 L690 400 Q682 460 620 460 H170 Q100 460 96 400 L84 120 Q82 70 120 70z" fill="none" stroke="{R if hit else K}" stroke-width="{16 if hit else 10}"/></svg>')
def shoe(i, flip=False):  # seen from above, toe up
    return f'<g id="%%{i}" {"" if not flip else ""}><path d="M0 250 Q-14 130 6 60 Q24 0 64 0 Q104 0 122 60 Q142 130 128 250 Q124 300 64 300 Q4 300 0 250z" fill="#fff" stroke="{K}" stroke-width="12"/><path d="M14 92 Q64 54 114 92 L106 196 Q64 176 22 196z" fill="{B}" stroke="{K}" stroke-width="9"/><path d="M34 112 H94 M32 138 H96 M30 164 H98" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M10 300 L-4 470 H132 L118 300z" fill="#2B3340" stroke="{K}" stroke-width="12"/></g>'
def pedals(left=True, right=True, xl=0, xr=0, glow=""):  # brake (wide) + accelerator (tall), shoes %%fl / %%fr
    rib = lambda x, w, n, y0, dy: "".join(f'<path d="M{x+22} {y0+k*dy} H{x+w-22}" stroke="#8D96A3" stroke-width="10" stroke-linecap="round"/>' for k in range(n))
    c1 = R if "b" in glow else "#39424F"; c2 = G if "a" in glow else "#39424F"
    o = f'<path d="M250 -40 V90 M620 -40 V80" stroke="#8D96A3" stroke-width="34"/><rect x="120" y="80" width="270" height="170" rx="26" fill="{c1}" stroke="{K}" stroke-width="13"/>{rib(120,270,4,118,32)}<rect x="552" y="60" width="140" height="310" rx="26" fill="{c2}" stroke="{K}" stroke-width="13"/>{rib(552,140,7,104,38)}'
    if left: o += f'<g transform="translate({190+xl} 200)">{shoe("fl")}</g>'
    if right: o += f'<g transform="translate({558+xr} 240)">{shoe("fr")}</g>'
    return f'<svg viewBox="0 0 800 720" width="100%" height="100%" style="overflow:visible">{o}</svg>'
def legs(up=True):  # view from the front seat: windscreen, dashboard, two legs on it (group %%lg)
    lb = '' if up else '<text x="500" y="552" text-anchor="middle" font-family="Anton" font-size="62" fill="#8D96A3">AIRBAG</text>'
    leg = lambda x, r: f'<g transform="rotate({r} {x} 620)"><path d="M{x-62} 800 L{x-46} 330 H{x+46} L{x+62} 800z" fill="#2F6BFF" stroke="{K}" stroke-width="12"/><rect x="{x-40}" y="282" width="80" height="60" fill="#E8B58A" stroke="{K}" stroke-width="10"/><path d="M{x-62} 300 Q{x-72} 120 {x} 112 Q{x+72} 120 {x+62} 300z" fill="#fff" stroke="{K}" stroke-width="12"/><path d="M{x-36} 168 H{x+36} M{x-42} 200 H{x+42} M{x-42} 232 H{x+42}" stroke="#8D96A3" stroke-width="11" stroke-linecap="round"/></g>'
    o = (f'<path d="M60 360 L170 20 H830 L940 360z" fill="#BFE0F2" stroke="{K}" stroke-width="14"/><path d="M70 356 L330 210 L520 300 L700 190 L936 356z" fill="#7FB58A"/><path d="M380 356 L480 260 H520 L620 356z" fill="#5C6675"/>'
         f'<path d="M-40 800 V420 Q60 340 500 336 Q940 340 1040 420 V800z" fill="#39424F" stroke="{K}" stroke-width="14"/><path d="M0 470 Q500 400 1000 470" fill="none" stroke="#5C6675" stroke-width="10"/><rect x="330" y="470" width="340" height="120" rx="20" fill="#2B3340" stroke="#5C6675" stroke-width="8"/>{lb}')
    return f'<svg viewBox="0 0 1000 800" width="100%" height="100%" style="overflow:hidden;border-radius:34px">{o}<g id="%%lg">{leg(400,-7)+leg(600,8) if up else ""}</g></svg>'
def blast():  # inflating airbag
    import math
    st = " ".join(f"{400+ (390 if k%2==0 else 300)*math.cos(k*math.pi/14):.0f},{300+(300 if k%2==0 else 226)*math.sin(k*math.pi/14):.0f}" for k in range(28))
    return f'<svg viewBox="0 0 800 600" width="100%" height="100%" style="overflow:visible"><polygon points="{st}" fill="{Y}" stroke="{K}" stroke-width="12"/><ellipse cx="400" cy="300" rx="270" ry="200" fill="#fff" stroke="{K}" stroke-width="13"/><path d="M210 230 Q400 330 590 230 M230 390 Q400 300 570 390" fill="none" stroke="#C9CFD8" stroke-width="12"/><text x="400" y="336" text-anchor="middle" font-family="Anton" font-size="100" fill="{R}">BOOM!</text></svg>'
def exhaust():  # quad tips under a dark bumper
    t = lambda x: f'<circle cx="{x}" cy="250" r="72" fill="#C9CFD8" stroke="{K}" stroke-width="12"/><circle cx="{x}" cy="250" r="44" fill="{K}"/>'
    return f'<svg viewBox="0 0 900 380" width="100%" height="100%"><path d="M10 40 H890 L850 230 Q840 270 800 270 H100 Q60 270 50 230z" fill="#39424F" stroke="{K}" stroke-width="13"/><path d="M330 150 H570 L550 236 H350z" fill="#2B3340"/>{t(150)}{t(290)}{t(610)}{t(750)}</svg>'
def caliper():  # brake disc with a red caliper
    holes = "".join(f'<circle cx="300" cy="118" r="11" fill="{K}" transform="rotate({a} 300 300)"/>' for a in range(0, 360, 24))
    return f'<svg viewBox="0 0 600 600" width="100%" height="100%"><circle cx="300" cy="300" r="250" fill="#C9CFD8" stroke="{K}" stroke-width="13"/>{holes}<circle cx="300" cy="300" r="110" fill="#8D96A3" stroke="{K}" stroke-width="12"/><circle cx="300" cy="300" r="42" fill="{K}"/><path d="M420 70 Q590 180 580 360 L470 350 Q470 230 372 156z" fill="{R}" stroke="{K}" stroke-width="14" stroke-linejoin="round"/></svg>'
def heart(s, x, y, w, kind, at, fx="pop"):  # heart with petrol drop / bolt on it
    a = s.prop("heart", x, y, w, at, fx, idle="pulse"); s.prop(kind, x + w * .26, y + w * .2, round(w * .48), at, fx, idle="pulse", z=7, snd=None); return a
def cal12(s, y, good_from, at, step=.06, x=90, w=900):  # 12 month tiles: red = missed, green = paid
    cw = (w - 5 * 16) / 6; M = "JAN FEB MAC APR MEI JUN JUL OGO SEP OKT NOV DIS".split()
    for k in range(12):
        ok = k >= good_from; card(s, x + (k % 6) * (cw + 16), y + (k // 6) * (cw * 1.1 + 18), cw, cw * 1.1, sp(M[k], 42) + sp("&#10003;" if ok else "&#10007;", 62), (at, k * step), bg=G if ok else R, col="#fff")
def phone(s, x, y, w, text, at=0.05, idle="bob"):  # phone with a short message on the screen
    s.prop("phone", x, y, w, at, "pop", idle=None); s.el(f'<div style="background:#2F6BFF;color:#fff;border-radius:22px;padding:14px 8px;font-family:Anton;font-size:{w*.1:.0f}px;line-height:1.18;text-align:center;text-transform:uppercase">{text}</div>', x + w * .325, y + w * .34, round(w * .35), None, (at + .3) if isinstance(at, float) else at, "pop", z=8, idle="pulse", snd="ping")
