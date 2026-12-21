const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const d = __dirname, out = process.argv[2];
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await pg.goto('file://' + path.join(d, 'guide.html')); await pg.waitForTimeout(800);
  await pg.pdf({ path: out, width: '1080px', height: '1350px', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  const n = await pg.$$eval('section.page', e => e.length);
  for (let i = 0; i < n; i++) await pg.screenshot({ path: path.join(d, `prev_${String(i+1).padStart(2,'0')}.png`), clip: { x: 0, y: i*1350, width: 1080, height: 1350 }, fullPage: true });
  await b.close(); console.log('rendered', n);
})();
