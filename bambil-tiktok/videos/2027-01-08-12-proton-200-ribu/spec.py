import tips as T, noon as N
BGM = "punchy"
HOT = ["202,668", "proton", "sebelas", "2002", "belum", "saga", "lapan", "empat", "sepuluh", "model", "komen"]
NOTE = [("202,668", "kau", "Jualan Jan–Nov 2026, dilapor paultan.org berdasarkan data Proton."), ("kau", None, "Jualan Jan–Nov 2026. Saga 81,532 unit, lebih kurang 40%.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("202,668", 236, 330, 0.0, "now"); s.txt("PROTON TERJUAL", 590, 130, 0.0, "now", cls="bx kb"); s.car("saga-ruby-red", 20, 930, 520, 0.0, "cut", sweep=.4, snd=False, z=7); s.car("x50-teal-bayou-green", 520, 920, 540, 0.0, "cut", sweep=.5, snd=False, z=6); s.car("s70-marine-blue", 250, 780, 560, 0.0, "cut", sweep=.6, snd=False, z=5); T.f0(s); s.stamp("DALAM 11 BULAN!", 180, 800, 140, 2.2, -5)
    s = A.scene("itu", "bars", "k"); s.plain(); s.txt("DALAM|*11 BULAN* JE", 240, 185, 0.0, "slam"); s.odo("202,668", 640, 300, .1, 1.3, pre="", suf=""); s.txt("KERETA PROTON", 1020, 125, "proton", "slam", cls="bx yb")
    s = A.scene("kali", "whip", "n"); s.plain(); s.txt("KALI TERAKHIR|LEPAS *200 RIBU?*", 240, 150, 0.0, "slam"); s.prop("hourglass", 320, 660, 440, .05, "pop", idle="swing")
    s = A.scene("tahun", "drop", "r"); s.plain(); s.txt("TAHUN", 250, 150, 0.0, "slam"); s.txt("_2002_", 430, 380, "2002", "slam"); s.who("kid", 560, 840, 440, "ada", "up", "up", "down", "o"); s.bubble("AKU BELUM LAHIR!", 90, 880, 430, "belum", 60, .8)
    s = A.scene("yang#3", "check", "y"); s.plain(); s.txt("PALING *LAKU?*", 250, 165, 0.0, "slam", until="saga"); s.prop("q", 320, 560, 440, .05, "pop", until="saga", idle="swing"); s.txt("SAGA!", 236, 230, "saga", "slam"); s.car("saga-ruby-red", 70, 560, 940, "saga", "left"); s.odo("81,532", 1040, 200, "lebih", .9, pre="", suf="UNIT")
    s = A.scene("maksudnya", "zoom", "k"); s.plain(); s.txt("*4* DARI *10* PROTON", 250, 140, 0.0, "slam")
    for k in range(10): s.car("saga-ruby-red" if k < 4 else "s70-armour-silver", 90 + (k % 2) * 500, 420 + (k // 2) * 172, 400, ("empat" if k < 4 else "sepuluh", (k if k < 4 else k - 4) * .06), "pop", sweep=None, snd=k in (0, 4), z=5)
    s.stamp("SAGA!", 300, 480, 200, "saga", -6)
    s = A.scene("kau#2", "whip", "w"); s.plain(); s.txt("KAU *SALAH SEORANG?*", 250, 125, 0.0, "slam"); s.who("dude", 320, 560, 680, .05, "up", "up", "up", "smile", act="jump"); s.stamp("MODEL APA? KOMEN!", 90, 1120, 120, "model", -3)
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK JADI|*SETERUSNYA?*", 250, 190, 0.0, "slam"); s.prop("key", 300, 720, 480, .05, "drop", idle="swing")
    A.cta("saga-ruby-red", "bio", tag="PERCUMA!", model="Saga")
