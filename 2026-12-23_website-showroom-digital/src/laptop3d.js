import * as THREE from "./lib/three.module.js";
// Komputer (laptop) 3D untuk pembukaan 16:9 sahaja. 1 unit = 1 px pada z = 0, supaya bingkai akhir sama tepat dengan skrin 2D.
export const PC = { w: 1184, h: 749, bez: 12, left: 684, top: 116 };   // kotak penutup (skrin + bezel) pada kedudukan 2D akhir
const cl = (x) => Math.min(1, Math.max(0, x)), lerp = (a, b, u) => a + (b - a) * u, PI = Math.PI;
const E = { out: (x) => 1 - Math.pow(1 - x, 3), io: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), sin: (x) => 0.5 - Math.cos(PI * x) / 2 };
function rr(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, PI / 2, PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, PI, PI * 1.5); return s; }
function flat(w, h, r) { const g = new THREE.ShapeGeometry(rr(w, h, r), 24), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5); return g; }
function slab(w, h, r, d, bv) { const g = new THREE.ExtrudeGeometry(rr(w - bv * 2, h - bv * 2, r), { depth: d - bv * 2, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 4, curveSegments: 16 }); g.translate(0, 0, -(d - bv * 2) / 2); return g; }
function env(renderer) {
  const c = document.createElement("canvas"); c.width = 1024; c.height = 512; const g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#fff3da"); gr.addColorStop(0.4, "#8d7a58"); gr.addColorStop(0.52, "#2a2620"); gr.addColorStop(1, "#4b3819"); g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  g.fillStyle = "#fff"; for (const [x, y, w, h] of [[70, 60, 150, 200], [400, 30, 70, 300], [660, 80, 190, 120], [900, 40, 40, 330]]) g.fillRect(x, y, w, h);
  g.fillStyle = "#08080a"; for (const x of [250, 330, 540, 610]) g.fillRect(x, 0, 40, 512);
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return new THREE.PMREMGenerator(renderer).fromEquirectangular(t).texture;
}
const img = (u) => { const i = new Image(); i.src = u; return i.decode().then(() => i); };

