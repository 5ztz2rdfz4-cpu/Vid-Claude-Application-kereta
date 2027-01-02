import tips as T, noon as N
BGM = "curious"
HOT = ["tujuh", "sembilan", "tahun", "rm600", "rm730", "jimat", "rm3,500", "awal", "lebih", "sesak", "jangan", "roti", "komen"]
L = "Tertakluk kepada kelulusan bank."
NOTE = [("loan", "jadi", "Anggaran: pinjaman RM50,000, kadar efektif 6% setahun, kira atas baki. Kadar sebenar ikut bank."), ("jadi", None, "Anggaran sahaja. " + L)]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("LOAN KERETA", 236, 190, 0.0, "now")
    for x, n, c, r in ((60, "7", N.R, -4), (560, "9", N.B, 4)): N.card(s, x, 540, 460, 620, N.sp(n, 420) + N.sp("TAHUN", 110), 0.0, "cut", bg=c, col="#fff", rot=r)
    N.card(s, 450, 760, 180, 180, N.sp("VS", 100), 0.0, "cut", bg=N.K, col=N.Y, z=8); T.f0(s)
    s = A.scene("contoh", "bars", "k"); s.plain(); s.txt("CONTOH PINJAM", 250, 130, 0.0, "slam"); s.odo("50,000", 420, 270, "lima", .7); s.car("saga-snow-white", 150, 780, 780, .1, "left")
    s = A.scene("sembilan#2", "whip", "n"); s.plain(); s.txt("*SEBULAN*", 246, 160, 0.0, "slam")
    N.card(s, 60, 480, 960, 340, "", 0.0, "left", bg=N.B, col="#fff"); s.txt("9 TAHUN", 510, 84, 0.0, "pop", x=80, w=920, snd=False, z=8); s.odo("600", 595, 190, "rm600", .6, z=8)
    N.card(s, 60, 870, 960, 340, "", "tujuh", "right", bg=N.R, col="#fff"); s.txt("7 TAHUN", 900, 84, "tujuh", "pop", x=80, w=920, snd=False, z=8); s.odo("730", 985, 190, "rm730", .6, z=8)
    s = A.scene("tapi", "zoom", "y"); s.plain(); s.txt("TAPI 7 TAHUN|`JIMAT FAEDAH`", 240, 165, 0.0, "slam"); s.prop("coin", 310, 640, 460, .05, "pop", until="lebih", idle="swing"); s.odo("3,500", 750, 280, "rm3,500", .8); s.txt("LEBIH KURANG", 650, 64, "lebih", "pop", cls="bx kb", snd=False); s.txt("HABIS 2 TAHUN AWAL", 1090, 115, "habis", "slam", cls="bx gb")
    s = A.scene("jadi", "check", "k"); s.plain(); s.txt("JADI, *MANA SATU?*", 250, 140, 0.0, "slam"); N.card(s, 60, 490, 960, 340, N.sp("MAMPU BAYAR LEBIH?", 92) + "<div style='height:130px'></div>", "mampu", "left", bg="#fff"); s.stamp("AMBIL 7", 330, 655, 120, "ambil", -5); N.card(s, 60, 900, 960, 340, N.sp("DAH SESAK?", 92) + "<div style='height:130px'></div>", "kalau", "right", bg="#fff"); s.stamp("AMBIL 9", 330, 1065, 120, "sembilan", 4, col=N.B)
    s = A.scene("jangan", "bars", "r"); s.plain(); s.txt("JANGAN KEJAR JIMAT|_SAMPAI MACAM NI_", 240, 145, 0.0, "slam"); s.who("dude", 60, 640, 640, .05, "up", "hold", "think", "o"); s.prop("teh", 420, 820, 330, "hujung", "pop"); s.el('<svg viewBox="0 0 300 200" width="100%" height="100%"><ellipse cx="150" cy="140" rx="140" ry="46" fill="#fff" stroke="#10141B" stroke-width="9"/><path d="M50 128 Q60 62 150 58 Q244 62 250 128 Q150 160 50 128z" fill="#E9B25C" stroke="#10141B" stroke-width="9"/><path d="M92 96 q20 -14 40 0 M150 84 q22 -12 42 4 M110 124 q30 -12 60 0" fill="none" stroke="#A8641F" stroke-width="9" stroke-linecap="round"/></svg>', 640, 850, 390, 260, "roti", "slam"); s.txt("ROTI KOSONG", 1150, 95, "roti", "pop", x=520, w=520, cls="bx yb")
    s = A.scene("kau#2", "whip", "w"); s.plain(); s.txt("KAU *PILIH* MANA?", 250, 145, 0.0, "slam"); s.bubble("TEAM 7", 60, 490, 560, .15, 140, .2); s.bubble("TEAM 9", 460, 750, 560, .4, 140, .7); s.stamp("KOMEN!", 330, 1070, 150, "komen", -5)
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK KIRA|*KERETA KAU?*", 250, 190, 0.0, "slam"); s.prop("slip", 120, 730, 430, .05, "pop"); s.prop("coin", 560, 760, 380, .15, "pop", idle="swing")
    A.cta("saga-snow-white", "bio", tag="AKU KIRAKAN!", model="Saga", form="KIRA BULANAN")
