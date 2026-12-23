/* Rakam laman web versi KOMPUTER (16:9), bingkai demi bingkai. guna: node capture-pc.cjs <bm|en|ar> <babak,...> <folder laman> [semak]
   Permintaan ke Google Sheet dipintas: tiada lead sebenar dihantar. Bar pelayar dilukis sekali di atas setiap bingkai. */
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , lang, only, SITE, fast] = process.argv; const ROOT = path.dirname(__dirname), OUT = `${ROOT}/work/${lang}/pc`; fs.mkdirSync(OUT, { recursive: true }); const FPS = 30, W = 1280, BAR = 48, H = 752, en = lang === 'en', ix = (e, m, a) => lang === 'ar' ? a : en ? e : m;
const T = JSON.parse(fs.readFileSync(`${ROOT}/work/${lang}/timing.json`)); const S = Object.fromEntries(T.scenes.map(s => [s.id, s])); const at = (id, i) => S[id].words[i][1] - S[id].t0, DUR = id => S[id].t1 - S[id].t0 + .5;
const cl = x => Math.max(0, Math.min(1, x)), io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 }, lerp = (a, b, x) => a + (b - a) * x;
const M = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg' };
const CFG = fs.existsSync(`${ROOT}/work/config.json`) ? fs.readFileSync(`${ROOT}/work/config.json`, 'utf8') : '{"ok":false}';
async function page(b, hash) {
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1.5 });
  await p.route(/script\.google/, r => r.fulfill({ status: 200, headers: { 'access-control-allow-origin': '*' }, contentType: 'application/json', body: r.request().method() === 'POST' ? '{"ok":true}' : CFG }));
  await p.route('https://salamautomobile.github.io/**', r => { let f = path.join(SITE, decodeURIComponent(new URL(r.request().url()).pathname)); if (f.endsWith('/')) f += 'index.html'; fs.existsSync(f) ? r.fulfill({ status: 200, contentType: M[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' }) });
  await p.clock.install({ time: new Date('2026-12-23T10:00:00+08:00') });
  await p.goto(`https://salamautomobile.github.io/?lang=${lang === 'bm' ? 'ms' : 'en'}#${hash}`); await p.waitForTimeout(3500);
  await p.evaluate(async () => {
    await document.fonts.ready; document.documentElement.style.scrollBehavior = 'auto';
    const s = document.createElement('style'); s.textContent = '::-webkit-scrollbar{display:none}*{caret-color:transparent!important}#__j,#__r{position:fixed;left:0;top:0;z-index:99;pointer-events:none;opacity:0}#__j{width:36px;height:46px;transform-origin:0 0}#__r{width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%;border:4px solid #ffc65c;background:rgba(255,198,92,.25)}'; document.head.append(s);
    document.body.insertAdjacentHTML('beforeend', '<i id="__r"></i><svg id="__j" viewBox="0 0 18 23" style="filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))"><path d="M1.500 1.500v16.500l4.300-4 2.900 6.800 3.100-1.300-2.900-6.700h6z" fill="#fff" stroke="#111" stroke-width="1.400" stroke-linejoin="round"/></svg>');
    const j = document.getElementById('__j'), r = document.getElementById('__r');
    const seen = new WeakMap(); window.__css = dt => { for (const a of document.getAnimations()) { if (!seen.has(a)) { a.pause(); seen.set(a, 1); if (a.currentTime == null) a.currentTime = 0 } const e = a.effect && a.effect.getComputedTiming().endTime; const n = (+a.currentTime || 0) + dt; if (e != null && e !== Infinity && n >= e) a.finish(); else a.currentTime = n } };
    window.__tikus = (x, y, o, k) => { j.style.opacity = o; j.style.transform = `translate(${x}px,${y}px) scale(${k >= 0 && k < .4 ? .85 : 1})`; r.style.opacity = k >= 0 && k < 1 ? 1 - k : 0; r.style.transform = `translate(${x}px,${y}px) scale(${.3 + .9 * k})` };
    window.__set = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) };
    window.__box = q => { const r = document.querySelector(q).getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2, l: r.left, t: r.top + scrollY, w: r.width, h: r.height } };
  });
  p.on('pageerror', e => console.log('ERR', e.message)); return p;
}
/* bar pelayar */
async function bar(b) { const f = `${ROOT}/work/bar-pc.png`; if (fs.existsSync(f)) return f; const p = await b.newPage({ viewport: { width: W, height: BAR }, deviceScaleFactor: 1.5 });
  await p.setContent(`<body style="margin:0;height:48px;background:#0d0e11;display:flex;align-items:center;font:600 17px Montserrat,Arial;color:#e9e9ec"><i style="margin-left:18px;width:13px;height:13px;border-radius:50%;background:#ff5f57"></i><i style="margin-left:9px;width:13px;height:13px;border-radius:50%;background:#febc2e"></i><i style="margin-left:9px;width:13px;height:13px;border-radius:50%;background:#28c840"></i><div style="position:absolute;left:390px;width:500px;height:32px;border-radius:16px;background:#23262c;display:flex;align-items:center;justify-content:center;gap:9px"><svg width="13" height="15" viewBox="0 0 15 17"><rect x="1" y="7" width="13" height="9" rx="2" fill="#ffc65c"/><path d="M4 7V5a3.500 3.500 0 0 1 7 0v2" fill="none" stroke="#ffc65c" stroke-width="2"/></svg>salamautomobile.github.io</div></body>`);
  await p.screenshot({ path: f }); await p.close(); return f }
let BARF;
async function rec(p, id, dur, step, log) {
  const dir = `${OUT}/f_${id}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); const n = Math.round(dur * FPS), L = [], every = fast ? 14 : 1;
  await p.clock.pauseAt(new Date(Date.now() + 864e5 * 400)).catch(() => {});
  for (let f = 0; f < n; f++) { await step(f / FPS, f); await p.clock.runFor(33); await p.evaluate(() => __css(33.333)); if (log) L.push(await p.evaluate(log)); if (f % every === 0) await p.screenshot({ path: `${dir}/${String(f).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 95 }) }
  if (log) fs.writeFileSync(`${OUT}/${id}.json`, JSON.stringify(L));
  if (!fast) execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', `${dir}/%04d.jpg`, '-loop', '1', '-i', BARF, '-filter_complex', '[0]pad=1920:1200:0:72[a];[a][1]overlay=0:0:shortest=1,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-g', '15', `${OUT}/${id}.mp4`]);
  console.log(lang, id, n, 'bingkai');
}
const once = () => { const d = new Set(); return (k, c, fn) => { if (c && !d.has(k)) { d.add(k); return fn() } } };
/* laluan tikus: titik [masa tiba, x, y, klik?]; k = 0..1 riak selepas klik */
const tikus = (p, t, P, o = 1) => { let i = 0; while (i < P.length - 1 && t >= P[i + 1][0]) i++; const a = P[i], z = P[i + 1] || a, d = Math.min(.42, z[0] - a[0]) || 1, u = io((t - (z[0] - d)) / d), k = Math.max(...P.filter(q => q[3] && t >= q[0] && t < q[0] + .4).map(q => (t - q[0]) / .4), -1); return p.evaluate(a => __tikus(...a), [lerp(a[1], z[1], u), lerp(a[2], z[2], u), o, k]) };
const box = (p, q) => p.evaluate(q => __box(q), q), klik = (p, q) => p.evaluate(q => document.querySelector(q).click(), q), scr = (p, y) => p.evaluate(y => scrollTo(0, y), y), buka = p => p.evaluate(() => document.querySelectorAll('.sorok').forEach(e => e.classList.remove('sorok')));
const SC = {
  async intro(b) { // tirai laman terbuka, kereta berpusing, berhenti pada S70 RS (sama dengan bingkai pertama babak pusing)
    const p = await page(b, 'utama'); await p.evaluate(async () => { const h = await (await fetch('/index.html')).text(); window.__tirai = new DOMParser().parseFromString(h, 'text/html').getElementById('buka').outerHTML }); const d = once();
    await rec(p, 'intro', 6.4, async t => { await d('c', true, () => p.evaluate(() => document.body.insertAdjacentHTML('afterbegin', __tirai))); for (const [i, x] of [2.7, 4.2].entries()) await d('n' + i, t >= x, () => klik(p, '#seterus')) });
  },
  async pusing(b) {
    const p = await page(b, 'utama'); await klik(p, '[data-k="s70-rs"]'); await p.waitForTimeout(2600); const d = once(), pv = await box(p, '#sebelum'), t1 = .22, t2 = at('pusing', ix(2, 1, 1)) + .12, c1 = at('pusing', ix(3, 2, 2)) + .1, c2 = c1 + .55; let w0 = await box(p, '[data-w="0"]'), w1 = await box(p, '[data-w="1"]');
    await rec(p, 'pusing', DUR('pusing'), async t => {
      await d(1, t >= t1, () => klik(p, '#sebelum')); await d(2, t >= t2, () => klik(p, '#sebelum')); if (t > t2 + .1) { w0 = await box(p, '[data-w="0"]'); w1 = await box(p, '[data-w="1"]') } await d(3, t >= c1, () => klik(p, '[data-w="1"]')); await d(4, t >= c2, () => klik(p, '[data-w="0"]'));
      await tikus(p, t, [[-.2, 170, 470], [t1, pv.x, pv.y, 1], [t2, pv.x + 1, pv.y, 1], [c1, w1.x, w1.y, 1], [c2, w0.x, w0.y, 1], [c2 + .75, 470, 660]]) });
  },
  async banding(b) {
    const p = await page(b, 'perbezaan'); for (const q of ['[data-b=Perodua]', '[data-k=myvi]']) { await p.evaluate(q => document.querySelector('[data-hal=perbezaan] ' + q).click(), q); await p.waitForTimeout(400) } if (await p.evaluate(() => !!document.querySelector('[data-t="kabin"]'))) await klik(p, '[data-t="kabin"]'); await p.waitForTimeout(700); await buka(p);
    const L = await box(p, '.lawan'), G = await box(p, '#geser'), y0 = L.t - 74, td = at('banding', ix(4, 3, 3)) - .05; await scr(p, y0);
    await rec(p, 'banding', DUR('banding'), async t => { let v = 50; const u = t - td; if (u > 0) v = u < .5 ? lerp(50, 10, io(u / .5)) : u < 1.25 ? lerp(10, 90, io((u - .5) / .75)) : lerp(90, 46, io((u - 1.25) / .6)); await scr(p, y0);
      await p.evaluate(v => { const g = document.getElementById('geser'); g.classList.remove('ajak'); g.style.setProperty('--p', v + '%'); document.getElementById('gs').value = v }, v);
      const m = io((t - td + .55) / .5), X = G.l + G.w * v / 100, Y = G.t + G.h * .5 - y0 + 12; await p.evaluate(a => __tikus(...a), [lerp(G.l + G.w * .75, X, m), lerp(G.t + G.h * .8 - y0, Y, m), 1, u > 0 && u < .4 ? u / .4 : -1]) });
  },
  async kira(b) {
    const p = await page(b, 'kira'); await buka(p); const D = await box(p, '#kd'), td = at('kira', ix(5, 3, 3)) - .1;
    await rec(p, 'kira', DUR('kira'), async t => { const u = t - td; let v = 10; if (u > 0) v = u < .4 ? lerp(10, 0, io(u / .4)) : lerp(0, 20, io((u - .4) / .8)); await p.evaluate(v => __set('kd', Math.round(v)), v);
      const m = io((t - td + .5) / .45), e = io((t - td - 1.35) / .5), X = D.l + 10 + (D.w - 20) * v / 50; await p.evaluate(a => __tikus(...a), [lerp(lerp(D.l + D.w * .5, X, m), 900, e), lerp(lerp(D.y + 130, D.y, m), 470, e), 1, u > 0 && u < .4 ? u / .4 : -1]) }, () => ({ kb: document.getElementById('kb').firstChild.data, d: document.getElementById('di').value }));
  },
  async gaji(b) {
    const p = await page(b, 'gaji'); await p.evaluate(() => __set('gj', '')); await buka(p); const d = once(), t0 = at('gaji', 0) + .02, ts = at('gaji', ix(4, 2, 2)), K = ['3', '30', '300', '3000'], I = await box(p, '#gj');
    await rec(p, 'gaji', DUR('gaji'), async t => { for (const [i, k] of K.entries()) await d(i, t >= t0 + .16 + i * .15, async () => { await p.evaluate(k => __set('gj', k), k); await buka(p) }); const g = await box(p, '#glist'); await scr(p, lerp(0, Math.max(0, g.t - 230), io((t - ts - .1) / .9))); await tikus(p, t, [[-.2, 640, 480], [t0 + .05, I.l + 220, I.y, 1], [ts + .4, 700, 520]]) });
  },
  async semak(b) {
    const p = await page(b, 'kelayakan'); await buka(p); const N = await box(p, '#fNama'), HT = await box(p, '#hantar'), OK = await box(p, '#fOk'), KJ = await box(p, 'label[for=k1]'), tf = at('semak', ix(5, 3, 4)) - .55, ts = at('semak', ix(11, 6, 7)) - .1, F = [['fNama', 'Aiman Hakim'], ['fPhone', '012-345 6789'], ['fLokasi', 'Shah Alam, Selangor']], d = once(), step = .42, tm = tf + step * 3;
    await rec(p, 'semak', DUR('semak'), async t => {
      for (const [i, [id, v]] of F.entries()) { const n = Math.round(cl((t - tf - i * step) / (step * .85)) * v.length); if (t >= tf + i * step) await p.evaluate(([i, v]) => { const e = document.getElementById(i); e.focus({ preventScroll: true }); if (e.value !== v) __set(i, v) }, [id, v.slice(0, n)]) }
      await d('m', t >= tm - .1, () => p.evaluate(() => { const m = document.getElementById('fModel'); m.value = 'Perodua Myvi'; m.dataset.usik = 1; document.activeElement.blur() })); await d('k', t >= tm + .12, () => klik(p, '#k1')); await d('g', t >= tm + .3, () => p.evaluate(() => __set('fGaji', '3000'))); await d('o', t >= tm + .5, () => klik(p, '#fOk')); await d('h', t >= ts, () => klik(p, '#hantar'));
      await tikus(p, t, [[-.2, 560, 500], [tf - .05, N.l + 90, N.y + 8, 1], [tm + .12, KJ.x, KJ.y, 1], [tm + .5, OK.x, OK.y, 1], [ts, HT.x + 60, HT.y, 1]]); if (t >= ts) await p.waitForTimeout(2) });
  },
  async cta(b) { const p = await page(b, 'utama'); await klik(p, '[data-k="saga"]'); await p.waitForTimeout(1500); const d = once(); await rec(p, 'cta', DUR('cta'), async t => { for (const [i, x] of [.3, 1.2, 2.1, 3].entries()) await d(i, t >= x, () => klik(p, '#seterus')) }) },
};
(async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); BARF = await bar(b); for (const k of only.split(',')) await SC[k](b); await b.close() })().catch(e => { console.error(e); process.exit(1) });
