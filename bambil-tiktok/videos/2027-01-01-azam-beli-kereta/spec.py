BGM = "warm"
HOT = ["azam", "semak", "dokumen", "bajet", "raya", "jom", "sendiri", "percuma"]
NOTE = []
def build(A):
    s = A.scene(tone="k"); s.env("city", sun=None); s.txt("AZAM *2026:*|BELI KERETA", 256, 210, 0.0, "now"); s.who("dude", 380, 700, 590, 0.0, "cut", "up", "up", "smile", "jump")
    for j, (x, y, t) in enumerate(((200, 780, .15), (880, 720, .55), (160, 1000, 1.0), (900, 980, 1.5))): s.burst(x, y, t, 260, 12); s.fx("pop", t, .3)
    s = A.scene("azam", "whip", "y"); s.plain(); s.txt("AZAM `2027?`", 262, 210, 0.0, "slam"); s.who("dude", 400, 750, 545, 0.0, "up", "shrug", "shrug", "sad", "shake"); s.stamp("SAMA JUGA", 150, 510, 160, "sama", -6)
    s = A.scene("kadang", "bars", "n"); s.plain(); s.txt("BUKAN *GAJI*|YANG MASALAH", 256, 175, 0.0, "slam"); s.prop("slip", 300, 700, 480, .1, "drop", idle="bob"); s.prop("x", 400, 800, 300, ("gaji", 0.0), "slam", idle="pulse", z=8)
    s = A.scene("kau", "zoom", "r"); s.plain(); s.txt("KAU CUMA TAK|_PERNAH SEMAK_", 380, 200, 0.0, "slam"); s.prop("mag", 370, 880, 340, .15, "spin", idle="swing")
    s = A.scene("kali", "check", "w"); s.plain(); s.txt("BUAT *3 LANGKAH* JE", 256, 150, 0.0, "slam"); ys = [470 + j * 268 for j in range(3)]; s.slots(ys, 220); s.row("1", "SEMAK KELAYAKAN", ys[0], "satu", "Ambil masa seminit", h=220, size=80); s.prop("tick", 780, ys[0] - 14, 240, ("satu", .25), "pop", z=8)
    s = A.scene("dua", "whip", "y"); s.plain(); s.txt("`2` SIAPKAN DOKUMEN", 256, 150, 0.0, "slam"); s.prop("docs", 300, 560, 480, .15, "drop", until=("ic", -.05), idle="jit")
    for j, (q, b, x, y) in enumerate((("ic", "ic", 70, 460), ("lesen", "lesen", 570, 460), ("slip", "slip", 70, 860), ("penyata", "stmt", 570, 860))): s.prop(b, x, y, 420, (q, 0.0), ("left", "right")[j % 2], rot=(-5, 4, 4, -5)[j])
    s = A.scene("tiga", "whip", "n"); s.plain(); s.txt("_3_ IKUT *BAJET*", 262, 180, 0.0, "slam"); s.car("saga-ruby-red", 180, 480, 720, .1, "drop"); s.prop("coin", 90, 470, 170, .4, "pop", idle="swing", z=8); s.txt("!BUKAN IKUT KAWAN!", 900, 110, "bukan", "slam"); s.who("blue", 420, 1030, 260, ("bukan", 0.0), "up", "shrug", "shrug", "o", "shake", z=6)
    s = A.scene("raya", "brush", "k"); s.env("kampung", drive=0, sun=(840, 800, 130)); s.txt("BALIK _RAYA_|KERETA SENDIRI", 256, 175, 0.0, "slam"); s.car("saga-ruby-red", 60, 780, 960, .1, "left"); s.prop("ketupat", 60, 670, 160, .3, "drop", idle="swing"); s.prop("ketupat", 860, 670, 160, .4, "drop", idle="swing")
    s = A.scene("jom", "zoom", "r"); s.plain(); s.txt("JOM!", 330, 380, 0.0, "slam"); s.txt("_LANGKAH PERTAMA_", 860, 150, "langkah", "pop"); s.prop("flag", 420, 1020, 250, ("pertama", 0.0), "drop", idle="swing")
    A.cta("saga-ruby-red", "percuma")
