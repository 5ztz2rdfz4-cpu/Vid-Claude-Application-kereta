import tips as T, noon as N
BGM = "curious"
HOT = ["penjamin", "sign", "jangan", "bank", "kau", "ccris", "nampak", "lari", "bayar", "tak", "faham", "pernah", "komen", "kelayakan"]
NOTE = [("kawan", "tak#3", "Panduan umum, bukan nasihat undang-undang. Baca surat jaminan sebelum tandatangan."), ("tak#3", None, "Kelulusan tertakluk kepada bank.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("KAWAN MINTA|`JADI PENJAMIN`", 236, 180, 0.0, "now"); s.who("red", 90, 620, 670, 0.0, "cut", "up", "hold", "smile", snd=None); s.prop("doc", 430, 720, 440, 0.0, "cut", rot=6, snd=None); T.f0(s); s.bubble("SIGN JE", 480, 590, 470, "sign", 120, .2); s.stamp("JANGAN DULU!", 200, 1080, 150, "jangan", -5)
    s = A.scene("kalau", "bars", "r"); s.plain(); s.txt("DIA *TAK BAYAR?*", 250, 150, 0.0, "slam"); s.prop("bank", 60, 470, 500, .05, "left"); s.who("dude", 660, 460, 540, .1, "up", "up", "up", "o", act="shake"); s.txt("BANK BOLEH|_CARI KAU_", 1010, 118, "cari", "slam")
    s = A.scene("hutang", "zoom", "k"); s.plain(); s.txt("HUTANG TU MASUK|*CCRIS KAU*", 240, 150, 0.0, "slam"); N.card(s, 130, 560, 820, 640, "", .1, "up", bg="#fff"); s.txt("LAPORAN CCRIS", 590, 84, .15, "pop", x=150, w=780, cls="bx bb", snd=False, z=8)
    for j, (a, c, q) in enumerate((("KAD KREDIT", N.G, .35), ("PTPTN", N.G, .5), ("PENJAMIN KERETA", N.R, "muncul"))): N.card(s, 180, 740 + j * 145, 720, 125, N.sp(a, 64), q, "left", bg=c, col="#fff", z=8)
    s = A.scene("jadi#2", "whip", "n"); s.plain(); s.txt("KAU NAK BELI|*KERETA SENDIRI?*", 240, 155, 0.0, "slam"); s.car("saga-ruby-red", 60, 640, 700, .05, "left"); s.prop("mag", 640, 620, 400, "bank", "pop", idle="swing", z=8); s.txt("BANK NAMPAK", 1100, 130, "nampak", "slam", cls="bx rb")
    s = A.scene("sebelum", "check", "y"); s.plain(); s.txt("TANYA DIRI KAU|`1 SOALAN`", 240, 165, 0.0, "slam"); s.who("dude", 100, 620, 670, .05, "up", "think", "down", "o"); s.prop("q", 520, 690, 450, "satu", "slam", idle="swing")
    s = A.scene("kalau#2", "zoom", "k"); s.plain(); s.txt("KALAU DIA *LARI,*", 250, 150, 0.0, "slam"); s.txt("AKU SANGGUP|!BAYAR TAK?!", 430, 165, "aku", "slam"); s.who("red", 130, 800, 480, .05, "left", "up", "up", "o", act="walk"); s.prop("cash", 560, 820, 420, "bayar", "pop")
    s = A.scene("tak#3", "bars", "r"); s.plain(); s.txt("TAK SANGGUP?", 250, 150, 0.0, "slam"); s.txt("CAKAP _TAK_", 430, 220, "cakap#2", "slam"); s.who("dude", 110, 760, 530, .05, "up", "down", "hold", "smile"); s.who("red", 640, 760, 530, .1, "up", "down", "down", "smile", act="nod"); s.txt("KAWAN BETUL, *FAHAM*", 1150, 100, "faham", "pop", cls="bx kb")
    s = A.scene("kau", "whip", "w"); s.plain(); s.txt("KAU *PERNAH KENA?*", 250, 140, 0.0, "slam"); s.bubble("AKU PERNAH...", 60, 500, 640, .2, 110, .2); s.bubble("KAWAN LARI!", 380, 740, 640, .6, 110, .7); s.stamp("CERITA KAT KOMEN", 90, 1070, 120, "cerita", -4)
    s = A.scene("nak#2", "bars", "n"); s.plain(); s.txt("NAK SEMAK|*KELAYAKAN?*", 250, 190, 0.0, "slam"); s.prop("docs", 250, 740, 480, .05, "pop"); s.prop("mag", 600, 860, 330, .2, "pop", idle="swing")
    A.cta("saga-ruby-red", "bio", tag="PERCUMA!", model="Saga")
