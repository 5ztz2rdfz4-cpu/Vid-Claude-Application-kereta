import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T; q = T.cue

BGM = "ads_tense.mp3"; OUTRO = ("HUJAN: LAMPU, BUKAN HAZARD", "#SalamAutomobile")
GOLD = ["betul,", "lampu", "perlahankan", "jauhkan", "selamat.", "bio."]; RED = ["hazard?", "silap", "jangan", "hazard", "hazard."]
NOTE = [(q("jpj"), q("sebabnya"), "Peringatan JPJ, Julai 2026: hazard bukan untuk kereta yang bergerak."), (q("sebabnya"), q("yang"), "Pada kebanyakan kereta, hazard ambil alih lampu signal."), (q("klik"), None, "Ilustrasi sahaja.")]
def build(A):
    def belakang(s, x, y, w, on=True):
        i = s.el(T.rear(), x, y, w, w * 470 / 700, 0.0, "cut", snd=None); T.f0(s)
        if on: T.flick(s, f"#{i}lL,#{i}lR")
        else: s.add(f'tl.set("#{i}lL,#{i}lR",{{opacity:0}},0);')
        return i
    s = A.scene(0); s.stage(y=1110, halo=(540, 760, 1100), tone="red", grid=False); s.txt("HUJAN LEBAT", 285, 118, 0.0, "in"); T.f0(s); belakang(s, 150, 560, 780); T.rain(s); s.txt("PASANG !HAZARD?!", 415, 104, q("pasang"), "slam"); s.stamp("SILAP!", 250, 760, 165, q("silap"))
    s = A.scene(q("jpj"), "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*JPJ* DAH INGATKAN", 290, 92, 0.0, "slam"); i = s.el(T.hazbtn(), 320, 430, 440, 440, .05, "pop"); T.flick(s, f"#{i}tr", .3); s.txt("KERETA BERGERAK", 905, 82, q("bergerak"), "slam", cls="box"); s.txt("!JANGAN PASANG!", 1040, 104, q("jangan"), "slam", until=q("masa")); s.txt("HUJAN PUN SAMA", 1045, 94, q("masa"), "slam", cls="rbox")
    s = A.scene(q("sebabnya"), "slash"); s.stage(y=1110, halo=(540, 760, 1100), grid=False); s.txt("SEBABNYA...", 290, 92, 0.0, "slam", until=q("signal")); belakang(s, 190, 560, 700); T.rain(s, 24); s.txt("SIGNAL KAU", 290, 100, q("signal"), "slam", until=q("kau#3")); s.txt("!TAK NAMPAK!", 410, 120, (q("signal"), .45), "slam", until=q("kau#3")); s.txt("NAK TUKAR LORONG?", 290, 86, q("kau#3"), "slam"); s.txt("ORANG BELAKANG !TAK TAHU!", 410, 66, q("orang#2"), "slam"); s.stamp("KIRI? KANAN?", 190, 890, 110, q("lorong"), -5)
    s = A.scene(q("yang"), "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("YANG *BETUL*", 285, 116, 0.0, "slam"); s.txt("3 BENDA", 420, 76, q("tiga"), "slam", cls="box")
    for k, (ic, a, b, c) in enumerate((("led", "Lampu depan", "Orang nampak kau", "lampu"), ("meter", "Perlahankan kereta", "Jalan licin, brek jauh", "perlahankan"), ("road", "Jauhkan jarak", "Bagi ruang untuk brek", "jauhkan"))): T.line(s, 560 + k * 188, ICO(ic, 104), a, b, q(c), "green", h=168, size=58, tick="✓")
    s = A.scene(q("dah#3"), "slash"); s.stage(y=1110, halo=(540, 760, 1100), grid=False); s.txt("TAK NAMPAK JALAN?", 290, 90, 0.0, "slam"); i = belakang(s, 190, 560, 700, False); T.rain(s, 40); s.txt("BERHENTI TEMPAT SELAMAT", 400, 70, q("berhenti"), "slam", cls="box"); s.add(f'tl.set("#{i}lL,#{i}lR",{{opacity:1}},{s.L(q("baru")):.3f});'); s.txt("BARU PASANG ~HAZARD~", 1040, 82, q("baru"), "slam")
    s = A.scene(q("team") - 1, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU *TEAM* MANA?", 290, 104, 0.0, "slam"); i = s.el(T.hazbtn(), 90, 450, 420, 420, q("hazard#5"), "slam"); T.flick(s, f"#{i}tr", .8); s.txt("HAZARD", 885, 74, q("hazard#5"), "up", x=90, w=420); s.el(T.tile("💡", 420).replace("💡", ICO("led", 260)), 570, 450, 420, 420, q("lampu#2"), "slam"); s.txt("LAMPU", 885, 74, q("lampu#2"), "up", x=570, w=420); s.txt("JUJUR, *KOMEN!*", 1005, 92, q("jujur"), "slam"); T.follow(s, (q("jujur"), .25), 1130)
    k = q("klik"); s = A.scene(q("nak#2"), "zoom"); s.cta("myvi-electric-blue", k, k + 1, k + 2, k + 1, (k + 3, .15), kicker="NAK TUKAR KERETA SEBELUM RAYA?", l2="*KAT BIO*", foot="LINK KAT BIO")
COVER = dict(title="Hujan Lebat", pill="JANGAN PASANG NI", sub="Peringatan JPJ", objs=[dict(img=KIT + "objs/rear.png", x=60, y=790, w=740, h=497), dict(img=KIT + "objs/hazbtn.png", x=650, y=650, w=390, h=390)])
