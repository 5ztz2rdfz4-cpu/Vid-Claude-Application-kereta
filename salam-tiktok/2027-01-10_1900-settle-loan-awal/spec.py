import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_drive.mp3"; OUTRO = ("SETTLE LOAN AWAL: TANYA 2 NOMBOR", "#SalamAutomobile")
GOLD = ["jimat", "rm36,000", "rm31,000", "rm4,600", "rm5,000", "goodwill", "discount", "settlement", "diskaun", "bio"]; RED = []
NOTE = [(12, 36, "Contoh: loan RM50,000, 3.3% setahun, 9 tahun, settle lepas 48 bulan. Anggaran sahaja, angka sebenar ikut bank."), (37, 44, "Goodwill discount: perjanjian sebelum 1 Jun 2026, tertakluk syarat bank."), (45, None, "Tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 780, 1100)); s.txt("SETTLE LOAN *AWAL*", 300, 100, 0.0, "in")
    s.el(T.calc("RM?"), 90, 480, 470, 580, 0.0, "cut", z=4); T.f0(s); s.who("kau", 570, 500, 470, 0.0, "down", "chin", "worry", enter="cut"); s.txt("JIMAT RIBUAN?", 1085, 96, 6, "slam", cls="box")
    s = A.scene(8, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("BETUL KE?", 330, 150, 0.0, "slam"); s.who("sa", 290, 540, 500, 0.0, "down", "one", "talk"); s.txt("JOM KIRA", 1085, 110, 10, "slam", cls="box")
    s = A.scene(12, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("CONTOH *LOAN*", 300, 96, 0.0, "slam")
    T.line(s, 450, ICO("money", 96), "Loan RM50,000", "3.3% setahun", 13); T.line(s, 625, ICO("calendar", 96), "Tempoh 9 tahun", "108 bulan", 14); T.line(s, 800, ICO("check", 96), "Dah bayar 4 tahun", "48 bulan", 18, "green")
    s.txt("TINGGAL *5 TAHUN*", 1010, 84, 19, "up")
    s = A.scene(21, "whip"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("BAKI ANSURAN", 300, 84, 0.0, "slam"); s.strike("RM36,000", 410, 170, 23, 26)
    T.panel(s, 80, 640, 920, 420, 25, "green"); s.txt("SETTLE *HARI NI*", 685, 72, 26, "slam"); s.odo("31,000", 800, 190, 30); s.txt("LEBIH KURANG", 1006, 34, 29, "fade", snd=False)
    s = A.scene(32, "flash"); s.stage(y=1080, halo=(540, 760, 1150)); s.txt("*JIMAT* DALAM", 300, 120, 0.0, "slam"); s.txt("*RM4,600*", 450, 190, 34, "slam"); s.txt("SAMPAI", 665, 60, 35, "fade", snd=False); s.txt("*RM5,000*", 745, 190, 36, "slam"); s.el(T.cash(), 385, 935, 310, 192, 34, "pop")
    s = A.scene(37, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("LOAN SEBELUM", 300, 84, 0.0, "slam"); s.txt("*JUN 2026?*", 395, 130, 39, "slam"); s.obj("doc", 330, 560, 420, 0.05); s.txt("TANYA GOODWILL DISCOUNT", 1040, 62, 43, "slam", cls="box")
    s = A.scene(45, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("ESOK *CALL BANK*", 300, 100, 46, "slam"); s.txt("MINTA 2 NOMBOR", 420, 62, 49, "up", cls="box")
    T.line(s, 570, ICO("doc", 110), "1. Baki settlement", "Berapa kena bayar hari ni?", 51, h=190, size=58); T.line(s, 790, ICO("money", 110), "2. Diskaun", "Berapa rebat / goodwill discount?", 54, h=190, size=58); s.txt("*SIMPAN* VIDEO NI", 1035, 74, (54, .35), "pop")
    s = A.scene(55, "zoom"); s.cta("saga-snow-white", 58, 59, 61, 58, 62, kicker="NAK TUKAR KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Kira baki & kereta baru", f=(("BAKI LOAN", "RM __,___"), ("MODEL IDAMAN", "Saga / Bezza / S70"), ("NO. WHATSAPP", "01_-___ ____")), btn="AKU KIRAKAN")
COVER = dict(title="Settle Awal", pill="JIMAT BERAPA?", sub="Jom Kira Betul-Betul", objs=[dict(img=KIT + "objs/calc.png", x=330, y=700, w=470, h=570)])
