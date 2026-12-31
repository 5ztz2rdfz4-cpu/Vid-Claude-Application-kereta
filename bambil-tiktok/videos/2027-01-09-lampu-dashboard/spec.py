import tips as T
BGM = "curious"
HOT = ["lampu", "berhenti", "warna", "merah", "kuning", "semak", "berkelip", "hijau", "biru", "simpan", "komen"]
NOTE = [("merah", "simpan", "Panduan umum. Ikon & maksud ikut model, rujuk buku manual kereta kau.")]
def build(A):
    s = A.scene(tone="k"); s.plain(); s.bg.append('<div class="ab" style="left:0;top:640px;width:1080px;height:660px">' + T.dash() + "</div>")
    s.txt("LAMPU NI|*MENYALA!*", 236, 190, 0.0, "now"); s._lc = T.YL; i = s.el(T.lamp("enjin", T.YL, 360), 360, 700, 360, 360, 0.0, "cut", snd=None, z=7); T.f0(s); T.blink(s, f"#{i}b", .0); s.fx("pop", .05, .4)
    s.txt("BERHENTI?", 1090, 130, "berhenti", "slam", x=40, w=500, cls="bx rb", rot=-3); s.txt("JALAN?", 1090, 130, "terus", "slam", x=560, w=470, cls="bx gb", rot=3)
    s = A.scene("senang", "bars", "n"); s.plain(); s.txt("IKUT *WARNA* JE", 290, 170, 0.0, "slam")
    for j, c in enumerate((T.RD, T.YL, T.GN)): s.el(f'<div style="position:absolute;inset:0;border-radius:50%;background:{c};border:12px solid #fff;box-shadow:0 0 70px {c}"></div>', 90 + j * 310, 700, 280, 280, .15 + j * .28, "pop", idle="pulse")
    s = A.scene("merah", "whip", "k"); s.plain(); s._lc = T.RD; s.el(T.lamp("brek", T.RD, 400), 340, 780, 400, 400, .3, "pop", until="suhu", exit="cut", idle="pulse"); s.txt("!MERAH!", 256, 190, 0.0, "slam"); s.txt("BERHENTI|KAT TEMPAT SELAMAT", 485, 105, "berhenti", "pop"); T.lamps(s, [("suhu", "SUHU ENJIN", "suhu"), ("minyak", "MINYAK ENJIN", "tekanan"), ("brek", "BREK", "brek")], 790)
    s = A.scene("kuning", "whip", "k"); s.plain(); s._lc = T.YL; s.el(T.lamp("enjin", T.YL, 400), 340, 780, 400, 400, .3, "pop", until="enjin", exit="cut", idle="pulse"); s.txt("_KUNING_", 256, 190, 0.0, "slam"); s.txt("JANGAN PANIK|*SEMAK CEPAT*", 485, 115, "jangan", "pop"); T.lamps(s, [("enjin", "LAMPU ENJIN", "enjin"), ("abs", "ABS", "abs"), ("tayar", "ANGIN TAYAR", "tekanan")], 790)
    s = A.scene("lampu#3", "zoom", "r"); s.plain(); s.txt("LAMPU ENJIN|_BERKELIP?_", 236, 175, 0.0, "slam"); i = s.el(T.lamp("enjin", T.YL, 400), 340, 680, 400, 400, .05, "pop", z=6); T.blink(s, f"#{i}b", .4, .16); s.stamp("JANGAN PAKSA!", 150, 1110, 120, "jangan", -4)
    s = A.scene("hijau", "bars", "n"); s.plain(); s.txt("~HIJAU~ & ^BIRU^", 270, 170, 0.0, "slam"); s.txt("INFO JE", 490, 150, "info", "pop")
    s.el(T.lamp("signal", T.GN, 370), 130, 780, 370, 370, .1, "left", idle="pulse"); s.el(T.lamp("tinggi", T.BL, 370), 580, 780, 370, 370, "biru", "right", idle="pulse")
    s = A.scene("simpan", "check", "y"); s.plain(); s.txt("`SIMPAN` VIDEO NI", 250, 150, 0.0, "slam")
    for j, (c, a, b) in enumerate(((T.RD, "MERAH", "Berhenti kat tempat selamat"), (T.YL, "KUNING", "Jangan panik, semak cepat"), (T.GN, "HIJAU / BIRU", "Info je"))):
        s.row(f'<div class="n" style="width:126px;height:126px;background:{c};border-radius:50%"></div>', a, 500 + j * 215, .25 + j * .28, b, h=172, size=84)
    s = A.scene("lampu#5", "zoom", "k"); s.plain(); s.txt("LAMPU MANA|*PERNAH KELUAR?*", 236, 165, 0.0, "slam"); s.bubble("Komen kat bawah", 110, 640, 860, "komen", 110, .3)
    for j, (g, c) in enumerate((("suhu", T.RD), ("enjin", T.YL), ("tayar", T.YL), ("abs", T.YL))): s.el(T.lamp(g, c, 210), 75 + j * 240, 960, 210, 210, .2 + j * .12, "pop", idle="bob")
    A.cta("saga-ruby-red", "bio", tag="TANYA JE!", model="Saga", form="TANYA AKU")
