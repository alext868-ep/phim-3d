// Bối cảnh chương 11–20 (dựng sẵn theo truyen/tom-tat-chuong-11-20.md): suối núi ngoài Đông Môn, vườn thuốc Chính Viện,
// cổng/ sân Chính Viện + đan phòng, kho chum khổng lồ Tạp Vụ Xứ. Đăng ký thẳng vào BOICANH (import module này là đủ).
import { THREE, V, V3, clamp, lerp, rnd, hash, toon, mesh, box, canvasTex, deg } from './core.js';
import { BOICANH, nuiXa, cay, nha, maiCong, hangRao, denLong, chum, coPhuon, chauCay } from './boicanh.js';
import { nhieu, daMat, daKhoi } from './chatlieu.js';

const co = (k) => { const t = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#5d7a34'; g.fillRect(0, 0, w, h); const r = rnd(21); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${[[80, 110, 40], [120, 140, 60], [50, 70, 30], [100, 90, 50]][i % 4]},${0.25 + r() * 0.35})`; g.fillRect(r() * w, r() * h, 1 + r() * 3, 2 + r() * 6); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(40, 40); return toon(0xffffff, t); };
const buiCo = (s, n, vung, seed = 1, mau = [0x4f7a2c, 0x6a8a3a]) => { const m1 = toon(mau[0], null, { side: THREE.DoubleSide }), m2 = toon(mau[1], null, { side: THREE.DoubleSide });
  for (let i = 0; i < n; i++) { const x = lerp(vung[0], vung[1], hash(i, seed)), z = lerp(vung[2], vung[3], hash(i, seed + 1)); const g = new THREE.Group(); g.position.set(x, 0, z); s.add(g); for (let q = 0; q < 5; q++) { const b = mesh(new THREE.PlaneGeometry(0.05, 0.3 + hash(i, q) * 0.35), q % 2 ? m1 : m2, g, [0, 0.18, 0], { cast: false, outline: false }); b.rotation.set((hash(i, q + 7) - 0.5) * 0.6, q * 1.3, 0); } } };
// nước chảy: dải nước có vân sóng cuộn theo thời gian (deterministic theo t)
function dongNuoc(k, s, pts, rong = 1.6, o = {}) {
  const tex = canvasTex(256, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#5f8a9a'); gr.addColorStop(0.5, '#8fb8c8'); gr.addColorStop(1, '#5f8a9a'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(255,255,255,${0.15 + r() * 0.35})`; g.lineWidth = 1 + r() * 2; const x = r() * w, y = r() * h; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 8, y + 10, x + (r() - 0.5) * 20, y + 24); g.stroke(); } });
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping; const curve = new THREE.CatmullRomCurve3(pts.map(p => V3(p))); const N = 80; const pos = [], uv = [], idx = [];
  for (let i = 0; i <= N; i++) { const u = i / N; const p = curve.getPointAt(u), tg = curve.getTangentAt(u); const sd = V(-tg.z, 0, tg.x).normalize().multiplyScalar(rong / 2); for (const sgn of [-1, 1]) { const q = p.clone().addScaledVector(sd, sgn); pos.push(q.x, q.y + 0.03, q.z); uv.push(sgn > 0 ? 1 : 0, u * curve.getLength() / rong); } if (i < N) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(idx); geo.computeVertexNormals();
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }); const m = new THREE.Mesh(geo, mat); s.add(m);
  k.capNhat.push(t => { tex.offset.y = -t * (o.toc ?? 0.6); }); return curve;
}

// ---------- suối núi ngoài Đông Môn: suối uốn giữa đá rêu, thác nhỏ, rừng nhiều tầng, cây có cành ngang (Tôn trưởng lão ngồi rình ở (3.2, 2.3, -2.6)) ----------
BOICANH['suoi-nui'] = (k, o) => {
  const s = k.scene; const m = co(k);
  const dg = new THREE.PlaneGeometry(120, 120, 80, 80); dg.rotateX(-Math.PI / 2); const P = dg.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i); const xa = Math.hypot(x, z); P.setY(i, xa < 5 ? 0.02 * nhieu(x, 0, z, 2) : (xa - 5) * 0.06 + 0.6 * nhieu(x * 0.2, 0, z * 0.2)); }
  dg.computeVertexNormals(); const dat = new THREE.Mesh(dg, m); dat.receiveShadow = true; s.add(dat);
  const lo = [[-14, 0, 6], [-6, 0, 2.6], [0, 0, 1.8], [5, 0, 0.8], [10, 0.4, -3], [14, 1.6, -9]]; dongNuoc(k, s, lo, 1.8);
  // thác nhỏ đầu nguồn + bọt
  const thac = canvasTex(64, 256, (g, w, h) => { g.fillStyle = '#cfe4ee'; g.fillRect(0, 0, w, h); const r = rnd(3); for (let i = 0; i < 80; i++) { g.fillStyle = `rgba(255,255,255,${0.3 + r() * 0.5})`; g.fillRect(r() * w, r() * h, 1 + r() * 2, 10 + r() * 30); } }); thac.wrapT = THREE.RepeatWrapping;
  const tm = mesh(new THREE.PlaneGeometry(1.4, 2.2), new THREE.MeshBasicMaterial({ map: thac, transparent: true, opacity: 0.85, side: THREE.DoubleSide }), s, [13.4, 2.6, -8.2], { rot: [0, -0.6, 0], cast: false, outline: false });
  k.capNhat.push(t => { thac.offset.y = t * 1.6; for (let i = 0; i < 24; i++) { const ph = (t * 0.8 + hash(i, 4)) % 1; k.DUST.emit(V(13.2 + (hash(i, 5) - 0.5) * 1.2, 1.5 + ph * 0.5, -7.9 + (hash(i, 6) - 0.5) * 0.6), 0.25, [1, 1, 1], 0.35 * (1 - ph)); } });
  for (let i = 0; i < 4; i++) daKhoi(s, [12.6 + i * 0.5, 1.4, -8.6 + (i % 2) * 0.5], 0.6 + hash(i, 9) * 0.3, i + 70, { reu: 0.9 });
  // đá rêu dọc hai bờ (chừa chỗ ngồi tĩnh toạ ở (0.6, 0, -0.6) và chỗ múc nước (-1, 0, 1.1))
  for (let i = 0; i < 26; i++) { const u = hash(i, 11); const p = lo[Math.min(4, Math.floor(u * 5))]; const x = p[0] + (hash(i, 12) - 0.5) * 3, z = p[2] + (hash(i, 13) > 0.5 ? 1.4 : -1.4) + (hash(i, 14) - 0.5); if (Math.hypot(x - 0.6, z + 0.6) < 1.2 || Math.hypot(x + 1, z - 1.1) < 0.9) continue; daKhoi(s, [x, 0, z], 0.18 + hash(i, 15) * 0.45, i + 80, { reu: 0.8 }); }
  daKhoi(s, [0.6, -0.25, -0.6], 0.55, 7, { reu: 0.4, cao: 0.45 }); // phiến đá phẳng để ngồi tĩnh toạ (mặt ≈ y 0.2)
  // rừng nhiều tầng: cây gần tán rộng, xa thông; cây có cành ngang cho người ngồi
  for (let i = 0; i < 40; i++) { const a = hash(i, 21) * 6.283, r = 7 + hash(i, 22) * 22; const x = Math.cos(a) * r, z = Math.sin(a) * r - 2; if (z > 6 && Math.abs(x) < 6) continue; cay(s, [x, 0.5 + (r - 7) * 0.05, z], 1.2 + hash(i, 23) * 1.2, i + 200); }
  const tc = new THREE.Group(); tc.position.set(4.2, 0, -2.8); s.add(tc); const vo = toon(0x4a3626);
  mesh(new THREE.CylinderGeometry(0.22, 0.34, 4.2, 9), vo, tc, [0, 2.1, 0], { outline: 0.01 }); const canh = mesh(new THREE.CylinderGeometry(0.09, 0.14, 2.0, 7), vo, tc, [-0.9, 2.2, 0.15], { rot: [0, 0, 1.35], outline: 0.008 });
  for (let i = 0; i < 7; i++) mesh(new THREE.IcosahedronGeometry(0.9 + hash(i, 31) * 0.5, 1), toon(i % 2 ? 0x5f7f34 : 0x44602a), tc, [(hash(i, 32) - 0.6) * 2.4, 3.8 + hash(i, 33) * 1.2, (hash(i, 34) - 0.5) * 2], { scale: [1, 0.75, 1], outline: 0.02 });
  k.canhNgoi = V(3.2, 2.32, -2.65);
  buiCo(s, 140, [-10, 10, -6, 6], 3);
  nuiXa(k, { lop: [[120, 40, '#7a8aa0', 3], [170, 60, '#98a8bc', 5]] });
  k.capNhat.push(t => { for (let i = 0; i < 20; i++) { const x = -6 + hash(i, 41) * 14, z = -3 + hash(i, 42) * 6; k.FX.emit(V(x, 0.4 + 0.3 * Math.sin(t + i), z), 0.025, [1, 1, 0.8], 0.4 * (0.5 + 0.5 * Math.sin(t * 3 + i))); } }); // bụi nắng/ côn trùng lấp lánh
  return { ngoiThien: [0.6, 0.2, -0.6], mucNuoc: [-1, 0, 1.1], canhNgoi: [3.2, 2.32, -2.65] };
};

