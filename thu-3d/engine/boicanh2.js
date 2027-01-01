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
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, side: THREE.DoubleSide }); const m = new THREE.Mesh(geo, mat); s.add(m);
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
    for (let i = 0; i < 16; i++) { const x = -3.2 + i * 0.5; const g = new THREE.Group(); g.position.set(x, 0.16, z); s.add(g); const ganCong = x < -2 && r >= 4, loai = ganCong ? 0 : (r + (i > 8 ? 1 : 0)) % 3; const heoCho = o.heo && ganCong; // cây sát cổng héo (ch.13)
      if (heoCho) { for (let q = 0; q < 9; q++) { const a = q * 0.7 + hash(i, q), nga = 0.5 + hash(q, i + r) * 0.7; let L = 0.17, cha = new THREE.Group(); cha.rotation.y = a; g.add(cha); for (let w = 0; w < 3; w++) { const d = new THREE.Group(); d.rotation.x = w ? 0.75 : nga * 0.5; if (w) d.position.y = L; cha.add(d); mesh(new THREE.PlaneGeometry(0.045 - w * 0.012, L), q % 3 ? heo : toon(0x5e4a30, null, { side: THREE.DoubleSide }), d, [0, L / 2, 0], { cast: false, outline: false }); cha = d; } } } // lá rũ gục, khô quắt
      else if (loai === 0) for (let q = 0; q < 6; q++) { const b = mesh(new THREE.PlaneGeometry(0.06, 0.45), heoCho ? heo : (q % 2 ? lamTuyen : soc), g, [0, 0.22, 0], { cast: false, outline: false }); b.rotation.set((hash(i, q) - 0.5) * (heoCho ? 2.2 : 0.5), q * 1.1, 0); }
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
  for (let i = 0; i < 10; i++) { const x = -7 + (i % 5) * 3.5, z = i < 5 ? -2.8 : 1.0, c = 2.6 + hash(i, 3) * 0.2; mesh(new THREE.CircleGeometry(0.185 * c, 20), toon(0x1c130c), s, [x, 0.829 * c, z], { rot: [-Math.PI / 2, 0, 0], cast: false, outline: false }); } // miệng chum tối
  if (o.buc) { const [bx, bz] = o.buc, go = toon(0x7a5436); for (let i = 0; i < 3; i++) box(s, 0.9, 0.3, 0.4, go, [bx, 0.15 + i * 0.3, bz + 0.45 - i * 0.4 + 0.0], { outline: 0.006 }); box(s, 0.9, 0.6, 0.4, go, [bx, 0.3, bz - 0.35], { outline: 0.006 }); } // bục gỗ ba bậc để với tới miệng chum
  for (let i = 0; i < 9; i++) box(s, 18, 0.05, 0.05, toon(0x6a5238), [0, 0.45 + i * 0.45, -4.83], { outline: false, cast: false }); for (let i = 0; i < 7; i++) box(s, 0.22, 4, 0.22, toon(0x5a3c26), [-8.8 + i * 2.93, 2, -4.8], { outline: 0.008 }); // vách gỗ có cột
  const sun = new THREE.SpotLight(0xffe0b0, 16, 14, 0.45, 0.6, 1.2); sun.position.set(0.5, 3.6, 7); sun.target.position.set(0, 0, 0); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -0.002; sun.shadow.normalBias = 0.04; s.add(sun); s.add(sun.target);
  k.capNhat.push(t => { for (let i = 0; i < 50; i++) { const u = hash(i, 91); const p = V(0.5, 3.6, 7).lerp(V(0, 0, 0), u).add(V((hash(i, 92) - 0.5) * 1.4 * u + Math.sin(t * 0.3 + i) * 0.05, Math.sin(t * 0.2 + i) * 0.1, (hash(i, 93) - 0.5) * 0.8)); k.FX.emit(p, 0.03, [1, 0.92, 0.75], 0.5); } });
  return { cua: [0, 0, 5] };
};

