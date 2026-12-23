import os
BGM = "ads_drive.mp3"
OUTRO = ("WEBSITE BARU DAH SIAP", "#SalamAutomobile")
GOLD = ["website", "showroom", "3d", "kuning", "beza", "gaji", "ngam", "percuma", "bio", "deposit"]
RED = []
NOTE = [(6, 57, "Rakaman sebenar website Salam Automobile. Angka ialah anggaran, tertakluk kepada bank & profil.")]
D = "/home/user/Vid-Claude-Application-kereta/konten-2minggu/web01-website-baru/shots/x-"
G = "border-radius:40px;border:4px solid rgba(226,184,104,.95);box-shadow:0 0 0 8px #1b1b20,0 34px 80px rgba(0,0,0,.7),0 0 80px rgba(212,168,86,.3);overflow:hidden;background:#0d0d10"
HAND = '<svg viewBox="0 0 48 48" width="118" height="118" style="display:block;filter:drop-shadow(0 8px 12px rgba(0,0,0,.6))"><path d="M17 5c2 0 3.500 1.500 3.500 3.500V21l1.500-.3c1-.2 2 .2 2.600 1l.4.6 1.600-.4c1.200-.3 2.400.2 3 1.200l.3.6 1.200-.2c2-.3 3.900 1.200 3.900 3.300V33c0 6-4.500 11-10.500 11h-2c-3.500 0-6.700-1.700-8.700-4.600L7.600 30.500c-1-1.500-.5-3.500 1-4.400 1.300-.8 3-.5 4 .6l.9 1V8.500C13.500 6.500 15 5 17 5z" fill="#fff" stroke="#1b1407" stroke-width="1.800"/></svg>'
def im(k, st=""): return f'<img src="{ASSET("img", D + k + ".webp")}" alt="" style="position:absolute;left:0;top:0;width:100%;height:auto;{st}" />'
def frames(s, i, keys, cues):                        # tukar gambar ikut masa (gambar 0 sentiasa di bawah)
    for k, c in zip(keys, cues): s.add(f'tl.set("#{i}-{k}",{{opacity:1}},{s.L(c)});')
def stack(ids): return "".join(f'<div id="%%-{k}" style="position:absolute;inset:0;opacity:{0 if n else 1}">{im(k)}</div>' for n, k in enumerate(ids))
def hand(s, x, y, at, until=None): return s.el(HAND, x - 42, y - 10, 118, 118, at, "up", until=until, snd=None, z=12)
def tap(s, h, x, y, at):
    t = s.L(at); s.add(f'tl.fromTo("#{h} svg",{{scale:1}},{{scale:.78,duration:.09,yoyo:true,repeat:1,transformOrigin:"35% 10%",immediateRender:false}},{t:.3f});'); s.fx("click-soft", at, .8)
    q = s.nid(); s.h.append(f'<div class="ringx" id="{q}" style="left:{x-70}px;top:{y-70}px;width:140px;height:140px;opacity:0;z-index:11"></div>'); s.add(f'tl.fromTo("#{q}",{{scale:.2,opacity:1}},{{scale:1.5,opacity:0,duration:.42,ease:"power2.out",immediateRender:false}},{t:.3f});')
