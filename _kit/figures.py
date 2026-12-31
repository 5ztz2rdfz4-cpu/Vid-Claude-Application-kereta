# Salam Automobile characters + 3D gold icons ("watak premium"): soft gradients, no black outline, coloured rim light. Deliberately not the Bam Bil sticker look.
# ads.py attaches two Scene helpers:  s.who(kind, x, y, w, at, ...)  half-body character (viewBox 600x760)   s.obj(name, x, y, w, at, ...)  3D icon (viewBox 200x200)
# "%%" inside any svg string is replaced by the element id, so gradients stay unique and parts can be animated (#id .hd .eye .mth .aL .aR .bd).
import math
SKIN = {"a": ("#f0c29a", "#d99b6c", "#a9683f"), "b": ("#e8b888", "#c98d5c", "#965f38"), "c": ("#f6d3b3", "#e3ab80", "#b57850")}
HAIR = ("#3a2c25", "#15100e")
# kind: outfit base (light, mid, dark), skin, head style, extras
KIND = {
 "sa":     dict(cl=("#4a4a55", "#24242b", "#0c0c10"), sk="a", hd="pomp", wear="blazer", tie=("#fbe9b9", "#d4a856", "#8a6226")),
 "kau":    dict(cl=("#fffaf0", "#e9dcc0", "#b7a47d"), sk="b", hd="fringe", wear="tee"),
 "bank":   dict(cl=("#8a7f74", "#51493f", "#29241f"), sk="c", hd="part", wear="blazer", tie=("#e2556a", "#a01228", "#5c0f1d"), glasses=True),
 "sa1":    dict(cl=("#e2556a", "#a01228", "#560a18"), sk="a", hd="part", wear="polo"),
 "sa2":    dict(cl=("#e2556a", "#a01228", "#560a18"), sk="c", hd="tudung", wear="polo", td=("#fff4e0", "#e2cfa6", "#a48c5b")),
 "sa3":    dict(cl=("#e2556a", "#a01228", "#560a18"), sk="b", hd="crew", wear="polo"),
 "sa4":    dict(cl=("#e2556a", "#a01228", "#560a18"), sk="a", hd="tudung", wear="polo", td=("#5a4a4e", "#30262a", "#150f11")),
 "sa5":    dict(cl=("#e2556a", "#a01228", "#560a18"), sk="c", hd="fringe", wear="polo", glasses=True),
}
def lg(i, c, x1=0, y1=0, x2=0, y2=1, units="", st=(0, .55, 1)):
    return f'<linearGradient id="%%{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{units}>' + "".join(f'<stop offset="{o}" stop-color="{q}"/>' for o, q in zip(st, c)) + "</linearGradient>"
US = ' gradientUnits="userSpaceOnUse"'
def path(d, f="none", st="none", w=0, e=""): return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if w else "") + f" {e}/>"
# ---------- hands (drawn pointing up, wrist at 0,0) ----------
def hand(kind, sk):
    f, dk = "url(#%%sk)", SKIN[sk][2]
    line = lambda d, w=3.4: path(d, "none", dk, w, 'opacity=".55"')
    if kind == "open": return "".join(path(f"M{x0} -44 L{x1} {y1}", "none", f, w) for x0, x1, y1, w in ((-23, -34, -96, 17), (-8, -12, -112, 18), (8, 11, -110, 18), (22, 31, -92, 16))) + path("M22 -24 Q48 -38 54 -62", "none", f, 18) + path("M-32 -8 Q-36 -58 -20 -62 H22 Q36 -56 32 -10 Q26 12 0 12 Q-26 12 -32 -8z", f) + line("M-14 -58 V-46 M1 -60 V-47 M16 -58 V-46") + line("M-18 -26 Q2 -14 22 -28")
    if kind == "point": return path("M-4 -52 L-6 -122", "none", f, 20) + path("M-34 -6 Q-40 -58 -18 -64 H22 Q40 -56 34 -8 Q28 12 0 12 Q-28 12 -34 -6z", f) + path("M20 -18 Q-2 -26 -20 -14", "none", f, 18) + line("M8 -60 Q12 -46 8 -34 M22 -56 Q26 -44 22 -32") + line("M20 -9 Q-2 -17 -20 -5")
    if kind == "thumb": return path("M-14 -48 Q-22 -88 -10 -112", "none", f, 23) + path("M-36 -8 Q-40 -60 -16 -64 H26 Q42 -56 36 -8 Q28 12 0 12 Q-28 12 -36 -8z", f) + line("M0 -48 H36 M0 -32 H38 M2 -16 H36") + line("M-2 -60 Q-6 -34 0 -6")
    if kind == "phone": return '<g transform="rotate(8)"><rect x="-26" y="-122" width="50" height="150" rx="12" fill="#1b1b20" stroke="#d4a856" stroke-width="4"/></g>' + hand("fist", sk)
    return path("M-34 -6 Q-40 -58 -18 -64 H22 Q40 -56 34 -8 Q28 12 0 12 Q-28 12 -34 -6z", f) + path("M20 -18 Q-2 -26 -20 -14", "none", f, 17) + line("M-14 -62 Q-10 -48 -14 -36 M2 -63 Q6 -49 2 -36 M18 -60 Q22 -46 18 -34") + line("M20 -9 Q-2 -17 -20 -5")   # fist
