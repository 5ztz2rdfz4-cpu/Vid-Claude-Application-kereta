"""Jana projek HyperFrames bm/ dan en/ daripada src/ + rakaman dalam work/. Audio (suara+muzik+SFX) dicampur siap ke assets/mix.wav.
guna: python3 tools/build.py <folder laman> <folder node_modules>"""
import json, os, re, shutil, subprocess, sys, glob, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE, NM = sys.argv[1:3]; SR = 48000; KIT = f"{R}/src/kit"
def run(*c): subprocess.run(list(c), check=True)
def ff(*c): run("ffmpeg", "-nostdin", "-v", "error", "-y", *c)
L = {
"bm": dict(HL="ms", TITLE="Showroom Digital Salam Automobile (BM)", I1K="SELAMAT DATANG KE", I2="Website Baru", H1="Showroom", H2="Kini Dalam", H3="Poket Anda", HS1=164, HS2=146, HS3=156, OL="Kami guide anda dari", OS="sampai", OR="SHOWROOM DIGITAL",
  NOTA="Harga dan ansuran anggaran sahaja. Kelulusan tertakluk kepada bank.",
  t=dict(pusing=("PAMERAN KERETA", "Pusing. <span class='g'>Tukar Warna.</span>"), banding=("KELIRU PILIH VARIAN?", "Tarik &amp; <span class='g'>Banding</span>"), kira=("KALKULATOR ANSURAN", "Kira <span class='g'>Bulanan</span>"), gaji=("CARI IKUT BAJET", "Ikut <span class='g'>Gaji Anda</span>"), semak=("ISI BORANG ONLINE", "Semak <span class='g'>Kelayakan</span>"), cta=("SHOWROOM DIGITAL", "Jom <span class='g'>Masuk!</span>")),
  warna="Tukar warna", hdr="Harga dari", seb="sebulan", beza="Beza sebulan", ans="Ansuran", dep="Deposit", gaji="Gaji bersih", baj="Bajet sehingga", mod="dalam bajet anda", model="11 Model", free="PERCUMA", hub1="Kami akan", hub2="hubungi anda", cta="Klik Link Di Bio",
  k=dict(intro=dict(i1=2, i1a=8, i1b=9, i2=12, badge=17, hook=[0, 1, 3]), pusing=dict(warna=3, harga=4), banding=dict(garis=4, beza=7), kira=dict(keluar=7), gaji=dict(gaji=1, jumpa=2, kereta=3), semak=dict(percuma=5, hubungi=7), cta=dict(masuk=1, klik=5, link=6, bio=8), outro=dict(kami=2, A=6, sampai=7, Z=8)),
  gold="showroom digital salam automobile. major update! warna, harga. varian? beza. bulanan? deposit, gaji, bajet kelayakan? percuma. link bio."),
"en": dict(HL="en", TITLE="Salam Automobile Digital Showroom (EN)", I1K="WELCOME TO THE", I2="New Website", H1="The Showroom", H2="Is Now In", H3="Your Pocket", HS1=126, HS2=138, HS3=148, OL="We guide you from", OS="to", OR="DIGITAL SHOWROOM",
  NOTA="Prices and instalments are estimates only. Approval is subject to the bank.",
  t=dict(pusing=("CAR DISPLAY", "Spin. <span class='g'>Change Colour.</span>"), banding=("NOT SURE WHICH VARIANT?", "Drag &amp; <span class='g'>Compare</span>"), kira=("LOAN CALCULATOR", "Know Your <span class='g'>Monthly</span>"), gaji=("FIND BY BUDGET", "Match <span class='g'>Your Salary</span>"), semak=("ONLINE FORM", "Check <span class='g'>Eligibility</span>"), cta=("DIGITAL SHOWROOM", "Step <span class='g'>Inside!</span>")),
  warna="Change colour", hdr="Price from", seb="a month", beza="Difference a month", ans="Instalment", dep="Deposit", gaji="Net salary", baj="Budget up to", mod="within budget", model="11 Models", free="FREE", hub1="We will", hub2="contact you", cta="Tap The Link In Bio",
  k=dict(intro=dict(i1=4, i1a=11, i1b=10, i2=14, badge=19, hook=[0, 2, 5]), pusing=dict(warna=5, harga=6), banding=dict(garis=6, beza=8), kira=dict(keluar=11), gaji=dict(gaji=1, jumpa=4, kereta=5), semak=dict(percuma=10, hubungi=12), cta=dict(masuk=1, klik=5, link=7, bio=9), outro=dict(kami=2, A=6, sampai=7, Z=8)),
  gold="digital showroom. salam automobile's major update! colour, price. variant? difference. monthly? deposit, salary, budget. eligibility? free, link bio."),
"ar": dict(HL="ar", TITLE="معرض سلام أوتوموبيل الرقمي (AR)", I1K="أهلاً بكم في", I2="الموقع الجديد", H1="المعرض", H2="الآن", H3="في جيبك", HS1=190, HS2=150, HS3=210, OL="نرشدك من", OS="إلى", OA="الألف", OZ="الياء", OR="المعرض الرقمي", MU="تحديث كبير", IA="المعرض", IB="الرقمي",
  NOTA="الأسعار والأقساط تقديرية فقط، والموافقة تخضع للبنك.",
  t=dict(pusing=("عرض السيارات", "أدِر. <span class='g'>غيّر اللون.</span>"), banding=("محتار بين الفئات؟", "اسحب <span class='g'>وقارن</span>"), kira=("حاسبة الأقساط", "احسب <span class='g'>قسطك</span>"), gaji=("ابحث حسب الميزانية", "حسب <span class='g'>راتبك</span>"), semak=("نموذج إلكتروني", "تحقق من <span class='g'>أهليتك</span>"), cta=("المعرض الرقمي", "تفضّل <span class='g'>بالدخول!</span>")),
  warna="غيّر اللون", hdr="السعر من", seb="شهرياً", beza="الفرق الشهري", ans="القسط", dep="الدفعة الأولى", gaji="صافي الراتب", baj="الميزانية حتى", mod="ضمن ميزانيتك", model="11 موديلاً", free="مجاناً", hub1="سوف", hub2="نتواصل معك", cta="اضغط الرابط في البايو",
  k=dict(intro=dict(i1w=4, i1a=7, i1b=8, i2=12, badge=16, hook=[0, 1, 2]), pusing=dict(warna=3, harga=4), banding=dict(garis=4, beza=6), kira=dict(keluar=7), gaji=dict(gaji=1, jumpa=2, kereta=4), semak=dict(percuma=6, hubungi=7), cta=dict(masuk=1, klik=3, link=5, bio=7), outro=dict(kami=2, A=4, sampai=5, Z=6)),
  gold="المعرض الرقمي سلام أوتوموبيل. تحديث كبير! اللون، السعر. الفئات؟ الفرق. القسط الشهري؟ الدفعة الأولى، راتبك، ميزانيتك. مؤهل للتمويل؟ مجاناً، معرضنا. الرابط البايو."),
}
AR_CSS = """
@font-face{font-family:"Cairo";font-weight:600;src:url(assets/fonts/cairo-arabic-600-normal.woff2)}
@font-face{font-family:"Cairo";font-weight:700;src:url(assets/fonts/cairo-arabic-700-normal.woff2)}
@font-face{font-family:"Cairo";font-weight:800;src:url(assets/fonts/cairo-arabic-800-normal.woff2)}
@font-face{font-family:"Cairo";font-weight:900;src:url(assets/fonts/cairo-arabic-900-normal.woff2)}
/* Arab: kanan ke kiri, tiada jarak huruf (huruf mesti bersambung) */
#root{font-family:"Montserrat","Cairo",sans-serif}
.ttl,.kol,.co,.cp,#nota,#i1,#i2,#hook .w,#badge div,#pil div,#ou-line,#ou-az,#ou-r1{direction:rtl}
#url,#url div,.br{direction:ltr}
.kick,.h1,.big,.co .a,.co .b,.co .c,#hook .w,#badge div,#pil div,#ou-r .t1{letter-spacing:0!important}
.kick{font-size:34px}.h1{line-height:1.35;margin-top:0}.big{line-height:1.3}#hook .w{line-height:1.3}
.co .a,.co .c{line-height:1.45}#badge div,#pil div{line-height:1.3}
#ou-r .t1{font-size:38px;line-height:1.3}#ou-line{font-size:42px!important}
.tegak #i1{top:216px}.tegak #i2{top:206px}.tegak #badge{top:398px}.tegak .ttl{top:232px}
"""
PRICE = json.load(open(f"{R}/work/harga.json")) if os.path.exists(f"{R}/work/harga.json") else dict(saga="RM38,990", g="RM541", av="RM690", beza="RM149", bajet="RM900")
def scene(l, k, T):
    d, (kk, h1), t0, t1 = L[l], L[l]["t"][k], T["t0"], T["t1"]; dx = dict(kira=-128, gaji=128).get(k, 0)
    vid = f'<video id="v-{k}" class="clip vd" src="assets/{k}.mp4" data-start="{t0}" data-duration="{round(t1 - t0 + (.06 if k == "semak" else .46), 3)}" data-track-index="{ORD.index(k)}" muted playsinline></video>'
    ph = f'<div class="full z"><div class="full" style="left:{dx}px"><div class="hp" data-layout-ignore><div class="in"></div><div class="bar">10:00<i></i><b></b></div></div>{vid}</div></div>'
    c = dict(
      pusing=f'''<div class="co" id="p-sw" style="left:760px;top:700px"><div class="a">{d["warna"]}</div><div class="sw"><i style="background:#a3161c"></i><i style="background:#1d4e9b"></i><i style="background:#c9ccd1"></i><i style="background:#f6f6f6"></i></div></div><div class="co gold" id="p-hr" style="left:44px;top:1010px"><div class="a">Proton Saga · {d["hdr"].lower()}</div><div class="b">{PRICE["saga"]}</div></div>''',
      banding=f'''<div class="co" id="b-l" style="left:30px;top:640px"><div class="a">Myvi</div><div class="b" style="font-size:48px"><bdi dir="ltr">1.3 G</bdi></div><div class="c">{PRICE["g"]} {d["seb"]}</div></div><div class="co" id="b-r" style="left:{772 if l=="bm" else 782}px;top:640px"><div class="a">Myvi</div><div class="b g" style="font-size:48px"><bdi dir="ltr">1.5 AV</bdi></div><div class="c">{PRICE["av"]} {d["seb"]}</div></div><div class="full" style="top:1150px;height:200px;display:block"><div class="co gold" id="b-b" style="left:{600 if l=="bm" else 566}px;top:0;text-align:center"><div class="a">{d["beza"]}</div><div class="b" style="font-size:80px">{PRICE["beza"]}</div></div></div>''',
      kira=f'''<div class="co" id="k-c" style="left:736px;top:660px;width:318px"><div class="a">{d["ans"]}</div><div class="b g" style="font-size:64px" id="k-kb">RM436</div><div class="c">{d["seb"]}</div><div style="height:2px;background:rgba(243,220,164,.3);margin:18px 0"></div><div class="a">{d["dep"]}</div><div class="b" style="font-size:50px" id="k-d">10%</div></div>''',
      gaji=f'''<div class="co" id="g-1" style="left:30px;top:600px;width:318px"><div class="a">{d["gaji"]}</div><div class="b">RM3,000</div></div><div class="co" id="g-2" style="left:30px;top:776px;width:318px"><div class="a">{d["baj"]}</div><div class="b g">{PRICE["bajet"]}</div><div class="c">{d["seb"]}</div></div><div class="co gold" id="g-3" style="left:30px;top:984px;width:318px"><div class="b" style="font-size:54px">{d["model"]}</div><div class="a">{d["mod"]}</div></div>''',
      semak=f'''<div class="co gold" id="s-p" style="left:{716 if l=="bm" else 780}px;top:620px;padding:18px 28px"><div class="b" style="font-size:52px">{d["free"]}</div></div><div class="co" id="s-h" style="left:36px;top:1010px;display:flex;align-items:center;gap:22px"><svg width="74" height="74" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#e0b766"/><path d="M6.500 12.500l3.700 3.700 7.300-8" fill="none" stroke="#1b1407" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg><div><div class="a">{d["hub1"]}</div><div class="b" style="font-size:38px">{d["hub2"]}</div></div></div>''',
      cta=f'''<img class="kr" id="c1" src="assets/car/myvi.webp" alt="" style="left:-40px;top:925px;width:440px"/><img class="kr" id="c2" src="assets/car/s70.webp" alt="" style="left:680px;top:925px;width:440px"/><div id="url"><div><svg width="30" height="34" viewBox="0 0 15 17"><rect x="1" y="7" width="13" height="9" rx="2" fill="#e0b766"/><path d="M4 7V5a3.500 3.500 0 0 1 7 0v2" fill="none" stroke="#e0b766" stroke-width="2"/></svg>salamautomobile.github.io</div></div><div id="pil"><div><svg width="58" height="58" viewBox="0 0 24 24" fill="none" stroke="#1b1407" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.500.5l3-3a5 5 0 0 0-7-7l-1.700 1.700"/><path d="M14 11a5 5 0 0 0-7.500-.5l-3 3a5 5 0 0 0 7 7l1.700-1.700"/></svg>{d["cta"]}</div></div><div id="jari" data-layout-ignore></div>''')[k]
    return f'  <div class="full sc" id="{k}">\n    <div class="ttl"><div class="kick">{kk}</div><div class="h1">{h1}</div></div>\n    {ph}\n    {c}\n  </div>'
