I="/tmp/claude-0/s/941817687152/img1"
OUTRO=("BREK SELAMAT, HATI TENANG", "#SalamAutomobile")
BGM="bed_0.wav"
GOLD=["normal","hujan","basuh","baru.","checklist","brek."]
RED=["tukar","berterusan","bergetar,","besi","bergesel.","habis.","berhenti."]
SCENES=[
 dict(type="hook", chip="EDU KERETA", title="BREK BUNYI|*CIT CIT?*", visual=dict(img=I+"/brake4.jpg", pos="50% 50%"), vy=700, vh=470,
      badges=[dict(text="BAHAYA KE?", at=5, x=560, y=650)]),
 dict(type="list", at=8, kicker="Tak semestinya bahaya", title="~Normal~ kalau...", y0=560, rh=190, items=[
   dict(n="", icon="drop", label="Lepas hujan", text="Atau lepas *basuh kereta*", at=10, color="#3fbf7f"),
   dict(n="", icon="car", label="Lama tak guna", text="Kereta *parking lama*", at=15, color="#3fbf7f"),
   dict(n="", icon="check", label="Baru tukar", text="Pad brek *baru*", at=20, color="#3fbf7f")]),
 dict(type="list", at=23, kicker="Jangan tunggu lama", title="!Kena tukar! kalau...", y0=560, rh=190, items=[
   dict(n="", icon="warn", label="Setiap kali tekan", text="Bunyi !berterusan!", at=27, color="#e0484f"),
   dict(n="", icon="bolt", label="Rasa kat kaki", text="Pedal !bergetar!", at=32, color="#e0484f"),
   dict(n="", icon="wrench", label="Tanda pad dah habis", text="Bunyi !besi bergesel!", at=35, color="#e0484f")]),
 dict(type="big", at=42, kicker="Ingat", title="JANGAN TUNGGU|SAMPAI !TAK BOLEH|BERHENTI!", y0=600, vh=420, visual=dict(img=I+"/brake1.jpg", pos="50% 50%")),
 dict(type="cta_komen", at=48, at_kw=48, kicker="Nak semak sendiri?", keyword="BREK", perk="Checklist semak brek|sendiri kat rumah.", small="Kereta dah banyak masalah? Link kat bio"),
]
OVERLAY=dict(follow=dict(at=15, text="Follow untuk tips kereta setiap hari", dur=2.6), flash=[25],
  chips=[dict(t="Tanda pad brek dah habis!", at=38, dur=2.0)])
COVER=dict(title="Brek Cit Cit", pill="Bahaya Ke?", sub="Bila Normal, Bila Kena Tukar", objs=[dict(img="/home/user/Vid-Claude-Application-kereta/_kit/objs/brake_disc.png", x=150, y=740, w=780, h=640)])