# pose: shoulder->elbow->wrist (right side; mirrored for left), hand kind, hand rotation
POSE = {"down": ((446, 408), (490, 570), (482, 850), None, 0), "hold": ((446, 408), (506, 560), (398, 588), "fist", -78), "one": ((446, 408), (522, 560), (500, 404), "point", 4), "thumb": ((446, 408), (520, 566), (470, 452), "thumb", -6),
        "wave": ((446, 408), (548, 500), (556, 330), "open", 10), "head": ((446, 404), (548, 296), (418, 176), "open", -62), "point": ((446, 408), (540, 508), (640, 430), "point", 64), "give": ((446, 408), (520, 556), (622, 520), "open", 78),
        "shrug": ((446, 408), (520, 560), (606, 470), "open", 42), "phone": ((446, 408), (540, 540), (424, 300), "phone", -14), "chin": ((446, 408), (500, 560), (352, 372), "fist", -20), "back": ((446, 408), (520, 540), (440, 640), None, 0)}
def arm(side, pose, sk, cl, long):
    S, E, H, hk, rot = POSE[pose]; m = (lambda q: q) if side == "R" else (lambda q: (600 - q[0], q[1])); S, E, H = m(S), m(E), m(H); rot = rot if side == "R" else -rot
    k = .80 if long else .0; C = (E[0] + (H[0] - E[0]) * k, E[1] + (H[1] - E[1]) * k); hs = (S[0] + (E[0] - S[0]) * .72, S[1] + (E[1] - S[1]) * .72)
    full = f"M{S[0]} {S[1]} Q{E[0]} {E[1]} {H[0]} {H[1]}"  # soft bend
    a = f"M{S[0]} {S[1]} L{E[0]} {E[1]} L{C[0]:.0f} {C[1]:.0f}" if long else f"M{S[0]} {S[1]} L{hs[0]:.0f} {hs[1]:.0f}"; sk_d = f"M{hs[0]:.0f} {hs[1]:.0f} L{E[0]} {E[1]} L{H[0]} {H[1]}"
    o = "" if long else path(sk_d, "none", SKIN[sk][2], 58, 'opacity=".5"') + path(sk_d, "none", "url(#%%skA)", 52)
    if long and hk: o += path(f"M{C[0]:.0f} {C[1]:.0f} L{H[0]} {H[1]}", "none", "url(#%%skA)", 44) + path(f"M{E[0]+(H[0]-E[0])*.78:.0f} {E[1]+(H[1]-E[1])*.78:.0f} L{E[0]+(H[0]-E[0])*.88:.0f} {E[1]+(H[1]-E[1])*.88:.0f}", "none", "#f6f0e2", 62, 'style="stroke-linecap:butt"')
    bt = 'style="stroke-linecap:butt"'
    if long: o += path(a, "none", cl[2], 84) + path(a, "none", "url(#%%clA)", 78)
    else:   # short sleeve: flat hem with a soft cuff shadow instead of a pill end
        ux, uy = hs[0] - S[0], hs[1] - S[1]; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n; hm = lambda d0, d1: f"M{hs[0]+ux*d0:.0f} {hs[1]+uy*d0:.0f} L{hs[0]+ux*d1:.0f} {hs[1]+uy*d1:.0f}"
        o += path(hm(0, 16), "none", SKIN[sk][2], 56, bt[:-1] + ';opacity:.55"') + path(a, "none", cl[2], 85, bt) + path(a, "none", "url(#%%clA)", 80, bt) + path(hm(-9, -4), "none", cl[2], 80, bt[:-1] + ';opacity:.5"')
    o += f'<circle cx="{S[0]}" cy="{S[1]}" r="43" fill="url(#%%clA)"/>'   # hides the joint
    h = f'<g transform="translate({H[0]} {H[1]}) rotate({rot})' + (" scale(-1 1)" if side == "L" else "") + f'"><g class="hnd">{hand(hk, sk)}</g></g>' if hk else ""
    return f'<g class="a{side}">{o}{h}</g>'
