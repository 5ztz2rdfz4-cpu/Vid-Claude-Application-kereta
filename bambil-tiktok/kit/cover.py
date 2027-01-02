# Uniform Bam Bil covers, 1080x1440 (3:4 profile grid). Usage: python3 bambil/kit/cover.py [slug-part ...]   -> bambil/videos/<slug>/cover.jpg
import sys, os, re, json, html, subprocess, tempfile
KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KIT); import art, tips, noon
def tile(k, c, z): return f'<div style="position:relative;width:{z}px;height:{z}px">{tips.lamp(k, c, z)}</div>'
from PIL import Image, ImageFont
V = os.path.join(os.path.dirname(KIT), "videos"); CH = json.load(open(KIT + "/stk/h.json")); F = ImageFont.truetype(KIT + "/fonts/Anton.ttf", 200); n = [0]
art.PR["clock6"] = art.PR["clock"].replace('<g class="@@-h">', '<path d="M100 100 V30 A70 70 0 0 1 141.1 43.4 z" fill="#FFC629"/><g transform="rotate(300 100 100)">').replace('<g class="@@-m">', '<g transform="rotate(36 100 100)">')
def ab(x, y, w, inner, rot=0, z=2): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">{inner}</div>'
def pr(name, x, y, w, rot=0, z=2): n[0] += 1; return ab(x, y, w, art.stick(art.PR[name], (0, 0, 200, 200), f"c{n[0]}", w, w), rot, z)
def who(k, x, y, h, a="down", b="down", m="smile", z=2): n[0] += 1; w = round(h * 320 / 660); return ab(x, y, w, art.stick(art.person(k, a, b, m), (0, 0, 320, 660), f"c{n[0]}", w, h), 0, z)
def car(c, x, y, w, z=3, rot=0): return ab(x, y, w, f'<img src="file://{KIT}/stk/{c}.webp" style="position:relative;width:100%;display:block"/>', rot, z)
def baby(x, y, w, z=4): return ab(x, y, w, art.stick(art.baby(), (0, 0, 200, 220), "bb", w, round(w * 1.1)), 0, z)
def cloth(x, y, w, z=3): return ab(x, y, w, art.stick(art.cover_car(), (0, 0, 600, 300), "cc", w, w // 2), 0, z)
def photo(d, x=90, y=590, w=900, h=660, rot=-2, pos="50% 30%"): import glob; f = glob.glob(f"{V}/{d}*/cover/photo.*")[0]; return ab(x, y, w, f'<img src="file://{f}" style="display:block;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};border-radius:34px;border:14px solid #fff;box-shadow:16px 18px 0 rgba(0,0,0,.35)"/>', rot, 3)
def svg(x, y, w, inner, vw, vh, rot=0, z=3): n[0] += 1; return ab(x, y, w, f'<div style="height:{w * vh // vw}px">' + inner.replace('%%', f'v{n[0]}') + '</div>', rot, z)
def hrt(x, y, w, k, rot): return pr('heart', x, y, w, rot, 2) + pr(k, x + w * .27, y + w * .22, round(w * .46), rot, 3)
C = {  # slug part: (tag, title, objects)
 "2026-12-24": ("KERETA RAYA", "*76 HARI*|LAGI RAYA!", lambda: car("saga-ruby-red", 70, 760, 940) + pr("ketupat", 60, 660, 170, -10) + pr("ketupat", 850, 660, 170, 10)),
 "2026-12-25": ("BERITA PROTON", "SETIAP *6 MINIT*|1 SAGA TERJUAL", lambda: pr("clock6", 70, 620, 560) + car("saga-marine-blue", 450, 930, 590)),
 "2026-12-26": ("SAGA RM38,990", "APA KAU|!TAK DAPAT?!", lambda: pr("screen", 90, 640, 620, -4) + pr("x", 560, 780, 400, 6, 4)),
 "2026-12-27": ("BERITA PROTON", "*PERSONA*|DAH TAK ADA!", lambda: car("s70-marine-blue", 50, 790, 960) + ab(70, 640, 700, '<span style="display:inline-block;background:#F43B30;color:#fff;font-size:84px;line-height:1.15;padding:4px 30px 12px;border-radius:14px;border:8px solid #fff;transform:skewX(-6deg)">GANTINYA: S70</span>', 0, 5)),
 "2026-12-28": ("TIPS LOAN", "BARU *GRAD*|BOLEH BELI KERETA?", lambda: who("grad", 150, 610, 690, "up", "down") + pr("cert", 520, 700, 470, 6)),
 "2026-12-29": ("BERITA PROTON", "JANGAN BELI|*SUV* DULU!", lambda: cloth(80, 770, 920) + pr("warn", 770, 640, 230, 8, 4)),
 "2026-12-30": ("TIPS LOAN", "SUBMIT *5 SA?*|!SILAP!!", lambda: "".join(who("sa", 30 + j * 195, 700 + (j % 2) * 40, 580, ("hold", "up")[j % 2], ("point", "down")[j % 2], "talk") for j in range(5))),
 "2026-12-31": ("SAGA EXECUTIVE", "TAMBAH *RM6,000*|DAPAT APA?", lambda: pr("cash", 50, 700, 420, -14) + pr("cash", 610, 700, 420, 14) + pr("gift", 280, 690, 540, 0, 4)),
 "2027-01-01": ("AZAM 2027", "TAHUN NI|*BELI KERETA!*", lambda: who("dude", 110, 610, 690, "up", "up") + pr("key", 440, 700, 560, -18)),
 "2027-01-02": ("BERITA PROTON", "AMA02|*BERAPA HARGA?*", lambda: car("ama02", 50, 720, 980) + pr("q", 60, 600, 210, -12, 4) + pr("q", 820, 600, 210, 12, 4)),
 "2027-01-09": ("TIPS KERETA", "LAMPU NI|*BERHENTI ATAU JALAN?*", lambda: ab(60, 640, 440, tile("enjin", tips.YL, 440), -5) + ab(580, 640, 440, tile("suhu", tips.RD, 440), 5)),
 "2027-01-10": ("DELIVERY", "JUMPA KAT *TIKTOK*|SEKARANG *PEGANG KUNCI*", lambda: photo("2027-01-10") + pr("key", 760, 1000, 260, -14, 5)),
 "2027-01-18": ("DELIVERY", "*S70 FLAGSHIP X*|TAK PAYAH CAKAP", lambda: photo("2027-01-18", rot=0, pos="50% 20%")),
 "2027-01-23": ("CERITA CUSTOMER", "*TENGAH SCROLL*|DIA TEKAN SATU BUTANG", lambda: photo("2027-01-23", rot=2, pos="50% 0%") + pr("hand", 780, 1000, 240, -8, 5)),
 "2027-01-11": ("TIPS LOAN", "SEBELUM SIGN|*TANYA 1 SOALAN NI*", lambda: who("dude", 90, 610, 690, "down", "think", "o") + pr("docs", 430, 660, 480, 4) + pr("q", 780, 600, 260, 12, 4)),
 "2027-01-13": ("TIPS KERETA", "TAYAR KAU|*LAHIR TAHUN BILA?*", lambda: ab(0, 640, 1080, tips.tyre("3522", True).replace("%%", "ty"))),
 "2027-01-14": ("TIPS LOAN", "DOKUMEN LOAN|*KAU KUMPULAN MANA?*", lambda: pr("docs", 320, 600, 440) + "".join(ab(100 + j * 310, 1010, 250, f'<div style="background:#10141B;border:10px solid #fff;border-radius:36px;font-size:170px;line-height:200px;text-align:center;color:#FFC629">{j+1}</div>', (-5, 0, 5)[j], 4) for j in range(3))),
 "2027-01-03": ("KIRA BAJET", "SIAPA HANTAR|*ANAK SEKOLAH?*", lambda: who("kid", 160, 620, 680, "wave", "down") + pr("schoolbag", 540, 740, 440, 6)),
 "2027-01-04": ("KERETA RAYA", "KL KE KELANTAN|*SAGA LARAT KE?*", lambda: pr("map", 330, 570, 430, -4) + car("saga-snow-white", 90, 800, 900) + pr("luggage", 60, 640, 230, -8) + pr("bagraya", 800, 640, 230, 8)),
 "2027-01-05": ("SIMPAN VIDEO NI", "JANGAN AMBIL|!KUNCI DULU!!", lambda: pr("key", 70, 640, 640, -14) + pr("x", 580, 780, 400, 0, 4)),
 "2027-01-06": ("KERETA RAYA", "KERETA RAYA|*IKUT ORANG*", lambda: who("dude", 30, 620, 460) + who("abah", 280, 620, 460) + who("mum", 560, 620, 460) + who("blue", 810, 620, 460) + car("s70-marine-blue", 10, 930, 520, 4) + car("emas5", 560, 890, 500, 4) + car("saga-ruby-red", 270, 1010, 540, 5)),
 "2027-01-15": ("OWNER X50 & S70 TURBO", "DALAM JEM|*JANGAN BUAT NI*", lambda: car("x50-teal-bayou-green", 30, 880, 560, 4) + car("s70-marine-blue", 500, 800, 560, 3) + ab(330, 600, 420, tips.clutch(True).replace("%%", "cl"), -4, 2)),
 "2027-01-16": ("SIMPAN VIDEO NI", "KENA LANGGAR|*BUAT 4 BENDA NI*", lambda: car("saga-snow-white", 40, 860, 700) + pr("cam", 640, 620, 380, 8, 4) + pr("warn", 70, 620, 260, -8, 4)),
 "2027-01-17": ("TIPS LOAN", "BANK A !REJECT!|*BANK B LULUS?*", lambda: pr("bank", 60, 640, 440, -3) + pr("bank", 570, 640, 440, 3) + pr("x", 290, 920, 250, 6, 4) + pr("tick", 800, 920, 250, 6, 4)),
 "2027-01-20": ("PROTON X50 BARU", "CAKAP MELAYU|*DIA FAHAM!*", lambda: car("x50-teal-bayou-green", 70, 840, 940) + pr("speech", 600, 570, 400, 8, 4) + ab(640, 640, 320, '<div style="font-family:Anton;font-size:74px;line-height:1.05;color:#10141B;text-align:center">BUKA<br>TINGKAP</div>', 8, 5)),
 "2027-01-24": ("RAMAI TAK TAHU", "BUTANG NI|*JANGAN TEKAN!*", lambda: ab(300, 680, 480, '<div style="position:relative;width:480px;height:480px">' + tips.escbtn(True, 480) + "</div>", -5, 4) + pr("warn", 60, 940, 280, -8, 5) + pr("x", 740, 940, 280, 6, 5)),
 "2027-01-19": ("KERETA RAYA", "*50 HARI LAGI*|KIRA UNDUR!", lambda: car("s70-snow-white", 70, 800, 940) + pr("ketupat", 60, 640, 180, -10) + pr("ketupat", 840, 640, 180, 10)),
 "2027-01-21": ("PROTON SAGA", "SAGA 1985|*VS SEKARANG*", lambda: ab(40, 640, 620, tips.oldsaga().replace("%%", "os"), 0, 3) + car("saga-ruby-red", 380, 930, 680, 4)),
 "2027-01-04-12": ("BERITA PROTON", "X30 NI ADA|*DUA JANTUNG*", lambda: hrt(40, 600, 340, "fuel", -8) + hrt(700, 600, 340, "bolt", 8) + car("ama02", 60, 830, 960, 4)),
 "2027-01-05-12": ("TIPS KERETA", "CERMIN KAU|*MACAM NI?*", lambda: svg(110, 610, 800, noon.mirror(.42), 800, 560, 0) + pr("x", 720, 890, 300, 6, 5)),
 "2027-01-06-12": ("BERITA PROTON", "MPV PROTON|*BILA SAMPAI?*", lambda: cloth(80, 760, 920) + pr("q", 60, 600, 230, -12, 4) + pr("q", 790, 600, 230, 12, 4)),
 "2027-01-07-12": ("SIMPAN VIDEO NI", "KAKI ATAS|!DASHBOARD?!", lambda: svg(90, 610, 900, noon.legs(True), 1000, 800, 0)),
 "2027-01-08-12": ("BERITA PROTON", "*202,668*|PROTON TERJUAL", lambda: car("s70-marine-blue", 240, 600, 620, 3) + car("saga-ruby-red", 20, 830, 580, 4) + car("x50-teal-bayou-green", 490, 840, 580, 5)),
 "2027-01-09-12": ("TIPS KERETA", "MENGANTUK|*MASA DRIVE?*", lambda: car("saga-snow-white", 60, 790, 920) + pr("speech", 620, 570, 400, 6, 4) + ab(675, 650, 290, '<div style="font-family:Anton;font-size:110px;line-height:1.05;color:#10141B;text-align:center">ZZZ</div>', 6, 5)),
 "2027-01-10-12": ("TIPS LOAN", "GAJI BERAPA|*NAK BELI SAGA?*", lambda: car("saga-ruby-red", 60, 830, 940, 4) + pr("coin", 60, 610, 300, -8, 3) + pr("cash", 640, 590, 380, 10, 3)),
 "2027-01-11-12": ("BERITA PROTON", "DIBUAT KAT SINI|*LOGO BUKAN PROTON*", lambda: pr("map", 330, 570, 430, -4) + car("x50-teal-bayou-green", 60, 800, 950)),
 "2027-01-12-12": ("TIPS LOAN", "KAWAN MINTA|!JADI PENJAMIN!", lambda: who("red", 90, 620, 680, "wave", "point", "smile") + pr("docs", 500, 690, 480, 5) + pr("warn", 770, 600, 230, 8, 4)),
 "2027-01-13-12": ("TIPS KERETA", "KERETA AUTO|!DUA KAKI?!", lambda: svg(210, 690, 640, noon.pedals(), 800, 720)),
 "2027-01-14-12": ("PROTON S70", "S70 *RS*|RS TU APA?", lambda: car("s70-snow-white", 60, 770, 960) + pr("q", 800, 700, 190, 12, 2)),
 "2027-01-15-12": ("TIPS LOAN", "ADA REKOD *CTOS*|BOLEH BELI KERETA?", lambda: pr("docs", 70, 640, 500, -5) + who("dude", 620, 600, 690, "down", "think", "o")),
 "2027-01-16-12": ("TIPS LOAN", "LOAN KERETA|*7 KE 9 TAHUN?*", lambda: "".join(ab(x, 620, 440, f'<div style="background:{c};border:12px solid #fff;border-radius:44px;font-size:430px;line-height:560px;height:590px;text-align:center;color:#fff">{t}</div>', r, 4) for x, c, t, r in ((70, "#F43B30", "7", -5), (570, "#2F6BFF", "9", 5)))),
 "2027-01-17-12": ("TIPS KERETA", "BREK KECEMASAN|!JANGAN PAM!!", lambda: ab(280, 620, 520, tile("abs", tips.YL, 520), -4)),
}
def title(t):
    ls = t.split("|"); mk = lambda q: re.sub(r"!(.+?)!(?=$|!| )", r'<span class="r">\1</span>', re.sub(r"\*(.+?)\*", r'<span class="y">\1</span>', html.escape(q))).replace("</span>!", "</span>"); o = ""
    for q in ls: pl = re.sub(r"[*!]", "", q); s = min(215, 915 / (F.getlength(pl) / 200 + (.34 if "!" in q[:1] or " !" in q else .06))); o += f'<div style="font-size:{s:.0f}px">{mk(q)}</div>'
    return o
CSS = f"""@font-face{{font-family:Anton;src:url(file://{KIT}/fonts/Anton.ttf)}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1440px;background:#10141B;overflow:hidden;position:relative;font-family:Anton;text-transform:uppercase}}
.shc *{{fill:#000!important;stroke:#000!important}}.shc{{opacity:.3}}.olc *{{fill:#fff!important;stroke:#fff!important;stroke-width:24px!important}}
.t{{position:absolute;left:60px;top:176px;width:980px;transform:skewX(-6deg);transform-origin:0 100%;color:#fff;line-height:1.13;white-space:nowrap;-webkit-text-stroke:18px #10141B;paint-order:stroke fill;z-index:6}}.y{{color:#FFC629}}.r{{background:#F43B30;border-radius:.1em;padding:.02em .14em .07em;-webkit-text-stroke:0;display:inline-block;line-height:1.08;margin-top:.1em}}
.g{{position:absolute;left:66px;top:70px;background:#FFC629;color:#10141B;font-size:46px;line-height:1.2;padding:5px 26px 10px;border-radius:14px;transform:skewX(-8deg);z-index:6}}"""
BG = '<svg style="position:absolute;inset:0" width="1080" height="1440"><defs><pattern id="d" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="17" cy="17" r="8" fill="#242D3B"/></pattern><pattern id="e" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="17" cy="17" r="8" fill="#E0A800"/></pattern></defs><path d="M640 0 H1080 V520 L820 520z" fill="url(#d)"/><path d="M0 1010 L1080 800 V1440 H0z" fill="#fff"/><path d="M0 1036 L1080 826 V1440 H0z" fill="#FFC629"/><path d="M0 1130 L520 1030 L300 1440 H0z" fill="url(#e)"/><path d="M700 -10 h70 l-90 190 h-70z M830 -10 h30 l-90 190 h-30z" fill="#FFC629"/></svg>'
FT = f'<div style="position:absolute;left:0;bottom:0;width:1080px;height:128px;background:#10141B;border-top:12px solid #fff;z-index:7"></div><img src="file://{KIT}/logo.png" style="position:absolute;left:44px;bottom:22px;width:196px;height:196px;border-radius:50%;border:9px solid #fff;z-index:8"/><div style="position:absolute;left:270px;bottom:20px;font-size:66px;line-height:1.2;color:#fff;transform:skewX(-6deg);z-index:8;white-space:nowrap">BAM BIL <span class="y">JUAL PROTON</span></div>'
def main():
    want = sys.argv[1:]; jobs = []; T = tempfile.mkdtemp()
    for d in sorted(os.listdir(V)):
        k = d[:13] if re.match(r"\d{4}-\d\d-\d\d-12-", d) else d[:10]  # 12pm slot folders have their own key
        if k not in C or (want and not any(w in d for w in want)): continue
        tag, tt, fn = C[k]; h = f"{T}/{k}.html"; open(h, "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{BG}<div class="g">{tag}</div><div class="t">{title(tt)}</div>{fn()}{FT}</body>'); jobs.append((h, f"{V}/{d}/cover.jpg"))
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1440}});for(const [h,o] of " + json.dumps(jobs) + "){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);await p.screenshot({path:o,type:'jpeg',quality:93});}await b.close()})()"
    open(T + "/s.cjs", "w").write(js); subprocess.run(["node", T + "/s.cjs"], check=True)
    for _, o in jobs: assert Image.open(o).size == (1080, 1440); print("cover", os.path.dirname(o).split("/")[-1])
main()
