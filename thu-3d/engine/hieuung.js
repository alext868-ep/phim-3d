// HieuUng + đạo cụ: phi kiếm, vệt sáng, lá bay, bụi nắng, khói tẩu; sách, tẩu tre, bát, đũa, tay nải, chén
import { THREE, V, V3, clamp, lerp, sm, lin, eIn, eOut, hash, toon, addOutline, mesh, box, woodTex, deg } from './core.js';
import { khoi } from './boicanh.js';

export const MAU = { lam: [0.3, 0.65, 1.0], lam2: [0.6, 0.9, 1.0], vang: [1.0, 0.78, 0.3], vang2: [1.0, 0.95, 0.7], trang: [1, 1, 1] };

export function kiem(k, mauLuoi = 0xd8f2ff, mauCan = 0x2a5a9a) {
  const g = new THREE.Group();
  const sh = new THREE.Shape(); sh.moveTo(-0.035, 0); sh.lineTo(0.035, 0); sh.lineTo(0.03, 0.75); sh.lineTo(0, 0.86); sh.lineTo(-0.03, 0.75); sh.closePath();
  const bl = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 0.008, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 1 }), new THREE.MeshBasicMaterial({ color: mauLuoi }));
  bl.position.z = -0.004; g.add(bl);
  const gd = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.035, 0.05), toon(mauCan)); g.add(gd); addOutline(gd, 0.006);
  const h = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.2, 8), toon(0x3a2418)); h.position.y = -0.11; g.add(h);
  k.scene.add(g); return g;
}
// điểm trên đường [[t,x,y,z],...] (nội suy trơn)
export function duong(pts, t) {
  if (t <= pts[0][0]) return V(pts[0][1], pts[0][2], pts[0][3]);
  for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1]; if (t <= b[0]) { const u = sm((t - a[0]) / (b[0] - a[0])); return V(lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)); } }
  const z = pts[pts.length - 1]; return V(z[1], z[2], z[3]);
}
// phi kiếm bay theo đường + vệt sáng (kiểu danh.html)
export function phiKiem(k, o) {
  const s = kiem(k, o.mauLuoi, o.mauCan); s.scale.setScalar(o.co || 1.3); const col = MAU[o.mau || 'lam'], col2 = MAU[(o.mau || 'lam') + '2'] || MAU.trang;
  k.capNhat.push(t => {
    const on = t >= (o.tu ?? -1) && t <= (o.den ?? 1e9); s.visible = on; if (!on) return;
    const p = duong(o.duong, t), p2 = duong(o.duong, t - 0.02); const v = p.clone().sub(p2); const spd = v.length() / 0.02;
    s.position.copy(p); if (o.nam) s.quaternion.setFromUnitVectors(V(0, 1, 0), spd > 0.3 ? v.normalize() : V(1, 0, 0)); else if (spd > 0.3) s.quaternion.setFromUnitVectors(V(0, 1, 0), v.normalize());
    const gl = o.sang ?? 1;
    k.FX.emit(p, 0.55 * gl, col, 0.5); k.FX.emit(p, 0.25, col2, 0.9);
    for (let j = 1; j < (o.vet || 26); j++) { const q = duong(o.duong, t - j * 0.012); const a = 1 - j / (o.vet || 26); k.FX.emit(q, (0.32 * a + 0.05) * gl, col, 0.55 * a * clamp(spd / 6)); if (j % 2 === 0) k.FX.emit(q, 0.08 * gl, col2, 0.7 * a * clamp(spd / 6)); }
  });
  return s;
}
export function vetSang(k, o) { // vệt sáng lam vút qua trời (xa)
  k.capNhat.push(t => {
    if (t < o.tu || t > o.den + 0.6) return; const u = lin(t, o.tu, o.den);
    const A = V3(o.a), B = V3(o.b); const head = A.clone().lerp(B, eIn(u * 0.5 + u * 0.5));
    const col = MAU[o.mau || 'lam'];
    for (let j = 0; j < 60; j++) { const uu = Math.max(0, u - j * 0.006); const q = A.clone().lerp(B, uu); const a = (1 - j / 60) * (t > o.den ? 1 - (t - o.den) / 0.6 : 1); k.FX.emit(q, (o.co || 1.2) * (1 - j / 80), j < 3 ? MAU.trang : col, a * 0.8); }
    if (t <= o.den) k.FX.emit(head, (o.co || 1.2) * 3, col, 0.5);
  });
}
export function laBay(k, o = {}) {
  const leaves = []; const n = o.n || 40; const mau = o.mau || [0xc86a2a, 0xa8a040, 0xd89040, 0x7a8a30];
  for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(0.07, 0.045), toon(mau[i % mau.length], null, { side: THREE.DoubleSide })); k.scene.add(m); leaves.push(m); }
  const c = V3(o.tam || [0, 0, 0]), R = o.r || 7;
  k.capNhat.push(t => leaves.forEach((m, i) => {
    const sp = (o.toc || 1.6) + hash(i, 40) * 1.2; const x = R - ((hash(i, 41) * 2 * R + t * sp) % (2 * R));
    m.position.set(c.x + x, c.y + 0.2 + hash(i, 42) * (o.cao || 2.6) + 0.3 * Math.sin(t * 2 + i), c.z + (hash(i, 43) - 0.5) * R * 1.2);
    m.rotation.set(t * (3 + hash(i, 44) * 4), t * 2 + i, t * (2 + hash(i, 45) * 3));
  }));
}
export function buiNang(k, o = {}) { const c = V3(o.tam || [0, 0, 0]); k.capNhat.push(t => { for (let i = 0; i < (o.n || 120); i++) { const x = (hash(i, 1) - 0.5) * (o.r || 8), z = (hash(i, 2) - 0.5) * (o.r || 8), y = 0.3 + hash(i, 3) * 2.6; k.FX.emit(V(c.x + x + Math.sin(t * 0.4 + i) * 0.2, c.y + y + 0.1 * Math.sin(t * 0.3 + i), c.z + z), 0.02, o.mau || [1, 0.85, 0.6], o.a || 0.35); } }); }
export function domSang(k, o = {}) { // đom đóm / hạt linh khí đêm
  const c = V3(o.tam || [0, 0, 0]); k.capNhat.push(t => { for (let i = 0; i < (o.n || 40); i++) { const x = (hash(i, 11) - 0.5) * (o.r || 10), z = (hash(i, 12) - 0.5) * (o.r || 10), y = 0.4 + hash(i, 13) * 2; const a = 0.5 + 0.5 * Math.sin(t * 3 + i * 2); k.FX.emit(V(c.x + x + Math.sin(t * 0.5 + i) * 0.4, y + 0.2 * Math.sin(t + i), c.z + z), 0.05, [0.8, 1, 0.5], a * 0.7); } }); }

