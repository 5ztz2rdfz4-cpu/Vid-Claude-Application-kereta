import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_tense.mp3"; OUTRO = ("HANDBRAKE DULU, BARU P", "#SalamAutomobile")
GOLD = ["betul.", "n,", "handbrake.", "duduk.", "tiga", "bio"]; RED = ["tup!", "tersangkut", "pin"]
NOTE = [(10, 30, "Gambar rajah ilustrasi: pin parking dalam gearbox auto."), (31, 51, "Panduan umum. Kereta handbrake elektronik lain sikit, rujuk buku manual."), (60, None, "Ilustrasi sahaja.")]
def build(A):
    car = ASSET("cars", "bezza-garnet-red.webp")
    def slope(s, y, a=0, b=0, at=0.0, d=.3):
        i = s.el(T.hill(car), 0, y, 1080, 620, 0.0, "cut", z=3, snd=None); T.f0(s); s.add(f'tl.fromTo("#{i}car",{{x:{a}}},{{x:{b},duration:{d},ease:"power2.in",immediateRender:false}},{s.L(at)});'); return i
    s = A.scene(0); s.stage(y=1120, halo=(540, 760, 1100), grid=False); slope(s, 500); s.txt("PARKING *ATAS BUKIT*", 290, 96, 0.0, "in"); T.f0(s); s.txt("P DULU?", 415, 92, 5, "slam", x=70, w=400, cls="rbox"); s.txt("HANDBRAKE DULU?", 415, 92, 8, "slam", x=480, w=540, cls="box")
    s = A.scene(10, "slash"); s.stage(y=1120, halo=(540, 760, 1100), tone="red", grid=False); slope(s, 500, 0, 46, 17, .45); s.txt("MASUK !P! DULU?", 290, 110, 0.0, "slam"); s.txt("KERETA GERAK SIKIT", 1075, 82, 16, "slam", cls="rbox")
    s = A.scene(19, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("!TUP!!", 560, 330, 0.0, "slam"); s.shake(.12, 22); s.fx("impact-bass-1", .02, .8)
    s = A.scene(20, "slash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("BERAT KERETA KAU", 290, 88, 0.0, "slam"); i = s.el(T.pawl(), 170, 430, 740, 592, 0.05, "pop"); s.add(f'tl.fromTo("#{i}gr",{{rotation:-9}},{{rotation:0,duration:.35,ease:"power3.in",svgOrigin:"300 330",immediateRender:false}},{s.L(24)-.2:.2f});tl.fromTo("#{i}pw",{{rotation:0}},{{rotation:2.5,duration:.07,yoyo:true,repeat:11,ease:"none",svgOrigin:"640 72",immediateRender:false}},{s.L(24)+.15:.2f});'); s.txt("TERSANGKUT KAT !1 PIN!", 1085, 76, 24, "slam")
    s = A.scene(31, "flash"); s.stage(y=1130, halo=(540, 760, 1100)); s.txt("CARA *BETUL*", 285, 110, 0.0, "slam")
    for k, (ic, a, c) in enumerate((("brake", "1. Pijak brek", 33), ("gear", "2. Masuk N", 35), ("check", "3. Tarik handbrake", 37), ("car", "4. Lepas brek", 39), ("park", "5. Baru masuk P", 45))): T.line(s, 425 + k * 150, ICO(ic, 88), a, "", c, "green" if k == 4 else "gold", h=134, size=54, tick="✓")
    s = A.scene(48, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TAMBAH", 300, 90, 0.0, "slam"); s.txt("*3 SAAT* JE", 400, 140, 49, "slam"); s.obj("clock", 330, 600, 420, 0.05)
    s = A.scene(52, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KAU BUAT YANG MANA?", 300, 84, 0.0, "slam"); s.el(T.tile("P", 330, "red"), 120, 500, 330, 330, .15, "slam"); s.el(T.tile("N", 330), 630, 500, 330, 330, .4, "slam"); s.txt("P DULU", 860, 56, .2, "up", x=90, w=390); s.txt("HANDBRAKE DULU", 864, 48, .45, "up", x=530, w=530); s.txt("*KOMEN!*", 990, 120, 59, "slam")
    s = A.scene(60, "zoom"); s.cta("bezza-ocean-blue", 65, 66, 68, 65, (68, .15), kicker="NAK TANYA PASAL KERETA BARU?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Bezza / Saga / Myvi"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="P Atau Handbrake", pill="MANA DULU?", sub="Kesilapan Auto", objs=[dict(img=KIT + "ads/cars/bezza-garnet-red.webp", x=310, y=850, w=750, h=400), dict(img=KIT + "objs/gearP.png", x=70, y=720, w=260, h=530)])