// ---------- Đông Môn: cổng hai trụ đá có biển khắc, lối đất dẫn vào núi (ra ngoài = PHẢI, +x) ----------
BOICANH['dong-mon'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(120, 120), co(k), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const dat = toon(0x9a7a56); mesh(new THREE.PlaneGeometry(60, 2.2), dat, s, [8, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false, outline: false });
  const da = daMat('#8a847a', 0.3, 1); const cg = new THREE.Group(); s.add(cg);
  for (const z of [-1.5, 1.5]) { box(cg, 0.7, 4.2, 0.7, da, [0, 2.1, z]); box(cg, 0.9, 0.3, 0.9, da, [0, 0.15, z]); }
  box(cg, 0.8, 0.5, 4.2, da, [0, 4.3, 0]); maiCong(cg, 1.2, 4.8, 0.7, [0, 4.55, 0], { rot: Math.PI / 2, lift: 0.3, over: 0.4 });
  const bien = canvasTex(256, 96, (g, w, h) => { g.fillStyle = '#4a4238'; g.fillRect(0, 0, w, h); g.fillStyle = '#e8dcc0'; g.font = 'bold 64px serif'; g.textAlign = 'center'; g.fillText('東 門', w / 2, 70); });
  mesh(new THREE.PlaneGeometry(1.6, 0.6), toon(0xffffff, bien), cg, [-0.42, 3.55, 0], { rot: [0, -Math.PI / 2, 0], cast: false, outline: false });
  for (let i = 0; i < 30; i++) { const x = 3 + hash(i, 1) * 40, z = (hash(i, 2) > 0.5 ? 1 : -1) * (3 + hash(i, 3) * 12); cay(s, [x, 0, z], 1.3 + hash(i, 4), i + 300); }
  for (let i = 0; i < 12; i++) daKhoi(s, [(hash(i, 5) - 0.3) * 14, 0, (hash(i, 6) > 0.5 ? 1 : -1) * (1.6 + hash(i, 7) * 2)], 0.2 + hash(i, 8) * 0.4, i + 90, { reu: 0.6 });
  hangRao(s, [-10, -1.9], [-0.5, -1.9]); hangRao(s, [-10, 1.9], [-0.5, 1.9]);
  buiCo(s, 80, [-8, 12, -6, 6], 5); nuiXa(k, { lop: [[120, 40, '#7a8aa0', 3], [170, 60, '#98a8bc', 5]] });
  return { cong: [0, 0, 0] };
};

