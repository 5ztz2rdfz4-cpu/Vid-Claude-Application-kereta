# Ujian gaya "watak premium": suara + skrip SAMA dengan ads14-satu-sa-cukup, cuma visual ditambah watak dan ikon emas 3D (_kit/figures.py). Tema hitam-emas Salam kekal.
BGM = "ads_tense.mp3"
OUTRO = ("SATU SA DAH CUKUP", "#SalamAutomobile")
GOLD = ["satu", "cukup.", "percuma.", "sekarang.", "susun.", "follow", "up."]
RED = ["jangan", "bertindih!", "serabut!", "serentak!", "lima-lima"]
NOTE = [(17, 30, "Rekod permohonan pinjaman dipaparkan dalam laporan CCRIS (Bank Negara Malaysia)."), (37, None, "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank.")]
def bubble(s, text, x, y, w, at, tail="50%", frm="pop", rot=0, size=34, z=9, until=None):   # buih cakap putih gading
    return s.el(f'<div style="position:absolute;left:{tail};bottom:-15px;width:34px;height:34px;margin-left:-17px;background:#efe6d2;transform:rotate(45deg);border-radius:5px"></div><div style="position:relative;text-align:center;font-size:{size}px;font-weight:900;color:#1b1407;line-height:1.1;padding:15px 8px">{text}</div>', x, y, w, None, at, frm, until=until, css="border-radius:22px;background:linear-gradient(180deg,#fffdf7,#efe6d2);box-shadow:0 14px 30px rgba(0,0,0,.5)", z=z, rot=rot)
def wires(s, x0, y0, X, y1, col, at, st=.09, d=.32):
    ln = "".join(f'<path class="wl" d="M{x0} {y0}C{x0} {(y0+y1)/2+20:.0f} {x} {(y0+y1)/2-20:.0f} {x} {y1}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>' for x in X)
    w = s.html(f'<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:3">{ln}</svg>'); s.add(f'tl.fromTo("#{w} .wl",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{d},ease:"power2.out",stagger:{st}}},{s.L(at):.3f});')
