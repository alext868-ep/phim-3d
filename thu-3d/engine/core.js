// Lõi engine: renderer, tiện ích, vật liệu toon, hệ hạt, vòng sóng, hậu kỳ 2D (rung, loé, khung va chạm, phụ đề, chữ)
import * as THREE from 'three';
export { THREE };

export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const V3 = a => Array.isArray(a) ? new THREE.Vector3(a[0], a[1], a[2] ?? 0) : a.clone();
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const sm = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (t, a, b) => sm((t - a) / (b - a));
export const lin = (t, a, b) => clamp((t - a) / (b - a));
export const eIn = x => x * x * x, eOut = x => 1 - Math.pow(1 - x, 3);
export const deg = d => d * Math.PI / 180;
export function rnd(seed) { let s = (seed >>> 0) % 2147483647 || 1; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
export const hash = (i, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };

// ---------- dựng khung ----------
export function taoKhung(W, H) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H); renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  const out = document.createElement('canvas'); out.width = W; out.height = H; document.body.appendChild(out);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(35, W / H, 0.05, 400);
  return { renderer, out, cx: out.getContext('2d'), scene, camera, W, H };
}

// ---------- vật liệu ----------
const _grad = new THREE.DataTexture(new Uint8Array([85, 85, 85, 255, 175, 175, 175, 255, 255, 255, 255, 255]), 3, 1);
_grad.minFilter = _grad.magFilter = THREE.NearestFilter; _grad.needsUpdate = true;
export const toon = (c, map, o = {}) => new THREE.MeshToonMaterial({ color: c, gradientMap: _grad, map: map || null, ...o });
export const outlineMat = new THREE.MeshBasicMaterial({ color: 0x23160e, side: THREE.BackSide });
export function addOutline(mesh, w = 0.012) {
  const g = mesh.geometry; g.computeBoundingBox(); const s = new THREE.Vector3(); g.boundingBox.getSize(s);
  const o = new THREE.Mesh(g, outlineMat);
  o.scale.set(1 + 2 * w / Math.max(s.x, 1e-3), 1 + 2 * w / Math.max(s.y, 1e-3), 1 + 2 * w / Math.max(s.z, 1e-3));
  o.raycast = () => { }; mesh.add(o); return o;
}
let _laTam = null; export const laTam = () => _laTam ||= (() => { const t = canvasTex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 9; i++) { const x = 40 + r() * 176, y = 40 + r() * 176, L = 34 + r() * 26, a = r() * 6.283; g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = `rgb(${210 + r() * 45 | 0},${210 + r() * 45 | 0},${200 + r() * 40 | 0})`; g.beginPath(); g.moveTo(0, -L); g.quadraticCurveTo(L * 0.5, -L * 0.2, 0, L * 0.55); g.quadraticCurveTo(-L * 0.5, -L * 0.2, 0, -L); g.fill(); g.strokeStyle = 'rgba(120,120,110,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, -L * 0.9); g.lineTo(0, L * 0.5); g.stroke(); g.restore(); } });
  const m = toon(0xffffff, t, { side: THREE.DoubleSide, alphaTest: 0.5, transparent: false }); return m; })();
// V3 (phim-my-thuat 03/01/2027): khối lá dựng bằng IcosahedronGeometry + vật liệu xanh lá (bụi cây, tán cây đơn giản ở mọi bối cảnh) tự mọc tấm lá theo pháp tuyến → viền lởm chởm lá. Tắt: mesh(..., { la: false }) / shot "phu_la": false
let _phuLaKhoi = true; export const datPhuLaKhoi = v => { _phuLaKhoi = v !== false; };
const _cX = new THREE.Color(), _hsl = {};
function laXanh(mat) { if (!mat || Array.isArray(mat) || mat.transparent || !mat.color || mat.map) return false; mat.color.getHSL(_hsl); return _hsl.h > 0.17 && _hsl.h < 0.42 && _hsl.s > 0.2 && _hsl.l < 0.6; }
function phuLaKhoi(m) { const g = m.geometry, P = g.attributes.position, N = g.attributes.normal, r = g.parameters?.radius || 0.5; if (!N || r < 0.12) return;
  const n = Math.min(90, Math.round(18 + r * 40)), im = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), laTam(), n), o = new THREE.Object3D(), v = new THREE.Vector3(), c = new THREE.Color();
  for (let i = 0; i < n; i++) { const q = Math.floor(hash(i, r * 97) * P.count); v.fromBufferAttribute(N, q).normalize(); o.position.fromBufferAttribute(P, q).addScaledVector(v, r * 0.06); o.lookAt(o.position.clone().add(v)); o.rotateZ(hash(i, 3) * 6.283); o.rotateX((hash(i, 4) - 0.5) * 1.2); o.scale.setScalar(r * (0.55 + hash(i, 5) * 0.4)); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, c.copy(m.material.color).multiplyScalar(1.05 + hash(i, 6) * 0.4)); } // sáng hơn khối một chút: lá mép đón sáng, không thành chấm đen viền bụi
  im.castShadow = true; im.receiveShadow = false; m.add(im); }
