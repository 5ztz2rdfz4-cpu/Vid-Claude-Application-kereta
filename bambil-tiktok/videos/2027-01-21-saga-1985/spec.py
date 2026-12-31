import tips as T
BGM = "warm"
HOT = ["ayah", "1985", "saga", "pertama", "kampung", "juta", "sekarang", "1.5", "kuda", "gelak", "beratur", "tag", "warna"]
NOTE = [("ayah", "empat", "Lukisan ilustrasi Saga generasi pertama."), ("empat", "sekarang", "Lebih 2.2 juta unit sejak 1985 (Proton, Julai 2026)."), ("enjin", "dulu", "Saga MC3 1.5: 120 PS. Ciri ikut varian.")]
def build(A):
    old = lambda s, y, w=860, at=0.0, fx="cut", col="#B3261E", x=None, until=None: s.el(T.oldsaga(col), 540 - w / 2 if x is None else x, y, w, w * .42, at, fx, snd=None, z=5, until=until)
    s = A.scene(tone="y"); s.plain(); s.txt("AYAH KAU|`ADA KERETA NI?`", 240, 170, 0.0, "now", x=130, w=820); old(s, 780, 900); T.f0(s)
    s = A.scene("1985", "bars", "w"); s.plain(); s.txt("1985", 240, 330, 0.0, "slam"); s.crowd("satu", 590, 480); old(s, 800, 820); s.txt("SATU KAMPUNG TENGOK", 1165, 100, "kampung", "slam", cls="bx yb")
    s = A.scene("empat", "zoom", "k"); s.plain(); s.txt("*41 TAHUN* KEMUDIAN", 250, 130, 0.0, "slam"); s.txt("LEBIH", 480, 100, "lebih", "pop"); s.txt("*2 JUTA*", 600, 260, "dua", "slam"); s.txt("UNIT TERJUAL", 960, 130, "unit", "slam", cls="bx yb")
    s = A.scene("sekarang", "whip", "k"); s.plain(); s.txt("NAMA SAMA|*KERETA LAIN TERUS*", 240, 160, "nama", "slam"); s.car("saga-ruby-red", 60, 700, 960, 0.0, "left")
    s = A.scene("enjin", "bars", "n"); s.plain(); s.txt("SAGA SEKARANG", 236, 140, 0.0, "slam"); s.car("saga-ruby-red", 190, 420, 700, 0.0, "cut", sweep=.3, snd=False); s.row("1", "ENJIN 1.5", 820, "1.5", h=170, size=100, tick="tick"); s.row("2", "120 KUASA KUDA", 1015, "seratus" if False else ("1.5", 1.0), h=170, size=92, tick="tick")
    s = A.scene("dulu", "whip", "k"); s.plain(); s.txt("DULU ORANG|!GELAK!", 236, 150, 0.0, "slam", until="sekarang"); old(s, 700, 760, until="sekarang"); s.txt("SEKARANG ORANG|*BERATUR!*", 236, 150, "sekarang", "slam"); s.crowd("sekarang", 600, 480); s.car("saga-ruby-red", 190, 830, 700, "sekarang", "right")
    s = A.scene("tag", "check", "y"); s.plain(); s.txt("`TAG AYAH KAU`", 250, 170, 0.0, "slam"); s.who("abah", 90, 560, 620, 0.0, "up", "down", "think", "talk"); s.txt("SAGA DULU|WARNA APA?", 560, 120, "saga", "slam", x=460, w=560)
    for j, c in enumerate(("#B3261E", "#FFFFFF", "#2D5DA8")): old(s, 850 + j * 125, 270, ("warna", j * .12), "pop", c, 610)
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK TENGOK|*SAGA BARU?*", 240, 180, 0.0, "slam"); s.car("saga-marine-blue", 80, 740, 920, 0.05, "right")
    A.cta("saga-ruby-red", "bio", tag="JOM TENGOK!", model="Saga", form="TANYA AKU")