def eyes(mood):
    dk = "#2a1a12"; o = ""
    for s, cx in ((-1, 258), (1, 342)):
        lid = {"smile": 16, "calm": 15, "talk": 16, "worry": 18, "shock": 21, "angry": 12, "stress": 0, "happy": 0}[mood]
        if lid: o += f'<ellipse cx="{cx}" cy="206" rx="19" ry="{lid}" fill="#fffdf8"/><circle cx="{cx + (3 if mood in ("smile", "calm", "talk") else 0)}" cy="207" r="{9 if mood == "shock" else 11}" fill="#3b2114"/><circle cx="{cx+4}" cy="202" r="3.600" fill="#fff"/>' + path(f"M{cx-21} {206-lid*.35:.0f} Q{cx} {206-lid*1.5:.0f} {cx+21} {206-lid*.35:.0f}", "none", dk, 5.5)
        else: o += path(f"M{cx-18} {212 if mood=='happy' else 204} Q{cx} {190 if mood=='happy' else 218} {cx+18} {212 if mood=='happy' else 204}", "none", dk, 7)
    B = {"smile": ("M232 172 Q256 156 282 168", "M318 168 Q344 156 368 172"), "calm": ("M232 174 Q256 162 282 170", "M318 170 Q344 162 368 174"), "talk": ("M232 168 Q256 152 282 166", "M318 166 Q344 152 368 168"), "happy": ("M232 170 Q256 152 282 166", "M318 166 Q344 152 368 170"), "worry": ("M230 180 Q254 164 284 156", "M316 156 Q346 164 370 180"), "stress": ("M230 184 Q254 168 286 160", "M314 160 Q346 168 370 184"), "shock": ("M230 160 Q256 140 284 156", "M316 156 Q344 140 370 160"), "angry": ("M230 160 Q258 162 286 180", "M314 180 Q342 162 370 160")}[mood]
    return f'<g class="eye">{o}</g>', "".join(path(b, "none", "#241813", 9) for b in B)
def mouth(mood):
    t = {"smile": path("M262 268 Q300 306 338 268 Q300 280 262 268z", "#fff", "#7a2f22", 4), "happy": path("M256 262 Q300 324 344 262 Q300 274 256 262z", "#6e1b1b") + path("M263 266 Q300 278 337 266 L332 277 Q300 288 268 277z", "#fff"), "calm": path("M270 274 Q300 286 330 272", "none", "#7a2f22", 6), "worry": path("M268 284 Q300 262 332 284", "none", "#7a2f22", 6), "stress": path("M264 290 Q300 256 336 290 Q300 280 264 290z", "#6e1b1b", "#7a2f22", 4), "shock": '<ellipse cx="300" cy="280" rx="17" ry="22" fill="#6e1b1b"/><ellipse cx="300" cy="292" rx="10" ry="7" fill="#c4574f"/>', "angry": path("M266 280 Q300 266 334 280", "none", "#7a2f22", 6), "talk": '<ellipse cx="300" cy="274" rx="24" ry="16" fill="#6e1b1b"/>' + path("M280 266 Q300 260 320 266 L317 272 H283z", "#fff") + '<ellipse cx="300" cy="284" rx="13" ry="5" fill="#c4574f"/>'}[mood]
    return f'<g class="mth">{t}</g>'
