import tips as T, noon as N
BGM = "punchy"
HOT = ["tanjung", "malim", "mexico", "proton", "geely", "coolray", "emgrand", "okavango", "china", "cukai", "lima", "puluh", "pasang", "komen"]
NOTE = [("kereta", "kenapa", "Dilapor paultan.org & media Mexico. Model yang dijual ikut pasaran."), ("kenapa", "bangga", "Tarif Mexico sehingga 50% untuk kereta China mula 1 Jan 2026."), ("bangga", None, "Maklumat setakat 1 Jan 2027.")]
def build(A):
    def badge(s, t, x, y, w, at, bg, col="#fff", z=8): N.card(s, x, y, w, 120, N.sp(t, 74), at, "slam", bg=bg, col=col, z=z)
    s = A.scene(tone="y"); s.plain(); s.txt("DIBUAT KAT|`TANJUNG MALIM`", 236, 180, 0.0, "now"); s.car("x50-teal-bayou-green", 60, 690, 960, 0.0, "cut", sweep=.5, snd=False); s.prop("map", 760, 590, 240, 0.0, "cut", rot=6, snd=None); T.f0(s)
    s = A.scene("tapi", "bars", "k"); s.plain(); s.txt("KAT *MEXICO...*", 250, 180, 0.0, "slam"); s.car("x50-teal-bayou-green", 90, 560, 900, .05, "left"); s.txt("LOGO BUKAN|!PROTON!", 980, 130, "logo", "slam")
    s = A.scene("kat#3", "zoom", "r"); s.plain(); s.txt("LOGO DIA...", 250, 170, 0.0, "slam"); s.txt("_GEELY_", 560, 330, "geely", "slam"); s.burst(540, 760, "geely", 700)
    s = A.scene("x50", "check", "n"); s.plain(); s.txt("NAMA PUN *TUKAR*", 246, 130, 0.0, "slam")
    for c, a, b, cu, y in (("x50-teal-bayou-green", "X50", "COOLRAY", ("x50", "coolray"), 430), ("s70-marine-blue", "S70", "EMGRAND", ("s70", "emgrand"), 720), ("x90", "X90", "OKAVANGO", ("x90", "okavango"), 1010)):
        s.car(c, 50, y, 420, cu[0], "left", sweep=None); s.txt(a, y + 60, 110, cu[0], "pop", x=480, w=180, snd=False); s.txt(b, y + 60, 96, cu[1], "slam", x=650, w=390, cls="bx yb")
    s = A.scene("kenapa", "whip", "y"); s.plain(); s.txt("KENAPA TAK TERUS|DARI `CHINA?`", 240, 145, 0.0, "slam"); s.who("dude", 120, 610, 680, .05, "up", "down", "think", "o"); s.prop("q", 560, 720, 420, .1, "pop", idle="swing")
    s = A.scene("salah", "bars", "k"); s.plain(); s.txt("CUKAI KERETA *CHINA*", 250, 125, 0.0, "slam"); s.prop("doc", 60, 560, 380, .05, "pop"); s.txt("SAMPAI", 560, 90, "sampai", "pop", x=440, w=580); s.odo("50", 680, 430, "lima", .7, pre="", suf="%", x=420, w=620); s.stamp("TARIF MEXICO", 130, 1120, 110, "mexico", -4)
    s = A.scene("jadi#4", "zoom", "n"); s.env("road", drive=420); s.txt("ORANG *MEXICO* DRIVE", 246, 125, 0.0, "slam", until="orang#2"); s.txt("*ORANG KITA* PASANG", 246, 125, "orang#2", "slam"); s.car("s70-marine-blue", 110, 740, 860, 0.0, "left", rumble=True); badge(s, "TANJUNG MALIM", 250, 520, 580, "pasang", N.Y, N.K)
    s = A.scene("bangga", "whip", "w"); s.plain(); s.txt("BANGGA *TAK?*", 250, 190, 0.0, "slam"); s.who("abah", 60, 620, 640, .05, "up", "up", "up", "smile", act="jump"); s.prop("flag", 400, 590, 330, .1, "pop", idle="swing"); s.who("mum", 680, 640, 620, .12, "up", "up", "up", "smile", act="jump"); s.stamp("KOMEN!", 330, 1120, 130, "komen", -5)
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK LOGO|*PROTON?*", 250, 200, 0.0, "slam"); s.car("x50-snow-white", 90, 720, 900, .05, "left")
    A.cta("x50-teal-bayou-green", "bio", tag="PERCUMA!", model="X50")
