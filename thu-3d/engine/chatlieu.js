// Chất liệu + đạo cụ có hình khối thật (review thẩm mỹ 01/01/2027): đá vân nứt, khối đá lồi lõm, nhũ đá, xương/ sọ, lá thư có chữ + nếp gấp, tia sáng lọt khe
import { THREE, V, V3, clamp, lerp, rnd, hash, toon, mesh, canvasTex } from './core.js';
import { matDaThat } from './kientruc.js'; // V11: đá có normal thật CC0 (phim-kien-truc)

// nhiễu 3D rẻ (tổng sin) — đủ cho đá lồi lõm, không cần thư viện
export const nhieu = (x, y, z, s = 1) => (Math.sin(x * 1.7 * s + Math.sin(z * 2.3 * s)) * Math.cos(y * 1.9 * s + Math.sin(x * 1.3 * s)) + 0.5 * Math.sin((x + y) * 3.7 * s + z * 2.9 * s) * Math.cos(z * 4.1 * s - x * 1.1 * s) + 0.25 * Math.sin(x * 7.3 * s - y * 6.1 * s + z * 5.3 * s)) / 1.75;

// vân đá: nền loang + vết nứt + rêu (tuỳ chọn) — canvas, lặp
const _tex = {};
export function vanDa(mau = '#6a6258', reu = 0, seed = 1) {
  const key = mau + reu + seed; if (_tex[key]) return _tex[key];
  const t = canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = mau; g.fillRect(0, 0, w, h); const r = rnd(seed);
    for (let i = 0; i < 2200; i++) { const a = r(); g.fillStyle = a < 0.5 ? `rgba(0,0,0,${0.04 + r() * 0.1})` : `rgba(255,245,225,${0.03 + r() * 0.08})`; const s = 2 + r() * 14; g.beginPath(); g.ellipse(r() * w, r() * h, s, s * (0.4 + r() * 0.6), r() * 3, 0, 6.3); g.fill(); }
    g.strokeStyle = 'rgba(20,16,12,0.55)'; for (let i = 0; i < 26; i++) { g.lineWidth = 0.6 + r() * 1.6; g.beginPath(); let x = r() * w, y = r() * h; g.moveTo(x, y); for (let k = 0; k < 7; k++) { x += (r() - 0.5) * 60; y += (r() - 0.3) * 40; g.lineTo(x, y); } g.stroke(); }
    if (reu) for (let i = 0; i < 260 * reu; i++) { g.fillStyle = `rgba(${70 + r() * 30 | 0},${95 + r() * 40 | 0},${40 + r() * 20 | 0},${0.15 + r() * 0.25})`; const s = 3 + r() * 18; g.beginPath(); g.arc(r() * w, r() * h * 0.6, s, 0, 6.3); g.fill(); }
  }); t.wrapS = t.wrapT = THREE.RepeatWrapping; _tex[key] = t; return t;
}
export const daMat = (mau, reu, rep = 2, o = {}) => { const t = vanDa(mau, reu).clone(); t.needsUpdate = true; t.repeat.set(rep, rep); const { vuong, ...o2 } = o; const m = matDaThat(t, rep, o2); if (vuong !== true) m.userData.khoiDa = true; return m; }; // V3: userData.khoiDa → box() dựng khối đá vát mép gồ ghề (o.vuong: true = đá đẽo vuông) // màu vân canvas + normal đá CC0, bán tả thực (?kt_tex=0 / ?kt_toon=1: như cũ)

// khối đá lồi lõm (thay hình nón/ hộp trơn)
export function daKhoi(parent, pos, s = 0.5, seed = 1, o = {}) {
  const g = new THREE.IcosahedronGeometry(1, 2); const P = g.attributes.position; const sx = o.det ?? 1;
  for (let i = 0; i < P.count; i++) { const v = V(P.getX(i), P.getY(i), P.getZ(i)); const n = nhieu(v.x + seed, v.y + seed * 0.7, v.z - seed, 1.6 * sx); v.multiplyScalar(1 + 0.28 * n); if (v.y < -0.35) v.y = -0.35 + (v.y + 0.35) * 0.2; P.setXYZ(i, v.x, v.y * (o.cao ?? 0.7), v.z); }
  g.computeVertexNormals();
  const m = mesh(g, o.mat || daMat(o.mau || '#6e675c', o.reu ?? 0.6, 1), parent, pos, { scale: [s, s, s], rot: [0, hash(seed, 3) * 6, 0], outline: s < 0.12 ? false : 0.02 });
  m.position.y += s * 0.2; return m;
}
// nhũ đá (trần) / măng đá (sàn): hình nón lồi lõm, có đốt
export function nhuDa(parent, pos, dai = 0.6, r = 0.08, xuong = true, mat) {
  const g = new THREE.ConeGeometry(r, dai, 7, 6, false); const P = g.attributes.position;
  for (let i = 0; i < P.count; i++) { const y = P.getY(i); const k = 1 + 0.25 * Math.sin(y * 18 + i) + 0.12 * Math.sin(i * 1.7); P.setX(i, P.getX(i) * k); P.setZ(i, P.getZ(i) * k); }
  g.computeVertexNormals(); const m = mesh(g, mat || daMat('#8a8070', 0, 1), parent, pos, { rot: [xuong ? Math.PI : 0, hash(pos[0] * 9 | 0, 2) * 6, 0], outline: 0.004 });
  m.position.y += (xuong ? -1 : 1) * dai / 2; return m;
}

