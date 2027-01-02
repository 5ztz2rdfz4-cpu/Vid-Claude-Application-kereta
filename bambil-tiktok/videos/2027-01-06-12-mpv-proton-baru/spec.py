import tips as T, noon as N
BGM = "curious"
HOT = ["tiga", "saga", "tahan", "mpv", "hybrid", "exora", "bila", "2027", "belum", "jangan", "tujuh", "lima", "komen"]
NOTE = [("anak", "proton", "Ilustrasi sahaja."), ("proton", "nama", "Kenyataan Proton dilapor paultan.org, 10 Dis 2026. MPV hybrid."), ("nama", "kau", "Nama, tempat duduk, harga & tarikh belum diumumkan setakat 1 Jan 2027.")]
def build(A):
    def cloth(s, x, y, w, at, fx="pop"): import art; return s.el(art.stick(art.cover_car(), (0, 0, 600, 300), "@@", w, w // 2), x, y, w, w // 2, at, fx, idle="bob")
    s = A.scene(tone="y"); s.plain(); s.txt("ANAK DAH 3|`MASIH SAGA?`", 236, 185, 0.0, "now"); s.tw = s.tw
    for j, k in enumerate(("kid", "kid", "kid", "mum")): s.who(k, 60 + j * 240, 690 - (0 if k != "mum" else 40), 420 if k != "mum" else 500, 0.0, "cut", "up", "up", "o", act="jump", z=4, snd=None)
    s.car("saga-ruby-red", 110, 880, 850, 0.0, "cut", sweep=.5, rumble=True, snd=False, z=6); T.f0(s)
    s = A.scene("tahan", "zoom", "r"); s.plain(); s.txt("TAHAN|_SIKIT!_", 260, 260, 0.0, "slam"); s.prop("hand", 310, 800, 440, .05, "pop", idle="swing")
    s = A.scene("proton", "bars", "k"); s.plain(); s.txt("PROTON TENGAH|SIAPKAN *MPV BARU*", 240, 150, 0.0, "slam"); cloth(s, 80, 600, 920, .05, "drop"); s.txt("HYBRID PULAK TU", 1110, 125, "hybrid", "slam", cls="bx gb")
    s = A.scene("ramai", "whip", "n"); s.plain(); s.txt("ORANG PANGGIL DIA:", 250, 130, 0.0, "slam"); s.crowd(.05, 760, 500); s.bubble("PENGGANTI EXORA", 110, 480, 860, "pengganti", 130, .4)
    s = A.scene("bila", "check", "y"); s.plain(); s.txt("BILA?", 250, 230, 0.0, "slam", until="sebelum"); s.txt("SEBELUM|`HUJUNG 2027`", 240, 175, "sebelum", "slam"); s.prop("cal", 300, 660, 480, .05, "pop"); s.txt("?", 850, 190, .15, "pop", x=400, w=280, until="sebelum", snd=False); s.txt("2027", 880, 120, "sebelum", "pop", x=400, w=280, snd=False); s.stamp("BOS PROTON CAKAP", 130, 1120, 110, "cakap", -4)
    s = A.scene("nama", "zoom", "k"); s.plain(); s.txt("BELUM *UMUM*", 250, 170, 0.0, "slam"); s.row("?", "NAMA DIA", 470, "nama", h=170, size=100, tick="x"); s.row("?", "BERAPA SEAT", 670, "seat", h=170, size=100, tick="x"); s.row("?", "HARGA", 870, "harga", h=170, size=100, tick="x"); s.stamp("BELUM UMUM!", 250, 1080, 130, "belum", -5)
    s = A.scene("jadi", "bars", "r"); s.plain(); s.txt("ADA ORANG DAH|_BAGI HARGA?_", 240, 165, 0.0, "slam"); s.who("red", 90, 660, 620, .05, "up", "up", "hold", "talk"); s.bubble("RM XX,XXX", 430, 680, 560, "bagi", 130, .2); s.stamp("JANGAN PERCAYA", 110, 1090, 125, "jangan", -4)
    s = A.scene("kau", "whip", "w"); s.plain(); s.txt("KAU NAK *BERAPA SEAT?*", 250, 120, 0.0, "slam")
    for x, n, c, col in ((70, "7", "tujuh", N.B), (560, "5", "lima", N.G)): N.card(s, x, 520, 450, 540, N.sp(n, 330) + N.sp("SEAT", 90), c, "slam", bg=col, col="#fff")
    s.stamp("KOMEN!", 330, 1110, 130, "komen", -5)
    s = A.scene("anak#2", "bars", "n"); s.plain(); s.txt("ANAK DAH RAMAI|*SEKARANG?*", 240, 160, 0.0, "slam"); s.car("x90", 70, 680, 940, .1, "left", rumble=True); s.txt("X90: 6 ATAU 7 TEMPAT DUDUK", 1110, 80, .5, "pop", cls="bx yb")
    A.cta("x90", "bio", tag="KITA TENGOK!", model="X90", form="APA YANG MUAT?")
