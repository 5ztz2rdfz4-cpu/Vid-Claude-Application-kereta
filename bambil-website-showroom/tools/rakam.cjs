/* Rakam skrin sebenar bambil-proton.github.io, bingkai demi bingkai (jam dikawal), 30 fps.
   guna: node rakam.cjs <babak,babak> <folder fail laman> [semak]
   Laman dibuka daripada fail tempatan. Semua permintaan ke Google Sheet dipintas: tiada lead sebenar dihantar. */
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , only, SITE, fast] = process.argv; const ROOT = path.dirname(__dirname), OUT = `${ROOT}/work/skrin`; fs.mkdirSync(OUT, { recursive: true });
const FPS = 30, W = 412, H = 892; const S = Object.fromEntries(JSON.parse(fs.readFileSync(`${ROOT}/work/masa.json`)).scenes.map(s => [s.id, s]));
const cl = x => Math.max(0, Math.min(1, x)), io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 }, lerp = (a, b, x) => a + (b - a) * x;
const M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
async function page(b, hash, dsf = 2) {
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: dsf, isMobile: true, hasTouch: true });
  await p.route(/script\.google/, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: r.request().method() === 'POST' ? '{"ok":true}' : '{"ok":false}' }));
  await p.route('https://bambil-proton.github.io/**', r => { let f = path.join(SITE, decodeURIComponent(new URL(r.request().url()).pathname)); if (f.endsWith('/')) f += 'index.html'; fs.existsSync(f) ? r.fulfill({ status: 200, contentType: M[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' }) });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.clock.install({ time: new Date('2026-12-23T10:00:00+08:00') });
  await p.goto(`https://bambil-proton.github.io/#${hash}`); await p.waitForTimeout(4500);
  await p.evaluate(async () => {
    await document.fonts.ready; document.documentElement.style.scrollBehavior = 'auto'; document.getElementById('buka')?.remove();
    const s = document.createElement('style'); s.textContent = '::-webkit-scrollbar{display:none}*{caret-color:transparent!important}#__j{position:fixed;left:0;top:0;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;z-index:99;pointer-events:none;background:radial-gradient(circle,rgba(255,255,255,.96) 0 24%,rgba(31,107,255,.85) 26% 58%,rgba(31,107,255,.25) 60% 100%);box-shadow:0 4px 16px rgba(0,0,0,.45);opacity:0}'; document.head.append(s);
    const j = document.createElement('i'); j.id = '__j'; document.body.append(j);
    const seen = new WeakMap(); window.__css = dt => { for (const a of document.getAnimations()) { if (!seen.has(a)) { a.pause(); seen.set(a, 1); if (a.currentTime == null) a.currentTime = 0 } const e = a.effect && a.effect.getComputedTiming().endTime; const n = (+a.currentTime || 0) + dt; if (e != null && e !== Infinity && n >= e) a.finish(); else a.currentTime = n } };
    window.__jari = (x, y, o, s) => { j.style.opacity = o; j.style.transform = `translate(${x}px,${y}px) scale(${s})` };
    window.__set = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) };
    window.__box = q => { const r = document.querySelector(q).getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, l: r.left, t: r.top + scrollY, w: r.width, h: r.height } };
    window.__buka = () => document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')); __buka();
  }); return p;
}
async function rec(p, id, dur, step, log) {
  const dir = `${OUT}/f_${id}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); const n = Math.round(dur * FPS), L = [];
  await p.clock.pauseAt(new Date(Date.now() + 864e5 * 400)).catch(() => {}); const every = fast ? 15 : 1;
  for (let q = 0; q < 45; q++) await p.clock.runFor(33);   // biar kamera 3D duduk diam dahulu
  for (let f = 0; f < n; f++) { await step(f / FPS, f); await p.clock.runFor(33); await p.evaluate(() => { __buka(); __css(33.333) }); if (log) L.push(await p.evaluate(log)); if (f % every === 0) await p.screenshot({ path: `${dir}/${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 94 }) }
  if (log) fs.writeFileSync(`${OUT}/${id}.json`, JSON.stringify(L)); console.log(id, n, 'bingkai');
}
const once = () => { const d = new Set(); return (k, cond, fn) => { if (cond && !d.has(k)) { d.add(k); return fn() } } };
const J = (p, x, y, o, s = 1) => p.evaluate(a => __jari(...a), [x, y, o, s]);
const tekan = (t, tk, from, to) => { const u = io((t - (tk - .32)) / .3), o = cl((t - (tk - .36)) / .1) * (1 - cl((t - tk - .2) / .14)), s = t > tk - .04 && t < tk + .1 ? .7 : 1; return [lerp(from[0], to[0], u), lerp(from[1], to[1], u), o, s] };
const scr = (p, y) => p.evaluate(y => scrollTo(0, y), y), box = (p, q) => p.evaluate(q => __box(q), q), klik = (p, q) => p.evaluate(q => document.querySelector(q).click(), q);
const DUR = id => S[id].t1 - S[id].t0 + .5, w = (id, txt) => S[id].words.find(x => x[0].startsWith(txt))[1] - S[id].t0;

