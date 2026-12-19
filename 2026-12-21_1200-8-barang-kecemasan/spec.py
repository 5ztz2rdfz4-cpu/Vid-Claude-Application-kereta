I="/tmp/claude-0/s/941817687152"
K="/home/user/Vid-Claude-Application-kereta/_kit/"
OUTRO=("SELAMAT BALIK KAMPUNG", "#SalamAutomobile")
BGM="bed_1.wav"
GOLD=["lapan","amaran","suluh","jumper","pam","ganti","first","aid","powerbank","kit","screenshot","semak"]
RED=["rosak","pemadam","api"]
SCENES=[
 dict(type="hook", chip="TIPS BALIK KAMPUNG", title="ROSAK TENGAH|*JALAN?*", visual=dict(img=I+"/img2/wn0.jpg", pos="50% 45%"), vy=700, vh=470,
      badges=[dict(text="NO. 8 RAMAI TAK ADA!", at=8, x=380, y=640)]),
 dict(type="steps", at=13, kicker="Kit kecemasan dalam kereta", title="*8 barang* wajib ada", items=[
   dict(at=13, label="Letak 30m belakang kereta", text="Segi tiga *amaran*", visual=dict(icon="triangle")),
   dict(at=17, label="Malam & bawah bonet", text="Lampu *suluh*", visual=dict(img=I+"/img2/torch3.jpg", pos="50% 50%")),
   dict(at=20, label="Bateri kong", text="Kabel *jumper*", visual=dict(img=I+"/img2/jumper0.jpg", pos="50% 50%")),
   dict(at=23, label="Plug pemetik api", text="*Pam* tayar", visual=dict(img=I+"/img2/inflator0.jpg", pos="80% 80%")),
   dict(at=26, label="Atau kit tampal", text="Tayar *ganti*", visual=dict(img=I+"/img2/inflator0.jpg", pos="35% 25%")),
   dict(at=32, label="Luka kecil, pening", text="Peti *first aid*", visual=dict(img=I+"/img2/firstaid0.jpg", pos="30% 50%")),
   dict(at=36, label="Telefon jangan mati", text="*Powerbank*", visual=dict(icon="bolt")),
   dict(at=38, label="Ramai tak ada!", text="!Pemadam api! kecil", visual=dict(img=I+"/img2/extinguisher0.jpg", pos="50% 50%")),
 ]),
 dict(type="cta_komen", at=44, at_kw=50, kicker="Semak semua elok dulu", keyword="KIT", perk="Senarai 8 barang dalam|1 gambar. Terus screenshot.", small="Nak tukar kereta baru? Link kat bio"),
]
OVERLAY=dict(follow=dict(at=26, text="Follow untuk tips kereta setiap hari", dur=2.6), flash=[40])
COVER=dict(title="8 Barang Ni", pill="Selamatkan Kau!", sub="Rosak Tengah Jalan?", objs=[dict(img=K+"cars/perodua-myvi.webp", x=10, y=830, w=780, h=420), dict(img=K+"objs/extinguisher.png", x=770, y=640, w=260, h=690)])
