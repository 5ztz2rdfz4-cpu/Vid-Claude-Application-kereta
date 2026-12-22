import * as THREE from "./lib/three.module.js";
const BEAT = 60 / 98, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const outC = (x) => 1 - Math.pow(1 - clamp(x), 3), outQ = (x) => 1 - Math.pow(1 - clamp(x), 5);
const back = (x, c = 1.6) => { x = clamp(x); const d = c + 1; return 1 + d * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const V = (q) => new THREE.Vector2(q[0], q[1]);
const shape = (o, f) => { const s = new THREE.Shape(o.p.map((q) => V(f(q)))); for (const h of o.h) s.holes.push(new THREE.Path(h.map((q) => V(f(q))))); return s; };
function envTex(r) {
  const c = document.createElement("canvas"); c.width = 1024; c.height = 512; const g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 512); [[0, "#f4f8ff"], [0.3, "#aeb9cc"], [0.47, "#4a5568"], [0.5, "#11151d"], [0.62, "#1a2030"], [0.8, "#3b4a66"], [1, "#0b0e14"]].forEach(([p, q]) => gr.addColorStop(p, q));
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 512); g.fillStyle = "#fff"; for (const [x, y, w, h] of [[60, 60, 190, 110], [400, 20, 80, 210], [560, 110, 36, 220], [690, 70, 230, 100]]) g.fillRect(x, y, w, h);
  g.fillStyle = "#05070b"; for (const x of [290, 510, 640, 960]) g.fillRect(x, 0, 40, 512); g.fillStyle = "#3f8cff"; g.fillRect(0, 300, 1024, 10);
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; return new THREE.PMREMGenerator(r).fromEquirectangular(t).texture;
}
export async function create(canvas) {
  const [L, G] = await Promise.all(["assets/logo.json", "assets/glyphs.json"].map((u) => fetch(u).then((r) => r.json())));
  const tex = await new THREE.TextureLoader().loadAsync("assets/emblem.png"); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  R.setPixelRatio(1); R.setClearColor(0, 0); R.toneMapping = THREE.ACESFilmicToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap;
  const sc = new THREE.Scene(); sc.environment = envTex(R);
  const key = new THREE.DirectionalLight(0xffffff, 2.2); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -900, right: 900, top: 900, bottom: -900, near: 50, far: 5000 }); key.shadow.bias = -0.0006; key.shadow.normalBias = 1.2; key.shadow.radius = 5; sc.add(key, key.target);
  const rim = new THREE.DirectionalLight(0x5aa0ff, 2.4); rim.position.set(900, 200, -300); sc.add(rim);
  const chrome = (c, r, e = 1) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 1, envMapIntensity: e });
  // ---------- emblem: gelang (lathe) + harimau + cakera gelap
  const E = new THREE.Group(); sc.add(E);
  { const o = L.R, i = 291, d = 46, P = [[i, -d / 2], [i, d * 0.12], [i + 9, d * 0.42], [i + 20, d * 0.56], [o - 16, d * 0.5], [o - 5, d * 0.3], [o, 0], [o, -d / 2], [i, -d / 2]].map(V); const g = new THREE.LatheGeometry(P, 160); g.rotateX(Math.PI / 2); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0xe9edf4, roughness: 0.16, metalness: 1, envMapIntensity: 1.35, side: THREE.DoubleSide })); m.castShadow = true; E.add(m);
    const f = (q) => [q[0] - L.cx, -(q[1] - L.cy)];
    for (const t of L.tiger) { const g2 = new THREE.ExtrudeGeometry(shape(t, f), { depth: 26, bevelEnabled: true, bevelThickness: 5, bevelSize: 3, bevelOffset: -3, bevelSegments: 4, curveSegments: 1 });
      const p = g2.attributes.position, uv = g2.attributes.uv; for (let k = 0; k < p.count; k++) uv.setXY(k, (p.getX(k) + 345) / 690, 1 - (345 - p.getY(k)) / 690);
      const fm = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.24, metalness: 0.6, envMapIntensity: 1.7, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.22 }); const me = new THREE.Mesh(g2, [fm, chrome(0xaab4c4, 0.22, 1.2)]); me.position.z = -4; me.castShadow = me.receiveShadow = true; E.add(me); }
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(i + 2, i + 2, 16, 96), new THREE.MeshStandardMaterial({ color: 0x07090e, roughness: 0.18, metalness: 0.35, envMapIntensity: 0.55 })); disc.rotation.x = Math.PI / 2; disc.position.z = -14; disc.receiveShadow = true; E.add(disc); }
  // ---------- warna gradien ikut tinggi (krom huruf)
  const grad = (g, stops) => { g.computeBoundingBox(); const { min, max } = g.boundingBox, p = g.attributes.position, c = new Float32Array(p.count * 3), a = new THREE.Color(), b = new THREE.Color(); for (let k = 0; k < p.count; k++) { const u = clamp((p.getY(k) - min.y) / (max.y - min.y)); let j = 0; while (j < stops.length - 2 && u > stops[j + 1][0]) j++; const w = clamp((u - stops[j][0]) / (stops[j + 1][0] - stops[j][0])); a.set(stops[j][1]).lerp(b.set(stops[j + 1][1]), w); c.set([a.r, a.g, a.b], k * 3); } g.setAttribute("color", new THREE.BufferAttribute(c, 3)); return g; };
  const sideBlue = new THREE.MeshStandardMaterial({ color: 0x1450c8, roughness: 0.28, metalness: 0.75, envMapIntensity: 1.3, emissive: 0x06205c, emissiveIntensity: 0.7 });
  const front = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: 0.3, metalness: 0.15, envMapIntensity: 0.9, emissive: 0xe8f0ff, emissiveIntensity: 0.42 });
  const stops = [[0, "#8fa3c4"], [0.34, "#dfe7f3"], [0.5, "#ffffff"], [1, "#f3f7ff"]];
  // ---------- S70 (logo dibekalkan)
  const K = new THREE.Group(); sc.add(K); const big = L.s70.filter((o) => o.k === "big"), pro = L.s70.filter((o) => o.k === "proton"); const kL = [];
  const build = (arr, sca, depth, cx0, cy0, grp) => arr.map((o) => { const f = (q) => [(q[0] - cx0) * sca, -(q[1] - cy0) * sca]; const g = new THREE.ExtrudeGeometry(shape(o, f), { depth, bevelEnabled: true, bevelThickness: depth * 0.07 + 1, bevelSize: 3.4 * Math.min(1, depth / 60), bevelOffset: -2, bevelSegments: 3, curveSegments: 1 }); g.computeBoundingBox(); const b = g.boundingBox, x = (b.min.x + b.max.x) / 2, y = (b.min.y + b.max.y) / 2; g.translate(-x, -y, -depth / 2); grad(g, stops); const m = new THREE.Mesh(g, [front, sideBlue]); m.castShadow = m.receiveShadow = true; m.userData = { x, y }; grp.add(m); return m; });
  const s7 = build(big, 1.0, 150, 1685, 253, K), sp = build(pro, 0.44, 34, 639, 889, K);
  // ---------- NABIL AHNAF
  const N = new THREE.Group(); sc.add(N); const nm = []; { const size = 300, tr = 0.035, txt = "NABIL AHNAF"; const w = [...txt].reduce((a, c) => a + (c === " " ? 0.2 : G.g[c].w) * size + tr * size, -tr * size); let x = -w / 2;
    for (const c of txt) { const cw = (c === " " ? 0.2 : G.g[c].w) * size; if (c !== " ") { const g = new THREE.ExtrudeGeometry(G.g[c].s.map((o) => shape(o, (q) => q)), { depth: 0.36, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.012, bevelSegments: 3, curveSegments: 1 }); g.scale(size, size, size); g.translate(-G.g[c].w * size / 2, 0, -0.18 * size); grad(g, stops); const m = new THREE.Mesh(g, [front, sideBlue]); m.castShadow = m.receiveShadow = true; m.userData = { x: x + cw / 2 }; N.add(m); nm.push(m); } x += cw + tr * size; } N.userData.w = w; }
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), new THREE.ShadowMaterial({ opacity: 0.62 })); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; sc.add(ground);
  const cam = new THREE.PerspectiveCamera(30, 1, 10, 12000);
  const view = (w, h, fov, pos, look) => { R.setSize(w, h, false); cam.fov = fov; cam.aspect = w / h; cam.position.set(...pos); cam.lookAt(...look); cam.updateProjectionMatrix(); };
  const only = (g) => { E.visible = g === E; K.visible = g === K; N.visible = ground.visible = g === N; };
  return {
    info: { nameW: N.userData.w },
    // emblem pada sudut (darjah); jejari gelang ~ 400 px dalam 1000x1000
    emblem(a, tilt = 0) { only(E); const f = 24, D = 500 / Math.tan((f / 2) * Math.PI / 180) * (L.R / 400); view(1000, 1000, f, [0, 0, D], [0, 0, 0]); key.position.set(-700, 1000, 1500); R.toneMappingExposure = 1.15; E.rotation.set(tilt, a * Math.PI / 180, 0); R.render(sc, cam); },
    // S70: at = masa setiap huruf, t = saat
    s70(t, at, pat, yaw0, yaw1, dur) { only(K); const f = 30, D = 960 / Math.tan((f / 2) * Math.PI / 180); view(1080, 1920, f, [0, 0, D], [0, 0, 0]); key.position.set(-600, 900, 1600); R.toneMappingExposure = 1.2; const k = clamp(t / dur); K.rotation.set(0.05, yaw0 + (yaw1 - yaw0) * k, 0); K.scale.setScalar(1 + 0.05 * k);
      s7.forEach((m, i) => { const p = (t - at[i]) / 0.36, e = back(p, 1.3); m.visible = p > 0; m.position.set(m.userData.x, m.userData.y + (1 - outQ(p)) * 900, (1 - outC(p)) * 500); m.rotation.set((1 - e) * -1.2, (1 - e) * 0.9, 0); });
      sp.forEach((m, i) => { const p = (t - pat - i * 0.045) / 0.32, e = back(p); m.visible = p > 0; m.position.set(m.userData.x - 185, 205 + (1 - e) * 60, 40 + (1 - outC(p)) * 260); m.rotation.set((1 - e) * -1.5, 0, 0); m.scale.setScalar(0.3 + 0.7 * e); }); R.render(sc, cam); },
    // nama berdiri atas jalan, bayang jatuh ke jalan
    name(t, t0, st, yaw0, yaw1, dur) { only(N); const f = 26, D = 1.0 * N.userData.w / 2 / Math.tan((f / 2) * Math.PI / 180) * 1.18; const el = 0.20; view(1400, 900, f, [0, Math.sin(el) * D * 0.72 + 120, Math.cos(el) * D * 0.72], [0, 95, 0]); key.position.set(-500, 1000, 420); R.toneMappingExposure = 1.2; const k = clamp(t / dur); N.rotation.set(0, yaw0 + (yaw1 - yaw0) * k, 0);
      nm.forEach((m, i) => { const p = (t - t0 - i * st) / 0.34, e = back(p, 1.2); m.visible = p > 0; m.position.set(m.userData.x, (1 - outC(p)) * 420, 0); m.rotation.set((1 - e) * -0.9, (1 - e) * 0.8, 0); m.scale.set(1, 1 - 0.18 * Math.sin(clamp((p - 0.55) / 0.45) * Math.PI) * (p > 0.55 ? 1 : 0), 1); }); R.render(sc, cam); },
  };
}
