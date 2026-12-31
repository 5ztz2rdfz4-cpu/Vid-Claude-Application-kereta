import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
import os; HERE = "/home/user/Vid-Claude-Application-kereta/salam-tiktok/2027-01-11_1900-dari-kuantan/"
BGM = "ads_family.mp3"; OUTRO = ("JAUH PUN BOLEH", "#SalamAutomobile"); PART = "CERITA CUSTOMER"
GOLD = ["kuantan.", "mudah", "cepatlah.", "cepat", "cikgu", "boleh.", "bio."]; RED = []
NOTE = [(0, 62, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (63, None, "Tertakluk kepada kelulusan bank & profil.")]
def shade(s): s.html('<div style="position:absolute;left:73px;top:800px;width:934px;height:372px;border-radius:0 0 32px 32px;background:linear-gradient(180deg,rgba(8,8,10,0),rgba(8,8,10,.92) 72%)"></div>')
def build(A):
    s = A.scene(0); shade(s); s.txt("DARI *KUANTAN*", 930, 106, 0.0, "in"); T.f0(s); s.txt("KENAPA CARI AKU?", 1052, 74, 0.0, "in", cls="box"); T.f0(s)
    s = A.scene(8, "flash"); shade(s); s.txt("KENAL MELALUI", 940, 62, 9, "up"); s.txt("*MAK SAUDARA*", 1015, 104, 11, "slam", until=15); s.txt("*CIKGU* AKU DULU", 1020, 88, 15, "slam")
    s = A.scene(19, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*CIKGU* AKU", 330, 150, 0.0, "slam"); s.who("sa5", 290, 560, 500, 0.0, "thumb", "down", "smile", enter="cut", snd=False); s.txt("YANG SUGGEST!", 1085, 92, 22, "slam", cls="box")
    s = A.scene(24, "zoom"); shade(s); s.txt("SEMUA BENDA *MUDAH*", 1010, 80, 26, "slam", until=30); s.txt("RESPOND *CEPAT*", 1010, 94, 30, "slam", until=34); s.txt("*TAK ADA* MASALAH", 1010, 86, 35, "slam")
    s = A.scene(41, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("DUDUK LUAR KL", 300, 116, 0.0, "slam"); s.txt("PUN *BOLEH!*", 425, 136, 44, "slam")
    for j, (ic, t, u, w) in enumerate((("wa", "WhatsApp je", "Tanya dulu, percuma", 46), ("doc", "Hantar dokumen", "Aku semakkan", (47, .25)), ("check", "Guide sampai habis", "Dari borang ke kunci", 49))): T.line(s, 620 + j * 172, ICO(ic, 96), t, u, w, tick="&#10003;" if j == 2 else None, tone="green" if j == 2 else "gold")
    s = A.scene(52, "flash"); shade(s); s.txt("NAK *CEPAT*?", 1010, 106, 55, "slam", until=58); s.txt("NAK *MUDAH*?", 1010, 106, 58, "slam", until=60); s.txt("DIA KATA *CARI AKU*", 1010, 82, 60, "slam")
    s = A.scene(63, "slash"); s.cta("axia-lava-red", 71, 72, 73, 68, 70, kicker="KAU DUDUK NEGERI MANA? KOMEN", l2="*KAT BIO*", foot="LINK KAT BIO")
COVER = dict(title="Dari Pahang", pill="CARI AKU KAT KL", sub="Cerita Dia Sendiri", objs=[dict(img=HERE + "cover/photo.png", x=214, y=690, w=660, h=640)])
