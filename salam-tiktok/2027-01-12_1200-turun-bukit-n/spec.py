import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_tense.mp3"; OUTRO = ("TURUN BUKIT: KEKAL DALAM GEAR", "#SalamAutomobile")
GOLD = ["betul,", "gear", "gear.", "rendah.", "b,", "l,", "2.", "bio"]; RED = ["n", "n,", "berhenti", "panas,", "kurang."]
NOTE = [(9, 58, "Panduan umum kereta auto. Huruf gear rendah ikut model, rujuk buku manual."), (67, None, "Ilustrasi sahaja.")]
def build(A):
    car = ASSET("cars", "myvi-cranberry-red.webp")
    def slope(s, y=465):
        i = s.el(T.hill(car), 0, y, 1080, 620, 0.0, "cut", z=3, snd=None); T.f0(s); s.add(f'tl.fromTo("#{i}car",{{x:-150}},{{x:110,duration:{s.D},ease:"power1.in"}},0);'); return i
    s = A.scene(0); s.stage(y=1120, halo=(540, 760, 1100), tone="red", grid=False); slope(s); s.txt("TURUN BUKIT", 300, 112, 0.0, "in"); T.f0(s); s.txt("MASUK N?", 1050, 130, 4, "slam", cls="rbox")
    s = A.scene(9, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("!BERHENTI BUAT!", 320, 110, 0.0, "slam"); s.el(T.gears("N", bad=True), 370, 470, 320, 680, 0.0, "pop"); s.stamp("SALAH!", 540, 930, 120, 10)
    s = A.scene(11, "slash"); s.stage(y=1080, halo=(540, 760, 1050), tone="red"); s.txt("MASUK !N!", 290, 100, 0.0, "slam")
    T.line(s, 440, ICO("engine", 120), "Enjin tak tolong", "Tak tahan kereta lagi", 13, "red", h=200, size=62, tick="✕"); T.line(s, 680, ICO("brake", 120), "Brek kerja seorang", "Semua beban jatuh kat brek", 19, "red", h=200, size=58, tick="!"); s.txt("SEMUA KAT *BREK*", 960, 92, 23, "slam")
    s = A.scene(24, "whip"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("TURUN PANJANG", 300, 92, 0.0, "slam"); i = s.el(T.disc(ASSET("img", KIT + "objs/brake_disc.png")), 270, 440, 540, 540, 0.0, "fade", snd=None); T.heat(s, i, .2, max(.8, s.L(29))); s.txt("BREK PANAS", 1000, 86, 29, "slam", cls="rbox", until=30); s.txt("KUASA BREK !KURANG!", 1005, 82, 30, "slam")
    s = A.scene(33, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("YANG *BETUL*", 300, 116, 0.0, "slam"); s.el(T.gears("D"), 130, 480, 300, 640, 0.0, "left", until=(41, -.05)); s.el(T.gears("B"), 130, 480, 300, 640, 41, "cut")
    s.txt("KEKAL|DALAM *GEAR*", 530, 78, 35, "left", x=470, w=560, align="left"); s.txt("LEPAS MINYAK", 755, 68, 38, "left", x=470, w=560, align="left"); s.txt("*GEAR RENDAH*", 870, 78, 42, "slam", x=470, w=540, align="left", cls="")
    s = A.scene(44, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("CARI HURUF NI", 310, 96, 0.0, "slam")
    for k, (l, c) in enumerate((("B", 47), ("L", 49), ("2", 51))): s.el(T.tile(l, 270), 95 + k * 310, 520, 270, 270, c, "slam")
    s.txt("IKUT *MODEL* KERETA KAU", 890, 66, 45, "up")
    s = A.scene(52, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("*SIMPAN* NI", 290, 100, 0.0, "slam"); T.line(s, 430, ICO("x", 110), "Masuk N", "Jangan masa turun bukit", (52, .2), "red", h=180, size=60); T.line(s, 635, ICO("check", 110), "Gear rendah", "B, L atau 2 ikut model", (52, .5), "green", h=180, size=60); T.line(s, 840, ICO("brake", 110), "Brek sekali-sekala", "Jangan tekan sepanjang jalan", 53, "gold", h=180, size=56)
    s = A.scene(59, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU PERNAH BUAT?", 310, 96, 0.0, "slam"); s.who("kau", 290, 430, 500, 0.0, "head", "head", "worry"); s.txt("KOMEN *YA* ATAU !TAK!", 1070, 84, 63, "slam")
    s = A.scene(67, "zoom"); s.cta("myvi-electric-blue", 72, 73, 75, 72, (75, .2), kicker="NAK TANYA PASAL KERETA BARU?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Myvi / Saga / Bezza"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Turun Bukit", pill="JANGAN MASUK N", sub="Kesilapan Auto", objs=[dict(img=KIT + "ads/cars/myvi-cranberry-red.webp", x=300, y=850, w=760, h=400), dict(img=KIT + "objs/gearN.png", x=70, y=720, w=260, h=530)])
