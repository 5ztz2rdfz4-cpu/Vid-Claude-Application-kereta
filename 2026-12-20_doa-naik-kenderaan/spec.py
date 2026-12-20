# Video awareness: jangan lupa doa naik kenderaan (Az-Zukhruf 13-14). Suara: "Nabil Ahnaf" (BM) + "Nabil Ahnaf (Arab Saudi)" (doa).
OUTRO=("JANGAN LUPA BACA DOA", "#SalamAutomobile")
OUTRO_D=3.35          # closing animation is done by 3.35 s; keeps the video under 35 s
CTA_TAIL=0.15
BGM="bed_0.wav"
NOCAP=[(9, 21), (43, 50)]       # Arabic is shown big on screen, no caption strip under it
GOLD=["doa","kenderaan.","dipermudahkan,","diberkati.","memudahkan","kembali.","salam","automobile.","bio.","link"]
RED=["lupa,"]
SCENES=[
 dict(type="hook", chip="PERINGATAN", title="MASUK KERETA,|TERUS *JALAN?*", size=100, ty=640,
      badges=[dict(text="JANGAN LUPA!", at=4, kind="stamp", center=True, y=960),
              dict(text="DOA NAIK KENDERAAN", at=6, center=True, rot=0, y=1100)]),
 dict(type="doa", at=9, w0=9, chip="DOA NAIK KENDERAAN", src="SURAH AZ-ZUKHRUF : 13–14", hy=330, cy=580, lines=[
   dict(ar="سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا", rm="Subhanallazi sakhkhara lana haza", first=0),
   dict(ar="وَمَا كُنَّا لَهُ مُقْرِنِينَ", rm="Wa ma kunna lahu muqrinin", first=5),
   dict(ar="وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ", rm="Wa inna ila rabbina lamunqalibun", first=9),
 ]),
 dict(type="meaning", at=22, kicker="Maksudnya", title="MAKSUD *DOA* NI", y0=480, items=[
   dict(at=22, ar="سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَٰذَا", ms="Maha Suci Allah, yang *memudahkan* kenderaan ini untuk kami"),
   dict(at=31, ar="وَمَا كُنَّا لَهُ مُقْرِنِينَ", ms="Padahal kami *tak mampu* menguasainya"),
   dict(at=36, ar="وَإِنَّا إِلَىٰ رَبِّنَا لَمُنْقَلِبُونَ", ms="Dan kepada Tuhan kami, kami akan *kembali*"),
 ]),
 dict(type="bless", at=43, kicker="Semoga", img="/home/user/Vid-Claude-Application-kereta/2026-12-20_doa-naik-kenderaan/src_img/tadah-tangan.png", sparkle_at=50, lines=[
   dict(at=44, t="PERJALANAN KITA", size=70),
   dict(at=46, t="DIPERMUDAHKAN", size=96, cls="g-text", gap=26),
   dict(at=47, t="& KENDERAAN KITA", size=70),
   dict(at=50, t="DIBERKATI", size=116, cls="g-text"),
 ]),
 dict(type="cta_bio", at=51, at_link=58, kicker="Nak beli kereta?", form="Beli kereta idaman", models="Perodua / Proton",
      perks=[("SEMAK", "PERCUMA"), ("MASA", "1 MINIT"), ("URUSAN", "A SAMPAI Z")]),
]
OVERLAY=dict()
COVER=dict(title="Masuk Kereta?", pill="Jangan Lupa Doa Ni!", sub="Doa Naik Kenderaan", objs=[dict(img="/home/user/Vid-Claude-Application-kereta/2026-12-20_doa-naik-kenderaan/src_img/tadah-tangan.png", x=104, y=640, w=880, h=1400, style="filter:contrast(1.04) saturate(1.05) brightness(1.04)")])
BGM_MUTE=[(9, 21)]    # no music or SFX while the doa (Quran verses) is recited
