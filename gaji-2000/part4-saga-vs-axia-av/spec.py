import os, sys; sys.path.insert(0, "/home/user/Vid-Claude-Application-kereta/gaji-2000"); import siri as G
BGM = "ads_punchy.mp3"; PART = "PART 4/4"; OUTRO = ("SIRI GAJI RM2,000: PART 4/4", "#SalamAutomobile")
GOLD = ["rm3", "rm547", "rm544", "saga", "axia", "rm40", "bio"]; RED = ["rm32", "rm728", "rm696"]
NOTE = [(8, 42, "Saga 1.5 Premium vs Axia 1.0 AV CVT, gaji bersih RM2,000. Anggaran: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung.|Nombor dibundarkan. Ikut bank & profil.")]
POPS = [(17, 2.6, "follow", "Follow untuk tips kereta setiap hari"), (26, 2.6, "link", "Kira gaji kau: link kat bio")]
D = dict(a=dict(car="saga-snow-white", name="Saga", var="1.5 Premium", dep="5,167", ins="1,774", srv="395", sim="181", loan="547", jum="728", baki="1,272"),
         b=dict(car="axia-coral-blue", name="Axia", var="1.0 AV CVT", dep="5,031", ins="1,335", srv="490", sim="152", loan="544", jum="696", baki="1,304"))
def build(A):
    a, b = D["a"], D["b"]
    s = A.scene(0); G.hook_loan(s, D, "3", (0, .1), 7, 1, 4, dark=True)              # HOOK
    s = A.scene(8, "flash"); G.hook_kos(s, D, "32", 9, 11, 12)
    s = A.scene(13, "whip"); G.loan(s, D, "a", 13, 14, 16, "b", (16, .7))
    s = A.scene(17, "whipl")                                                       # JADUAL
    s.stage(y=1230, halo=(540, 700, 1150), rays=False, grid=False); s.txt("KOS *SEBENAR* SEBULAN", 288, 72, 17, "slam"); G.heads(s, D)
    G.row(s, 616, 92, "Deposit 10%", a["dep"], b["dep"], .3, .4, .2); G.row(s, 718, 92, "Loan bank sebulan", a["loan"], b["loan"], .5, .6, .4)
    G.row(s, 820, 112, "Servis setahun", a["srv"], b["srv"], (18, 0), (19, 0), (17, .35), hi="b"); G.row(s, 942, 112, "Insurans & roadtax setahun", a["ins"], b["ins"], (23, 0), (24, 0), 22, hi="a")
    G.row(s, 1064, 112, "Simpan sebulan<br>(÷ 12)", a["sim"], b["sim"], (26, .25), (26, .4), 26)
    s = A.scene(28, "flash"); G.total(s, D, 0.0, 29, 31, (31, .7), win=((31, 1.2), "AXIA JIMAT *RM32*"))
    s = A.scene(32, "slash")                                                       # RUMUSAN 4 PART
    s.stage(y=1170, halo=(540, 740, 1200), speed=1.5); s.txt("RUMUSAN 4 PART", 288, 100, 32, "slam")
    for k, (ca, cb, l, v) in enumerate((("saga-marine-blue", "bezza-garnet-red", "Saga Executive|Bezza X", "15"), ("saga-marine-blue", "axia-lava-red", "Saga Executive|Axia SE", "40"), ("saga-ruby-red", "bezza-ivory-white", "Saga Premium|Bezza Advance", "5"), ("saga-snow-white", "axia-coral-blue", "Saga Premium|Axia AV", "32"))):
        y = 424 + k * 196; at = .08 + k * .16; s.el("", 70, y, 940, 178, at, "left" if k % 2 == 0 else "right", cls="panel", z=3, snd="whoosh-short")
        s.car(ca, 92, y + 12, 200, at + .1, "zoom", z=5, snd=False, sweep=None); s.car(cb, 196, y + 74, 200, at + .16, "zoom", z=6, snd=False, sweep=None)
        s.el(G.lab(l.split("|")[0], 33, "#fff", 900) + G.lab("vs " + l.split("|")[1], 33, "#e3c58a", 800, "margin-top:8px"), 430, y + 48, 330, 90, at + .1, "fade", z=6, snd=None)
        s.el(G.lab("BEZA", 22, "#a9a9b2", 800, "letter-spacing:.14em;text-align:center") + f'<div class="g-text" style="font-size:78px;font-weight:900;letter-spacing:-.03em;text-align:center;line-height:1.05">RM{v}</div>', 752, y + 32, 240, 120, (33, k * .14), "pop", z=7, snd="ping" if k == 0 else "pop")
    G.ring(s, 70, 424 + 196, 940, 178, 36)
    s = A.scene(37, "whip")                                                        # KIRA SEMUA KOS, BARU PILIH
    s.stage(y=1150, halo=(540, 700, 1200), speed=1.5); s.txt("KIRA *SEMUA KOS*", 288, 104, (37, .1), "slam")
    for k, (ic, t) in enumerate((("bank", "Loan bank"), ("shield", "Insurans & roadtax"), ("wrench", "Servis"))): s.pill(t, 210, 432 + k * 118, (37, .3 + k * .24), ic, size=50, frm="left" if k % 2 == 0 else "right")
    s.txt("BARU PILIH!", 806, 124, 41, "slam", cls="box", rot=-3, z=9); s.car(a["car"], 30, 976, 500, .1, "left", z=4, snd=False); s.car(b["car"], 560, 970, 490, .18, "right", z=4, snd=False)
    s = A.scene(43, "flash"); s.cta(b["car"], 44, 47, 49, 46, (50, .2), kicker="NAK KIRA IKUT GAJI KAU?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,000"), ("MODEL IDAMAN", "Saga / Axia"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title="Loan Beza RM3 Je", pill="Saga Premium atau Axia AV?", sub="Kos Sebenar Beza RM32!", objs=[dict(img=K + "saga-snow-white_m.webp", x=380, y=700, w=680, h=340), dict(img=K + "axia-coral-blue_m.webp", x=20, y=930, w=700, h=380)])
