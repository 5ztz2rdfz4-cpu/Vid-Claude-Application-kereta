BGM = "punchy"; BGM_DB = 0; SILENT = True; CAPS = False; HOT = []
NOTE = [("kuasa", "bumbung", "Angka Proton untuk S70 Flagship X 2026 (1.5L i-GT turbo)."), ("klik", None, "Kelulusan tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(tone="c"); s.txt("S70", 270, 300, 0.0, "now"); s.txt("FLAGSHIP X", 590, 150, 0.0, "now", cls="bx yb"); s.tw = [q.replace("{opacity:0},{opacity:1,duration:0.01", "{opacity:1},{opacity:1,duration:0.01") for q in s.tw]; s.txt("TAK PAYAH CAKAP BANYAK", 1500, 92, .95, "slam"); s.fx("impact-bass-2", 0.0, .5)
    s = A.scene("kuasa", "zoom2", "c"); s.odo("181", 300, 400, 0.0, pre="", suf="PS", dur_=.6); s.txt("TURBO 1.5", 790, 120, .75, "pop", cls="bx rb"); s.fx("car-pass", .1, .5)
    s = A.scene("laju", "zoom2", "c"); s.txt("0-100", 300, 260, 0.0, "slam"); s.txt("*7.5 SAAT*", 600, 250, .75, "slam"); s.fx("riser", 0.0, .35); s.fx("car-pass", .7, .5)
    s = A.scene("bumbung", "bars", "y"); s.plain(); s.txt("ADA", 250, 200, 0.0, "slam"); s.txt("*SUNROOF*", 470, 260, .25, "slam"); s.car("s70-armour-silver", 40, 850, 1000, .1, "right", sweep=.5)
    s = A.scene("tandatangan", "check", "c"); s.txt("SIGN.", 1180, 280, 0.0, "slam")
    s = A.scene("semak", "zoom2", "c"); s.txt("*SEMAK.*", 1180, 270, 0.0, "slam")
    s = A.scene("masuk", "zoom2", "c"); s.txt("MASUK.", 1180, 270, 0.0, "slam")
    s = A.scene("punya", "flash", "c"); s.txt("DAN HARI NI,", 250, 170, 0.0, "slam"); s.txt("*DIA PUNYA.*", 450, 230, .5, "slam"); s.fx("impact-bass-2", .5, .5)
    A.cta("s70-armour-silver", "bio", tag="PERCUMA!", model="S70 Flagship X")
