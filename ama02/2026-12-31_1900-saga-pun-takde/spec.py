import json, os
KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"
BGM = "ads_drive.mp3"; OUTRO = ("PROTON AMA02: 3 BENDA DARI TEASER", "#SalamAutomobile")
GOLD = ["ama02", "adaptive", "cruise", "360", "cakera", "komen", "bio"]; RED = ["takde", "dram"]
CR = "Video: Proton (@protoncarsofficial)"
NOTE = [(7, 8, CR), (9, 30, "Gambar rajah ialah ilustrasi. Rujukan: video teaser Proton."), (31, 35, CR), (36, 40, "Gambar brek ialah ilustrasi, bukan komponen sebenar AMA02."), (41, 52, CR), (53, None, "Spesifikasi, varian & harga AMA02 belum diumumkan Proton.")]
X, Y, Wd, Hh = 50, 490, 980, 530
def cam():  # 360 view: car from above in a screen, four camera zones
    zone = "".join(f'<path id="%%z{k}" d="M270 235 L{a} L{b} Z" fill="rgba(243,220,164,.34)" stroke="#f3dca4" stroke-width="3"/>' for k, (a, b) in enumerate((("110 40", "430 40"), ("500 90", "500 380"), ("430 430", "110 430"), ("40 380", "40 90"))))
    return f'''<svg viewBox="0 0 540 470" width="100%" height="100%"><rect x="6" y="6" width="528" height="458" rx="30" fill="#0b0d12" stroke="#e2b868" stroke-width="6"/><g stroke="rgba(255,255,255,.12)" stroke-width="3"><path d="M60 20V450M480 20V450"/></g>{zone}
<g transform="translate(270 235)"><rect x="-62" y="-122" width="124" height="244" rx="44" fill="#e9ecf2"/><path d="M-46 -58Q0 -84 46 -58L38 -22H-38Z" fill="#1d2430"/><path d="M-38 66H38L44 92Q0 106 -44 92Z" fill="#1d2430"/><rect x="-40" y="-14" width="80" height="72" rx="12" fill="#cfd5df"/><path d="M-62 -44l-18 10v12l18-4zM62 -44l18 10v12l-18-4z" fill="#b9bfcc"/><g fill="#d1203a"><circle cx="0" cy="-116" r="10"/><circle cx="0" cy="116" r="10"/><circle cx="-70" cy="-30" r="10"/><circle cx="70" cy="-30" r="10"/></g></g></svg>'''
WHEEL = '''<svg viewBox="0 0 600 600" width="100%" height="100%"><defs><linearGradient id="wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4d57"/><stop offset="1" stop-color="#17181d"/></linearGradient></defs>
<path d="M300 22a278 278 0 1 0 .1 0zM300 78a222 222 0 1 1-.1 0z" fill="url(#wg)" fill-rule="evenodd" stroke="#e2b868" stroke-width="4"/>
<path d="M86 262Q190 212 300 212T514 262L506 356Q420 340 396 392L352 520H248L204 392Q180 340 94 356Z" fill="#24262d" stroke="#5b5e69" stroke-width="4"/>
<circle cx="300" cy="312" r="84" fill="#1a1c22" stroke="#7a7d88" stroke-width="4"/><rect x="432" y="272" width="66" height="60" rx="16" fill="#34373f"/>
<rect id="%%hb" x="96" y="262" width="120" height="86" rx="22" fill="#f7e2ad" stroke="#fff" stroke-width="5"/>
<g fill="none" stroke="#1b1407" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M126 322a30 30 0 1 1 58 0"/><path d="M155 316l15-20"/></g></svg>'''
def lead(): return '''<svg viewBox="0 0 900 560" width="100%" height="100%"><path d="M330 60H570L880 560H20Z" fill="#1a1c22"/><path d="M330 60L20 560M570 60L880 560" stroke="#f3dca4" stroke-width="7"/>
<g id="%%b"><path id="%%b0" d="M242 470H658L694 528H206Z" fill="#e0b766"/><path id="%%b1" d="M276 398H624L650 446H250Z" fill="#ecc97f"/><path id="%%b2" d="M306 334H594L615 376H285Z" fill="#f7e2ad"/></g>
<g id="%%c"><ellipse cx="450" cy="300" rx="150" ry="16" fill="rgba(0,0,0,.55)"/><rect x="330" y="252" width="38" height="50" rx="10" fill="#08090b"/><rect x="532" y="252" width="38" height="50" rx="10" fill="#08090b"/><path d="M352 170L376 96Q450 84 524 96L548 170Z" fill="#2b3040"/><path d="M322 182Q324 162 352 160H548Q576 162 578 182V268Q578 280 564 280H336Q322 280 322 268Z" fill="#dfe3ea"/><rect x="334" y="184" width="58" height="26" rx="9" fill="#ff3b52"/><rect x="508" y="184" width="58" height="26" rx="9" fill="#ff3b52"/><rect x="406" y="216" width="88" height="30" rx="5" fill="#fff" stroke="#8d94a3" stroke-width="3"/></g></svg>'''
DRUM = '''<svg viewBox="0 0 400 400" width="100%" height="100%"><defs><radialGradient id="dg" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#9a9da6"/><stop offset=".6" stop-color="#5a5d66"/><stop offset="1" stop-color="#2b2d33"/></radialGradient></defs><circle cx="200" cy="200" r="180" fill="url(#dg)" stroke="#c9ccd4" stroke-width="5"/><circle cx="200" cy="200" r="150" fill="none" stroke="#3a3c43" stroke-width="7"/><circle cx="200" cy="200" r="66" fill="#6d707a" stroke="#2f3137" stroke-width="7"/><circle cx="200" cy="200" r="26" fill="#2f3137"/><g fill="#d5d8df" stroke="#2f3137" stroke-width="4"><circle cx="200" cy="106" r="13"/><circle cx="294" cy="200" r="13"/><circle cx="200" cy="294" r="13"/><circle cx="106" cy="200" r="13"/></g></svg>'''
def num(s, n, title, at): s.el(f'<div style="width:112px;height:112px;border-radius:30px;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);display:flex;align-items:center;justify-content:center;font-size:78px;font-weight:900;color:#1b1407">{n}</div>', 70, 292, at=0.0, fx="pop"); s.txt(title, 306, 84, at, "left", x=205, w=820, align="left")
def panel(s, y, h, gold, at, x=60, w=960): s.el("", x, y, w, h, at, "up", css=f'border-radius:34px;border:3px solid {"rgba(226,184,104,.95)" if gold else "rgba(255,90,110,.75)"};background:linear-gradient(180deg,{"rgba(44,34,16,.96),rgba(17,14,9,.97)" if gold else "rgba(44,14,20,.96),rgba(18,8,11,.97)"})', z=3, snd="whoosh-short", vol=.25)
def build(A):
    FT = []
    def clip(s, src, at, d, rings=()): t = round(s.s0 + s.L(at), 3); FT.append(dict(src=src, t=t, d=round(d, 3), x=X, y=Y, w=Wd, h=Hh, rings=[dict(r, t=round(s.s0 + s.L(r["t"]), 3)) for r in rings]))
    s = A.scene(0)                                                              # HOOK
    s.stage(y=1010, halo=(540, 780, 1100), tone="red"); s.txt("SAGA *PALING MAHAL*", 300, 92, 0.0, "in"); s.txt("PUN TAKDE BENDA NI", 405, 96, 4, "slam", cls="rbox")
    s.car("saga-ruby-red", 70, 590, 940, 0.0, "cut", sweep=.4); s.tw = [q.replace("{opacity:0},{opacity:1,duration:0.01", "{opacity:1},{opacity:1,duration:0.01") for q in s.tw]; s.zoom(4, 1.06, .3)
    s = A.scene(7, "flash")                                                     # AMA02 ADA
    s.stage(y=1080, halo=(540, 760, 1200)); s.txt("*AMA02* ADA!", 330, 150, 0.0, "slam"); a = 1.28; clip(s, "lampu", 0.0, a); clip(s, "dekat", a, s.D - a); s.flash(a, .5); s.fx("whoosh-short", a, .3)
    s.pill("3 BENDA DARI TEASER", 270, 1075, 8, "eye", frm="up", size=38)
    s = A.scene(9, "slash")                                                     # 1 STEERING
    s.stage(y=1080, halo=(540, 760, 1050)); num(s, 1, "BUTANG *STERENG*", 10)
    w = s.el(WHEEL, 250, 480, 580, 580, 0.05, "pop", z=4); s.add(f'tl.fromTo("#{w}hb",{{opacity:1}},{{opacity:.35,duration:.28,yoyo:true,repeat:{max(3, int((s.D-1)/.28))},ease:"sine.inOut"}},.9);')
    s.txt("ADAPTIVE CRUISE", 1095, 76, 15, "slam", cls="box")
    s = A.scene(17, "whip")                                                     # ACC
    s.stage(y=1080, halo=(540, 760, 1050), grid=False); num(s, 1, "JAGA *JARAK* SENDIRI", 0.05)
    w = s.el(lead(), 90, 470, 900, 560, 0.0, "fade", z=4, snd=None); s.add(f'tl.fromTo("#{w}c",{{y:-26,scale:.9,transformOrigin:"50% 100%"}},{{y:8,scale:1,duration:{s.D/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    for k in range(3): s.add(f'tl.fromTo("#{w}b{k}",{{opacity:.15}},{{opacity:1,duration:.22,repeat:{int(s.D/.62)},repeatDelay:.4,ease:"power2.out"}},{.08+k*.13:.2f});')
    s.txt("KERETA DEPAN PERLAHAN, KAU PUN PERLAHAN", 1098, 40, 19, "up")
    s = A.scene(23, "slash")                                                    # 2 CAMERA 360
    s.stage(y=1080, halo=(540, 760, 1050)); num(s, 2, "KAMERA *360*", 24)
    panel(s, 450, 410, True, 0.0); w = s.el(cam(), 90, 470, 425, 370, 0.1, "pop", z=5)
    for k in range(4): s.add(f'tl.fromTo("#{w}z{k}",{{opacity:.12}},{{opacity:1,duration:.3,repeat:{int(s.D/1.2)},repeatDelay:.9,ease:"power2.out"}},{.4+k*.3:.2f});')
    s.txt("AMA02", 530, 56, 0.15, "left", x=545, w=460, align="left"); s.txt("*360°*", 600, 150, 25, "slam", x=545, w=450, align="left")
    panel(s, 885, 300, False, 26); s.photo("f-saga-cam", 90, 908, 425, 254, 26, frm="small", zoom=1.3, pos="50% 38%", z=5)
    s.txt("SAGA", 925, 50, 26, "left", x=545, w=460, align="left"); s.txt("KAMERA|!BELAKANG! JE", 995, 62, 29, "slam", x=545, w=450, align="left")
    s = A.scene(31, "slash")                                                    # 3 BRAKE footage
    s.stage(y=1080, halo=(540, 760, 1200)); num(s, 3, "BREK *BELAKANG*", 32); clip(s, "merah", 0.0, s.D, [dict(cx=X + 105, cy=Y + 382, r=92, t=33)])
    s.txt("NAMPAK MACAM *CAKERA*", 1080, 66, 34, "up")
    s = A.scene(36, "flash")                                                    # disc vs drum
    s.stage(y=1080, halo=(540, 760, 1050)); num(s, 3, "BREK *BELAKANG*", 0.0)
    panel(s, 460, 690, True, 0.0, 60, 470); s.el(f'<img src="{ASSET("img", KIT + "objs/brake_disc.png")}" alt="" style="width:100%" />', 75, 580, 440, at=0.05, fx="pop", z=5)
    s.txt("AMA02", 490, 54, 0.0, "fade", x=60, w=470, snd=False); s.txt("*CAKERA*", 1030, 78, 0.0, "slam", x=70, w=450)
    panel(s, 460, 690, False, 37, 550, 470); w = s.el(DRUM, 605, 590, 360, 360, 37, "pop", z=5); s.txt("SAGA", 490, 54, 37, "fade", x=550, w=470, snd=False); s.txt("!DRAM!", 1030, 78, 40, "slam", x=560, w=450)
    s = A.scene(41, "slash")                                                    # SOURCE
    s.stage(y=1080, halo=(540, 760, 1200)); s.txt("DARI *TEASER PROTON*", 330, 90, 0.05, "slam"); a = s.L(44); clip(s, "kuning", 0.0, a); clip(s, "trek", a, s.D - a); s.flash(a, .4)
    s.txt("BUKAN KHABAR ANGIN", 1080, 58, 45, "up")
    s = A.scene(47, "flash")
    s.stage(y=1080, halo=(540, 760, 1200)); s.txt("VARIAN MANA DAPAT?", 330, 90, 0.05, "slam"); a = 1.35; clip(s, "sisi", 0.0, a); clip(s, "redah", a, s.D - a); s.flash(a, .4)
    s.txt("BELUM DIUMUMKAN", 1075, 66, 51, "pop", cls="rbox")
    s = A.scene(53, "zoom")                                                     # PRICE
    s.stage(y=1000, halo=(540, 760, 1200)); s.txt("HARGA?", 285, 96, 0.0, "slam"); s.txt("*RM??,???*", 390, 200, 55, "slam"); s.car("ama02", 90, 640, 900, 0.05, "left", sweep=1.0); s.txt("KOMEN TEKAAN KAU", 1080, 78, 59, "pop", cls="box")
    s = A.scene(60, "slash"); s.cta("ama02", 66, 67, 68, 66, (69, .1), kicker="UPDATE HARGA AMA02", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("MODEL IDAMAN", "Proton AMA02"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="ROGER AKU DULU", form="Update harga AMA02"); s.txt("NAK AKU *ROGER*", 370, 112, 60, "slam", until=66); s.txt("BILA HARGA KELUAR?", 500, 76, 63, "up", until=66)
    json.dump(FT, open(os.path.join(os.environ["PRJ"], "footage.json"), "w"))
COVER = dict(title="Saga Pun Takde", pill="AMA02 ADA!", sub="3 Benda Dari Teaser", objs=[dict(img=KIT + "ads/cars/ama02.webp", x=60, y=860, w=960, h=382)])
