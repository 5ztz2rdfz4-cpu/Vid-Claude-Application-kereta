import * as THREE from "./lib/three.module.js";
// Telefon 3D untuk pembukaan sahaja. 1 unit = 1 px pada z = 0, supaya bingkai akhir sama tepat dengan telefon 2D.
export const PH = { w: 600, h: 1315, bez: 12, bar: 44, top: 440 };
const cl = (x) => Math.min(1, Math.max(0, x)), lerp = (a, b, u) => a + (b - a) * u;
const E = { out: (x) => 1 - Math.pow(1 - x, 3), io: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), sin: (x) => 0.5 - Math.cos(Math.PI * x) / 2, back: (x) => 1 + 2.4 * Math.pow(x - 1, 3) + 1.4 * Math.pow(x - 1, 2) };
function rr(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5); return s; }
function flat(w, h, r) { const g = new THREE.ShapeGeometry(rr(w, h, r), 24), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5); return g; }
function env(renderer) {
  const c = document.createElement("canvas"); c.width = 1024; c.height = 512; const g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#fff3da"); gr.addColorStop(0.4, "#8d7a58"); gr.addColorStop(0.52, "#2a2620"); gr.addColorStop(1, "#4b3819"); g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  g.fillStyle = "#fff"; for (const [x, y, w, h] of [[70, 60, 150, 200], [400, 30, 70, 300], [660, 80, 190, 120], [900, 40, 40, 330]]) g.fillRect(x, y, w, h);
  g.fillStyle = "#08080a"; for (const x of [250, 330, 540, 610]) g.fillRect(x, 0, 40, 512);
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return new THREE.PMREMGenerator(renderer).fromEquirectangular(t).texture;
}
const img = (u) => { const i = new Image(); i.src = u; return i.decode().then(() => i); };