// ---------- đạo cụ ----------
export function doVat(ten) {
  const g = new THREE.Group();
  if (ten === 'sach') {
    mesh(new THREE.BoxGeometry(0.15, 0.025, 0.21), toon(0x8a6a3a), g, [0, 0, 0], { outline: 0.004 });
    mesh(new THREE.BoxGeometry(0.14, 0.018, 0.2), toon(0xe8dcc0), g, [0.004, 0, 0]);
    mesh(new THREE.BoxGeometry(0.03, 0.001, 0.12), toon(0x5a3a1a), g, [0.03, 0.0135, 0]);
  } else if (ten === 'hai-sach') { g.add(doVat('sach')); const b = doVat('sach'); b.position.y = 0.03; b.rotation.y = 0.15; g.add(b); }
  else if (ten === 'tau') { // tẩu tre dài thẳng
    mesh(new THREE.CylinderGeometry(0.008, 0.009, 0.55, 8), toon(0xb09a5a), g, [0, 0.27, 0], { outline: 0.003 });
    for (const y of [0.12, 0.3, 0.45]) mesh(new THREE.CylinderGeometry(0.011, 0.011, 0.012, 8), toon(0x8a7a40), g, [0, y, 0]);
    mesh(new THREE.CylinderGeometry(0.02, 0.014, 0.05, 10), toon(0x3a2a1a), g, [0, 0.56, 0.015], { rot: [0.5, 0, 0], outline: 0.003 });
    g.userData.dau = V(0, 0.58, 0.03);
  } else if (ten === 'bat') { mesh(new THREE.SphereGeometry(0.06, 14, 8, 0, 6.3, Math.PI / 2, Math.PI / 2), toon(0xd8ccb4), g, [0, 0, 0], { rot: [Math.PI, 0, 0], outline: 0.004 }); mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.005, 12), toon(0xf4f0e8), g, [0, 0.045, 0]); }
  else if (ten === 'dua') { for (const x of [-0.006, 0.006]) mesh(new THREE.CylinderGeometry(0.003, 0.002, 0.22, 5), toon(0x7a5a30), g, [x, 0.11, 0]); }
  else if (ten === 'tay-nai') { mesh(new THREE.SphereGeometry(0.16, 14, 10), toon(0x6a7a8a), g, [0, 0, 0], { scale: [1.2, 0.85, 0.9], outline: 0.008 }); mesh(new THREE.TorusGeometry(0.06, 0.015, 6, 12), toon(0x6a7a8a), g, [0, 0.14, 0]); }
  else if (ten === 'gay') { mesh(new THREE.CylinderGeometry(0.013, 0.016, 1.0, 8), toon(0x6a4a2a), g, [0, -0.45, 0], { outline: 0.003 }); }
  else if (ten === 'bua') { mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.26, 8), toon(0x8a6a40), g, [0, 0.1, 0]); box(g, 0.1, 0.05, 0.05, toon(0x4a4a4a), [0, 0.22, 0]); }
  else if (ten === 'chen') { mesh(new THREE.CylinderGeometry(0.03, 0.022, 0.045, 12), toon(0xd8ccb4), g, [0, 0, 0], { outline: 0.003 }); }
  else if (ten === 'qua') { mesh(new THREE.BoxGeometry(0.25, 0.18, 0.18), toon(0xa83020), g, [0, 0, 0], { outline: 0.006 }); mesh(new THREE.BoxGeometry(0.26, 0.04, 0.19), toon(0xd8b040), g, [0, 0.0, 0]); }
  return g;
}
// cầm đồ: gắn vào xương tay + khói tẩu nếu là tẩu
export function camDo(k, nv, ten, tay = 'rightHand', o = {}) {
  const obj = doVat(ten); nv.gan(ten + tay, obj, tay, o.pos || [tay.startsWith('right') ? -0.06 : 0.06, -0.01, 0.02], o.rot || [0, 0, 0]);
  if (o.tu != null || o.den != null) k.capNhat.push(t => { obj.visible = t >= (o.tu ?? -1) && t < (o.den ?? 1e9); });
  if (o.scale) obj.scale.setScalar(o.scale);
  if (ten === 'tau') { const P = () => obj.localToWorld(obj.userData.dau.clone()); khoiDong(k, P, { a: o.khoi ?? 0.35, dung: o.khoi_dung }); k.FX && k.capNhat.push(t => k.FX.emit(P(), 0.03, [1, 0.35, 0.1], o.lua ?? 0.8)); }
  return obj;
}
export function khoiDong(k, fnPos, o = {}) { // khói bốc từ điểm di động (đầu tẩu)
  const hist = [];
  k.capNhat.push(t => {
    if (!(o.dung && t >= o.dung[0] && t <= o.dung[1])) { hist.unshift(fnPos()); if (hist.length > 60) hist.pop(); }
    for (let i = 0; i < hist.length; i += 2) { const ph = i / 60; const p = hist[i].clone(); p.y += ph * 0.9; p.x += Math.sin(ph * 6 + t) * 0.04 * (1 + ph * 3); k.DUST.emit(p, 0.04 + ph * 0.25, [0.9, 0.9, 0.92], (o.a || 0.3) * (1 - ph)); }
  });
}
