// "3:17 AM — Charminar ka order" : real-time three.js short. Every frame is a pure function of t.
import * as THREE from './three.module.js';
const W = 720, H = 1280, FPS = 30;
const TL = await (await fetch('timeline.json')).json();
await document.fonts.load('80px AB'); await document.fonts.load('80px AN');
const T = TL.T, WORDS = TL.W, BLACK = TL.BLACK, END = TL.END;
const wt = (line, rom, n = 0) => WORDS.filter(w => w.line === line && w.rom === rom)[n].t0;

const glc = document.getElementById('gl'), ov = document.getElementById('ov'), ctx = ov.getContext('2d');
const R = new THREE.WebGLRenderer({ canvas: glc, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
R.setPixelRatio(1); R.setSize(W, H, false);
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap;
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.25;
R.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x0a1222, 0.035);
scene.background = new THREE.Color(0x060a14);
const cam = new THREE.PerspectiveCamera(40, W / H, 0.05, 300);

// ---------- helpers ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
const L3 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
const nz = (t, s = 1) => Math.sin(t * 1.7 * s + 1.3) * 0.5 + Math.sin(t * 3.1 * s + 0.2) * 0.3 + Math.sin(t * 7.3 * s + 4.1) * 0.2;
const flick = (t, s = 1) => { const v = nz(t * 2.3, s); return v < -0.55 ? 0.15 : 0.85 + 0.15 * nz(t * 9, s); };
const grad = (() => { const d = new Uint8Array([40, 110, 190, 255]); const tx = new THREE.DataTexture(d, 4, 1, THREE.RedFormat); tx.minFilter = tx.magFilter = THREE.NearestFilter; tx.needsUpdate = true; return tx; })();
const toon = (c, o = {}) => new THREE.MeshToonMaterial({ color: c, gradientMap: grad, ...o });
const std = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.9, metalness: 0, ...o });
const basic = (c, o = {}) => new THREE.MeshBasicMaterial({ color: c, ...o });
function mesh(g, m, p = [0, 0, 0], parent, cast = true, recv = false) { const o = new THREE.Mesh(g, m); o.position.set(...p); o.castShadow = cast; o.receiveShadow = recv; if (parent) parent.add(o); return o; }
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const cap = (r, l) => new THREE.CapsuleGeometry(r, l, 4, 10);
const sph = (r, a = 18, b = 14) => new THREE.SphereGeometry(r, a, b);
const cyl = (a, b, h, s = 14) => new THREE.CylinderGeometry(a, b, h, s);
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// ---------- phone screens ----------
function screenTex(draw) { const c = document.createElement('canvas'); c.width = 256; c.height = 512; const g = c.getContext('2d'); draw(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
const scr = {
  order: screenTex(g => { g.fillStyle = '#0d1424'; g.fillRect(0, 0, 256, 512); g.fillStyle = '#ff5a1f'; g.fillRect(0, 0, 256, 120); g.fillStyle = '#fff'; g.font = '62px AN'; g.textAlign = 'center'; g.fillText('3:17 AM', 128, 88); g.font = '34px AB'; g.fillText('NEW ORDER', 128, 190); g.fillStyle = '#ffd400'; g.font = '30px AB'; g.fillText('CUSTOMER:', 128, 270); g.font = '48px AB'; g.fillText('ARJUN', 128, 325); g.fillStyle = '#aab'; g.font = '24px AB'; g.fillText('CHARMINAR', 128, 400); g.fillText('2 PLATE', 128, 440); }),
  call: screenTex(g => { const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#1d5a3a'); gr.addColorStop(1, '#08140e'); g.fillStyle = gr; g.fillRect(0, 0, 256, 512); g.fillStyle = '#fff'; g.textAlign = 'center'; g.font = '56px AB'; g.fillText('SANA', 128, 170); g.font = '28px AB'; g.fillStyle = '#9fe6b8'; g.fillText('ON CALL', 128, 220); g.beginPath(); g.arc(128, 400, 44, 0, 7); g.fillStyle = '#e0303a'; g.fill(); }),
  note: screenTex(g => { g.fillStyle = '#f2ede0'; g.fillRect(0, 0, 256, 512); g.fillStyle = '#ff5a1f'; g.fillRect(0, 0, 256, 80); g.fillStyle = '#fff'; g.font = '30px AB'; g.textAlign = 'center'; g.fillText('ORDER NOTE', 128, 52); g.fillStyle = '#111'; g.font = '44px AB'; ['UPAR', 'AA JAO.', 'DO PLATE', 'LAANA.'].forEach((s, i) => g.fillText(s, 128, 170 + i * 70)); }),
  ended: screenTex(g => { g.fillStyle = '#0a0a10'; g.fillRect(0, 0, 256, 512); g.fillStyle = '#fff'; g.textAlign = 'center'; g.font = '80px AN'; g.fillText('3:17', 128, 140); g.font = '24px AB'; g.fillStyle = '#e0303a'; g.fillText('CALL ENDED', 128, 260); g.fillStyle = '#ccc'; g.fillText('SANA', 128, 300); g.fillText('10 MIN AGO', 128, 340); }),
};
const screenMat = basic(0xffffff, { map: scr.order, toneMapped: false });

// ---------- character rig (v2: smooth stylised) ----------
const skinM = c => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.55, metalness: 0, sheen: 0.4, sheenColor: new THREE.Color(0xffc9a8), sheenRoughness: 0.6 });
const clothM = (c, r = 0.8) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 0 });
const scap = (r, l) => new THREE.CapsuleGeometry(r, Math.max(0.01, l), 8, 20);
const ssph = (r) => new THREE.SphereGeometry(r, 40, 28);
function lathe(pts, seg = 36) { return new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(x, y)), seg); }
function rbox(w, h, d, r) { const sh = new THREE.Shape(); const x = -w / 2 + r, y = -h / 2 + r, ww = w - 2 * r, hh = h - 2 * r; sh.moveTo(x, y - r); sh.lineTo(x + ww, y - r); sh.quadraticCurveTo(x + ww + r, y - r, x + ww + r, y); sh.lineTo(x + ww + r, y + hh); sh.quadraticCurveTo(x + ww + r, y + hh + r, x + ww, y + hh + r); sh.lineTo(x, y + hh + r); sh.quadraticCurveTo(x - r, y + hh + r, x - r, y + hh); sh.lineTo(x - r, y); sh.quadraticCurveTo(x - r, y - r, x, y - r);
  const g = new THREE.ExtrudeGeometry(sh, { depth: d - 2 * r, bevelEnabled: true, bevelThickness: r, bevelSize: r * 0.9, bevelSegments: 4, curveSegments: 6 }); g.translate(0, 0, -(d - 2 * r) / 2); return g; }
function mitten(parent, mat, y, s = 1) { const h = new THREE.Group(); h.position.y = y; parent.add(h);
  const palm = mesh(ssph(0.062), mat, [0, -0.03, 0], h); palm.scale.set(1, 1.25, 0.6);
  for (let i = 0; i < 3; i++) { const f = mesh(scap(0.017, 0.05), mat, [(i - 1) * 0.03, -0.11, 0.005], h); f.rotation.x = 0.15; }
  const th = mesh(scap(0.019, 0.04), mat, [0.055 * s, -0.04, 0.02], h); th.rotation.z = -0.7 * s; return h; }