export function mesh(geo, mat, parent, pos, o = {}) {
  const m = new THREE.Mesh(geo, mat); if (pos) m.position.set(...pos);
  if (o.rot) m.rotation.set(...o.rot); if (o.scale) (Array.isArray(o.scale) ? m.scale.set(...o.scale) : m.scale.setScalar(o.scale));
  m.castShadow = o.cast !== false; m.receiveShadow = o.receive !== false;
  parent.add(m); if (o.outline) addOutline(m, o.outline === true ? 0.012 : o.outline); if (_phuLaKhoi && o.la !== false && geo.type === 'IcosahedronGeometry' && laXanh(mat)) phuLaKhoi(m); return m;
}
// V3 (phim-my-thuat 03/01/2027): khối đá tự nhiên — hộp vát tròn mép + gồ ghề nhẹ theo vị trí (không nứt mép), thay cạnh dao cắt của BoxGeometry. box() tự dùng khi vật liệu đá (daMat → userData.khoiDa); o.vuong: true giữ hộp vuông; o.gho (0..1, mặc định 1) độ gồ ghề
const _boDa = {};
export function boDa(w, h, d, gho = 1) {
  const key = [w, h, d, gho].map(x => (+x).toFixed(3)).join(); if (_boDa[key]) return _boDa[key];
  const m = Math.min(w, h, d), r = Math.min(0.13, m * 0.24), sg = x => Math.max(3, Math.min(32, Math.ceil(x / 0.06)));
  const g = new THREE.BoxGeometry(w, h, d, sg(w), sg(h), sg(d)), P = g.attributes.position, hx = w / 2 - r, hy = h / 2 - r, hz = d / 2 - r, q = new THREE.Vector3(), c = new THREE.Vector3(), a = Math.min(0.09, m * 0.1) * gho;
  for (let i = 0; i < P.count; i++) { q.fromBufferAttribute(P, i); c.set(clamp(q.x, -hx, hx), clamp(q.y, -hy, hy), clamp(q.z, -hz, hz)); const n = q.clone().sub(c); if (n.lengthSq() < 1e-10) continue; n.normalize();
    const f = Math.sin(q.x * 3.1 + Math.sin(q.z * 2.3 + q.y * 1.7) * 1.9) * Math.cos(q.z * 2.9 - q.y * 2.6) * 0.65 + Math.sin(q.x * 9.1 + q.y * 8.3 - q.z * 7.7) * 0.25 + Math.sin(q.x * 23 - q.z * 19 + q.y * 17) * 0.1; // nhiễu theo vị trí: hai đỉnh trùng nhau ở mép dời như nhau
    q.copy(c).addScaledVector(n, r + a * f * (q.y < -h / 2 + 0.001 ? 0 : 1)); P.setXYZ(i, q.x, q.y, q.z); } // mặt đáy giữ phẳng (đặt lên nền)
  g.computeVertexNormals(); _boDa[key] = g; return g;
}
export function box(parent, w, h, d, mat, pos, o = {}) { return mesh(mat?.userData?.khoiDa && !o.vuong && Math.min(w, h, d) > 0.05 ? boDa(w, h, d, o.gho ?? 1) : new THREE.BoxGeometry(w, h, d), mat, parent, pos, { outline: true, ...o }); }

