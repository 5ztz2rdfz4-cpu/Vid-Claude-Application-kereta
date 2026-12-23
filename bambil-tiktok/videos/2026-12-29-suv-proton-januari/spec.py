BGM = "curious"
HOT = ["suv", "januari", "petrol", "hybrid", "belum", "raya", "tunggu", "harga", "jangan"]
NOTE = [("proton", "jadi", "Pelancaran Januari 2027 disahkan Proton. Nama & harga rasmi belum diumumkan setakat 23 Dis 2026.")]
CC = lambda s, x, y, w, *a, **k: s.el(art.stick(art.cover_car(), (0, 0, 600, 300), "@@", w, w // 2), x, y, w, w // 2, *a, **k)
def build(A):
    s = A.scene(tone="r"); s.plain(); s.txt("JANGAN BELI|_SUV DULU!_", 256, 230, 0.0, "now"); CC(s, 90, 790, 900, 0.0, "cut", idle="jit"); s.prop("warn", 760, 740, 250, .15, "slam", idle="pulse", z=8); s.txt("TENGOK NI", 1175, 90, "tengok", "pop", cls="bx kb")
    s = A.scene("proton", "whip", "k"); s.env("showroom", sun=None); s.txt("PROTON DAH", 262, 200, 0.0, "slam"); s.who("sa", 380, 690, 600, 0.0, "up", "hold", "up", "talk", "nod"); s.stamp("SAHKAN!", 230, 480, 190, "sahkan", -6, col=G)
    s = A.scene("suv", "brush", "y"); s.plain(); s.txt("SUV `BARU`", 256, 250, 0.0, "slam"); CC(s, 90, 580, 900, 0.0, "drop", snd="impact-bass-2"); s.dust(540, 1010, .2); s.txt("LANCAR JANUARI", 1090, 150, "lancar", "pop", cls="bx rb")
    s = A.scene("ada", "bars", "n"); s.plain(); s.txt("ADA *2 VERSI*", 256, 190, 0.0, "slam"); s.prop("fuel", 70, 560, 430, .2, "left"); s.txt("PETROL", 1040, 150, "petrol", "pop", x=60, w=450, cls="bx rb"); s.prop("plug", 580, 560, 430, .4, "right"); s.txt("HYBRID", 1040, 150, "hybrid", "pop", x=570, w=450, cls="bx gb")
    s = A.scene("nama", "check", "w"); s.plain(); s.txt("NAMA RASMI?", 262, 170, 0.0, "slam"); s.stamp("BELUM UMUM", 200, 490, 150, ("belum", 0.0), -5); s.txt("HARGA?", 760, 220, "harga", "slam"); s.stamp("PUN BELUM", 260, 1050, 150, ("pun", 0.0), 5)
    s = A.scene("jadi", "whip", "k"); s.env("city", sun=(860, 520, 90)); s.txt("*TUNGGU*|KE TIDAK?", 256, 210, ("patut", 0.0), "slam"); s.who("blue", 390, 700, 590, 0.0, "up", "shrug", "shrug", "o", "shake"); s.prop("hourglass", 90, 800, 260, .2, idle="swing"); s.prop("q", 750, 780, 260, .3, idle="swing")
    s = A.scene("kalau", "bars", "y"); s.plain(); s.txt("TAK KEJAR MASA?", 262, 150, 0.0, "slam"); s.prop("clock", 300, 480, 480, 0.0, "spin", idle="jit"); s.txt("~TUNGGU~", 1010, 230, "tunggu", "slam")
    s = A.scene("tapi", "whip", "k"); s.env("kampung", sun=(840, 500, 110)); s.txt("NAK KERETA|SEBELUM _RAYA_?", 256, 170, 0.0, "slam", until=("jangan", 0.0)); s.prop("ketupat", 120, 720, 250, .1, "drop", idle="swing", until=("jangan", 0.0)); s.prop("ketupat", 720, 720, 250, .2, "drop", idle="swing", until=("jangan", 0.0)); s.who("mak", 390, 700, 580, .1, "up", "wave", "down", "smile", "waveL", until=("jangan", 0.0))
    s.txt("!JANGAN BERGANTUNG!|PADA MODEL|BELUM LANCAR", 256, 160, ("jangan", 0.0), "slam"); CC(s, 190, 860, 700, ("jangan", .1), "up"); s.prop("x", 400, 880, 290, ("belum", 0.0), "slam", idle="pulse", z=8)
    s = A.scene("nak#2", "zoom", "n"); s.plain(); s.txt("NAK TAHU HARGA|*PALING AWAL?*", 256, 180, 0.0, "slam"); s.prop("bell", 300, 680, 480, .1, "drop", idle="swing"); s.fx("ping", ("tahu", 0.0), .5)
    A.cta(None, "update", tag="AKU UPDATE!", model="SUV baru", form="UPDATE HARGA")