def figure(kind="sa", L="down", R="down", mood="smile", fade=.86):
    q = KIND[kind]; sk, cl, hd = q["sk"], q["cl"], q["hd"]; a, b, d = SKIN[sk]; long = q["wear"] == "blazer" or hd == "tudung"
    td = q.get("td", ("#fff", "#fff", "#fff")); ti = q.get("tie", ("#fff", "#fff", "#fff"))
    defs = lg("sk", (a, b, d), .15, 0, .9, 1, st=(0, .6, 1.15)) + lg("skA", (a, b, d), 150, 300, 470, 740, US) + lg("cl", cl, .1, 0, .9, 1) + lg("clA", cl, 150, 330, 450, 780, US) + lg("hr", HAIR + (HAIR[1],), .2, 0, .8, 1) + lg("td", td, .1, 0, .9, 1) + lg("ti", ti)
    body = path("M118 470 Q112 372 196 350 L262 330 H338 L404 350 Q488 372 482 470 L462 780 H138z", "url(#%%clA)")
    w = q["wear"]
    if w == "tee": body += path("M250 334 Q300 392 350 334", "none", cl[2], 9) + path("M250 332 Q300 384 350 332 L338 326 H262z", "url(#%%sk)") + path("M176 560 Q196 660 176 776 M424 560 Q404 660 424 776", "none", cl[2], 5, 'opacity=".4"') + path("M214 452 h172", "none", "#d4a856", 14, 'opacity=".9"') + path("M214 476 h172", "none", "#8f1424", 8, 'opacity=".9"')
    if w == "blazer":
        body += path("M250 332 L300 780 L350 332z", "#fbf6ea") + path("M250 332 L262 322 L300 372 L276 396z", "#fff") + path("M350 332 L338 322 L300 372 L324 396z", "#e9e1cf") + path("M286 376 H314 L320 400 L334 640 L300 690 L266 640 L280 400z", "url(#%%ti)") + path("M286 376 H314 L320 400 H280z", ti[1])
        body += path("M246 332 L196 352 L206 452 L238 470 L222 492 L300 776 L292 560z", "url(#%%cl)", cl[2], 4) + path("M354 332 L404 352 L394 452 L362 470 L378 492 L300 776 L308 560z", "url(#%%cl)", cl[2], 4) + path("M246 332 L196 352 L206 452 L238 470 L222 492 L296 740", "none", "#d4a856" if kind == "sa" else "#8a7a66", 3.5, 'opacity=".9"') + path("M354 332 L404 352 L394 452 L362 470 L378 492 L304 740", "none", "#d4a856" if kind == "sa" else "#8a7a66", 3.5, 'opacity=".9"')
        if kind == "sa": body += '<g transform="translate(225 416) scale(.8)"><circle r="25" fill="#0d0b08" stroke="#e0b766" stroke-width="4"/><text y="9" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="25" letter-spacing="-1" fill="#f7e2ad">SA</text></g>'
    if w == "polo": body += path("M256 328 L300 420 L344 328z", "url(#%%sk)") + path("M250 328 L300 424 L268 440 L232 346z", cl[0]) + path("M350 328 L300 424 L332 440 L368 346z", cl[1]) + path("M300 424 V520", "none", cl[2], 6) + path("M246 360 L262 560 M354 360 L338 560", "none", "#f1e3c2", 9) + '<rect x="256" y="556" width="88" height="108" rx="12" fill="#fbf6ea"/><rect x="256" y="556" width="88" height="30" rx="10" fill="#d4a856"/><circle cx="300" cy="614" r="15" fill="#b9a98c"/><path d="M276 654q24-34 48 0z" fill="#b9a98c"/>'
    neck = path("M262 280 H338 V336 Q300 376 262 336z", "url(#%%sk)") + path("M262 296 Q300 344 338 296 V312 Q300 356 262 312z", d, e='opacity=".55"')
    face = path("M222 178 Q222 92 300 92 Q378 92 378 178 Q380 236 352 280 Q328 314 300 314 Q272 314 248 280 Q220 236 222 178z", "url(#%%sk)")
    ears = f'<ellipse cx="221" cy="212" rx="14" ry="22" fill="{b}"/><ellipse cx="379" cy="212" rx="14" ry="22" fill="{d}"/>'
    shade = path("M352 112 Q382 150 378 196 Q378 240 352 280 Q328 314 300 314 Q346 280 350 220 Q354 160 352 112z", d, e='opacity=".34"')
    nose = path("M302 214 Q312 238 306 246 Q298 252 290 247", "none", d, 5, 'opacity=".8"'); blush = '<ellipse cx="246" cy="248" rx="17" ry="10" fill="#e8745a" opacity=".22"/><ellipse cx="354" cy="248" rx="17" ry="10" fill="#e8745a" opacity=".22"/>'
    ey, br = eyes(mood); hs = "url(#%%hr)"; hi = lambda dd: path(dd, "none", "#6d5548", 6, 'opacity=".55"')
    H = {"pomp": path("M214 190 Q200 96 252 64 Q316 32 372 72 Q402 104 386 192 Q378 160 366 140 Q318 146 262 124 Q236 142 230 160z", hs) + hi("M250 92 Q300 58 358 88 M262 108 Q306 84 350 104"),
         "fringe": path("M212 200 Q194 92 252 66 Q312 40 366 72 Q406 104 388 200 Q382 172 372 156 Q352 164 336 142 Q322 164 296 144 Q280 168 256 148 Q238 168 226 162z", hs) + hi("M246 96 Q290 70 340 86"),
         "part": path("M214 192 Q202 92 258 70 Q330 48 374 90 Q398 122 386 192 Q380 158 368 138 Q316 136 270 100 Q240 128 230 158z", hs) + hi("M276 96 Q320 80 362 112"),
         "crew": path("M216 178 Q212 86 300 78 Q388 86 384 178 Q376 140 356 128 Q300 114 244 128 Q224 140 216 178z", hs) + hi("M256 104 Q300 92 344 104"), "tudung": ""}[hd]
    gl = '<g fill="rgba(255,255,255,.12)" stroke="#4a3210" stroke-width="6"><rect x="230" y="184" width="58" height="46" rx="18"/><rect x="312" y="184" width="58" height="46" rx="18"/><path d="M288 202 Q300 196 312 202 M230 200 L218 204 M370 200 L382 204" fill="none"/></g>' if q.get("glasses") else ""
    if hd == "tudung":
        back = path("M194 214 Q184 62 300 58 Q416 62 406 214 Q424 330 470 420 Q300 520 130 420 Q176 330 194 214z", "url(#%%td)"); front = path("M300 92 Q222 96 226 190 Q228 268 300 318 Q372 268 374 190 Q378 96 300 92z", "none", td[1], 16) + path("M206 300 Q300 400 398 296 M176 370 Q300 470 432 360", "none", td[2], 7, 'opacity=".6"')
        head = f'{face}{shade}{blush}{nose}{ey}{br}{mouth(mood)}{gl}{front}'; hb = back; neck = ""
    else: hb = ""; head = f'{ears}{face}{shade}{blush}{nose}{H}{ey}{br}{mouth(mood)}{gl}'
    al, ar = arm("L", L, sk, cl, long), arm("R", R, sk, cl, long)
    up = [x for x, pz in ((al, L), (ar, R)) if pz in ("head", "phone", "chin", "one", "thumb", "hold", "wave", "point", "give", "shrug")]; dn = [x for x, pz in ((al, L), (ar, R)) if pz in ("down", "back")]
    return f'<defs>{defs}</defs><g><g class="bd">{"".join(dn)}{body}{neck}</g><g class="hd">{hb}{head}</g>{"".join(up)}</g>'
