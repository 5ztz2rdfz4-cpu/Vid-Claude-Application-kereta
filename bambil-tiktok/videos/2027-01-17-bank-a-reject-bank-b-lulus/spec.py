import tips as T
BGM = "curious"
HOT = ["reject", "lulus", "sendiri", "komitmen", "kerja", "lama", "jangan", "serentak", "nampak", "baiki", "sesuai", "submit"]
NOTE = [("sebab", "itu", "Panduan umum. Syarat & keputusan ikut bank masing-masing."), ("itu", None, "Tertakluk kepada kelulusan bank.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("KERETA SAMA|`GAJI SAMA`", 240, 170, 0.0, "now", x=130, w=820); s.prop("bank", 50, 640, 460, 0.0, "cut", snd=None); s.prop("bank", 570, 640, 460, 0.0, "cut", snd=None); T.f0(s); s.txt("BANK A", 1080, 100, "bank", "pop", x=50, w=460, cls="bx kb", snd=False); s.txt("BANK B", 1080, 100, "bank#2", "pop", x=570, w=460, cls="bx kb", snd=False); s.stamp("REJECT", 60, 800, 130, "reject", -9); s.stamp("LULUS", 600, 800, 130, "lulus", 7, col="#1F9D55")
    s = A.scene("kenapa", "zoom", "k"); s.plain(); s.txt("KENAPA?", 270, 230, 0.0, "slam", until="setiap"); s.txt("SETIAP BANK|*LAIN CARA KIRA*", 240, 160, "setiap", "slam"); s.who("dude", 80, 640, 640, 0.0, "up", "down", "think", "o"); s.prop("q", 540, 720, 400, .1, "pop", idle="swing")
    s = A.scene("ada#2", "bars", "n"); s.plain(); s.txt("BANK TENGOK *APA?*", 250, 135, 0.0, "slam"); s.row("1", "KOMITMEN", 480, "ketat", "Ansuran, kad kredit, PTPTN", h=200, size=104, tick="tick"); s.row("2", "JENIS KERJA", 720, "jenis", "Tetap, kontrak, sendiri", h=200, size=104, tick="tick"); s.row("3", "LAMA KERJA", 960, "berapa", "Baru masuk atau dah lama", h=200, size=104, tick="tick")
    s = A.scene("tapi", "whip", "r"); s.plain(); s.txt("JANGAN HANTAR|_SEMUA BANK!_", 240, 175, 0.0, "slam")
    for j in range(4): s.prop("bank", 40 + j * 255, 680 + (j % 2) * 50, 235, ("semua", j * .08), "drop")
    s.txt("BANK LAIN|_BOLEH NAMPAK_", 960, 125, "bank", "slam", cls="")
    s = A.scene("yang#4", "check", "k"); s.plain(); s.txt("YANG ~BETUL~", 250, 170, 0.0, "slam"); s.row("1", "TAHU SEBAB", 480, "tahu", "Kenapa kena reject?", h=200, size=104, tick="tick"); s.row("2", "BAIKI DULU", 720, "baiki", "Komitmen, dokumen, rekod", h=200, size=104, tick="tick"); s.row("3", "PILIH BANK", 960, "pilih", "Yang sesuai dengan kau", h=200, size=104, tick="tick")
    s = A.scene("itu", "zoom", "y"); s.plain(); s.txt("ITU|`KERJA AKU`", 240, 200, 0.0, "slam"); s.who("sa", 370, 660, 640, 0.0, "up", "up", "down", "smile")
    A.cta("saga-ruby-red", "submit", tag="AKU SEMAK!", model="Saga")