export async function create(canvas, K) {           // K: {open, badge, end, frames, lag}
  const R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(1920, 1080, false); R.setClearColor(0, 0); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
  const scene = new THREE.Scene(); scene.environment = env(R);
  const fov = 30, D = 540 / Math.tan((fov / 2) * PI / 180), cam = new THREE.PerspectiveCamera(fov, 1920 / 1080, 50, 9000); cam.position.z = D;
  const k1 = new THREE.DirectionalLight(0xfff0d2, 2.4); k1.position.set(-700, 900, 1300); scene.add(k1); const k2 = new THREE.DirectionalLight(0xffc65c, 1.6); k2.position.set(900, 300, 500); scene.add(k2);
  const { w, h, bez } = PC, LT = 20, BT = 34, BD = 780, std = (o) => new THREE.MeshStandardMaterial(o);
  const stage = new THREE.Group(), G = new THREE.Group(), I = new THREE.Group(), base = new THREE.Group(), lid = new THREE.Group(); scene.add(stage); stage.add(G); G.add(I); I.add(base, lid);
  const gold = std({ color: 0xd9ab55, metalness: 1, roughness: 0.2 }), char = std({ color: 0x33373f, metalness: 0.6, roughness: 0.3 }), blk = std({ color: 0x0d0e11, metalness: 0.4, roughness: 0.45 });
  // ---- tapak: rangka emas, dek arang, papan kekunci, pad jejari (engsel di y = 0, z = 0; depan = +z)
  const b0 = new THREE.Mesh(slab(w, BD, 34, BT, 7), gold); b0.rotation.x = -PI / 2; b0.position.set(0, -BT / 2 - 2, BD / 2); base.add(b0);
  const deck = new THREE.Mesh(flat(w - 14, BD - 14, 30), char); deck.rotation.x = -PI / 2; deck.position.set(0, -1.4, BD / 2); base.add(deck);
  const well = new THREE.Mesh(flat(1010, 372, 18), blk); well.rotation.x = -PI / 2; well.position.set(0, -0.6, 262); base.add(well);
  const pad = new THREE.Mesh(flat(400, 236, 18), std({ color: 0x474c56, metalness: 0.7, roughness: 0.22 })); pad.rotation.x = -PI / 2; pad.position.set(0, -0.6, 606); base.add(pad);
  { const rows = [14, 14, 13, 12], keyM = std({ color: 0x24272d, metalness: 0.35, roughness: 0.5 }), kg = slab(1, 1, 0.12, 9, 0.02), all = []; rows.forEach((n, r) => { const s = 990 / n; for (let i = 0; i < n; i++) all.push([-495 + s * (i + 0.5), 112 + r * 72, s - 9, 62]) }); for (const [x, ww] of [[-420, 140], [-262, 150], [0, 356], [262, 150], [420, 140]]) all.push([x, 112 + 4 * 72, ww, 62]);
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), keyM, all.length), ig = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xc9a25a }), all.length), m = new THREE.Matrix4(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion().setFromEuler(new THREE.Euler(-PI / 2, 0, 0));
    all.forEach(([x, z, a, b], i) => { im.setMatrixAt(i, m.compose(new THREE.Vector3(x, 3, z - 0), q, new THREE.Vector3(a, 8, b))); ig.setMatrixAt(i, m.compose(new THREE.Vector3(x, 7.4, z), q2, new THREE.Vector3(12, 12, 1))) }); base.add(im, ig); }
  // ---- penutup: engsel di bawah; skrin menghadap +z apabila tegak
  const add = (geo, mat, x, y, z, back) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); if (back) m.rotation.y = PI; lid.add(m); return m; }, f = LT / 2, cy = h / 2;
  add(slab(w, h, 24, LT, 5), gold, 0, cy, 0); add(flat(w - 7, h - 7, 23), new THREE.MeshBasicMaterial({ color: 0x050506, toneMapped: false }), 0, cy, f + 0.5); add(flat(w - 9, h - 9, 23), char, 0, cy, -f - 0.5, 1);
  const sw = w - bez * 2, sh = h - bez * 2, cv = document.createElement("canvas"); cv.width = sw; cv.height = sh; const cx = cv.getContext("2d"), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  add(flat(sw, sh, 13), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }), 0, cy, f + 1.4);
  const gc = document.createElement("canvas"); gc.width = 1024; gc.height = 512; const gg = gc.getContext("2d"), gl = gg.createLinearGradient(200, 0, 700, 512); gl.addColorStop(0.30, "rgba(255,255,255,0)"); gl.addColorStop(0.42, "rgba(255,255,255,.55)"); gl.addColorStop(0.55, "rgba(255,255,255,.25)"); gl.addColorStop(0.56, "rgba(255,255,255,0)"); gg.fillStyle = gl; gg.fillRect(0, 0, 1024, 512);
  const gt = new THREE.CanvasTexture(gc), glare = add(flat(sw, sh, 13), new THREE.MeshBasicMaterial({ map: gt, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }), 0, cy, f + 2.2);
  const lt = new THREE.Texture(await img("assets/logo/mark_ondark.png")); lt.colorSpace = THREE.SRGBColorSpace; lt.needsUpdate = true; lt.anisotropy = 8;
  add(new THREE.PlaneGeometry(470, 470 * lt.image.height / lt.image.width), new THREE.MeshBasicMaterial({ map: lt, transparent: true, toneMapped: false }), 0, cy, -f - 2, 1);
  // ---- pentas pusing
  const P = new THREE.Group(); stage.add(P); const pc = new THREE.Mesh(new THREE.CylinderGeometry(440, 440, 30, 140), std({ color: 0x17181c, metalness: 0.75, roughness: 0.3 })); pc.position.y = -15; P.add(pc);
  const gm = std({ color: 0xffc65c, metalness: 0.9, roughness: 0.22, emissive: 0x9a6410, emissiveIntensity: 0.9 }); for (const [r, y, q] of [[440, 0, 5], [515, -32, 3]]) { const m = new THREE.Mesh(new THREE.TorusGeometry(r, q, 12, 180), gm); m.rotation.x = PI / 2; m.position.y = y; P.add(m); }
  // ---------- gerakan ----------
  const o = K.open, b = K.badge, e = K.end, S0 = 0.585, TP = PI * 2, X1 = (K.left ?? PC.left) + w / 2 - 960, Y1 = 540 - (PC.top + h), FY = 540 - 782, TX = 0.17;
  const keys = [ // t, x, y lantai, skala, condong pentas, ry, bukaan penutup (0 tutup, 1 tegak), out, ease
    [o - 0.1, 0, FY - 40, 0.46, TX, -PI - 0.5, 0.03, 0], [o + 0.35, 0, FY, 0.53, TX, -PI + 0.35, 0.12, 0, "sin"], [o + 1.6, 0, FY, S0, TX, -0.42, 1, 0, "out"], [(o + b) / 2 + 0.2, 0, FY, S0 * 1.02, TX, 0.34, 1, 0, "sin"], [b - 0.45, 0, FY, S0, TX, -0.28, 1, 0, "sin"], [b + 0.62, 0, FY + 6, S0 * 0.97, TX * 0.8, TP - 0.1, 1, 0, "io"], [e - 0.02, X1, Y1, 1, 0, TP, 1, 1, "io"], [e + 1, X1, Y1, 1, 0, TP, 1, 1, "io"]];
  const frames = {}; const get = (i) => frames[i] || (frames[i] = img(`assets/intro/${String(i).padStart(4, "0")}.jpg`).then((im) => (frames[i].im = im)));
  let shown = -1; function paint(i) { const im = frames[i].im; if (!im || shown === i) return; shown = i; cx.drawImage(im, 0, 0, cv.width, cv.height); tex.needsUpdate = true; }
  function draw(t) {
    let i = 1; while (i < keys.length - 1 && t > keys[i][0]) i++; const a = keys[i - 1], z = keys[i], u = E[z[8]](cl((t - a[0]) / (z[0] - a[0]))), v = (n) => lerp(a[n], z[n], u), out = v(7), fl = (1 - out) * cl(t - o - 1.2), sc = v(3);
    stage.position.set(v(1), v(2) + 4 * Math.sin(t * 1.7) * fl, -(f + 1.4) * out); stage.rotation.x = v(4); G.rotation.y = v(5); G.scale.setScalar(sc); I.position.set(0, (BT + 4) * (1 - out), -BD / 2 * (1 - out));
    const op = v(6), tilt = -0.2 * (1 - out); lid.rotation.x = lerp(PI / 2 - 0.02, tilt, op); lid.position.y = lerp(f + 2, 0, cl(op * 4)); base.scale.set(1, 1, lerp(1, 0.03, out)); base.rotation.x = 0.16 * out;
    P.position.y = -out * 500; P.rotation.y = t * 0.5; const s = Math.sin(v(5)); glare.material.opacity = Math.min(0.45, Math.abs(s) * 0.9) * (1 - out); gt.offset.x = -s * 0.7;
    R.render(scene, cam);
  }
  return { render(t, wait) { if (t < o - 0.15 || t > e + 0.45) return; const i = Math.max(0, Math.min(K.frames - 1, Math.round((t - o - K.lag) * 30))); const p = get(i); if (p && frames[i].im) { paint(i); draw(t); } else { const q = frames[i].then(() => { paint(i); draw(t); }); if (wait) wait(q); return q; } for (const j of Object.keys(frames)) if (Math.abs(j - i) > 40) delete frames[j]; } };
}
