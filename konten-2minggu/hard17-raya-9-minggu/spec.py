exec(open("/home/user/Vid-Claude-Application-kereta/_kit/raya.py").read())
BGM = "ads_drive.mp3"
OUTRO = ("RAYA 2027, MULA MINGGU NI", "#SalamAutomobile")
GOLD = ["raya", "sembilan", "minggu", "kampung", "baru", "proton", "perodua", "percuma", "bio"]
RED = ["masa", "serentak", "puasa"]
NOTE = [(0, 12, "Anggaran: Raya dijangka sekitar 10 Mac 2027, tertakluk kepada pengumuman rasmi."), (13, 34, "Tempoh sebenar ikut bank, stok & pendaftaran."), (35, None, "Kelulusan & tarikh serahan tertakluk kepada bank dan stok.")]
MOON = '<svg viewBox="0 0 24 24" width="{0}" height="{0}"><path d="M20 14.500A8.500 8.500 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z" fill="#ffd98a"/></svg>'
def minggu(s, y, puasa=False):                       # 9 kotak minggu
    return "".join(f'<div class="wk" style="position:absolute;left:{k*104}px;top:0;width:94px;height:128px;border-radius:20px;background:{"linear-gradient(180deg,#2a1a4a,#171029)" if puasa and k > 4 else "linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d)"};border:{"2px solid #8b6fd0" if puasa and k > 4 else "0"};box-sizing:border-box;color:{"#fff" if puasa and k > 4 else "#1b1407"};text-align:center"><div style="font-size:20px;font-weight:800;margin-top:14px">MINGGU</div><div style="font-size:62px;font-weight:900;line-height:1.05;display:flex;justify-content:center">{MOON.format(58) if puasa and k > 4 else k+1}</div></div>' for k in range(9))
