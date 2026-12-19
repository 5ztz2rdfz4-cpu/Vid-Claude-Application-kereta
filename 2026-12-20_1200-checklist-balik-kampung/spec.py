I="/tmp/claude-0/s/941817687152"
OUTRO=("SELAMAT BALIK KAMPUNG", "#SalamAutomobile")
BGM="bed_0.wav"
GOLD=["enam","tayar","minyak","hitam","radiator","wiper","lampu","brek","touch","go","checklist","follow","dokumen"]
RED=["lupa"]
SCENES=[
 dict(type="hook", chip="TIPS BALIK KAMPUNG", title="SEMAK *6 BENDA*|NI DULU!", visual=dict(img=I+"/img1/traffic0.jpg", pos="50% 60%"), vy=700, vh=470,
      badges=[dict(text="NO. 6 RAMAI LUPA!", at=12, x=520, y=650)]),
 dict(type="steps", at=15, kicker="Checklist balik kampung", title="Semak *sebelum* jalan", items=[
   dict(at=15, label="Angin & bunga", text="Tayar", visual=dict(img=I+"/img2/tyre0.jpg", icon="tyre")),
   dict(at=22, label="Paras & bila last tukar", text="Minyak *hitam*", visual=dict(img=I+"/img1/oil2.jpg", pos="50% 40%")),
   dict(at=31, label="Radiator & wiper", text="Air *radiator*", visual=dict(img=I+"/img2/coolant0.jpg", icon="drop")),
   dict(at=47, label="Depan & belakang", text="Semua *lampu*", visual=dict(img=I+"/img2/lamp0.jpg")),
   dict(at=51, label="Tak bunyi pelik", text="Brek", visual=dict(img=I+"/img1/brake2.jpg")),
   dict(at=58, label="Ramai lupa!", text="*Touch 'n Go* & dokumen", visual=dict(icon="doc")),
 ]),
 dict(type="cta_komen", at=68, at_kw=69, kicker="Nak senarai penuh?", keyword="CHECKLIST", perk="Senarai penuh dalam|1 gambar. Terus screenshot.", small="Nak tukar kereta baru? Link kat bio"),
]
OVERLAY=dict(follow=dict(at=37, text="Follow untuk tips kereta setiap hari"), flash=[25])
COVER=dict(title="Balik Kampung?", pill="Semak 6 Benda Ni!", sub="No. 6 Ramai Lupa", objs=[dict(img="/home/user/Vid-Claude-Application-kereta/_kit/cars/perodua-axia.webp", x=60, y=745, w=970, h=470)])