// texture vẽ bằng canvas
export function canvasTex(w, h, draw, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); }
  return t;
}
export function woodTex(base = '#a07450', seed = 7) {
  return canvasTex(256, 256, (g) => {
    g.fillStyle = base; g.fillRect(0, 0, 256, 256); const r = rnd(seed);
    for (let i = 0; i < 46; i++) { g.strokeStyle = `rgba(60,35,15,${0.08 + r() * 0.18})`; g.lineWidth = 1 + r() * 2; g.beginPath(); const y = r() * 256; g.moveTo(0, y); g.bezierCurveTo(80, y + r() * 10 - 5, 170, y + r() * 10 - 5, 256, y + r() * 6 - 3); g.stroke(); }
  });
}
export function noiseTex(base, dots, n = 2500, rep = [8, 8], seed = 3, size = 512) {
  return canvasTex(size, size, (g, w, h) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h); const r = rnd(seed);
    for (let i = 0; i < n; i++) { const [c, a] = dots[(r() * dots.length) | 0]; g.fillStyle = `rgba(${c},${a * (0.4 + r())})`; const rr = 1 + r() * 4; g.beginPath(); g.ellipse(r() * w, r() * h, rr * 2, rr, r() * 3, 0, 7); g.fill(); }
  }, rep);
}
export function glowTex() {
  return canvasTex(128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,0.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); });
}

// ---------- hệ hạt (cộng sáng / thường) ----------
export function makePoints(scene, camera, H, n, additive) {
  // hạt = tấm vuông instanced hướng máy, KHÔNG dùng THREE.Points: GPU chặn cỡ điểm (Mac ~511 px) nên ở 1080p mây/khói vỡ thành đốm tròn, mỗi máy một khác
  const g = new THREE.InstancedBufferGeometry(); g.instanceCount = 0;
  const pos = new Float32Array(n * 3), col = new Float32Array(n * 4), size = new Float32Array(n);
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-0.5, -0.5, 0, 0.5, -0.5, 0, 0.5, 0.5, 0, -0.5, 0.5, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]);
  g.setAttribute('tam', new THREE.InstancedBufferAttribute(pos, 3)); g.setAttribute('mau', new THREE.InstancedBufferAttribute(col, 4)); g.setAttribute('size', new THREE.InstancedBufferAttribute(size, 1));
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending,
    vertexShader: `attribute float size; attribute vec3 tam; attribute vec4 mau; varying vec4 vc; varying vec2 uvh;
      void main(){ vc = mau; uvh = position.xy; vec4 mv = modelViewMatrix*vec4(tam,1.); vec4 p = projectionMatrix*mv;
        if (p.w < .05) { gl_Position = vec4(2.,2.,2.,1.); return; }
        float d = min(size*projectionMatrix[1][1], 2.13*p.w); // trần ~1.06 chiều cao khung, mọi độ phân giải như nhau
        p.xy += position.xy*d*vec2(projectionMatrix[0][0]/projectionMatrix[1][1], 1.); gl_Position = p; }`,
    fragmentShader: additive
      ? `varying vec4 vc; varying vec2 uvh; void main(){ float d = length(uvh)*2.; float a = exp(-d*d*3.5)*(1.-smoothstep(.85,1.,d)); float core = exp(-d*d*28.); gl_FragColor = vec4(vc.rgb*a + mix(vec3(1.), vc.rgb, .6)*core*.6*vc.a, 1.)*vc.a; }`
      : `varying vec4 vc; varying vec2 uvh; void main(){ float d = length(uvh)*2.; float a = (1.-smoothstep(.3,1.,d)); gl_FragColor = vec4(vc.rgb, vc.a*a); }`
  });
  const p = new THREE.Mesh(g, m); p.frustumCulled = false; p.renderOrder = additive ? 10 : 9; scene.add(p);
  const sys = { n, k: 0 };
  sys.emit = (v, s, c, a = 1) => { if (sys.k >= n || a <= 0.003) return; const i = sys.k++; pos[i * 3] = v.x; pos[i * 3 + 1] = v.y; pos[i * 3 + 2] = v.z; col[i * 4] = c[0]; col[i * 4 + 1] = c[1]; col[i * 4 + 2] = c[2]; col[i * 4 + 3] = a; size[i] = s; };
  sys.begin = () => { sys.k = 0; };
  sys.end = () => { g.instanceCount = sys.k; for (const a of ['tam', 'mau', 'size']) g.attributes[a].needsUpdate = true; };
  return sys;
}