function makeChar(o) {
  const root = new THREE.Group(); scene.add(root);
  const hips = new THREE.Group(); hips.position.y = o.leg * 2 + 0.1; root.add(hips);
  const M = { skin: o.entity ? basic(0x050505) : skinM(o.skin), cloth: o.entity ? basic(0x07070a) : clothM(o.cloth), pant: o.entity ? basic(0x07070a) : clothM(o.pant), shoe: clothM(0x1b1b1f, 0.5), hair: clothM(o.hair, 0.45), dark: basic(0x050505) };
  const P = { root, hips };
  const legs = [];
  if (!o.noLegs) for (const s of [-1, 1]) {
    const hp = new THREE.Group(); hp.position.set(0.11 * s, 0, 0); hips.add(hp);
    mesh(scap(0.09, o.leg - 0.12), M.pant, [0, -o.leg / 2, 0], hp);
    const kn = new THREE.Group(); kn.position.y = -o.leg; hp.add(kn);
    mesh(scap(0.08, o.leg - 0.12), M.pant, [0, -o.leg / 2, 0], kn);
    const sh = mesh(ssph(0.1), o.entity ? M.dark : M.shoe, [0, -o.leg - 0.02, 0.05], kn); sh.scale.set(0.85, 0.55, 1.45);
    if (o.sneaker) { const so = mesh(ssph(0.1), clothM(0xeeeeee, 0.6), [0, -o.leg - 0.05, 0.05], kn); so.scale.set(0.9, 0.2, 1.5); }
    legs.push({ hp, kn });
  }
  P.legs = legs;
  const torso = new THREE.Group(); hips.add(torso); P.torso = torso;
  const bw = o.bw, th = o.th;
  // lathe torso: hips -> waist -> chest -> shoulders -> neck
  const tg = lathe([[0.001, -0.02], [bw * 0.92, 0.0], [bw * 1.0, th * 0.25], [bw * 0.94, th * 0.5], [bw * 1.05, th * 0.8], [bw * 0.95, th + 0.1], [bw * 0.6, th + 0.2], [0.07, th + 0.26], [0.001, th + 0.27]]);
  const tm = mesh(tg, M.cloth, [0, 0.05, 0], torso); tm.scale.z = 0.78;
  if (o.jacketStripe) {
    mesh(new THREE.TorusGeometry(0.105, 0.03, 12, 32), clothM(o.jacketStripe), [0, th + 0.3, 0], torso).rotation.x = Math.PI / 2; // collar
    const zp = mesh(new THREE.BoxGeometry(0.012, th + 0.05, 0.01), clothM(0x222222, 0.3), [0, th * 0.55 + 0.05, bw * 0.79], torso, false);
        for (const s of [-1, 1]) { const pk = mesh(rbox(0.11, 0.07, 0.03, 0.01), clothM(o.jacketStripe), [s * bw * 0.5, th * 0.32, bw * 0.72], torso, false); pk.rotation.y = s * 0.35; }
    const lg = mesh(new THREE.CircleGeometry(0.035, 20), basic(0xffffff), [-bw * 0.45, th * 0.82, bw * 0.84], torso, false); lg.rotation.y = -0.4;
  }
  if (o.bag) { const bg = mesh(rbox(0.5, 0.48, 0.32, 0.05), clothM(0xff5a1f, 0.6), [0, th * 0.62, -bw - 0.15], torso); mesh(rbox(0.32, 0.1, 0.02, 0.008), clothM(0xffffff, 0.5), [0, th * 0.66, -bw - 0.32], torso, false);
    for (const s of [-1, 1]) { const strap = mesh(new THREE.TorusGeometry(0.16, 0.018, 8, 24, Math.PI), clothM(0x222222), [s * bw * 0.55, th * 0.75, -0.02], torso, false); strap.rotation.set(0, Math.PI / 2, Math.PI / 2 + 0.2); } }
  const neck = new THREE.Group(); neck.position.y = th + 0.25; torso.add(neck); P.neck = neck;
  if (!o.entity) mesh(scap(0.06, 0.06), M.skin, [0, 0.02, 0], neck, false);
  const head = new THREE.Group(); head.position.y = o.hr * 0.95; neck.add(head); P.head = head;
  const hm = mesh(ssph(o.hr), o.entity ? M.dark : M.skin, [0, 0, 0], head); hm.scale.set(1, o.headY || 1.03, 0.97);
  if (!o.entity) {
    const jaw = mesh(ssph(o.hr * 0.8), M.skin, [0, -o.hr * 0.28, o.hr * 0.12], head, false); jaw.scale.set(1, 0.75, 0.95);
    for (const s of [-1, 1]) { const e = mesh(ssph(o.hr * 0.16), M.skin, [s * o.hr * 0.97, -0.01, 0], head, false); e.scale.set(0.5, 1, 0.8);
      const ck = mesh(ssph(o.hr * 0.2), skinM(o.blush || 0xd9826a), [s * o.hr * 0.52, -o.hr * 0.25, o.hr * 0.72], head, false); ck.scale.set(1, 0.6, 0.3); ck.material.transparent = true; ck.material.opacity = 0.35; }
    const hair = mesh(new THREE.SphereGeometry(o.hr * 1.06, 40, 20, 0, Math.PI * 2, 0, Math.PI * (o.bun ? 0.5 : 0.46)), M.hair, [0, 0.03, -0.03], head); hair.rotation.x = -0.32;
    if (!o.bun) { for (let i = 0; i < 5; i++) { const fr = mesh(ssph(o.hr * 0.24), M.hair, [(i - 2) * o.hr * 0.26, o.hr * 0.72, o.hr * 0.55 - Math.abs(i - 2) * 0.02], head, false); fr.scale.set(1, 0.55, 0.7); fr.rotation.z = (i - 2) * -0.3; } }
    else { mesh(ssph(o.hr * 0.38), M.hair, [0, o.hr * 0.35, -o.hr * 0.95], head); const part = mesh(new THREE.BoxGeometry(0.008, 0.01, o.hr * 0.6), basic(0x8a5040), [0, o.hr * 1.03, o.hr * 0.2], head, false); part.rotation.x = 0.5; }
    const nose = mesh(ssph(o.hr * 0.12), M.skin, [0, -o.hr * 0.06, o.hr * 0.97], head, false); nose.scale.set(1, 0.9, 0.8);
  }
  const eyes = new THREE.Group(); head.add(eyes); P.eyes = eyes; eyes.position.set(0, o.hr * 0.12, o.hr * 0.8);
  for (const s of [-1, 1]) {
    if (o.entity) { const e = mesh(ssph(o.hr * 0.13), basic(0xfff3c8, { toneMapped: false }), [s * o.hr * 0.36, 0, 0.04], eyes, false); e.scale.z = 0.5; continue; }
    const e = mesh(ssph(o.hr * 0.21), new THREE.MeshPhysicalMaterial({ color: 0xf6f4ef, roughness: 0.15, clearcoat: 1 }), [s * o.hr * 0.35, 0, 0], eyes, false); e.scale.set(1, 1.12, 0.55);
    const ir = mesh(ssph(o.hr * 0.12), new THREE.MeshPhysicalMaterial({ color: o.iris || 0x4a2a14, roughness: 0.2, clearcoat: 1 }), [s * o.hr * 0.35, -0.004, o.hr * 0.085], eyes, false); ir.scale.set(1, 1.1, 0.45);
    const pu = mesh(ssph(o.hr * 0.065), basic(0x050303), [s * o.hr * 0.35, -0.004, o.hr * 0.125], eyes, false); pu.scale.set(1, 1.1, 0.4);
    mesh(ssph(o.hr * 0.03), basic(0xffffff, { toneMapped: false }), [s * o.hr * 0.35 + o.hr * 0.045, o.hr * 0.05, o.hr * 0.155], eyes, false); // sparkle
    mesh(ssph(o.hr * 0.014), basic(0xffffff, { toneMapped: false }), [s * o.hr * 0.35 - o.hr * 0.035, -o.hr * 0.045, o.hr * 0.15], eyes, false);
  }
  if (!o.entity) {
    P.brows = [-1, 1].map(s => { const b = mesh(scap(o.hr * 0.035, o.hr * 0.28), M.hair, [s * o.hr * 0.35, o.hr * 0.4, o.hr * 0.86], head, false); b.rotation.z = Math.PI / 2; return b; });
    P.browBase = 0;
    P.mouth = mesh(ssph(o.hr * 0.13), basic(0x4a1414), [0, -o.hr * 0.4, o.hr * 0.86], head, false); P.mouth.scale.set(1, 0.18, 0.4);
    const lip = mesh(new THREE.TorusGeometry(o.hr * 0.12, o.hr * 0.025, 8, 24, Math.PI), skinM(0xa0584a), [0, -o.hr * 0.36, o.hr * 0.88], head, false); lip.rotation.z = Math.PI; lip.scale.y = 0.35; P.lip = lip;
    if (o.beard) { const st = mesh(ssph(o.hr * 0.6), clothM(o.hair, 0.9), [0, -o.hr * 0.55, o.hr * 0.42], head, false); st.scale.set(1.1, 0.5, 0.7); st.material.transparent = true; st.material.opacity = 0.35; }
  }
  const arms = [];
  for (const s of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(s * (bw + 0.05), th + 0.08, 0); torso.add(sh);
    mesh(ssph(0.085), M.cloth, [0, 0, 0], sh, false);
    mesh(scap(0.072, o.arm - 0.1), M.cloth, [0, -o.arm / 2, 0], sh);
    const el = new THREE.Group(); el.position.y = -o.arm; sh.add(el);
    mesh(scap(0.064, o.arm - 0.12), o.entity ? M.dark : M.cloth, [0, -o.arm / 2, 0], el);
    if (!o.entity && o.cuff) { const c = mesh(new THREE.TorusGeometry(0.065, 0.016, 8, 20), clothM(o.cuff), [0, -o.arm + 0.04, 0], el, false); c.rotation.x = Math.PI / 2; }
    const hand = o.entity ? mesh(sph(0.075, 12, 10), M.dark, [0, -o.arm - 0.02, 0], el) : mitten(el, M.skin, -o.arm - 0.0, s);
    if (o.entity) { for (let f = -1; f <= 1; f++) { const fi = mesh(cap(0.015, 0.22), M.dark, [f * 0.03, -o.arm - 0.15, 0], el); fi.rotation.z = f * 0.12; } }
    arms.push({ sh, el, hand });
  }
  P.arms = arms;
  if (o.phone) { const ph = new THREE.Group(); ph.position.set(0, -o.arm - 0.06, 0.04); arms[1].el.add(ph); mesh(rbox(0.11, 0.2, 0.02, 0.008), clothM(0x111114, 0.3), [0, 0, 0], ph); const s = mesh(new THREE.PlaneGeometry(0.095, 0.18), screenMat, [0, 0, 0.0115], ph, false); P.phone = ph; P.screen = s; }
  if (o.dupatta) {
    const d = mesh(new THREE.SphereGeometry(o.hr * 1.2, 40, 24, Math.PI * 0.8, Math.PI * 1.4, 0, Math.PI * 0.62), clothM(o.dupatta, 0.9), [0, 0.03, -0.04], head); d.material.side = THREE.DoubleSide; d.rotation.x = -0.35;
    const dr = mesh(lathe([[o.hr * 0.85, th + 0.2], [bw * 1.25, th * 0.7], [bw * 1.55, 0.05], [bw * 1.6, -0.02]]), clothM(o.dupatta, 0.9), [0, 0, -0.05], torso); dr.material.side = THREE.DoubleSide; dr.scale.z = 0.8;
    const bd = mesh(new THREE.TorusGeometry(bw * 1.5, 0.015, 6, 40), clothM(0xb8892e, 0.4), [0, 0.04, -0.05], torso, false); bd.rotation.x = Math.PI / 2; bd.scale.y = 0.8;
  }
  if (o.skirt) mesh(lathe([[bw * 1.05, 0.25], [bw * 1.6, -0.1], [bw * 2.3, -0.4], [bw * 2.35, -0.45]]), clothM(o.skirt), [0, 0, 0.05], hips);
  P.o = o; return P;
}
function pose(P, t, s) {
  const o = P.o; P.root.visible = s.vis !== false; if (!P.root.visible) return;
  P.root.position.set(...s.pos); P.root.rotation.y = s.rotY || 0; P.root.scale.setScalar((s.scale || 1) * (o.base || 1));
  const wk = s.walk || 0, ph = (s.phase ?? t * 2 * Math.PI * (s.cadence || 0.95));
  const tr = (s.tremble || 0);
  const tre = k => tr * 0.06 * Math.sin(t * 61 + k * 2.1) * Math.sin(t * 13 + k);
  // legs
  if (P.legs.length) {
    P.legs.forEach((L, i) => { const sg = i ? 1 : -1; const a = Math.sin(ph + (i ? Math.PI : 0));
      L.hp.rotation.x = (s.sit ? -1.5 : 0) + wk * 0.55 * a; L.kn.rotation.x = (s.sit ? 1.5 : 0) + wk * Math.max(0, -Math.cos(ph + (i ? Math.PI : 0))) * 0.9 + (s.crouch || 0); });
    P.hips.position.y = o.leg * 2 + 0.1 + wk * 0.04 * Math.abs(Math.cos(ph)) - (s.sit ? o.leg * 1.6 : 0);
  }
  P.torso.rotation.set((s.lean || 0) + wk * 0.06, wk * 0.12 * Math.sin(ph), 0);
  // head
  P.neck.rotation.set((s.pitch || 0) + tre(1), (s.yaw || 0) + tre(2), s.roll || 0);
  // blink
  const bp = ((t + (o.seed || 0)) * 0.37) % 1; const bl = s.blink === false ? 1 : (bp < 0.035 ? 0.08 : 1);
  P.eyes.scale.y = bl * (s.eyeScale || 1); P.eyes.scale.x = s.eyeScale || 1;
  if (P.brows) { const f = s.fear || 0; P.brows[0].rotation.z = Math.PI / 2 - 0.35 * f; P.brows[1].rotation.z = Math.PI / 2 + 0.35 * f; P.brows.forEach(b => b.position.y = o.hr * (0.34 + 0.08 * f)); }
  if (P.mouth) { const m = Math.max(s.mouth || 0, (s.talk || 0)); P.mouth.scale.set(1 - 0.25 * m, 0.18 + m * 0.85, 0.4); P.mouth.position.y = -o.hr * (0.4 + 0.04 * m); }
  // arms
  const sw = Math.sin(ph) * wk * 0.6;
  const A = P.arms;
  const set = (a, sx, sz, ex) => { a.sh.rotation.set(sx, 0, sz); a.el.rotation.set(ex, 0, 0); };
  set(A[0], -sw + tre(3), -0.12, -0.25 - wk * 0.2);
  set(A[1], sw + tre(4), 0.12, -0.25 - wk * 0.2);
  const m = s.arms || 'swing';
  if (m === 'phoneLook') { set(A[1], -0.6 + tre(5), 0.25, -1.55 + tre(6)); if (P.phone) P.phone.rotation.set(1.35, 0.25, 0); }
  if (m === 'phoneEar') { set(A[1], -0.1 + tre(5), 1.0, -2.6); if (P.phone) P.phone.rotation.set(0, -1.3, 0); }
  if (m === 'point') { const k = s.pointK ?? 1; set(A[1], -1.45 * k + tre(5), 0.15 * k, -0.15 * k); }
  if (m === 'reach') { set(A[0], -1.2 + tre(3), -0.2, -0.3); set(A[1], -1.2 + tre(4), 0.2, -0.3); }
  if (m === 'lap') { set(A[0], -0.7, -0.15, -1.0); set(A[1], -0.7, 0.15, -1.0); }
  if (m === 'claw') { set(A[0], -0.5 + 0.08 * Math.sin(t * 2), -0.5, -0.9); set(A[1], -0.4 + 0.08 * Math.sin(t * 2.3), 0.6, -0.7); }
  if (m === 'bag') { set(A[1], -0.5 + tre(5), 0.25, -1.3); }
  if (P.phone) P.phone.visible = (m === 'phoneLook' || m === 'phoneEar' || s.showPhone);
}
const arjun = makeChar({ skin: 0xc98d5f, cloth: 0xff6a1a, jacketStripe: 0x20242c, sneaker: true, cuff: 0x20242c, iris: 0x3a2210, pant: 0x26314a, hair: 0x15100c, leg: 0.42, th: 0.42, bw: 0.24, hr: 0.27, arm: 0.33, bag: true, phone: true, seed: 0.3, base: 0.78 });
const amma = makeChar({ bun: true, iris: 0x2a1a10, blush: 0xb06a58, skin: 0x9a6a4a, cloth: 0x6b1f2a, pant: 0x6b1f2a, hair: 0xd8d4cc, leg: 0.36, th: 0.36, bw: 0.25, hr: 0.27, arm: 0.3, dupatta: 0xa89a80, skirt: 0x6b1f2a, seed: 0.7, base: 0.8 });
const ent = makeChar({ entity: true, skin: 0x050505, cloth: 0x07070a, pant: 0x07070a, hair: 0, leg: 0.62, th: 0.62, bw: 0.17, hr: 0.25, arm: 0.6, headY: 1.35, seed: 0.1, base: 0.85 });
ent.root.traverse(o => { if (o.material && o.material.color && !o.material.toneMapped === false) { } });
const entGlow = new THREE.PointLight(0xffd9a0, 0, 2.5, 2); ent.eyes.add(entGlow);