// ---------- vườn thuốc (Chính Viện): luống cỏ thuốc (lam tuyến thảo sọc lam, tử dạ hoa tím), rào, nhà góc vườn, cổng có cấm chế ----------
BOICANH['vuon-thuoc'] = (k, o) => {
  const s = k.scene; const m = co(k); mesh(new THREE.PlaneGeometry(80, 80), m, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const dat = toon(0x6a5238); const lamTuyen = toon(0x3f7a4a, null, { side: THREE.DoubleSide }), soc = toon(0x4a7ac8, null, { side: THREE.DoubleSide }), tim = toon(0x8a4ab8), la = toon(0x4f7a34, null, { side: THREE.DoubleSide }), vang = toon(0xd8b840);
  const heo = toon(0x8a7a50, null, { side: THREE.DoubleSide });
  for (let r = 0; r < 6; r++) { const z = -4 + r * 1.3; box(s, 8, 0.16, 0.8, dat, [0.5, 0.08, z], { outline: 0.004, cast: false });
    for (let i = 0; i < 16; i++) { const x = -3.2 + i * 0.5; const g = new THREE.Group(); g.position.set(x, 0.16, z); s.add(g); const loai = (r + (i > 8 ? 1 : 0)) % 3; const heoCho = o.heo && x < -2 && r < 2; // cây sát cổng héo (ch.13)
      if (loai === 0) for (let q = 0; q < 6; q++) { const b = mesh(new THREE.PlaneGeometry(0.06, 0.45), heoCho ? heo : (q % 2 ? lamTuyen : soc), g, [0, 0.22, 0], { cast: false, outline: false }); b.rotation.set((hash(i, q) - 0.5) * (heoCho ? 2.2 : 0.5), q * 1.1, 0); }
      else if (loai === 1) { for (let q = 0; q < 4; q++) { const b = mesh(new THREE.PlaneGeometry(0.12, 0.25), heoCho ? heo : la, g, [0, 0.12, 0], { cast: false, outline: false }); b.rotation.set(-0.6, q * 1.6, 0); } if (!heoCho) for (let q = 0; q < 3; q++) mesh(new THREE.SphereGeometry(0.045, 8, 6), tim, g, [(hash(i, q + 3) - 0.5) * 0.2, 0.3 + q * 0.04, (hash(i, q + 5) - 0.5) * 0.2], { outline: 0.002 }); }
      else { mesh(new THREE.ConeGeometry(0.12, 0.35, 6), heoCho ? heo : la, g, [0, 0.18, 0], { outline: 0.003 }); if (!heoCho) mesh(new THREE.SphereGeometry(0.04, 6, 5), vang, g, [0, 0.38, 0], { outline: false }); } } }
  // lối đá giữa, rào quanh, cổng phía tây (x = -5) có khung cấm chế
  for (let i = 0; i < 12; i++) box(s, 0.7, 0.04, 0.6, daMat('#8a8478', 0.1, 1), [-4.6 + i * 0.75, 0.02, 4.0], { outline: false, cast: false });
  hangRao(s, [-5, -5], [6, -5]); hangRao(s, [6, -5], [6, 5]); hangRao(s, [-5, 5], [6, 5]); hangRao(s, [-5, -5], [-5, 2.6]);
  const cg = new THREE.Group(); cg.position.set(-5, 0, 3.8); s.add(cg); const go = toon(0x6a3a22); for (const z of [-1.1, 1.1]) box(cg, 0.25, 2.6, 0.25, go, [0, 1.3, z]); box(cg, 0.35, 0.3, 2.7, go, [0, 2.6, 0]); maiCong(cg, 0.9, 3.0, 0.6, [0, 2.75, 0], { rot: Math.PI / 2, lift: 0.25, over: 0.3 });
  k.congVuon = V(-5, 1.2, 3.8);
  nha(s, { vi: [4.5, 0, -6.6], w: 3.6, d: 3, h: 2.4, cuaSo: [0.9] }); // gian nhà góc vườn (Tôn trưởng lão)
  for (const [x, z] of [[7.5, -3], [7.8, 3], [-7, -4]]) cay(s, [x, 0, z], 1.5, x * 3 | 0);
  chum(s, [5.4, 0, -4.2], 0.8); chauCay(s, [3.4, 0, -4.6], 1.2);
  k.capNhat.push(t => { for (let i = 0; i < 30; i++) { const x = -3 + hash(i, 51) * 7, z = -4 + hash(i, 52) * 7; k.FX.emit(V(x, 0.5 + ((t * 0.15 + hash(i, 53)) % 1) * 1.5, z), 0.03, [0.7, 1, 0.75], 0.3); } }); // linh khí lãng đãng trên vườn
  nuiXa(k); return { cong: [-5, 0, 3.8], nhaGoc: [4.5, 0, -5] };
};

// ---------- Chính Viện: tường trắng mái ngói, cổng lớn có biển, sân lát đá, cây cổ thụ (thanh niên áo trắng ngồi trên cành), đan phòng ----------
BOICANH['chinh-vien'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(120, 120), daMat('#8a857a', 0.1, 24), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const trang = toon(0xe8e2d4), ngoiDo = toon(0x3a3438);
  for (const [x, z, w, r] of [[0, -10, 26, 0], [-13, 0, 20, Math.PI / 2], [13, 0, 20, Math.PI / 2]]) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); box(g, w, 3.0, 0.5, trang, [0, 1.5, 0]); box(g, w + 0.6, 0.25, 1.0, ngoiDo, [0, 3.1, 0]); }
  const cg = new THREE.Group(); cg.position.set(0, 0, 9); s.add(cg); const son = toon(0x9a2a1e);
  box(cg, 7, 3.4, 0.6, trang, [-5, 1.7, 0]); box(cg, 7, 3.4, 0.6, trang, [5, 1.7, 0]); for (const x of [-1.6, 1.6]) box(cg, 0.5, 4.2, 0.5, son, [x, 2.1, 0]); maiCong(cg, 4.6, 2.2, 1.0, [0, 4.3, 0], { lift: 0.45, over: 0.5 });
  const bien = canvasTex(512, 160, (g, w, h) => { g.fillStyle = '#1a1a2a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c8a040'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16); g.fillStyle = '#e8c860'; g.font = 'bold 96px serif'; g.textAlign = 'center'; g.fillText('正 院', w / 2, 116); });
  mesh(new THREE.PlaneGeometry(1.8, 0.56), toon(0xffffff, bien), cg, [0, 3.6, 0.32], { cast: false, outline: false });
  // chính điện phía bắc + đan phòng phía đông (khói thuốc)
  nha(s, { vi: [0, 0, -6.5], w: 9, d: 4.5, h: 3.2, cuaSo: [-2.5, 2.5] }); nha(s, { vi: [8.5, 0, -1], huong: -90, w: 5, d: 3.5, h: 2.6, cuaSo: [1.2] });
  const dp = canvasTex(256, 96, (g, w, h) => { g.fillStyle = '#2a1a12'; g.fillRect(0, 0, w, h); g.fillStyle = '#e8d0a0'; g.font = 'bold 56px serif'; g.textAlign = 'center'; g.fillText('丹 房', w / 2, 68); });
  mesh(new THREE.PlaneGeometry(0.9, 0.34), toon(0xffffff, dp), s, [6.68, 2.1, -1], { rot: [0, -Math.PI / 2, 0], cast: false, outline: false }); k.danPhong = V(6.6, 0, -1);
  k.capNhat.push(t => { for (let i = 0; i < 18; i++) { const ph = (t * 0.2 + hash(i, 61)) % 1; k.DUST.emit(V(9.2 + Math.sin(t * 0.5 + i) * 0.3 * ph, 3.2 + ph * 3, -1.6 + Math.cos(t * 0.4 + i) * 0.3 * ph), 0.4 + ph, [0.85, 0.82, 0.78], 0.3 * (1 - ph)); } });
  // cây cổ thụ có cành ngang (thanh niên áo trắng ngồi ở (-4.5, 2.4, 2.2)), lư đồng, đèn lồng đá
  const tc = new THREE.Group(); tc.position.set(-5.8, 0, 2.0); s.add(tc); const vo = toon(0x4a3626); mesh(new THREE.CylinderGeometry(0.3, 0.45, 4.6, 9), vo, tc, [0, 2.3, 0], { outline: 0.01 }); mesh(new THREE.CylinderGeometry(0.1, 0.16, 2.2, 7), vo, tc, [1.0, 2.35, 0.1], { rot: [0, 0, -1.35], outline: 0.008 });
  for (let i = 0; i < 8; i++) mesh(new THREE.IcosahedronGeometry(1.0 + hash(i, 71) * 0.5, 1), toon(i % 2 ? 0x5f7f34 : 0x44602a), tc, [(hash(i, 72) - 0.4) * 2.6, 4.2 + hash(i, 73) * 1.3, (hash(i, 74) - 0.5) * 2.2], { scale: [1, 0.75, 1], outline: 0.02 });
  k.canhCay = V(-4.6, 2.48, 2.1);
  const lu = new THREE.Group(); lu.position.set(0, 0, -2.5); s.add(lu); mesh(new THREE.CylinderGeometry(0.5, 0.4, 0.6, 12), toon(0x6a5a30), lu, [0, 0.7, 0], { outline: 0.01 }); for (let i = 0; i < 3; i++) box(lu, 0.08, 0.45, 0.08, toon(0x4a3a20), [Math.cos(i * 2.1) * 0.35, 0.22, Math.sin(i * 2.1) * 0.35]);
  k.capNhat.push(t => { for (let i = 0; i < 10; i++) { const ph = (t * 0.25 + hash(i, 81)) % 1; k.DUST.emit(V(Math.sin(t * 0.7 + i) * 0.15 * ph, 1.05 + ph * 2.2, -2.5 + Math.cos(t * 0.6 + i) * 0.15 * ph), 0.12 + ph * 0.3, [0.9, 0.9, 0.92], 0.35 * (1 - ph)); } });
  for (const [x, z] of [[-3, 5.5], [3, 5.5]]) { box(s, 0.5, 0.9, 0.5, daMat('#8a847a', 0.2, 1), [x, 0.45, z]); denLong(k, s, [x, 1.15, z], 0.8, 1); }
  for (const [x, z] of [[-9, 6], [9, 6]]) chauCay(s, [x, 0, z], 1.4);
  nuiXa(k, { lop: [[120, 40, '#7a8aa0', 3], [170, 60, '#98a8bc', 5]] }); return { cong: [0, 0, 9], danPhong: [6.6, 0, -1], canhCay: [-4.6, 2.48, 2.1] };
};

