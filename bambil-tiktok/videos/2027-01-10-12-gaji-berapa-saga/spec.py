import tips as T, noon as N
BGM = "curious"
HOT = ["gaji", "saga", "bank", "ali", "abu", "hutang", "senang", "baki", "rm436", "tolak", "tinggal", "percuma"]
L = "Tertakluk kepada kelulusan bank."
NOTE = [("gaji", "bulanan", "Contoh sahaja, bukan kelulusan. Setiap bank ada cara kira sendiri. " + L), ("bulanan", None, "Anggaran: Saga Standard Semenanjung RM40,370 dengan insurans, deposit 10%, 9 tahun, kadar efektif lebih kurang 6%. " + L)]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("GAJI *BERAPA*|`NAK BELI SAGA?`", 236, 170, 0.0, "now"); s.car("saga-ruby-red", 60, 740, 960, 0.0, "cut", sweep=.5, snd=False); s.prop("slip", 60, 600, 260, 0.0, "cut", rot=-8, snd=None); s.prop("q", 790, 590, 240, 0.0, "cut", idle="swing", snd=None); T.f0(s)
    s = A.scene("bukan", "bars", "r"); s.plain(); s.txt("BUKAN|_GAJI JE!_", 250, 230, 0.0, "slam"); s.prop("bank", 300, 790, 480, "bank", "pop")
    s = A.scene("contoh", "whip", "k"); s.plain(); s.txt("*ALI* VS *ABU*", 246, 150, 0.0, "slam")
    for x, n, g, h, k, c1, c2 in ((50, "ALI", "RM1,900", "RM0", "blue", "ali", "tak"), (555, "ABU", "RM3,500", "RM2,000", "red", "abu", "tapi")):
        N.card(s, x, 440, 475, 830, "", c1, "up", bg="#fff"); s.who(k, x + 125, 470, 440, c1, "up", "down", "down", "smile" if n == "ALI" else "o", z=6, snd=None); s.txt(n, 900, 74, c1, "pop", x=x, w=475, cls="bx kb", snd=False, z=8)
        s.txt(f"GAJI {g}", 1030, 70, (c1, .5), "pop", x=x + 15, w=445, cls="bx gb", z=8); s.txt(f"HUTANG {h}", 1145, 70, c2, "pop", x=x + 15, w=445, cls="bx rb" if n == "ABU" else "bx yb", z=8)
    s = A.scene("siapa", "zoom", "n"); s.plain(); s.txt("SIAPA *LAGI SENANG?*", 250, 125, 0.0, "slam"); s.who("blue", 90, 520, 640, .05, "up", "up", "up", "smile", act="jump"); s.who("red", 640, 520, 640, .12, "up", "down", "down", "o", act="shake"); s.stamp("ALI!", 110, 980, 220, "ali#2", -8)
    s = A.scene("sebab", "check", "y"); s.plain(); s.txt("BANK TENGOK|`BAKI`", 240, 200, 0.0, "slam")
    N.card(s, 90, 690, 430, 400, N.sp("ALI", 70) + N.sp("RM1,900", 110), .1, "left", bg=N.G); N.card(s, 560, 690, 430, 400, N.sp("ABU", 70) + N.sp("RM1,500", 110), .25, "right", bg=N.R, col="#fff"); s.txt("BAKI LEPAS HUTANG", 1140, 90, "baki", "pop", cls="bx kb")
    s = A.scene("bulanan", "bars", "k"); s.plain(); s.txt("BULANAN *SAGA*", 250, 150, 0.0, "slam"); s.car("saga-ruby-red", 110, 450, 860, .05, "left"); s.odo("436", 970, 290, "rm436", .8); s.txt("ANGGARAN", 900, 64, "anggaran", "pop", cls="bx yb", snd=False)
    s = A.scene("jadi", "whip", "w"); s.plain(); s.txt("KIRA *SENDIRI:*", 250, 150, 0.0, "slam"); s.row("+", "GAJI KAU", 470, "gaji#5", h=180, size=104); s.row("-", "SEMUA KOMITMEN", 690, "tolak", "Kereta, kad kredit, PTPTN, pinjaman lain", h=180, size=100); s.row("=", "BAKI?", 910, "tinggal", h=180, size=120); s.prop("money0", 700, 860, 280, "berapa#2", "pop", z=8)
    s = A.scene("malas", "zoom", "n"); s.plain(); s.txt("MALAS KIRA?", 250, 190, 0.0, "slam"); s.who("dude", 300, 560, 680, .05, "up", "think", "think", "o", act="shake")
    A.cta("saga-ruby-red", "percuma", tag="PERCUMA!", model="Saga", form="AKU KIRAKAN")