def build(A):
    s = A.scene(0)                                   # HOOK: telefon + kereta keluar dari skrin
    s.stage(y=1150, halo=(540, 800, 1250)); s.back("BARU", 520, 380)
    s.txt("WEBSITE KAMI", 252, 126, 0.0, "in"); s.txt("BERUBAH HABIS!", 396, 122, 4, "slam", cls="box", rot=-3)
    p = s.el(im("home"), 322, 590, 436, 640, 0.0, "cut", css=G + ";border-bottom:0;border-radius:56px 56px 0 0;-webkit-mask-image:linear-gradient(180deg,#000 82%,rgba(0,0,0,0));mask-image:linear-gradient(180deg,#000 82%,rgba(0,0,0,0))", snd=None, z=3)
    s.add(f'tl.fromTo("#{p}",{{y:170,scale:.94}},{{y:0,scale:1,duration:.55,ease:"power4.out"}},0);tl.fromTo("#{p} img",{{y:0}},{{y:-40,duration:{s.D},ease:"none"}},0);')
    s.car("saga-ruby-red", 40, 800, 1000, 4, "zoom", sweep=.45, z=6); s.burst(540, 960, (4, .28), 480); s.shake((4, .24), 14); s.fx("sparkle", (5, 0), .2)
    s = A.scene(6, "zoom")                           # showroom 3D: tukar model & warna
    s.stage(y=1170, halo=(540, 800, 1200)); s.txt("SHOWROOM *3D*", 284, 112, 10, "slam", until=12); s.txt("TUKAR *MODEL*", 284, 112, 12, "slam", until=14); s.txt("TUKAR *WARNA*", 284, 112, 14, "slam")
    ks = ("u-saga0", "u-m1", "u-m3", "u-p0", "u-saga1", "u-saga4"); c = s.el(f'<div id="%%w" style="position:absolute;left:0;top:0;width:100%;height:888px">{stack(ks)}</div>'.replace("%%w", "%%-w"), 230, 418, 620, 800, .05, "up", css=G, snd="whoosh-short")
    frames(s, c, ks[1:], ((12, .12), (13, .0), (13, .3), (14, .15), (15, .1))); s.add(f'tl.to("#{c}-w",{{y:-84,duration:.25,ease:"power3.out"}},{s.L((14, 0)):.3f});')
    for q in ((12, .12), (13, .0), (13, .3)): s.flash(q, .22); s.fx("whoosh-short", q, .34)
    h = hand(s, 800, 812, 11, until=14); [tap(s, h, 800, 812, q) for q in ((12, .06), (12, .36), (13, .24))]
    h = hand(s, 585, 1172, (14, -.02)); tap(s, h, 585, 1172, (14, .12)); s.to(f"#{h}", "x:208", .18, s.L((15, -.1))); tap(s, h, 793, 1172, (15, .06)); s.fx("pop", (15, .1), .4)
    s = A.scene(16, "whip")                          # banding varian: tarik garisan kuning
    s.stage(y=1170, halo=(540, 800, 1200)); s.txt("PILIH VARIAN MANA?", 288, 100, 17, "slam", until=22); s.txt("TARIK *GARISAN* NI", 288, 104, 22, "slam", until=26); s.txt("NAMPAK *BEZA* DIA", 288, 108, 26, "slam")
    X = lambda p: (2 + 3.8 * p) * 800 / 384
    b = s.el(f'{im("c-14")}<div id="%%-o" style="position:absolute;inset:0">{im("c-86")}</div><div id="%%-l" style="position:absolute;left:0;top:133px;width:0;height:527px"><div style="position:absolute;left:-4px;top:0;width:8px;height:527px;background:#ffcb5c"></div><div style="position:absolute;left:-62px;top:202px;width:124px;height:124px;border-radius:50%;background:linear-gradient(180deg,#ffdf94,#f5b13a);border:7px solid #8d8a86;box-sizing:border-box;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="66" height="66" fill="none" stroke="#17130b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/></svg></div></div>', 140, 430, 800, 754, .05, "up", css=G, snd="whoosh-short")
    clip = lambda p: f'clipPath:"inset(0px {800 - X(p):.1f}px 0px 0px)"'
    s.add(f'tl.set("#{b}-o",{{{clip(50)}}},0);tl.set("#{b}-l",{{x:{X(50):.1f}}},0);'); h = hand(s, 140 + X(50), 866, 21, until=(28, -.05)); prev = 50
    for p, a, z in ((79, (22, .05), (23, .25)), (22, (23, .3), (25, .0)), (66, (25, .05), (26, 0)), (24, (26, .05), (27, .25))):
        t0, t1 = s.L(a), s.L(z); d = max(.25, t1 - t0)
        s.add(f'tl.fromTo("#{b}-o",{{{clip(prev)}}},{{{clip(p)},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{t0:.3f});tl.fromTo("#{b}-l",{{x:{X(prev):.1f}}},{{x:{X(p):.1f},duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{t0:.3f});tl.to("#{h}",{{x:{X(p) - X(50):.1f},duration:{d:.3f},ease:"sine.inOut"}},{t0:.3f});'); s.fx("whoosh-short", a, .22); prev = p
    s.fx("click-soft", (22, 0), .8)
    q = s.el(im("spek"), 140, 430, 800, 754, (28, -.05), "right", css=G, snd="whoosh-short", z=8); s.add(f'tl.fromTo("#{q} img",{{y:0}},{{y:-60,duration:.9,ease:"sine.out"}},{s.L((28, .1)):.3f});'); s.fx("ping", 29, .3)
    s = A.scene(30, "slash")                         # kira ansuran: laras deposit
    s.stage(y=1170, halo=(540, 800, 1200)); s.txt("BULANAN *BERAPA?*", 288, 106, 31, "slam", until=33); s.txt("PILIH *KERETA*", 288, 108, 33, "slam", until=35); s.txt("LARAS *DEPOSIT*", 288, 108, 35, "slam", until=37); s.txt("SIAP *KIRA!*", 280, 122, 37, "slam")
    V = (10, 14, 18, 22, 26, 30); t = s.el(stack([f"t{v}" for v in V]), 100, 414, 880, 322, (32, .1), "right", css=G + ";border-radius:30px", snd="whoosh-short"); r = s.el(stack([f"r{v}" for v in V]), 202, 762, 676, 464, 33, "up", css=G + ";border-radius:30px", snd="whoosh-short")
    a0, a1 = s.L((35, .1)), s.L((37, -.12))
    for n, v in enumerate(V[1:]): q = round(a0 + (a1 - a0) * (n + 1) / 5, 3); frames(s, t, [f"t{v}"], [q]); frames(s, r, [f"r{v}"], [q]); s.fx("key-press", q, .7)
    h = hand(s, 302, 652, 34); s.add(f'tl.to("#{h}",{{x:312,duration:{a1-a0:.3f},ease:"none"}},{a0:.3f});'); tap(s, h, 302, 652, (35, 0))
    s.add(f'tl.fromTo("#{r}",{{scale:1}},{{scale:1.07,duration:.16,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{s.L(37):.3f});'); s.burst(540, 1080, 37, 380); s.fx("cash", 37, .4)
    s = A.scene(39, "whipl")                         # ikut gaji
    s.stage(y=1170, halo=(540, 800, 1200)); s.txt("MASUKKAN *GAJI*", 288, 108, 40, "slam", until=44); s.txt("KERETA YANG *NGAM*", 288, 100, 44, "slam")
    ks = ("g-0", "g-2500"); g = s.el(stack(ks), 110, 412, 860, 808, .05, "up", css=G, snd="whoosh-short"); frames(s, g, ks[1:], ((41, .0),))
    h = hand(s, 492, 824, (39, .25), until=(43, .1)); tap(s, h, 492, 824, (40, .6)); s.fx("ping", (41, .1), .35); s.burst(330, 1170, (42, 0), 300)
    q = s.el(im("glist"), 110, 412, 860, 808, 44, "up", css=G, snd="whoosh-short", z=8); s.add(f'tl.fromTo("#{q} img",{{y:0}},{{y:-600,duration:{s.D - s.L(44) - .35:.3f},ease:"power2.inOut"}},{s.L(44) + .3:.3f});'); s.fx("sparkle", 48, .2)
    s = A.scene(49, "slash")                         # Proton + Perodua, satu website
    s.stage(y=1080, halo=(540, 700, 1250)); s.txt("PROTON *ADA*", 282, 116, 49, "slam", x=40, w=1000); s.car("s70-marine-blue", 0, 372, 700, .05, "left", z=3); s.txt("PERODUA *ADA*", 664, 108, 51, "slam"); s.car("ativa-pearl-delima-red", 400, 764, 660, 51, "right", z=4)
    s.el(f'<div style="position:absolute;left:26px;top:22px">{ICO("search", 92)}</div><div style="position:absolute;left:142px;top:14px;font-size:26px;font-weight:800;letter-spacing:.14em;color:#8a6a2c">SEMUA DALAM SATU WEBSITE</div><div style="position:absolute;left:142px;top:52px;font-size:50px;font-weight:900;color:#17130b;letter-spacing:-.02em;white-space:nowrap">SalamAutomobile.github.io</div>', 70, 1072, 940, 136, 54, "up", css="border-radius:34px;background:linear-gradient(180deg,#fffaf0,#f1e6cf);box-shadow:0 24px 60px rgba(0,0,0,.65),0 0 0 4px rgba(226,184,104,.9)", z=9); s.fx("impact-bass-1", 56, .4); s.burst(540, 1150, 56, 420)
    s = A.scene(58, "flash"); s.cta("saga-ruby-red", 58, 59, 60, 62, 64, kicker="WEBSITE BARU DAH SIAP", l2="*KAT BIO*", btn="CUBA SENDIRI", foot="LINK KAT BIO", shot=D + "home.webp")
COVER = dict(title='Website Baru Siap!', pill='Showroom 3D', sub='Kira Bulanan Ikut Gaji', objs=[dict(img="/home/user/Vid-Claude-Application-kereta/konten-2minggu/web01-website-baru/shots/cover-obj.png", x=44, y=672, w=1000, h=600)])
