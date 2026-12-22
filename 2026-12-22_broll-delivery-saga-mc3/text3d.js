import * as THREE from "./lib/three.module.js";
// ---------- masa ----------
export const DROP = 1.801, BEAT = 8.3479 / 16;
export const B = (n) => DROP + n * BEAT;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const back = (x) => { x = clamp(x); const c = 1.9, d = c + 1; return 1 + d * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const outC = (x) => 1 - Math.pow(1 - clamp(x), 3);
const inC = (x) => Math.pow(clamp(x), 3);

function toShape(o) {
  const s = new THREE.Shape(o.p.map((q) => new THREE.Vector2(q[0], q[1])));
  for (const h of o.h) s.holes.push(new THREE.Path(h.map((q) => new THREE.Vector2(q[0], q[1]))));
  return s;
}
function envTex(renderer, warm) {
  // studio softbox env (dilukis sendiri, tiada fail luar)
  const c = document.createElement("canvas"); c.width = 1024; c.height = 512; const g = c.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.42, "#b9bcc4"); gr.addColorStop(0.5, "#5a5c63"); gr.addColorStop(0.62, "#2c2b2e"); gr.addColorStop(1, warm ? "#5c4a2c" : "#3a3a40");
  g.fillStyle = gr; g.fillRect(0, 0, 1024, 512); g.fillStyle = "#fff";
  for (const [x, y, w, h] of [[90, 70, 170, 120], [430, 40, 90, 200], [700, 90, 210, 90]]) g.fillRect(x, y, w, h);
  g.fillStyle = "#0c0c10"; for (const x of [300, 590, 960]) g.fillRect(x, 0, 46, 512);
  const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace;
  const p = new THREE.PMREMGenerator(renderer); return p.fromEquirectangular(t).texture;
}