// ---------- sets ----------
const sets = {}; const mkSet = (n, x) => { const g = new THREE.Group(); g.position.x = x; scene.add(g); sets[n] = g; return g; };
const groundM = std(0x1b1d24), wallM = toon(0x3b3a40), charM = std(0x2e2826, { roughness: 1 });
// STREET (x=0)
{ const g = mkSet('street', 0);
  mesh(new THREE.PlaneGeometry(40, 120), std(0x22242c, { roughness: 0.6, metalness: 0.15 }), [0, 0, -30], g, false, true).rotation.x = -Math.PI / 2;
  const r = rng(5);
  for (const s of [-1, 1]) for (let i = 0; i < 9; i++) {
    const h = 4 + r() * 5, w = 3 + r() * 1.5, z = 6 - i * 4.6;
    const b = mesh(box(w, h, 4), toon([0x2c2a33, 0x33303a, 0x2a2e38][i % 3]), [s * (4.2 + w / 2), h / 2, z], g, true, true);
    for (let k = 0; k < 4; k++) if (r() > 0.45) { const win = mesh(new THREE.PlaneGeometry(0.6, 0.8), basic(r() > 0.5 ? 0xffb35c : 0x6ac8ff, { toneMapped: false }), [s * (4.2 - 0.01), 1.5 + k * 1.2, z - 1 + r() * 2], g, false); win.rotation.y = s * -Math.PI / 2; }
    if (i % 2 === 0) { const sg = mesh(box(0.1, 0.7, 2.2), toon([0xd23b3b, 0x2bb673, 0xffc400][i % 3]), [s * 4.15, 3.2, z], g); }
  }
  // Charminar silhouette
  const cm = basic(0x222b48, { fog: false }); const C = new THREE.Group(); C.position.set(0, 0, -52); g.add(C);
  mesh(box(16, 14, 16), cm, [0, 7, 0], C, false); mesh(box(17, 1.2, 17), cm, [0, 14.6, 0], C, false);
  const archM = basic(0x070912); mesh(new THREE.PlaneGeometry(6, 9), archM, [0, 4.5, 8.02], C, false); mesh(new THREE.CircleGeometry(3, 20, 0, Math.PI), archM, [0, 9, 8.02], C, false);
  for (const x of [-7.5, 7.5]) { mesh(cyl(1.1, 1.3, 26, 12), cm, [x, 13, 7.5], C, false); mesh(cyl(1.5, 1.5, 0.5, 12), cm, [x, 17, 7.5], C, false); mesh(cyl(1.5, 1.5, 0.5, 12), cm, [x, 22, 7.5], C, false); mesh(sph(1.3, 12, 8), cm, [x, 26.6, 7.5], C, false); mesh(cyl(0.05, 0.2, 1.6, 6), cm, [x, 28, 7.5], C, false); }
  for (const x of [-2.5, 2.5]) mesh(sph(1.6, 12, 8), cm, [x, 15.6, 2], C, false);
  // moon
  const moon = mesh(sph(3.2, 24, 16), basic(0xdfe8ff, { fog: false, toneMapped: false }), [7, 31, -95], g, false);
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(170,200,255,0.55)'); gr.addColorStop(1, 'rgba(170,200,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })(), fog: false, depthWrite: false, transparent: true, blending: THREE.AdditiveBlending }));
  halo.scale.set(30, 30, 1); halo.position.copy(moon.position); g.add(halo);
  // street lamps
  for (const z of [2, -14]) { mesh(cyl(0.07, 0.09, 5, 8), toon(0x333), [3.6, 2.5, z], g); mesh(box(1.2, 0.08, 0.08), toon(0x333), [3.0, 5, z], g); mesh(sph(0.16, 10, 8), basic(0xffc67a, { toneMapped: false }), [2.45, 4.9, z], g, false); }
}
const lampA = new THREE.PointLight(0xffa04a, 18, 14, 1.6); lampA.position.set(2.45, 4.6, 2); scene.add(lampA);
const lampB = new THREE.PointLight(0xffa04a, 14, 14, 1.6); lampB.position.set(2.45, 4.6, -14); scene.add(lampB);
// GATE (x=200): burnt building
{ const g = mkSet('gate', 200);
  mesh(new THREE.PlaneGeometry(40, 60), std(0x1a1817), [0, 0, -10], g, false, true).rotation.x = -Math.PI / 2;
  const B = new THREE.Group(); B.position.z = -9; g.add(B);
  mesh(box(10, 13, 6), charM, [0, 6.5, 0], B, true, true);
  const r = rng(9);
  for (let fl = 0; fl < 4; fl++) for (let c = 0; c < 4; c++) {
    const lit = r() > 0.7; const w = mesh(new THREE.PlaneGeometry(1.3, 1.7), basic(lit ? 0xff5a1a : 0x030303, { toneMapped: !lit }), [-3.6 + c * 2.4, 2 + fl * 3, 3.01], B, false);
    mesh(new THREE.PlaneGeometry(1.6, 1.2), basic(0x0a0807, { transparent: true, opacity: 0.85 }), [-3.6 + c * 2.4, 3.2 + fl * 3, 3.02], B, false); // soot
  }
  mesh(new THREE.PlaneGeometry(1.8, 2.6), basic(0x020202), [0, 1.3, 3.02], B, false);
  // gate pillars + bars
  for (const s of [-1, 1]) mesh(box(0.6, 3, 0.6), toon(0x2a2624), [s * 2.2, 1.5, 0], g, true, true);
  const gl = new THREE.Group(); gl.position.set(-1.9, 0, 0); g.add(gl); gl.rotation.y = 0.5;
  const gr = new THREE.Group(); gr.position.set(1.9, 0, 0); g.add(gr); gr.rotation.set(0, -0.9, 0.18);
  for (const [G, s] of [[gl, 1], [gr, -1]]) { for (let i = 0; i < 7; i++) mesh(cyl(0.03, 0.03, 2.4, 6), toon(0x1e1b1a), [s * (0.15 + i * 0.26), 1.3, 0], G); mesh(box(1.9, 0.08, 0.06), toon(0x1e1b1a), [s * 0.95, 2.3, 0], G); mesh(box(1.9, 0.08, 0.06), toon(0x1e1b1a), [s * 0.95, 0.4, 0], G); }
  for (let i = 0; i < 10; i++) { const d = mesh(box(0.3 + r() * 0.8, 0.15 + r() * 0.3, 0.3 + r() * 0.6), charM, [(r() - 0.5) * 8, 0.1, -3 + r() * 5], g, true, true); d.rotation.y = r() * 3; }
  mesh(box(1.4, 0.9, 0.05), toon(0x3a2f22), [3.6, 2.2, 0.4], g).rotation.z = 0.2; // old sign board
}
const ember = new THREE.PointLight(0xff5a1a, 22, 16, 1.5); ember.position.set(200, 3, -5); scene.add(ember);
// STAIRS (x=400)
{ const g = mkSet('stairs', 400);
  mesh(new THREE.PlaneGeometry(6, 10), groundM, [0, 0, 3], g, false, true).rotation.x = -Math.PI / 2;
  const sm = std(0x6a6460, { roughness: 0.85 });
  for (let i = 0; i < 26; i++) mesh(box(2.2, 0.18, 0.32), sm, [0, 0.09 + i * 0.18, -i * 0.3], g, true, true);
  mesh(box(2.2, 4.68, 7.8), toon(0x2e2c2a), [0, 2.34 - 4.68 / 2 - 0.01 + 0.0, -3.9 - 0.16], g, false, true).position.y = -2.35;
  for (const s of [-1, 1]) mesh(box(0.2, 12, 14), toon(0x3d3a3a), [s * 1.2, 4, -3], g, true, true);
  // soot marks on wall
  const r = rng(3); for (let i = 0; i < 8; i++) mesh(new THREE.CircleGeometry(0.3 + r() * 0.6, 12), basic(0x0e0c0c, { transparent: true, opacity: 0.6 }), [-1.09, 1 + r() * 5, -r() * 8], g, false).rotation.y = Math.PI / 2;
  mesh(sph(0.1, 8, 6), basic(0xfff0c0, { toneMapped: false }), [0.6, 5.5, -4], g, false);
  // second shadow figure on wall (follower)
  const sh = mesh(new THREE.PlaneGeometry(0.9, 2.6), basic(0x000000, { transparent: true, opacity: 0.0, depthWrite: false, alphaMap: (() => { const c = document.createElement('canvas'); c.width = 64; c.height = 192; const x = c.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, 64, 192); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(32, 26, 13, 18, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(14, 46); x.lineTo(50, 46); x.lineTo(46, 190); x.lineTo(18, 190); x.fill(); x.fillRect(6, 50, 8, 80); x.fillRect(50, 50, 8, 80); return new THREE.CanvasTexture(c); })() }), [1.08, 2, 0], g, false); sh.rotation.y = -Math.PI / 2; sets.stairShadow = sh;
}
const bulb = new THREE.SpotLight(0xffe2b0, 40, 18, 1.0, 0.6, 1.4); bulb.position.set(400.6, 5.5, -4); bulb.target.position.set(400, 0, 0); scene.add(bulb, bulb.target);
bulb.castShadow = true; bulb.shadow.mapSize.set(512, 512); bulb.shadow.bias = -0.002;
// CORRIDOR + ROOM (x=600)
{ const g = mkSet('room', 600);
  mesh(new THREE.PlaneGeometry(10, 30), std(0x2a211c), [0, 0, -6], g, false, true).rotation.x = -Math.PI / 2;
  // corridor walls z 0..10
  for (const s of [-1, 1]) mesh(box(0.2, 3.2, 10), toon(0x3a332e), [s * 1.1, 1.6, 5], g, true, true);
  mesh(box(10, 0.2, 30), toon(0x1e1a18), [0, 3.2, -6], g, false, true);
  // door wall at z=0 with opening
  mesh(box(4.4, 3.2, 0.2), toon(0x3a332e), [-3.3, 1.6, 0], g, true, true); mesh(box(4.4, 3.2, 0.2), toon(0x3a332e), [3.3, 1.6, 0], g, true, true); mesh(box(2.2, 0.9, 0.2), toon(0x3a332e), [0, 2.75, 0], g, true, true);
  const door = new THREE.Group(); door.position.set(-1.0, 0, 0); g.add(door); mesh(box(0.95, 2.25, 0.08), toon(0x4a2f1c), [0.47, 1.13, 0], door); door.rotation.y = 1.25;
  // room z -0.1 .. -6
  mesh(box(8, 3.2, 0.2), toon(0x4d3f36), [0, 1.6, -6], g, false, true);
  for (const s of [-1, 1]) mesh(box(0.2, 3.2, 6), toon(0x463a32), [s * 4, 1.6, -3], g, false, true);
  // burn marks on room walls (it's a ghost room)
  const r = rng(21); for (let i = 0; i < 10; i++) mesh(new THREE.CircleGeometry(0.3 + r() * 0.7, 12), basic(0x120d0b, { transparent: true, opacity: 0.55 }), [-3 + r() * 6, 0.5 + r() * 2.5, -5.88], g, false);
  // floor mat, low table, plates, candle
  mesh(box(2.4, 0.03, 1.6), toon(0x7a2430), [0, 0.015, -3.9], g, false, true);
  mesh(box(1.4, 0.35, 0.8), toon(0x5a3a22), [0, 0.18, -3.0], g, true, true);
  for (const x of [-0.35, 0.35]) { mesh(cyl(0.22, 0.17, 0.04, 20), toon(0xd8d8d8), [x, 0.38, -3.0], g); mesh(cyl(0.16, 0.16, 0.03, 16), toon(0xc07a2a), [x, 0.405, -3.0], g, false); }
  mesh(cyl(0.05, 0.05, 0.22, 10), toon(0xf0e6c8), [0, 0.47, -3.3], g);
  const fl = mesh(new THREE.ConeGeometry(0.035, 0.12, 8), basic(0xffc860, { toneMapped: false }), [0, 0.64, -3.3], g, false); sets.flame = fl;
  const fh = new THREE.Sprite(new THREE.SpriteMaterial({ map: (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,190,90,0.9)'); gr.addColorStop(1, 'rgba(255,140,40,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })(), depthWrite: false, transparent: true, blending: THREE.AdditiveBlending, fog: false }));
  fh.scale.set(0.9, 0.9, 1); fh.position.set(600, 0.64, -3.3); scene.add(fh); sets.flameHalo = fh;
  // old photo frame
  mesh(box(0.7, 0.9, 0.04), toon(0x2a1a10), [1.6, 1.9, -5.88], g); mesh(new THREE.PlaneGeometry(0.55, 0.75), basic(0x6b5d4c), [1.6, 1.9, -5.85], g, false);
}
const candle = new THREE.PointLight(0xffa64a, 2.5, 9, 1.4); candle.position.set(600, 0.75, -3.3); scene.add(candle);
const roomFill = new THREE.PointLight(0x8fa6d8, 3.5, 9, 1.5); roomFill.position.set(601.5, 2.4, -1.2); scene.add(roomFill);
const candleSpot = new THREE.SpotLight(0xffb070, 30, 12, 1.1, 0.7, 1.2); candleSpot.position.set(600, 0.7, -2.2); candleSpot.target.position.set(600, 1.6, -6); scene.add(candleSpot, candleSpot.target);
candleSpot.castShadow = true; candleSpot.shadow.mapSize.set(512, 512); candleSpot.shadow.bias = -0.003;
const corridorBulb = new THREE.PointLight(0x9fb8ff, 4, 7, 1.5); corridorBulb.position.set(600, 2.9, 6); scene.add(corridorBulb);
// global
const hemi = new THREE.HemisphereLight(0x5a78b8, 0x140f10, 0.55); scene.add(hemi);
const moonL = new THREE.DirectionalLight(0x9ab8ff, 1.5); moonL.castShadow = true; moonL.shadow.mapSize.set(1024, 1024);
Object.assign(moonL.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12, near: 1, far: 80 }); moonL.shadow.bias = -0.0015; scene.add(moonL, moonL.target);
const phoneGlow = new THREE.PointLight(0x9fd0ff, 0, 1.6, 2); scene.add(phoneGlow);
// fog cards (volumetric feel)
const fogTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); const r = rng(4); for (let i = 0; i < 40; i++) { const gr = x.createRadialGradient(r() * 128, r() * 128, 0, r() * 128, r() * 128, 20 + r() * 40); } const gr = x.createRadialGradient(64, 64, 4, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,0.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
const fogCards = []; { const r = rng(77); for (let i = 0; i < 10; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: fogTex, color: 0x8aa0c8, transparent: true, opacity: 0.14, depthWrite: false })); s.scale.set(7, 3.5, 1); s.userData = { ox: (r() - 0.5) * 8, oy: 0.6 + r() * 1.6, oz: -r() * 14 + 3, sp: 0.1 + r() * 0.2 }; scene.add(s); fogCards.push(s); } }
// light shaft (cone)
const shaft = mesh(new THREE.ConeGeometry(1.6, 6, 20, 1, true), basic(0xffd9a0, { transparent: true, opacity: 0.05, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }), [0, 0, 0], scene, false);

