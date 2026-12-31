import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_punchy.mp3"; OUTRO = ("TINTED: 70 DEPAN, 50 SISI", "#SalamAutomobile")
GOLD = ["dua", "tujuh", "lima", "puluh", "peratus.", "takde", "had,", "bio"]; RED = ["saman", "salah,", "rm2,000."]
NOTE = [(8, 35, "Kadar cahaya tembus (VLT) minimum ikut peraturan JPJ, kenderaan persendirian."), (36, 47, "Kesalahan pertama: denda sampai RM2,000 atau penjara sampai 6 bulan."), (48, None, "Semak peraturan terkini di laman rasmi JPJ.")]
def build(A):
    L, OFF = "#ffc93a", "#15161b"
    def view(s, **k): s.el(T.topcar(**k), 90, 440, 330, 676, 0.0, "cut", snd=None, z=4); T.f0(s)
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("TINTED KERETA KAU", 290, 92, 0.0, "in"); T.f0(s); s.car("s70-snow-white", 70, 540, 940, 0.0, "cut", sweep=.4); T.f0(s); s.txt("KENA SAMAN TAK?", 1010, 100, 3, "slam", cls="rbox")
    s = A.scene(8, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("INGAT *2 NOMBOR*", 300, 104, 0.0, "slam"); s.el(T.tile("70", 380), 120, 560, 380, 380, 9, "slam"); s.el(T.tile("50", 380), 580, 560, 380, 380, 10, "slam")
    s = A.scene(11, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("*CERMIN DEPAN*", 290, 108, 0.0, "slam"); view(s, fw=L); s.txt("CAHAYA TEMBUS", 520, 58, 13, "left", x=470, w=560); s.txt("*70%*", 610, 230, 17, "slam", x=450, w=600); s.txt("SEKURANG-KURANGNYA", 880, 46, 16, "up", x=470, w=560)
    s = A.scene(20, "whip"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("*TINGKAP DEPAN*", 290, 104, 0.0, "slam"); view(s, fs=L); s.txt("KIRI & KANAN", 520, 64, 22, "left", x=470, w=560); s.txt("*50%*", 610, 230, 24, "slam", x=450, w=600); s.txt("SEKURANG-KURANGNYA", 880, 46, 25, "up", x=470, w=560)
    s = A.scene(27, "whip"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("BELAKANG?", 290, 120, 0.0, "slam"); view(s, rr="#2ee07f", mir="#ffc93a"); s.txt("~TAKDE HAD~", 575, 88, 28, "slam", x=450, w=600); s.txt("ASALKAN", 760, 54, 30, "up", x=470, w=560); s.txt("*CERMIN SISI|CUKUP DUA*", 840, 74, 31, "left", x=470, w=560)
    s = A.scene(36, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("KALAU !SALAH!", 290, 112, 0.0, "slam"); s.txt("DENDA BOLEH SAMPAI", 500, 64, 38, "up"); s.odo("2,000", 620, 230, 40); s.obj("doc", 400, 880, 270, 0.1)
    s = A.scene(42, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU PASANG", 290, 84, 0.0, "slam"); s.txt("*BERAPA PERATUS?*", 390, 96, 44, "slam"); s.who("kau", 300, 540, 460, 0.0, "down", "chin", "worry"); s.txt("KOMEN!", 1080, 110, 48, "slam", cls="box")
    s = A.scene(49, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*SIMPAN* & HANTAR", 285, 94, 0.0, "slam")
    for k, (a, b, t) in enumerate((("Cermin depan", "70%", "gold"), ("Tingkap depan", "50%", "gold"), ("Belakang", "BEBAS", "green"))): T.line(s, 440 + k * 205, ICO("car", 110), a, "Asalkan cermin sisi cukup dua" if k == 2 else "Cahaya tembus minimum", .12 + k * .12, t, h=185, size=56, tick=b)
    s = A.scene(56, "zoom"); s.cta("s70-marine-blue", 60, 61, 63, 60, (63, .15), kicker="NAK TANYA PASAL KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "S70 / Saga / Myvi"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Tinted Gelap", pill="KENA SAMAN TAK?", sub="Had 70% & 50%", objs=[dict(img=KIT + "ads/cars/s70-snow-white.webp", x=70, y=820, w=950, h=450)])