export async function create(canvas) {
  const [glyphs, logo, track] = await Promise.all(["assets/glyphs.json", "assets/logo.json", "assets/track.json"].map((u) => fetch(u).then((r) => r.json())));
  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.setClearColor(0, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene(); scene.environment = envTex(renderer, true);
  // 1 unit = 1 px pada z=0
  const fov = 34, D = 960 / Math.tan((fov / 2) * Math.PI / 180);
  const cam = new THREE.PerspectiveCamera(fov, 1080 / 1920, 10, 12000); cam.position.set(0, 0, D);
  const key = new THREE.DirectionalLight(0xfff1d8, 2.6); key.position.set(-700, 1100, 1500); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -800, right: 800, top: 1000, bottom: -1000, near: 100, far: 4500 }); key.shadow.bias = -0.0006; key.shadow.normalBias = 1.2; key.shadow.radius = 4;
  scene.add(key); const rim = new THREE.DirectionalLight(0xcfe0ff, 1.4); rim.position.set(900, -300, 700); scene.add(rim);
  const M = {
    white: [new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.3, metalness: 0.05 }), new THREE.MeshStandardMaterial({ color: 0x5d616b, roughness: 0.4, metalness: 0.5 })],
    gold: [new THREE.MeshStandardMaterial({ color: 0xffbe32, roughness: 0.24, metalness: 0.42 }), new THREE.MeshStandardMaterial({ color: 0x8f5606, roughness: 0.4, metalness: 0.55 })],
    lgold: [new THREE.MeshStandardMaterial({ color: 0xcf9a45, roughness: 0.36, metalness: 0.6, envMapIntensity: 0.85 }), new THREE.MeshStandardMaterial({ color: 0x9a6d28, roughness: 0.35, metalness: 0.8 })],
    ldark: [new THREE.MeshStandardMaterial({ color: 0x14151b, roughness: 0.55, metalness: 0.15, envMapIntensity: 0.55 }), new THREE.MeshStandardMaterial({ color: 0x2b2d36, roughness: 0.35, metalness: 0.7 })],
  };
  const cache = {};
  function geo(ch, size, depth) {
    const k = ch + size + "_" + depth; if (cache[k]) return cache[k];
    const g = new THREE.ExtrudeGeometry(glyphs.g[ch].s.map(toShape), { depth: depth / size, bevelEnabled: true, bevelThickness: 0.022, bevelSize: 0.014, bevelSegments: 3, curveSegments: 1 });
    g.scale(size, size, size); g.translate((-glyphs.g[ch].w * size) / 2, (-glyphs.cap * size) / 2, -depth / 2); return (cache[k] = g);
  }
  // satu baris perkataan 3D
  function word(txt, { size, depth = size * 0.34, mat = "white", track: tr = 0.03 }) {
    const G = new THREE.Group(); const w = [...txt].reduce((a, c) => a + glyphs.g[c].w * size + tr * size, -tr * size); let x = -w / 2; G.userData.letters = [];
    for (const c of txt) {
      const cw = glyphs.g[c].w * size;
      if (c !== " ") { const m = new THREE.Mesh(geo(c, size, depth), M[mat]); m.castShadow = m.receiveShadow = true; m.position.x = x + cw / 2; m.userData.x = m.position.x; G.add(m); G.userData.letters.push(m); }
      x += cw + tr * size;
    }
    G.userData.w = w; return G;
  }
  // ---------- blok teks: [mula, tamat, y px dari atas, condong, baris[]] ----------
  const blocks = [];
  function block({ id, t0, t1, y, x = 0, rot = [0, 0, 0], lines, trackId, exit = "fly" }) {
    const G = new THREE.Group(); let yy = 0;
    lines.forEach((l, i) => { const W = word(l.t, l); W.position.y = yy - (glyphs.cap * l.size) / 2; yy -= glyphs.cap * l.size + (l.gap ?? 34); W.userData.at = l.at; G.add(W); });
    G.children.forEach((c) => (c.position.y -= yy / 2)); G.visible = false; scene.add(G); blocks.push({ G, t0, t1, y, x, rot, trackId, exit, id });
  }
  block({ id: "hook", t0: 0.0, t1: DROP - 0.02, y: 620, rot: [0.06, -0.2, 0.05], exit: "through", lines: [{ t: "DELIVERY", size: 262, mat: "white", at: -0.12 }, { t: "DAY", size: 440, mat: "gold", at: 0.26 }] });
  block({ id: "saga", t0: B(0), t1: B(3.75), y: 470, rot: [0.05, 0.24, -0.05], trackId: "4090", lines: [{ t: "PROTON", size: 250, at: 0.02 }, { t: "SAGA", size: 400, at: BEAT * 1 }] });
  block({ id: "mc3", t0: B(8.3), t1: B(11.75), y: 430, rot: [0.04, -0.22, 0.04], trackId: "4084", lines: [{ t: "MC3", size: 470, mat: "gold", at: 0.25 }] });
  block({ id: "exec", t0: B(16), t1: B(19.75), y: 450, x: -55, rot: [0.05, 0.2, 0.03], trackId: "4088", lines: [{ t: "1.5", size: 420, mat: "gold", at: 0.05 }, { t: "EXECUTIVE", size: 212, at: BEAT * 1 }] });
  block({ id: "stock", t0: B(36), t1: B(39.75), y: 480, rot: [0.05, -0.2, 0.04], trackId: "4067", lines: [{ t: "READY", size: 300, at: 0.02 }, { t: "STOCK", size: 330, mat: "gold", at: BEAT * 1 }] });

  block({ id: "deliv", t0: B(40.4), t1: B(47.7), y: 430, rot: [0.05, 0.16, -0.03], exit: "through", lines: [{ t: "DELIVERY", size: 218, at: 0.02 }, { t: "DAY", size: 330, mat: "gold", at: BEAT * 0.6 }] });

  // ---------- logo 3D ----------
  const L = new THREE.Group(); scene.add(L); L.visible = false; const LS = 0.8, parts = [];
  logo.forEach((o) => {
    const thick = { mark: 62, salam: 34, auto: 14, tag: 5 }[o.g]; const bev = { mark: 4, salam: 2.6, auto: 1, tag: 0.35 }[o.g];
    const fl = (p) => p.map((q) => [(q[0] - 627) * LS, -(q[1] - 627) * LS]);
    const g = new THREE.ExtrudeGeometry(toShape({ p: fl(o.p), h: o.h.map(fl) }), { depth: thick, bevelEnabled: true, bevelThickness: bev, bevelSize: bev * 0.5, bevelOffset: -bev * 0.5, bevelSegments: 3, curveSegments: 1 });
    const bb = (g.computeBoundingBox(), g.boundingBox); const cx = (bb.min.x + bb.max.x) / 2, cy = (bb.min.y + bb.max.y) / 2; g.translate(-cx, -cy, 0);
    const m = new THREE.Mesh(g, M[o.c === "gold" ? "lgold" : "ldark"]); m.castShadow = o.g === "mark" || o.g === "salam"; m.receiveShadow = o.g === "mark"; m.position.set(cx, cy, 0); m.userData = { cx, cy, g: o.g, x: o.x }; L.add(m); parts.push(m);
  });
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(4000, 5000), new THREE.ShadowMaterial({ opacity: 0.17 })); wall.receiveShadow = true; wall.position.z = -30; wall.visible = false; scene.add(wall);
  const T_END = B(48);

  function render(t) {
    for (const b of blocks) {
      const on = t >= b.t0 && t < b.t1 + 0.02; b.G.visible = on; if (!on) continue;
      const k = (t - b.t0) / (b.t1 - b.t0); let ox = 0, oy = 0, rz = 0, sc = 1;
      const tr = b.trackId && track[b.trackId];
      if (tr) { const f = clamp((t - tr.t0) * 30, 0, tr.x.length - 1), i = Math.floor(f), u = f - i, j = Math.min(i + 1, tr.x.length - 1); const mix = (a) => a[i] * (1 - u) + a[j] * u; ox = mix(tr.x); oy = mix(tr.y); }
      b.G.position.set(b.x + ox, 960 - b.y + oy, 0); b.G.rotation.set(b.rot[0], b.rot[1] * (1 - 1.5 * k), b.rot[2] + rz); sc = 1 + 0.05 * k;
      const ex = inC((t - (b.t1 - 0.2)) / 0.2);
      if (b.exit === "through") { b.G.position.z = ex * 1500; b.G.position.y += ex * 60; } else { b.G.position.z = ex * 900; b.G.position.x += ex * (b.rot[1] > 0 ? 700 : -700); }
      b.G.scale.setScalar(sc);
      for (const W of b.G.children) W.userData.letters.forEach((m, i) => {
        const p = (t - b.t0 - W.userData.at - i * 0.035) / 0.34, e = back(p); m.visible = p > 0;
        m.rotation.x = (1 - e) * -1.9; m.rotation.y = (1 - outC(p)) * 0.7; m.position.y = (1 - e) * -120; m.position.z = (1 - outC(p)) * 320; m.scale.setScalar(Math.max(0.001, 0.25 + 0.75 * e));
      });
    }
    const on = t >= T_END - 0.02; L.visible = wall.visible = on; key.intensity = on ? 1.9 : 2.6; key.position.set(...(on ? [-300, 620, 1900] : [-700, 1100, 1500]));
    if (on) {
      const u = t - T_END; const sp = outC(u / 1.5);
      L.position.set(0, 210, 0); L.rotation.set(0.10 * (1 - sp) + 0.03 * Math.sin(u * 1.1), -1.15 * (1 - sp) + 0.17 * Math.sin((u - 1.5) * 1.05) * clamp((u - 1.0) / 1), 0); L.scale.setScalar(1.0 + 0.012 * u);
      for (const m of parts) {
        const d = m.userData; const at = d.g === "mark" ? (d.x / 1254) * 0.28 : d.g === "salam" ? BEAT * 1 + (d.x / 1254) * 0.3 : d.g === "auto" ? BEAT * 2 + (d.x / 1254) * 0.22 : BEAT * 2.6 + (d.x / 1254) * 0.3;
        const p = (u - at) / 0.42, e = back(p), o = outC(p); m.visible = p > 0;
        m.position.set(d.cx, d.cy + (d.g === "mark" ? 0 : (1 - e) * -60), (1 - o) * (d.g === "mark" ? 700 : 260)); m.rotation.x = d.g === "mark" ? 0 : (1 - e) * -1.4; m.rotation.y = d.g === "mark" ? (1 - o) * 1.2 : 0;
      }
    }
    renderer.render(scene, cam);
  }
  return { render };
}
