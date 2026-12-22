import { createRequire } from "module"; const require = createRequire("/opt/node22/lib/node_modules/"); const { chromium } = require("playwright");
import http from "http"; import fs from "fs"; import path from "path";
const root = path.resolve("g3"), mime = { ".js": "text/javascript", ".html": "text/html", ".json": "application/json", ".png": "image/png" };
const jobs = JSON.parse(fs.readFileSync(process.argv[2])); // [[fail, "S.emblem(10)"],...]
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { "content-type": mime[path.extname(f)] || "application/octet-stream" }); r.end(d); }); }).listen(0);
const b = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on("console", (m) => { if (m.type() === "error") console.log("LOG", m.text()); }); p.on("pageerror", (e) => console.log("ERR", e.message));
await p.goto(`http://localhost:${srv.address().port}/index.html`); await p.waitForFunction("window.ready===1", null, { timeout: 60000 }); console.log(JSON.stringify(await p.evaluate("S.info")));
const t0 = Date.now(); for (const [f, js] of jobs) { if (fs.existsSync(f)) continue; const u = await p.evaluate(`(()=>{${js};return document.getElementById('c').toDataURL('image/png')})()`); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, Buffer.from(u.split(",")[1], "base64")); }
console.log(jobs.length, "frames", (Date.now() - t0) / 1000, "s"); await b.close(); srv.close();
