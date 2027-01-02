import tips as T, noon as N
BGM = "punchy"
HOT = ["x30", "dua", "petrol", "elektrik", "kuat", "111", "163", "cas", "sendiri", "jem", "berehat", "hybrid", "komen"]
CR = "Gambar: Proton, dipetik SoyaCincau. "
NOTE = [("x30", "yang", "Kereta bertopeng: unit ujian Proton."), ("yang", "jadi", "Kuasa kuda setara PS. Spesifikasi i-HEV dilapor paultan.org (Dis 2026)."), ("jadi", "kau#2", CR + "Versi petrol dijangka, belum disahkan Proton setakat 1 Jan 2027."), ("kau#2", None, "Maklumat setakat 1 Jan 2027.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("X30 NI ADA|`DUA JANTUNG`", 236, 175, 0.0, "now"); s.car("ama02", 50, 790, 960, 0.0, "cut", sweep=.5, snd=False); N.heart(s, 110, 640, 230, "fuel", 0.0, "cut"); N.heart(s, 730, 640, 230, "bolt", 0.0, "cut"); T.f0(s)
    s = A.scene("satu", "bars", "k"); s.plain(); s.txt("SATU *PETROL*", 250, 160, 0.0, "slam", until="satu#2"); s.txt("SATU *ELEKTRIK*", 250, 160, "satu#2", "slam"); N.heart(s, 50, 540, 470, "fuel", .05); N.heart(s, 560, 540, 470, "bolt", "satu#2"); s.txt("MINUM", 1060, 120, "minum", "pop", x=50, w=470, cls="bx rb"); s.txt("MAKAN", 1060, 120, "makan", "pop", x=560, w=470, cls="bx gb")
    s = A.scene("yang", "zoom", "n"); s.plain(); s.txt("JANTUNG *ELEKTRIK*|LAGI KUAT?!", 240, 160, 0.0, "slam"); s.prop("bolt", 330, 660, 420, .1, "slam", idle="pulse")
    s = A.scene("enjin", "whip", "k"); s.plain(); s.txt("MANA LAGI *KUAT?*", 246, 140, 0.0, "slam")
    N.card(s, 70, 960, 450, 300, N.sp("PETROL", 84), "enjin", "up", bg=N.R, col="#fff"); s.odo("111", 690, 250, "111", .6, pre="", x=70, w=450, hit=False)
    N.card(s, 560, 780, 450, 480, N.sp("ELEKTRIK", 84), "motor", "up", bg=N.G); s.odo("163", 500, 270, "163", .7, pre="", x=560, w=450)
    s.txt("KUASA KUDA", 1160, 62, "kuasa", "pop", x=70, w=450, snd=False); s.txt("KUASA KUDA", 1160, 62, "163", "pop", x=560, w=450, snd=False)
    s = A.scene("dan", "check", "y"); s.plain(); s.txt("TAK PAYAH|`CUCUK CAS`", 240, 175, 0.0, "slam"); s.prop("plug", 90, 640, 420, .05, "pop"); s.prop("x", 130, 690, 340, "cucuk", "slam", idle="pulse", z=8); s.car("ama02", 480, 760, 560, "dia", "right", rumble=True); s.txt("CAS SENDIRI!", 1110, 130, "sendiri", "slam", cls="bx gb")
    s = A.scene("jadi", "bars", "k"); s.env("road"); s.txt("MASA *JEM...*", 246, 170, 0.0, "slam"); s.car("saga-snow-white", -60, 800, 420, 0.0, "cut", sweep=None, snd=False); s.car("ama02", 300, 740, 520, 0.0, "cut", sweep=None, snd=False, z=6); s.car("s70-armour-silver", 760, 800, 420, 0.0, "cut", sweep=None, snd=False); s.bubble("ENJIN PETROL: REHAT", 180, 540, 760, "petrol", 100, .4); s.txt("ZZZ", 1090, 130, "berehat", "pop", cls="bx yb")
    s = A.scene("ini", "zoom", "k"); s.plain(); s.photo("x30", 190, 480, 700, 640, 0.0, frm="pop", pos="50% 50%"); s.txt("VERSI *HYBRID*", 246, 170, 0.0, "slam", until="versi#2"); s.txt("PETROL? *DIJANGKA*", 246, 150, "versi#2", "slam")
    s = A.scene("kau#2", "whip", "w"); s.plain(); s.txt("KAU *PILIH* MANA?", 246, 145, 0.0, "slam"); N.card(s, 70, 540, 450, 560, "", "petrol", "left", bg=N.R); s.prop("fuel", 135, 570, 320, "petrol", "pop", z=7); s.txt("PETROL", 930, 110, "petrol", "pop", x=70, w=450, z=8, cls="bx kb"); N.card(s, 560, 540, 450, 560, "", "hybrid", "right", bg=N.G); s.prop("bolt", 625, 570, 320, "hybrid", "pop", z=7); s.txt("HYBRID", 930, 110, "hybrid", "pop", x=560, w=450, z=8, cls="bx kb"); s.stamp("KOMEN!", 330, 1120, 130, "komen", -5)
    A.cta("ama02", "bio", tag="PERCUMA!", model="X30", form="UPDATE X30")
