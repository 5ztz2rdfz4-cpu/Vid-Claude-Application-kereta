# Bam Bil Jual Proton

Laman dan alat untuk akaun TikTok Bam Bil Jual Proton. Berasingan sepenuhnya daripada laman Salam Automobile: tema, Google Sheet dan Apps Script sendiri.

| Folder | Isi |
|---|---|
| `website/` | Laman utama. Isi folder ini dimuat naik ke repo `Bambil-Proton/bambil-proton.github.io`, alamat https://bambil-proton.github.io/ |
| `kalkulator-live/` | Pentas kalkulator loan untuk TikTok Live. Dimuat naik ke folder `live/` dalam repo yang sama, alamat https://bambil-proton.github.io/live/ |
| `apps-script/` | Kod yang simpan borang ke Google Sheet dan hantar emel |

## Hidupkan borang ke Sheet dan emel

1. Buka Google Sheet "BAM BIL JUAL PROTON – DATABASE", tekan Extensions, kemudian Apps Script.
2. Padam kod sedia ada, tampal isi `apps-script/Code.gs`, tekan Save.
3. Pilih fungsi `setup`, tekan Run dan beri kebenaran. Satu emel ujian akan sampai.
4. Tekan Deploy, New deployment, Web app. Execute as: Me. Who has access: Anyone.
5. Salin pautan `/exec` ke `api` dalam `website/assets/js/tetapan.js`.

Sudah dipasang dan diuji pada 24 Dis 2026: lead masuk ke Sheet, tab Live dan emel. Jika `api` kosong atau talian gagal, borang membuka WhatsApp dengan butiran yang sudah diisi.

Jika `Code.gs` diubah: tampal semula, kemudian Deploy, Manage deployments, Edit, New version. Pautan `/exec` kekal sama.

## Tukar harga

Ubah tab "Harga Kereta" dalam Google Sheet yang sama. Laman mengambil harga baharu setiap kali dibuka.