// xương: xương dài (thân + hai đầu khớp), sọ (hộp sọ + hốc mắt + hàm), lồng ngực (xương sống + cung sườn)
const _mx = {}; const mauXuong = (k = 0) => _mx[k] || (_mx[k] = toon([0xe6dcc6, 0xd8ccb0, 0xcabd9c][k % 3]));
export function xuongDai(parent, pos, dai = 0.3, seed = 1) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const m = mauXuong(seed); const r = 0.012 + dai * 0.03;
  mesh(new THREE.CylinderGeometry(r * 0.8, r, dai, 7), m, g, [0, 0, 0], { rot: [0, 0, Math.PI / 2], outline: 0.003 });
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) mesh(new THREE.SphereGeometry(r * 1.35, 7, 5), m, g, [sx * dai / 2, 0, sz * r * 0.9], { outline: 0.003 });
  g.rotation.y = hash(seed, 4) * 6.28; g.position.y += r * 1.2; return g;
}
export function so(parent, pos, c = 0.12, seed = 1, nguoi = false) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const m = mauXuong(seed + 1), den = toon(0x1a1410);
  mesh(new THREE.SphereGeometry(c * 0.5, 12, 9), m, g, [0, c * 0.45, nguoi ? 0 : -c * 0.15], { scale: nguoi ? [0.9, 1, 1.1] : [0.85, 0.75, 1.1], outline: 0.004 });
  if (!nguoi) mesh(new THREE.BoxGeometry(c * 0.35, c * 0.28, c * 0.7), m, g, [0, c * 0.3, c * 0.35], { outline: 0.004 }); // mõm thú
  for (const sx of [-1, 1]) mesh(new THREE.SphereGeometry(c * 0.11, 8, 6), den, g, [sx * c * 0.17, c * 0.48, nguoi ? c * 0.38 : c * 0.18], { outline: false });
  mesh(new THREE.BoxGeometry(c * 0.36, c * 0.1, nguoi ? c * 0.3 : c * 0.6), m, g, [0, c * 0.08, nguoi ? c * 0.25 : c * 0.35], { outline: 0.003 }); // hàm dưới
  g.rotation.set((hash(seed, 2) - 0.5) * 0.6, hash(seed, 3) * 6.28, (hash(seed, 5) - 0.5) * 0.8); return g;
}
export function longNguc(parent, pos, dai = 0.5, seed = 1) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const m = mauXuong(seed);
  for (let i = 0; i < 9; i++) mesh(new THREE.SphereGeometry(0.022, 6, 5), m, g, [0, 0.03, -dai / 2 + i * dai / 8], { scale: [1, 0.8, 1.3], outline: 0.002 });
  for (let i = 0; i < 6; i++) for (const sx of [-1, 1]) { const r = 0.09 + Math.sin(i / 5 * Math.PI) * 0.04; const rib = mesh(new THREE.TorusGeometry(r, 0.008, 4, 10, Math.PI * 0.8), m, g, [0, 0.03, -dai * 0.35 + i * dai * 0.13], { rot: [0, Math.PI / 2, sx > 0 ? 0.4 : Math.PI - 0.4], outline: 0.002 }); rib.rotation.order = 'YZX'; }
  g.rotation.y = hash(seed, 7) * 6.28; g.rotation.z = Math.PI / 2 * 0.15; return g;
}
// bãi xương rải trong hang: trả về [[obj, p0], ...] (hiệu ứng 'hut' dùng để hút xương)
export function baiXuong(parent, n = 46, vung = [[-1.2, 2.6], [-1.3, 1.2]], seed = 3) {
  const out = []; const r = rnd(seed);
  for (let i = 0; i < n; i++) { const p = [lerp(vung[0][0], vung[0][1], r()), 0, lerp(vung[1][0], vung[1][1], r())]; const k = r();
    const o = k < 0.62 ? xuongDai(parent, p, 0.14 + r() * 0.3, i) : k < 0.8 ? so(parent, p, 0.08 + r() * 0.1, i, r() < 0.15) : k < 0.92 ? longNguc(parent, p, 0.3 + r() * 0.3, i) : mesh(new THREE.SphereGeometry(0.025, 6, 5), mauXuong(i), parent, p, { scale: [1.4, 0.7, 1], outline: 0.002 });
    out.push([o, o.position.clone()]); }
  return out;
}

