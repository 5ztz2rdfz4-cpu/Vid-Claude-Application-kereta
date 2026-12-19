K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("SIRI GAJI RM2,000: PART 1/4", "#SalamAutomobile")
BGM="bed_2.wav"
GOLD=["rm2,000,","saga","bezza?","bezza,","bezza.","saga.","rm493.","rm512.","rm15","link","bio."]
RED=["tinggi.","rm662.","rm647."]
SCENES=[
 dict(type="hook", chip="SIRI GAJI RM2,000", title="SAGA ATAU|*BEZZA?*", visuals=[dict(img=K+"proton-saga.webp", kind="studio"), dict(img=K+"perodua-bezza.webp", kind="studio")], vy=700, vh=440),
 dict(type="table", at=5, kicker="Gaji bersih RM2,000", title="Kos *sebenar* sebulan", y0=490, rh=60,
      a=dict(img=K+"proton-saga.webp", name="Saga 1.5"), b=dict(img=K+"perodua-bezza.webp", name="Bezza 1.3"),
      rows=[dict(l="Deposit 10%", a="RM4,654", b="RM4,733", at=5),
            dict(l="Loan bank/bln", a="RM493", b="RM512", at=9),
            dict(l="Insurans & roadtax/thn", a="RM1,637", b="RM1,221", at=13),
            dict(l="Servis 1 tahun", a="RM395", b="RM402", at=20),
            dict(l="Simpanan/bln", a="RM169", b="RM135", at=21),
            dict(l="JUMLAH/BLN", a="RM662", b="RM647", at=24, hl="red"),
            dict(l="BAKI GAJI", a="RM1,338", b="RM1,353", at=28, hl="gold")]),
 dict(type="big", at=31, kicker="Beza RM15 je, jadi", title="Pilih ikut *keperluan*", y0=560,
      lines=[dict(t="Enjin besar: *Saga*", at=31, size=76), dict(t="Paling jimat: *Bezza*", at=35, size=76)]),
 dict(type="cta_bio", at=39, at_link=43, kicker="Kira ikut gaji kau", models="Saga / Bezza"),
]
OVERLAY=dict(part="PART 1/4", follow=dict(at=12, text="Follow, ada Part seterusnya", dur=2.6), flash=[25,29],
  chips=[dict(t="Kira gaji kau: link kat bio", at=19, dur=2.4)],
  note=dict(t="Saga 1.5 Executive vs Bezza 1.3 X Premium. Anggaran kalkulator Salam: deposit 10%, 9 tahun, kadar 3.00% (Proton) / 3.30% (Perodua), insurans tahun 1 tanpa NCD, roadtax Semenanjung. Ikut bank & profil.", **{"from":5,"to":31}))
COVER=dict(title="Gaji RM2,000", pill="Saga atau Bezza?", sub="Beza RM15 Je Sebulan", objs=[dict(img=K+"proton-saga.webp", x=380, y=760, w=700, h=420), dict(img=K+"perodua-bezza.webp", x=-20, y=860, w=760, h=470)])
