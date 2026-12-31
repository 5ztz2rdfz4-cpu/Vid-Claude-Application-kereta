import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_family.mp3"; OUTRO = ("TOP UP BESAR? ADA 3 JALAN", "#SalamAutomobile")
GOLD = ["rm22,000.", "tunggu.", "tiga", "murah.", "bio,"]; RED = ["top", "up", "besar?", "rm8,000,"]
NOTE = [(10, 24, "Contoh sahaja. Nilai sebenar ikut keadaan kereta & bank."), (25, 53, "Contoh umum, tertakluk kepada bank & profil."), (54, None, "Anggaran sahaja, tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("TRADE-IN !TAK LEPAS?!", 300, 96, 0.0, "in"); T.f0(s); s.car("myvi-granite-grey", 90, 560, 900, 0.0, "cut", sweep=.4); T.f0(s); s.txt("TOP UP BESAR", 1050, 104, 4, "slam", cls="rbox")
    s = A.scene(10, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("*CONTOH*", 285, 90, 0.0, "slam")
    def bar(x, h, col, at, a, b):
        i = s.el("", x, 1030 - h, 300, h, at, "fade", css=f"border-radius:26px 26px 0 0;background:{col};transform-origin:50% 100%", snd="whoosh-short"); s.add(f'tl.fromTo("#{i}",{{scaleY:.02}},{{scaleY:1,duration:.5,ease:"power3.out"}},{s.L(at)});'); s.txt(a, 1042, 38, at, "fade", x=x - 60, w=420, snd=False); s.txt(b, 1030 - h + 26, 60, at, "pop", x=x, w=300)
    bar(150, 600, "linear-gradient(180deg,#ff6a7b,#8f0f22)", 11, "BAKI LOAN", "RM30K"); bar(610, 440, "linear-gradient(180deg,#dcb064,#7a5420)", 14, "NILAI KERETA", "RM22K")
    s.el("", 610, 430, 300, 154, 19, "pop", css="border-radius:22px;border:6px dashed #ff5a6e;background:rgba(255,60,80,.18)"); s.txt("!RM8,000!", 478, 54, 20, "slam", x=630, w=260); s.txt("BEZA TU, *TOP UP* KAU", 1112, 62, 22, "up", cls="")
    s = A.scene(25, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("ADA", 330, 100, 0.0, "slam"); s.txt("*3*", 420, 440, 26, "slam"); s.txt("JALAN", 930, 140, 27, "slam", cls="box")
    s = A.scene(28, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); T.num(s, 1, "*TUNGGU*", 29); s.obj("clock", 310, 490, 460, 0.05); s.txt("BAKI *TURUN* TIAP BULAN", 1030, 72, 30, "slam")
    s = A.scene(34, "whip"); s.stage(y=1080, halo=(540, 760, 1050)); T.num(s, 2, "BAYAR *LEBIH*", 35)
    T.panel(s, 90, 500, 900, 150, 0.1, "red"); b = s.el("", 90, 500, 900, 150, 0.2, "fade", css="border-radius:34px;background:linear-gradient(90deg,#8f0f22,#ff5a6e);transform-origin:0 50%", snd=None); s.add(f'tl.fromTo("#{b}",{{scaleX:1}},{{scaleX:.74,duration:{max(.8,s.D-1.2):.2f},ease:"power2.inOut"}},{.6});'); s.txt("BAKI LOAN", 545, 56, 0.2, "fade", x=130, w=620, align="left", snd=False, z=8)
    s.el("", 90, 700, 650, 150, 0.3, "left", css="border-radius:34px;background:linear-gradient(90deg,#7a5420,#dcb064)"); s.txt("NILAI KERETA", 745, 56, 0.35, "fade", x=130, w=580, align="left", snd=False, z=8); s.txt("SAMPAI *DEKAT*", 990, 100, 40, "slam")
    s = A.scene(44, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); T.num(s, 3, "KERETA LEBIH *MURAH*", 45); s.swap(["x50-snow-white", "saga-ruby-red"], [0.05, 49], 90, 540, 900); s.txt("HARGA IKUT *BAJET*", 1050, 80, 49, "up")
    s = A.scene(51, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("JANGAN", 320, 120, 0.0, "slam"); s.txt("!PAKSA DIRI!", 450, 140, 52, "slam"); s.who("sa", 300, 640, 460, 0.0, "shrug", "shrug", "calm")
    s = A.scene(54, "zoom"); s.cta("s70-marine-blue", 57, 58, 60, 57, 61, kicker="NAK AKU KIRAKAN?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Kira trade-in", f=(("MODEL KERETA LAMA", "Myvi / Saga / City"), ("TAHUN", "20__"), ("BAKI LOAN", "RM __,___")), btn="KIRAKAN AKU")
COVER = dict(title="Top Up Besar?", pill="NI 3 JALAN", sub="Jangan Paksa Diri", objs=[dict(img=KIT + "ads/cars/myvi-granite-grey.webp", x=70, y=820, w=950, h=450)])