def build(A):
    s = A.scene(0)                                   # HOOK
    kampung(s, speed=1.3); ketupat(s, ((60, 50, 116, 0), (900, 66, 120, 1)))
    s.txt("*RAYA* LAGI", 262, 118, 0.0, "in", x=170, w=740); s.txt("9", 346, 420, (1, 0), "slam", z=5); s.txt("MINGGU JE!", 748, 130, 5, "slam", cls="rbox", rot=-3, z=8); s.car("bezza-garnet-red", 180, 890, 720, .1, "left", z=4, sweep=None); s.shake((1, .2), 12); s.fx("impact-bass-2", (1, .15), .5); s.flash((1, .2), .25)
    s = A.scene(8, "whip")                           # lama? cuba kira
    s.stage(y=1130, tone="gold"); s.txt("RASA MACAM *LAMA?*", 288, 98, 8, "slam", until=11); s.txt("CUBA *KIRA*", 288, 124, 11, "slam")
    p = s.el(minggu(s, 0), 74, 450, 932, 128, .02, "cut", snd=None, z=5); s.add(f'tl.fromTo("#{p} .wk",{{y:-420,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(1.5)",stagger:.09}},.06);'); [s.fx("key-press", .1 + k * .09, .7) for k in range(9)]
    s.txt("9 MINGGU", 640, 230, (8, .5), "slam"); s.txt("KEDENGARAN BANYAK...", 900, 74, 10, "up", until=(12, .1)); s.txt("TAPI TENGOK NI", 900, 92, (12, .12), "slam", cls="dbox")
    s = A.scene(13, "slash")                         # apa yang makan masa
    s.stage(y=1150); s.txt("SEBELUM *DAPAT KUNCI*", 288, 86, 13, "slam", until=21); s.txt("SEMUA MAKAN !MASA!", 288, 94, 21, "slam")
    for k, (cue, ic, t, sb) in enumerate(((13, "search", "Semak *kelayakan*", "gaji & komitmen"), (15, "bank", "Bank *proses*", "tunggu jawapan"), (17, "car", "Tunggu *stok*", "ikut model & warna"), (19, "doc", "Daftar *kereta*", "plat, insurans, road tax"))):
        g = t.replace("*", "|").split("|"); s.el(f'<div style="position:absolute;left:26px;top:22px">{ICO(ic, 136)}</div><div style="position:absolute;left:192px;top:32px;font-size:58px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{g[0]}<span class="g-text">{g[1]}</span></div><div style="position:absolute;left:194px;top:110px;font-size:36px;font-weight:700;color:#c9c9d0">{sb}</div><div class="ck" style="position:absolute;right:30px;top:40px">{ICO("clock", 100, "background:linear-gradient(180deg,#ff7a8a,#c81d36)")}</div>', 70, 420 + k * 194, 940, 180, (cue, .04), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .24), .25)
    s.add(f'tl.fromTo(".ck",{{scale:0}},{{scale:1,duration:.26,ease:"back.out(2.2)",stagger:.1}},{s.L((23, -.05)):.3f});'); s.fx("wrong", 24, .35)
    s = A.scene(25, "whipl")                         # puasa, semua nak serentak
    s.stage(y=1150, tone="red"); s.txt("LEPAS TU *PUASA*", 288, 108, 25, "slam", until=29); s.txt("SEMUA NAK !SERENTAK!", 288, 88, 29, "slam")
    p = s.el(minggu(s, 0, True), 74, 430, 932, 128, .02, "up", snd="whoosh-short", z=5); s.add(f'tl.fromTo("#{p} .wk:nth-child(n+6)",{{scale:.6,opacity:.2}},{{scale:1,opacity:1,duration:.24,ease:"back.out(2)",stagger:.07}},{s.L((28, -.1)):.3f});')
    PS = '<svg viewBox="0 0 24 24" width="{0}" height="{0}" fill="none" stroke="{1}" stroke-width="2.200" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 3.500-8 8-8s8 3 8 8"/></svg>'
    s.el(f'{ICO("car", 230)}<div style="width:230px;text-align:center;font-size:44px;font-weight:900;margin-top:12px">KERETA</div>', 425, 620, 230, 300, (25, .25), "pop", z=6)
    for k in range(12): x = 60 + (k % 6) * 162; y = 920 + (k // 6) * 130; s.el(PS.format(140, "#ff8d9b" if k // 6 else "#f7e2ad"), x, y, 140, 140, (29, k * .1), "up", z=5, snd="pop" if k % 3 == 0 else None)
    s.stamp("SERENTAK!", 200, 720, 128, 34, rot=-8, z=12); s.fx("wrong", 34, .4); s.shake((34, .15), 12)
    s = A.scene(35, "flash")                         # balik kampung naik kereta baru
    kampung(s, sun=(690, 520), speed=1.0, night=True); ketupat(s, ((70, 30, 100, 1), (920, 60, 108, 0))); pelita(s, 1086)
    s.txt("BALIK *KAMPUNG*", 282, 100, 35, "in", x=170, w=740, until=(41, -.02)); s.txt("KERETA *BARU?*", 402, 116, (39, 0), "slam", until=(41, -.02)); s.txt("MULA *MINGGU NI!*", 300, 108, 41, "slam", cls="dbox"); c = s.car("bezza-garnet-red", 40, 640, 1000, .05, "left", z=4); bunga_api(s, ((220, 480, 41), (860, 470, (42, .1)), (540, 420, 43)))
    s = A.scene(44, "slash")                         # pilih je
    s.stage(y=1090, halo=(540, 700, 1250)); s.txt("PROTON *ADA*", 282, 116, 44, "slam", x=40, w=1000, until=49); s.txt("KAU *PILIH* JE", 282, 124, 49, "slam"); s.car("s70-snow-white", 0, 400, 700, .05, "left", z=3); s.txt("PERODUA *ADA*", 690, 108, 46, "slam", until=49); s.car("alza-vintage-brown", 390, 780, 680, 46, "right", z=4)
    s = A.scene(52, "slash"); s.cta("bezza-garnet-red", 52, 53, 54, 56, 58, kicker="RAYA LEBIH KURANG 9 MINGGU LAGI", l2="*KAT BIO*", foot="LINK KAT BIO")
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title='Raya 9 Minggu Lagi', pill='Mula Minggu Ni!', sub='Jangan Tunggu Puasa', objs=[dict(img=K + "bezza-garnet-red_m.webp", x=50, y=735, w=990, h=500)])
