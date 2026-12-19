K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("PILIHAN EV NASIONAL", "#SalamAutomobile")
BGM="bed_2.wav"
GOLD=["37,535","proton e.mas","nombor","satu,","separuh","e.mas 5.","e.mas 7.","e.mas 7 phev.","link","bio."]
RED=[]
SCENES=[
 dict(type="hook", chip="BERITA EV 2026", title="*37,535* UNIT|DAH DIDAFTAR", visual=dict(img=K+"proton-emas5.webp", kind="studio"), vy=720, vh=440),
 dict(type="big", at=9, kicker="Jenama EV Malaysia", title="NOMBOR|*SATU*", y0=560, vh=400, visual=dict(img=K+"proton-emas7.webp", kind="studio"),
      lines=[dict(t="Hampir *separuh* pasaran EV", at=15, size=58)]),
 dict(type="list", at=19, kicker="Barisan e.MAS", title="Pilih *yang mana?*", y0=500, rh=215, items=[
   dict(n="", icon="bolt", label="Paling laku", text="*e.MAS 5*", img=K+"proton-emas5.webp", at=21),
   dict(n="", icon="car", label="Nak SUV", text="*e.MAS 7*", img=K+"proton-emas7.webp", at=25),
   dict(n="", icon="drop", label="Separa elektrik", text="*e.MAS 7 PHEV*", img=K+"proton-emas7-phev.webp", at=31)]),
 dict(type="cta_bio", at=32, at_link=38, kicker="Nak tahu bulanan ikut gaji?", models="e.MAS 5 / e.MAS 7"),
]
OVERLAY=dict(follow=dict(at=3, text="Follow untuk berita kereta", dur=2.4), flash=[0,14],
  note=dict(t="Pendaftaran domestik Jan–Nov 2026 & ~48% pasaran EV, angka PRO-NET (dilaporkan 15 Dis 2026).", **{"from":0,"to":19}))
COVER=dict(title="37,535 Unit!", pill="EV No. 1 Malaysia", sub="Proton e.MAS Tahun Ni", objs=[dict(img=K+"proton-emas7.webp", x=420, y=760, w=680, h=420), dict(img=K+"proton-emas5.webp", x=-20, y=860, w=760, h=470)])