// ---------- kho chum Tạp Vụ Xứ: mười chum khổng lồ (cao hơn người, "to bằng cả cái phòng") trong gian kho tối, nắng xiên qua cửa ----------
BOICANH['kho-chum'] = (k, o) => {
  const s = k.scene; const M0 = daMat('#5a5046', 0.05, 6); mesh(new THREE.PlaneGeometry(20, 14), M0, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const tuong = toon(0x8a7456); box(s, 18, 4, 0.3, tuong, [0, 2, -5], { outline: false }); box(s, 0.3, 4, 10, tuong, [-9, 2, 0], { outline: false }); box(s, 0.3, 4, 10, tuong, [9, 2, 0], { outline: false });
  box(s, 7.6, 4, 0.3, tuong, [-5.2, 2, 5], { outline: false }); box(s, 7.6, 4, 0.3, tuong, [5.2, 2, 5], { outline: false }); mesh(new THREE.PlaneGeometry(18, 10), toon(0x3a2a1c, null, { side: THREE.DoubleSide }), s, [0, 4, 0], { rot: [Math.PI / 2, 0, 0], cast: false });
  for (let i = 0; i < 10; i++) { const x = -7 + (i % 5) * 3.5, z = i < 5 ? -2.8 : 1.0; chum(s, [x, 0, z], 2.6 + hash(i, 3) * 0.2, 0x5a3e2c); }
  const sun = new THREE.SpotLight(0xffe0b0, 16, 14, 0.45, 0.6, 1.2); sun.position.set(0.5, 3.6, 7); sun.target.position.set(0, 0, 0); sun.castShadow = true; s.add(sun); s.add(sun.target);
  k.capNhat.push(t => { for (let i = 0; i < 50; i++) { const u = hash(i, 91); const p = V(0.5, 3.6, 7).lerp(V(0, 0, 0), u).add(V((hash(i, 92) - 0.5) * 1.4 * u + Math.sin(t * 0.3 + i) * 0.05, Math.sin(t * 0.2 + i) * 0.1, (hash(i, 93) - 0.5) * 0.8)); k.FX.emit(p, 0.03, [1, 0.92, 0.75], 0.5); } });
  return { cua: [0, 0, 5] };
};
