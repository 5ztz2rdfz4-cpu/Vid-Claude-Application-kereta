/* Rakam skrin sebenar laman web, bingkai demi bingkai (masa dikawal), untuk BM dan EN.
   guna: node capture.cjs <bm|en|ar> <babak,babak> <folder repo laman> [semak]
   Permintaan ke Google Sheet dipintas: tiada lead sebenar dihantar. */
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , lang, only, SITE, fast] = process.argv; const ROOT = path.dirname(__dirname), OUT = `${ROOT}/work/${lang}`; const FPS = 30, W = 412, H = 892, en = lang === 'en', ix = (e, m, a) => lang === 'ar' ? a : en ? e : m;
const T = JSON.parse(fs.readFileSync(`${OUT}/timing.json`)); const S = Object.fromEntries(T.scenes.map(s => [s.id, s]));
const at = (id, i) => S[id].words[i][1] - S[id].t0;               // masa mula perkataan ke-i dalam babak
const cl = x => Math.max(0, Math.min(1, x)), io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 }, lerp = (a, b, x) => a + (b - a) * x;
const M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
// harga live (jika ada) disimpan dalam work/config.json; kalau tiada, laman guna harga dalam spek.js
const CFG = fs.existsSync(`${ROOT}/work/config.json`) ? fs.readFileSync(`${ROOT}/work/config.json`, 'utf8') : '{"ok":false}';
async function page(b, hash) {
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await p.route(/script\.google/, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: r.request().method() === 'POST' ? '{"ok":true}' : CFG }));
  await p.route('https://salamautomobile.github.io/**', r => { let f = path.join(SITE, decodeURIComponent(new URL(r.request().url()).pathname)); if (f.endsWith('/')) f += 'index.html'; fs.existsSync(f) ? r.fulfill({ status: 200, contentType: M[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' }) });
  await p.clock.install({ time: new Date('2026-12-23T10:00:00+08:00') });
  await p.goto(`https://salamautomobile.github.io/?lang=${lang === 'bm' ? 'ms' : 'en'}#${hash}`); await p.evaluate(() => { window.__tirai = null; }); await p.waitForTimeout(3500);
  await p.evaluate(async () => {
    await document.fonts.ready; document.documentElement.style.scrollBehavior = 'auto';
    const s = document.createElement('style'); s.textContent = '::-webkit-scrollbar{display:none}*{caret-color:transparent!important}#__j{position:fixed;left:0;top:0;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;z-index:99;pointer-events:none;background:radial-gradient(circle,rgba(255,255,255,.95) 0 22%,rgba(255,198,92,.75) 24% 58%,rgba(255,198,92,.25) 60% 100%);box-shadow:0 4px 16px rgba(0,0,0,.45);opacity:0}'; document.head.append(s);
    const j = document.createElement('i'); j.id = '__j'; document.body.append(j);
    const seen = new WeakMap(); window.__css = dt => { for (const a of document.getAnimations()) { if (!seen.has(a)) { a.pause(); seen.set(a, 1); if (a.currentTime == null) a.currentTime = 0 } const e = a.effect && a.effect.getComputedTiming().endTime; const n = (+a.currentTime || 0) + dt; if (e != null && e !== Infinity && n >= e) a.finish(); else a.currentTime = n } };
    window.__jari = (x, y, o, s) => { j.style.opacity = o; j.style.transform = `translate(${x}px,${y}px) scale(${s})` };
    window.__set = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) };
    window.__box = q => { const e = typeof q === 'string' ? document.querySelector(q) : q, r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, l: r.left, t: r.top + scrollY, w: r.width, h: r.height } };
  });
  p.on('pageerror', e => console.log('ERR', e.message)); return p;
}
/* rakam: step(f,t) dipanggil sebelum setiap bingkai */
async function rec(p, id, dur, step, log) {
  const dir = `${OUT}/f_${id}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); const n = Math.round(dur * FPS), L = [];
  await p.clock.pauseAt(new Date(Date.now() + 864e5 * 400)).catch(() => {}); const every = fast ? 12 : 1;
  for (let f = 0; f < n; f++) { await step(f / FPS, f); await p.clock.runFor(33); await p.evaluate(() => __css(33.333)); if (log) L.push(await p.evaluate(log)); if (f % every === 0) await p.screenshot({ path: `${dir}/${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 95 }) }
  if (log) fs.writeFileSync(`${OUT}/${id}.json`, JSON.stringify(L));
  if (!fast) execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', `${dir}/%04d.jpg`, '-c:v', 'libx264', '-preset', 'fast', '-crf', '10', '-pix_fmt', 'yuv420p', '-g', '15', `${OUT}/${id}.mp4`]);
  console.log(lang, id, n, 'bingkai');
}
const once = () => { const d = new Set(); return (k, cond, fn) => { if (cond && !d.has(k)) { d.add(k); return fn() } } };
const J = (p, x, y, o, s = 1) => p.evaluate(a => __jari(...a), [x, y, o, s]);
/* jari menuju sasaran, tekan pada masa tk */
const tekan = (t, tk, from, to) => { const u = io((t - (tk - .32)) / .3), o = cl((t - (tk - .36)) / .1) * (1 - cl((t - tk - .22) / .14)), s = t > tk - .04 && t < tk + .1 ? .72 : 1; return [lerp(from[0], to[0], u), lerp(from[1], to[1], u), o, s] };
const scr = (p, y) => p.evaluate(y => scrollTo(0, y), y); const box = (p, q) => p.evaluate(q => __box(q), q); const klik = (p, q) => p.evaluate(q => document.querySelector(q).click(), q);
const DUR = id => S[id].t1 - S[id].t0 + .5;

