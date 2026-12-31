import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
BGM = "ads_drive.mp3"; OUTRO = ("KIRA ANSURAN SENDIRI, PERCUMA", "#SalamAutomobile")
GOLD = ["saga?", "saga.", "saat.", "ansuran.", "deposit.", "bulanan", "komen.", "bio."]; RED = []
NOTE = [(0, 41, "Contoh: Saga Standard, 9 tahun, kadar 3.3%, deposit 20% (RM8,074). Harga website 31 Dis 2026. Anggaran sahaja, tertakluk kepada bank & profil."), (42, None, "Anggaran sahaja, tertakluk kepada bank & profil.")]
def build(A):
    Z = lambda n: KIT + f"site/{n}.jpg"; g = WORDS[10]["start"]
    def web(at, tr, title, shots, size=84, fx="cut"):
        s = A.scene(at, tr); s.stage(y=1080, halo=(540, 760, 1100)); s.txt(title, 300, size, 0.0, "slam", x=70, w=650, align="left"); T.phone(s, ASSET, 240, 430, 600, 760, shots, fx=fx); T.f0(s); T.timer(s, max(0, s.s0 - g), max(0, s.s0 + s.D - g)); return s
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("BULANAN *SAGA?*", 290, 112, 0.0, "in"); T.f0(s); s.car("saga-ruby-red", 70, 500, 940, 0.0, "cut", sweep=.4); T.f0(s); s.txt("20 SAAT JE!", 1000, 124, 4, "slam", cls="rbox")
    s = A.scene(7, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KIRA DENGAN *AKU*", 290, 100, 0.0, "slam"); s.who("sa", 300, 470, 480, 0.0, "down", "one", "talk")
    web(10, "whip", "*BUKA* WEBSITE", [(Z("A"), 0)], 72, "right")
    s = web(14, "slash", "TEKAN *KIRA*", [(Z("B"), 0)]); T.tap(s, 660, 620, 15)
    s = web(17, "slash", "PILIH *SAGA*", [(Z("C10"), 0)]); T.tap(s, 400, 820, 18)
    s = web(19, "slash", "TARIK *DEPOSIT*", [(Z("C10"), 0)] + [(Z(f"C{v}"), (19, .22 + k * .13)) for k, v in enumerate((12, 14, 16, 18, 20))], 66)
    s = web(21, "flash", "~SIAP!~", [(Z("D20"), 0)], 110); s.txt("RM388 SEBULAN", 1085, 92, 22, "slam", cls="box")
    s = A.scene(25, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TAK PAYAH", 290, 124, 0.0, "slam"); T.line(s, 480, ICO("phone", 130), "Nombor telefon", "Tak perlu isi", 28, "red", h=230, size=72, tick="✕"); T.line(s, 760, ICO("chat", 130), "Tunggu reply", "Kira bila-bila masa", 32, "red", h=230, size=72, tick="✕")
    s = web(35, "slash", "*TUKAR* MODEL", [(Z("Cs"), 0), (Z("Ds"), 40)], 74); s.fx("click-soft", 40, .8)
    s = A.scene(42, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU DAPAT", 300, 100, 0.0, "slam"); s.txt("*BERAPA?*", 410, 170, 44, "slam"); s.who("kau", 310, 620, 440, 0.0, "phone", "down", "smile"); s.txt("KOMEN!", 1085, 104, 46, "slam", cls="box")
    s = A.scene(47, "zoom"); s.cta("saga-ruby-red", 47, 48, 50, 48, (50, .15), kicker="KIRA SENDIRI SEKARANG", l2="*KAT BIO*", foot="LINK KAT BIO", form="Kira ansuran", f=(("MODEL", "Saga / Bezza / Myvi"), ("DEPOSIT", "10%"), ("TEMPOH", "9 tahun")), btn="KIRA ANSURAN")
COVER = dict(title="Bulanan Saga", pill="20 SAAT JE", sub="Kira Sendiri", objs=[dict(img=KIT + "objs/webD.png", x=80, y=690, w=450, h=570), dict(img=KIT + "ads/cars/saga-ruby-red.webp", x=470, y=890, w=590, h=360)])
