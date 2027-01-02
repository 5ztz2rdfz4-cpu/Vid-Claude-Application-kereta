import tips as T, noon as N
BGM = "curious"
HOT = ["ctos", "blacklist", "rekod", "bank", "ccris", "dua", "belas", "bulan", "elok", "jangan", "kalah", "semak", "sangkut", "selesaikan"]
L = "Tertakluk kepada kelulusan bank."
NOTE = [("nama", "kedua", "CTOS ialah agensi pelaporan kredit, bukan bank."), ("kedua", "jadi", "CCRIS (Bank Negara): rekod 12 bulan, dikemas kini setiap bulan. Contoh ilustrasi."), ("jadi", None, "Semak CCRIS percuma di eCCRIS. " + L)]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("ADA REKOD *CTOS*|`BOLEH BELI KERETA?`", 236, 160, 0.0, "now"); s.prop("doc", 90, 620, 480, 0.0, "cut", rot=-6, snd=None); s.prop("x", 250, 800, 260, 0.0, "cut", snd=None, z=7); s.who("dude", 620, 600, 690, 0.0, "cut", "think", "down", "o", snd=None); T.f0(s)
    s = A.scene("pertama", "bars", "k"); s.plain(); s.txt("CTOS *BLACKLIST* KAU?", 250, 120, 0.0, "slam"); s.stamp("TAK!", 250, 440, 330, "tak#2", -8); s.txt("DIA SIMPAN|*REKOD JE*", 940, 145, "dia", "slam")
    s = A.scene("yang", "whip", "n"); s.plain(); s.txt("YANG *PUTUSKAN?*", 250, 150, 0.0, "slam"); s.prop("q", 320, 560, 440, 0.0, "pop", until="bank", idle="swing"); s.prop("bank", 250, 500, 580, "bank", "slam"); s.txt("BANK", 1100, 170, "bank", "slam", cls="bx yb")
    s = A.scene("kedua", "check", "y"); s.plain(); s.txt("CCRIS: `12 BULAN`", 250, 150, 0.0, "slam"); N.cal12(s, 480, 12, "tunjuk"); s.txt("REKOD LAMA KELUAR, BARU MASUK", 860, 62, "bulan", "pop", cls="bx kb"); s.prop("hourglass", 400, 960, 280, .2, "pop", idle="swing")
    s = A.scene("kau", "zoom", "k"); s.plain(); s.txt("MULA *BAYAR ELOK*", 250, 145, 0.0, "slam"); N.cal12(s, 480, 7, 0.0, .05); s.txt("MAKIN LAMA,|~MAKIN ELOK~", 880, 150, "depan", "slam")
    s = A.scene("jadi", "bars", "r"); s.plain(); s.txt("JANGAN|_MENGAKU KALAH_", 240, 180, 0.0, "slam"); s.who("dude", 300, 640, 660, .05, "up", "up", "up", "angry", act="jump")
    s = A.scene("semak", "whip", "n"); s.plain(); s.txt("BUAT *NI DULU:*", 250, 150, 0.0, "slam"); s.row("1", "SEMAK REKOD", 480, .1, "eCCRIS, percuma", h=190, size=104, tick="tick"); s.row("2", "CARI YANG SANGKUT", 710, "tengok", "Bil telefon? Kad kredit?", h=190, size=100, tick="tick"); s.row("3", "SELESAIKAN", 940, "selesaikan", "Satu-satu, simpan bukti", h=190, size=104, tick="tick")
    s = A.scene("lulus", "check", "y"); s.plain(); s.txt("LULUS KE TAK?|`BANK TENTUKAN`", 240, 160, 0.0, "slam", until="tapi"); s.txt("TAPI KAU KENA|`TAHU KAU KAT MANA`", 240, 160, "tapi", "slam"); s.prop("bank", 120, 660, 460, .05, "pop"); s.prop("map", 560, 700, 420, "mana", "pop", idle="swing")
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK AKU|*TENGOKKAN?*", 250, 190, 0.0, "slam"); s.who("sa", 190, 660, 640, .05, "up", "up", "down", "smile"); s.prop("mag", 560, 760, 400, .15, "pop", idle="swing")
    A.cta("saga-snow-white", "bio", tag="AKU SEMAK!", model="Saga")