def svg(inner, w, vb=(600, 760), rim="#f7e2ad", sty=""): return f'<svg viewBox="0 0 {vb[0]} {vb[1]}" width="{w}" height="{w*vb[1]/vb[0]:.0f}" style="overflow:visible;display:block;filter:drop-shadow(4px -3px 0 {rim}) drop-shadow(0 22px 26px rgba(0,0,0,.55));{sty}">{inner}</svg>'
# ---------- 3D gold icons (viewBox 0 0 200 200) ----------
GD, LT, DK = ("#fff3cf", "#e0b154", "#94652a"), ("#fffdf6", "#f3e9d2", "#cdbd97"), ("#4c4c57", "#26262d", "#0d0d11")
_D = lg("g", GD) + lg("gh", GD, 0, 0, 1, 0, st=(0, .5, 1)) + lg("w", LT) + lg("k", DK) + lg("r", ("#ff9aa7", "#d3233c", "#7d0e20")) + lg("n", ("#b8f5cf", "#3fb871", "#1c6c40")) + lg("t", ("#e8a765", "#b56a2f", "#6d3a14"))
_r = lambda x, y, w, h, f, rx=0, e="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {e}/>'
_c = lambda x, y, q, f, e="": f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {e}/>'
G, WH, KK, RR, NN = "url(#%%g)", "url(#%%w)", "url(#%%k)", "url(#%%r)", "url(#%%n)"
_ln = lambda y0, n, x0, x1, dy=22, col="#b9a98c", w=9: "".join(path(f"M{x0} {y0+k*dy} H{x1-(30 if k==n-1 else 0)}", "none", col, w) for k in range(n))
_gl = lambda d, w=6: path(d, "none", "#fffaf0", w, 'opacity=".75"')
ICON = {
 "bank": path("M100 10 L190 66 V80 H10 V66z", G) + _gl("M100 22 L30 66") + _c(100, 52, 14, KK) + _r(20, 80, 160, 12, "#94652a") + "".join(_r(30 + k * 40, 92, 22, 66, "url(#%%gh)", 3) + _r(26 + k * 40, 92, 30, 8, G, 2) + _r(26 + k * 40, 150, 30, 8, G, 2) for k in range(4)) + _r(18, 158, 164, 14, G, 3) + _r(6, 172, 188, 16, G, 4) + _gl("M14 178 H120", 3),
 "doc": path("M42 14 Q42 8 48 8 H120 L160 48 V186 Q160 192 154 192 H48 Q42 192 42 186z", WH) + path("M120 8 L160 48 H126 Q120 48 120 42z", "#c9b88f") + _r(60, 38, 44, 14, G, 5) + _ln(78, 5, 62, 142),
 "folder": path("M14 50 Q14 38 26 38 H76 L94 56 H174 Q186 56 186 68 V160 H14z", "#a87430") + path("M40 26 H150 V120 H40z", WH) + _ln(46, 3, 56, 134) + path("M8 84 Q6 72 18 72 H182 Q194 72 192 84 L182 170 Q180 182 168 182 H32 Q20 182 18 170z", G) + _gl("M22 82 H150") + _c(100, 126, 24, KK) + path("M88 126 l9 9 17-19", "none", "#f7e2ad", 8),
 "chat": path("M24 22 H150 Q166 22 166 38 V96 Q166 112 150 112 H84 L48 146 V112 H24 Q8 112 8 96 V38 Q8 22 24 22z", G) + _gl("M26 34 H130") + "".join(_c(54 + k * 33, 68, 10, KK) for k in range(3)) + path("M106 100 H178 Q192 100 192 114 V150 Q192 164 178 164 H172 V188 L146 164 H106 Q92 164 92 150 V114 Q92 100 106 100z", KK) + path("M118 122 H168 M118 142 H150", "none", "#f7e2ad", 8),
 "clock": _c(100, 100, 92, G) + _c(100, 100, 72, "#6b4a1a") + _c(100, 102, 70, WH) + "".join(f'<path d="M100 42 V52" stroke="#94652a" stroke-width="6" stroke-linecap="round" transform="rotate({a} 100 102)"/>' for a in range(0, 360, 30)) + '<g class="hh">' + path("M100 102 V66", "none", "#26262d", 11) + '</g><g class="mm">' + path("M100 102 V52", "none", "#a01228", 7) + "</g>" + _c(100, 102, 9, G) + _gl("M34 66 Q54 26 96 18"),
 "mag": _c(80, 80, 70, G) + _c(80, 80, 52, "#1d1a15") + _c(80, 80, 52, "rgba(255,246,222,.22)") + path("M46 74 a36 36 0 0 1 30-32", "none", "#fff", 9, 'opacity=".85"') + path("M134 134 L180 180", "none", "#0d0d11", 34) + path("M134 134 L180 180", "none", "url(#%%k)", 28) + path("M126 126 L138 138", "none", "#e0b154", 30),
 "key": path("M54 34 H146 Q166 34 166 54 V96 Q166 150 100 150 Q34 150 34 96 V54 Q34 34 54 34z", KK) + _r(62, 52, 76, 26, G, 9) + _r(62, 86, 34, 26, "#5b5b66", 8) + _r(104, 86, 34, 26, RR, 8) + _gl("M48 48 V90", 5) + '<circle cx="100" cy="172" r="19" fill="none" stroke="url(#%%g)" stroke-width="10"/>',
 "check": _c(100, 100, 92, NN) + _gl("M34 62 Q58 24 100 20", 7) + path("M56 104 L88 136 L146 70", "none", "#fff", 24),
 "alert": path("M100 12 Q110 12 116 22 L190 158 Q198 180 176 182 H24 Q2 180 10 158 L84 22 Q90 12 100 12z", RR) + _gl("M88 40 L34 142", 6) + path("M100 70 V120", "none", "#fff", 20) + _c(100, 150, 12, "#fff"),
 "teh": path("M46 44 H150 L138 184 Q136 192 128 192 H68 Q60 192 58 184z", "url(#%%t)") + path("M46 44 H150 L147 74 H49z", "#fbe8cb") + path("M148 72 Q190 76 180 118 Q172 144 142 142", "none", "#d9c9a4", 13) + "".join(_c(62 + k * 19, 48 + (k % 2) * 7, 11, "#fff6e4") for k in range(5)) + path("M80 30 Q70 16 82 4 M110 30 Q100 14 112 2", "none", "#fff6e4", 6, 'opacity=".6" class="stm"') + _gl("M66 92 L74 172", 7),
 "phone": _r(46, 6, 108, 188, KK, 22) + _r(56, 22, 88, 154, WH, 10) + _r(66, 36, 68, 30, G, 8) + _ln(86, 3, 70, 130, 20) + _r(66, 146, 68, 20, NN, 8) + _gl("M54 30 V120", 3),
}
def attach(Scene):
    def who(s, kind, x, y, w, at=0.0, L="down", R="down", mood="smile", enter="up", until=None, exit="fade", z=4, rim=None, flip=False, talk=False, snd=True, fade=.8, cut=1.0, idle=True, red=False):
        i = s.nid(); t = s.L(at); h = w * 760 / 600; rim = rim or ("#ff6a7b" if red else "#f7e2ad")
        s.h.append(f'<div id="{i}" class="fig" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;z-index:{z}"><div style="margin:-90px -90px 0;padding:90px 90px 0;-webkit-mask-image:linear-gradient(#000 {90+h*fade*cut:.0f}px,transparent {90+h*cut:.0f}px);mask-image:linear-gradient(#000 {90+h*fade*cut:.0f}px,transparent {90+h*cut:.0f}px);{"transform:scaleX(-1);" if flip else ""}">{svg(figure(kind, L, R, mood), w, rim=rim).replace("%%", i)}</div></div>')
        F = {"up": ("y:260,opacity:0,scale:.94", .42, "back.out(1.35)"), "left": ("x:-620,opacity:0,scale:1", .42, "power4.out"), "right": ("x:620,opacity:0,scale:1", .42, "power4.out"), "pop": ("scale:.4,opacity:0,y:60", .36, "back.out(1.8)"), "cut": ("opacity:1", .01, "none")}[enter]
        if enter != "cut": s.ft("#" + i, F[0] + ",transformOrigin:'50% 90%'", "x:0,y:0,scale:1,opacity:1", F[1], t, F[2]); snd and s.fx("whoosh-short", t, .26)
        elif t > 0: s.ft("#" + i, "opacity:0", "opacity:1", .01, t, "none")   # mood swap: hidden until its cue
        D = s.D - t
        if idle and D > .7:
            n = max(1, math.ceil((D - .4) / .75)); g = lambda sel, a, b, d, org, st=0.4: s.add(f'tl.fromTo("#{i} {sel}",{{{a}}},{{{b},duration:{d},yoyo:true,repeat:{max(1, math.ceil((D-st)/d))},ease:"sine.inOut",svgOrigin:"{org}",immediateRender:false}},{t+st:.3f});')
            g(".hd", "rotation:-1.6", "rotation:1.8", .8, "300 320", .1); g(".bd", "scaleY:1", "scaleY:1.012", .9, "300 760", .1)
            for q, pz in (("aL", L), ("aR", R)):
                sx = 154 if q == "aL" else 446; r = {"wave": 9, "head": 2.5, "one": 3.5, "thumb": 3, "point": 3, "give": 3.5, "shrug": 4, "phone": 1.5, "hold": 1.5}.get(pz, .8); g("." + q, f"rotation:{-r*.5}", f"rotation:{r}", .3 if pz == "wave" else .24 if pz == "head" else .55, f"{sx} 408", .3)
            if mood not in ("stress", "happy"):
                for b in [x for x in (.9, 2.6, 4.4) if x < D - .25]: s.add(f'tl.fromTo("#{i} .eye",{{scaleY:1}},{{scaleY:.08,duration:.07,yoyo:true,repeat:1,ease:"none",svgOrigin:"300 206",immediateRender:false}},{t+b:.3f});')
            if talk: s.add(f'tl.fromTo("#{i} .mth",{{scaleY:.35}},{{scaleY:1.15,duration:.13,yoyo:true,repeat:{max(1,int(D/.13)-3)},ease:"sine.inOut",svgOrigin:"300 274",immediateRender:false}},{t+.2:.3f});')
        if exit == "swap": s.add(f'tl.set("#{i}",{{opacity:0}},{s.L(until):.3f});')   # instant change of mood, no ghost hands
        else: s.out("#" + i, until, exit)
        return i
    def obj(s, name, x, y, w, at=0.0, enter="pop", until=None, exit="fade", z=6, rot=0, bob=8, snd="pop", vol=.32, spin=False, css=""):
        i = s.nid(); t = s.L(at); ex = max(2, w * .018)
        s.h.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px;z-index:{z};{css}"><div id="{i}b"><svg viewBox="0 0 200 200" width="{w}" height="{w}" style="overflow:visible;display:block;filter:drop-shadow(0 {ex:.1f}px 0 #7a5420) drop-shadow(0 {ex:.1f}px 0 #4a3210) drop-shadow(0 {w*.1:.0f}px {w*.09:.0f}px rgba(0,0,0,.55))"><defs>{_D}</defs>{ICON[name]}</svg></div></div>'.replace("%%", i))
        F = {"pop": ("scale:.2,opacity:0", "back.out(2)", .36), "slam": ("scale:2.4,opacity:0", "power4.in", .22), "left": ("x:-700,opacity:0", "power4.out", .4), "right": ("x:700,opacity:0", "power4.out", .4), "up": ("y:300,opacity:0", "power4.out", .4), "down": ("y:-500,opacity:0", "bounce.out", .5), "flip": ("rotationY:-180,opacity:0,scale:.5", "back.out(1.4)", .5)}[enter]
        s.ft("#" + i, F[0] + f",rotation:{rot-14 if enter in ('pop','down') else rot}", f"x:0,y:0,scale:1,rotationY:0,opacity:1,rotation:{rot}", F[2], t, F[1]); snd and s.fx(snd, t, vol)
        if bob and s.D - t > .8: s.add(f'tl.fromTo("#{i}b",{{y:0}},{{y:{-bob},duration:.8,yoyo:true,repeat:{max(1, math.ceil((s.D-t)/.8))},ease:"sine.inOut",immediateRender:false}},{t+.3:.3f});')
        if name == "clock": s.add(f'tl.fromTo("#{i} .mm",{{rotation:0}},{{rotation:{max(1,round(s.D-t))*300},duration:{max(.4,s.D-t):.2f},ease:"none",svgOrigin:"100 102"}},{t});tl.fromTo("#{i} .hh",{{rotation:0}},{{rotation:{max(1,round(s.D-t))*40},duration:{max(.4,s.D-t):.2f},ease:"none",svgOrigin:"100 102"}},{t});')
        s.out("#" + i, until, exit); return i
    Scene.who, Scene.obj = who, obj
if __name__ == "__main__":  # style sheet: python3 _kit/figures.py out.html
    import sys
    cells = [("sa", "hold", "one", "smile"), ("sa", "down", "thumb", "happy"), ("sa", "down", "point", "talk"), ("kau", "head", "head", "stress"), ("kau", "shrug", "shrug", "worry"), ("kau", "down", "wave", "happy"), ("bank", "hold", "chin", "calm"), ("bank", "shrug", "shrug", "shock"), ("sa1", "down", "wave", "talk"), ("sa2", "down", "phone", "smile"), ("sa3", "wave", "down", "happy"), ("sa4", "down", "one", "talk"), ("sa5", "give", "give", "smile")]
    h = "".join(f'<div style="width:330px;height:440px;padding:20px 45px">{svg(figure(k, l, r, m), 270, rim="#ff6a7b" if k[-1].isdigit() else "#f7e2ad").replace("%%", f"f{j}")}</div>' for j, (k, l, r, m) in enumerate(cells))
    h += "".join(f'<div style="width:190px;padding:20px"><svg viewBox="0 0 200 200" width="150" height="150" style="overflow:visible;filter:drop-shadow(0 3px 0 #7a5420) drop-shadow(0 3px 0 #4a3210)"><defs>{_D}</defs>{v}</svg></div>'.replace("%%", f"i{n}") for n, v in ICON.items())
    open(sys.argv[1], "w").write(f'<body style="margin:0;background:radial-gradient(#3a2c14,#0b0b0d);display:flex;flex-wrap:wrap;width:2160px;font-family:Montserrat">{h}</body>')
