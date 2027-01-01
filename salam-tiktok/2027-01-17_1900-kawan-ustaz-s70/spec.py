import sys, os; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
HERE = "/home/user/Vid-Claude-Application-kereta/salam-tiktok/2027-01-17_1900-kawan-ustaz-s70/"
BGM = "ads_family.mp3"; OUTRO = ("KAWAN BAWA KAWAN", "#SalamAutomobile"); PART = "CERITA CUSTOMER"
GOLD = ["mesra,", "mudah.", "ustaz", "nabil", "gembira", "hitam", "s70", "flagship", "181", "mudah", "ramai", "percaya,", "kawan.", "bio."]; RED = []
NOTE = [(0, 41, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (42, 48, "Angka Proton untuk S70 Flagship X 2026 (1.5L i-GT turbo)."), (49, 65, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (66, None, "Tertakluk kepada kelulusan bank & profil.")]
def shade(s): s.html('<div style="position:absolute;left:73px;top:800px;width:934px;height:372px;border-radius:0 0 32px 32px;background:linear-gradient(180deg,rgba(8,8,10,0),rgba(8,8,10,.92) 72%)"></div>')
def build(A):
    s = A.scene(0); shade(s); s.txt("KAWAN *USTAZ*", 930, 108, 0.0, "in"); T.f0(s); s.txt("PUN BELI DENGAN AKU", 1052, 64, 0.0, "in", cls="box"); T.f0(s)
    s = A.scene(6, "flash"); shade(s); s.txt("INGAT *USTAZ*?", 1010, 104, 0.0, "slam", until=10); s.txt("NI *KAWAN DIA*", 1010, 104, 10, "slam")
    s = A.scene(14, "zoom"); shade(s); s.txt("KENAL DARI *USTAZ*", 1010, 78, 18, "slam")
    s = A.scene(20, "flash"); shade(s); s.txt("SELALU TENGOK", 935, 66, 22, "up"); s.txt("*VIDEO AKU*", 1010, 118, 25, "slam")
    s = A.scene(29, "zoom"); shade(s); s.txt("HARI NI *GEMBIRA*", 1010, 86, 31, "slam", until=38); s.txt("DAPAT WARNA *HITAM*", 1010, 82, 38, "slam")
    s = A.scene(42, "flash"); shade(s); s.txt("S70 *FLAGSHIP X*", 1010, 92, 0.0, "slam", until=45); s.txt("TURBO *181 PS*", 1000, 112, 45, "slam")
    s = A.scene(49, "flash"); shade(s); s.txt("URUSAN *MUDAH*", 1010, 98, 50, "slam")
    s = A.scene(52, "zoom"); shade(s); s.txt("*RAMAI* YANG MINTAK", 1010, 76, 55, "slam")
    s = A.scene(60, "flash"); shade(s); s.txt("1 CUSTOMER *PERCAYA*", 1010, 76, 0.0, "slam", until=63); s.txt("DIA *BAWA KAWAN*", 1010, 84, 63, "slam")
    s = A.scene(66, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU BELI KERETA", 300, 96, 0.0, "slam"); s.txt("*SEBAB APA?*", 405, 140, 67, "slam")
    for j, (ic, t, u, w) in enumerate((("family", "Kawan recommend", "Dia dah rasa dulu", 68), ("search", "Survey sendiri", "Banding satu-satu", 71))): T.line(s, 620 + j * 190, ICO(ic, 96), t, u, w)
    s.txt("KOMEN!", 1030, 92, 73, "slam", cls="box")
    s = A.scene(74, "slash"); s.cta("s70-marine-blue", 77, 78, 79, 75, 76, kicker="NAK TANYA PASAL S70?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 4,___"), ("MODEL IDAMAN", "Proton S70"), ("NO. WHATSAPP", "01_-___ ____")))
COVER = dict(title="Kawan Ustaz", pill="PUN BELI JUGA", sub="Proton S70 Flagship X", objs=[dict(img=HERE + "cover/photo.png", x=194, y=690, w=700, h=640)])
