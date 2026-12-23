BGM = "curious"
HOT = ["tak", "skrin", "kamera", "sama", "cukup", "executive", "jujur"]
NOTE = [(0, "tak#2", "Harga atas jalan tanpa insurans. Gambar kereta untuk ilustrasi, rupa sebenar ikut varian.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("SAGA `RM38,990`", 262, 200, 0.0, "now"); s.car("saga-snow-white", 90, 470, 900, 0.0, "cut"); s.txt("APA KAU|!TAK DAPAT?!", 915, 160, 0.0, "now"); s.prop("mag", 760, 470, 230, ("apa", 0.0), "spin", idle="swing", z=8); s.zoom("tak", 1.08, .15); s.burst(540, 1170, "tak", 560)
    s = A.scene("aku", "whip", "k"); s.env("showroom", sun=None); s.who("sa", 120, 640, 640, 0.0, "left", "hold", "point", "talk", "nod"); s.bubble("AKU JUJUR JE.", 360, 380, 660, .1, 150, .15)
    s = A.scene("tak", "bars", "w"); s.plain(); s.txt("TAK ADA|!SKRIN SENTUH!", 256, 180, 0.0, "slam"); s.prop("screen", 250, 660, 580, 0.0, "up", idle="bob"); s.prop("x", 390, 780, 300, ("sentuh", 0.0), "slam", idle="pulse", z=8)
    s = A.scene("tak", "whip", "n"); s.plain(); s.txt("TAK ADA|!KAMERA BELAKANG!", 256, 180, 0.0, "slam"); s.prop("cam", 250, 660, 580, 0.0, "up", idle="bob"); s.prop("x", 390, 780, 300, ("belakang", 0.0), "slam", idle="pulse", z=8)
    s = A.scene("beg", "whipl", "y"); s.plain(); s.txt("BEG UDARA", 262, 190, 0.0, "slam"); s.prop("airbag", 60, 560, 470, 0.0, "left"); s.prop("airbag", 550, 560, 470, .2, "right"); s.txt("`2 JE`", 1050, 200, ("dua", 0.0), "slam")
    s = A.scene("rim", "whip", "k"); s.plain(); s.txt("RIM", 262, 190, 0.0, "slam"); s.prop("wheel", 260, 500, 560, 0.0, "left", idle="spin"); s.txt("*14 INCI*", 1090, 190, "14", "pop")
    s = A.scene("tapi", "zoom", "r"); s.plain(); s.txt("TAPI|_ENJIN DIA?_", 300, 220, 0.0, "slam"); s.prop("engine", 290, 820, 500, .1, "drop", idle="jit")
    s = A.scene("sama", "brush", "n"); s.env("road", drive=560, sun=None); s.txt("~SAMA~ DENGAN|YANG MAHAL", 256, 170, 0.0, "slam"); s.car("saga-ruby-red", 150, 860, 800, 0.0, "left", rumble=True)
    s.txt("1.5L", 640, 150, "1.5", "pop", x=40, w=300, cls="bx yb"); s.txt("120 HP", 640, 150, "120", "pop", x=370, w=340, cls="bx yb"); s.txt("AUTO", 640, 150, ("gear", 0.0), "pop", x=740, w=300, cls="bx yb")
    s = A.scene("untuk", "bars", "k"); s.env("city", drive=420, sun=(850, 520, 90)); s.txt("PERGI BALIK *KERJA*", 262, 160, 0.0, "slam"); s.car("saga-snow-white", 60, 700, 960, 0.0, "left", rumble=True); s.stamp("DAH CUKUP!", 250, 470, 140, "cukup", -6, col=G)
    s = A.scene("tapi", "check", "y"); s.plain(); s.txt("NAK SKRIN + KAMERA?", 262, 140, .05, "slam"); s.prop("screen", 90, 410, 400, .15, "left"); s.prop("cam", 590, 410, 400, .4, "right"); s.car("saga-ruby-red", 190, 745, 700, ("naik", 0.0), "drop"); s.txt("NAIK `EXECUTIVE`", 1125, 120, ("naik", .1), "pop", z=8)
    s = A.scene("tak", "whip", "n"); s.env("home", sun=None); s.txt("TAK PASTI|*MANA SATU?*", 256, 180, 0.0, "slam"); s.who("dude", 390, 660, 620, 0.0, "up", "shrug", "shrug", "sad", "shake"); s.prop("q", 120, 720, 240, .2, "spin", idle="swing"); s.prop("q", 740, 720, 240, .3, "spin", idle="swing")
    A.cta("saga-snow-white", "gaji", tag="IKUT GAJI KAU")
