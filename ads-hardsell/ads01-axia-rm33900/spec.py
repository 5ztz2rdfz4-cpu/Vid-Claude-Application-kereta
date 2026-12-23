BGM = "ads_punchy.mp3"
OUTRO = ("PERODUA AXIA", "#SalamAutomobile")
GOLD = ["auto", "axia", "percuma", "sekarang"]
NOTE = [(4, 13, "Harga OTR Perodua Axia G (CVT), tanpa insurans."), (14, None, "Harga OTR Axia G tanpa insurans. Bulanan anggaran: deposit 10%, 9 tahun,|termasuk insurans. Tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(0)                                   # HOOK
    s.stage(y=1000, speed=1.6); s.back("AXIA", 500, 420)
    s.car("axia-lava-red", 10, 640, 1060, 0.0, "left", sweep=.9)
    s.txt("KERETA BARU", 300, 128, 0.0, "in", until=4); s.txt("*GEAR AUTO*", 436, 150, 2, "slam", until=4)
    s.zoom(2, 1.05); s.odo("33,900", 330, 236, 4, dur_=1.35); s.zoom((4, 1.35), 1.1); s.txt("JE!", 556, 124, 5, "slam", x=690, w=330, cls="rbox", rot=-8)
    s = A.scene(6, "slash")                          # harga turun
    s.stage(y=1000); s.back("AXIA", 500, 420, 90)
    s.txt("PERODUA", 300, 62, 6, "up", ls=.3, until=9); s.txt("*AXIA*", 360, 210, 7, "slam", until=9)
    s.swap(["axia-coral-blue", "axia-ivory-white", "axia-lava-red"], [0.0, 8, 9], 40, 650, 1000)
    s.strike("RM38,600", 316, 128, 9, cut=12); s.txt("*RM33,900*", 452, 184, 12, "slam")
    s.star("TURUN", "RM4,700", 60, 610, 330, 13, s1=46, s2=62)
    s = A.scene(14, "zoom")                          # bulanan
    s.stage(y=985, halo=(540, 640, 1000)); s.txt("BULANAN?", 420, 170, 14, "slam", until=15); s.txt("ANGGARAN SEBULAN", 300, 56, 15, "up", ls=.12)
    s.odo("378", 372, 340, 16, dur_=.95); s.txt("JE!", 700, 110, 17, "slam", x=700, w=300, cls="rbox", rot=-8)
    s.car("axia-ivory-white", 110, 800, 860, .05, "left", sweep=.8)
    s = A.scene(19, "whip")                          # sebab senang
    s.stage(y=1020)
    s.photo("axia-kabin-0", 60, 300, 960, 640, 0.0, 21, "zoom", "Jimat *minyak*", "Enjin 1.0L, gear D-CVT", "fuel"); s.photo("axia-dash-0", 60, 300, 960, 640, 21, 23, "right", "Senang *parking*", "Ada sensor belakang", "park")
    s.car("axia-coral-blue", 250, 800, 760, .1, "right", until=23, exit="right")
    s.back("1.0L", 470, 420); s.txt("ENJIN *1.0L*", 310, 148, 23, "slam"); s.txt("cukup untuk hari-hari", 480, 62, 26, "pop", cls="dbox"); s.car("axia-lava-red", 30, 640, 1020, 23, "left")
    s = A.scene(29, "slash")                         # emosi
    s.stage(y=1000, halo=(540, 700, 1100)); s.txt("KERETA *PERTAMA* KAU", 306, 82, 29, "left"); s.txt("TAK PAYAH TUNGGU", 418, 92, 32, "right"); s.txt("KAYA DULU", 536, 150, 35, "slam", cls="box", rot=-3)
    s.car("axia-ivory-white", 60, 680, 960, .15, "up", sweep=1.1); s.zoom(35, 1.04)
    s = A.scene(37, "flash"); s.cta("axia-lava-red", 37, 38, 39, 40, 42, f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Perodua Axia"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Axia Gear Auto', pill='RM33,900 Je!', sub='Anggaran RM378 Sebulan', objs=[dict(img=K + "cars/axia-lava-red_m.webp", x=50, y=735, w=990, h=500)])