// ---------- đường núi gánh nước: dốc đất lên theo +x... (về = TRÁI, -x, xuống dốc), bậc đá lởm chởm, khe đá vắng có bụi cây che ở (-3, 0, -2.2) ----------
BOICANH['duong-nui'] = (k, o) => {
  const s = k.scene; const dg = new THREE.PlaneGeometry(80, 60, 80, 60); dg.rotateX(-Math.PI / 2); const P = dg.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i); P.setY(i, (Math.abs(z) > 1.4 ? (Math.abs(z) - 1.4) * 0.45 + 0.4 * nhieu(x * 0.3, 0, z * 0.3) : 0)); }
  dg.computeVertexNormals(); const nen = new THREE.Mesh(dg, co(k)); nen.receiveShadow = true; s.add(nen);
  const dat = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#8a6a48'; g.fillRect(0, 0, w, h); const r = rnd(33); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '60,45,30' : '170,140,100'},${0.2 + r() * 0.3})`; g.fillRect(r() * w, r() * h, 2 + r() * 5, 1 + r() * 3); } }); dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(30, 1);
  const lo = new THREE.Mesh(new THREE.PlaneGeometry(60, 2.4, 60, 2), toon(0xffffff, dat)); lo.rotation.x = -Math.PI / 2; const LP = lo.geometry.attributes.position; for (let i = 0; i < LP.count; i++) LP.setZ(i, 0.02); lo.geometry.computeVertexNormals(); s.add(lo);
  for (let i = 0; i < 18; i++) { const x = -20 + i * 2.2; box(s, 0.45, 0.14, 1.8, daMat('#7a7468', 0.3, 1), [x, 0.05, (hash(i, 1) - 0.5) * 0.3], { rot: [0, (hash(i, 2) - 0.5) * 0.3, 0], outline: 0.004, cast: false }); }
  for (let i = 0; i < 24; i++) { const x = -20 + hash(i, 3) * 40, z = (hash(i, 4) > 0.5 ? 1 : -1) * (1.6 + hash(i, 5) * 2.5); daKhoi(s, [x, (Math.abs(z) - 1.4) * 0.45, z], 0.25 + hash(i, 6) * 0.6, i + 110, { reu: 0.7 }); }
  // khe đá vắng (chỗ ngâm châu): hai tảng lớn + bụi cây che phía đường
  daKhoi(s, [-3.8, -0.4, -2.6], 1.1, 201, { reu: 0.8, cao: 1.2 }); daKhoi(s, [-2.0, -0.3, -2.8], 0.9, 202, { reu: 0.8, cao: 1.3 });
  for (let i = 0; i < 5; i++) mesh(new THREE.IcosahedronGeometry(0.45 + hash(i, 7) * 0.2, 1), toon(i % 2 ? 0x4f7a2c : 0x3f6a24), s, [-3.6 + i * 0.5, -0.1, -1.55], { scale: [1, 0.8, 1], outline: 0.01 });
  for (let i = 0; i < 40; i++) { const x = -25 + hash(i, 8) * 50, z = (hash(i, 9) > 0.5 ? 1 : -1) * (4 + hash(i, 10) * 14); cay(s, [x, (Math.abs(z) - 1.4) * 0.45, z], 1.3 + hash(i, 11) * 1.1, i + 400); }
  nuiXa(k, { lop: [[120, 40, '#7a8aa0', 3], [170, 60, '#98a8bc', 5]] });
  return { khe: [-3, -0.2, -2.0] };
};

// ---------- hốc giấu hồ lô: gốc cổ thụ rễ trồi trên vách đá sau núi, hốc đất, lá khô, sương mù ----------
BOICANH['hoc-giau'] = (k, o) => {
  const s = k.scene; const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#5a4a34'; g.fillRect(0, 0, w, h); const r = rnd(41); for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(${[[120, 80, 40], [150, 110, 50], [80, 60, 35], [90, 100, 45]][i % 4]},${0.3 + r() * 0.4})`; g.save(); g.translate(r() * w, r() * h); g.rotate(r() * 6); g.fillRect(-4, -2, 8 + r() * 6, 3); g.restore(); } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(12, 12); mesh(new THREE.PlaneGeometry(60, 60), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const vach = new THREE.Mesh(new THREE.PlaneGeometry(30, 14, 40, 20), daMat('#6a6254', 0.6, 5)); const P = vach.geometry.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, 0.9 * nhieu(P.getX(i) * 0.3, P.getY(i) * 0.3, 0)); vach.geometry.computeVertexNormals(); vach.position.set(0, 7, -3); s.add(vach);
  const vo = toon(0x4a3626); const g = new THREE.Group(); g.position.set(0.4, 0, -2.2); s.add(g);
  mesh(new THREE.CylinderGeometry(0.5, 0.9, 5, 10), vo, g, [0, 2.5, 0], { outline: 0.01 });
  for (let i = 0; i < 7; i++) { const a = -0.6 + i * 0.35 + Math.PI / 2; const r = mesh(new THREE.CylinderGeometry(0.06, 0.16, 2.2, 6), vo, g, [Math.cos(a) * 0.9, 0.25, Math.sin(a) * 0.9], { outline: 0.006 }); r.rotation.set(Math.sin(a) * 1.2, 0, -Math.cos(a) * 1.2); }
  for (let i = 0; i < 9; i++) mesh(new THREE.IcosahedronGeometry(1.2 + hash(i, 1) * 0.6, 1), toon(i % 2 ? 0x55733a : 0x3f5a2a), g, [(hash(i, 2) - 0.5) * 4, 5 + hash(i, 3) * 1.5, (hash(i, 4) - 0.3) * 2.5], { scale: [1, 0.7, 1], outline: 0.02 });
  for (const x of [-0.6, 0, 0.6]) mesh(new THREE.CircleGeometry(0.2, 10), toon(0x3a2a1a), s, [0.4 + x, 0.012, -0.9], { rot: [-Math.PI / 2, 0, 0], cast: false, outline: false }); // ba hốc đất
  for (let i = 0; i < 10; i++) daKhoi(s, [(hash(i, 5) - 0.5) * 8, 0, -1.5 + (hash(i, 6) - 0.5) * 3], 0.15 + hash(i, 7) * 0.35, i + 130, { reu: 0.7 });
  k.capNhat.push(t => { for (let i = 0; i < 60; i++) { const x = -6 + hash(i, 8) * 12 + Math.sin(t * 0.1 + i) * 0.5, z = -2 + hash(i, 9) * 6; k.DUST.emit(V(x, 0.3 + hash(i, 10) * 1.6, z), 1.2 + hash(i, 11) * 1.5, [0.9, 0.92, 0.95], 0.08); } }); // sương mù sớm
  return { hoc: [0.4, 0, -0.9] };
};