// ---------- shots ----------
const t = k => T[k];
const SETX = { street: 0, gate: 200, stairs: 400, room: 600 };
const SHOTS = [];
const S = (t0, set, f) => SHOTS.push({ t0, set, f });
const rev12 = wt('L12', 'peeche');
// each f(lt, t) returns {cam:[p,look,fov], arj, amma, ent, screen, lamp etc.}
const HOOK_ORDER = wt('L0', 'order');
S(0, 'street', (lt) => { const k = ease(lt / 0.9); return { cam: [[0, 0, 0], [0, 0, 0], 32], phoneCam: lerp(1.3, 0.36, k) - lt * 0.02, arj: { pos: [0, 0, 0.2], arms: 'phoneLook', pitch: 0.45 }, screen: 'order', hook: 1 }; });
S(HOOK_ORDER + 0.5, 'street', (lt) => { const k = ease(lt / 3.0); return { cam: [L3([1.5, 9, 16], [1.2, 1.7, 5.2], k), L3([0, 8, -40], [0, 1.3, 0], k), 38], arj: { pos: [0, 0, -2 + lt * 0.6], walk: 1, arms: 'phoneLook' }, screen: 'order', pill: '3:17 AM' }; });
S(t('L1').start + 0.6, 'street', (lt) => ({ cam: [[0.55 + lt * 0.05, 1.25, 1.6 + lt * 0.4], [0.05, 1.05, 0], 30], arj: { pos: [0, 0, 0.2], arms: 'phoneLook', pitch: 0.45, yaw: -0.1 }, screen: 'order' }));
S(t('L2').start - 0.05, 'street', (lt) => ({ cam: [[0.8 - lt * 0.15, 1.6, 2.2 - lt * 0.12], [0.05, 1.45, 0], 34], arj: { pos: [0, 0, 0], arms: 'phoneLook', pitch: 0.35, yaw: 0, fear: 0.2 }, screen: 'order' }));
S(wt('L2', 'Arjun') - 0.05, 'street', (lt) => ({ cam: [[0.05, 1.5, 1.45 - lt * 0.1], [0, 1.45, 0], 28], arj: { pos: [0, 0, 0], arms: 'phoneLook', pitch: lt < 0.8 ? 0.35 : 0.05, yaw: 0, fear: lt < 0.8 ? 0.3 : 1, eyeScale: lt < 0.8 ? 1 : 1.25, mouth: lt < 0.8 ? 0 : 0.4 }, screen: 'order' }));
S(t('L3').start - 0.03, 'gate', (lt) => { const k = ease(lt / 2.2); return { cam: [L3([0.6, 1.4, 6.5], [0.4, 1.6, 3.4], k), [0, 3.2, -9], 44], arj: { pos: [0, 0, 4.6 - lt * 0.5], rotY: Math.PI, walk: 1 } }; });
S(wt('L3', 'jali') - 0.1, 'gate', (lt) => ({ cam: [[-2.4 + lt * 0.3, 1.0, 6.2], [0, 3.6, -6], 46], arj: { pos: [0.8, 0, 3.6], rotY: Math.PI - 0.2, yaw: 0.2, pitch: -0.4, fear: 0.6 } }));
S(t('L4').start - 0.25, 'gate', (lt) => ({ cam: [[1.4 * Math.cos(1.2 - lt * 0.12), 1.5, 3.6 + 1.4 * Math.sin(1.2 - lt * 0.12)], [0, 1.4, 3.6], 34], arj: { pos: [0, 0, 3.6], rotY: 0.6, arms: 'phoneEar', yaw: -0.3, fear: 0.5 }, screen: 'call', sana: true }));
S(wt('L4', 'wahan') - 0.1, 'gate', (lt) => ({ cam: [[0.25, 1.45, 4.7 - lt * 0.06], [0, 1.45, 3.6], 30], arj: { pos: [0, 0, 3.6], rotY: 0.15, arms: 'phoneEar', yaw: 0.1, fear: 0.8 }, screen: 'call', sana: true }));
S(t('L5').start - 0.04, 'gate', (lt) => ({ cam: [[0, 0, 0], [0, 0, 0], 30], phoneCam: 0.6 - lt * 0.03, capY: 0.9, arj: { pos: [0, 0, 3.6], rotY: 0.0, arms: 'phoneLook', pitch: 0.4, fear: 0.4 }, screen: 'note' }));
S(wt('L5', 'do') - 0.1, 'gate', (lt) => { const k = ease(lt / 1.4); return { cam: [L3([0.3, 0.3, 5.5], [0.3, 0.6, 4.8], k), L3([0, 2, 3.6], [0, 9, -9], k), 46], arj: { pos: [0, 0, 3.6], rotY: Math.PI, pitch: -0.5, arms: 'phoneLook' }, screen: 'note' }; });
S(t('L6').start - 0.05, 'street', (lt) => ({ cam: [[0, 1.5, 1.9 - lt * 0.12], [0, 1.45, 0], 30], arj: { pos: [0, 0, 0], rotY: 0, arms: 'phoneEar', fear: 0.7, tremble: 0.3 }, ent: { pos: [0.9, 0, -5.5], vis: true, scale: 1.0 }, screen: 'call', sana: true }));
S(wt('L6', 'peeche') - 0.08, 'street', (lt) => ({ cam: [[0.3, 1.6, -7.6 + lt * 0.3], [0.2, 1.5, 0], 30], arj: { pos: [0, 0, 0], rotY: Math.PI, arms: 'phoneEar', fear: 0.7 }, ent: { pos: [0.4, 0, -4.2], vis: true, rotY: Math.PI, arms: 'claw' }, screen: 'call', sana: true }));
S(t('L7').start - 0.05, 'stairs', (lt) => ({ cam: [[0.5, 0.35 + lt * 0.3 * 0.6, 1.8 - lt * 0.5], [0, 0.9 + lt * 0.33, -1 - lt * 0.55], 44], arj: { pos: [0, Math.max(0, lt * 0.55 / 0.3 * 0.18), -lt * 0.55], rotY: Math.PI, walk: 1, cadence: 0.95 }, follower: 1 }));
S(wt('L7', 'kisi') - 0.05, 'stairs', (lt) => { const z = -1.2 - lt * 0.55; return { cam: [[-0.55, -(z - 1.9) * 0.6 + 1.25, z - 1.9], [0, -z * 0.6 + 1.0, z + 0.3], 42], arj: { pos: [0, -z * 0.6, z], rotY: Math.PI, walk: 1, yaw: 0.15 }, follower: 1 }; });
S(t('L8').start - 0.05, 'stairs', (lt) => { const z = -2.7; const turn = ease((lt - 0.9) / 0.6); return { cam: [[0.3, -z * 0.6 + 1.5, z + 1.6 + lt * 0.15], [0, -z * 0.6 + 1.3, z], 34], arj: { pos: [0, -z * 0.6, z], rotY: Math.PI, yaw: 1.2 * turn, fear: 0.8, tremble: 0.6 }, follower: lt < 0.6 ? 1 : 2 }; });
S(wt('L8', 'woh') - 0.05, 'stairs', (lt) => ({ cam: [[0.25, 2.3 + lt * 0.05, -2.0], [0, 0.9, 1.4], 44], arj: { vis: false }, ent: { pos: [0, 0, 1.6], rotY: Math.PI, vis: true, arms: 'claw' }, entGlow: 1.5, follower: 0 }));
S(t('L8').end + 0.08, 'room', (lt) => { const k = ease(lt / 1.6); return { cam: [L3([0, 1.5, 7.5], [0, 1.4, 1.6], k), [0, 1.0, -3.3], 40], arj: { vis: false }, amma: { pos: [0, 0, -4.05], sit: true, pitch: 0.5, arms: 'lap' } }; });
S(wt('L10', 'beta') - 0.1, 'room', (lt) => ({ cam: [[0.12, 1.0, -2.2 - lt * 0.05], [0, 0.85, -4.05], 30], amma: { pos: [0, 0, -4.05], sit: true, pitch: ease(1 - lt / 0.8) * 0.5, arms: 'lap', yaw: 0 }, arj: { vis: false } }));
S(wt('L10', 'khaana') - 0.12, 'room', (lt) => ({ cam: [[2.2 - lt * 0.2, 1.7, -0.6], [0, 0.6, -3.3], 40], amma: { pos: [0, 0, -4.05], sit: true, arms: 'reach', pitch: 0.1 }, arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'bag' } }));
S(t('L11').start - 0.04, 'room', (lt) => ({ cam: [[0.85, 1.75, 0.2 - lt * 0.1], [0, 0.9, -3.6], 36], arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'bag', fear: 0.4 }, amma: { pos: [0, 0, -4.05], sit: true, arms: 'lap', pitch: 0.05 } }));
S(t('L12').start - 0.05, 'room', (lt) => ({ cam: [[0.15, 1.0, -2.4 - lt * 0.07], [0, 0.86, -4.05], 28], amma: { pos: [0, 0, -4.05], sit: true, arms: 'lap', pitch: -0.05, eyeScale: 1.1 }, arj: { vis: false } }));
S(wt('L12', 'jo') - 0.2, 'room', (lt) => ({ cam: [[-0.9, 1.0, -2.2], [0, 0.85, -4.05], 34], amma: { pos: [0, 0, -4.05], sit: true, arms: 'point', pointK: ease(lt / 0.7), pitch: -0.1, yaw: 0.1, eyeScale: 1.2 }, arj: { vis: false } }));
S(rev12 - 0.02, 'room', (lt) => ({ cam: [[0.6, 1.45, -3.2], [0.3, 1.5, -0.4], 36], arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'bag', fear: 1, eyeScale: 1.3, mouth: 0.5, tremble: 1 }, ent: { pos: [0.25, 0, -0.55], rotY: Math.PI, vis: true, arms: 'claw', pitch: 0.35, scale: 1.08 }, amma: { pos: [0, 0, -4.05], sit: true, arms: 'point' }, shake: 1 }));
S(t('L13').start + 0.5, 'room', (lt) => ({ cam: [[0.25 + Math.sin(lt * 0.25) * 0.1, 1.5, -2.75 + lt * 0.05], [0.33, 1.5, -1.2], 32], arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'bag', fear: 1, eyeScale: 1.25, mouth: 0.25, tremble: 1, blink: false }, ent: { pos: [0.4, 0, -0.75], rotY: Math.PI + 0.2, vis: true, arms: 'claw', pitch: 0.55 + 0.05 * Math.sin(lt), roll: 0.25, scale: 1.0 }, entGlow: 1 }));
S(wt('L13', 'main') - 0.1, 'room', (lt) => ({ cam: [[0.95 - lt * 0.05, 1.55, -2.7], [0.35, 1.5, -1.05], 30], arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'bag', fear: 1, tremble: 1 }, ent: { pos: [0.35, 0, -0.78], rotY: Math.PI, vis: true, arms: 'claw', pitch: 0.65, roll: -0.2 + lt * 0.1 }, entGlow: 1 }));
S(t('L14').start - 0.05, 'room', (lt) => ({ cam: [[0, 0, 0], [0, 0, 0], 30], phoneCam: 0.55 - lt * 0.04, arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'phoneLook', fear: 1, tremble: 1 }, screen: 'ended', ent: { vis: false } }));
S(wt('L14', 'kat') - 0.15, 'room', (lt) => { const turn = ease(lt / 1.2); return { cam: [[0.3, 1.55, -2.95 + lt * 0.12], [0.3, 1.5, -1.2], 32], arj: { pos: [0.3, 0, -1.4], rotY: Math.PI, arms: 'swing', fear: 1, tremble: 1, yaw: -1.6 * turn, eyeScale: 1.3 }, ent: { pos: [0.3, 0, -0.75], rotY: Math.PI, vis: true, pitch: 0.4, arms: 'claw' }, entGlow: 1.5 }; });
const shotAt = tt => { let s = SHOTS[0]; for (const x of SHOTS) if (x.t0 <= tt) s = x; return s; };