ORD = ["pusing", "banding", "kira", "gaji", "semak", "cta"]
CAP = dict(
bm="Selamat datang ke / showroom digital / Salam Automobile. / Website baru kami, / dah ada major update! / Pusing kereta, / tukar warna, / terus nampak harga. / Keliru pilih varian? / Tarik garis ni, / terus nampak beza. / Nak tahu bulanan? / Laras deposit, / kiraan terus keluar. / Taip gaji, / jumpa kereta / ikut bajet anda. / Nak semak kelayakan? / Isi form, percuma. / Nanti kami hubungi anda. / Jom masuk / showroom digital kami. / Klik link di bio.",
ar="أهلاً بكم في / المعرض الرقمي / من سلام أوتوموبيل. / موقعنا الجديد، / حصل على / تحديث كبير! / أدِر السيارة، / غيّر اللون، / وشاهد السعر. / محتار بين الفئات؟ / اسحب الخط، / وشاهد الفرق. / كم القسط الشهري؟ / عدّل الدفعة الأولى، / ويظهر فوراً. / اكتب راتبك، / وشاهد ما يناسب / ميزانيتك. / هل أنت مؤهل للتمويل؟ / املأ النموذج مجاناً، / وسنتواصل معك. / تفضّل بزيارة معرضنا. / اضغط على الرابط / في البايو.",
en="Welcome to / Salam Automobile's / digital showroom. / Our new website / just got a / major update! / Spin the cars, / change the colour, / see the price. / Not sure which variant? / Drag the line, / and see the difference. / Want to know the monthly? / Adjust the deposit, / and see it instantly. / Type your salary, / and find cars / that fit your budget. / Want to check / your eligibility? / Fill in the form. / It's free, / and we'll contact you. / Step into / our digital showroom. / Tap the link in bio.")
def caps(l, S):
    G = []; gold = set(L[l]["gold"].split())
    ws = [w for s in S.values() if s["id"] != "outro" for w in s["words"]][dict(bm=5, en=7, ar=4)[l]:]
    for g in CAP[l].split("/"):
        n = g.split(); cur, ws = ws[:len(n)], ws[len(n):]; assert [w[0] for w in cur] == n, (cur, n); G.append(cur)
    assert not ws, ws
    H, D = [], []
    for i, g in enumerate(G):
        s = g[0][1] - .06; e = min(G[i + 1][0][1] - .06, g[-1][2] + .7) if i + 1 < len(G) else g[-1][2] + .3
        H.append(f'  <div class="cp" id="cp{i}">' + "".join(f'<span id="cp{i}w{n}">{w[0]}</span>' for n, w in enumerate(g)) + "</div>"); D.append(dict(i=i, s=round(s, 3), e=round(e, 3), w=[[w[1], int(w[0].lower() in gold)] for w in g]))
    return "\n".join(H), D
