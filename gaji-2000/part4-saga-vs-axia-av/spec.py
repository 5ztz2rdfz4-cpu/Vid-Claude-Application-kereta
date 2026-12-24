import os, sys; sys.path.insert(0, "/home/user/Vid-Claude-Application-kereta/gaji-2000"); import siri as G
BGM = "ads_punchy.mp3"; PART = "PART 4/4"; OUTRO = ("SIRI GAJI RM2,000: PART 4/4", "#SalamAutomobile")
GOLD = ["rm3", "rm547", "rm573", "saga", "axia", "rm20", "keperluan", "bio"]; RED = ["rm728", "rm725", "ansuran"]
NOTE = [(8, 40, "Saga 1.5 Premium vs Axia 1.0 AV CVT, gaji bersih RM2,000. Anggaran: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung.|Nombor dibundarkan. Ikut bank & profil.")]
POPS = [(13, 2.6, "follow", "Follow untuk tips kereta setiap hari"), (22, 2.4, "link", "Kira gaji kau: link kat bio")]
D = dict(a=dict(car="saga-snow-white", name="Saga", var="1.5 Premium", dep="5,167", ins="1,774", srv="395", sim="181", loan="547", jum="728", baki="1,272"),
         b=dict(car="axia-coral-blue", name="Axia", var="1.0 AV CVT", dep="5,301", ins="1,335", srv="490", sim="152", loan="573", jum="725", baki="1,275"))
def build(A):
    a, b = D["a"], D["b"]
    s = A.scene(0)                                     # HOOK
    s.stage(y=1130, halo=(540, 620, 1300)); s.txt("BEZA", 250, 140, 0.0, "in"); s.odo("3", 372, 400, (0, .1), dur_=.6, z=7); s.txt("SEBULAN JE!", 822, 118, 2, "slam", cls="rbox", rot=-2)
    s.car(a["car"], 10, 990, 530, .15, "left", z=4, sweep=None, dark=4); s.car(b["car"], 545, 985, 510, .3, "right", z=4, sweep=None, dark=7); G.vs(s, 1040, 6, d=130)
    s = A.scene(8, "whip"); G.loan(s, D, "a", 8, 10, 12, "a", (12, .7))
    s = A.scene(13, "whipl")                           # JADUAL
    s.stage(y=1230, halo=(540, 700, 1150), rays=False, grid=False); s.txt("KOS *SEBENAR* SEBULAN", 288, 72, 13, "slam"); G.heads(s, D)
    G.row(s, 616, 92, "Deposit 10%", a["dep"], b["dep"], .3, .4, .2); G.row(s, 718, 92, "Loan bank sebulan", a["loan"], b["loan"], .5, .6, .4)
    G.row(s, 820, 112, "Insurans & roadtax setahun", a["ins"], b["ins"], 14, 15, 13, hi="a"); G.row(s, 942, 112, "Servis setahun", a["srv"], b["srv"], (17, .1), 18, 17, hi="b")
    G.row(s, 1064, 112, "Simpan sebulan<br>(÷ 12)", a["sim"], b["sim"], (22, 0), (22, .15), 21)
    s = A.scene(24, "flash"); G.total(s, D, 0.0, 25, 27, (27, .75))
    s = A.scene(28, "slash")                           # RUMUSAN 4 PART
    s.stage(y=1170, halo=(540, 740, 1200), speed=1.5); s.txt("4 PERBANDINGAN", 288, 100, 28, "slam")
    for k, (p, ca, cb, l, v) in enumerate((("1", "saga-marine-blue", "bezza-garnet-red", "Saga Executive|Bezza X", "15"), ("2", "saga-marine-blue", "axia-lava-red", "Saga Executive|Axia SE", "6"), ("3", "saga-ruby-red", "bezza-ivory-white", "Saga Premium|Bezza Advance", "5"), ("4", "saga-snow-white", "axia-coral-blue", "Saga Premium|Axia AV", "3"))):
        y = 424 + k * 196; at = .12 + k * .22; s.el("", 70, y, 940, 178, at, "left" if k % 2 == 0 else "right", cls="panel", z=3, snd="whoosh-short")
        s.car(ca, 92, y + 12, 200, at + .1, "zoom", z=5, snd=False, sweep=None); s.car(cb, 196, y + 74, 200, at + .16, "zoom", z=6, snd=False, sweep=None)
        s.el(G.lab(l.split("|")[0], 33, "#fff", 900) + G.lab("vs " + l.split("|")[1], 33, "#e3c58a", 800, "margin-top:8px"), 430, y + 48, 330, 90, at + .1, "fade", z=6, snd=None)
        s.el(G.lab("BEZA", 22, "#a9a9b2", 800, "letter-spacing:.14em;text-align:center") + f'<div class="g-text" style="font-size:78px;font-weight:900;letter-spacing:-.03em;text-align:center;line-height:1.05">RM{v}</div>', 752, y + 32, 240, 120, (30, k * .16), "pop", z=7, snd="ping" if k == 0 else "pop")
        G.ring(s, 70, y, 940, 178, (33, 0), r=34)
    s = A.scene(34, "whip"); G.pilih(s, D, "PILIH IKUT *KEPERLUAN*", 34, [("a", "engine", "Enjin 1.5 liter", "Enjin dan boot lagi besar", (34, .25), (35, 0)), ("b", "park", "Senang parking", "Badan kereta kecil", 37, (37, .3))], until=38)
    q = s.el('<div style="display:flex;justify-content:center;gap:22px;font-size:76px;font-weight:900;letter-spacing:-.02em;white-space:nowrap;line-height:1.1"><span>BUKAN IKUT</span><span style="position:relative;color:#a9a9b2">ANSURAN<span id="%%l" style="position:absolute;left:-3%;top:44%;width:106%;height:12px;border-radius:8px;background:#ff3b52;transform-origin:0 50%"></span></span></div>', 0, 290, 1080, 92, 38, "slam", z=8)
    s.add(f'tl.fromTo("#{q}l",{{scaleX:0,rotation:-3}},{{scaleX:1,rotation:-3,duration:.2,ease:"power4.out"}},{s.L((40, .1)):.3f});'); s.fx("whoosh-short", (40, .1), .34)
    s = A.scene(41, "flash"); s.cta(b["car"], 42, 46, 48, 45, (49, .2), kicker="NAK KIRA IKUT GAJI KAU?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,000"), ("MODEL IDAMAN", "Saga / Axia"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title="Beza RM3 Je!", pill="Saga Premium atau Axia AV?", sub="Gaji RM2,000, Pilih Mana?", objs=[dict(img=K + "saga-snow-white_m.webp", x=380, y=700, w=680, h=340), dict(img=K + "axia-coral-blue_m.webp", x=20, y=930, w=700, h=380)])
