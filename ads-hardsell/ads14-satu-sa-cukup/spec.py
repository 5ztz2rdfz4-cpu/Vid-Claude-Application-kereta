BGM = "ads_tense.mp3"
OUTRO = ("SATU SA DAH CUKUP", "#SalamAutomobile")
GOLD = ["satu", "cukup.", "percuma.", "sekarang.", "susun.", "follow", "up."]
RED = ["jangan", "bertindih!", "serabut!", "serentak!", "lima-lima"]
NOTE = [(17, 30, "Rekod permohonan pinjaman dipaparkan dalam laporan CCRIS (Bank Negara Malaysia)."), (37, None, "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank.")]
P = '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 3.500-8 8-8s8 3 8 8"/>'
def who(n, d, tone="gold"):                          # avatar bulat SA + label
    c = ("linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d)", "#1b1407") if tone == "gold" else ("linear-gradient(180deg,#ff7a8a,#c81d36 60%,#8f0f22)", "#fff")
    return f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{c[0]};display:flex;align-items:center;justify-content:center;box-shadow:0 14px 34px rgba(0,0,0,.55)"><svg viewBox="0 0 24 24" width="{d*.62:.0f}" height="{d*.62:.0f}" fill="none" stroke="{c[1]}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round">{P}</svg></div><div style="width:{d}px;text-align:center;font-size:{d*.3:.0f}px;font-weight:900;margin-top:10px;white-space:nowrap;display:flex;justify-content:center">{n}</div>'
