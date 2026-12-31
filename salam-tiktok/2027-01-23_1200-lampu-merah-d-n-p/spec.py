import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_tense.mp3"; OUTRO = ("LAMPU MERAH: D ATAU N", "#SalamAutomobile")
GOLD = ["d,", "n,", "brek.", "handbrake,", "bio"]; RED = ["p?", "p.", "elak.", "r", "terkejut."]
NOTE = [(10, 51, "Panduan umum kereta auto. Rujuk buku manual model kau."), (65, None, "Ilustrasi sahaja.")]
def build(A):
    def step(at, tr, tone, title, g, bad, rows):
        s = A.scene(at, tr); s.stage(y=1080, halo=(540, 760, 1100), tone=tone); s.txt(title, 290, 116, 0.0, "slam"); s.el(T.gears(g, bad=bad), 90, 460, 310, 660, 0.0, "left")
        for y, t, z, c in rows: s.txt(t, y, z, c, "slam", x=430, w=600)
        return s
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("!LAMPU MERAH!", 285, 116, 0.0, "in"); T.f0(s); s.el(T.traffic("red"), 110, 450, 262, 645, 0.0, "cut"); T.f0(s); s.txt("GEAR KAU|KAT MANA?", 480, 90, 2, "slam", x=420, w=600)
    for k, (l, c) in enumerate((("D", 6), ("N", 7), ("P", 9))): s.el(T.tile(l, 185), 430 + k * 205, 780, 185, 185, c, "slam")
    step(10, "slash", "", "*SEKEJAP?*", "D", False, [(560, "KEKAL *D*", 110, 12), (760, "PIJAK BREK", 86, 14)])
    step(16, "whip", "", "*LAMA?*", "N", False, [(500, "MASUK *N*", 110, 18), (690, "TARIK|HANDBRAKE", 84, 20), (930, "REHATKAN KAKI", 66, 22)])
    s = step(24, "flash", "red", "!P?!", "P", True, []); s.stamp("ELAK!", 440, 640, 170, 25)
    s = A.scene(26, "slash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("KENA !LANGGAR! BELAKANG", 290, 76, 0.0, "slam"); s.car("saga-snow-white", 20, 620, 540, 0.0, "cut", sweep=None, snd=False); i = s.car("x50-teal-bayou-green", 500, 560, 580, 28, "right"); s.shake((28, .4), 18); s.fx("impact-bass-1", (28, .38), .7); s.txt("GEAR P BOLEH|KENA TEMPIAS", 940, 84, 31, "slam", cls="")
    s = step(36, "whip", "red", "NAK *JALAN?*", "R", True, [(510, "LALU !R! DULU", 92, 43), (680, "LAMPU UNDUR|MENYALA", 74, 46), (910, "BELAKANG|!TERKEJUT!", 80, 49)])
    s = A.scene(52, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU JENIS MANA?", 290, 104, 0.0, "slam")
    for k, l in enumerate("DNP"): s.el(T.tile(l, 270, "red" if l == "P" else "gold"), 95 + k * 310, 500, 270, 270, .12 + k * .14, "slam")
    s.txt("KOMEN *1 HURUF*", 860, 104, 55, "slam"); s.txt("HANTAR KAT KAWAN KAKI *P*", 1050, 62, 58, "up")
    s = A.scene(65, "zoom"); s.cta("axia-lava-red", 70, 71, 73, 70, (73, .15), kicker="NAK TANYA PASAL KERETA BARU?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Axia / Saga / Bezza"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Lampu Merah", pill="D, N ATAU P?", sub="Kesilapan Auto", objs=[dict(img=KIT + "objs/traffic.png", x=120, y=700, w=235, h=570), dict(img=KIT + "ads/cars/axia-lava-red.webp", x=360, y=860, w=690, h=400)])
