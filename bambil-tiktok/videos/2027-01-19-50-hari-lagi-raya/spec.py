import tips as T
BGM = "warm"
HOT = ["puluh", "raya", "lambat", "undur", "mac", "daftar", "lulus", "lengkap", "puasa", "februari", "serbu", "sempat", "warna", "tinggal", "percuma"]
NOTE = [("lima", "mula#3", "Tarikh dijangka, tertakluk pengumuman rasmi."), ("mula#3", None, "Tempoh ikut bank, stok & pendaftaran.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("50 HARI|`LAGI RAYA!`", 240, 190, 0.0, "now", x=130, w=820); s.car("saga-ruby-red", 100, 720, 880, 0.0, "cut", sweep=.4, snd=False); T.f0(s); s.txt("DAH LAMBAT KE?", 1110, 130, "dah", "slam", cls="bx rb")
    s = A.scene("jom", "zoom", "k"); s.plain(); s.txt("KIRA *UNDUR*", 270, 200, 0.0, "slam"); s.prop("hourglass", 330, 640, 420, .05, "pop", idle="swing")
    s = A.scene("raya#2", "bars", "n"); s.plain(); s.txt("DARI *10 MAC*", 236, 160, 0.0, "slam")
    for j, (t, b, c) in enumerate((("RAYA", "Dijangka 10 Mac 2027", 0.15), ("SIAP DAFTAR", "Kereta kena ada plat", "kereta"), ("BANK LULUS", "Loan kena lepas dulu", "bank"), ("DOKUMEN LENGKAP", "Ni langkah pertama kau", "dokumen"))): s.row(str(4 - j), t, 450 + j * 200, c, b, h=178, size=92, tick="tick" if j == 3 else None)
    s = A.scene("puasa", "whip", "k"); s.plain(); s.txt("PUASA MULA|*AWAL FEBRUARI*", 240, 160, 0.0, "slam"); s.crowd("ramai", 640, 540); s.txt("SEMUA SERBU SEKALI", 1150, 110, "serbu", "slam", cls="bx rb")
    s = A.scene("mula#3", "check", "y"); s.plain(); s.txt("MULA|`MINGGU NI`", 240, 170, 0.0, "slam")
    for j, c in enumerate(("saga-ruby-red", "saga-marine-blue", "saga-snow-white")): s.car(c, (40, 540, 290)[j], (650, 650, 860)[j], 500, ("pilih", j * .12 - .3), "pop", sweep=None, snd=j == 0, z=5 + j)
    s.txt("SEMPAT PILIH WARNA", 1130, 115, "pilih", "slam", cls="bx gb")
    s = A.scene("tunggu", "whip", "r"); s.plain(); s.txt("TUNGGU|_HUJUNG FEB?_", 240, 180, 0.0, "slam"); s.car("saga-snow-white", 200, 760, 680, 0.1, "left", sweep=None); s.prop("q", 430, 640, 240, .3, "pop", z=8); s.txt("AMBIL APA YANG TINGGAL", 1130, 100, "ambil", "slam", cls="bx yb")
    A.cta("saga-ruby-red", "percuma", tag="PERCUMA!", model="Saga")
