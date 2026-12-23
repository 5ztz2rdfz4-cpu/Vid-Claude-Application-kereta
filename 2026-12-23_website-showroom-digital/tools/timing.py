"""Masa perkataan (ElevenLabs), rehat tambahan antara babak, suara + muzik siap. -> work/<lang>/timing.json, voice.wav, bgm.wav"""
import json, os, subprocess, sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000
W = {
"bm": """Showroom|.16|.56 kini|.64|.96 dalam|1.12|1.52 poket|1.56|1.84 anda.|2.04|2.4 Selamat|2.56|2.8 datang|2.88|3.2 ke|3.28|3.36 showroom|3.44|3.76 digital|4|4.24 Salam|4.48|4.8 Automobile.|4.88|5.68 Website|5.85|6.24 baru|6.36|6.48 kami,|6.52|7 dah|7.12|7.28 ada|7.36|7.6 major|7.68|8.08 update!|8.16|8.8
Pusing|8.98|9.28 kereta,|9.36|9.88 tukar|10|10.24 warna,|10.32|10.8 terus|10.96|11.28 nampak|11.32|11.6 harga.|11.8|12.2
Keliru|12.44|12.72 pilih|12.76|12.96 varian?|13.04|13.44 Tarik|13.8|14.08 garis|14.16|14.48 ni,|14.56|14.8 terus|14.88|15.2 nampak|15.24|15.52 beza.|15.6|16.12
Nak|16.32|16.4 tahu|16.48|16.64 bulanan?|16.72|17.2 Laras|17.52|17.84 deposit,|18.08|18.48 kiraan|18.52|18.96 terus|19.04|19.36 keluar.|19.44|19.84
Taip|20.18|20.4 gaji,|20.44|21.04 jumpa|21.16|21.36 kereta|21.44|21.76 ikut|21.92|22.24 bajet|22.32|22.56 anda.|22.76|23.04
Nak|23.36|23.44 semak|23.52|23.76 kelayakan?|23.8|24.4 Isi|24.66|24.88 form,|24.96|25.36 percuma.|25.48|26 Nanti|26.24|26.64 kami|26.72|27.04 hubungi|27.12|27.36 anda.|27.44|27.84
Jom|28.08|28.32 masuk|28.4|28.64 showroom|28.72|28.96 digital|29.12|29.28 kami.|29.36|29.8 Klik|29.92|30.16 link|30.24|30.32 di|30.4|30.48 bio.|30.68|30.96
Salam|31.2|31.6 Automobile.|31.68|32.56 Kami|32.6|32.8 guide|32.92|33.04 anda|33.24|33.44 dari|33.52|33.76 A|33.92|34.16 sampai|34.32|34.64 Z.|34.8|35.1""",
"en": """The|.08|.24 showroom|.4|.8 is|.88|1.12 now|1.2|1.36 in|1.4|1.44 your|1.52|1.6 pocket.|1.68|2.3 Welcome|2.45|2.88 to|2.96|3.04 Salam|3.12|3.44 Automobile's|3.52|4.32 digital|4.52|4.72 showroom.|4.8|5.4 Our|5.66|5.84 new|5.92|6.08 website|6.32|6.56 just|6.64|6.8 got|6.84|6.98 a|7.06|7.14 major|7.2|7.6 update!|7.68|8.3
Spin|8.54|8.8 the|8.88|8.96 cars,|9.04|9.68 change|9.75|9.92 the|10|10.08 colour,|10.24|10.72 see|10.8|10.88 the|10.96|11.04 price.|11.28|11.6
Not|11.9|12.08 sure|12.16|12.24 which|12.36|12.48 variant?|12.72|13.1 Drag|13.32|13.6 the|13.64|13.68 line,|13.76|14.12 and|14.16|14.4 see|14.48|14.56 the|14.64|14.72 difference.|15|15.4
Want|15.65|15.76 to|15.84|15.88 know|15.92|16 the|16.04|16.08 monthly?|16.16|16.6 Adjust|16.93|17.2 the|17.24|17.28 deposit,|17.36|17.92 and|18.04|18.16 see|18.24|18.32 it|18.4|18.64 instantly.|18.72|19.35
Type|19.65|19.84 your|19.92|20 salary,|20.24|20.52 and|20.56|20.72 find|20.84|20.96 cars|21.04|21.28 that|21.36|21.52 fit|21.6|21.68 your|21.76|21.84 budget.|22.04|22.35
Want|22.65|22.72 to|22.8|22.88 check|22.96|23.04 your|23.12|23.2 eligibility?|23.32|23.95 Fill|24.27|24.4 in|24.48|24.56 the|24.64|24.72 form.|24.88|25.08 It's|25.3|25.44 free,|25.52|25.97 and|26.03|26.08 we'll|26.12|26.32 contact|26.52|26.72 you.|26.8|27
Step|27.26|27.6 into|27.68|27.92 our|28.04|28.16 digital|28.36|28.56 showroom.|28.72|29.24 Tap|29.44|29.6 the|29.64|29.72 link|29.76|29.92 in|30|30.08 bio.|30.28|30.55
Salam|30.84|31.28 Automobile.|31.36|32.06 We|32.32|32.4 guide|32.56|32.8 you|32.88|33.04 from|33.16|33.28 A|33.36|33.6 to|33.64|33.74 Z.|33.84|34.2""",
"ar": """المعرض|.208|.56 الآن|.68|1.04 في|1.12|1.28 جيبك.|1.36|2.04 أهلاً|2.24|2.48 بكم|2.56|2.88 في|2.96|3 المعرض|3.04|3.44 الرقمي|3.48|4 من|4.08|4.16 سلام|4.32|4.64 أوتوموبيل.|4.72|5.44 موقعنا|5.933|6.08 الجديد،|6.12|6.72 حصل|6.88|7.2 على|7.32|7.44 تحديث|7.52|7.92 كبير!|8.08|8.72
أدِر|8.947|9.12 السيارة،|9.2|9.92 غيّر|10.08|10.4 اللون،|10.48|10.96 وشاهد|11.04|11.52 السعر.|11.6|12.2
محتار|12.4|12.72 بين|12.8|12.96 الفئات؟|13.08|13.84 اسحب|13.92|14.16 الخط،|14.24|14.8 وشاهد|14.92|15.24 الفرق.|15.28|16
كم|16.08|16.16 القسط|16.24|16.48 الشهري؟|16.56|17.28 عدّل|17.4|17.64 الدفعة|17.68|18.08 الأولى،|18.16|18.72 ويظهر|18.84|19.2 فوراً.|19.28|19.92
اكتب|19.96|20.24 راتبك،|20.32|20.96 وشاهد|21.08|21.52 ما|21.6|21.68 يناسب|21.76|22.16 ميزانيتك.|22.24|23.28
هل|23.36|23.52 أنت|23.6|23.76 مؤهل|23.88|24.24 للتمويل؟|24.36|25.2 املأ|25.32|25.493 النموذج|25.547|26.08 مجاناً،|26.16|26.8 وسنتواصل|26.92|27.6 معك.|27.68|28.24
تفضّل|28.377|28.72 بزيارة|28.8|29.28 معرضنا.|29.36|30.16 اضغط|30.24|30.48 على|30.56|30.72 الرابط|30.76|31.12 في|31.2|31.28 البايو.|31.32|32
سلام|32.08|32.4 أوتوموبيل.|32.48|33.36 نرشدك|33.44|34 من|34.08|34.24 الألف|34.36|34.8 إلى|34.96|35.12 الياء.|35.24|35.75"""}
IDS = ["intro", "pusing", "banding", "kira", "gaji", "semak", "cta", "outro"]
LEAD = 0.12; GAP = {"bm": [.32, .28, .28, .28, .28, .28, .24], "en": [.40, .34, .34, .34, .34, .38, .34], "ar": [.24, .22, .22, .22, .22, .22, .24]}
TOTAL = 38.8
def run(c): subprocess.run(c, shell=True, check=True)
def go(l):
    out = f"{R}/work/{l}"; os.makedirs(out, exist_ok=True)
    run(f'ffmpeg -nostdin -v error -y -i "{R}/audio-asal/voice-{l}.mp3" -ar {SR} -ac 1 "{out}/raw.wav"')
    v, _ = sf.read(f"{out}/raw.wav"); lines = [[(w.split("|")[0], float(w.split("|")[1]), float(w.split("|")[2])) for w in ln.split()] for ln in W[l].split("\n")]
    rms = uniform_filter1d(v ** 2, int(.02 * SR))
    cuts = [0]
    for a, b in zip(lines, lines[1:]):   # potong tepat pada titik paling senyap antara dua ayat
        i, j = int((a[-1][2] - .12) * SR), int((b[0][1] + .02) * SR); cuts.append(i + int(np.argmin(rms[i:j])))
    cuts.append(len(v)); parts = [np.zeros(int(LEAD * SR))]; scenes = []; pos = len(parts[0])
    for k, ln in enumerate(lines):
        off = (pos - cuts[k]) / SR; seg = v[cuts[k]:cuts[k + 1]].copy(); f = int(.006 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        scenes.append(dict(id=IDS[k], words=[[w, round(s + off, 3), round(e + off, 3)] for w, s, e in ln])); parts.append(seg); pos += len(seg)
        if k < len(lines) - 1: g = int(GAP[l][k] * SR); parts.append(np.zeros(g)); pos += g
    y = np.concatenate(parts); print(l, "suara tamat", round(scenes[-1]["words"][-1][2], 2), "panjang", round(len(y) / SR, 2)); n = int(TOTAL * SR); y = np.pad(y, (0, max(0, n - len(y))))[:n]
    sf.write(f"{out}/v.wav", y, SR); run(f'ffmpeg -nostdin -v error -y -i "{out}/v.wav" -af "highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,loudnorm=I=-15.5:TP=-1.5:LRA=9" -ar {SR} -ac 2 "{out}/voice.wav"')
    # sempadan babak: transisi berlaku tepat sebelum ayat baharu
    for k, s in enumerate(scenes): s["t0"] = 0 if k == 0 else round(s["words"][0][1] - .30, 3)
    for k, s in enumerate(scenes): s["t1"] = scenes[k + 1]["t0"] if k < 7 else TOTAL
    json.dump(dict(total=TOTAL, scenes=scenes), open(f"{out}/timing.json", "w"), indent=0, ensure_ascii=False)
    # muzik: buang 8 bar di tengah supaya nada penutup jatuh di hujung video
    m, sr = sf.read(f"{out}/../music.wav"); bar = 4 * 60 / 112.25; a = 0.05 + 60 / 112.25 * 44; cut = 8 * bar; x = int(.03 * SR)
    A = m[:int(a * SR) + x].copy(); B = m[int((a + cut) * SR):].copy(); r = np.linspace(0, 1, x)[:, None]; A[-x:] = A[-x:] * (1 - r) + B[:x] * r; mm = np.concatenate([A, B[x:]])[:n]
    mm = np.pad(mm, ((0, n - len(mm)), (0, 0))); fo = int(.5 * SR); mm[-fo:] *= np.linspace(1, 0, fo)[:, None]
    vv, _ = sf.read(f"{out}/voice.wav"); vv = vv.mean(1); hop = 480; act = (20 * np.log10(np.sqrt(uniform_filter1d(vv ** 2, 2400)[::hop]) + 1e-9) > -38).astype(float); act = (uniform_filter1d(act, 45) > .02).astype(float)
    g = np.zeros(len(act)); c = 0.
    for i, t in enumerate(act * -8.5): c += (t - c) * (.18 if t < c else .025); g[i] = c
    gain = 10 ** (np.repeat(g, hop)[:n] / 20); gain = np.pad(gain, (0, n - len(gain)), mode="edge"); sf.write(f"{out}/bgm.wav", mm * gain[:, None] * 10 ** (-7.5 / 20), SR)
    print({s["id"]: (s["t0"], s["t1"]) for s in scenes})
os.makedirs(f"{R}/work", exist_ok=True); run(f'ffmpeg -nostdin -v error -y -i "{R}/audio-asal/music.mp3" -ar {SR} -ac 2 "{R}/work/music.wav"')
for l in (sys.argv[1:] or ("bm", "en", "ar")): go(l)
