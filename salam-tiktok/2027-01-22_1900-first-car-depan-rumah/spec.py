import sys, os; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
HERE = "/home/user/Vid-Claude-Application-kereta/salam-tiktok/2027-01-22_1900-first-car-depan-rumah/"
MAXD = 60; BGM = "ads_family.mp3"; OUTRO = ("FIRST CAR KAU BILA?", "#SalamAutomobile"); PART = "CERITA CUSTOMER"
GOLD = ["first", "car", "rumah!", "membantulah", "axia", "experience", "boleh.", "good", "pertama", "bio."]; RED = []
NOTE = [(0, 67, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (68, None, "Tertakluk kepada kelulusan bank & profil.")]
def shade(s): s.html('<div style="position:absolute;left:73px;top:800px;width:934px;height:372px;border-radius:0 0 32px 32px;background:linear-gradient(180deg,rgba(8,8,10,0),rgba(8,8,10,.92) 72%)"></div>')
def card(s, a=1.12, b=1.0):
    i = s.html('<div style="position:absolute;left:70px;top:285px;width:940px;height:890px;border-radius:34px;border:3px solid rgba(226,184,104,.85);box-shadow:0 30px 70px rgba(0,0,0,.6);overflow:hidden"><img id="%%m" src="assets/img/fam.webp" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/></div>')
    s.add(f'tl.fromTo("#{i}m",{{scale:{a}}},{{scale:{b},duration:{s.D},ease:"none"}},0);'); shade(s)
def build(A):
    s = A.scene(0); card(s); s.txt("*FIRST CAR* DIA", 925, 108, 0.0, "in"); T.f0(s); s.txt("SAMPAI DEPAN RUMAH!", 1050, 66, 0.0, "in", cls="box"); T.f0(s)
    s = A.scene(6, "flash"); shade(s); s.txt("BANYAK *MEMBANTU*", 1010, 82, 7, "slam", until=9); s.txt("BARU NAK AMBIL", 930, 64, 11, "up"); s.txt("*FIRST CAR*", 1005, 128, 14, "slam")
    s = A.scene(17, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("PERODUA", 300, 96, 0.0, "slam"); s.txt("*AXIA SE*", 395, 170, 18, "slam"); s.car("axia-coral-blue", 60, 640, 960, 0.0, "right")
    s = A.scene(20, "flash"); shade(s); s.txt("GOOD *EXPERIENCE*", 1010, 88, 21, "slam")
    s = A.scene(24, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("SIBUK KERJA", 300, 124, 0.0, "slam"); s.txt("PUN *BOLEH!*", 430, 140, 26, "slam")
    for j, (ic, t, u, w) in enumerate((("wa", "WhatsApp je", "Tanya dulu, percuma", 0.1), ("doc", "Hantar dokumen", "Aku semakkan", 0.35), ("check", "Aku guide", "Dari borang ke kunci", 0.6))): T.line(s, 640 + j * 170, ICO(ic, 96), t, u, w, tick="&#10003;" if j == 2 else None, tone="green" if j == 2 else "gold")
    s = A.scene(28, "flash"); shade(s); s.txt("DIA *BEKERJA*", 1010, 100, 36, "slam", until=37); s.txt("*SUSAH* NAK CUTI", 1010, 92, 37, "slam")
    s = A.scene(41, "zoom"); shade(s); s.txt("PROSES TETAP *GOOD*", 1010, 80, 42, "slam")
    s = A.scene(46, "flash"); shade(s); s.txt("NAK AMBIL *FIRST CAR?*", 1010, 76, 51, "slam", until=53); s.txt("CARI *BAM BIL!*", 1010, 112, 54, "slam", until=62); s.txt("PROSES DIA *GOOD*", 1010, 88, 64, "slam")
    s = A.scene(68, "slash"); card(s, 1.0, 1.1); s.txt("ORANG *PERTAMA*", 925, 92, 0.0, "slam"); s.txt("KAU NAK BAWA, SIAPA?", 1045, 62, 71, "slam", cls="box")
    s = A.scene(78, "slash"); s.cta("axia-coral-blue", 81, 82, 83, 79, 80, kicker="SIAPA ORANG PERTAMA? KOMEN", l2="*KAT BIO*", foot="LINK KAT BIO")
COVER = dict(title="First Car Dia", pill="DEPAN RUMAH!", sub="Delivery Perodua Axia", objs=[dict(img=HERE + "cover/photo.png", x=194, y=690, w=700, h=640)])
