K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("PILIH IKUT BAJET KAU", "#SalamAutomobile")
BGM="bed_0.wav"
GOLD=["saga,","rm35,000.","rm673,","rm5,300.","rm4,000.","link","bio."]
RED=["rm9,500.","jimat."]
SCENES=[
 dict(type="hook", chip="SOALAN CUSTOMER", title="LOAN 5 ATAU|*9 TAHUN?*", visual=dict(img=K+"proton-saga.webp", kind="studio"), vy=720, vh=440),
 dict(type="compare", at=9, kicker="Loan Saga RM35,000", title="Mana *lagi jimat?*",
      a=dict(icon="calendar", label="LAMA", name="9 tahun", rows=[dict(v="RM413", s="bulanan", at=14), dict(v="!RM9,500!", s="jumlah faedah", at=19)]),
      b=dict(icon="calendar", label="PENDEK", name="5 tahun", rows=[dict(v="RM673", s="bulanan", at=27), dict(v="*RM5,300*", s="jumlah faedah", at=32)]), win=dict(side="b", at=33, text="LEBIH JIMAT"), h=630),
 dict(type="cta_bio", at=36, at_link=42, kicker="Kira ikut gaji kau", models="5 vs 9 tahun"),
]
OVERLAY=dict(follow=dict(at=11, text="Follow untuk tips loan lain", dur=2.6), flash=[19,35],
  chips=[dict(t="Kira sendiri: link kat bio", at=22, dur=2.4)],
  note=dict(t="Contoh: loan RM35,000, kadar 3% flat. Kadar & kelulusan sebenar ikut bank dan profil.", **{"from":9,"to":36}))
COVER=dict(title="Loan Kereta", pill="5 atau 9 Tahun?", sub="Beza Faedah RM4,000+", objs=[dict(img=K+"proton-saga.webp", x=90, y=800, w=900, h=540)])
