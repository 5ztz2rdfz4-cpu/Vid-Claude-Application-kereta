import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
HERE = "/home/user/Vid-Claude-Application-kereta/salam-tiktok/2027-01-13_1900-ustaz-customer-aku/"
BGM = "ads_family.mp3"; OUTRO = ("TERIMA KASIH, USTAZ", "#SalamAutomobile"); PART = "CERITA CUSTOMER"
GOLD = ["murid", "mengajar", "s70", "baik.", "recommend", "tiktok.", "support", "ustaz.", "s70?", "bio."]; RED = []
NOTE = [(0, 55, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (56, None, "Tertakluk kepada kelulusan bank & profil.")]
def shade(s): s.html('<div style="position:absolute;left:73px;top:800px;width:934px;height:372px;border-radius:0 0 32px 32px;background:linear-gradient(180deg,rgba(8,8,10,0),rgba(8,8,10,.92) 72%)"></div>')
def build(A):
    s = A.scene(0); shade(s); s.txt("USTAZ AKU DULU", 932, 92, 0.0, "in"); T.f0(s); s.txt("CUSTOMER AKU HARI NI", 1045, 66, 0.0, "in", cls="box"); T.f0(s)
    s = A.scene(6, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("DULU DIA", 300, 96, 0.0, "slam", until=10); s.txt("*MENGAJAR AKU*", 405, 122, 8, "slam", until=10); s.who("sa5", 300, 590, 480, 0.0, "down", "down", "smile", enter="cut", snd=False, until=10)
    s.txt("HARI NI, AKU SERAH", 300, 80, 10, "slam"); s.txt("*S70* DIA!", 395, 156, 14, "slam"); s.car("s70-armour-silver", 40, 620, 1000, 12, "right")
    s = A.scene(16, "zoom"); shade(s); s.txt("SELALU IKUT", 935, 66, 17, "up"); s.txt("*LIVE TIKTOK* AKU", 1015, 88, 21, "slam")
    s = A.scene(26, "flash"); shade(s); s.txt("SERVIS *BAIK*", 1010, 116, 28, "slam", until=30); s.txt("DIA *RECOMMEND*", 1010, 92, 32, "slam")
    s = A.scene(41, "zoom"); shade(s); s.txt("IKUT *PROGRAM* USTAZ", 1010, 72, 45, "slam", until=49); s.txt("JADI DIA *SUPPORT*", 1010, 86, 53, "slam")
    s = A.scene(56, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TERIMA KASIH,", 300, 104, 0.0, "slam"); s.txt("*USTAZ*", 415, 160, 58, "slam"); s.who("sa5", 290, 610, 470, 0.0, "thumb", "down", "smile", enter="cut", snd=False); s.txt("TAG CIKGU KAU", 1085, 86, 60, "slam", cls="box")
    s = A.scene(67, "slash"); s.cta("s70-armour-silver", 71, 72, 73, 69, 70, kicker="NAK TANYA PASAL S70?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 4,___"), ("MODEL IDAMAN", "Proton S70"), ("NO. WHATSAPP", "01_-___ ____")))
COVER = dict(title="Ustaz Aku Dulu", pill="CUSTOMER AKU", sub="Proton S70", objs=[dict(img=HERE + "cover/photo.png", x=60, y=700, w=560, h=560), dict(img=KIT + "ads/cars/s70-armour-silver.webp", x=420, y=1010, w=640)])