def build(A):
    s = A.scene(0)                                   # HOOK: telefon penuh mesej 5 SA
    s.stage(y=1120, tone="red", halo=(540, 700, 1250))
    s.txt("!JANGAN! SUBMIT", 250, 118, 0.0, "in"); s.txt("BANYAK SA", 376, 158, 2, "slam", cls="rbox", rot=-3); s.txt("SERENTAK!", 584, 128, 6, "slam")
    for k in range(5):
        s.el(f'<div style="position:absolute;left:22px;top:17px;width:66px;height:66px;border-radius:50%;background:linear-gradient(180deg,#ff7a8a,#c81d36 60%,#8f0f22);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="42" height="42" fill="none" stroke="#fff" stroke-width="2.300" stroke-linecap="round">{P}</svg></div><div style="position:absolute;left:110px;top:13px;font-size:32px;font-weight:900;color:#17171b">SA {k+1}</div><div style="position:absolute;left:110px;top:52px;font-size:30px;font-weight:700;color:#55555e">Loan kau dah submit!</div><div style="position:absolute;right:26px;top:16px;font-size:24px;font-weight:700;color:#9a9aa4">sekarang</div>', 110 + (k % 2) * 40, 730 + k * 95, 820, 100, .0 + k * .4, "cut" if k == 0 else "left" if k % 2 else "right", cls="", css="border-radius:26px;background:linear-gradient(180deg,#fff,#e9e6df);box-shadow:0 18px 40px rgba(0,0,0,.55)", snd="pop", z=4 + k)
    s.shake(.1, 14); s.fx("impact-bass-2", .05, .55); s.fx("wrong", (6, .1), .3)
    s = A.scene(7, "whip")                           # 1 dokumen -> 5 SA
    s.stage(y=1150, tone="red"); s.txt("BAGI KAT *LIMA* SA?", 292, 88, 7, "slam", until=13); s.txt("!LIMA-LIMA! HANTAR", 292, 92, 13, "slam")
    X = (150, 345, 540, 735, 930)
    ln = "".join(f'<path class="wl" d="M540 700C540 800 {x} 780 {x} 868" fill="none" stroke="#ff5a6e" stroke-width="7" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>' for x in X)
    w = s.html(f'<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:3">{ln}</svg>')
    s.add(f'tl.fromTo("#{w} .wl",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:.3,ease:"power2.out",stagger:.09}},{s.L((11, -.1)):.3f});')
    s.el('<div style="position:absolute;left:0;right:0;top:0;height:64px;border-radius:22px 22px 0 0;background:linear-gradient(180deg,#e0b766,#b9883d)"></div><div style="position:absolute;left:0;right:0;top:14px;text-align:center;font-size:30px;font-weight:900;color:#1b1407">DOKUMEN KAU</div>' + "".join(f'<div style="position:absolute;left:28px;top:{92+q*44}px;width:{(200,236,170,220)[q]}px;height:16px;border-radius:8px;background:#c9c4b8"></div>' for q in range(4)), 390, 424, 300, 276, (9, -.05), "pop", css="border-radius:22px;background:#f7f3ea;box-shadow:0 24px 60px rgba(0,0,0,.6)")
    for k, x in enumerate(X):
        s.el(who(f"SA {k+1}", 150, "red"), x - 75, 868, 150, 210, (11, .05 + k * .11), "pop"); i = s.el('<div style="font-size:26px;font-weight:900;color:#17171b;text-align:center;line-height:54px">NAMA KAU</div>', x - 84, 1100, 168, 54, (14, -.1 + k * .11), "up", css="border-radius:14px;background:#f7f3ea;box-shadow:0 10px 24px rgba(0,0,0,.5)", snd="key-press")
    s.zoom(16, 1.04)
    s = A.scene(17, "slash")                         # bank yang sama, nama bertindih
    s.stage(y=1150, tone="red"); s.txt("BANK YANG *SAMA*", 292, 100, 17, "slam", until=20); s.txt("NAMA YANG !SAMA!", 292, 100, 20, "slam")
    s.el(ICO("bank", 250), 415, 424, 250, 250, .05, "pop"); s.txt("BANK A", 694, 58, .1, "up", snd=False)
    for k in range(5):
        r = (-7, 5, -3, 7, -2)[k]
        s.el(f'<div style="position:absolute;left:30px;top:26px">{ICO("doc", 100)}</div><div style="position:absolute;left:156px;top:26px;font-size:46px;font-weight:900;color:#17171b">NAMA KAU</div><div style="position:absolute;left:158px;top:86px;font-size:30px;font-weight:700;color:#77736a">Dihantar oleh SA {k+1}</div>', 215 + (k % 3 - 1) * 26, 800 + k * 50, 650, 152, (18, k * .3), "left" if k % 2 else "right", css="border-radius:22px;background:linear-gradient(180deg,#fffdf7,#ece7da);box-shadow:0 16px 36px rgba(0,0,0,.6)", z=5 + k, rot=r)
    s.stamp("BERTINDIH!", 120, 856, 112, 24, rot=-8, z=20); s.fx("wrong", 24, .45); s.zoom(24, 1.05)
    s = A.scene(25, "whipl")                         # CCRIS
    s.stage(y=1150, tone="red"); s.txt("SEMUA !NAMPAK!", 292, 108, 26, "slam")
    rw = "".join(f'<div class="rr" style="position:absolute;left:36px;right:36px;top:{148+k*98}px;height:86px;border-radius:18px;background:#1e1518;border:2px solid rgba(255,90,110,.45)"><div style="position:absolute;left:26px;top:11px;font-size:33px;font-weight:900">Permohonan {k+1}</div><div style="position:absolute;left:26px;top:51px;font-size:25px;font-weight:700;color:#a4a4ad">Pinjaman kereta</div><div style="position:absolute;right:26px;top:24px;font-size:30px;font-weight:900;color:#ff6a7b">Direkod</div></div>' for k in range(5))
    p = s.el(f'<div style="position:absolute;left:36px;top:34px;font-size:62px;font-weight:900;letter-spacing:.02em">CCRIS</div><div style="position:absolute;right:36px;top:54px;font-size:32px;font-weight:700;color:#d4a856">Rekod kredit kau</div>{rw}<div id="%%s" style="position:absolute;left:0;right:0;top:130px;height:90px;background:linear-gradient(180deg,rgba(255,90,110,0),rgba(255,90,110,.35));border-bottom:4px solid #ff5a6e"></div>', 70, 440, 940, 660, .05, "up", cls="panel", css="overflow:hidden")
    s.add(f'tl.fromTo("#{p} .rr",{{x:900,opacity:0}},{{x:0,opacity:1,duration:.26,ease:"power4.out",stagger:.16}},.28);tl.fromTo("#{p}s",{{y:0,opacity:0}},{{y:440,opacity:1,duration:.7,yoyo:true,repeat:1,ease:"sine.inOut"}},{s.L(27)});')
    for k in range(5): s.fx("key-press", .3 + k * .16, .6)
    s.el(ICO("eye", 160), 460, 1022, 160, 160, 30, "slam", rot=-6, z=8)
    s = A.scene(31, "slash")                         # bukan makin laju, makin serabut
    s.stage(y=1150, tone="red"); s.strike("MAKIN LAJU?", 300, 118, 31, 34, until=35); s.txt("MAKIN !SERABUT!", 300, 116, 35, "slam")
    knot = "M130 780C330 380 470 1150 640 760S420 460 350 760 760 1120 800 720 300 520 480 900 980 860 760 560 180 640 330 1010 900 1060 700 640 230 860 560 1060 960 640 560 480 150 900 520 800 900 960 955 725"
    q = s.html(f'<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:3"><path id="%%a" d="{knot}" fill="none" stroke="#5c0f1d" stroke-width="24" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/><path id="%%b" d="{knot}" fill="none" stroke="#ff5a6e" stroke-width="11" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/></svg>')
    s.add(f'tl.fromTo("#{q}a,#{q}b",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{s.L((36, .2)):.2f},ease:"power1.inOut"}},.05);')
    s.el(who("KAU", 170), 40, 640, 170, 240, .05, "pop", z=6); s.el(f'{ICO("bank", 170)}<div style="width:170px;text-align:center;font-size:50px;font-weight:900;margin-top:10px">LOAN</div>', 870, 640, 170, 240, .15, "pop", z=6)
    s.txt("?", 640, 330, (36, 0), "slam", z=7); s.fx("wrong", 36, .4); s.shake((36, .2), 14)
    s = A.scene(37, "flash")                         # satu SA dah cukup
    s.stage(y=1060, halo=(540, 640, 1200)); s.back("SATU", 470, 330)
    s.txt("*1*", 250, 560, 37, "slam", z=5, ls=-.02); s.txt("SA", 762, 170, 38, "slam"); s.txt("DAH CUKUP", 960, 116, 39, "slam", cls="box", rot=-3); s.burst(540, 560, (37, .24), 460); s.flash((37, .2), .35); s.fx("impact-bass-2", (37, .12), .5); s.fx("ping", 40, .4)
    s = A.scene(41, "slash")                         # 1 SA -> beberapa bank
    s.stage(y=1150); s.txt("*1 SA*, BEBERAPA BANK", 292, 92, 41, "slam")
    B = (165, 415, 665, 915)
    ln = "".join(f'<path class="wl" d="M540 712C540 810 {x} 780 {x} 868" fill="none" stroke="#e0b766" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>' for x in B)
    w = s.html(f'<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:3">{ln}</svg>')
    s.add(f'tl.fromTo("#{w} .wl",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:.34,ease:"power2.out",stagger:.13}},{s.L((44, 0)):.3f});')
    s.el(who("SA KAU", 210), 435, 420, 210, 300, .05, "pop", z=6)
    for k, x in enumerate(B):
        s.el(f'{ICO("bank", 170)}<div style="width:170px;text-align:center;font-size:36px;font-weight:900;margin-top:12px">BANK {"ABCD"[k]}</div>', x - 85, 868, 170, 240, .15 + k * .1, "pop"); s.el(ICO("check", 66, "background:linear-gradient(180deg,#8df0b4,#2fa35c);border-radius:50%"), x + 34, 846, 66, 66, (47, .1 + k * .12), "pop", z=8, snd="ping", vol=.2)
    s = A.scene(49, "slash")                         # apa SA buat untuk kau
    s.stage(y=1150); s.txt("KERJA *SA* KAU", 292, 104, 49, "slam")
    for k, (cue, ic, t, sb) in enumerate(((49, "doc", "Dia *susun*", "bank mana dulu, ikut profil"), (51, "chat", "Dia *follow up*", "sampai ada jawapan bank"), (54, "clock", "Kau *tunggu* je", "satu orang update kau"))):
        g = t.replace("*", "|").split("|"); s.el(f'<div style="position:absolute;left:32px;top:32px">{ICO(ic, 166)}</div><div style="position:absolute;left:232px;top:46px;font-size:68px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{g[0]}<span class="g-text">{g[1]}</span>{g[2]}</div><div style="position:absolute;left:234px;top:138px;font-size:36px;font-weight:700;color:#c9c9d0;white-space:nowrap">{sb}</div>', 70, 436 + k * 252, 940, 230, (cue, .05), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .25), .28)
    s = A.scene(58, "zoom")                          # pilih satu je
    s.stage(y=1060); s.txt("PILIH", 270, 130, 58, "in"); s.txt("*SATU* JE", 404, 190, 60, "slam"); s.car("saga-marine-blue", 20, 620, 1040, .05, "left"); s.burst(540, 500, (60, .22), 380)
    s = A.scene(62, "slash"); s.cta("bezza-ocean-blue", 62, 63, 64, 65, 67, kicker="SATU SA, SATU URUSAN", f=(("GAJI BULANAN", "RM 2,___"), ("KOMITMEN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Submit 5 SA Serentak?', pill='Jangan Buat!', sub='Satu SA Dah Cukup', objs=[dict(img=K + "cars/saga-marine-blue_m.webp", x=50, y=735, w=990, h=500)])
