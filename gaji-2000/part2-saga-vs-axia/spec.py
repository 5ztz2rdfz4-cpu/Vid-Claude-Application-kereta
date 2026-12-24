import os, sys; sys.path.insert(0, "/home/user/Vid-Claude-Application-kereta/gaji-2000"); import siri as G
BGM = "ads_punchy.mp3"; PART = "PART 2/4"; OUTRO = ("SIRI GAJI RM2,000: PART 2/4", "#SalamAutomobile")
GOLD = ["rm15", "rm493", "rm478", "saga", "axia", "bio"]; RED = ["rm40", "rm662", "rm622"]
NOTE = [(7, 41, "Saga 1.5 Executive vs Axia 1.0 SE CVT, gaji bersih RM2,000. Anggaran: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung.|Nombor dibundarkan. Ikut bank & profil.")]
POPS = [(16, 2.6, "follow", "Follow, ada Part seterusnya"), (27, 2.6, "link", "Kira gaji kau: link kat bio")]
D = dict(a=dict(car="saga-marine-blue", name="Saga", var="1.5 Executive", dep="4,654", ins="1,637", srv="395", sim="169", loan="493", jum="662", baki="1,338"),
         b=dict(car="axia-lava-red", name="Axia", var="1.0 SE CVT", dep="4,422", ins="1,236", srv="490", sim="144", loan="478", jum="622", baki="1,378"))
def build(A):
    a, b = D["a"], D["b"]
    s = A.scene(0); G.hook_loan(s, D, "15", (0, .1), 6, 1, 3)                       # HOOK
    s = A.scene(7, "flash"); G.hook_kos(s, D, "40", 8, 10, 11)
    s = A.scene(12, "whip"); G.loan(s, D, "a", 12, 13, 15, "b", (15, .7))
    s = A.scene(16, "whipl")                                                       # JADUAL
    s.stage(y=1230, halo=(540, 700, 1150), rays=False, grid=False); s.txt("KOS *SEBENAR* SEBULAN", 288, 72, 16, "slam"); G.heads(s, D)
    G.row(s, 616, 92, "Deposit 10%", a["dep"], b["dep"], .3, .4, .2); G.row(s, 718, 92, "Loan bank sebulan", a["loan"], b["loan"], .5, .6, .4)
    G.row(s, 820, 112, "Servis setahun", a["srv"], b["srv"], (17, 0), (18, 0), (16, .35), hi="b"); G.row(s, 942, 112, "Insurans & roadtax setahun", a["ins"], b["ins"], (24, 0), (23, 0), 21, hi="a")
    G.row(s, 1064, 112, "Simpan sebulan<br>(÷ 12)", a["sim"], b["sim"], (28, .1), (28, .25), 27)
    s = A.scene(30, "flash"); G.total(s, D, 0.0, 31, 34, (34, .7), win=((34, 1.15), "AXIA JIMAT *RM40*"))
    s = A.scene(35, "slash"); G.pilih(s, D, "PILIH IKUT *KEPERLUAN*", 35, [("a", "boot", "Boot besar", "Muat banyak barang", 36, 38), ("b", "money", "Lagi jimat", "RM40 lebih rendah sebulan", 40, 41)])
    s = A.scene(42, "flash"); s.cta(b["car"], 43, 46, 48, 45, (49, .15), kicker="NAK KIRA IKUT GAJI KAU?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,000"), ("MODEL IDAMAN", "Saga / Axia"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title="Gaji RM2,000", pill="Saga atau Axia SE?", sub="Beza RM40 Sebulan!", objs=[dict(img=K + "axia-lava-red_m.webp", x=400, y=700, w=640, h=340), dict(img=K + "saga-marine-blue_m.webp", x=10, y=930, w=760, h=380)])
