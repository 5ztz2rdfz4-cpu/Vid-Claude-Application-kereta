import os, sys; sys.path.insert(0, "/home/user/Vid-Claude-Application-kereta/gaji-2000"); import siri as G
BGM = "ads_punchy.mp3"; PART = "PART 2/4"; OUTRO = ("SIRI GAJI RM2,000: PART 2/4", "#SalamAutomobile")
GOLD = ["rm512", "rm493", "saga", "axia", "rm6", "percuma", "bio"]; RED = ["rm662", "rm656"]
NOTE = [(9, 45, "Saga 1.5 Executive vs Axia 1.0 SE CVT, gaji bersih RM2,000. Anggaran: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung.|Ikut bank & profil.")]
POPS = [(14, 2.6, "follow", "Follow, ada Part seterusnya"), (27, 2.6, "link", "Kira gaji kau: link kat bio")]
D = dict(a=dict(car="saga-marine-blue", name="Saga", var="1.5 Executive", otr="44,990", dep="4,654", ins="1,637", srv="395", sim="169", loan="493", jum="662", baki="1,338"),
         b=dict(car="axia-lava-red", name="Axia", var="1.0 SE CVT", otr="46,200", dep="4,742", ins="1,236", srv="490", sim="144", loan="512", jum="656", baki="1,344"))
def build(A):
    a, b = D["a"], D["b"]
    s = A.scene(0)                                     # HOOK
    s.stage(y=1130, halo=(540, 620, 1300)); s.back("?", 430, 760, drift=-30); s.txt("AXIA LAGI", 250, 128, 0.0, "in"); s.txt("*MAHAL*", 376, 190, 2, "slam"); s.txt("DARI SAGA?", 580, 122, 3, "slam")
    s.car(b["car"], 20, 718, 540, .1, "left", z=4, sweep=.7); s.car(a["car"], 530, 728, 530, .25, "right", z=4, sweep=.7)
    for d, x in ((b, 70), (a, 560)): s.el(f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center">{G.lab(d["name"] + " " + d["var"], 29, "#e3c58a", 800)}{G.lab("RM" + d["otr"], 66, "#fff", 900, "letter-spacing:-.02em;margin-top:6px")}</div>', x, 1026, 450, 142, (5, .05 if d is b else .2), "up", cls="panel", z=6, snd="pop")
    G.ring(s, 70, 1026, 450, 142, 7, c="#ff5a6e"); s.stamp("YA!", 400, 742, 130, 8, rot=-10, z=12)
    s.el(G.lab("Harga OTR tanpa insurans", 24, "#b9b9c2", 700, "text-align:center"), 0, 1184, 1080, 32, (5, .3), "fade", z=6, snd=None)
    s = A.scene(9, "whip"); G.loan(s, D, "b", 9, 13, 11, "a", (13, .75))
    s = A.scene(14, "whipl")                           # JADUAL
    s.stage(y=1230, halo=(540, 700, 1150), rays=False, grid=False); s.txt("KOS *SEBENAR* SEBULAN", 288, 72, 14, "slam"); G.heads(s, D)
    G.row(s, 616, 92, "Deposit 10%", a["dep"], b["dep"], .3, .4, .2); G.row(s, 718, 92, "Loan bank sebulan", a["loan"], b["loan"], .5, .6, .4)
    G.row(s, 820, 112, "Servis setahun", a["srv"], b["srv"], (15, 0), (17, 0), 14, hi="b"); G.row(s, 942, 112, "Insurans & roadtax setahun", a["ins"], b["ins"], (24, 0), (23, 0), 21, hi="a")
    G.row(s, 1064, 112, "Simpan sebulan<br>(÷ 12)", a["sim"], b["sim"], (28, .1), (28, .25), 27)
    s = A.scene(30, "flash"); G.total(s, D, 0.0, 31, 34, (34, .75))
    s = A.scene(35, "zoom"); G.beza(s, D, "6", 35, 36, 37)
    s = A.scene(38, "slash"); G.pilih(s, D, "PILIH IKUT *KEPERLUAN*", 38, [("a", "boot", "Boot besar", "Muat banyak barang", 39, 41), ("b", "park", "Senang parking", "Badan kereta kecil", 43, 45)])
    s = A.scene(46, "flash"); s.cta(b["car"], 47, 50, 52, 49, 54, kicker="NAK KIRA IKUT GAJI KAU?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,000"), ("MODEL IDAMAN", "Saga / Axia"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title="Gaji RM2,000", pill="Saga atau Axia SE?", sub="Beza RM6 Je Sebulan", objs=[dict(img=K + "axia-lava-red_m.webp", x=400, y=700, w=640, h=340), dict(img=K + "saga-marine-blue_m.webp", x=10, y=930, w=760, h=380)])
