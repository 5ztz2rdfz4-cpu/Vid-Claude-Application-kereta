/**
 * BAM BIL JUAL PROTON: penghubung website dengan Google Sheet "BAM BIL JUAL PROTON – DATABASE"
 *
 *  1. Borang website masuk ke tab "Leads Website" dan tab "Live"
 *  2. Setiap lead baru dihantar sebagai emel ke akaun Google yang deploy skrip ini
 *  3. Website baca harga dari tab "Harga Kereta", jadi ubah harga di Sheet, website ikut
 *
 * Skrip ini milik Bam Bil sahaja. Ia tidak berkongsi Sheet, URL atau kod dengan website lain.
 *
 * CARA PASANG (sekali sahaja)
 *  a. Buka Google Sheet Bam Bil > Extensions > Apps Script
 *  b. Padam kod asal, tampal semua kod ini, tekan Save
 *  c. Pilih fungsi "setup" > Run > benarkan akses. Satu emel ujian akan sampai.
 *  d. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Tekan Deploy.
 *  e. Salin URL yang berakhir /exec, masukkan ke assets/js/tetapan.js (ruang "api")
 */

const SPREADSHEET_ID = '1blwSUoWqqsl1GhLZY7-XiPYGpHRCXbcLaxlEA7GEY9c';
const HANTAR_EMEL = true;             // true = emel setiap kali ada lead baru
const MASUK_TAB_LIVE = true;          // true = lead baru juga masuk tab "Live"
const HAD_LEAD_SEJAM = 40;            // elak spam memenuhkan Sheet dan emel

const TAB_LEADS = 'Leads Website', TAB_LIVE = 'Live', TAB_HARGA = 'Harga Kereta';
const TAJUK_LEADS = ['Tarikh Masuk', 'Nama', 'No. Telefon', 'Lokasi', 'Model Kereta', 'Jenis Pekerjaan',
  'Pendapatan Bersih (RM)', 'Kiraan Loan (dari website)', 'Status', 'Tarikh Follow-up', 'Nota', 'WhatsApp', 'ID'];

function doGet(e) {
  const a = (e && e.parameter && e.parameter.action) || 'ping';
  try {
    if (a === 'harga') return keluar({ ok: true, harga: bacaHarga() });
    if (a === 'ping') return keluar({ ok: true, nama: 'Bam Bil Jual Proton', masa: new Date().toISOString() });
    return keluar({ ok: false, error: 'Tindakan tidak dikenali' });
  } catch (err) { return keluar({ ok: false, error: String(err && err.message || err) }); }
}

function doPost(e) {
  let b;
  try { b = JSON.parse((e && e.postData && e.postData.contents) || '{}'); } catch (err) { return keluar({ ok: false, error: 'Data tidak sah' }); }
  try {
    if (b && b.action === 'lead') return keluar(simpanLead(b));
    return keluar({ ok: false, error: 'Tindakan tidak dikenali' });
  } catch (err) { return keluar({ ok: false, error: String(err && err.message || err) }); }
}

