K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("PILIH IKUT JALAN KAU", "#SalamAutomobile")
BGM="bed_2.wav"
GOLD=["alza","alza,","alza.","aruz","aruz?","aruz,","aruz.","mpv","suv","lapang","tinggi","rm62,500","rm68,900","link","bio","percuma"]
RED=[]
SCENES=[
 dict(type="hook", chip="FAMILY 7 ORANG", title="ALZA ATAU|*ARUZ?*", visuals=[dict(img=K+"perodua-alza.webp", kind="studio"), dict(img=K+"perodua-aruz.webp", kind="studio")], vy=700, vh=440),
 dict(type="compare", at=8, kicker="MPV lawan SUV", title="Beza *utama*",
      a=dict(img=K+"perodua-alza.webp", label="MPV", name="Alza", rows=[dict(v="Kabin lapang", s="lantai rendah, senang masuk", at=10, size=46), dict(v="RM62,500", s="harga bermula", at=18)]),
      b=dict(img=K+"perodua-aruz.webp", label="SUV", name="Aruz", rows=[dict(v="Badan tinggi", s="jalan kampung tak rata", at=23, size=46), dict(v="RM68,900", s="harga bermula", at=32)]), h=630),
 dict(type="list", at=35, kicker="Pilih ikut jalan kau", title="Siapa *sesuai?*", y0=560, rh=200, items=[
   dict(n="", icon="car", label="Bandar & lebuh raya", text="*Alza*", img=K+"perodua-alza.webp", at=35),
   dict(n="", icon="car", label="Kampung jauh ke dalam", text="*Aruz*", img=K+"perodua-aruz.webp", at=43)]),
 dict(type="cta_bio", at=48, at_link=55, kicker="Nak tahu bulanan dua-dua?", models="Alza / Aruz"),
]
OVERLAY=dict(follow=dict(at=13, text="Follow untuk perbandingan lain", dur=2.6), flash=[20,34],
  chips=[dict(t="Kira dua-dua: link kat bio", at=26, dur=2.6)],
  note=dict(t="Harga bermula ikut laman rasmi Perodua (semakan 19 Dis 2026). Tertakluk perubahan.", **{"from":18,"to":35}))
COVER=dict(title="Family 7 Orang", pill="Alza atau Aruz?", sub="MPV vs SUV: Pilih Ikut Jalan", objs=[dict(img=K+"perodua-alza.webp", x=-30, y=800, w=640, h=400), dict(img=K+"perodua-aruz.webp", x=470, y=780, w=640, h=420)])
