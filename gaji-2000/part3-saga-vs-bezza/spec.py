import os, sys; sys.path.insert(0, "/home/user/Vid-Claude-Application-kereta/gaji-2000"); import siri as G
BGM = "ads_punchy.mp3"; PART = "PART 3/4"; OUTRO = ("SIRI GAJI RM2,000: PART 3/4", "#SalamAutomobile")
GOLD = ["rm31", "rm547", "rm578", "saga", "bezza", "rm5", "keperluan", "bio"]; RED = ["rm728", "rm723"]
NOTE = [(10, 42, "Saga 1.5 Premium vs Bezza 1.3 Advance Auto, gaji bersih RM2,000. Anggaran: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung.|Nombor dibundarkan. Ikut bank & profil.")]
POPS = [(17, 2.6, "follow", "Follow, ada Part terakhir"), (25, 2.6, "link", "Kira gaji kau: link kat bio")]
D = dict(a=dict(car="saga-ruby-red", name="Saga", var="1.5 Premium", dep="5,167", ins="1,774", srv="395", sim="181", loan="547", jum="728", baki="1,272"),
         b=dict(car="bezza-ivory-white", name="Bezza", var="1.3 Advance Auto", dep="5,346", ins="1,346", srv="402", sim="146", loan="578", jum="723", baki="1,277"))
def build(A):
    a, b = D["a"], D["b"]
    s = A.scene(0)                                     # HOOK
    s.stage(y=1130, halo=(540, 640, 1300)); s.txt("LOAN *SAGA*", 250, 134, 0.0, "in"); s.odo("31", 392, 330, (0, .1), dur_=.7, z=7); s.txt("LAGI MURAH", 772, 122, 3, "slam", cls="box", rot=-2, until=7)
    s.car(a["car"], 20, 900, 600, .1, "left", z=5, sweep=.7); s.car(b["car"], 560, 952, 500, 6, "right", z=4, sweep=.6)
    s.txt("!TAPI...!", 752, 168, 7, "slam", z=9); s.shake((7, .2), 14); s.fx("impact-bass-1", 7, .4)
    s = A.scene(10, "whip"); G.loan(s, D, "a", 10, 12, 16, "a", (16, .7))
    s = A.scene(17, "whipl")                           # JADUAL
    s.stage(y=1230, halo=(540, 700, 1150), rays=False, grid=False); s.txt("KOS *SEBENAR* SEBULAN", 288, 72, 17, "slam"); G.heads(s, D)
    G.row(s, 616, 92, "Deposit 10%", a["dep"], b["dep"], .3, .4, .2); G.row(s, 718, 92, "Loan bank sebulan", a["loan"], b["loan"], .5, .6, .4)
    G.row(s, 820, 112, "Insurans & roadtax setahun", a["ins"], b["ins"], 20, 21, 19, hi="a"); G.row(s, 942, 112, "Servis setahun", a["srv"], b["srv"], (24, 0), (24, .15), 23)
    G.row(s, 1064, 112, "Simpan sebulan<br>(÷ 12)", a["sim"], b["sim"], (25, .1), (25, .25), 25)
    s = A.scene(27, "flash"); G.total(s, D, 0.0, 29, 31, (31, .75))
    s = A.scene(32, "zoom"); G.beza(s, D, "5", 32, 33, 34)
    s = A.scene(35, "slash")                           # JANGAN PILIH IKUT LOAN -> PILIH IKUT KEPERLUAN
    s.stage(y=1150, halo=(540, 700, 1200), tone="red", speed=1.4); s.txt("JANGAN PILIH", 330, 118, 35, "slam"); s.txt("IKUT", 470, 118, 37, "slam", until=None); s.strike("LOAN JE", 640, 190, 38, cut=(39, .1))
    s.car(a["car"], 30, 900, 500, .1, "left", z=4, snd=False); s.car(b["car"], 550, 900, 500, .16, "right", z=4, snd=False)
    s = A.scene(40, "whip"); G.pilih(s, D, "PILIH IKUT *KEPERLUAN*", 40, [("a", "engine", "Enjin 1.5 liter", "Enjin lagi besar", (40, .15), (40, .35)), ("b", "boot", "Boot lagi besar", "Muat banyak barang", (41, .1), (41, .35))])
    s = A.scene(43, "flash"); s.cta(a["car"], 44, 48, 50, 47, (51, .2), kicker="NAK TAHU LAYAK YANG MANA?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,000"), ("MODEL IDAMAN", "Saga / Bezza"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title="Gaji RM2,000", pill="Saga atau Bezza Advance?", sub="Beza RM5 Je Sebulan", objs=[dict(img=K + "saga-ruby-red_m.webp", x=10, y=700, w=660, h=330), dict(img=K + "bezza-ivory-white_m.webp", x=330, y=940, w=740, h=370)])