// ---------- hậu kỳ 2D ----------
export class HauKy {
  constructor(k) { Object.assign(this, k); this.ghosts = [0, 1, 2].map(() => { const c = document.createElement('canvas'); c.width = k.W; c.height = k.H; return c; }); }
  // o: {shake, impact:1|2, ghost, flash, speed:[x,y,a], fade, tint, bars, sub:[{text,kieu}], chu:[{text,kieu,a}]}
  ve(o, frame, cut) {
    const { cx, W, H, renderer } = this;
    const shake = o.shake || 0; const dx = shake * (hash(frame, 50) - 0.5) * 2, dy = shake * (hash(frame, 51) - 0.5) * 2;
    const sc = 1 + Math.min(0.06, shake / W * 2.5);
    cx.save(); cx.filter = o.impact === 1 ? 'grayscale(1) invert(1) contrast(6) brightness(1.2)' : o.impact === 2 ? 'grayscale(1) contrast(4) brightness(1.6)' : (o.loc || 'none');
    cx.fillStyle = '#000'; cx.fillRect(0, 0, W, H);
    cx.translate(W / 2 + dx, H / 2 + dy); cx.scale(sc, sc); cx.drawImage(renderer.domElement, -W / 2, -H / 2); cx.restore();
    if (o.ghost && !cut) { cx.save(); cx.globalCompositeOperation = 'screen'; this.ghosts.forEach((g, i) => { cx.globalAlpha = 0.32 - i * 0.09; cx.drawImage(g, 0, 0); }); cx.restore(); }
    if (o.speed) {
      const [sx, sy, a] = o.speed; cx.save(); cx.strokeStyle = '#fff'; const r = rnd(frame * 7 + 3);
      for (let i = 0; i < 110; i++) { const an = r() * 6.283, r0 = (0.32 + r() * 0.25) * W, r1 = r0 + (0.2 + r() * 0.4) * W; cx.globalAlpha = a * (0.25 + r() * 0.5); cx.lineWidth = 1 + r() * 3; cx.beginPath(); cx.moveTo(sx * W + Math.cos(an) * r0, sy * H + Math.sin(an) * r0 * 0.7); cx.lineTo(sx * W + Math.cos(an) * r1, sy * H + Math.sin(an) * r1 * 0.7); cx.stroke(); }
      cx.restore();
    }
    if (o.flash > 0.01) { cx.save(); cx.globalCompositeOperation = 'screen'; cx.fillStyle = `rgba(255,250,235,${o.flash})`; cx.fillRect(0, 0, W, H); cx.restore(); }
    if (o.tint) { cx.save(); cx.globalCompositeOperation = o.tint[1] || 'multiply'; cx.fillStyle = o.tint[0]; cx.fillRect(0, 0, W, H); cx.restore(); }
    const vg = cx.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.05); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(10,0,20,${o.vignette ?? 0.45})`);
    cx.fillStyle = vg; cx.fillRect(0, 0, W, H);
    const bar = H * (o.bars ?? 0.06); if (bar > 0) { cx.fillStyle = '#000'; cx.fillRect(0, 0, W, bar); cx.fillRect(0, H - bar, W, bar); }
    if (o.fade > 0) { cx.fillStyle = `rgba(0,0,0,${Math.min(1, o.fade)})`; cx.fillRect(0, 0, W, H); }
    for (const c of o.chu || []) this.chu(c);
    for (const s of o.sub || []) this.sub(s);
    const g = this.ghosts.pop(); g.getContext('2d').drawImage(renderer.domElement, 0, 0); this.ghosts.unshift(g);
    if (cut) this.ghosts.forEach(c => c.getContext('2d').drawImage(renderer.domElement, 0, 0));
  }
  sub(s) { // phụ đề dưới
    const { cx, W, H } = this; const fs = Math.round(H * 0.042);
    cx.save(); cx.globalAlpha = s.a ?? 1; cx.font = `${s.nghi ? 'italic ' : ''}bold ${fs}px Arial, "Segoe UI", sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'alphabetic';
    const lines = wrap(cx, s.text, W * 0.8); let y = H * 0.915 - (lines.length - 1) * fs * 1.15;
    { let yy = y; for (const l of lines) { const w = cx.measureText(l).width + fs * 0.9, h = fs * 1.18; const x0 = W / 2 - w / 2, y0 = yy - fs * 0.9; // B9: nền mờ bo góc sau từng dòng — đọc được cả trên trời trắng
        cx.fillStyle = 'rgba(0,0,0,0.34)'; cx.beginPath(); if (cx.roundRect) cx.roundRect(x0, y0, w, h, fs * 0.3); else cx.rect(x0, y0, w, h); cx.fill(); yy += fs * 1.15; } }
    for (const l of lines) { cx.lineWidth = fs * 0.19; cx.strokeStyle = 'rgba(0,0,0,0.9)'; cx.lineJoin = 'round'; cx.strokeText(l, W / 2, y); cx.fillStyle = s.mau || (s.nghi ? '#dfe9ff' : '#fff'); cx.fillText(l, W / 2, y); y += fs * 1.15; }
    cx.restore();
  }
  chu(c) { // chữ trên hình: goc | giua | tieu-de | nho
    const { cx, W, H } = this; cx.save(); cx.globalAlpha = c.a ?? 1;
    if (c.kieu === 'tieu-de') {
      const fs = H * 0.13; cx.font = `bold ${fs}px "Microsoft YaHei", "Times New Roman", serif`; cx.textAlign = 'center';
      cx.shadowColor = 'rgba(120,200,255,0.9)'; cx.shadowBlur = fs * 0.35; cx.fillStyle = '#f4f8ff'; cx.fillText(c.text, W / 2, H * 0.47);
      if (c.phu) { cx.shadowBlur = 8; cx.font = `bold ${H * 0.045}px Arial, sans-serif`; cx.fillStyle = '#ffe9c0'; cx.fillText(c.phu, W / 2, H * 0.58); }
    } else if (/^Tập sau/.test(c.text || '')) { // B13: "Tập sau: …" luôn ở dải trên cùng — không đè mặt, không chồng phụ đề dưới
      const fs = H * 0.045; cx.font = `bold ${fs}px Arial, sans-serif`; cx.textAlign = 'center'; const w = cx.measureText(c.text).width + fs * 1.4, y = H * 0.1;
      cx.fillStyle = 'rgba(0,0,0,0.5)'; cx.beginPath(); if (cx.roundRect) cx.roundRect(W / 2 - w / 2, y - fs * 1.05, w, fs * 1.5, fs * 0.35); else cx.rect(W / 2 - w / 2, y - fs * 1.05, w, fs * 1.5); cx.fill();
      cx.lineWidth = fs * 0.12; cx.strokeStyle = 'rgba(0,0,0,0.85)'; cx.strokeText(c.text, W / 2, y); cx.fillStyle = '#ffe9c0'; cx.fillText(c.text, W / 2, y);
    } else if (c.kieu === 'goc') {
      const fs = H * 0.036; cx.font = `bold ${fs}px Arial, sans-serif`; cx.textAlign = 'left';
      const w = cx.measureText(c.text).width; cx.fillStyle = 'rgba(0,0,0,0.45)'; cx.fillRect(W * 0.05 - fs * 0.5, H * 0.1, w + fs, fs * 1.6);
      cx.fillStyle = '#fff3d8'; cx.fillText(c.text, W * 0.05, H * 0.1 + fs * 1.15);
    } else {
      const fs = H * (c.kieu === 'giua' ? 0.06 : 0.042); cx.font = `bold ${fs}px Arial, sans-serif`; cx.textAlign = 'center';
      cx.lineWidth = fs * 0.14; cx.strokeStyle = 'rgba(0,0,0,0.85)'; cx.strokeText(c.text, W / 2, H * (c.y ?? 0.5)); cx.fillStyle = c.mau || '#fff'; cx.fillText(c.text, W / 2, H * (c.y ?? 0.5));
    }
    cx.restore();
  }
}
function wrap(cx, text, maxW) {
  const words = text.split(' '); const lines = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (cx.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur); return lines;
}
// nhiễu 3 chiều dùng chung cho các shader: h3 (băm), n3 (mượt), fb (nhiều tầng)
export const NHIEU_GLSL = 'float h3(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); } float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y), mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); } float fb(vec3 p){ float s = 0.0, a = 0.5; for (int i = 0; i < 5; i++) { s += a * n3(p); p = p * 2.03 + 7.1; a *= 0.5; } return s; }';
