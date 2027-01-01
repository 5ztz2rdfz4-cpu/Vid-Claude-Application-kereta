import sys, os; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
HERE = "/home/user/Vid-Claude-Application-kereta/salam-tiktok/2027-01-17_1900-kawan-ustaz-s70/"
MAXD = 60; BGM = "ads_family.mp3"; OUTRO = ("KAWAN BAWA KAWAN", "#SalamAutomobile"); PART = "CERITA CUSTOMER"
GOLD = ["mesra,", "mudah.", "ustaz", "aziz", "aziz.", "nabil", "gembira", "hitam", "s70", "flagship", "181", "mudah", "ramai", "percaya,", "kawan.", "bio."]; RED = []
NOTE = [(0, 50, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (51, 57, "Angka Proton untuk S70 Flagship X 2026 (1.5L i-GT turbo)."), (58, 95, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (96, None, "Tertakluk kepada kelulusan bank & profil.")]
def shade(s): s.html('<div style="position:absolute;left:73px;top:800px;width:934px;height:372px;border-radius:0 0 32px 32px;background:linear-gradient(180deg,rgba(8,8,10,0),rgba(8,8,10,.92) 72%)"></div>')
def build(A):
    s = A.scene(0); shade(s); s.txt("KAWAN *USTAZ*", 930, 108, 0.0, "in"); T.f0(s); s.txt("PUN BELI DENGAN AKU", 1052, 64, 0.0, "in", cls="box"); T.f0(s)
    s = A.scene(6, "flash"); shade(s); s.txt("INGAT *USTAZ*?", 1010, 104, 0.0, "slam", until=10); s.txt("NI *KAWAN DIA*", 1010, 104, 10, "slam")
    s = A.scene(14, "zoom"); shade(s); s.txt("KENAL DARI", 935, 66, 18, "up"); s.txt("*USTAZ AZIZ*", 1010, 118, 19, "slam")
    s = A.scene(29, "flash"); shade(s); s.txt("SELALU TENGOK", 935, 66, 31, "up"); s.txt("*VIDEO AKU*", 1010, 118, 34, "slam")
    s = A.scene(38, "zoom"); shade(s); s.txt("HARI NI *GEMBIRA*", 1010, 86, 40, "slam", until=47); s.txt("DAPAT WARNA *HITAM*", 1010, 82, 47, "slam")
    s = A.scene(51, "flash"); shade(s); s.txt("S70 *FLAGSHIP X*", 1010, 92, 0.0, "slam", until=54); s.txt("TURBO *181 PS*", 1000, 112, 54, "slam")
    s = A.scene(58, "flash"); shade(s); s.txt("URUSAN *MUDAH*", 1010, 98, 59, "slam")
    s = A.scene(61, "zoom"); shade(s); s.txt("*RAMAI* YANG MINTAK", 1010, 76, 64, "slam")
    s = A.scene(69, "zoom"); shade(s); s.txt("NAK BELI *KERETA?*", 1010, 84, 71, "slam", until=76); s.txt("JUMPA *NABIL*", 1010, 104, 76, "slam", until=84); s.txt("URUSAN *MESRA, MUDAH*", 1010, 60, 86, "slam")
    s = A.scene(90, "flash"); shade(s); s.txt("1 CUSTOMER *PERCAYA*", 1010, 76, 0.0, "slam", until=93); s.txt("DIA *BAWA KAWAN*", 1010, 84, 93, "slam")
    s = A.scene(96, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU BELI KERETA", 300, 96, 0.0, "slam"); s.txt("*SEBAB APA?*", 405, 140, 97, "slam")
    for j, (ic, t, u, w) in enumerate((("family", "Kawan recommend", "Dia dah rasa dulu", 98), ("search", "Survey sendiri", "Banding satu-satu", 101))): T.line(s, 620 + j * 190, ICO(ic, 96), t, u, w)
    s.txt("KOMEN!", 1030, 92, 103, "slam", cls="box")
    s = A.scene(104, "slash"); s.cta("s70-marine-blue", 107, 108, 109, 105, 106, kicker="NAK TANYA PASAL S70?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 4,___"), ("MODEL IDAMAN", "Proton S70"), ("NO. WHATSAPP", "01_-___ ____")))
COVER = dict(title="Kawan Ustaz", pill="PUN BELI JUGA", sub="Proton S70 Flagship X", objs=[dict(img=HERE + "cover/photo.png", x=194, y=690, w=700, h=640)])