// lá thư: giấy ngả vàng, chữ viết tay theo dòng dọc, nếp gấp ba, mép hơi quăn
const _thu = {};
export function laThu(parent, pos, c = 0.2, o = {}) {
  const key = o.chu || 'x'; if (!_thu[key]) _thu[key] = canvasTex(512, 384, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#efe2c2'); gr.addColorStop(1, '#dcc89e'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    const r = rnd(7); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(120,90,50,${r() * 0.06})`; g.fillRect(r() * w, r() * h, 2 + r() * 6, 1 + r() * 3); }
    g.fillStyle = 'rgba(40,28,20,0.85)'; g.font = 'italic 600 30px "Times New Roman", "Liberation Serif", serif';
    const dong = (o.chu || 'Cha mẹ kính yêu,|con đi tìm đường tu tiên.|Cha mẹ đừng lo cho con.|Thiết Trụ bất hiếu|xin được lạy tạ.|— con, Thiết Trụ').split('|');
    dong.forEach((d, i) => { g.save(); g.translate(40, 60 + i * 52); g.rotate((r() - 0.5) * 0.03); g.fillText(d, 0, 0); g.restore(); });
    g.strokeStyle = 'rgba(120,90,60,0.35)'; g.lineWidth = 2; for (const x of [w / 3, w * 2 / 3]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } // nếp gấp
  });
  const geo = new THREE.PlaneGeometry(c, c * 0.75, 12, 6); const P = geo.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i) / c + 0.5, y = P.getY(i) / (c * 0.75) + 0.5; const gap = Math.abs(((x * 3) % 1) - 0.5) * 2; P.setZ(i, c * (0.025 * gap + 0.04 * Math.pow(Math.max(0, y - 0.8), 2) * 6 + 0.02 * Math.pow(Math.max(0, 0.15 - x), 2) * 40)); }
  geo.computeVertexNormals(); const g = new THREE.Group(); g.position.set(...pos); parent.add(g);
  mesh(geo, toon(0xffffff, _thu[key], { side: THREE.DoubleSide }), g, [0, 0.004, 0], { rot: [-Math.PI / 2, 0, o.xoay ?? 0.2], outline: false }).receiveShadow = false; return g; // giấy mỏng tự đổ bóng thành vằn
}

// tia sáng lọt khe (nón mờ cộng sáng) + bụi lơ lửng trong tia
export function tiaSang(k, goc, dich, r0 = 0.3, r1 = 1.2, o = {}) {
  const A = V3(goc), B = V3(dich); const L = A.distanceTo(B); const geo = new THREE.CylinderGeometry(r0, r1, L, 24, 1, true); geo.translate(0, -L / 2, 0);
  const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { c: { value: new THREE.Color(o.mau ?? 0xfff0d0) }, a: { value: o.manh ?? 0.22 } },
    vertexShader: 'varying float vy; varying vec3 vn, vv; void main(){ vy = -position.y; vec4 mv = modelViewMatrix*vec4(position,1.); vn = normalize(normalMatrix*normal); vv = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }',
    fragmentShader: `uniform vec3 c; uniform float a; varying float vy; varying vec3 vn, vv; void main(){ float f = pow(abs(dot(vn, vv)), 1.5); float d = clamp(1. - vy / ${L.toFixed(3)}, 0., 1.); gl_FragColor = vec4(c * a * f * (0.35 + 0.65 * d), 1.); }` });
  const m = new THREE.Mesh(geo, mat); m.position.copy(A); m.quaternion.setFromUnitVectors(V(0, -1, 0), B.clone().sub(A).normalize()); m.renderOrder = 8; k.scene.add(m);
  const n = o.bui ?? 60; k.capNhat.push(t => { for (let i = 0; i < n; i++) { const u = hash(i, 1), w = (hash(i, 2) - 0.5) * 2, q = (hash(i, 3) - 0.5) * 2; const p = A.clone().lerp(B, u); const rr = lerp(r0, r1, u) * 0.8; p.add(V(w * rr + Math.sin(t * 0.3 + i) * 0.05, Math.sin(t * 0.2 + i * 1.3) * 0.08, q * rr)); k.FX.emit(p, 0.03, [1, 0.95, 0.85], 0.55 * (0.5 + 0.5 * Math.sin(t * 1.5 + i))); } });
  return m;
}