// ---------- captions ----------
const KEY = new Set(['3:17', 'TEEN', 'BAJKAR', 'SATRAH', 'MINUTE', 'AMMA', 'CHARMINAR', 'ARJUN', 'MERA', 'JALI', 'BUILDING', 'SAALON', 'UPAR', 'PLATE', 'PEECHE', 'PALATNA', 'MAT', 'KADAM', 'RUKA', 'RUK', 'BETA', 'THANDA', 'USKI', 'KHADA', 'PALAT', 'SANA', 'DAS', 'CALL', 'KAT', 'ORDER', 'NAAM']);
const groups = []; { let cur = null; WORDS.forEach((w, i) => { const prev = WORDS[i - 1]; const brk = !cur || prev.line !== w.line || cur.w.length >= 3 || w.t0 - prev.t1 > 0.28 || (cur.w.length >= 2 && w.rom.length > 7); if (brk) { cur = { w: [], line: w.line, who: w.who }; groups.push(cur); } cur.w.push(w); }); groups.forEach((g, i) => { g.t0 = g.w[0].t0; g.t1 = Math.min(g.w[g.w.length - 1].t1 + 0.35, groups[i + 1] ? groups[i + 1].w[0].t0 : 1e9); }); }
const ACC = { sana: '#7CFFB2', amma: '#FFB86B', entity: '#FF4D4D' };
function drawCaption(tt, st = {}) {
  const g = groups.find(g => tt >= g.t0 - 0.02 && tt < g.t1); if (!g || tt >= BLACK) return;
  const fs = g.line === 'L0' ? 80 : 64; ctx.font = `${fs}px AB`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.lineJoin = 'round';
  const words = g.w.map(w => w.rom.toUpperCase()); const sp = fs * 0.62;
  const ws = words.map(s => ctx.measureText(s).width); let total = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  let scale = Math.min(1, 640 / total); const y = H * (st.capY || (g.line === 'L0' ? 0.87 : 0.73));
  let x = (W - total * scale) / 2;
  if (g.who !== 'arjun') { ctx.save(); ctx.font = '26px AB'; ctx.textAlign = 'center'; const lab = { sana: 'SANA (PHONE)', amma: 'AMMA', entity: '???' }[g.who]; ctx.lineWidth = 7; ctx.strokeStyle = '#000'; ctx.strokeText(lab, W / 2, y - fs * 1.15); ctx.fillStyle = ACC[g.who]; ctx.fillText(lab, W / 2, y - fs * 1.15); ctx.restore(); }
  g.w.forEach((w, i) => {
    const age = tt - w.t0; const wx = x + ws[i] * scale / 2; x += (ws[i] + sp) * scale;
    if (age < -0.02) return;
    const pop = age < 0.1 ? 1.14 - 0.14 * ease(age / 0.1) : 1; const s = scale * pop;
    ctx.save(); ctx.translate(wx, y); ctx.scale(s, s);
    ctx.lineWidth = 15; ctx.strokeStyle = '#000'; ctx.textAlign = 'center'; ctx.strokeText(words[i], 0, 0);
    ctx.fillStyle = KEY.has(words[i]) ? '#FFD21F' : '#FFFFFF'; ctx.fillText(words[i], 0, 0); ctx.restore();
  });
}
// film grain + vignette
const grains = [0, 1, 2, 3].map(k => { const c = document.createElement('canvas'); c.width = 360; c.height = 640; const x = c.getContext('2d'); const id = x.createImageData(360, 640); const r = rng(k + 11); for (let i = 0; i < id.data.length; i += 4) { const v = r() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } x.putImageData(id, 0, 0); return c; });
const vig = (() => { const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); const g = x.createRadialGradient(W / 2, H * 0.45, H * 0.22, W / 2, H * 0.5, H * 0.72); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.78)'); x.fillStyle = g; x.fillRect(0, 0, W, H); return c; })();
function pill(text, y, bg = '#FFD21F', fg = '#000', fs = 34) { ctx.font = `${fs}px AB`; ctx.textAlign = 'center'; const w = ctx.measureText(text).width + 44; ctx.fillStyle = bg; ctx.beginPath(); ctx.roundRect(W / 2 - w / 2, y - fs * 0.95, w, fs * 1.45, fs * 0.72); ctx.fill(); ctx.fillStyle = fg; ctx.fillText(text, W / 2, y); }

