import * as THREE from "./lib/three.module.js";
// Hook sahaja: telefon 3D meluncur atas grid start, kereta Proton masuk ke dalam skrin, kamera menembusi skrin.
// 1 unit = 1 px pada z = 0. Bingkai akhir = laman web penuh skrin (lebar 1080, bucu atas kiri di 0,0), sama tepat dengan video babak "pameran".
const cl = (x) => Math.min(1, Math.max(0, x)), lerp = (a, b, u) => a + (b - a) * u, YL = 0xffc629;
const E = { out: (x) => 1 - Math.pow(1 - x, 3), in3: (x) => x * x * x, io: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), back: (x) => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2) };
function rr(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5); return s; }
function flat(w, h, r) { const g = new THREE.ShapeGeometry(rr(w, h, r), 24), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5); return g; }
const kan = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return t; };
function env(R) {
  const t = kan(1024, 512, (g) => { const q = g.createLinearGradient(0, 0, 0, 512); q.addColorStop(0, "#ffffff"); q.addColorStop(0.4, "#8f8a78"); q.addColorStop(0.52, "#20242c"); q.addColorStop(1, "#3a3420"); g.fillStyle = q; g.fillRect(0, 0, 1024, 512); g.fillStyle = "#fff"; for (const [x, y, w, h] of [[70, 60, 150, 200], [400, 30, 70, 300], [660, 80, 190, 120], [900, 40, 40, 330]]) g.fillRect(x, y, w, h); g.fillStyle = "#0a0c10"; for (const x of [250, 330, 540, 610]) g.fillRect(x, 0, 40, 512); });
  t.mapping = THREE.EquirectangularReflectionMapping; return new THREE.PMREMGenerator(R).fromEquirectangular(t).texture;
}
const img = (u) => { const i = new Image(); i.src = u; return i.decode().then(() => i); };
const tex = (i) => { const t = new THREE.Texture(i); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true; return t; };

