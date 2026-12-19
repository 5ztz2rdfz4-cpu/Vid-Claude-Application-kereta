K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("SERVIS IKUT JADUAL", "#SalamAutomobile")
BGM="bed_1.wav"
GOLD=["proton","saga,","x50","x70,","perodua,","5","150,000 km.","tanpa","had","link","bio."]
RED=["jadual","rekod"]
SCENES=[
 dict(type="hook", chip="BELI KERETA BARU", title="WARANTI SIAPA|*LAGI PANJANG?*", visuals=[dict(img=K+"proton-saga.webp", kind="studio"), dict(img=K+"perodua-myvi.webp", kind="studio")], vy=700, vh=440),
 dict(type="compare", at=7, kicker="Waranti kereta baru", title="Proton *vs* Perodua",
      a=dict(img=K+"proton-saga.webp", label="PROTON", name="Saga / X50 / X70", nsize=40, rows=[dict(v="5 tahun", s="Saga: atau 150,000 km", at=9), dict(v="5 tahun", s="X50/X70: tanpa had km", at=16)]),
      b=dict(img=K+"perodua-myvi.webp", label="PERODUA", name="Semua model", rows=[dict(v="3 tahun", s="asas: atau 100,000 km", at=24), dict(v="5 tahun", s="komponen utama, 150,000 km", at=30)]), h=700),
 dict(type="list", at=32, kicker="Syarat jaga waranti", title="Jangan *terlepas!*", y0=640, rh=230, items=[
   dict(n="", icon="calendar", label="Servis ikut jadual", text="di *pusat servis sah*", at=35),
   dict(n="", icon="doc", label="Simpan rekod servis", text="buku servis & *resit*", at=45)]),
 dict(type="cta_bio", at=48, at_link=51, kicker="Pilih ikut keperluan", models="Proton / Perodua"),
]
OVERLAY=dict(follow=dict(at=3, text="Follow untuk perbandingan lain", dur=2.4), flash=[12,27],
  chips=[dict(t="Semakan percuma: link kat bio", at=40, dur=2.4)],
  note=dict(t="Mana dulu tiba. Ikut laman rasmi Proton & Perodua (semakan 19 Dis 2026). Terma penuh dalam buku waranti.", **{"from":7,"to":32}))
COVER=dict(title="Waranti Siapa", pill="Lagi Panjang?", sub="Proton vs Perodua", objs=[dict(img=K+"proton-saga.webp", x=-30, y=800, w=640, h=400), dict(img=K+"perodua-myvi.webp", x=470, y=780, w=640, h=420)])