def build(A):
    s = A.scene(0)                                   # HOOK: kau dikerumun ramai SA
    s.stage(y=1150, tone="red", halo=(540, 800, 1250))
    s.txt("!JANGAN! SUBMIT", 250, 118, 0.0, "in"); s.txt("BANYAK SA", 376, 158, 2, "slam", cls="rbox", rot=-3); s.obj("alert", 435, 420, 210, 0.0, "pop", until=(2, .05), z=5, bob=0); s.txt("SERENTAK!", 584, 128, 6, "slam")
    s.who("kau", 330, 720, 420, 0.0, "shrug", "shrug", "shock", "cut", until=(6, 0.0), exit="swap", z=6); s.who("kau", 330, 720, 420, (6, 0.0), "head", "head", "stress", "cut", z=6)
    for k, (kd, x, y, l, r, m, f) in enumerate((("sa2", -50, 830, "down", "give", "talk", "left"), ("sa1", 760, 830, "give", "down", "talk", "right"), ("sa3", 105, 760, "down", "wave", "talk", "left"), ("sa5", 620, 760, "wave", "down", "talk", "right"))):
        s.who(kd, x, y, 340, (0.0, 0.0, .55, .85)[k], l, r, m, "cut" if k < 2 else f, z=5 - k // 2, red=True, talk=True)
    for k, (x, y, r) in enumerate(((36, 748, -6), (856, 748, 6), (196, 690, 4), (700, 690, -4))): bubble(s, "Submit!", x, y, 190, .12 + k * .28, rot=r, until=(6, 0.0))
    s.shake(.1, 14); s.fx("impact-bass-2", .05, .55); s.fx("wrong", (6, .1), .3)
    s = A.scene(7, "whip")                           # 1 folder -> 5 SA
    s.stage(y=1170, tone="red"); s.txt("BAGI KAT *LIMA* SA?", 292, 88, 7, "slam", until=13); s.txt("!LIMA-LIMA! HANTAR", 292, 92, 13, "slam")
    X = (124, 332, 540, 748, 956)
    s.who("kau", 355, 392, 370, .05, "hold", "give", "smile", "up", until=13, exit="swap", z=4); s.who("kau", 355, 392, 370, 13, "head", "shrug", "worry", "cut", z=4)
    s.obj("folder", 445, 650, 190, (8, 0.0), "pop", z=6, bob=5); wires(s, 540, 846, X, 940, "#ff5a6e", (11, -.1))
    for k, x in enumerate(X):
        s.who(f"sa{k+1}", x - 120, 880, 240, (11, .02 + k * .11), "down", ("wave", "phone", "thumb", "one", "wave")[k], ("smile", "talk", "happy", "talk", "smile")[k], "pop", z=5, red=True, snd=False); s.fx("pop", (11, .02 + k * .11), .3)
        s.el(f'<div style="font-size:30px;font-weight:900;color:#fff;text-align:center;line-height:54px">SA {k+1}</div>', x - 62, 1140, 124, 54, (11, .12 + k * .11), "pop", until=(14, -.12 + k * .11), css="border-radius:16px;background:linear-gradient(180deg,#e2354f,#8f0f22);box-shadow:0 10px 24px rgba(0,0,0,.5)", snd=None, z=7)
        s.el('<div style="font-size:27px;font-weight:900;color:#17171b;text-align:center;line-height:58px">NAMA KAU</div>', x - 94, 1138, 188, 58, (14, -.1 + k * .11), "up", css="border-radius:14px;background:#f7f3ea;box-shadow:0 10px 24px rgba(0,0,0,.5)", snd="key-press", z=8)
    s = A.scene(17, "slash")                         # pegawai bank, nama bertindih
    s.stage(y=1170, tone="red"); s.txt("BANK YANG *SAMA*", 292, 100, 17, "slam", until=20); s.txt("NAMA YANG !SAMA!", 292, 100, 20, "slam")
    s.who("bank", 320, 410, 440, .05, "hold", "chin", "calm", "up", until=20, exit="swap", z=4); s.who("bank", 320, 410, 440, 20, "down", "chin", "worry", "cut", until=24, exit="swap", z=4); s.who("bank", 320, 410, 440, 24, "shrug", "shrug", "shock", "cut", z=4)
    s.obj("bank", 48, 470, 190, .12, "pop"); s.txt("BANK A", 696, 42, .25, "up", x=43, w=200, snd=False); s.obj("alert", 812, 480, 190, 24, "slam", bob=10)
    for k in range(5):
        s.el(f'<div style="position:absolute;left:28px;top:20px;width:92px;height:92px"><svg viewBox="0 0 200 200" width="92" height="92"><defs>{DEFS}</defs>{ICON3["doc"]}</svg></div><div style="position:absolute;left:146px;top:20px;font-size:46px;font-weight:900;color:#17171b">NAMA KAU</div><div style="position:absolute;left:148px;top:78px;font-size:30px;font-weight:700;color:#77736a">Dihantar oleh SA {k+1}</div>', 215 + (k % 3 - 1) * 26, 850 + k * 47, 650, 136, (18, k * .3), "left" if k % 2 else "right", css="border-radius:22px;background:linear-gradient(180deg,#fffdf7,#ece7da);box-shadow:0 16px 36px rgba(0,0,0,.6)", z=6 + k, rot=(-6, 4, -3, 6, -2)[k])
    s.stamp("BERTINDIH!", 120, 890, 112, 24, rot=-8, z=20); s.fx("wrong", 24, .45); s.zoom(24, 1.04)
    s = A.scene(25, "whipl")                         # CCRIS: pegawai dengan kanta pembesar
    s.stage(y=1170, tone="red"); s.txt("SEMUA !NAMPAK!", 292, 108, 26, "slam")
    rw = "".join(f'<div class="rr" style="position:absolute;left:28px;right:28px;top:{136+k*102}px;height:88px;border-radius:18px;background:#1e1518;border:2px solid rgba(255,90,110,.45)"><div style="position:absolute;left:24px;top:12px;font-size:33px;font-weight:900">Permohonan {k+1}</div><div style="position:absolute;left:24px;top:52px;font-size:25px;font-weight:700;color:#b5b5be">Pinjaman kereta</div><div style="position:absolute;right:24px;top:25px;font-size:29px;font-weight:900;color:#ff6a7b">Direkod</div></div>' for k in range(5))
    p = s.el(f'<div style="position:absolute;left:32px;top:30px;font-size:60px;font-weight:900;letter-spacing:.02em">CCRIS</div><div style="position:absolute;right:32px;top:50px;font-size:28px;font-weight:700;color:#d4a856">Rekod kredit kau</div>{rw}<div id="%%s" style="position:absolute;left:0;right:0;top:120px;height:90px;background:linear-gradient(180deg,rgba(255,90,110,0),rgba(255,90,110,.35));border-bottom:4px solid #ff5a6e"></div>', 56, 440, 640, 670, .05, "left", cls="panel", css="overflow:hidden", z=4)
    s.add(f'tl.fromTo("#{p} .rr",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.26,ease:"power4.out",stagger:.14}},.25);tl.fromTo("#{p}s",{{y:0,opacity:0}},{{y:450,opacity:1,duration:.7,yoyo:true,repeat:1,ease:"sine.inOut"}},{s.L(27)});')
    for k in range(5): s.fx("key-press", .3 + k * .14, .6)
    s.who("bank", 625, 640, 470, .1, "point", "down", "calm", "right", until=27, exit="swap", z=5); s.who("bank", 625, 640, 470, 27, "point", "down", "shock", "cut", z=5); s.obj("mag", 392, 796, 250, .3, "right", z=7, bob=14); s.txt("!5x!", 866, 66, 30, "slam", x=392, w=200, z=9, ls=-.05)
    s = A.scene(31, "slash")                         # makin serabut
    s.stage(y=1170, tone="red", halo=(540, 760, 1250)); s.strike("MAKIN LAJU?", 300, 118, 31, 34, until=35); s.txt("MAKIN !SERABUT!", 300, 116, 35, "slam")
    knot = "M130 780C330 380 470 1150 640 760S420 460 350 760 760 1120 800 720 300 520 480 900 980 860 760 560 180 640 330 1010 900 1060 700 640 230 860 560 1060 960 640 560 480 150 900 520 800 900 960 955 725"
    q = s.html(f'<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:3"><path id="%%a" d="{knot}" fill="none" stroke="#5c0f1d" stroke-width="24" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/><path id="%%b" d="{knot}" fill="none" stroke="#ff5a6e" stroke-width="11" stroke-linecap="round" pathLength="100" stroke-dasharray="100"/></svg>')
    s.add(f'tl.fromTo("#{q}a,#{q}b",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{s.L((36, .2)):.2f},ease:"power1.inOut"}},.05);')
    s.who("kau", 270, 560, 540, .02, "shrug", "shrug", "worry", "up", until=35, exit="swap", z=5); s.who("kau", 270, 560, 540, 35, "head", "head", "stress", "cut", z=5)
    for n, x, y, w, c, r in (("doc", 70, 520, 150, 32, -14), ("clock", 860, 500, 160, 33, 10), ("chat", 60, 930, 170, 34, 8), ("alert", 850, 930, 170, 35, -8)): s.obj(n, x, y, w, c, "pop", rot=r, z=6, bob=16)
    s.fx("wrong", 36, .4); s.shake((36, .2), 14)
    s = A.scene(37, "flash")                         # SA Salam muncul: satu dah cukup
    s.stage(y=1130, halo=(540, 720, 1250)); s.back("SATU", 560, 330)
    s.txt("*SATU* SA", 292, 160, 37, "slam"); s.who("sa", 215, 470, 650, .02, "down", "one", "smile", "up", z=4); s.txt("DAH CUKUP", 1064, 116, 39, "slam", cls="box", rot=-3, z=8)
    s.burst(757, 800, (37, .3), 300); s.flash((37, .2), .3); s.fx("impact-bass-2", (37, .12), .5); s.fx("ping", 40, .4)
    s = A.scene(41, "slash")                         # 1 SA -> beberapa bank
    s.stage(y=1170); s.txt("*1 SA*, BEBERAPA BANK", 292, 92, 41, "slam"); B = (150, 410, 670, 930)
    s.who("sa", 335, 392, 410, .05, "hold", "give", "talk", "up", z=4, talk=True); s.obj("folder", 445, 700, 190, .3, "pop", z=6, bob=5); wires(s, 540, 890, B, 975, "#e0b766", (44, 0), .13)
    for k, x in enumerate(B):
        s.obj("bank", x - 90, 960, 180, .2 + k * .1, "pop", bob=6); s.txt(f"BANK {'ABCD'[k]}", 1166, 38, .3 + k * .1, "up", x=x - 120, w=240, snd=False); s.obj("check", x + 36, 936, 74, (47, .1 + k * .12), "pop", z=8, snd="ping", vol=.2, bob=0)
    s = A.scene(49, "slash")                         # kerja SA: watak keluar dari kad
    s.stage(y=1170); s.txt("KERJA *SA* KAU", 292, 104, 49, "slam")
    for k in (1, 2): s.el("", 70, 466 + k * 256, 940, 226, .05, "fade", css="border-radius:34px;border:3px dashed rgba(226,184,104,.28);background:rgba(20,18,14,.35)", snd=None, z=2)
    for k, (cue, ic, t, sb, kd, l, r, m) in enumerate(((49, "folder", "Dia *susun*", "bank mana dulu", "sa", "down", "one", "smile"), (51, "chat", "Dia *follow up*", "sampai ada jawapan", "sa", "down", "phone", "talk"), (54, "clock", "Kau *tunggu* je", "satu orang update kau", "kau", "down", "thumb", "happy"))):
        g = t.split("*"); y = 466 + k * 256; s.el(f'<div style="position:absolute;left:214px;top:46px;font-size:62px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{g[0]}<span class="g-text">{g[1]}</span>{g[2]}</div><div style="position:absolute;left:216px;top:130px;font-size:35px;font-weight:700;color:#d6d6dc;white-space:nowrap">{sb}</div>', 70, y, 940, 226, (cue, .05), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short", z=3 + k * 2)
        s.obj(ic, 100, y + 34, 156, (cue, .18), "pop", z=4 + k * 2, bob=5); s.who(kd, 748, y - 78, 240, (cue, .2), l, r, m, "up", z=4 + k * 2, snd=False, talk=m == "talk"); s.fx("ping", (cue, .25), .28)
    s = A.scene(58, "zoom")                          # pilih satu je
    s.stage(y=1090); s.txt("PILIH", 262, 120, 58, "in"); s.txt("*SATU* JE", 386, 178, 60, "slam")
    s.who("kau", 140, 590, 370, .1, "down", "give", "happy", "left", z=1, snd=False); s.who("sa", 560, 590, 370, .1, "give", "down", "smile", "right", z=1, snd=False); s.car("saga-marine-blue", 90, 790, 900, .05, "left", z=3); s.obj("key", 482, 640, 124, (60, .1), "pop", z=4, rot=12); s.burst(540, 700, (60, .22), 300)
    s = A.scene(62, "slash"); s.cta("bezza-ocean-blue", 62, 63, 64, 65, 67, kicker="SATU SA, SATU URUSAN", f=(("GAJI BULANAN", "RM 2,___"), ("KOMITMEN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), carw=540, carx=196)
    s.who("sa", -40, 640, 400, .1, "down", "point", "talk", "left", z=5, talk=True)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])))); import figures; DEFS, ICON3 = figures._D.replace("%%", "dcx"), {k: v.replace("%%", "dcx") for k, v in figures.ICON.items()}