const SC = {
  // tirai sebenar laman web terbuka, kemudian kereta berpusing sendiri
  async intro(b) {
    const p = await page(b, 'utama'); await p.evaluate(async () => { const h = await (await fetch('/index.html')).text(); window.__tirai = new DOMParser().parseFromString(h, 'text/html').getElementById('buka').outerHTML }); const d = once();
    await rec(p, 'intro', 6.6, async t => { await d('c', true, () => p.evaluate(() => document.body.insertAdjacentHTML('afterbegin', __tirai))); for (const [i, x] of [2.7, 3.7, 4.7, 5.7].entries()) await d('n' + i, t >= x, () => klik(p, '#seterus')) });
  },
  async pusing(b) {
    const p = await page(b, 'utama'); await klik(p, '[data-k="s70-rs"]'); await p.waitForTimeout(2200); const d = once(), pv = await box(p, '#sebelum'), t1 = .22, t2 = at('pusing', ix(2, 1, 1)) + .12, c1 = at('pusing', ix(3, 2, 2)) + .1, c2 = c1 + .55, pr = at('pusing', ix(8, 6, 5));
    await rec(p, 'pusing', DUR('pusing'), async t => {
      await d(1, t >= t1, () => klik(p, '#sebelum')); await d(2, t >= t2, () => klik(p, '#sebelum')); await d(3, t >= c1, () => klik(p, '[data-w="1"]')); await d(4, t >= c2, () => klik(p, en ? '[data-w="0"]' : '[data-w="0"]'));
      const P = [pv.x, pv.y]; let a = [0, 0, 0, 1]; if (t < t2 + .3) a = t < t1 + .3 ? tekan(t, t1, [120, 640], P) : tekan(t, t2, P, P); else if (t < pr + .1) { const w1 = await box(p, '[data-w="1"]'), w0 = await box(p, '[data-w="0"]'); a = t < c1 + .28 ? tekan(t, c1, [150, 620], [w1.x, w1.y]) : tekan(t, c2, [w1.x, w1.y], [w0.x, w0.y]) }
      await J(p, ...a)
    });
  },
  async banding(b) {
    const p = await page(b, 'perbezaan'); await p.evaluate(() => document.querySelector('[data-hal=perbezaan] [data-b=Perodua]').click()); await p.waitForTimeout(400); await p.evaluate(() => document.querySelector('[data-hal=perbezaan] [data-k=myvi]').click()); await p.waitForTimeout(400); await klik(p, '[data-t="kabin"]'); await p.waitForTimeout(700);
    await p.evaluate(() => document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')));
    const L = await box(p, '.lawan'), G = await box(p, '#geser'), JM = await box(p, '#jum'); const y0 = L.t - 76, y1 = Math.max(y0, JM.t + JM.h - 660 * 1); const td = at('banding', ix(4, 3, 3)) - .05, tb = at('banding', ix(8, 6, 6));
    await rec(p, 'banding', DUR('banding'), async t => {
      const y = lerp(y0, y1, io((t - tb - .05) / .55)); await scr(p, y); let v = 50; const u = t - td; if (u > 0) v = u < .5 ? lerp(50, 10, io(u / .5)) : u < 1.25 ? lerp(10, 90, io((u - .5) / .75)) : lerp(90, 46, io((u - 1.25) / .6));
      await p.evaluate(v => { const g = document.getElementById('geser'); g.classList.remove('ajak'); g.style.setProperty('--p', v + '%'); document.getElementById('gs').value = v }, v);
      await J(p, G.l + G.w * v / 100, G.t + G.h * .62 - y, cl((u + .3) / .2) * (1 - cl((u - 1.95) / .2)), u > 0 ? .85 : 1)
    });
    console.log('geser', G, 'jum', JM, y0, y1);
  },
  async kira(b) {
    const p = await page(b, 'kira'); const D = await box(p, '#kd'), SL = await box(p, '.slip'), KB = await box(p, '#kb'); const td = at('kira', ix(5, 3, 3)) - .1, tr = at('kira', ix(9, 5, 6)) - .1; const y1 = SL.t - 84;
    await rec(p, 'kira', DUR('kira'), async t => {
      const u = t - td; let v = 10; if (u > 0) v = u < .4 ? lerp(10, 0, io(u / .4)) : lerp(0, 20, io((u - .4) / .8)); await p.evaluate(v => __set('kd', Math.round(v)), v); const y = lerp(0, y1, io((t - tr - .12) / .7)); await scr(p, y);
      await J(p, D.l + 10 + (D.w - 20) * v / 50, D.t + D.h / 2 - y, cl((u + .3) / .2) * (1 - cl((t - tr - .05) / .15)), u > 0 ? .85 : 1)
    }, () => ({ kb: document.getElementById('kb').firstChild.data, d: document.getElementById('di').value }));
    console.log('slip', SL, KB, y1);
  },
  async gaji(b) {
    const p = await page(b, 'gaji'); await p.evaluate(() => { __set('gj', ''); document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')) }); const d = once(), t0 = at('gaji', ix(0, 0, 0)) + .02, ts = at('gaji', ix(4, 2, 2)), K = ['3', '30', '300', '3000']; const G = await box(p, '#glist'), I = await box(p, '#gj');
    await rec(p, 'gaji', DUR('gaji'), async t => { for (const [i, k] of K.entries()) await d(i, t >= t0 + .16 + i * .15, () => p.evaluate(k => { __set('gj', k); document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')) }, k)); const g = await box(p, '#glist'); await scr(p, lerp(0, g.t - 330, io((t - ts - .1) / .9))); await J(p, ...tekan(t, t0 + .05, [300, 420], [I.l + 60, I.y])) });
  },
  async semak(b) {
    const p = await page(b, 'kelayakan'); const B = async q => box(p, q); const N = await B('#fNama'); const base = N.t - 190; const tf = at('semak', ix(5, 3, 4)) - .55, ts = at('semak', ix(11, 6, 7)) - .1; const F = [['fNama', 'Aiman Hakim'], ['fPhone', '012-345 6789'], ['fLokasi', 'Shah Alam, Selangor']]; const d = once(); const M = await B('#fModel'), HT = await B('#hantar'), KJ = await B('label[for=k1]');
    const step = .42, tm = tf + step * 3; const yk = KJ.t - 330, ye = HT.t - 520;
    await rec(p, 'semak', DUR('semak'), async t => {
      for (const [i, [id, v]] of F.entries()) { const n = Math.round(cl((t - tf - i * step) / (step * .85)) * v.length); if (t >= tf + i * step) await p.evaluate(([i, v]) => { const e = document.getElementById(i); e.focus({ preventScroll: true }); if (e.value !== v) __set(i, v) }, [id, v.slice(0, n)]) }
      await d('m', t >= tm - .1, () => p.evaluate(() => { const m = document.getElementById('fModel'); m.value = 'Perodua Myvi'; m.dataset.usik = 1; document.activeElement.blur() })); await d('k', t >= tm + .12, () => klik(p, '#k1')); await d('g', t >= tm + .3, () => p.evaluate(() => __set('fGaji', '3000'))); await d('o', t >= tm + .5, () => klik(p, '#fOk'));
      const y = t < tm ? lerp(base, base + 40, io((t - tf) / 1)) : lerp(base + 40, ye, io((t - tm + .1) / .6)); await scr(p, y); await d('h', t >= ts, () => klik(p, '#hantar'));
      const h = [HT.x, HT.t + HT.h / 2 - ye]; await J(p, ...tekan(t, ts, [300, 300], h)); if (t >= ts) await p.waitForTimeout(2);
    });
    console.log('semak', { tf, tm, ts });
  },
  async cta(b) { const p = await page(b, 'utama'); await klik(p, '[data-k="saga"]'); await p.waitForTimeout(1200); const d = once(); await rec(p, 'cta', DUR('cta'), async t => { for (const [i, x] of [.3, 1.2, 2.1, 3].entries()) await d(i, t >= x, () => klik(p, '#seterus')) }) },
};
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); for (const k of only.split(',')) await SC[k](b); await b.close() })().catch(e => { console.error(e); process.exit(1) });