// ---------- frame ----------
const SHAKES = [[wt('L2', 'Arjun'), 0.5], [rev12, 1.0], [wt('L13', 'Sana'), 0.4], [wt('L8', 'ruka'), 0.3]];
window.seek = function (tt) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  if (tt >= BLACK) { // end card
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); const u = tt - BLACK;
    if (u > 0.25) { const a = ease((u - 0.25) / 0.2); ctx.globalAlpha = a; ctx.font = '86px AB'; ctx.textAlign = 'center'; ctx.lineWidth = 14; ctx.strokeStyle = '#000';
      const j = (u < 0.7 && (Math.floor(u * 30) % 3 === 0)) ? 6 : 0;
      ctx.fillStyle = '#FFFFFF'; ctx.fillText('PART 2', W / 2 + j, 560); ctx.fillText('CHAHIYE?', W / 2 - j, 660); pill('COMMENT KARO', 800, '#FFD21F', '#000', 46); ctx.globalAlpha = 1; }
    ctx.globalAlpha = 0.08; ctx.drawImage(grains[Math.floor(tt * 30) % 4], 0, 0, W, H); ctx.globalAlpha = 1;
    return ov.toDataURL('image/jpeg', 0.93);
  }
  const sh = shotAt(tt), lt = tt - sh.t0, st = sh.f(lt, tt);
  for (const k in sets) if (sets[k].isGroup) sets[k].visible = (k === sh.set);
  const X = SETX[sh.set];
  // lights per set
  lampA.visible = lampB.visible = sh.set === 'street'; lampA.intensity = 18 * flick(tt, 1.0); lampB.intensity = 14 * flick(tt + 3, 1.3);
  ember.visible = sh.set === 'gate'; ember.intensity = 30 + 10 * nz(tt * 3);
  bulb.visible = sh.set === 'stairs'; bulb.intensity = (st.bulbDim ? 30 : 65) * flick(tt * 1.4, 2.1);
  candle.visible = candleSpot.visible = sets.flameHalo.visible = sh.set === 'room'; const cf = 0.85 + 0.15 * nz(tt * 6); candle.intensity = 2.2 * cf; candleSpot.intensity = 4 * cf; roomFill.visible = sh.set === 'room';
  sets.flame.scale.set(1, 0.9 + 0.2 * nz(tt * 8), 1); sets.flameHalo.scale.setScalar(0.8 + 0.1 * cf);
  corridorBulb.visible = sh.set === 'room'; corridorBulb.intensity = 4 * flick(tt * 2, 4);
  moonL.visible = sh.set === 'street' || sh.set === 'gate'; moonL.position.set(X - 12, 22, -18); moonL.target.position.set(X, 0, 0); moonL.shadow.camera.updateProjectionMatrix();
  hemi.intensity = sh.set === 'room' ? 0.45 : sh.set === 'stairs' ? 0.8 : sh.set === 'gate' ? 0.95 : 0.6;
  scene.fog.density = sh.set === 'street' ? 0.03 : sh.set === 'gate' ? 0.03 : 0.045;
  // fog cards
  fogCards.forEach((s, i) => { const u = s.userData; s.visible = sh.set === 'street' || sh.set === 'gate'; s.position.set(X + u.ox + Math.sin(tt * u.sp + i) * 1.5, u.oy, u.oz); });
  shaft.visible = sh.set === 'stairs' || sh.set === 'street'; if (sh.set === 'stairs') { shaft.position.set(400.6, 2.6, -4); shaft.rotation.set(0, 0, 0); shaft.material.opacity = 0.05 * flick(tt * 1.4, 2.1); } else { shaft.position.set(2.45, 2.4, 2); shaft.material.opacity = 0.035 * flick(tt, 1); }
  // characters
  const off = p => [X + p[0], p[1], p[2]];
  const fr = Math.floor(tt * 30), AMP = TL.AMP || {}; const ta = (AMP.arjun || [])[fr] || 0, tm = (AMP.amma || [])[fr] || 0;
  const A = st.arj || { vis: false }; pose(arjun, tt, { talk: ta * 0.75, ...A, pos: off(A.pos || [0, 0, 0]) });
  const M = st.amma || { vis: false }; pose(amma, tt, { talk: tm * 0.8, ...M, pos: off(M.pos || [0, 0, 0]) });
  const E = st.ent || { vis: false }; pose(ent, tt, { ...E, pos: off(E.pos || [0, 0, 0]), blink: false });
  entGlow.intensity = (st.entGlow || 0) * 1.2;
  if (st.screen) screenMat.map = scr[st.screen];
  arjun.arms[1].hand.visible = !st.phoneCam; arjun.phone.scale.setScalar(st.phoneCam ? 1.35 : 1);
  phoneGlow.visible = !!(arjun.root.visible && arjun.phone.visible); if (phoneGlow.visible) { arjun.phone.updateWorldMatrix(true, false); arjun.phone.getWorldPosition(phoneGlow.position); phoneGlow.position.z += 0.15; phoneGlow.intensity = 1.5; }
  // stair follower shadow
  const fs = sets.stairShadow; fs.material.opacity = st.follower === 1 ? 0.7 : st.follower === 2 ? 0.92 : 0;
  if (sh.set === 'stairs' && !A.pos) { fs.position.set(1.08, 1.7, -0.6); fs.scale.setScalar(1.25); } else if (sh.set === 'stairs') { fs.scale.setScalar(1); const z = (A.pos ? A.pos[2] : -2.7) + 1.6; fs.position.set(1.08, 1.6 - z * 0.6 + 0.4 + (st.follower === 1 ? 0.04 * Math.abs(Math.sin(tt * 6)) : 0), z); }
  // camera
  let [p, look, fov] = st.cam;
  if (st.phoneCam) { arjun.phone.updateWorldMatrix(true, true); const pp = new THREE.Vector3(); arjun.phone.getWorldPosition(pp); const nrm = new THREE.Vector3(0, 0, 1).applyQuaternion(arjun.phone.getWorldQuaternion(new THREE.Quaternion())); const up = new THREE.Vector3(0, 1, 0).applyQuaternion(arjun.phone.getWorldQuaternion(new THREE.Quaternion()));
    const c = pp.clone().addScaledVector(nrm, st.phoneCam).addScaledVector(up, -0.01); p = [c.x - X, c.y, c.z]; look = [pp.x - X, pp.y + 0.02, pp.z]; cam.up.copy(up); } else cam.up.set(0, 1, 0); let sx = 0, sy = 0;
  for (const [t0, a] of SHAKES) { const d = tt - t0; if (d >= 0 && d < 0.6) { const e = a * Math.exp(-d * 7); sx += e * 0.08 * Math.sin(d * 90); sy += e * 0.06 * Math.sin(d * 77 + 1); } }
  const hand = 0.012; cam.position.set(X + p[0] + sx + hand * nz(tt * 0.7), p[1] + sy + hand * nz(tt * 0.6 + 3), p[2]);
  if (!st.phoneCam) fov = Math.max(fov, 37); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(X + look[0] + sx * 0.5, look[1] + sy * 0.5, look[2]);
  R.render(scene, cam);
  // composite
  ctx.drawImage(glc, 0, 0);
  ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(vig, 0, 0);
  // cut flash on hard reveal
  const dr = tt - rev12; if (dr >= 0 && dr < 0.1) { ctx.fillStyle = `rgba(255,255,255,${0.5 * (1 - dr / 0.1)})`; ctx.fillRect(0, 0, W, H); }
  ctx.globalAlpha = 0.07; ctx.globalCompositeOperation = 'overlay'; ctx.drawImage(grains[Math.floor(tt * 30) % 4], 0, 0, W, H); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  if (st.pill && lt < 2.6) pill(st.pill, 150); if (st.hook) pill('3:17 AM', 150, '#E0303A', '#fff', 40);
  if (st.sana) { ctx.font = '24px AB'; ctx.textAlign = 'center'; pill('● ON CALL · SANA', 150, 'rgba(20,160,90,0.92)', '#fff', 26); }
  if (st.hook && tt >= HOOK_ORDER && tt < HOOK_ORDER + 0.16) { // flash-frame: entity eyes
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); for (const s2 of [-1, 1]) { const ex = W / 2 + s2 * 120, ey = H * 0.42; const gr = ctx.createRadialGradient(ex, ey, 0, ex, ey, 110); gr.addColorStop(0, 'rgba(255,245,200,1)'); gr.addColorStop(0.18, 'rgba(255,200,90,0.9)'); gr.addColorStop(1, 'rgba(255,80,0,0)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.ellipse(ex, ey, 110, 60, s2 * -0.15, 0, 7); ctx.fill(); ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(ex, ey, 8, 30, 0, 0, 7); ctx.fill(); } }
  if (st.hook && tt < HOOK_ORDER + 0.5) { const f = Math.max(0, 1 - (tt - HOOK_ORDER) / 0.25); if (tt >= HOOK_ORDER + 0.16 && f > 0) { ctx.fillStyle = `rgba(255,255,255,${0.6 * f})`; ctx.fillRect(0, 0, W, H); } }
  if (!window.NOCAP) drawCaption(tt, st);
  return ov.toDataURL('image/jpeg', 0.93);
};
window.META = { END, BLACK, FPS };
window.READY = true;