// ---------- huyện thành phiên chợ: phố lát đá dọc x, hai dãy quán mái vải + hàng hoá, dây đèn lồng, quần chúng (chọn ≤6 trong khung) ----------
BOICANH['cho-huyen'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(120, 120), daMat('#8e887c', 0.05, 30), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const vai = [0xb8402a, 0x3a6a9a, 0xd8b050, 0x5a8a4a, 0xa05a8a]; const hang = [0xc8a070, 0x8a5a3a, 0x6a9a5a, 0xd8c8a0, 0xb04030];
  for (let i = 0; i < 14; i++) { const sd = i % 2 ? 1 : -1, x = -16 + Math.floor(i / 2) * 5, z = sd * 3.2; const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = sd > 0 ? Math.PI : 0; s.add(g);
    box(g, 2.6, 0.08, 1.1, toon(0x8a6040), [0, 0.8, 0], { outline: 0.006 }); for (const [a, b] of [[-1.2, -0.5], [1.2, -0.5], [-1.2, 0.5], [1.2, 0.5]]) box(g, 0.07, 0.8, 0.07, toon(0x5a3a24), [a, 0.4, b], { outline: false });
    for (const a of [-1.3, 1.3]) box(g, 0.07, 2.4, 0.07, toon(0x5a3a24), [a, 1.2, -0.7]);
    const mai = mesh(new THREE.PlaneGeometry(2.9, 1.6), toon(vai[i % 5], null, { side: THREE.DoubleSide }), g, [0, 2.2, -0.05], { rot: [-1.1, 0, 0], outline: 0.008 });
    for (let q = 0; q < 6; q++) mesh(q % 2 ? new THREE.SphereGeometry(0.11, 8, 6) : new THREE.BoxGeometry(0.28, 0.18, 0.22), toon(hang[(i + q) % 5]), g, [-1 + q * 0.4, 0.93, (q % 2) * 0.2 - 0.1], { outline: 0.004 });
    box(g, 1.2, 0.03, 0.5, daMat('#6a5a4a', 0, 1), [0, 0.02, 1.2], { outline: false, cast: false }); // chiếu bày hàng dưới đất
    for (let q = 0; q < 2; q++) nguoiDonCho(s, x + (q - 0.5) * 1.4, sd * 1.9, sd > 0 ? 180 : 0); }
  for (let i = 0; i < 6; i++) { const x = -15 + i * 6; for (let q = 1; q < 6; q++) denLong(k, s, [x + q * 1.0, 3.1 - Math.sin(q / 6 * Math.PI) * 0.4, (q % 2 ? 0.4 : -0.4)], 0.7, 0.9); }
  for (const [x, z] of [[-18, -8], [-6, -9], [8, -8], [-12, 8], [4, 9]]) nha(s, { vi: [x, 0, z], huong: z > 0 ? 180 : 0, w: 6, d: 3.5 });
  nuiXa(k); return {};
};
import { CHO_NGUOI } from './boicanh.js';
function nguoiDonCho(s, x, z, h) { CHO_NGUOI.push({ vi: [x, 0, z], mau: 0x6a5a48, co: 1, huong: h * Math.PI / 180 }); }