function keluar(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function buku() { return SpreadsheetApp.openById(SPREADSHEET_ID); }

/** Buang aksara kawalan dan halang teks daripada dibaca sebagai formula. */
function bersih(v, had) {
  const s = String(v == null ? '' : v).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, had || 200);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function tabLeads() {
  const s = buku();
  let t = s.getSheetByName(TAB_LEADS);
  if (!t) {
    t = s.insertSheet(TAB_LEADS, 0);
    t.getRange(1, 1, 1, TAJUK_LEADS.length).setValues([TAJUK_LEADS]).setFontWeight('bold').setBackground('#0c0c0d').setFontColor('#f6b81e');
    t.setFrozenRows(1);
  }
  return t;
}

/** Tulis satu baris di bawah baris terakhir. Lajur telefon dijadikan teks dahulu supaya 0 di depan kekal. */
function tulisBaris(tab, baris, lajurTelefon) {
  const r = tab.getLastRow() + 1;
  if (r > tab.getMaxRows()) tab.insertRowsAfter(tab.getMaxRows(), 200);
  tab.getRange(r, lajurTelefon).setNumberFormat('@');
  tab.getRange(r, 1, 1, baris.length).setValues([baris]);
}

function simpanLead(b) {
  if (b.website) return { ok: true };                                   // ruang perangkap bot
  const nama = bersih(b.nama, 80), telefon = String(b.phone || '').replace(/[^\d+]/g, '').slice(0, 16);
  if (nama.length < 2 || !/^(\+?60|0)1\d{8,9}$/.test(telefon)) return { ok: false, error: 'Nama atau nombor telefon tidak sah' };
  const gaji = Number(b.gaji), lokasi = bersih(b.lokasi, 80), model = bersih(b.model, 80), kerja = bersih(b.kerja, 30), kiraan = bersih(b.calc, 600);
  const wa = 'https://wa.me/' + telefon.replace(/^\+/, '').replace(/^0/, '60'), now = new Date();

  const kunci = LockService.getScriptLock();
  kunci.waitLock(20000);
  try {
    const ingat = CacheService.getScriptCache();
    if (ingat.get('lead_' + telefon)) return { ok: true, berulang: true }; // orang sama tekan dua kali dalam 2 minit
    const jam = 'jam_' + Math.floor(now.getTime() / 3600000), kira = Number(ingat.get(jam) || 0);
    if (kira >= HAD_LEAD_SEJAM) return { ok: false, error: 'Borang sibuk. Sila WhatsApp kami terus.' };

    const g = gaji > 0 && gaji < 1000000 ? gaji : '';
    tulisBaris(tabLeads(), [now, nama, telefon, lokasi, model, kerja, g, kiraan, 'Lead baru', '', '', wa, Utilities.getUuid().slice(0, 8)], 3);
    ingat.put(jam, String(kira + 1), 3700);
    ingat.put('lead_' + telefon, '1', 120);

    const live = MASUK_TAB_LIVE && buku().getSheetByName(TAB_LIVE);
    if (live) tulisBaris(live, [now, nama, telefon, model, 'Website', 'Lead baru', '', 'Belum', 'Belum', now,
      'Lokasi: ' + lokasi + ' | Kerja: ' + kerja + ' | Gaji bersih: RM' + (g || '-') + (kiraan ? ' | ' + kiraan : '')], 3);
  } finally { kunci.releaseLock(); }

  // Lead sudah selamat dalam Sheet. Jika emel gagal, pelanggan tetap nampak borang berjaya.
  if (HANTAR_EMEL) try {
    const ke = Session.getEffectiveUser().getEmail();
    if (ke) MailApp.sendEmail({ to: ke, name: 'Bam Bil Jual Proton', subject: 'Lead baru Bam Bil: ' + nama + ' (' + model + ')',
      body: ['Lead baru dari website Bam Bil Jual Proton', '', 'Nama: ' + nama, 'Telefon: ' + telefon, 'Lokasi: ' + lokasi, 'Model: ' + model,
        'Pekerjaan: ' + kerja, 'Pendapatan bersih: RM' + (gaji > 0 ? gaji : '-'), 'Kiraan: ' + (kiraan || '-'), '', 'WhatsApp pelanggan: ' + wa, 'Buka database: ' + buku().getUrl()].join('\n') });
  } catch (err) { console.error('Emel gagal: ' + err); }
  return { ok: true };
}

/** Senarai harga ikut susunan tab "Harga Kereta": {id: {kadar, harga: [[harga, insurans], ...]}} */
function bacaHarga() {
  const t = buku().getSheetByName(TAB_HARGA), o = {};
  if (!t || t.getLastRow() < 2) return o;
  t.getRange(2, 1, t.getLastRow() - 1, 6).getValues().forEach(function (r) {
    const id = String(r[0]).trim();
    if (!id) return;
    const m = o[id] || (o[id] = { kadar: Number(r[5]), harga: [] });
    m.harga.push([Number(r[3]), Number(r[4])]);
  });
  return o;
}

/** Jalankan sekali dari editor: minta kebenaran, semak tab, kemudian hantar satu emel ujian. */
function setup() {
  tabLeads();
  const ke = Session.getEffectiveUser().getEmail();
  MailApp.sendEmail({ to: ke, name: 'Bam Bil Jual Proton', subject: 'Database Bam Bil sudah bersambung', body: 'Emel lead baru dari website Bam Bil akan sampai di sini.\n\nDatabase: ' + buku().getUrl() });
  Logger.log('Siap. Emel ujian dihantar ke ' + ke);
}