const SC = {
  // skrin telefon dalam hook: tirai lampu start laman sebenar terbuka, X50 menunggu atas grid
  async mula(b) {
    const p = await page(b, 'utama'); await klik(p, '[data-k="x50"]'); await p.waitForTimeout(2500); const d = once();
    await p.evaluate(async () => { window.__t = new DOMParser().parseFromString(await (await fetch('/index.html')).text(), 'text/html').getElementById('buka').outerHTML });
    await rec(p, 'mula', 3.8, async () => { await d(1, true, () => p.evaluate(() => { document.body.insertAdjacentHTML('afterbegin', __t); const q = document.getElementById('buka'); q.style.display = 'grid'; q.addEventListener('animationend', e => { if (e.target === q) q.remove() }) })) })
  },
  async pameran(b) {
    const p = await page(b, 'utama', 3); await klik(p, '[data-k="x50"]'); await p.waitForTimeout(2500); const d = once();
    const T = [w('pameran', 'semua') - .1, w('pameran', 'Proton') + .1, w('pameran', 'Pilih') + .05], c1 = w('pameran', 'Tukar') + .06, c2 = w('pameran', 'warna') + .12, y1 = 166; console.log('pameran', T, c1, c2);
    await rec(p, 'pameran', DUR('pameran'), async t => {
      await scr(p, lerp(0, y1, io((t - .35) / .75))); for (const [i, x] of T.entries()) await d('n' + i, t >= x, () => klik(p, '#sebelum'));
      await d('w1', t >= c1, () => klik(p, '[data-w="1"]')); await d('w2', t >= c2, () => klik(p, '[data-w="4"]'));
      const B = await box(p, '#sebelum'), P = [B.x, B.y]; let k = T.findIndex(x => t < x + .3); if (k >= 0) await J(p, ...tekan(t, T[k], k ? (k === 2 ? [230, P[1] + 60] : P) : [210, P[1] - 60], P)); else await J(p, 0, 0, 0);
    });
  },
  async banding(b) {
    const p = await page(b, 'perbezaan'); await klik(p, '[data-hal=perbezaan] [data-k=x50]'); await p.waitForTimeout(500); await klik(p, '[data-t="kabin"]').catch(() => {}); await p.waitForTimeout(700); await p.evaluate(() => __buka());
    const L = await box(p, '.lawan'), G = await box(p, '#geser'); const y0 = L.t - 130, y1 = L.t - 66, td = w('banding', 'Tarik') - .05;
    console.log('banding', await p.evaluate(() => [document.querySelector('.lawan').innerText, document.getElementById('jum').innerText]), G, y1);
    await rec(p, 'banding', DUR('banding'), async t => {
      const y = lerp(y0, y1, io((t - .1) / .7)); await scr(p, y); let v = 50; const u = t - td; if (u > 0) v = u < .45 ? lerp(50, 12, io(u / .45)) : u < 1.15 ? lerp(12, 90, io((u - .45) / .7)) : lerp(90, 47, io((u - 1.15) / .6));
      await p.evaluate(v => { const g = document.getElementById('geser'); g.classList.remove('ajak'); g.style.setProperty('--p', v + '%'); document.getElementById('gs').value = v }, v);
      await J(p, G.l + G.w * v / 100, G.t + G.h * .5 - y, cl((u + .3) / .2) * (1 - cl((u - 1.8) / .2)), u > 0 ? .85 : 1)
    });
  },
  async kira(b) {
    const p = await page(b, 'kira'); const D = await box(p, '#kd'), SL = await box(p, '.slip'), KB = await box(p, '#kb'); const td = w('kira', 'Laras') - .1, tr = w('kira', 'kiraan') - .05, y0 = 250, y1 = KB.t + KB.h - 470; console.log('kira', D, SL, KB, y1);
    await rec(p, 'kira', DUR('kira'), async t => {
      const u = t - td; let v = 10; if (u > 0) v = u < .4 ? lerp(10, 0, io(u / .4)) : lerp(0, 20, io((u - .4) / .75)); await p.evaluate(v => __set('kd', Math.round(v)), v); const y = lerp(lerp(120, y0, io(t / .7)), y1, io((t - tr - .12) / .7)); await scr(p, y);
      await J(p, D.l + 10 + (D.w - 20) * v / 50, D.t + D.h / 2 - y, cl((u + .3) / .2) * (1 - cl((t - tr - .05) / .15)), u > 0 ? .85 : 1)
    }, () => ({ kb: document.getElementById('kb').textContent.replace(/\s/g, ''), d: document.getElementById('di').value, l: document.getElementById('kb').getAttribute('aria-label') }));
  },
  async gaji(b) {
    const p = await page(b, 'gaji'); await p.evaluate(() => __set('gj', '')); await p.waitForTimeout(700); const d = once(), t0 = w('gaji', 'Taip'), ts = w('gaji', 'nampak'), I = await box(p, '#gj'), K = ['3', '30', '300', '3000'];
    await rec(p, 'gaji', DUR('gaji'), async t => {
      for (const [i, k] of K.entries()) await d(i, t >= t0 + .14 + i * .14, () => p.evaluate(k => { __set('gj', k); __buka() }, k)); await p.evaluate(() => __buka());
      const g = await box(p, '#glist'); await scr(p, lerp(lerp(lerp(60, 110, io(t / .6)), g.t - 430, io((t - ts + .02) / .42)), g.t - 128, io((t - w('gaji', 'kereta') - .12) / .5))); const B = await box(p, '#gj'); await J(p, ...tekan(t, t0 + .06, [300, 420], [I.l + 70, B.y]))
    }, () => document.getElementById('gres').innerText.replace(/\s+/g, ' '));
  },
  async semak(b) {
    const p = await page(b, 'kelayakan'); const N = await box(p, '#fNama'), HT = await box(p, '#hantar'), KJ = await box(p, 'label[for=k1]'); const base = N.t - 150, tf = w('semak', 'Isi') - .55, ts = w('semak', 'Percuma') - .25, d = once(), F = [['fNama', 'Aiman Hakim'], ['fPhone', '012-345 6789'], ['fLokasi', 'Shah Alam, Selangor']];
    const st = .36, tm = tf + st * 3, ye = HT.t - 430; console.log('semak', { tf, tm, ts, base, ye, kj: KJ.t });
    await rec(p, 'semak', DUR('semak'), async t => {
      for (const [i, [id, v]] of F.entries()) { const n = Math.round(cl((t - tf - i * st) / (st * .85)) * v.length); if (t >= tf + i * st) await p.evaluate(([i, v]) => { const e = document.getElementById(i); e.focus({ preventScroll: true }); if (e.value !== v) __set(i, v) }, [id, v.slice(0, n)]) }
      await d('m', t >= tm - .05, () => p.evaluate(() => { const m = document.getElementById('fModel'); m.selectedIndex = Math.max(1, m.selectedIndex); m.dispatchEvent(new Event('change', { bubbles: true })); document.activeElement.blur() })); await d('k', t >= tm + .1, () => klik(p, '#k1')); await d('g', t >= tm + .25, () => p.evaluate(() => __set('fGaji', '3000'))); await d('o', t >= tm + .42, () => klik(p, '#fOk'));
      const y = t < tm ? lerp(base - 160, base + 30, io((t - .1) / 1)) : lerp(base + 30, ye, io((t - tm + .1) / .55)); await scr(p, y); await d('h', t >= ts, () => klik(p, '#hantar'));
      const B = await box(p, '#hantar'); await J(p, ...tekan(t, ts, [300, 300], t < ts ? [B.x, HT.t + HT.h / 2 - ye] : [HT.x, HT.t + HT.h / 2 - ye])); if (t >= ts) await p.waitForTimeout(2);
    });
  },
};
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); for (const k of only.split(',')) await SC[k](b); await b.close() })().catch(e => { console.error(e); process.exit(1) });