// ---------- nhà Vương Lâm ngày mừng thọ (bc.tho): băng đỏ chữ 壽 trên cổng, đèn lồng đỏ, mâm cỗ, quà chất đống ----------
const _nhaVuong = BOICANH['nha-vuong'];
BOICANH['nha-vuong'] = (k, o) => {
  const r = _nhaVuong(k, o); if (!o.tho) return r; const s = k.scene;
  const bang = canvasTex(512, 160, (g, w, h) => { g.fillStyle = '#b01a12'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e8c040'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16); g.fillStyle = '#f0d060'; g.font = 'bold 120px serif'; g.textAlign = 'center'; g.fillText('壽', w / 2, 122); });
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 1.0, 12, 1), toon(0xffffff, bang, { side: THREE.DoubleSide })); const BP = bg.geometry.attributes.position; for (let i = 0; i < BP.count; i++) BP.setY(i, BP.getY(i) - 0.12 * Math.cos(BP.getX(i) / 1.6 * Math.PI / 2)); bg.position.set(8.15, 2.5, 1.5); bg.rotation.y = Math.PI / 2; s.add(bg);
  for (const z of [-0.2, 3.2]) denLong(k, s, [8.2, 2.3, z], 1.1, 1.2);
  for (let i = 0; i < 5; i++) denLong(k, s, [-3 + i * 1.6, 2.9, -2.2], 0.8, 1);
  const qua = [0x8a5a3a, 0xb04030, 0xd8b050, 0x6a8a9a, 0xc8a070]; for (let i = 0; i < 12; i++) { const x = 4.2 + (i % 4) * 0.45, z = -2.2 + Math.floor(i / 4) * 0.45, y = (i % 3) * 0.18; mesh(i % 3 ? new THREE.BoxGeometry(0.36, 0.2, 0.3) : new THREE.CylinderGeometry(0.15, 0.13, 0.32, 10), toon(qua[i % 5]), s, [x, 0.12 + y * 0.5, z], { outline: 0.004 }); }
  return r;
};

// giàn hồ lô dại (ch.18): mấy cây tre đổ gác chéo, dây leo, quả hồ lô treo lủng lẳng: đặt bằng hu {loai:'gian-ho-lo', vi:[x,0,z], huong}
export function gianHoLo(k, o) {
  const s = k.scene; const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = (o.huong || 0) * Math.PI / 180; s.add(g); const tre = toon(0x8a9a4a), la = toon(0x4f7a2c, null, { side: THREE.DoubleSide }), v = toon(0xb8a050);
  for (const [x, r] of [[-1.2, 0.25], [0, -0.2], [1.2, 0.3]]) box(g, 0.06, 2.2, 0.06, tre, [x, 1.1, 0], { rot: [0, 0, r * 0.3], outline: 0.004 });
  box(g, 3.0, 0.06, 0.06, tre, [0, 2.0, 0], { outline: 0.004 }); box(g, 3.0, 0.05, 0.05, tre, [0, 1.5, 0.05], { outline: 0.004 });
  for (let i = 0; i < 30; i++) { const l = mesh(new THREE.PlaneGeometry(0.22, 0.18), la, g, [-1.4 + hash(i, 1) * 2.8, 1.3 + hash(i, 2) * 0.9, (hash(i, 3) - 0.5) * 0.3], { cast: false, outline: false }); l.rotation.set(hash(i, 4) * 3, hash(i, 5) * 3, 0); }
  for (let i = 0; i < 7; i++) { const x = -1.2 + i * 0.4, y = 1.75 - hash(i, 6) * 0.25; box(g, 0.008, 0.2, 0.008, tre, [x, y + 0.1, 0.05], { outline: false }); mesh(new THREE.SphereGeometry(0.08, 10, 8), v, g, [x, y - 0.05, 0.05], { outline: 0.003 }); mesh(new THREE.SphereGeometry(0.055, 10, 8), v, g, [x, y + 0.06, 0.05], { outline: 0.003 }); }
  return g;
}