export async function create(canvas, K) {           // K: {open, badge, end, frames}
  const R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(1080, 1920, false); R.setClearColor(0, 0); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
  const scene = new THREE.Scene(); scene.environment = env(R);
  const fov = 30, D = 960 / Math.tan((fov / 2) * Math.PI / 180), cam = new THREE.PerspectiveCamera(fov, 1080 / 1920, 50, 9000); cam.position.z = D;
  const k1 = new THREE.DirectionalLight(0xfff0d2, 2.4); k1.position.set(-700, 900, 1300); scene.add(k1); const k2 = new THREE.DirectionalLight(0xffc65c, 1.6); k2.position.set(900, 200, 500); scene.add(k2);
  const { w, h, bez, bar } = PH, dep = 52, bv = 9, G = new THREE.Group(); scene.add(G);
  const std = (o) => new THREE.MeshStandardMaterial(o);
  // badan: rangka emas, kaca belakang arang
  const bodyG = new THREE.ExtrudeGeometry(rr(w - bv * 2, h - bv * 2, 76), { depth: dep - bv * 2, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 5, curveSegments: 20 }); bodyG.translate(0, 0, -(dep - bv * 2) / 2);
  G.add(new THREE.Mesh(bodyG, std({ color: 0xd9ab55, metalness: 1, roughness: 0.2 })));
  const f = dep / 2, add = (geo, mat, x, y, z, back) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); if (back) m.rotation.y = Math.PI; G.add(m); return m; };
  add(flat(w - 9, h - 9, 80), new THREE.MeshBasicMaterial({ color: 0x050506, toneMapped: false }), 0, 0, f + 0.4);
  add(flat(w - 9, h - 9, 80), std({ color: 0x33373f, metalness: 0.5, roughness: 0.28 }), 0, 0, -f - 0.4, 1);
  // skrin: kanvas = bar status + bingkai rakaman laman web sebenar
  const sw = w - bez * 2, sh = h - bez * 2, cv = document.createElement("canvas"); cv.width = 618; cv.height = Math.round(618 * sh / sw); const cx = cv.getContext("2d"), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.generateMipmaps = true; tex.minFilter = THREE.LinearMipmapLinearFilter;
  add(flat(sw, sh, 68), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }), 0, 0, f + 1.2);
  // kilauan kaca
  const gc = document.createElement("canvas"); gc.width = 512; gc.height = 1024; const gg = gc.getContext("2d"), gl = gg.createLinearGradient(0, 200, 512, 500); gl.addColorStop(0.30, "rgba(255,255,255,0)"); gl.addColorStop(0.42, "rgba(255,255,255,.55)"); gl.addColorStop(0.55, "rgba(255,255,255,.25)"); gl.addColorStop(0.56, "rgba(255,255,255,0)"); gg.fillStyle = gl; gg.fillRect(0, 0, 512, 1024);
  const gt = new THREE.CanvasTexture(gc); const glare = add(flat(sw, sh, 68), new THREE.MeshBasicMaterial({ map: gt, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }), 0, 0, f + 2);
  // belakang: logo SA + kamera
  const lt = new THREE.Texture(await img("assets/logo/mark_ondark.png")); lt.colorSpace = THREE.SRGBColorSpace; lt.needsUpdate = true; lt.anisotropy = 8;
  add(new THREE.PlaneGeometry(330, 330 * lt.image.height / lt.image.width), new THREE.MeshBasicMaterial({ map: lt, transparent: true, toneMapped: false }), 0, -30, -f - 2, 1);
  const cb = new THREE.ExtrudeGeometry(rr(228, 236, 54), { depth: 10, bevelEnabled: true, bevelThickness: 5, bevelSize: 4, bevelSegments: 4 }); add(cb, std({ color: 0x2a2d33, metalness: 0.7, roughness: 0.25 }), 150, h / 2 - 160, -f, 1);
  for (const [x, y] of [[100, 105], [100, 215], [200, 160]]) { const X = w / 2 - x, Y = h / 2 - y; const cyl = (r, d, m, z) => { const q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d, 48), m); q.rotation.x = Math.PI / 2; q.position.set(X - 0, Y, z); G.add(q); }; cyl(46, 22, std({ color: 0xd9ab55, metalness: 1, roughness: 0.2 }), -f - 20); cyl(38, 24, std({ color: 0x08080b, metalness: 0.3, roughness: 0.08 }), -f - 21); cyl(14, 25, std({ color: 0x27406e, metalness: 0.6, roughness: 0.1 }), -f - 22); }
  // pentas pusing
  const P = new THREE.Group(); scene.add(P); const disc = (r, hh, m, y) => { const q = new THREE.Mesh(new THREE.CylinderGeometry(r, r, hh, 120), m); q.position.y = y; P.add(q); };
  disc(360, 26, std({ color: 0x17181c, metalness: 0.75, roughness: 0.3 }), -13); const gm = std({ color: 0xffc65c, metalness: 0.9, roughness: 0.22, emissive: 0x9a6410, emissiveIntensity: 0.9 });
  for (const [r, y, q] of [[360, 0, 5], [300, 1, 2.5], [430, -28, 3]]) { const m = new THREE.Mesh(new THREE.TorusGeometry(r, q, 12, 160), gm); m.rotation.x = Math.PI / 2; m.position.y = y; P.add(m); }
  // ---------- gerakan ----------
  const o = K.open, b = K.badge, e = K.end, S0 = 0.615, CY = 872, TP = Math.PI * 2;
  const keys = [ // t, y tengah, skala, rx, ry, rz, ease menuju kunci ini
    [o - 0.1, CY + 60, 0.44, 0.10, -Math.PI - 0.55, 0.0], [o + 1.5, CY, S0, 0.03, -0.42, 0.02, "out"], [(o + 1.5 + b - 1.5) / 2, CY - 4, S0 * 1.02, 0.02, 0.30, -0.01, "sin"], [b - 0.45, CY, S0, 0.03, -0.30, 0.015, "sin"], [b + 0.62, CY + 42, S0 * 0.9, 0.0, TP - 0.12, 0, "io"], [e - 0.02, PH.top + h / 2, 1, 0, TP, 0, "io"], [e + 1, PH.top + h / 2, 1, 0, TP, 0, "io"]];
  const frames = {}; const get = (i) => frames[i] || (frames[i] = img(`assets/intro/${String(i).padStart(4, "0")}.jpg`).then((im) => (frames[i].im = im)));
  let shown = -1;
  function paint(i) { const im = frames[i].im; if (!im || shown === i) return; shown = i; const bh = Math.round(cv.width * bar / sw); cx.fillStyle = "#16181c"; cx.fillRect(0, 0, cv.width, cv.height); cx.drawImage(im, 0, bh, cv.width, cv.height - bh);
    cx.fillStyle = "#fff"; cx.font = "700 21px Montserrat"; cx.textBaseline = "middle"; cx.fillText("10:00", 54, bh / 2 + 3); cx.beginPath(); cx.arc(cv.width / 2, bh / 2 + 1, 10, 0, 7); cx.fillStyle = "#000"; cx.fill();
    cx.fillStyle = "#fff"; for (let q = 0; q < 4; q++) cx.fillRect(cv.width - 118 + q * 7, bh / 2 + 9 - (6 + q * 4), 5, 6 + q * 4); cx.strokeStyle = "#fff"; cx.lineWidth = 2; cx.strokeRect(cv.width - 82, bh / 2 - 6, 28, 14); cx.fillRect(cv.width - 79, bh / 2 - 3, 20, 8); cx.fillRect(cv.width - 52, bh / 2 - 2, 3, 6); tex.needsUpdate = true; }
  function draw(t) {
    let i = 1; while (i < keys.length - 1 && t > keys[i][0]) i++; const a = keys[i - 1], z = keys[i], u = E[z[6]](cl((t - a[0]) / (z[0] - a[0]))), v = (n) => lerp(a[n], z[n], u), out = E.io(cl((t - b - 0.62) / (e - 0.05 - b - 0.62)));
    const fl = (1 - out) * cl(t - o - 1), sc = v(2); G.scale.setScalar(sc); G.rotation.set(v(3) + 0.02 * Math.sin(t * 1.3) * fl, v(4), v(5)); G.position.set(0, 960 - v(1) + 7 * Math.sin(t * 1.7) * fl, -f * sc * out);
    P.position.set(0, 960 - (CY + (h / 2) * S0 + 14) - out * 700, 0); P.rotation.y = t * 0.5;
    const s = Math.sin(v(4)); glare.material.opacity = Math.min(0.5, Math.abs(s) * 1.1) * (1 - out); gt.offset.x = -s * 0.7;
    R.render(scene, cam);
  }
  return { render(t, wait) { if (t < o - 0.15 || t > e + 0.45) return; const i = Math.max(0, Math.min(K.frames - 1, Math.round((t - o - K.lag) * 30))); const p = get(i); if (p && frames[i].im) { paint(i); draw(t); } else { const q = frames[i].then(() => { paint(i); draw(t); }); if (wait) wait(q); return q; } for (const j of Object.keys(frames)) if (Math.abs(j - i) > 40) delete frames[j]; } };
}