export async function create(canvas, K) { // K: {go, end, frames, cars:[[nama, masa, sisi]], fly}
  await Promise.all([document.fonts.load("200px Anton"), document.fonts.load("700 24px MontserratBB")]);
  const R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(1080, 1920, false); R.setClearColor(0, 0); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
  const sc = new THREE.Scene(); sc.environment = env(R); const D = 960 / Math.tan((15 * Math.PI) / 180), cam = new THREE.PerspectiveCamera(30, 1080 / 1920, 40, 14000);
  const k1 = new THREE.DirectionalLight(0xffffff, 2.2); k1.position.set(-700, 900, 1300); sc.add(k1); const k2 = new THREE.DirectionalLight(0xffd766, 1.6); k2.position.set(900, 200, 500); sc.add(k2);
  const basic = (o) => new THREE.MeshBasicMaterial({ toneMapped: false, ...o }), std = (o) => new THREE.MeshStandardMaterial(o);
  // ---- litar: tar, garisan, bongkah start, tepi hitam-kuning ----
  const GY = -372, road = kan(1024, 2048, (g, w, h) => {
    g.fillStyle = "#1d222b"; g.fillRect(0, 0, w, h); let q = 7; const rnd = () => (q = (q * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(255,255,255,${rnd() * 0.07})`; g.fillRect(rnd() * w, rnd() * h, 3, 7); }
    for (let i = 0; i < 40; i++) { g.fillStyle = i % 2 ? "#fff" : "#10141B"; g.fillRect(0, (i * h) / 40, 46, h / 40); g.fillStyle = i % 2 ? "#10141B" : "#FFC629"; g.fillRect(w - 46, (i * h) / 40, 46, h / 40); }
    g.fillStyle = "#fff"; g.fillRect(64, 0, 10, h); g.fillRect(w - 74, 0, 10, h);
    for (let r = 0; r < 3; r++) for (let c = 0; c < 16; c++) { g.fillStyle = (r + c) % 2 ? "#fff" : "#10141B"; g.fillRect(74 + c * 54.8, 860 + r * 34, 54.8, 34); }           // garisan start
    g.strokeStyle = "#fff"; g.lineWidth = 12; g.beginPath(); g.moveTo(330, 1236); g.lineTo(330, 1178); g.lineTo(694, 1178); g.lineTo(694, 1236); g.stroke();                              // petak grid
    g.fillStyle = "#FFC629"; g.font = "italic 118px Anton"; g.textAlign = "center"; g.fillText("BAM BIL", w / 2, 1392);
  });
  const gd = new THREE.Mesh(new THREE.PlaneGeometry(1900, 6400), basic({ map: road, transparent: true })); gd.rotation.x = -Math.PI / 2; gd.position.set(0, GY, -350); sc.add(gd);
  road.wrapT = THREE.ClampToEdgeWrapping;
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(900, 420), basic({ map: kan(256, 128, (g) => { const q = g.createRadialGradient(128, 64, 4, 128, 64, 126); q.addColorStop(0, "rgba(0,0,0,.85)"); q.addColorStop(1, "rgba(0,0,0,0)"); g.setTransform(1, 0, 0, 0.5, 0, 32); g.fillStyle = q; g.fillRect(0, -64, 256, 256); }), transparent: true, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.set(0, GY + 3, 0); sc.add(sh);
  // ---- telefon ----
  const w = 600, h = 1290, bez = 12, bar = 40, dep = 54, bv = 9, G = new THREE.Group(); sc.add(G); const f = dep / 2;
  const bg = new THREE.ExtrudeGeometry(rr(w - bv * 2, h - bv * 2, 74), { depth: dep - bv * 2, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 5, curveSegments: 20 }); bg.translate(0, 0, -(dep - bv * 2) / 2);
  const rim = std({ color: YL, metalness: 0.75, roughness: 0.26 }); G.add(new THREE.Mesh(bg, rim));
  const add = (geo, m, x, y, z, back) => { const q = new THREE.Mesh(geo, m); q.position.set(x, y, z); if (back) q.rotation.y = Math.PI; G.add(q); return q; };
  add(flat(w - 9, h - 9, 78), basic({ color: 0x050506 }), 0, 0, f + 0.6); add(flat(w - 9, h - 9, 78), std({ color: 0x191e27, metalness: 0.5, roughness: 0.3 }), 0, 0, -f - 0.6, 1);
  const sw = w - bez * 2, shh = h - bez * 2, cv = document.createElement("canvas"); cv.width = 1024; cv.height = Math.round((1024 * shh) / sw); const cx = cv.getContext("2d"), st = new THREE.CanvasTexture(cv); st.colorSpace = THREE.SRGBColorSpace; st.anisotropy = 8; st.minFilter = THREE.LinearMipmapLinearFilter;
  add(flat(sw, shh, 66), basic({ map: st }), 0, 0, f + 1.6);
  const gt = kan(512, 1024, (g) => { const q = g.createLinearGradient(0, 200, 512, 500); q.addColorStop(0.3, "rgba(255,255,255,0)"); q.addColorStop(0.42, "rgba(255,255,255,.55)"); q.addColorStop(0.55, "rgba(255,255,255,.25)"); q.addColorStop(0.56, "rgba(255,255,255,0)"); g.fillStyle = q; g.fillRect(0, 0, 512, 1024); });
  const gl = add(flat(sw, shh, 66), basic({ map: gt, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), 0, 0, f + 2.4);
  const lg = tex(await img("assets/img/logo.png")); add(new THREE.CircleGeometry(196, 64), basic({ map: lg }), 0, -40, -f - 2, 1);
  add(new THREE.ExtrudeGeometry(rr(228, 236, 54), { depth: 10, bevelEnabled: true, bevelThickness: 5, bevelSize: 4, bevelSegments: 4 }), std({ color: 0x2a303b, metalness: 0.7, roughness: 0.25 }), 150, h / 2 - 160, -f, 1);
  for (const [x, y] of [[100, 105], [100, 215], [200, 160]]) for (const [r, d, m, z] of [[46, 22, rim, 20], [38, 24, std({ color: 0x08080b, metalness: 0.3, roughness: 0.08 }), 21], [14, 25, std({ color: 0x27406e, metalness: 0.6, roughness: 0.1 }), 22]]) { const q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d, 48), m); q.rotation.x = Math.PI / 2; q.position.set(w / 2 - x, h / 2 - y, -f - z); G.add(q); }
  // ---- kereta terbang masuk skrin + cincin ----
  const cars = await Promise.all(K.cars.map(async ([n, t, s]) => { const i = await img(`assets/stk/${n}.webp`), m = new THREE.Mesh(new THREE.PlaneGeometry(640, (640 * i.height) / i.width), basic({ map: tex(i), transparent: true, depthWrite: false, depthTest: false })); m.renderOrder = 5; sc.add(m); const r = new THREE.Mesh(new THREE.RingGeometry(0.86, 1, 64), basic({ color: YL, transparent: true, depthWrite: false, depthTest: false })); r.renderOrder = 4; sc.add(r); return { m, r, t, s }; }));
  // ---- skrin ----
  const F = {}, get = (i) => F[i] || (F[i] = img(`assets/mula/${String(i).padStart(4, "0")}.jpg`).then((im) => (F[i].im = im))); let shown = -1;
  function paint(i) { const im = F[i].im; if (!im || shown === i) return; shown = i; const bh = Math.round((cv.width * bar) / sw), k = cv.width / 618; cx.fillStyle = "#0c0c0d"; cx.fillRect(0, 0, cv.width, cv.height); cx.drawImage(im, 0, bh, cv.width, (cv.width * im.height) / im.width);
    cx.save(); cx.scale(k, k); const W = 618, b = bh / k; cx.fillStyle = "#fff"; cx.font = "700 21px MontserratBB"; cx.textBaseline = "middle"; cx.fillText("10:00", 54, b / 2 + 3); cx.beginPath(); cx.arc(W / 2, b / 2 + 1, 10, 0, 7); cx.fillStyle = "#000"; cx.fill(); cx.fillStyle = "#fff"; for (let q = 0; q < 4; q++) cx.fillRect(W - 118 + q * 7, b / 2 + 9 - (6 + q * 4), 5, 6 + q * 4); cx.strokeStyle = "#fff"; cx.lineWidth = 2; cx.strokeRect(W - 82, b / 2 - 6, 28, 14); cx.fillRect(W - 79, b / 2 - 3, 20, 8); cx.restore(); st.needsUpdate = true; }
  const S0 = 0.7, CY = 846, S1 = 1080 / sw, tp = K.end - 0.52; // akhir: skrin selebar 1080, laman (tanpa bar status) bermula di y = 0
  const Y1 = 960 - (h / 2 - bez - bar) * S1;
  function draw(t) {
    const a = cl((t - K.go) / 1.15), u = E.out(a), v = E.io(cl((t - tp) / (K.end - 0.03 - tp))), z = E.in3(cl((t - tp) / (K.end - 0.03 - tp)));
    let pop = 0; for (const c of cars) { const q = t - c.t - K.fly; if (q > 0 && q < 0.25) pop = Math.max(pop, Math.sin((q / 0.25) * Math.PI)); }
    const live = (1 - v) * cl((t - K.go - 0.8) / 0.4), s = lerp(lerp(0.2, S0, E.back(a)) * (1 + 0.045 * pop), S1, z);
    G.scale.setScalar(s); G.rotation.set((0.05 + 0.02 * Math.sin(t * 2)) * (1 - v), (-(1 - u) * Math.PI * 4 + 0.22 * Math.sin((t - K.go - 1.1) * 2.1) * live) * (1 - v), (0.03 * Math.sin(t * 1.6) * live + (1 - u) * 0.3) * (1 - v));
    G.position.set(0, lerp(960 - CY + 10 * Math.sin(t * 3) * live, Y1, z), lerp((1 - u) * -2600, 0, v) - f * s * v);
    sh.scale.setScalar(0.4 + 0.6 * u); sh.position.z = G.position.z; sh.material.opacity = 1 - v;
    cam.position.set(lerp(-260, 0, u) * (1 - v), lerp(300, 0, v), lerp(D * 0.94, D, v)); cam.lookAt(0, lerp(26, 0, v), 0);
    gd.position.y = GY - 700 * E.in3(v); gd.material.opacity = 1 - cl((v - 0.6) / 0.35);
    gl.material.opacity = Math.min(0.5, Math.abs(Math.sin(G.rotation.y)) * 1.3) * (1 - v); gt.offset.x = -Math.sin(G.rotation.y) * 0.7;
    for (const c of cars) { const q = (t - c.t) / K.fly, on = q > 0 && q < 1; c.m.visible = on; if (on) { const e = Math.pow(q, 1.7), x = lerp(c.s * 1500, 0, E.out(q)), y = lerp(-250, G.position.y, e) + Math.sin(q * Math.PI) * 330; c.m.position.set(x, y, lerp(900, 60, e)); c.m.scale.setScalar(lerp(1.05, 0.2, e)); c.m.rotation.z = c.s * lerp(-0.1, 0.5, e); c.m.material.opacity = 1 - cl((q - 0.9) / 0.1); }
      const p = (t - c.t - K.fly) / 0.32; c.r.visible = p > 0 && p < 1; if (c.r.visible) { c.r.position.set(0, G.position.y, 80); c.r.scale.setScalar(60 + 330 * E.out(p)); c.r.material.opacity = 1 - p; } }
    R.render(sc, cam);
  }
  return { render(t, wait) { if (t < K.go - 0.05 || t > K.end + 0.3) return; const i = Math.max(0, Math.min(K.frames - 1, Math.round((t - K.go) * 30))), p = get(i); for (const j of Object.keys(F)) if (Math.abs(j - i) > 40) delete F[j]; if (F[i].im) { paint(i); draw(t); } else { const q = p.then(() => { paint(i); draw(t); }); if (wait) wait(q); return q; } } };
}