// ---------- B43 mộng cảnh trong hạt châu: nền chàm thẫm vô tận, không trời đất; hàng nghìn vật phát sáng (cầu, tinh thể, đốm) lơ lửng mọi độ xa; mặt "sàn" là sương mỏng phản chiếu ----------
BOICANH['mong-canh'] = (k, o) => {
  const s = k.scene; s.fog = new THREE.Fog(0x0a0c22, 8, 90); s.background = new THREE.Color(0x07081a);
  s.traverse(x => { if (x.isMesh && x.geometry?.type === 'SphereGeometry' && x.geometry.parameters?.radius >= 200) x.visible = false; }); // tắt bầu trời
  if (k.moon) k.moon.visible = false;
  const mo = canvasTex(256, 256, (g, w, h) => { const gr = g.createRadialGradient(w / 2, h / 2, 4, w / 2, h / 2, w / 2); gr.addColorStop(0, 'rgba(60,80,150,0.85)'); gr.addColorStop(0.35, 'rgba(40,52,110,0.55)'); gr.addColorStop(1, 'rgba(10,12,34,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const san = new THREE.Mesh(new THREE.CircleGeometry(40, 48), new THREE.MeshBasicMaterial({ map: mo, transparent: true, depthWrite: false })); // sương mỏng mờ dần ra xa (không mép cứng) san.rotation.x = -Math.PI / 2; san.receiveShadow = true; s.add(san);
  const mauV = [[0.75, 0.85, 1], [0.6, 0.75, 1], [1, 0.92, 0.7], [0.85, 0.7, 1], [0.7, 1, 0.9]];
  const VAT = []; for (let i = 0; i < 260; i++) { const a = hash(i, 1) * 6.283, r = 2.2 + Math.pow(hash(i, 2), 0.7) * 45, y = 0.4 + Math.pow(hash(i, 3), 1.4) * 22; VAT.push([Math.cos(a) * r, y, Math.sin(a) * r, 0.06 + hash(i, 4) * (r > 20 ? 2.2 : 0.5), mauV[i % 5], hash(i, 5) * 6]); }
  for (let i = 0; i < 40; i++) { const [x, y, z, c, m] = VAT[i]; const cau = mesh(i % 3 ? new THREE.SphereGeometry(c * 0.6, 12, 10) : new THREE.OctahedronGeometry(c * 0.7, 0), new THREE.MeshBasicMaterial({ color: new THREE.Color(...m) }), s, [x, y, z], { cast: false, outline: false }); }
  k.capNhat.push(t => { for (const [x, y, z, c, m, ph] of VAT) { const p = V(x + Math.sin(t * 0.2 + ph) * 0.3, y + Math.sin(t * 0.35 + ph) * 0.25, z); k.FX.emit(p, c * 1.6, m, 0.55); if (y < 6) k.DUST.emit(V(p.x, 0.02, p.z), c * 1.2, m, 0.12); }
    for (let i = 0; i < 300; i++) { const p = V((hash(i, 11) - 0.5) * 40, hash(i, 12) * 12, (hash(i, 13) - 0.5) * 40); p.y += Math.sin(t * 0.4 + i) * 0.2; k.FX.emit(p, 0.03, [0.8, 0.88, 1], 0.5 * (0.5 + 0.5 * Math.sin(t * 2 + i))); } });
  const vien = new THREE.DirectionalLight(0x8aa8ff, 1.2); vien.position.set(-3, 4, -4); s.add(vien); const am = new THREE.HemisphereLight(0x5a6ab0, 0x141834, 0.7); s.add(am);
  return {};
};
