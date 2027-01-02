import tips as T, noon as N
BGM = "punchy"
HOT = ["s70", "rs", "racing", "sport", "salah", "refined", "sportiness", "sopan", "empat", "merah", "belas", "turbo", "mak", "komen"]
NOTE = [("s70 rs", "apa", "Kereta S70 biasa, untuk ilustrasi. RS = Refined Sportiness (Proton, 5 Nov 2026)."), ("apa", "mak", "Ilustrasi. Ciri S70 RS 2027 dilapor paultan.org."), ("mak", None, "Gambar: S70 biasa. Harga & tarikh jualan: semak dengan aku.")]
def build(A):
    s = A.scene(tone="k"); s.plain(); s.txt("S70 *RS*", 236, 300, 0.0, "now"); s.txt("RS TU APA?", 560, 130, 0.0, "now", cls="bx yb"); s.car("s70-snow-white", 50, 790, 980, 0.0, "cut", sweep=.5, snd=False); T.f0(s)
    s = A.scene("racing", "bars", "r"); s.plain(); s.txt("RACING|SPORT?", 250, 270, 0.0, "slam"); s.prop("trophy", 330, 850, 400, .05, "pop"); s.stamp("SALAH!", 230, 900, 230, "salah", -9)
    s = A.scene("proton", "zoom", "y"); s.plain(); s.txt("REFINED|`SPORTINESS`", 250, 200, 0.0, "slam"); s.car("s70-armour-silver", 70, 680, 940, .05, "left"); s.txt("SPORTY, TAPI SOPAN", 1110, 120, "sporty", "slam", cls="bx rb")
    s = A.scene("apa#2", "whip", "k"); s.plain(); s.txt("APA *YANG LAIN?*", 250, 150, 0.0, "slam"); s.el(N.exhaust(), 110, 560, 860, 363, .1, "pop", snd=None); s.txt("EKZOS *4 HUJUNG*", 1020, 130, "hujung", "slam")
    s = A.scene("kaliper", "whip", "n"); s.plain(); s.txt("KALIPER BREK", 250, 150, 0.0, "slam"); s.el(N.caliper(), 250, 470, 580, 580, 0.0, "pop", snd=None); s.txt("!MERAH!", 1090, 170, "merah", "slam")
    s = A.scene("rim", "whip", "k"); s.plain(); s.txt("RIM *17 INCI*", 250, 180, 0.0, "slam"); s.prop("wheel", 270, 560, 540, 0.0, "pop", idle="spin")
    s = A.scene("kabin", "whip", "r"); s.plain(); s.txt("KABIN PUN|_ADA MERAH_", 240, 190, 0.0, "slam"); s.photo("s70-na-kabin-0", 90, 680, 900, 560, 0.0, frm="up", label="KABIN S70 BIASA")
    s = A.scene("enjin", "check", "y"); s.plain(); s.txt("ENJIN", 250, 170, 0.0, "slam"); s.prop("engine", 300, 560, 480, 0.0, "pop", until="satu", idle="jit"); s.txt("1.5", 440, 420, "satu", "slam"); s.txt("TURBO", 960, 200, "turbo", "slam", cls="bx rb")
    s = A.scene("mak", "bars", "n"); s.plain(); s.txt("MAK: *SEDAN KELUARGA*", 250, 115, 0.0, "slam", until="kau"); s.txt("KAU: !BENDA LAIN!", 250, 130, "kau", "slam"); s.who("mak", 130, 470, 560, .05, "up", "point", "down", "smile"); s.who("dude", 740, 470, 560, "kau", "up", "up", "up", "o", act="jump"); s.car("s70-marine-blue", 160, 900, 760, .1, "left", z=7)
    s = A.scene("rs#2", "whip", "w"); s.plain(); s.txt("RS KE *BIASA?*", 250, 170, 0.0, "slam"); N.card(s, 80, 500, 430, 330, N.sp("RS", 250), .05, "slam", bg=N.R, col="#fff", rot=-4); s.txt("SPORTY", 850, 90, .2, "pop", x=80, w=430, cls="bx kb", snd=False); s.car("s70-armour-silver", 500, 560, 560, "s70", "right"); s.txt("BIASA", 850, 90, "biasa", "pop", x=560, w=430, cls="bx kb"); s.stamp("KOMEN!", 320, 1060, 150, "komen", -6)
    A.cta("s70-marine-blue", "bio", tag="PERCUMA!", model="S70", form="UPDATE S70")
