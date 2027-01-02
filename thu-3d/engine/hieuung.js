import { ganDeo, DO_DEO } from './deo.js';
import { ganCam } from './camnam.js';
// HieuUng + đạo cụ: phi kiếm, vệt sáng, lá bay, bụi nắng, khói tẩu; sách, tẩu tre, bát, đũa, tay nải, chén
import { THREE, V, V3, clamp, lerp, sm, lin, eIn, eOut, hash, toon, addOutline, mesh, box, woodTex, deg, canvasTex } from './core.js';
import { laThu } from './chatlieu.js';
import { khoi } from './boicanh.js';
import { nhipTim } from './trandau.js';

export const MAU = { luc: [0.4, 1.0, 0.6], lam: [0.3, 0.65, 1.0], lam2: [0.6, 0.9, 1.0], vang: [1.0, 0.78, 0.3], vang2: [1.0, 0.95, 0.7], trang: [1, 1, 1], tim: [0.45, 0.2, 0.7], tim2: [0.75, 0.55, 1.0], xam: [0.8, 0.82, 0.86], xam2: [1, 1, 1], do: [1.0, 0.25, 0.12], do2: [1.0, 0.6, 0.45] };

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
  o = { ...o, den: o.den ?? (o.tu ?? 0) + 1.6, tu: o.tu ?? 0 }; // thiếu den thì vệt không hiện
  o.co ??= Math.max(0.02, Math.min(1.2, V3(o.a).distanceTo(V3(o.b)) * 0.06)); // vệt ngắn (kinh mạch, tơ sáng) → hạt nhỏ theo độ dài; 1,2 m chỉ hợp vệt ngang trời (T54 s11/ s12 cháy trắng cả khung)
  k.capNhat.push(t => {
    if (t < o.tu || t > o.den + 0.6) return; const u = lin(t, o.tu, o.den);
    const A = V3(o.a), B = V3(o.b); const head = A.clone().lerp(B, u);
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
  } else if (ten === 'bat') { // bát men: thành bát tiện (lathe) có chân đế + cơm vun bên trong; gốc toạ độ = đáy bát (điểm đỡ lòng bàn tay)
    const pr = [[0, 0], [0.024, 0], [0.026, 0.006], [0.03, 0.008], [0.046, 0.022], [0.056, 0.038], [0.06, 0.05], [0.057, 0.051], [0.052, 0.04], [0.04, 0.02], [0.02, 0.012], [0, 0.011]].map(([x, y]) => new THREE.Vector2(x, y));
    mesh(new THREE.LatheGeometry(pr, 20), toon(0xdcd2bc, null, { side: THREE.DoubleSide }), g, [0, 0, 0], { outline: 0.003 });
    mesh(new THREE.TorusGeometry(0.057, 0.002, 4, 24), toon(0x3a5a8a), g, [0, 0.046, 0], { rot: [Math.PI / 2, 0, 0], outline: false }); // viền lam
    mesh(new THREE.SphereGeometry(0.05, 14, 8, 0, 6.3, 0, Math.PI / 2), toon(0xf6f2ea), g, [0, 0.036, 0], { scale: [1, 0.45, 1], outline: false }); } // cơm vun
  else if (ten === 'dua') { for (const x of [-0.006, 0.006]) mesh(new THREE.CylinderGeometry(0.003, 0.002, 0.22, 5), toon(0x7a5a30), g, [x, 0.11, 0]); }
  else if (ten === 'tay-nai') { mesh(new THREE.SphereGeometry(0.16, 14, 10), toon(0xa08a62), g, [0, 0, 0], { scale: [1.2, 0.85, 0.9], outline: 0.008 }); mesh(new THREE.TorusGeometry(0.06, 0.015, 6, 12), toon(0xa08a62), g, [0, 0.14, 0]); }
  else if (ten === 'gay') { mesh(new THREE.CylinderGeometry(0.013, 0.016, 1.0, 8), toon(0x6a4a2a), g, [0, -0.45, 0], { outline: 0.003 }); }
  else if (ten === 'bua') { mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.26, 8), toon(0x8a6a40), g, [0, 0.1, 0]); box(g, 0.1, 0.05, 0.05, toon(0x4a4a4a), [0, 0.22, 0]); }
  else if (ten === 'hop-ngoc') { mesh(new THREE.BoxGeometry(0.2, 0.09, 0.14), toon(0x3a9a78), g, [0, 0, 0], { outline: 0.005 }); mesh(new THREE.BoxGeometry(0.21, 0.02, 0.15), toon(0x2a7a5a), g, [0, 0.05, 0]); mesh(new THREE.CircleGeometry(0.03, 12), new THREE.MeshBasicMaterial({ color: 0xffd060 }), g, [0, 0.062, 0], { rot: [-Math.PI / 2, 0, 0] }); }
  else if (ten === 'ngoc-boi') { mesh(new THREE.TorusGeometry(0.03, 0.012, 8, 16), toon(0x4ac8a0), g, [0, -0.05, 0.02]); }
  else if (ten === 'ghe-bang') { box(g, 1.2, 0.06, 0.26, toon(0xa07450), [0, 0, 0]); for (const x of [-0.5, 0.5]) for (const z of [-0.08, 0.08]) box(g, 0.05, 0.42, 0.05, toon(0x6a4a30), [x, 0.22, z], { outline: 0.004 }); }
  else if (ten === 'phat-tran') { mesh(new THREE.CylinderGeometry(0.011, 0.014, 0.3, 8), toon(0x141018), g, [0, 0.15, 0], { outline: 0.002 }); mesh(new THREE.SphereGeometry(0.018, 8, 6), toon(0x1c1822), g, [0, 0.3, 0]); const to = toon(0xf4f2ee); for (let i = 0; i < 30; i++) { const a = i * 2.4, r = 0.008 + (i % 3) * 0.006, s2 = new THREE.Group(); s2.position.set(Math.cos(a) * r, 0.31, Math.sin(a) * r); s2.rotation.set(Math.sin(a) * 0.22, 0, Math.cos(a) * 0.22); mesh(new THREE.CylinderGeometry(0.0022, 0.0008, 0.36, 3), to, s2, [0, 0.18, 0]); g.add(s2); } } // phất trần Liễu Mi: cán ngọc đen, sợi như tóc trắng (tập 55)
  else if (ten === 'o-lua') { const mat = toon(0xe0a030, null, { side: THREE.DoubleSide }); mesh(new THREE.ConeGeometry(0.32, 0.12, 18, 1, true), mat, g, [0, 0.36, 0], { outline: 0.003 }); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; mesh(new THREE.BoxGeometry(0.2, 0.004, 0.012), toon(0xc02818), g, [Math.cos(a) * 0.16, 0.33, Math.sin(a) * 0.16], { rot: [0, -a, -0.34] }); } mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.42, 6), toon(0x5a1810), g, [0, 0.2, 0]); } // ô Thiên Lôi Phong Hoả Tán: mặt vàng, gân lửa đỏ (tập 55)
  else if (ten === 'quat') { mesh(new THREE.CircleGeometry(0.15, 12, 0, Math.PI), toon(0xe8c8a0, null, { side: THREE.DoubleSide }), g, [0, 0.05, 0]); }
  else if (ten === 'hat-chau') { mesh(new THREE.SphereGeometry(0.045, 16, 12), toon(0x8a8a86), g, [0, 0, 0], { outline: 0.004 }); for (let i = 0; i < 5; i++) mesh(new THREE.CircleGeometry(0.012, 8), new THREE.MeshBasicMaterial({ color: 0xffffff }), g, [Math.cos(i * 1.26) * 0.046, Math.sin(i * 2.1) * 0.02, Math.sin(i * 1.26) * 0.046], { rot: [0, -i * 1.26 + Math.PI / 2, 0] }); }
  else if (ten === 'hat-chau-do') { mesh(new THREE.SphereGeometry(0.045, 16, 12), toon(0x8a1a12), g, [0, 0, 0], { outline: 0.004 }); }
  else if (ten === 'chim-chet') { mesh(new THREE.SphereGeometry(0.1, 10, 8), toon(0x4a4038), g, [0, 0.05, 0], { scale: [1.4, 0.7, 1] }); mesh(new THREE.ConeGeometry(0.02, 0.06, 5), toon(0xc0a040), g, [0.15, 0.06, 0], { rot: [0, 0, -1.57] }); mesh(new THREE.BoxGeometry(0.3, 0.01, 0.1), toon(0x3a3028), g, [-0.05, 0.08, 0.08], { rot: [0.3, 0.3, 0] }); }
  else if (ten === 'but') { mesh(new THREE.CylinderGeometry(0.006, 0.004, 0.2, 6), toon(0x6a4a2a), g, [0, 0.08, 0]); mesh(new THREE.ConeGeometry(0.008, 0.03, 6), toon(0x1a1a1a), g, [0, -0.03, 0], { rot: [Math.PI, 0, 0] }); }
  else if (ten === 'thu') { laThu(g, [0, 0, 0], 0.17); }
  else if (ten === 'ho-lo' || ten === 'ho-lo-kho' || ten === 'ho-lo-tia') { const v = toon(ten === 'ho-lo-kho' ? 0xa89060 : ten === 'ho-lo-tia' ? 0x8a1a4a : 0xc8a050); mesh(new THREE.SphereGeometry(0.07, 12, 10), v, g, [0, 0.07, 0], { outline: 0.003 }); mesh(new THREE.SphereGeometry(0.045, 12, 10), v, g, [0, 0.16, 0], { outline: 0.003 }); box(g, 0.08, 0.012, 0.012, toon(0x8a2a1a), [0, 0.125, 0], { outline: false }); mesh(new THREE.CylinderGeometry(0.008, 0.01, 0.04, 6), toon(0x5a4a2a), g, [0, 0.215, 0], { outline: false }); }
  else if (ten === 'tui') { const v = toon(0x7a4a8a); mesh(new THREE.SphereGeometry(0.06, 10, 8), v, g, [0, 0.05, 0], { scale: [1, 0.9, 0.7], outline: 0.003 }); mesh(new THREE.CylinderGeometry(0.02, 0.035, 0.04, 8), v, g, [0, 0.11, 0], { outline: 0.002 }); mesh(new THREE.TorusGeometry(0.022, 0.004, 4, 10), toon(0xd8b040), g, [0, 0.1, 0], { rot: [Math.PI / 2, 0, 0], outline: false }); }
  else if (ten === 'linh-thach') { const m2 = new THREE.MeshToonMaterial({ color: 0x9adcf0, emissive: 0x3a8ab0, emissiveIntensity: 0.7 }); mesh(new THREE.OctahedronGeometry(0.035, 0), m2, g, [0, 0.03, 0], { scale: [1, 1.4, 0.8], outline: 0.002 }); g.userData.toaSang = [0.6, 0.9, 1]; }
  else if (ten === 'bua-vang') { const tx = canvasTex(64, 160, (c, w, h) => { c.fillStyle = '#e8c850'; c.fillRect(0, 0, w, h); c.strokeStyle = '#b02a1a'; c.lineWidth = 4; c.strokeRect(4, 4, w - 8, h - 8); c.fillStyle = '#b02a1a'; c.font = 'bold 30px serif'; c.textAlign = 'center'; ['千', '里', '符'].forEach((x, i) => c.fillText(x, w / 2, 45 + i * 42)); }); mesh(new THREE.PlaneGeometry(0.07, 0.18), toon(0xffffff, tx, { side: THREE.DoubleSide }), g, [0, 0.002, 0], { rot: [-Math.PI / 2, 0, 0], outline: false }); }
  else if (ten === 'thung') { const w2 = toon(0x8a6a44); mesh(new THREE.CylinderGeometry(0.17, 0.14, 0.32, 14, 1, true), w2, g, [0, 0.16, 0], { outline: 0.004 }); mesh(new THREE.CircleGeometry(0.14, 14), w2, g, [0, 0.005, 0], { rot: [-Math.PI / 2, 0, 0], outline: false }); for (const y of [0.05, 0.27]) mesh(new THREE.TorusGeometry(0.16, 0.008, 4, 16), toon(0x3a2a1a), g, [0, y, 0], { rot: [Math.PI / 2, 0, 0], outline: false }); mesh(new THREE.TorusGeometry(0.17, 0.006, 4, 12, Math.PI), toon(0x3a2a1a), g, [0, 0.32, 0], { outline: false }); }
  else if (ten === 'mat-nuoc') mesh(new THREE.CircleGeometry(1, 20), toon(0x5f9fb8), g, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], outline: false, cast: false }); // mặt nước trong thùng/chum
  else if (ten === 'don-ganh') { box(g, 0.03, 0.03, 1.5, toon(0xb08a58), [0, 0, 0], { outline: 0.003 }); for (const z of [-0.7, 0.7]) { box(g, 0.006, 0.55, 0.006, toon(0x5a4a3a), [0, -0.28, z], { outline: false }); const t2 = doVat('thung'); t2.position.set(0, -0.86, z); g.add(t2); } }
  else if (/^hat-chau-\d+$/.test(ten)) { const n = +ten.split('-')[2]; const tx = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#6a6a72'; c.fillRect(0, 0, w, h); for (let i = 0; i < 10; i++) { const x = 14 + (i % 5) * 50, y = 34 + Math.floor(i / 5) * 60; if (i < n) { c.fillStyle = 'rgba(235,240,250,0.9)'; for (const [dx, dy, r] of [[0, 0, 9], [10, 2, 7], [-9, 3, 6]]) { c.beginPath(); c.arc(x + dx, y + dy, r, 0, 6.3); c.fill(); } } else { c.strokeStyle = 'rgba(200,205,215,0.35)'; c.beginPath(); c.arc(x, y, 7, 0, 6.3); c.stroke(); } } }); mesh(new THREE.SphereGeometry(0.03, 16, 12), toon(0xffffff, tx), g, [0, 0.03, 0], { outline: 0.002 }); }
  else if (ten === 'bang-tho') { const tx = canvasTex(256, 512, (c, w, h) => { c.fillStyle = '#b01a12'; c.fillRect(0, 0, w, h); c.strokeStyle = '#e8c040'; c.lineWidth = 12; c.strokeRect(10, 10, w - 20, h - 20); c.fillStyle = '#f0d060'; c.font = 'bold 200px serif'; c.textAlign = 'center'; c.fillText('壽', w / 2, 320); }); mesh(new THREE.PlaneGeometry(0.9, 1.8), toon(0xffffff, tx, { side: THREE.DoubleSide }), g, [0, 0.9, 0], { outline: 0.01 }); }
  else if (ten === 'tinh-thiet') { // khối quặng kim loại gồ ghề, ánh lam chạy theo gân
    const ge = new THREE.IcosahedronGeometry(0.052, 2), P = ge.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = 0.86 + 0.2 * Math.sin(x * 70 + y * 40) * Math.cos(z * 60 - y * 50); P.setXYZ(i, x * n * 1.12, y * n * 0.85, z * n); } ge.computeVertexNormals();
    mesh(ge, new THREE.MeshStandardMaterial({ color: 0x55637a, metalness: 0.35, roughness: 0.42, flatShading: true, emissive: 0x16305c, emissiveIntensity: 0.7 }), g, [0, 0, 0], { outline: 0.0016 });
    for (let i = 0; i < 7; i++) { const a = i * 2.4, b = (i / 6 - 0.5) * 2.2; mesh(new THREE.OctahedronGeometry(0.006 + (i % 3) * 0.002), new THREE.MeshBasicMaterial({ color: 0x8fc4ff }), g, [Math.cos(a) * Math.cos(b) * 0.05, Math.sin(b) * 0.04, Math.sin(a) * Math.cos(b) * 0.047], { cast: false }); } }
  else if (ten === 'bat-thuoc') { mesh(new THREE.SphereGeometry(0.06, 14, 8, 0, 6.3, Math.PI / 2, Math.PI / 2), toon(0xd8ccb4), g, [0, 0, 0], { outline: 0.004 }); mesh(new THREE.CircleGeometry(0.055, 14), toon(0x4a2a14), g, [0, -0.01, 0], { rot: [-Math.PI / 2, 0, 0] }); }
  else if (ten === 'nhan-sam' || ten === 'hop-sam') { // củ sâm gầy, rễ dài mịn, dán bùa vàng; 'hop-sam' = nằm trong hộp gấm mở nắp
    const sam = new THREE.Group(), da = toon(0xd9b070), dam = toon(0xa87a42); const than = mesh(new THREE.CapsuleGeometry(0.016, 0.07, 6, 10), da, sam, [0, 0, 0], { rot: [0, 0, 1.5], outline: 0.002 }); for (let i = 0; i < 5; i++) mesh(new THREE.TorusGeometry(0.0165, 0.0012, 4, 12), dam, sam, [-0.035 + i * 0.017, 0, 0], { rot: [0, 1.57, 0], outline: false });
    for (let i = 0; i < 16; i++) { const L = [], a = hash(i, 1) * 6.283, d = 0.07 + hash(i, 2) * 0.06; for (let q = 0; q <= 6; q++) { const u = q / 6; L.push(V(0.04 + d * u * (0.7 + 0.3 * hash(i, 3)), Math.sin(a) * 0.03 * u + Math.sin(u * 6 + i) * 0.004 - u * u * 0.006, Math.cos(a) * 0.045 * u + Math.cos(u * 5 + i) * 0.005)); } mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(L), 14, 0.0032 - 0.0016 * hash(i, 4), 5), i % 3 ? da : dam, sam, [0, 0, 0], { outline: false }); }
    for (let i = 0; i < 3; i++) mesh(new THREE.CapsuleGeometry(0.003, 0.02, 3, 5), dam, sam, [-0.062, 0.006 - i * 0.005, (i - 1) * 0.006], { rot: [0, 0, 1.2 + i * 0.3], outline: false }); const bua = doVat('bua-vang'); bua.scale.setScalar(0.42); bua.position.set(0.005, 0.02, 0); bua.rotation.y = 0.25; sam.add(bua);
    if (ten === 'nhan-sam') g.add(sam); else { const go = toon(0x2f8a68), lot = toon(0xc8a04a); mesh(new THREE.BoxGeometry(0.3, 0.012, 0.19), go, g, [0, -0.03, 0], { outline: 0.004 }); for (const [w, d, x, z] of [[0.3, 0.012, 0, 0.095], [0.3, 0.012, 0, -0.095], [0.012, 0.19, 0.15, 0], [0.012, 0.19, -0.15, 0]]) mesh(new THREE.BoxGeometry(w, 0.06, d), go, g, [x, 0, z], { outline: 0.003 }); mesh(new THREE.BoxGeometry(0.285, 0.016, 0.178), lot, g, [0, -0.018, 0], { outline: false }); const nap = new THREE.Group(); nap.position.set(0, 0.03, -0.1); nap.rotation.x = -1.9; g.add(nap); mesh(new THREE.BoxGeometry(0.31, 0.014, 0.2), go, nap, [0, 0, 0.1], { outline: 0.004 }); mesh(new THREE.BoxGeometry(0.28, 0.006, 0.17), lot, nap, [0, -0.009, 0.1], { outline: false }); sam.position.set(-0.03, 0.006, 0); g.add(sam); } }
  else if (ten === 'dau-toc') { const t = toon(0x1c1618); mesh(new THREE.SphereGeometry(0.11, 20, 16), t, g, [0, 0, 0], { scale: [0.92, 1.1, 1], outline: 0.004 }); mesh(new THREE.SphereGeometry(0.045, 12, 10), t, g, [0, 0.13, -0.01], { outline: 0.003 }); mesh(new THREE.TorusGeometry(0.106, 0.012, 6, 24), toon(0x5a2420), g, [0, 0.03, 0], { rot: [1.5, 0, 0], outline: 0.002 }); for (let i = 0; i < 9; i++) mesh(new THREE.CapsuleGeometry(0.012, 0.13, 3, 6), t, g, [Math.cos(i * 0.7) * 0.07, -0.1, Math.sin(i * 0.7) * 0.08], { rot: [Math.sin(i) * 0.3, 0, Math.cos(i * 2) * 0.35], outline: false }); } // đầu người nhìn từ phía tóc (không thấy mặt, không ghê)
  else if (ten === 'khoai') { const vo = toon(0x7a3a34); mesh(new THREE.CapsuleGeometry(0.03, 0.07, 5, 10), vo, g, [0.012, 0, 0], { rot: [0, 0, 1.4], scale: [1, 1, 0.92], outline: 0.003 }); mesh(new THREE.ConeGeometry(0.012, 0.035, 8), vo, g, [0.083, 0.012, 0], { rot: [0, 0, -1.35], outline: 0.002 }); mesh(new THREE.SphereGeometry(0.0285, 10, 8), toon(0xe0aa58), g, [-0.04, -0.006, 0], { scale: [0.8, 1, 0.95], outline: 0.002 }); } // khoai nướng bẻ một đầu, ruột vàng
  else if (ten === 'da-thu') { // tấm da thú: thân bè, bốn chân + đuôi xoè, mép lông răng cưa, hai mặt, nằm trong mặt phẳng xy (cao ~1 m)
    const sh = new THREE.Shape(), P = [[0, 0.52], [0.09, 0.44], [0.13, 0.36], [0.36, 0.44], [0.44, 0.36], [0.27, 0.2], [0.24, 0], [0.28, -0.18], [0.42, -0.36], [0.33, -0.43], [0.13, -0.33], [0.05, -0.42], [0, -0.66]], Q = P.concat(P.slice(1, -1).reverse().map(([x, y]) => [-x, y])); let i0 = 0; sh.moveTo(...Q[0]);
    Q.forEach(([x, y], i) => { const [x1, y1] = Q[(i + 1) % Q.length]; for (let j = 1; j <= 5; j++) { const u = j / 5, r = j % 2 && j < 5 ? 1.05 : 0.99; sh.lineTo((x + (x1 - x) * u) * r, (y + (y1 - y) * u) * r); } });
    const gg = new THREE.ShapeGeometry(sh, 1), gp = gg.attributes.position; for (let i = 0; i < gp.count; i++) gp.setZ(i, 0.1 * Math.sin(gp.getX(i) * 7) * Math.cos(gp.getY(i) * 4)); gg.computeVertexNormals(); g.add(new THREE.Mesh(gg, toon(0xd8a640, null, { side: THREE.DoubleSide, emissive: 0xc08020, emissiveIntensity: 0.55 })));
    const xs = new THREE.Mesh(new THREE.PlaneGeometry(0.05, 0.8), toon(0x6a3e18, null, { side: THREE.DoubleSide })); xs.position.z = 0.03; g.add(xs); for (let i = 0; i < 5; i++) { const v = new THREE.Mesh(new THREE.PlaneGeometry(0.3 - Math.abs(i - 2) * 0.03, 0.035), toon(0x6a3e18, null, { side: THREE.DoubleSide })); v.position.set(0, 0.24 - i * 0.12, 0.035); g.add(v); } }
  else if (ten === 'ao-xam') { // áo gấp: ba lớp vải bo mép + vạt cổ chéo
    const v = toon(0x8f9196), t = toon(0x6a6c72); for (const [w, h, d, y, x] of [[0.3, 0.03, 0.24, -0.025, 0], [0.29, 0.03, 0.235, 0.003, 0.004], [0.28, 0.028, 0.23, 0.03, -0.003]]) { const m = mesh(new THREE.CapsuleGeometry(h / 2, w - h, 4, 8), v, g, [x, y, 0], { rot: [0, 0, Math.PI / 2], outline: 0.003 }); m.scale.z = d / h; }
    for (const k of [-1, 1]) box(g, 0.025, 0.006, 0.15, t, [k * 0.03, 0.047, 0.03], { rot: [0, k * 0.42, 0], outline: false }); }
  else if (ten === 'ao-khau') { // áo đang khâu: vải rủ mềm trên tay + kim chỉ
    const V2 = new THREE.PlaneGeometry(0.44, 0.34, 22, 16); const P = V2.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); const r = Math.max(0, 0.06 - y); P.setXYZ(i, x * (1 - r * 0.5), -r * 0.95 - 1.1 * x * x + 0.008 * Math.sin(x * 42), (y > 0.06 ? y - 0.06 : 0) + 0.018 * Math.sin(x * 34 + 1) * Math.min(1, r * 8)); } V2.computeVertexNormals();
    mesh(V2, toon(0x8f9196, null, { side: THREE.DoubleSide }), g, [0, 0.03, 0.02], { outline: false });
    mesh(new THREE.CylinderGeometry(0.0015, 0.0015, 0.05, 5), toon(0xf4f4f4), g, [-0.06, 0.06, 0.05], { rot: [0.5, 0, 0.9], outline: false }); mesh(new THREE.CylinderGeometry(0.0008, 0.0008, 0.12, 4), toon(0xf0ead8), g, [-0.03, 0.05, 0.05], { rot: [0.2, 0, 1.3], outline: false }); }
  else if (ten === 'vo-kiem') { // vỏ kiếm (phim-my-thuat, backlog N12 v08): mặt cắt thoi dẹt ~5,4×2,4 cm thon dần về mũi, sơn mài đen đỏ; miệng vỏ đồng, 2 đai treo có khoen, đầu bịt đồng tròn. Miệng vỏ ở −z, bản đứng theo y, dài 0,7 m (trước: khối nang dày 10 cm như ống pháo)
    const L = 0.7, son = toon(0x2a1a18), dong = toon(0xa07e3c), gg = new THREE.Group(); gg.rotation.x = Math.PI / 2; g.add(gg); // dựng trục dài theo y rồi quay nhóm: y → z, bề bản → y
    const doan = (z0, z1, k, mat, tron = false) => { const ge = new THREE.CylinderGeometry(1, 1, 1, 12, 6), P = ge.attributes.position;
      for (let q = 0; q < P.count; q++) { const f = P.getY(q) + 0.5, z = z0 + (z1 - z0) * f, u = (z + L / 2) / L; let w = (1 - 0.28 * u) * k; if (tron) w *= 0.45 + 0.55 * Math.sqrt(Math.max(0, 1 - f * f)); P.setXYZ(q, P.getX(q) * 0.012 * w, z, P.getZ(q) * 0.027 * w); }
      ge.computeVertexNormals(); const m = new THREE.Mesh(ge, mat); m.castShadow = true; gg.add(m); addOutline(m, 0.0025); };
    doan(-L / 2, L / 2 - 0.07, 1, son); doan(-L / 2 - 0.004, -L / 2 + 0.05, 1.18, dong); doan(0.13 - L / 2, 0.155 - L / 2, 1.14, dong); doan(0.3 - L / 2, 0.325 - L / 2, 1.14, dong); doan(L / 2 - 0.075, L / 2, 1.12, dong, true);
    for (const z of [0.142, 0.312]) mesh(new THREE.TorusGeometry(0.011, 0.0028, 6, 14), dong, g, [0, 0.034, z - L / 2], { rot: [0, Math.PI / 2, 0], outline: false }); }
  else if (ten === 'ngoc-gian-nut') { const n = doVat('ngoc-gian'); g.add(n); const P = [[0.004, 0.06], [-0.006, 0.035], [0.008, 0.012], [-0.004, -0.008], [0.01, -0.03]]; for (let i = 0; i < 4; i++) { const [a, b] = P[i], [c, d] = P[i + 1], L = Math.hypot(c - a, d - b); for (const s of [1, -1]) mesh(new THREE.BoxGeometry(0.0022, L * 1.1, 0.001), toon(0x12302a), g, [(a + c) / 2, (b + d) / 2, s * 0.0056], { rot: [0, 0, Math.atan2(a - c, b - d) * -1], outline: false }); } } // ngọc giản có đường nứt
  else if (ten === 'hat-chau-la') { const tx = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#5e6468'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(140,235,150,0.9)'; c.strokeStyle = 'rgba(200,255,200,0.95)'; c.lineWidth = 3; c.beginPath(); c.moveTo(128, 18); c.quadraticCurveTo(190, 64, 128, 112); c.quadraticCurveTo(66, 64, 128, 18); c.fill(); c.beginPath(); c.moveTo(128, 22); c.lineTo(128, 108); for (let i = 1; i < 5; i++) { c.moveTo(128, 22 + i * 18); c.lineTo(128 + 22, 14 + i * 18); c.moveTo(128, 22 + i * 18); c.lineTo(128 - 22, 14 + i * 18); } c.stroke(); }); mesh(new THREE.SphereGeometry(0.03, 16, 12), toon(0xffffff, tx), g, [0, 0.03, 0], { outline: 0.002 }); mesh(new THREE.SphereGeometry(0.041, 24, 18), new THREE.MeshBasicMaterial({ color: 0x8aff9a, transparent: true, opacity: 0.12, depthWrite: false }), g, [0, 0.03, 0], { outline: false }); } // Thiên Nghịch châu mất chữ, hiện hình lá (cần mộc)
  else if (ten === 'hat-chau-so') { const tx = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#6a6a72'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(220,230,255,0.85)'; c.lineWidth = 3; for (let i = 0; i < 7; i++) { const x = 20 + i * 34, y = 64 + (i % 2) * 10; c.beginPath(); c.moveTo(x, y - 14); c.lineTo(x + 8, y); c.lineTo(x - 4, y + 10); c.moveTo(x + 10, y - 10); c.quadraticCurveTo(x + 18, y, x + 6, y + 14); c.stroke(); } }); mesh(new THREE.SphereGeometry(0.03, 16, 12), toon(0xffffff, tx), g, [0, 0.03, 0], { outline: 0.002 }); }
  else if (ten === 'hoa-vang') { box(g, 0.006, 0.18, 0.006, toon(0x4f7a2c), [0, 0.09, 0], { outline: false }); for (let i = 0; i < 6; i++) mesh(new THREE.SphereGeometry(0.018, 6, 5), toon(0xf0c840), g, [Math.cos(i * 1.05) * 0.025, 0.19, Math.sin(i * 1.05) * 0.025], { scale: [1, 0.5, 1], outline: false }); mesh(new THREE.SphereGeometry(0.012, 6, 5), toon(0xc86a20), g, [0, 0.195, 0], { outline: false }); }
  else if (ten === 'ao-do') { box(g, 0.3, 0.08, 0.25, toon(0xb0281c), [0, 0, 0], { outline: 0.004 }); box(g, 0.3, 0.012, 0.03, toon(0xf0ece0), [0, 0.045, 0.1], { outline: false }); }
  else if (ten === 'dao-gam') { mesh(new THREE.CylinderGeometry(0.012, 0.013, 0.1, 8), toon(0x3a2418), g, [0, 0, 0], { outline: 0.003 }); box(g, 0.06, 0.012, 0.02, toon(0x8a7a50), [0, 0.055, 0], { outline: 0.002 }); const bl = new THREE.Mesh(new THREE.ConeGeometry(0.016, 0.2, 4), new THREE.MeshStandardMaterial({ color: 0xd8dde4, metalness: 0.9, roughness: 0.25 })); bl.scale.set(1, 1, 0.3); bl.position.y = 0.16; g.add(bl); }
  else if (ten === 'riu') { mesh(new THREE.CylinderGeometry(0.016, 0.02, 0.75, 8), toon(0x7a5a38), g, [0, 0.2, 0], { outline: 0.003 }); const dau = new THREE.Shape(); dau.moveTo(0, 0.04); dau.lineTo(0.13, 0.09); dau.quadraticCurveTo(0.16, 0, 0.13, -0.09); dau.lineTo(0, -0.03); dau.lineTo(-0.04, -0.03); dau.lineTo(-0.04, 0.04); const ge = new THREE.ExtrudeGeometry(dau, { depth: 0.025, bevelEnabled: false }); ge.translate(0, 0, -0.0125); mesh(ge, toon(0x4a4c50), g, [0.0, 0.53, 0], { outline: 0.003 }); }
  else if (ten === 'boc-phu') { box(g, 0.2, 0.06, 0.15, toon(0x7a7670), [0, 0.03, 0], { outline: 0.003 }); for (let i = 0; i < 5; i++) box(g, 0.07, 0.004, 0.16, toon(0xe8c850), [-0.05 + i * 0.025, 0.065 + i * 0.002, (i % 2) * 0.01], { rot: [0, 0.15 * (i - 2), 0], outline: false }); }
  else if (ten === 'phu-do') { const tx = canvasTex(64, 160, (c, w, h) => { c.fillStyle = '#e0c050'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8a1a10'; c.lineWidth = 3; c.strokeRect(4, 4, w - 8, h - 8); c.fillStyle = '#8a1a10'; c.font = 'bold 26px serif'; c.textAlign = 'center'; ['禍', '符'].forEach((x, i) => c.fillText(x, w / 2, 60 + i * 50)); c.strokeStyle = 'rgba(160,20,10,0.8)'; c.beginPath(); for (let i = 0; i < 6; i++) { c.moveTo(10, 20 + i * 24); c.bezierCurveTo(30, 10 + i * 24, 40, 30 + i * 24, 54, 18 + i * 24); } c.stroke(); }); mesh(new THREE.PlaneGeometry(0.07, 0.17), new THREE.MeshBasicMaterial({ map: tx, side: THREE.DoubleSide }), g, [0, 0.085, 0], { outline: false, cast: false }); const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.1, 0.2), new THREE.MeshBasicMaterial({ color: 0xff2a10, transparent: true, opacity: 0.1, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); gl.position.y = 0.085; g.add(gl); }
  else if (ten === 'bat-vo') { const m = toon(0xd8ccb4); for (let i = 0; i < 3; i++) mesh(new THREE.SphereGeometry(0.06, 10, 6, i * 2.1, 1.6, Math.PI / 2, Math.PI / 2), m, g, [i * 0.03, 0.02, 0], { rot: [Math.PI, i, 0], outline: 0.003 }); }
  else if (ten === 'bong-den') { mesh(new THREE.SphereGeometry(0.3, 10, 8), toon(0x141418), g, [0, 0, 0], { scale: [1.6, 0.7, 0.8], outline: false }); }
  else if (ten === 'ghe-vat') { box(g, 0.38, 0.05, 0.3, toon(0x7a5a38), [0, 0.42, 0], { outline: 0.004 }); for (const [a, b] of [[-0.15, -0.11], [0.15, -0.11], [-0.15, 0.11], [0.15, 0.11]]) box(g, 0.04, 0.4, 0.04, toon(0x4a3424), [a, 0.2, b], { outline: 0.003 }); }
  else if (ten === 'binh-hoa') { mesh(new THREE.CylinderGeometry(0.05, 0.08, 0.25, 12), toon(0x4a7aa0), g, [0, 0.125, 0], { outline: 0.003 }); mesh(new THREE.SphereGeometry(0.09, 12, 8), toon(0x4a7aa0), g, [0, 0.1, 0], { outline: 0.003 }); }
  else if (ten === 'chan-bong') { box(g, 0.5, 0.08, 0.35, toon(0x8a3a3a), [0, 0.04, 0], { outline: 0.004 }); }
  else if (ten === 'tang-da') { const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.62, 1), toon(0x7a756c)); const P = m.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const v = V(P.getX(i), P.getY(i), P.getZ(i)); v.multiplyScalar(1 + (hash(Math.round(v.x * 40) + Math.round(v.y * 40) * 101, Math.round(v.z * 40) + 7) - 0.5) * 0.3); P.setXYZ(i, v.x, v.y, v.z); } m.geometry.computeVertexNormals(); { const N = m.geometry.attributes.normal; for (let i = 0; i < N.count; i++) { const n = V(N.getX(i), N.getY(i), N.getZ(i)).multiplyScalar(0.45).add(V(P.getX(i), P.getY(i), P.getZ(i)).normalize().multiplyScalar(0.55)).normalize(); N.setXYZ(i, n.x, n.y, n.z); } } // xê dịch theo toạ độ (đỉnh trùng nhau đi cùng nhau) + pháp tuyến pha tròn → viền liền, đá không rách mảnh
   m.scale.set(1.15, 0.95, 1); m.position.y = 0.58; m.castShadow = true; g.add(m); addOutline(m, 0.012); }
  else if (ten === 'lo-suoi') { mesh(new THREE.CylinderGeometry(0.35, 0.4, 0.25, 14), toon(0x4a3a32), g, [0, 0.125, 0], { outline: 0.006 }); for (let i = 0; i < 5; i++) mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.45, 6), toon(0x3a2418), g, [Math.cos(i * 1.26) * 0.1, 0.3, Math.sin(i * 1.26) * 0.1], { rot: [0.6, i * 1.26, 0], outline: 0.003 }); const pl = new THREE.PointLight(0xff8a3a, 2.5, 6, 1.5); pl.position.y = 0.6; g.add(pl); g.userData.lua = true; }
  else if (ten === 'quay-go') { mesh(new THREE.ConeGeometry(0.05, 0.08, 12), toon(0xb02a1a), g, [0, 0.04, 0], { rot: [Math.PI, 0, 0], outline: 0.003 }); mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.04, 6), toon(0x6a4a2a), g, [0, 0.1, 0]); }
  else if (ten === 'bao-tai') { mesh(new THREE.SphereGeometry(0.22, 10, 8), toon(0xa08a60), g, [0, 0.2, 0], { scale: [1, 1.2, 0.8], outline: 0.006 }); }
  else if (ten === 'choi') { mesh(new THREE.CylinderGeometry(0.012, 0.012, 1.1, 6), toon(0x8a6a40), g, [0, 0.55, 0], { outline: 0.003 }); mesh(new THREE.ConeGeometry(0.1, 0.3, 8), toon(0xc0a060), g, [0, 0.12, 0], { outline: 0.003 }); }
  else if (ten === 'quan-tai-nho') { mesh(new THREE.BoxGeometry(0.62, 1.8, 0.42), toon(0x6a3a34), g, [0, 0, 0], { outline: 0.004 }); mesh(new THREE.BoxGeometry(0.68, 0.07, 0.48), toon(0x8a5644), g, [0, 0.92, 0], { outline: 0.003 }); mesh(new THREE.BoxGeometry(0.04, 1.5, 0.44), toon(0xd8b050), g, [0, 0, 0.0], { outline: false }); } // quan tài đứng lơ lửng sau lưng đệ tử Thi Âm Tông (gắn 'spine', pos [0, 0.1, −0.55])
  else if (ten === 'tuong-go') { mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.14, 8), toon(0xc8a068), g, [0, 0.07, 0], { outline: 0.003 }); mesh(new THREE.SphereGeometry(0.04, 10, 8), toon(0xc8a068), g, [0, 0.17, 0], { outline: 0.003 }); }
  else if (ten === 'dan-xanh') { mesh(new THREE.SphereGeometry(0.014, 12, 10), new THREE.MeshBasicMaterial({ color: 0x40e070 }), g, [0, 0.014, 0], { outline: false }); }
  else if (ten === 'kiem-bac') { box(g, 0.02, 0.2, 0.004, new THREE.MeshBasicMaterial({ color: 0xe8f0ff }), [0, 0.12, 0], { outline: 0.002 }); box(g, 0.05, 0.01, 0.012, toon(0x8a8a9a), [0, 0.02, 0], { outline: 0.002 }); mesh(new THREE.CylinderGeometry(0.007, 0.007, 0.05, 6), toon(0x4a4a5a), g, [0, -0.01, 0]); }
  else if (ten === 'ngoc-phu') { mesh(new THREE.BoxGeometry(0.06, 0.09, 0.012), new THREE.MeshStandardMaterial({ color: 0xa0e0d0, transparent: true, opacity: 0.7, roughness: 0.1 }), g, [0, 0, 0], { outline: 0.002 }); }
  else if (ten === 'ngoc-gian') { mesh(new THREE.BoxGeometry(0.05, 0.12, 0.01), new THREE.MeshStandardMaterial({ color: 0x9ad8c0, transparent: true, opacity: 0.85, roughness: 0.2 }), g, [0, 0, 0], { outline: 0.002 }); }
  else if (ten === 'hop-dan') { box(g, 0.12, 0.06, 0.1, toon(0x6a3a22), [0, 0.03, 0], { outline: 0.003 }); box(g, 0.12, 0.012, 0.1, toon(0x7a4a2a), [0, 0.08, -0.05], { rot: [-1.0, 0, 0], outline: 0.002 }); mesh(new THREE.SphereGeometry(0.018, 12, 10), new THREE.MeshBasicMaterial({ color: 0xffd040 }), g, [0, 0.07, 0], { outline: false }); }
  else if (ten === 'song-nguyet') { for (const [c, r, rx] of [[0xdfe6f0, 0.12, 0.3], [0xf0c850, 0.1, -0.3]]) { const m = new THREE.Mesh(new THREE.TorusGeometry(r, 0.012, 8, 32, Math.PI * 1.5), new THREE.MeshStandardMaterial({ color: c, metalness: 0.9, roughness: 0.25, emissive: c, emissiveIntensity: 0.25 })); m.rotation.set(rx, 0, rx * 2); g.add(m); } }
  else if (ten === 'binh-su') { mesh(new THREE.SphereGeometry(0.035, 12, 10), toon(0xe8e4dc), g, [0, 0.035, 0], { outline: 0.002 }); mesh(new THREE.CylinderGeometry(0.01, 0.014, 0.03, 10), toon(0xe8e4dc), g, [0, 0.08, 0], { outline: 0.002 }); mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.012, 8), toon(0x9a2a1a), g, [0, 0.1, 0]); }
  else if (ten === 'lenh-bai') { const tx = canvasTex(64, 128, (c, w, h) => { c.fillStyle = '#6a4a28'; c.fillRect(0, 0, w, h); c.strokeStyle = '#d8b050'; c.lineWidth = 4; c.strokeRect(5, 5, w - 10, h - 10); c.fillStyle = '#e8c860'; c.font = 'bold 34px serif'; c.textAlign = 'center'; c.fillText('令', w / 2, 76); }); box(g, 0.06, 0.11, 0.012, toon(0x6a4a28), [0, 0.055, 0], { outline: 0.002 }); mesh(new THREE.PlaneGeometry(0.056, 0.105), new THREE.MeshBasicMaterial({ map: tx }), g, [0, 0.055, 0.0065], { outline: false, cast: false }); }
  else if (ten === 'cu-phu') { const vang = new THREE.MeshStandardMaterial({ color: 0xe0b030, metalness: 0.8, roughness: 0.48, emissive: 0x3a2800 }); box(g, 0.24, 1.0, 0.035, vang, [0, 0.62, 0], { outline: 0.004 }); box(g, 0.34, 0.05, 0.06, vang, [0, 0.1, 0], { outline: 0.003 }); mesh(new THREE.CylinderGeometry(0.02, 0.022, 0.16, 8), toon(0x8a1a10), g, [0, 0.0, 0], { outline: 0.002 }); for (const sx of [-1, 1]) mesh(new THREE.OctahedronGeometry(0.025, 0), new THREE.MeshStandardMaterial({ color: 0xeaf4ff, metalness: 0.2, roughness: 0.05, emissive: 0x6080a0 }), g, [sx * 0.1, 0.1, 0.035], { outline: false }); for (let i = 0; i < 4; i++) mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.18, 4), toon(0xe8c040), g, [0.02 * (i - 1.5), -0.16, 0], { rot: [0, 0, 0.1 * (i - 1.5)], outline: false }); } // Cự Phú: ván sắt mạ vàng, chuôi khảm kim cương, tua chỉ vàng
  else if (ten === 'the-go') { box(g, 0.07, 0.15, 0.01, toon(0xc8a070), [0, 0.075, 0], { outline: 0.002 }); }
  else if (ten === 'bom-den') { mesh(new THREE.SphereGeometry(0.045, 12, 10), toon(0x141414), g, [0, 0.045, 0], { outline: 0.003 }); mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.03, 5), toon(0x6a5a3a), g, [0, 0.1, 0]); }
  else if (ten === 'kiem-tien') { for (let i = 0; i < 9; i++) { const m = mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.004, 12), new THREE.MeshStandardMaterial({ color: 0xb08a3a, metalness: 0.8, roughness: 0.35 }), g, [0, 0.03 + i * 0.026, 0], { rot: [Math.PI / 2, 0, 0], outline: 0.001 }); } box(g, 0.008, 0.26, 0.004, toon(0x8a1a10), [0, 0.13, -0.004], { outline: false }); }
  else if (ten === 'hon-da') { mesh(new THREE.DodecahedronGeometry(0.05, 0), toon(0x7a746a), g, [0, 0.04, 0], { outline: 0.003 }); }
  else if (ten === 'the-bai') { box(g, 0.05, 0.08, 0.008, toon(0xc8a060), [0, 0, 0], { outline: 0.002 }); }
  else if (ten === 'day') { mesh(new THREE.CylinderGeometry(0.012, 0.012, 1, 5), toon(0x8a7a60), g, [0, 0, 0]); }
  else if (ten === 'chen') { mesh(new THREE.CylinderGeometry(0.03, 0.022, 0.045, 12), toon(0xd8ccb4), g, [0, 0, 0], { outline: 0.003 }); }
  else if (ten === 'qua') { mesh(new THREE.BoxGeometry(0.25, 0.18, 0.18), toon(0xa83020), g, [0, 0, 0], { outline: 0.006 }); mesh(new THREE.BoxGeometry(0.26, 0.04, 0.19), toon(0xd8b040), g, [0, 0.0, 0]); }
  return g;
}
// cầm đồ: gắn vào xương tay + khói tẩu nếu là tẩu
export function camDo(k, nv, ten, tay = 'rightHand', o = {}) {
  const obj = doVat(ten);
  // đeo lưng (phim-my-thuat, backlog B2): đồ dài (Cự Phú, vỏ kiếm…) gắn ngực/ lưng → cỡ vừa người, chuôi sau vai phải, thân chéo xuống dọc lưng — không vượt đầu, không thò ngang khung cận
  const DEO = { 'cu-phu': { pos: [-0.04, 0.2, -0.15], rot: [0.08, 0, Math.PI + 0.42], scale: 0.52 }, 'vo-kiem': { pos: [-0.02, 0.12, -0.14], rot: [Math.PI / 2 + 0.08, 0, 0.5], scale: 1 } };
  if (DEO[ten] && /Chest|spine|chest/.test(tay) && !o.cu) { const d0 = DEO[ten]; o = { ...o, pos: d0.pos, rot: d0.rot, scale: (o.scale ?? 1) * d0.scale }; }
  // hệ đồ đeo (deo.js): đồ đeo gắn thân (không phải tay) → điểm chuẩn đo theo mặt áo từng người (pos/rot cũ của shot bỏ qua; giữ cách cũ: "cu": true)
  if (!/Hand$/.test(tay) && !o.cu && DO_DEO[ten] && ganDeo(nv, ten, obj, o)) { if (o.tu != null || o.den != null) k.capNhat.push(t => { obj.visible = t >= (o.tu ?? -1) && t < (o.den ?? 1e9); }); return obj; }
  if (!ganCam(nv, ten, tay, obj, o)) { // chưa có điểm cầm chuẩn (hoặc gắn vào ngực/ hông/ vai, hoặc o.cu): cách cũ theo pos/rot của shot
    nv.gan(ten + tay, obj, tay, o.pos || [tay.startsWith('right') ? -0.06 : 0.06, -0.01, 0.02], o.rot || [0, 0, 0]);
    if (/Hand$/.test(tay) && !o.cu) console.warn('KIEM cầm nắm: đạo cụ "' + ten + '" chưa có điểm cầm chuẩn (engine/camnam.js GRIP) → đặt theo pos/rot cũ'); }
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

// ---------- tiên pháp (Tập 2+) ----------
// kiếm quang giáng: vệt lam trắng từ trời a lao xuống b (tu -> den), chạm đất loé + vòng sóng + bụi sáng tan
export function kiemQuang(k, o) {
  const A = V3(o.a), B = V3(o.b), col = MAU[o.mau || 'lam'], col2 = MAU[(o.mau || 'lam') + '2'] || MAU.trang;
  k.capNhat.push(t => {
    if (t < o.tu || t > o.den + 1.4) return;
    const u = clamp((t - o.tu) / (o.den - o.tu)); const head = A.clone().lerp(B, eIn(u));
    if (t <= o.den) { for (let j = 0; j < 50; j++) { const q = A.clone().lerp(B, eIn(Math.max(0, u - j * 0.012))); const a = 1 - j / 50; k.FX.emit(q, (o.co || 0.6) * (0.5 + a), j < 4 ? MAU.trang : col, a); } k.FX.emit(head, (o.co || 0.6) * 4, col, 0.6); }
    else { const d = t - o.den; k.FX.emit(B.clone().add(V(0, 0.9, 0)), 3 * (1 - d / 1.4) + 0.5, col2, Math.max(0, 0.9 - d)); // bụi sáng tan
      for (let i = 0; i < 80; i++) { const an = hash(i, 3) * 6.28, r = (0.3 + hash(i, 4)) * d * 2.2; const y = 0.2 + hash(i, 5) * 1.8 + d * 0.5 * hash(i, 6); k.FX.emit(V(B.x + Math.cos(an) * r, y, B.z + Math.sin(an) * r), 0.06, hash(i, 7) > 0.5 ? col : col2, Math.max(0, 1 - d / 1.2)); }
      for (let i = 0; i < 40; i++) { const an = hash(i, 8) * 6.28, r = 0.2 + d * 3.5 * (0.6 + hash(i, 9) * 0.4); k.DUST.emit(V(B.x + Math.cos(an) * r, 0.08 + hash(i, 10) * 0.2, B.z + Math.sin(an) * r), 0.3 + d * 0.4, [0.75, 0.72, 0.65], 0.35 * Math.max(0, 1 - d / 1.3)); } }
  });
}
// trường hồng: người hoá vệt cầu vồng bay từ a lên b (tu -> den)
export function truongHong(k, o) {
  const A = V3(o.a), B = V3(o.b); const bay = [[1, 0.5, 0.5], [1, 0.8, 0.4], [1, 1, 0.6], [0.5, 1, 0.6], [0.5, 0.85, 1], [0.6, 0.6, 1], [0.9, 0.6, 1]];
  k.capNhat.push(t => {
    if (t < o.tu || t > o.den + 0.8) return; const u = clamp((t - o.tu) / (o.den - o.tu)); const fade = t > o.den ? 1 - (t - o.den) / 0.8 : 1;
    for (let j = 0; j < 70; j++) { const uu = Math.max(0, eIn(u) - j * 0.01); const q = A.clone().lerp(B, uu); for (let c = 0; c < 3; c++) k.FX.emit(q.clone().add(V(0, (c - 1) * 0.12 * (1 - j / 70), 0)), (o.co || 0.5) * (1 - j / 90), bay[(j + c * 2) % 7], 0.6 * (1 - j / 70) * fade); }
    if (t <= o.den) k.FX.emit(A.clone().lerp(B, eIn(u)), (o.co || 0.5) * 4, MAU.trang, 0.7);
  });
}
// gió cuộn quanh điểm (tay áo cuốn người)
export function cuonGio(k, o) {
  const C = V3(o.tam); k.capNhat.push(t => { if (t < o.tu || t > o.den) return; const u = (t - o.tu) / (o.den - o.tu);
    for (let i = 0; i < 160; i++) { const ph = hash(i, 1) * 6.28 + t * 9; const r = (o.r || 1.2) * (0.5 + 0.5 * hash(i, 2)); const y = hash(i, 3) * (o.cao || 1.8) + u * 1.5;
      k.FX.emit(V(C.x + Math.cos(ph) * r, C.y + y, C.z + Math.sin(ph) * r), 0.07, [0.9, 0.95, 1], 0.6 * Math.sin(Math.PI * u)); } });
}
// loé linh căn ở lòng bàn tay trên đỉnh đầu: mau 'xam' (trượt) | 'vang' (đạt)
export function loeDau(k, ctx, o) {
  const col = o.mau === 'vang' ? [1, 0.82, 0.35] : [0.82, 0.84, 0.88];
  k.capNhat.push(t => { if (t < o.tu || t > o.tu + (o.dai || 0.6) + 0.6) return; const nv = ctx.nv[o.nv]; if (!nv) return;
    const h = nv.diem('dau'); h.y += 0.12 * nv.root.scale.x; const d = t - o.tu; const a = d < (o.dai || 0.6) ? Math.sin(Math.PI * Math.min(1, d / 0.2)) : Math.max(0, 1 - (d - (o.dai || 0.6)) / 0.5);
    k.FX.emit(h, (o.mau === 'vang' ? 1.4 : 0.7) * a, col, 0.75 * a); k.FX.emit(h, 0.25, [1, 1, 1], 0.9 * a);
    if (o.mau === 'vang') for (let i = 0; i < 40; i++) { const ph = ((d * 0.7 + hash(i, 1)) % 1); k.FX.emit(h.clone().add(V((hash(i, 2) - 0.5) * 0.5, ph * 1.2, (hash(i, 3) - 0.5) * 0.5)), 0.04, col, a * (1 - ph)); } });
}
// ánh bảy màu đập nhịp (đỉnh núi/đại điện)
export function bayMau(k, o) { const P = V3(o.vi); const bay = [[1, 0.4, 0.4], [1, 0.7, 0.3], [1, 1, 0.5], [0.4, 1, 0.5], [0.4, 0.8, 1], [0.5, 0.5, 1], [0.9, 0.5, 1]];
  k.capNhat.push(t => { for (let i = 0; i < 7; i++) { const a = 0.5 + 0.5 * Math.sin(t * 2.2 + i * 0.9); k.FX.emit(P.clone().add(V(Math.cos(i * 0.9 + t * 0.3) * (o.r || 3), Math.sin(i * 1.3) * (o.r || 3) * 0.4, Math.sin(i * 0.9 + t * 0.3) * (o.r || 3))), (o.co || 8) * (0.6 + 0.4 * a), bay[i], 0.35 * a); } k.FX.emit(P, (o.co || 8) * 1.6, [1, 0.95, 0.85], 0.35); }); }
// loé vàng nhỏ tại điểm (ấn phong trên hộp)
export function loeDiem(k, o) { const P = V3(o.vi); k.capNhat.push(t => { const d = t - o.tu; if (d < 0 || d > 0.8) return; const a = Math.sin(Math.PI * d / 0.8); k.FX.emit(P, (o.co || 0.4) * (1 + d), MAU[o.mau] || MAU.vang, a); }); }

// vệt máu dọc bậc (từ a tới b, mỗi bậc một vết)
export function vetMau(k, o) { const n = o.n || 20; for (let i = 0; i < n; i++) { const u = i / (n - 1); const x = lerp(o.a[0], o.b[0], u); const y = Math.floor(x / 0.5) * 0.2 + 0.215; const m = new THREE.Mesh(new THREE.CircleGeometry(0.12 + hash(i, 1) * 0.1, 8), new THREE.MeshBasicMaterial({ color: 0x5a0a0a, transparent: true, opacity: 0.85, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 })); m.rotation.x = -Math.PI / 2; m.scale.set(1.6, 0.7, 1); m.position.set(x + (hash(i, 2) - 0.5) * 0.15, y, (o.z || 0) + (hash(i, 3) - 0.5) * 0.3); k.scene.add(m); } }
// sóng khí bùng từ cửa (lực vô hình đẩy người) + kiếm trong nhà loé lam
export function songKhi(k, o) { const C = V3(o.vi); const dir = V3(o.huong || [-1, 0, 0]).normalize(); k.capNhat.push(t => { const d = t - o.tu; if (d < 0 || d > 1.2) return;
  for (let i = 0; i < 120; i++) { const an = (hash(i, 1) - 0.5) * 1.6, r = d * 9 * (0.6 + 0.4 * hash(i, 2)); const q = C.clone().add(V(dir.x * Math.cos(an) * r - dir.z * Math.sin(an) * r, 0.2 + hash(i, 3) * 1.8, dir.z * Math.cos(an) * r + dir.x * Math.sin(an) * r)); k.FX.emit(q, 0.12, MAU.lam2, 0.6 * (1 - d / 1.2)); k.DUST.emit(V(q.x, 0.1 + hash(i, 4) * 0.3, q.z), 0.35, [0.65, 0.58, 0.5], 0.3 * (1 - d / 1.2)); }
  if (k.kiemTrong) for (let i = 0; i < 9; i++) k.FX.emit(k.kiemTrong.clone().add(V(0, (hash(i, 5) - 0.5) * 0.4, -0.45 + i * 0.11)), 0.35, MAU.lam, (1 - d / 1.2)); k.FX.emit(C.clone().add(V(0, 1.2, 0)), 3 * (1 - d), MAU.lam2, 0.7 * (1 - d / 1.2)); }); }

// lực hút vào lỗ phong nhãn: hạt bụi, lá, xương trôi về phía lỗ trong [tu, den]
export function hut(k, o) { const C = V3(o.vi || (k.phongNhan ? [k.phongNhan.x, k.phongNhan.y, k.phongNhan.z] : [0, 1, 0]));
  k.capNhat.push(t => { const on = t >= o.tu && t <= o.den; if (k.xuong && o.xuong) k.xuong.forEach(([b, p0], i) => { const u = on ? clamp((t - o.tu - hash(i, 5) * 0.8) / 1.6) : 0; b.position.copy(p0.clone().lerp(C, eIn(u) * 0.98)); b.rotation.z = u * 8; b.visible = u < 0.95; });
    if (!on) return; for (let i = 0; i < 120; i++) { const ph = ((t * 1.2 + hash(i, 1)) % 1); const a = V((hash(i, 2) - 0.6) * 5, hash(i, 3) * 2.2, (hash(i, 4) - 0.5) * 3); k.DUST.emit(a.lerp(C, eIn(ph)), 0.05, [0.7, 0.66, 0.6], 0.5 * (1 - ph)); } }); }
// sương rịn trên hạt châu (giọt lam nhạt lấp lánh)
export function suong(k, o) { const P = V3(o.vi); k.capNhat.push(t => { const d = t - (o.tu || 0); if (d < 0) return; for (let i = 0; i < 7; i++) { const ph = Math.min(1, (d * 0.6 + hash(i, 1) * 0.3)); const q = P.clone().add(V(Math.cos(i * 0.9) * 0.05, 0.02 + Math.sin(i * 1.3) * 0.03, Math.sin(i * 0.9) * 0.05)); if (o.lan && ph > 0.9) q.y -= (ph - 0.9) * 0.5; k.FX.emit(q, 0.012 + 0.012 * ph, [0.7, 0.9, 1], 0.9 * ph); } k.FX.emit(P, 0.12, [0.6, 0.8, 1], 0.2 * Math.min(1, d)); }); }

// ---------- khối hành động ----------
// bụi đá nổ tung tại o.vi lúc o.tu (đáp đất, móng cào, va chạm): vòng bụi toả + mảnh đá văng
export function buiNo(k, o) { const C = V3(o.vi), s = o.co || 1, toi = /dem/.test(k.gio || '') ? 0.45 : 1, mau = (o.mau || [0.5, 0.45, 0.39]).map(x => x * toi);
  // Mac 02/01/2027: cuộn bụi có khối (hạt to nhỏ, sáng tối khác nhau, nâng khỏi đất theo cỡ) — cũ: 110 hạt chồng nhau thành mảng be phẳng, bị mặt đất cắt ngang
  k.capNhat.push(t => { const d = t - o.tu; if (d < 0 || d > 2.5) return;
    for (let i = 0; i < 74; i++) { const a = hash(i, 1) * 6.283, sp = (0.9 + hash(i, 2) * 3.2) * s, life = 0.9 + hash(i, 3) * 1.4; if (d > life) continue; const u = d / life, c = (0.18 + hash(i, 6) * 0.3 + d * (0.3 + hash(i, 7) * 0.35)) * s, v = 0.62 + hash(i, 8) * 0.62;
      const r = sp * (1 - Math.exp(-d * 3)) / 3, cao = hash(i, 4) * 0.95 * s * (1 - Math.exp(-d * 1.8)); k.DUST.emit(V(C.x + Math.cos(a) * r, C.y + 0.05 + c * 0.32 + cao, C.z + Math.sin(a) * r), c, mau.map(x => x * v * (1 + 0.25 * hash(i, 4))), 0.26 * (1 - u) * Math.min(1, d * 9)); }
    for (let i = 0; i < 24; i++) { const a = hash(i, 5) * 6.283, v = (2 + hash(i, 6) * 3) * s; const p = V(C.x + Math.cos(a) * v * d, C.y + 0.1 + v * 0.9 * d - 4.9 * d * d, C.z + Math.sin(a) * v * d); if (p.y < C.y - 0.05) continue; k.DUST.emit(p, 0.05 * s, [0.35, 0.32, 0.3], 0.9); } }); }
// tia lửa / mảnh sáng văng (va kim loại, móng vuốt cào đá)
export function tiaLua(k, o) { const C = V3(o.vi), col = MAU[o.mau || 'vang'] || o.mau || [1, 0.8, 0.4];
  k.capNhat.push(t => { const d = t - o.tu; if (d < 0 || d > 0.8) return; k.FX.emit(C, (o.co || 0.6) * (1 - d), MAU.trang, Math.max(0, 1 - d * 4));
    for (let i = 0; i < (o.n || 60); i++) { const th = hash(i, 1) * 6.283, ph = Math.acos(2 * hash(i, 2) - 1), sp = 2 + hash(i, 3) * 6, life = 0.2 + hash(i, 4) * 0.5; if (d > life) continue;
      const dir = V(Math.sin(ph) * Math.cos(th), Math.abs(Math.cos(ph)), Math.sin(ph) * Math.sin(th)); const p = C.clone().addScaledVector(dir, sp * d); p.y -= 4 * d * d; k.FX.emit(p, 0.04, i % 3 ? col : MAU.trang, 1 - d / life); } }); }
// vệt chém / vệt vuốt sáng (cung cong quét nhanh): o.tam, o.r, o.tu, o.den, o.truc [x,y,z] pháp tuyến mặt cung, o.goc [bắt đầu, kết thúc]
export function vetChem(k, o) { const C = V3(o.tam), n = V3(o.truc || [0, 0, 1]).normalize(); const u = Math.abs(n.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0); const a1 = u.clone().cross(n).normalize(), a2 = n.clone().cross(a1).normalize(); const col = MAU[o.mau || 'trang'];
  k.capNhat.push(t => { const d = (t - o.tu) / ((o.den || o.tu + 0.2) - o.tu); if (d < 0 || d > 2) return; const [g0, g1] = o.goc || [-1.2, 1.2]; const head = g0 + (g1 - g0) * Math.min(1, d); const fade = d > 1 ? 2 - d : 1;
    for (let j = 0; j < 40; j++) { const g = head - j * 0.04 * (g1 - g0); if ((g - g0) * (g1 - g0) < 0) break; const p = C.clone().addScaledVector(a1, Math.cos(g) * (o.r || 0.8)).addScaledVector(a2, Math.sin(g) * (o.r || 0.8)); k.FX.emit(p, (o.co || 0.12) * (1 - j / 40), j < 3 ? MAU.trang : col, fade * (1 - j / 40)); } }); }
// hào quang linh áp quanh nhân vật (hạt bốc lên + quầng sáng), o.nv, o.tu, o.den, o.mau, o.manh
export function haoQuang(k, ctx, o) { const c1 = MAU[o.mau || 'lam'], c2 = MAU[(o.mau || 'lam') + '2'] || MAU.trang;
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const m = (o.manh || 1) * Math.min(1, (t - (o.tu ?? 0)) / 0.4) * (o.xung ? 0.55 + 0.9 * nhipTim(t, o.xung) : 1); // xung: linh lực bùng theo nhịp tim (trandau.js)
    const hip = nv.diem('hong'); const y0 = nv.root.position.y;
    for (let i = 0; i < 90; i++) { const ph = ((t * 0.9 + hash(i, 1)) % 1), a = hash(i, 2) * 6.283, r = 0.3 + 0.2 * hash(i, 3) + 0.15 * ph; k.FX.emit(V(hip.x + Math.cos(a) * r, y0 + ph * 2.0, hip.z + Math.sin(a) * r), 0.05 + 0.08 * m * (1 - ph), i % 3 ? c1 : c2, m * 0.6 * Math.sin(Math.PI * ph)); }
    k.FX.emit(hip.clone().add(V(0, 0.35, 0)), 1.6 * m, c1, 0.12 * m); }); }
