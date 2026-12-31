import tips as T
BGM = "punchy"
HOT = ["langgar", "empat", "satu", "dua", "tiga", "gambar", "polis", "komprehensif", "od-kfk", "ncd", "jangan", "sign", "simpan"]
NOTE = [("empat#2", "jangan", "OD-KFK: tuntutan kerosakan sendiri bila pihak lain yang salah. Ikut syarat polisi, kenderaan persendirian."), ("satu", "empat#2", "Pastikan kau selamat dulu. Ada kecederaan, telefon 999.")]
def build(A):
    s = A.scene(tone="r"); s.plain(); s.txt("KENA|_LANGGAR!_", 240, 200, 0.0, "now"); s.car("saga-snow-white", 20, 760, 620, 0.0, "cut", sweep=None, snd=False); s.car("s70-marine-blue", 480, 700, 600, 0.0, "cut", sweep=None, snd=False, z=4); T.f0(s); s.shake(.04, 24); s.fx("impact-bass-2", .02, .9); s.burst(560, 850, .05, 420, 16); s.txt("BUKAN SALAH KAU", 1130, 125, "bukan", "slam", cls="bx yb")
    s = A.scene("buat", "bars", "k"); s.plain(); s.txt("BUAT *4 BENDA* NI", 250, 150, 0.0, "slam"); s.slots([480, 660, 840, 1020], h=150)
    s = A.scene("satu", "whip", "n"); s.plain(); T.head(s, 1, "AMBIL|*GAMBAR*"); s.prop("cam", 300, 590, 480, "ambil", "pop", idle="bob"); s.fx("click-soft", "gambar", .9); s.flash("gambar", .8)
    for j, (t, c) in enumerate((("PLAT", "plat"), ("ROSAK", "kerosakan"), ("JALAN", "jalan"))): s.txt(t, 1130, 100, c, "slam", x=50 + j * 330, w=320, cls="bx yb")
    s = A.scene("dua", "whip", "k"); s.plain(); T.head(s, 2, "BUTIRAN|*DIA*"); s.row("1", "NAMA", 590, "nama", h=180, size=100, tick="tick"); s.row("2", "NO. TELEFON", 805, "telefon", h=180, size=100, tick="tick"); s.row("3", "NO. PLAT", 1020, "plat", h=180, size=100, tick="tick")
    s = A.scene("tiga", "whip", "n"); s.plain(); T.head(s, 3, "LAPORAN|*POLIS*"); s.prop("doc", 110, 620, 420, "laporan", "pop"); s.prop("clock", 560, 620, 420, "dalam", "pop"); s.txt("DALAM 24 JAM", 1090, 150, "dalam", "slam", cls="bx yb")
    s = A.scene("empat#2", "whip", "k"); s.plain(); T.head(s, 4, "INSURANS|*KOMPREHENSIF?*"); s.prop("umbrella", 340, 560, 400, .1, "pop", until="claim", idle="swing"); s.txt("TANYA PASAL|*OD-KFK*", 980, 140, "tanya", "slam", until="claim"); s.row("1", "CLAIM SENDIRI", 610, "claim", "Dengan insurans kau", h=190, size=92, tick="tick"); s.row("2", "NCD SELAMAT", 840, "ncd", "Biasanya tak terjejas", h=190, size=92, tick="tick")
    s = A.scene("jangan", "zoom", "r"); s.plain(); s.txt("JANGAN SIGN|_APA-APA!_", 240, 190, 0.0, "slam"); s.prop("docs", 280, 690, 520, .05, "pop"); s.prop("x", 560, 860, 340, "apa-apa", "slam", z=8)
    s = A.scene("simpan", "check", "y"); s.plain(); s.txt("`SIMPAN` SEKARANG", 240, 150, 0.0, "slam"); s.prop("phone", 80, 510, 420, .05, "pop"); s.prop("lesen", 540, 520, 460, "tag", "pop"); s.txt("BUKAN LEPAS KENA", 990, 105, "bukan", "slam", cls="bx rb", until="tag"); s.txt("TAG KAWAN|`BARU DAPAT LESEN`", 980, 125, "tag", "slam")
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("ADA|*SOALAN?*", 250, 210, 0.0, "slam"); s.prop("speech", 330, 760, 420, .05, "pop", idle="bob"); T.lab(s, "?", 330, 820, 420, 170, .2)
    A.cta("saga-ruby-red", "bio", tag="TANYA JE!", model="Saga", form="TANYA AKU")
