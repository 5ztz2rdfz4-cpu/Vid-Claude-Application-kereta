BGM = "ads_family.mp3"
OUTRO = ("PROTON & PERODUA, SATU TEMPAT", "#SalamAutomobile")
GOLD = ["proton", "perodua", "bezza", "saga", "alza", "ngam", "percuma", "jujur", "bio"]
RED = []
NOTE = [(13, 34, "Spesifikasi ikut varian. Semak dengan kami sebelum tempah."), (57, None, "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank.")]
def q(s, l1, cue, until): return s.txt(l1, 288, 112, cue, "slam", until=until)
def build(A):
    s = A.scene(0)                                   # HOOK: dua brand
    s.stage(y=1130, halo=(540, 760, 1250)); s.txt("KENAPA AKU JUAL", 248, 108, 0.0, "in"); s.txt("DUA BRAND?", 370, 150, (3, 0), "slam", cls="box", rot=-3)
    s.car("s70-marine-blue", -10, 520, 760, .05, "left", z=3); s.car("myvi-cranberry-red", 350, 830, 740, .2, "right", z=5)
    s.txt("PROTON", 560, 78, 3, "right", x=700, w=340); s.txt("PERODUA", 980, 74, 5, "left", x=20, w=400); s.shake((5, .12), 12)
    s = A.scene(6, "zoom")                           # dua-dua sekali, cakap jujur
    s.stage(y=1130, halo=(540, 700, 1200)); s.back("DUA-DUA", 470, 240); s.txt("*DUA-DUA* SEKALI", 288, 104, 6, "slam", until=(9, .2))
    s.txt("SENANG CAKAP *JUJUR*", 288, 88, (9, .25), "slam")
    for k, (ic, t, sb, y) in enumerate((("chat", "Tak kena *paksa*", "satu brand je", 440), ("search", "Boleh *banding*", "dua-dua depan mata", 700), ("check", "Ikut *keperluan* kau", "bukan ikut stok", 960))):
        g = t.replace("*", "|").split("|"); s.el(f'<div style="position:absolute;left:32px;top:32px">{ICO(ic, 170)}</div><div style="position:absolute;left:236px;top:48px;font-size:62px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{g[0]}<span class="g-text">{g[1]}</span>{g[2]}</div><div style="position:absolute;left:238px;top:134px;font-size:38px;font-weight:700;color:#c9c9d0;white-space:nowrap">{sb}</div>', 70, y, 940, 234, (((6, .12), (8, .0), (10, .1))[k]), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (((6, .35), (8, .25), (10, .35))[k]), .25)
    s = A.scene(13, "slash")                         # boot -> Bezza
    s.stage(y=1090, halo=(540, 760, 1200)); s.txt("NAK *BOOT* BESAR?", 288, 104, 13, "slam", until=18); s.txt("AMBIL *BEZZA*", 288, 126, 18, "slam")
    b = s.el(f'<div style="position:absolute;left:0;top:0;width:360px;display:flex;justify-content:center">{ICO("boot", 330)}</div>', 360, 560, 360, 340, (14, 0), "pop", until=(18, 0)); s.car("bezza-ocean-blue", 20, 560, 1040, (18, -.05), "right", sweep=.4); s.pill("Boot 508 liter", 600, 1010, 19, "boot"); s.burst(540, 760, 19, 420)
    s = A.scene(20, "whip")                          # enjin -> Saga
    s.stage(y=1090, halo=(540, 760, 1200), tone="gold"); s.txt("NAK *ENJIN* PADU?", 288, 104, 20, "slam", until=26); s.txt("AMBIL *SAGA*", 288, 134, 26, "slam")
    s.el(f'<div style="position:absolute;left:0;top:0;width:360px;display:flex;justify-content:center">{ICO("engine", 330)}</div>', 360, 560, 360, 340, (21, 0), "pop", until=(26, 0)); s.car("saga-marine-blue", 20, 560, 1040, (26, -.05), "left", sweep=.4); s.pill("Enjin 1.5 liter", 90, 1010, 27, "engine"); s.burst(540, 760, 27, 420)
    s = A.scene(28, "whipl")                         # anak ramai -> Alza
    s.stage(y=1090, halo=(540, 740, 1200)); s.txt("ANAK *RAMAI?*", 288, 122, 28, "slam", until=31); s.txt("AMBIL *ALZA*", 288, 134, 31, "slam")
    s.el(f'<div style="position:absolute;left:0;top:0;width:360px;display:flex;justify-content:center">{ICO("family", 330)}</div>', 360, 560, 360, 340, (29, 0), "pop", until=(31, 0)); s.car("alza-garnet-red", 30, 540, 1020, (31, -.05), "right", sweep=.4)
    for k in range(7): s.el(ICO("seat", 118), 90 + k * 131, 1010, 118, 118, (32, .06 + k * .1), "pop", z=7, snd="key-press")
    s = A.scene(35, "slash")                         # tak payah pusing dua showroom
    s.stage(y=1130, tone="red"); s.txt("TAK PAYAH PUSING", 288, 98, 35, "slam", until=40); s.txt("TAK PAYAH DENGAR", 288, 98, 40, "slam")
    for k, (n, x) in enumerate((("SHOWROOM A", 70), ("SHOWROOM B", 555))):
        s.el(f'<div style="position:absolute;left:0;top:112px;width:100%;display:flex;justify-content:center">{ICO("home", 170)}</div><div style="position:absolute;left:0;top:32px;width:100%;text-align:center;font-size:48px;font-weight:900;white-space:nowrap">{n}</div>', x, 440, 455, 320, .08 + k * .2, "pop", cls="panel")
        s.el(f'<div style="position:absolute;left:0;top:30px;width:100%;text-align:center;font-size:40px;font-weight:800;color:#17171b">{("Brand ni paling best!", "Brand aku la best!")[k]}</div><div style="position:absolute;left:{(110, 300)[k]}px;top:-24px;width:48px;height:48px;background:#f7f3ea;transform:rotate(45deg)"></div>', x, 850, 455, 112, (43, k * .22), "up", css="border-radius:26px;background:#f7f3ea;box-shadow:0 16px 36px rgba(0,0,0,.55)", snd="pop")
    s.stamp("TAK PAYAH!", 200, 590, 112, (39, -.1), rot=-8, z=20); s.fx("wrong", 39, .35); s.txt("DUA CERITA", 1030, 96, 43, "slam", cls="rbox", rot=-2)
    s = A.scene(45, "flash")                         # kau cerita, aku carikan
    s.stage(y=1130, halo=(540, 720, 1200)); s.txt("KAU *CERITA*", 288, 128, 45, "slam", until=49); s.txt("AKU *CARIKAN*", 288, 124, 49, "slam")
    for k, (ic, t, cue) in enumerate((("money", "Bajet berapa sebulan?", (46, 0)), ("family", "Berapa orang naik?", (47, 0)), ("road", "Jauh mana tiap hari?", (48, 0)))):
        s.el(f'<div style="position:absolute;left:24px;top:22px">{ICO(ic, 104)}</div><div style="position:absolute;left:156px;top:46px;font-size:50px;font-weight:900;white-space:nowrap">{t}</div>', 120, 440 + k * 170, 840, 150, cue, "left", cls="panel", snd="pop", until=(50, .1))
    s.car("axia-coral-blue", 30, 450, 480, 50, "left", z=4); s.car("saga-snow-white", 540, 450, 510, (50, .15), "right", z=4); s.car("ativa-pearl-diamond-white", 40, 690, 480, (50, .3), "left", z=5); s.car("x50-teal-bayou-green", 550, 690, 490, (50, .45), "right", z=5); s.txt("YANG *NGAM* JE", 1010, 118, 51, "slam", cls="dbox")
    s = A.scene(53, "slash"); s.cta("myvi-cranberry-red", 53, 54, 55, 57, 59, kicker="PROTON ATAU PERODUA? CERITA DULU", l2="*KAT BIO*", foot="LINK KAT BIO")
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Proton ke Perodua?', pill='Aku Jual Dua-Dua', sub='Aku Cakap Jujur', objs=[dict(img=K + "cars/s70-marine-blue_m.webp", x=30, y=680, w=620, h=330), dict(img=K + "cars/myvi-cranberry-red_m.webp", x=430, y=880, w=620, h=360)])
