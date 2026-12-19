K="/home/user/Vid-Claude-Application-kereta/_kit/cars/"
OUTRO=("SEMAK DULU SEBELUM APPLY", "#SalamAutomobile")
BGM="bed_0.wav"
GOLD=["ccris","ccris.","ctos","ctos.","12","dua-dua.","link","bio."]
RED=["mahkamah."]
SCENES=[
 dict(type="hook", chip="LOAN KERETA", title="CCRIS ATAU|*CTOS?*", visuals=[dict(icon="bank"), dict(icon="doc")], vy=700, vh=420),
 dict(type="compare", at=5, kicker="Ramai keliru", title="Apa *beza?*",
      a=dict(icon="bank", label="BANK NEGARA", name="CCRIS", rows=[dict(v="Rekod pinjaman", s="& bayaran 12 bulan terakhir", at=10, size=46), dict(v="Bukan blacklist", s="laporan fakta je", at=17, size=46)]),
      b=dict(icon="doc", label="SWASTA", name="CTOS", rows=[dict(v="Agensi kredit", s="laporan kredit swasta", at=20, size=46), dict(v="!Info lebih!", s="cth: kes mahkamah", at=26, size=46)]), h=630),
 dict(type="list", at=31, kicker="Bank boleh tengok dua-dua", title="*Tip* sebelum apply", y0=600, rh=230, items=[
   dict(n="", icon="search", label="Semak laporan kau", text="*dulu*, sebelum apply", at=36),
   dict(n="", icon="calendar", label="Bayar ansuran", text="*ikut masa*", at=43)]),
 dict(type="cta_bio", at=47, at_link=52, kicker="Nak tahu layak atau tak?", models="Mana-mana model"),
]
OVERLAY=dict(follow=dict(at=11, text="Follow untuk tips loan lain", dur=2.6), flash=[17,30],
  note=dict(t="CCRIS: sistem Bank Negara, laporan fakta, bukan senarai hitam. CTOS: agensi pelaporan kredit berdaftar (Akta Agensi Pelaporan Kredit 2010).", **{"from":5,"to":31}))
COVER=dict(title="Loan Reject?", pill="CCRIS atau CTOS?", sub="Ni Beza Dia", objs=[dict(img=K+"perodua-myvi.webp", x=90, y=800, w=900, h=540)])