def arab(x):   # tukar bahagian tetap dalam templat kepada bahasa Arab
    d = L["ar"]
    for a, b in ((">Showroom</span>&nbsp;", f">{d['IA']}</span>&nbsp;"), (">Digital</span>", f">{d['IB']}</span>"), ("<div>MAJOR UPDATE</div>", f"<div>{d['MU']}</div>"), ('id="ou-A">A<', f'id="ou-A">{d["OA"]}<'), ('id="ou-Z">Z<', f'id="ou-Z">{d["OZ"]}<'), ("</style>", AR_CSS + "</style>"), ('<div id="root"', '<div id="root" class="%s"' % ("tegak" if 'data-width="1080"' in x else "lebar"))): assert a in x, a; x = x.replace(a, b, 1)
    return x
def sfx(n):
    p = f"{R}/work/sfx/{n}.wav"
    if not os.path.exists(p): os.makedirs(os.path.dirname(p), exist_ok=True); ff("-i", f"{R}/audio-asal/cur1.mp3" if n == "tirai" else f"{KIT}/sfx/{n}.mp3", "-ar", str(SR), "-ac", "2", p)
    y, _ = sf.read(p); return y / (np.abs(y).max() + 1e-9)
def audio(l, ev, out):
    v, _ = sf.read(f"{R}/work/{l}/voice.wav"); m, _ = sf.read(f"{R}/work/{l}/bgm.wav"); n = len(v); fx = np.zeros((n, 2))
    for name, t, g, off in ev:
        y = sfx(name)[int(off * SR):]; i = int(t * SR); y = y[:n - i]; fx[i:i + len(y)] += y * g
    y = f"{R}/work/{l}/mix0.wav"; sf.write(y, (v + m + fx) * .5, SR); lufs = lambda f: float(re.findall(r"I:\s+(-[\d.]+) LUFS", subprocess.run(["ffmpeg", "-nostdin", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    g = -14 - lufs(y)
    for _ in range(3): ff("-i", y, "-af", f"volume={g}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=60:level=0,aresample={SR}", out); g += -14 - lufs(out)
def acara(l, S, W, T, I, O, at):   # senarai kesan bunyi
    s = lambda q: S[q]["t0"]; ix = lambda e, m, a: dict(en=e, bm=m, ar=a)[l]; ev = [("riser", 0, .16, 7.9), ("tirai", .02, .35, 0), ("impact-bass-1", 0.02, .45, 0)] + [("impact-bass-2", at("intro", i), .28, 0) for i in I["hook"][1:]]
    ev += [("tirai", O - .1, .9, 0), ("impact-bass-1", O, .6, 0), ("whoosh", O + .35, .22, 0), ("whoosh-short", T["i1a"] - .05, .16, 0), ("whoosh", T["car"], .2, 0), ("whoosh-short", T["i2"] - .15, .2, 0), ("whoosh", T["badge"] - .5, .22, 0), ("impact-bass-1", T["badge"] + .08, .6, 0), ("sparkle", T["badge"] + .2, .14, 0), ("whoosh", s("pusing") - .5, .28, 0)]
    c1 = at("pusing", ix(3, 2, 2)) + .1; ev += [("click-soft", s("pusing") + .22, .35, 0), ("click-soft", at("pusing", ix(2, 1, 1)) + .12, .35, 0), ("click-soft", c1, .4, 0), ("click-soft", c1 + .55, .4, 0), ("pop", W["warna"] - .05, .2, 0), ("pop", W["harga"] - .06, .32, 0)]
    ev += [("whoosh", s("banding") - .02, .35, 0), ("pop", W["garis"] - .4, .2, 0), ("pop", W["garis"] - .25, .2, 0), ("whoosh-short", at("banding", ix(4, 3, 3)) + .4, .1, 0), ("impact-bass-2", W["beza"] - .05, .25, 0), ("pop", W["beza"] - .05, .3, 0)]
    ev += [("whoosh", s("kira") - .02, .3, 0), ("sparkle", s("kira"), .08, 0), ("pop", s("kira") + .8, .25, 0), ("ping", W["keluar"], .22, 0), ("whoosh", s("gaji") - .02, .33, 0)] + [("key-press", at("gaji", 0) + .18 + i * .15, .4, 0) for i in range(4)] + [("pop", W["jumpa"], .25, 0), ("pop", W["kereta"] + .2, .28, 0)]
    tf = at("semak", ix(5, 3, 4)) - .55; ts = at("semak", ix(11, 6, 7)) - .1; ev += [("whoosh", s("semak") - .28, .32, 0), ("whoosh-short", s("semak") + .15, .22, 0)] + [("key-press", tf + i * .105, .2, 0) for i in range(12)] + [("click-soft", tf + 1.38, .3, 0), ("click-soft", ts, .45, 0), ("impact-bass-2", W["percuma"], .25, 0), ("pop", W["percuma"], .25, 0), ("ping", W["hubungi"] - .05, .2, 0)]
    ev += [("tirai", s("cta") - .3, .7, 0), ("impact-bass-1", s("cta") - .02, .4, 0), ("whoosh", s("cta") + .5, .22, 0), ("pop", W["klik"] - .05, .32, 0), ("click-soft", W["link"], .5, 0), ("click-soft", W["bio"] + .1, .5, 0), ("whoosh", s("outro") - .05, .3, 0), ("impact-bass-1", s("outro") + .35, .35, 0), ("sparkle", s("outro") + .6, .12, 0), ("pop", W["A"], .18, 0), ("pop", W["Z"], .22, 0), ("sparkle", W["Z"] + .2, .14, 0)]
    return ev
for l in ((sys.argv[3:] or ("bm", "en")) if __name__ == "__main__" else ()):
    J = json.load(open(f"{R}/work/{l}/timing.json")); S = {s["id"]: s for s in J["scenes"]}; d = L[l]; at = lambda s, i: S[s]["words"][i][1]; D = f"{R}/{l}"; A = f"{D}/assets"
    shutil.rmtree(A, ignore_errors=True); [os.makedirs(f"{A}/{x}") for x in ("logo", "car", "fonts", "intro")]; os.makedirs(f"{D}/lib", exist_ok=True)
    for f in glob.glob(f"{KIT}/logo/*.png"): shutil.copy(f, f"{A}/logo/")
    for w in (600, 700, 800, 900): shutil.copy(f"{NM}/@fontsource/montserrat/files/montserrat-latin-{w}-normal.woff2", f"{A}/fonts/")
    if l == "ar": [shutil.copy(f"{NM}/@fontsource/cairo/files/cairo-arabic-{w}-normal.woff2", f"{A}/fonts/") for w in (600, 700, 800, 900)]
    shutil.copy(f"{NM}/gsap/dist/gsap.min.js", f"{D}/lib/"); [shutil.copy(f"{NM}/three/build/{x}", f"{D}/lib/") for x in ("three.module.js", "three.core.js")]; shutil.copy(f"{R}/src/phone3d.js", D)
    for a, b in dict(saga="saga-ruby-red", x50="x50-armour-silver", myvi="myvi-cranberry-red", s70="s70-marine-blue").items():
        f = f"{SITE}/assets/car/{b}.webp"; f = f if os.path.exists(f) else sorted(x for x in glob.glob(f"{SITE}/assets/car/{a}-*.webp"))[0]; ff("-i", f, "-vf", "scale=1000:-1", "-c:v", "libwebp", "-quality", "90", f"{A}/car/{a}.webp")
    for k in ORD:
        e = f"{R}/work/{l}/{k}.720.mp4"; src = f"{R}/work/{l}/{k}.mp4"
        if os.path.exists(e) and os.path.getmtime(e) > os.path.getmtime(src): shutil.copy(e, f"{A}/{k}.mp4"); continue
        ff("-i", src, "-vf", "scale=720:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-g", "15", "-an", e); shutil.copy(e, f"{A}/{k}.mp4")
    ff("-i", f"{R}/work/{l}/f_intro/%04d.jpg", "-vf", "scale=618:-2:flags=lanczos", "-q:v", "3", "-start_number", "0", f"{A}/intro/%04d.jpg")
    nf = len(glob.glob(f"{A}/intro/*.jpg")); O = 2.08; k = d["k"]; W = {n: at(s, i) for s, q in k.items() if s != "intro" for n, i in q.items()}; I = k["intro"]
    H, C = caps(l, S); T = dict(s={i: [s["t0"], s["t1"]] for i, s in S.items()}, w=W, open=O, lag=.35, frames=nf, badge=at("intro", I["badge"]), h=[at("intro", i) for i in I["hook"]], i1=at("intro", dict(bm=5, en=7, ar=4)[l]), i1a=min(at("intro", I["i1a"]), at("intro", I["i1b"])), i1b=max(at("intro", I["i1a"]), at("intro", I["i1b"])), i2=at("intro", I["i2"]), car=at("intro", I["i2"]) - 1.0, caps=C)
    if l == "en": T["i1a"], T["i1b"] = T["i1a"] - .12, T["i1b"] - .12
    x = open(f"{R}/src/index.tpl.html").read(); rep = {**{q: str(v) for q, v in d.items() if isinstance(v, (str, int))}, "SCENES": "\n".join(scene(l, q, S[q]) for q in ORD), "CAPS": H, "T": json.dumps(T), "KIRA": open(f"{R}/work/{l}/kira.json").read().replace(' "', ' "').replace('RM', 'RM'), "HT2": str(660 + d["HS1"]), "HT3": str(685 + d["HS1"] + d["HS2"])}
    if l == "ar": x = arab(x)
    if l == "en": x = x.replace('<span id="i1a" style="display:inline-block">Showroom</span>&nbsp;<span id="i1b" class="g" style="display:inline-block;padding:0 .06em .14em 0">Digital</span>', '<span id="i1a" style="display:inline-block">Digital</span>&nbsp;<span id="i1b" class="g" style="display:inline-block;padding:0 .06em .14em 0">Showroom</span>')
    x = re.sub(r"%%(\w+)%%", lambda m: rep[m[1]], x); assert "%%" not in x; open(f"{D}/index.html", "w").write(x)
    json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, open(f"{D}/hyperframes.json", "w"), indent=1); json.dump({"name": f"showroom-digital-{l}", "private": True, "type": "module"}, open(f"{D}/package.json", "w"), indent=1)
    ev = acara(l, S, W, T, I, O, at)
    audio(l, ev, f"{A}/mix.wav"); print(l, "siap", nf, {q: round(v, 2) for q, v in W.items()}, [T[q] for q in ("badge", "i1a", "i1b", "i2", "car", "h")])
