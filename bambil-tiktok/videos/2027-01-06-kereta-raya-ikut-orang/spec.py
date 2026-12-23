BGM = "punchy"
HOT = ["raya", "saga", "s70", "x50", "e.mas", "5", "komen", "lena"]
NOTE = [("saga", "tapi", "Gambar untuk ilustrasi. Spesifikasi ikut varian.")]
def build(A):
    s = A.scene(tone="k"); s.env("kampung", sun=(840, 800, 130)); s.txt("*9 MINGGU* LAGI RAYA", 250, 170, 0.0, "now"); s.txt("KERETA MANA|_KAU?_", 440, 200, ("kereta", 0.0), "slam")
    for j, (n, x, y, w_) in enumerate((("s70-marine-blue", 30, 900, 520), ("x50-teal-bayou-green", 530, 890, 520), ("saga-ruby-red", 220, 1010, 620))): s.car(n, x, y, w_, 0.0, "cut", snd=False, z=5 + j)
    for x, t in ((40, .2), (880, .3)): s.prop("ketupat", x, 660, 150, t, "drop", idle="swing")
    for (q, who_, t1, car_, tn, tr, b1, b2, sig, extra) in (("bujang", "dude", "BUJANG?", "saga-ruby-red", "y", "bars", "JIMAT", "SENANG JAGA", "saga", "wave"), ("baru#2", "abah", "BARU KAHWIN?", "s70-marine-blue", "n", "whip", "KABIN LUAS", "BOOT BESAR", "s70", "heart"), ("ada", "mum", "ANAK KECIL?", "x50-teal-bayou-green", "w", "whipl", "DUDUK TINGGI", "SENANG", "x50", "baby"), ("malas", "blue", "MALAS ISI MINYAK?", "emas5", "k", "brush", "ELEKTRIK", "SEPENUHNYA", "e.mas 5" if any(w["text"].lower().startswith("e.mas 5") for w in WORDS) else "e.mas", "plug")):
        s = A.scene(q, tr, tn); s.plain(); s.txt(t1, 256, 200, 0.0, "slam"); s.who(who_, 60, 500, 440, 0.0, "left", "wave", "down", "smile", "waveL")
        if extra == "heart": s.who("girl", 270, 500, 440, .15, "left", "down", "wave", "smile", "waveR"); s.prop("heart", 215, 420, 130, .4, "pop", idle="pulse", z=8)
        elif extra == "baby": s.el(art.stick(art.baby(), (0, 0, 200, 220), "@@", 200, 220), 330, 570, 200, 220, .2, "pop", idle="bob")
        elif extra == "plug": s.prop("plug", 310, 540, 200, .2, "pop", idle="jit")
        else: s.prop("coin", 310, 560, 180, .2, "pop", idle="swing")
        nm = {"saga": "SAGA", "s70": "S70", "x50": "X50"}.get(sig, "e.MAS 5"); ey = {"emas5": 680}.get(car_, 745); s.txt(nm, 500, 210, (sig, 0.0), "slam", x=520, w=520, cls="bx kb" if tn in "yw" else "bx yb"); s.car(car_, 200, ey, 840, (sig, 0.0), "right")
        k1 = {"saga": "jimat", "s70": "kabin", "x50": "duduk"}.get(sig, "elektrik"); k2 = {"saga": "senang", "s70": "boot", "x50": "senang"}.get(sig, "sepenuhnya"); s.txt(b1, 1168, 86, (k1, 0.0), "pop", x=60, w=490, cls="bx wb", z=8); s.txt(b2, 1168, 86, (k2, 0.0), "pop", x=540, w=490, cls="bx wb", z=8)
    s = A.scene("tapi", "zoom", "r"); s.plain(); s.txt("JANGAN PILIH|SEBAB _CANTIK JE_", 300, 175, 0.0, "slam"); s.car("x50-snow-white", 140, 760, 800, .1, "left"); s.prop("x", 420, 830, 260, ("cantik", 0.0), "slam", idle="pulse", z=9)
    s = A.scene("pilih#2", "bars", "n"); s.env("home", sun=None); s.txt("PILIH ANSURAN|*TIDUR LENA*", 256, 180, 0.0, "slam"); s.el(art.stick(art.r(6, 120, 388, 70, "#8A5A35", 14) + art.r(20, 60, 100, 70, "#FFFFFF", 22) + art.r(90, 74, 300, 92, art.Y, 26) + art.c(92, 70, 40, "#E3A873") + art.p("M54 62 Q60 24 98 28 Q132 32 132 64 Q100 44 54 62z", art.K, 4) + art.p("M74 74 q8 7 16 0 M100 74 q8 7 16 0 M84 92 q10 8 20 0", "none", 5) + art.r(20, 184, 22, 46, "#8A5A35", 4) + art.r(358, 184, 22, 46, "#8A5A35", 4), (0, 0, 400, 240), "@@", 760, 456), 160, 790, 760, 456, .1, "up", idle="bob")
    for j in range(3): s.txt("Z", 720 - j * 60, 90 + j * 46, ("tidur", j * .22), "pop", x=560 + j * 130, w=160, rot=10)
    s = A.scene("kau", "whip", "y"); s.plain(); s.txt("KAU YANG|`MANA?`", 256, 250, 0.0, "slam"); s.bubble("KOMEN!", 230, 880, 620, ("mana", .4), 190, .3)
    A.cta("saga-ruby-red", "uruskan", tag="AKU URUSKAN", model="Ikut bajet")
