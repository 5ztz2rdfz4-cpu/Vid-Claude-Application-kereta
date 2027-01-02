import tips as T, noon as N
BGM = "punchy"
HOT = ["kecemasan", "ayah", "pam", "jangan", "terkunci", "meluncur", "abs", "laju", "tekan", "kuat", "tahan", "elak", "bergegar", "normal", "hantar"]
NOTE = [("brek", "sekarang#2", "Untuk kereta yang ada ABS. Kereta lama tanpa ABS lain caranya."), ("sekarang#2", "hantar", "Panduan umum. ABS bantu kawal stereng, bukan jamin jarak berhenti lebih pendek. Rujuk buku manual.")]
def build(A):
    def press(s, i, at, n, d, dy=-50): s.add(f'tl.fromTo("#{i} [id$=fr]",{{y:0}},{{y:{dy},duration:{d},yoyo:true,repeat:{n},ease:"sine.inOut",immediateRender:false}},{s.L(at):.3f});')
    one = lambda glow="b": N.pedals(left=False, xr=-372, glow=glow)
    s = A.scene(tone="r"); s.plain(); s.txt("BREK KECEMASAN|_PAM BREK?_", 236, 175, 0.0, "now"); i = s.el(one(), 160, 600, 760, 684, 0.0, "cut", snd=None); T.f0(s); press(s, i, 0.0, int(s.D / .16), .16); s.stamp("JANGAN!", 320, 820, 210, "jangan", -8)
    s = A.scene("dulu", "bars", "k"); s.plain(); s.txt("DULU *TAK ADA ABS*", 250, 140, 0.0, "slam", until="tayar"); s.txt("TAYAR !TERKUNCI!", 250, 140, "tayar", "slam"); s.el(T.oldsaga(), 60, 640, 800, 336, .05, "left", snd="car-pass"); s.el('<svg viewBox="0 0 900 60" width="100%" height="100%"><path d="M0 20 H900 M60 46 H860" stroke="#fff" stroke-width="12" stroke-dasharray="60 16" opacity=".8"/></svg>', 130, 985, 900, 60, "meluncur", "right", snd="whoosh"); s.txt("KERETA MELUNCUR", 1100, 110, "meluncur", "slam", cls="bx rb")
    s = A.scene("sekarang#2", "whip", "y"); s.plain(); s.txt("SEKARANG *ABS*|`PAM UNTUK KAU`", 240, 165, 0.0, "slam"); s.el(T.lamp("abs", T.YL, 480), 300, 640, 480, 480, .05, "slam", idle="pulse"); s.txt("LAGI LAJU DARI KAKI", 1160, 100, "laju", "pop", cls="bx kb")
    s = A.scene("kerja", "check", "n"); s.plain(); s.txt("KERJA KAU *SENANG*", 250, 130, 0.0, "slam", until="tekan"); s.slots([480, 720, 960], h=200); s.row("1", "TEKAN KUAT", 480, "tekan", h=200, size=116, tick="tick"); s.row("2", "TAHAN", 720, "tahan", h=200, size=116, tick="tick"); s.row("3", "PUSING, ELAK", 960, "pusing", h=200, size=112, tick="tick"); s.txt("BUAT *3 BENDA* NI", 250, 130, "tekan", "slam")
    s = A.scene("pedal", "zoom", "k"); s.plain(); s.txt("PEDAL *BERGEGAR?*", 250, 145, 0.0, "slam", until="normal"); s.txt("~NORMAL!~", 240, 200, "normal", "slam"); i = s.el(one(""), 190, 520, 700, 630, 0.0, "pop", snd=None, idle="jit"); s.txt("JANGAN ANGKAT KAKI", 1150, 105, "angkat", "slam", cls="bx rb")
    s = A.scene("hantar", "whip", "y"); s.plain(); s.txt("HANTAR KAT|`AYAH KAU`", 240, 190, 0.0, "slam"); s.who("abah", 110, 690, 600, .05, "up", "hold", "down", "smile"); N.phone(s, 520, 660, 480, "AYAH, JANGAN PAM!", .1)
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("ADA|*SOALAN?*", 250, 210, 0.0, "slam"); s.prop("speech", 330, 760, 420, .05, "pop", idle="bob"); T.lab(s, "?", 330, 820, 420, 170, .2)
    A.cta("saga-ruby-red", "bio", tag="TANYA JE!", model="Saga", form="TANYA AKU")
