K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("KIRA DULU, BARU PILIH", "#SalamAutomobile")
BGM="bed_0.wav"
GOLD=["deposit","deposit,","saga","rm38,990","10%","rm413","percuma","link","bio","simpanan"]
RED=["rm459","rm1,000","naik"]
SCENES=[
 dict(type="hook", chip="SOALAN LOAN", title="DEPOSIT|ATAU *FULL LOAN?*", visual=dict(img=K+"proton-saga.webp", kind="studio"), vy=680, vh=470,
      badges=[dict(text="SAGA RM38,990", at=6, x=560, y=640)]),
 dict(type="compare", at=7, kicker="Contoh Saga 1.5 Standard", title="Mana *lebih jimat?*",
      a=dict(icon="money", label="Deposit 10%", name="RM3,900", rows=[dict(v="RM413", s="sebulan (anggaran)", at=11)]),
      b=dict(icon="bank", label="Full loan", name="RM0 deposit", rows=[dict(v="RM459", s="sebulan (anggaran)", at=17, cls="r-text"), dict(v="+RM1,000", s="faedah lebih", at=18, cls="r-text", size=54)]),
      win=dict(side="a", at=20, text="JIMAT!"), h=700),
 dict(type="list", at=22, kicker="Pilih ikut keadaan kau", title="Pilih *yang mana?*", y0=540, rh=170, items=[
   dict(n="", icon="money", label="Ada simpanan", text="Letak *deposit*", at=22),
   dict(n="", icon="shield", label="Simpanan untuk kecemasan", text="*Bincang* dulu", at=26)]),
 dict(type="cta_bio", at=30, at_link=35, kicker="Nak kira ikut gaji kau?", models="Saga / Bezza / Axia"),
]
OVERLAY=dict(follow=dict(at=8, text="Follow untuk kiraan loan lain", dur=2.6), flash=[12],
  chips=[dict(t="Kira sendiri: link kat bio", at=18, dur=2.6)],
  note=dict(t="Anggaran: Saga 1.5 Standard RM38,990 (OTR tanpa insurans), 9 tahun, kadar contoh 3% setahun. Kadar sebenar ikut bank & profil.", **{"from":7,"to":30}))
COVER=dict(title="Deposit Atau", pill="Full Loan?", sub="Contoh Saga: Beza Bulanan", objs=[dict(img=K+"proton-saga.webp", x=50, y=760, w=990, h=530)])
