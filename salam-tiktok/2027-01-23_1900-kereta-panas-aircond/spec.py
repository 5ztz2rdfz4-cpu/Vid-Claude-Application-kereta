import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T; q = T.cue

BGM = "ads_drive.mp3"; OUTRO = ("BUANG PANAS DULU", "#SalamAutomobile")
GOLD = ["buang", "satu,", "dua,", "tiga,", "butang", "sejuk.", "bio."]; RED = ["panas.", "panas", "lambat", "terperangkap"]
NOTE = [(q("satu"), q("simpan"), "Panduan umum, rujukan Consumer Reports. Pandu perlahan dan selamat."), (q("klik"), None, "Ilustrasi sahaja.")]
def build(A):
    def matahari(s, x, y, w): i = s.el(T.sun(), x, y, w, w, 0.0, "cut", snd=None, z=2); s.add(f'tl.fromTo("#{i}ry",{{rotation:0}},{{rotation:{int(40*s.D)},duration:{s.D},ease:"none",svgOrigin:"150 150"}},0);'); return i
    def pintu(s, a=None, b=None, y=520):  # a = glass goes down, b = glass goes up
        i = s.el(T.door(), 190, y, 700, 571, 0.0, "cut", snd=None)
        if a is not None: s.add(f'tl.fromTo("#{i}gs",{{y:0}},{{y:262,duration:.7,ease:"power2.inOut"}},{s.L(a):.3f});'); s.fx("whoosh", a, .4)
        if b is not None: s.add(f'tl.fromTo("#{i}gs",{{y:262}},{{y:0,duration:.7,ease:"power2.inOut"}},{s.L(b):.3f});'); s.fx("whoosh", b, .4)
        return i
    s = A.scene(0); s.stage(y=1110, halo=(540, 700, 1100), tone="red", grid=False); s.txt("KERETA *BERJEMUR*", 285, 100, 0.0, "in"); T.f0(s); matahari(s, 720, 420, 260); s.car("axia-ivory-white", 60, 600, 900, 0.0, "cut", sweep=None, snd=False); T.f0(s); s.txt("AIRCOND !FULL?!", 425, 72, q("aircond"), "slam", x=40, w=660); s.txt("PATUTLAH LAMBAT SEJUK", 1105, 70, q("patutlah"), "slam", cls="rbox")
    s = A.scene(q("udara"), "flash"); s.stage(y=1110, halo=(540, 760, 1100), tone="red"); s.txt("UDARA !PANAS!", 285, 120, 0.0, "slam"); pintu(s); s.stamp("TERPERANGKAP", 180, 620, 100, q("terperangkap"), -7); s.txt("*BUANG* DIA DULU", 1095, 92, q("buang"), "slam")
    s = A.scene(q("satu"), "slash"); s.stage(y=1110, halo=(540, 760, 1100)); T.num(s, 1, "TURUNKAN TINGKAP", .05); pintu(s, q("turunkan")); s.txt("SEMUA SEKALI", 1105, 84, q("semua"), "slam", cls="box")
    s = A.scene(q("dua"), "slash"); s.stage(y=1080, halo=(540, 760, 1100)); T.num(s, 2, "AIRCOND + JALAN", .05); s.car("axia-ivory-white", 90, 480, 820, .1, "left"); s.txt("PERLAHAN", 960, 72, q("perlahan"), "slam", cls="box"); s.txt("*10 KE 20 SAAT*", 1070, 108, q("sepuluh"), "slam")
    s = A.scene(q("tiga"), "slash"); s.stage(y=1110, halo=(540, 760, 1100)); T.num(s, 3, "BARU TUTUP TINGKAP", .05); pintu(s, None, q("baru")); s.txt("PANAS DAH *KELUAR*", 1100, 80, q("tingkap#2"), "slam", cls="")
    s = A.scene(q("dah"), "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("LEPAS BEBERAPA MINIT", 290, 76, 0.0, "slam"); s.txt("TEKAN *BUTANG NI*", 385, 94, q("tekan"), "slam"); i = s.el(T.recirc(), 260, 530, 560, 463, q("tekan"), "pop"); T.flick(s, f"#{i}ar", s.L(q("pusingkan")), .4); s.txt("ANGIN SEJUK BERPUSING", 1030, 72, q("pusingkan"), "slam", cls="box")
    s = A.scene(q("simpan"), "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*SIMPAN,* CUBA ESOK", 285, 84, 0.0, "slam"); s.obj("clock", 320, 480, 440, .1); s.txt("BERAPA MINIT BARU SEJUK?", 925, 64, q("berapa"), "slam"); s.txt("*KOMEN!*", 1000, 100, q("komen"), "slam"); T.follow(s, (q("komen"), .15), 1130)
    k = q("klik"); s = A.scene(q("aircond#3"), "zoom"); s.cta("axia-coral-blue", k, k + 1, k + 2, k + 1, (k + 3, .15), kicker="AIRCOND DAH NAZAK?", l2="*KAT BIO*", foot="LINK KAT BIO")
COVER = dict(title="Kereta Panas?", pill="JANGAN TERUS ON", sub="Aircond Lagi Cepat Sejuk", objs=[dict(img=KIT + "objs/sun.png", x=690, y=650, w=330, h=330), dict(img=KIT + "ads/cars/axia-ivory-white.webp", x=70, y=820, w=860, h=460)])
