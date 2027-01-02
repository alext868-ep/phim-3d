// Bối cảnh chương 11–20 (dựng sẵn theo truyen/tom-tat-chuong-11-20.md): suối núi ngoài Đông Môn, vườn thuốc Chính Viện,
// cổng/ sân Chính Viện + đan phòng, kho chum khổng lồ Tạp Vụ Xứ. Đăng ký thẳng vào BOICANH (import module này là đủ).
import { THREE, V, V3, clamp, lerp, rnd, hash, toon, mesh, box, canvasTex, deg, NHIEU_GLSL } from './core.js';
import { BOICANH, manSuong, tungDep, nuiXa, cay, nha, maiCong, hangRao, denLong, chum, coPhuon, chauCay, denDau, banGhe, ghe } from './boicanh.js';
import { nhieu, daMat, daKhoi } from './chatlieu.js';
import * as KT from './kientruc.js';
import { rongDa, quanTai, chumSang } from './tuongda.js';
import { leuVai, xeTieu } from './trai.js';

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
  for (let i = 0; i < 7; i++) mesh(new THREE.IcosahedronGeometry(0.9 + hash(i, 31) * 0.5, 1), toon(i % 2 ? 0x5f7f34 : 0x44602a), tc, [(hash(i, 32) - 0.6) * 2.4, 4.7 + hash(i, 33) * 1.1, (hash(i, 34) - 0.5) * 2], { scale: [1, 0.75, 1], outline: 0.02 });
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
  KT.phong(s, { vi: [4.5, 0, -6.6], w: 3.6, d: 3, h: 2.4, cuaSo: [0.9], ngoi: 'luc', cu: 0.2, nen: 0.25 }); // gian nhà góc vườn (Tôn trưởng lão)
  for (const [x, z] of [[7.5, -3], [7.8, 3], [-7, -4]]) cay(s, [x, 0, z], 1.5, x * 3 | 0);
  chum(s, [5.4, 0, -4.2], 0.8); chauCay(s, [3.4, 0, -4.6], 1.2);
  k.capNhat.push(t => { for (let i = 0; i < 30; i++) { const x = -3 + hash(i, 51) * 7, z = -4 + hash(i, 52) * 7; k.FX.emit(V(x, 0.5 + ((t * 0.15 + hash(i, 53)) % 1) * 1.5, z), 0.03, [0.7, 1, 0.75], 0.3); } }); // linh khí lãng đãng trên vườn
  nuiXa(k); return { cong: [-5, 0, 3.8], nhaGoc: [4.5, 0, -5] };
};

// ---------- Chính Viện: tường trắng mái ngói, cổng lớn có biển, sân lát đá, cây cổ thụ (thanh niên áo trắng ngồi trên cành), đan phòng ----------
BOICANH['chinh-vien'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(120, 120), daMat('#8a857a', 0.1, 24), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const trang = toon(0xe8e2d4), ngoiDo = toon(0x3a3438);
  for (const [x, z, w, r] of [[0, -12, 26, 0], [-13, -1, 22, Math.PI / 2], [13, -1, 22, Math.PI / 2]]) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); box(g, w, 3.0, 0.5, trang, [0, 1.5, 0]); box(g, w + 0.1, 0.5, 0.56, toon(0x8a8478), [0, 0.25, 0], { outline: false }); KT.maiCong(g, { w: w, d: 0.6, h: 0.35, kieu: 'hiet', ngoi: 'luc', over: 0.3, lift: 0.04, sweep: 0, nocThu: false, khongXiVan: true, vi: [0, 3.0, 0] }); } // tường trắng chân gạch, mũ tường ngói lưu ly xanh
  const cg = new THREE.Group(); cg.position.set(0, 0, 9); s.add(cg); const son = toon(0x9a2a1e);
  for (const sx of [-1, 1]) { box(cg, 7, 3.4, 0.6, trang, [sx * 5, 1.7, 0]); KT.maiCong(cg, { w: 7, d: 0.7, h: 0.4, kieu: 'hiet', ngoi: 'luc', over: 0.3, lift: 0.05, sweep: 0, nocThu: false, khongXiVan: true, vi: [sx * 5, 3.4, 0] }); } for (const x of [-1.6, 1.6]) mesh(new THREE.CylinderGeometry(0.26, 0.28, 4.2, 12), son, cg, [x, 2.1, 0], { outline: 0.01 }); box(cg, 3.8, 0.35, 0.45, son, [0, 4.0, 0]); KT.maiCong(cg, { w: 4.2, d: 2.4, h: 1.2, kieu: 'hiet', ngoi: 'luc', over: 0.7, lift: 0.5, vi: [0, 4.25, 0] }); for (const sx of [-1, 1]) KT.luHuong(cg, [sx * 3.0, 0, 1.6], 0.9); // môn lâu Chính Viện: cột son, mái lưu ly xanh, lư đồng hai bên
  const bien = canvasTex(512, 160, (g, w, h) => { g.fillStyle = '#1a1a2a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c8a040'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16); g.fillStyle = '#e8c860'; g.font = 'bold 96px serif'; g.textAlign = 'center'; g.fillText('正 院', w / 2, 116); });
  mesh(new THREE.PlaneGeometry(1.8, 0.56), toon(0xffffff, bien), cg, [0, 3.6, 0.32], { cast: false, outline: false });
  // chính điện phía bắc + đan phòng phía đông (khói thuốc)
  KT.dien(s, { vi: [0, 0, -6.65], gian: 5, rg: 2.4, sau: 2, cot: 3.4, nen: 0, bac: false, kep: true, kieu: 'hiet', ngoi: 'luc', bien: '正殿', den: true, sang: /dem|chang/.test(k.gio || ''), cu: 0.1 }); KT.phong(s, { vi: [8.5, 0, -1], huong: -90, w: 5, d: 3.5, h: 2.6, cuaSo: [1.2], ngoi: 'luc', nen: 0.25 });
  KT.quanTheNui(k, { vi: [0, 0, -190], cao: 110, tang: 5, ten: '恒岳', suong: 0.45 }); // núi chính phía sau chính điện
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
  dg.computeVertexNormals(); const nen = new THREE.Mesh(dg, o.tuyet ? toon(0xdfe5ee) : co(k)); nen.receiveShadow = true; s.add(nen);
  const dat = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#8a6a48'; g.fillRect(0, 0, w, h); const r = rnd(33); for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '60,45,30' : '170,140,100'},${0.2 + r() * 0.3})`; g.fillRect(r() * w, r() * h, 2 + r() * 5, 1 + r() * 3); } }); dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(30, 1);
  const lo = new THREE.Mesh(new THREE.PlaneGeometry(60, 2.4, 60, 2), toon(0xffffff, dat)); lo.rotation.x = -Math.PI / 2; const LP = lo.geometry.attributes.position; for (let i = 0; i < LP.count; i++) LP.setZ(i, 0.02); lo.geometry.computeVertexNormals(); s.add(lo);
  for (let i = 0; i < 18; i++) { const x = -20 + i * 2.2; box(s, 0.45, 0.14, 1.8, daMat('#7a7468', 0.3, 1), [x, 0.05, (hash(i, 1) - 0.5) * 0.3], { rot: [0, (hash(i, 2) - 0.5) * 0.3, 0], outline: 0.004, cast: false }); }
  for (let i = 0; i < 24; i++) { const x = -20 + hash(i, 3) * 40, z = (hash(i, 4) > 0.5 ? 1 : -1) * (1.6 + hash(i, 5) * 2.5); daKhoi(s, [x, (Math.abs(z) - 1.4) * 0.45, z], 0.25 + hash(i, 6) * 0.6, i + 110, { reu: 0.7 }); }
  // khe đá vắng (chỗ ngâm châu): hai tảng lớn + bụi cây che phía đường
  daKhoi(s, [-3.8, -0.4, -2.6], 1.1, 201, { reu: 0.8, cao: 1.2 }); daKhoi(s, [-2.0, -0.3, -2.8], 0.9, 202, { reu: 0.8, cao: 1.3 });
  for (let i = 0; i < 5; i++) mesh(new THREE.IcosahedronGeometry(0.45 + hash(i, 7) * 0.2, 1), toon(o.tuyet ? 0xd5dce6 : i % 2 ? 0x4f7a2c : 0x3f6a24), s, [-3.6 + i * 0.5, -0.1, -1.55], { scale: [1, 0.8, 1], outline: 0.01 });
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
  k.capNhat.push(t => { for (let i = 0; i < 60; i++) { const x = -6 + hash(i, 8) * 12 + Math.sin(t * 0.1 + i) * 0.5, z = -2 + hash(i, 9) * 6; k.DUST.emit(V(x, 0.3 + hash(i, 10) * 1.6, z), 1.2 + hash(i, 11) * 1.5, [0.9, 0.92, 0.95], 0.032); } }); // sương mù sớm (đậm quá thì nuốt mất người)
  return { hoc: [0.4, 0, -0.9] };
};

// ---------- huyện thành phiên chợ (o.cong: thêm tường + cổng Đằng gia thành ở x=20): phố lát đá dọc x, hai dãy quán mái vải + hàng hoá, dây đèn lồng, quần chúng (chọn ≤6 trong khung) ----------
BOICANH['cho-huyen'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(120, 120), daMat('#8e887c', 0.05, 30), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const vai = [0xb8402a, 0x3a6a9a, 0xd8b050, 0x5a8a4a, 0xa05a8a]; const hang = [0xc8a070, 0x8a5a3a, 0x6a9a5a, 0xd8c8a0, 0xb04030];
  for (let i = 0; i < 14; i++) { const sd = i % 2 ? 1 : -1, x = -16 + Math.floor(i / 2) * 5, z = sd * 3.2; const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = sd > 0 ? Math.PI : 0; s.add(g);
    box(g, 2.6, 0.08, 1.1, toon(0x8a6040), [0, 0.8, 0], { outline: 0.006 }); for (const [a, b] of [[-1.2, -0.5], [1.2, -0.5], [-1.2, 0.5], [1.2, 0.5]]) box(g, 0.07, 0.8, 0.07, toon(0x5a3a24), [a, 0.4, b], { outline: false });
    for (const a of [-1.3, 1.3]) box(g, 0.07, 2.4, 0.07, toon(0x5a3a24), [a, 1.2, -0.7]);
    const mai = mesh(new THREE.BoxGeometry(2.9, 1.6, 0.03), toon(vai[i % 5]), g, [0, 2.2, -0.05], { rot: [-1.1, 0, 0], outline: 0.008 }); mai.receiveShadow = false; // mái vải mỏng tự đổ bóng lên mình → đốm ô vuông
    for (let q = 0; q < 6; q++) mesh(q % 2 ? new THREE.SphereGeometry(0.11, 8, 6) : new THREE.BoxGeometry(0.28, 0.18, 0.22), toon(hang[(i + q) % 5]), g, [-1 + q * 0.4, 0.93, (q % 2) * 0.2 - 0.1], { outline: 0.004 });
    box(g, 1.2, 0.03, 0.5, daMat('#6a5a4a', 0, 1), [0, 0.02, 1.2], { outline: false, cast: false }); // chiếu bày hàng dưới đất
    for (let q = 0; q < 2; q++) nguoiDonCho(s, x + (q - 0.5) * 1.4, sd * 1.9, sd > 0 ? 180 : 0); }
  for (let i = 0; i < 6; i++) { const x = -15 + i * 6; for (let q = 1; q < 6; q++) denLong(k, s, [x + q * 1.0, 3.1 - Math.sin(q / 6 * Math.PI) * 0.4, (q % 2 ? 0.4 : -0.4)], 0.7, 0.9); }
  for (const [i, [x, z]] of [[-18, -8], [-6, -9], [8, -8], [-12, 8], [4, 9]].entries()) { if (i % 2) KT.lauCac(s, { vi: [x, 0, z], huong: z > 0 ? 180 : 0, w: 6, d: 4, tang: 2, hT: 2.8, ngoi: 'xam', nen: 0.3 }); else KT.phong(s, { vi: [x, 0, z], huong: z > 0 ? 180 : 0, w: 6, d: 3.5, ngoi: 'xam', hien: true, cu: 0.2 }); } // nhà phố ngói/ lầu hai tầng (trước: nhà vách đất)
  for (let i = 0; i < 14; i++) { const z = (i % 2 ? 1 : -1) * (15 + hash(i, 3) * 6), x = -34 + Math.floor(i / 2) * 8 + hash(i, 4) * 2; if (o.cong && x > 17) continue; (i % 3 ? KT.phong : KT.lauCac)(s, { vi: [x, 0, z], huong: z > 0 ? 180 : 0, w: 7, d: 4, h: 3, tang: 2, hT: 3, ngoi: i % 4 ? 'xam' : 'luc', xa: true, nen: 0.3 }); } // dãy mái phố phía sau
  if (o.cong) { // Đằng gia thành (ch.79): tường đá xám thấp ngang x=20 (cổng giữa, z −1.8…1.8), cổng mái ngói, cờ vàng nhạt, bảng CẤM ĐẤU; ngoài cổng (x>20) đường đất
    const da = daMat('#8a8680', 0.3, 4), ngoi = toon(0x4a4a52);
    for (const [z0, z1] of [[-30, -1.8], [1.8, 30]]) { box(s, 1.0, 3.2, z1 - z0, da, [20, 1.6, (z0 + z1) / 2], { outline: 0.006 }); const g = new THREE.Group(); g.position.set(20, 3.2, (z0 + z1) / 2); g.rotation.y = Math.PI / 2; s.add(g); KT.maiCong(g, { w: z1 - z0, d: 1.1, h: 0.4, kieu: 'hiet', ngoi: 'xam', over: 0.3, lift: 0.04, sweep: 0, nocThu: false, khongXiVan: true }); } // tường đá mũ ngói
    for (const z of [-2.0, 2.0]) box(s, 0.6, 4.2, 0.6, toon(0x6a5030), [20, 2.1, z], { outline: 0.006 }); box(s, 1.6, 0.5, 4.8, toon(0x6a5030), [20, 4.3, 0], { outline: 0.006 }); box(s, 2.4, 0.35, 7.2, da, [20, 4.72, 0], { outline: 0.006 }); KT.dien(s, { vi: [20, 4.9, 0], huong: 90, gian: 3, rg: 1.9, sau: 1, cot: 2.2, nen: 0, bac: false, ngoi: 'xam', den: true }); // lầu canh trên cổng
    const bang = canvasTex(512, 160, (g, w, h) => { g.fillStyle = '#2a2420'; g.fillRect(0, 0, w, h); g.strokeStyle = '#c8a040'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12); g.fillStyle = '#e8d08a'; g.font = 'bold 110px serif'; g.textAlign = 'center'; g.fillText('滕家城', w / 2, 118); });
    const b = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 0.8), toon(0xffffff, bang)); b.position.set(20.82, 3.6, 0); b.rotation.y = Math.PI / 2; s.add(b);
    const cam = canvasTex(256, 384, (g, w, h) => { g.fillStyle = '#d8d4cc'; g.fillRect(0, 0, w, h); g.fillStyle = '#8a1a14'; g.font = 'bold 120px serif'; g.textAlign = 'center'; g.fillText('禁', w / 2, 150); g.fillText('鬥', w / 2, 300); });
    const bc = new THREE.Mesh(new THREE.BoxGeometry(0.2, 1.8, 1.1), [toon(0xb8b4ac), toon(0xb8b4ac), toon(0xb8b4ac), toon(0xb8b4ac), toon(0xffffff, cam), toon(0xb8b4ac)]); bc.position.set(22.5, 0.9, -3.4); bc.rotation.y = Math.PI / 2; s.add(bc);
    for (const z of [-6, 6]) { box(s, 0.08, 4.2, 0.08, toon(0x5a4a30), [21, 2.1, z], { outline: false }); const f = mesh(new THREE.PlaneGeometry(0.9, 1.6), toon(0xe0d080, null, { side: THREE.DoubleSide }), s, [21, 3.2, z + 0.5], { rot: [0, Math.PI / 2, 0], outline: 0.004 }); f.receiveShadow = false; k.capNhat.push(t => { f.rotation.x = Math.sin(t * 2 + z) * 0.15; }); }
    mesh(new THREE.PlaneGeometry(60, 5), toon(0xa89068), s, [50, 0.012, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  nuiXa(k); return {};
};
import { CHO_NGUOI } from './boicanh.js';
function nguoiDonCho(s, x, z, h) { CHO_NGUOI.push({ vi: [x, 0, z], mau: 0x6a5a48, co: 1, huong: h * Math.PI / 180 }); }

// ---------- nhà Vương Lâm ngày mừng thọ (bc.tho): băng đỏ chữ 壽 trên cổng, đèn lồng đỏ, mâm cỗ, quà chất đống ----------
// ch.70: nhà họ Vương năm năm sau thành TAM HỢP VIỆN (o.tam_hop): thêm dãy nhà đông (đối xứng bếp tây), tường sân thấp, cổng mái ngói có chữ Phúc lớn đỏ, đèn lồng; chữ Phúc dán cửa nhà chính
function tamHop(k, o) {
  const s = k.scene; const toi = k.gio === 'dem' || k.gio === 'chang-vang' || k.gio === 'sang-suong';
  KT.phong(s, { vi: [6.0, 0, -1.4], huong: -90, w: 4.0, d: 3, h: 2.3, cuaSo: [1.0], sangDen: toi, ngoi: 'xam', nen: 0.25 });
  const tuong = toon(0xd8d0c0), ngoi = toon(0x4a4a52);
  for (const [a, b] of [[[-8, -3], [-8, 3.2]], [[-8, 3.2], [7.6, 3.2]], [[8.4, 3.2], [8.4, 2.6]], [[8.4, 0.4], [8.4, -3]]]) { const dx = b[0] - a[0], dz = b[1] - a[1], L = Math.hypot(dx, dz); const w = box(s, L, 1.4, 0.25, tuong, [(a[0] + b[0]) / 2, 0.7, (a[1] + b[1]) / 2], { rot: [0, -Math.atan2(dz, dx), 0], outline: 0.004 }); box(s, L + 0.2, 0.12, 0.5, ngoi, [(a[0] + b[0]) / 2, 1.46, (a[1] + b[1]) / 2], { rot: [0, -Math.atan2(dz, dx), 0], outline: 0.004 }); }
  const phuc = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#c0181a'; g.save(); g.translate(w / 2, h / 2); g.rotate(Math.PI / 4); g.fillRect(-88, -88, 176, 176); g.restore(); g.fillStyle = '#f2d050'; g.font = 'bold 150px serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('福', w / 2, h / 2 + 8); });
  const mp = toon(0xffffff, phuc, { side: THREE.DoubleSide, transparent: true }); mp.alphaTest = 0.5;
  const p1 = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1.3), mp); p1.position.set(8.1, 2.15, 1.5); p1.rotation.y = Math.PI / 2; s.add(p1);
  const p2 = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.8), mp); p2.position.set(0, 1.9, -2.55); s.add(p2);
  const go = toon(0x7a2a1a); for (const z of [0.3, 2.7]) box(s, 0.28, 2.9, 0.28, go, [8.2, 1.45, z], { outline: 0.004 }); box(s, 0.6, 0.35, 3.2, go, [8.2, 2.95, 1.5], { outline: 0.004 }); box(s, 1.3, 0.14, 3.9, ngoi, [8.2, 3.2, 1.5], { outline: 0.005 });
  for (const z of [0.0, 3.0]) denLong(k, s, [8.5, 2.5, z], 1.0, 1.0);
}
const _nhaVuong = BOICANH['nha-vuong'];
BOICANH['nha-vuong'] = (k, o) => {
  const r = _nhaVuong(k, o); if (o.tam_hop) tamHop(k, o); if (!o.tho) return r; const s = k.scene;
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
  const san = new THREE.Mesh(new THREE.CircleGeometry(40, 48), new THREE.MeshBasicMaterial({ map: mo, transparent: true, depthWrite: false })); san.rotation.x = -Math.PI / 2; san.receiveShadow = true; s.add(san); // sương mỏng mờ dần ra xa (không mép cứng)
  // tinh vân chàm–tím loang quanh vô tận + sao li ti; sàn là mặt nước phẳng soi lại tinh vân, gợn nhẹ (tối hẳn khi vật sáng đã tắt: tat_het)
  const uN = { t: { value: 0 }, s: { value: o.tat_het ? 0.28 : 1 } }, TV = NHIEU_GLSL + 'uniform float t; uniform float s; vec3 van(vec3 d){ vec3 q = d * 2.1 + vec3(0.0, 0.0, t * 0.012); float a = fb(q + 1.4 * fb(q * 1.6 + 3.0)), b = fb(q * 1.3 + 9.0); vec3 c = mix(vec3(0.004, 0.005, 0.018), vec3(0.03, 0.05, 0.19), smoothstep(0.35, 0.72, a)); c += vec3(0.13, 0.05, 0.22) * smoothstep(0.5, 0.8, b) * 0.7 + vec3(0.02, 0.13, 0.17) * smoothstep(0.55, 0.85, a) * 0.8; vec3 g = d * 150.0, i = floor(g); float h = h3(i * 1.37 + 5.0); float sao = step(0.9965, h) * smoothstep(0.5, 0.05, length(fract(g) - 0.5)) * (0.6 + 0.4 * sin(t * 2.0 + h * 9000.0)); return (c + vec3(0.7, 0.8, 1.0) * sao) * s; }';
  const vom = new THREE.Mesh(new THREE.SphereGeometry(140, 48, 32), new THREE.ShaderMaterial({ uniforms: uN, side: THREE.BackSide, depthWrite: false, vertexShader: 'varying vec3 p; void main(){ p = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', fragmentShader: TV + 'varying vec3 p; void main(){ gl_FragColor = vec4(van(normalize(p)), 1.0); }' })); vom.renderOrder = -10; s.add(vom);
  const nuoc = new THREE.Mesh(new THREE.CircleGeometry(138, 64), new THREE.ShaderMaterial({ uniforms: uN, vertexShader: 'varying vec3 w; void main(){ vec4 m = modelMatrix * vec4(position, 1.0); w = m.xyz; gl_Position = projectionMatrix * viewMatrix * m; }', fragmentShader: TV + 'varying vec3 w; void main(){ vec3 v = normalize(w - cameraPosition); float x = length(w - cameraPosition), gon = exp(-x * 0.05); vec3 n = normalize(vec3((n3(vec3(w.xz * 1.6, t * 0.5)) - 0.5) * 0.16 * gon, 1.0, (n3(vec3(w.zx * 1.6 + 7.0, t * 0.5)) - 0.5) * 0.16 * gon)); vec3 r = reflect(v, n); r.y = abs(r.y); float f = 0.35 + 0.65 * pow(1.0 - max(0.0, dot(-v, n)), 2.0); vec3 c = van(r) * f + vec3(0.012, 0.018, 0.05) * s * exp(-length(w.xz) * 0.12); gl_FragColor = vec4(c, 1.0); }' })); nuoc.rotation.x = -Math.PI / 2; nuoc.position.y = -0.012; s.add(nuoc);
  nuoc.material.depthWrite = false; nuoc.renderOrder = -3; // mặt nước không ghi độ sâu: quầng/ hiệu ứng hạ thấp qua mặt nước không bị cắt thành vạch ngang (phim-my-thuat)
  san.material.opacity = 0.45; k.capNhat.push(t => { uN.t.value = t; });
  const mauV = [[0.75, 0.85, 1], [0.6, 0.75, 1], [1, 0.92, 0.7], [0.85, 0.7, 1], [0.7, 1, 0.9]];
  const VAT = []; for (let i = 0; i < 260; i++) { const a = hash(i, 1) * 6.283, r = 2.2 + Math.pow(hash(i, 2), 0.7) * 45, y = 0.4 + Math.pow(hash(i, 3), 1.4) * 22; VAT.push([Math.cos(a) * r, y, Math.sin(a) * r, 0.06 + hash(i, 4) * (r > 20 ? 2.2 : 0.5), mauV[i % 5], hash(i, 5) * 6]); }
  // o.rung [t0, t1]: quầng đột phá lan ra — vật phát sáng rung theo sóng (gần rung trước); o.dong t: từ lúc này thấy linh khí cuộn chảy bên trong từng vật (mắt mới sau Ngưng Khí)
  const CAU = []; for (let i = 0; i < 40; i++) { const [x, y, z, c, m] = VAT[i]; CAU.push(mesh(i % 3 ? new THREE.SphereGeometry(c * 0.6, 12, 10) : new THREE.OctahedronGeometry(c * 0.7, 0), new THREE.MeshBasicMaterial({ color: new THREE.Color(...m) }), s, [x, y, z], { cast: false, outline: false })); }
  const rung = (t, x, z, ph) => { if (!o.rung || t < o.rung[0] || t > o.rung[1] + 1) return 0; const r = Math.hypot(x, z), song = (t - o.rung[0]) * 14; const a = Math.max(0, 1 - Math.abs(r - song) / 6) + (r < song ? 0.25 * Math.max(0, 1 - (t - o.rung[1])) : 0); return a * 0.12 * Math.sin(t * 40 + ph * 7); };
  k.capNhat.push(t => { CAU.forEach((m, i) => { const [x, y, z, , , ph] = VAT[i]; const d = rung(t, x, z, ph); m.position.set(x + Math.sin(t * 0.2 + ph) * 0.3 + d, y + Math.sin(t * 0.35 + ph) * 0.25 + d * 0.6, z); }); });
  const tat = (x, z) => o.tat == null ? 1 : clamp(1 - (o.tat_het ? 1 : (k._t - o.tat - Math.hypot(x, z) * 0.12) / 0.4), 0, 1); // o.tat t: vật phát sáng tắt dần từ gần ra xa (dây chuyền); o.tat_het: tắt sạch
  k.capNhat.unshift(t => { k._t = t; CAU.forEach((m, i) => { m.visible = tat(VAT[i][0], VAT[i][2]) > 0.05; }); });
  k.capNhat.push(t => { const dong = o.dong != null && t >= o.dong; for (const [x, y, z, c, m, ph] of VAT) { const d = rung(t, x, z, ph); const p = V(x + Math.sin(t * 0.2 + ph) * 0.3 + d, y + Math.sin(t * 0.35 + ph) * 0.25 + d * 0.6, z); const sg = tat(x, z); if (sg <= 0.02) continue; k.FX.emit(p, c * 1.6 * (1 + Math.abs(d) * 4), m, (0.55 + Math.abs(d) * 3) * sg); if (y < 6) k.DUST.emit(V(p.x, 0.02, p.z), c * 1.2, m, 0.12 * sg);
      if (dong && c < 0.6 && Math.hypot(x, z) < 9) for (let j = 0; j < 6; j++) { const a = t * (1.5 + j * 0.3) + j * 1.05 + ph; k.FX.emit(p.clone().add(V(Math.cos(a) * c * 0.45, Math.sin(a * 1.3) * c * 0.35, Math.sin(a) * c * 0.45)), c * 0.12, [1, 1, 1], 0.9); } }
    if (o.tat_het) return; for (let i = 0; i < 300; i++) { const p = V((hash(i, 11) - 0.5) * 40, hash(i, 12) * 12, (hash(i, 13) - 0.5) * 40); p.y += Math.sin(t * 0.4 + i) * 0.2; k.FX.emit(p, 0.03, [0.8, 0.88, 1], 0.5 * (0.5 + 0.5 * Math.sin(t * 2 + i))); } });
  const vien = new THREE.DirectionalLight(0x8aa8ff, 1.2); vien.position.set(-3, 4, -4); s.add(vien); const am = new THREE.HemisphereLight(0x5a6ab0, 0x141834, 0.7); s.add(am);
  return {};
};

// ---------- bóng người in trên giấy cửa / vách (đèn dầu phía sau): o {vi, huong, w, h, kieu: 'cai' (TH đứng vung tay cãi, LUU ngồi) | 'riu' (bóng giơ rìu bổ xuống, bóng kia gục — không quay trực diện), tu, vach} ----------
export function bongNguoi(k, o) {
  const W = o.w ?? 1.0, H = o.h ?? 0.75; const cv = document.createElement('canvas'); cv.width = 512; cv.height = Math.round(512 * H / W); const g = cv.getContext('2d'); const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const pl = mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshBasicMaterial({ map: tex, transparent: !!o.vach, depthWrite: !o.vach, toneMapped: false }), k.scene, o.vi, { rot: [0, deg(o.huong ?? 0), 0], cast: false, outline: false });
  const cw = cv.width, ch = cv.height; const nguoi = (x, y, s, fn) => { g.save(); g.translate(x, y); g.scale(s, s); fn(); g.restore(); };
  const than = (ngoi) => { g.beginPath(); g.ellipse(0, -152, 14, 17, 0, 0, 7); g.fill(); g.fillRect(-6, -137, 12, 10); g.beginPath(); g.moveTo(-27, -128); g.quadraticCurveTo(0, -134, 27, -128); g.lineTo(19, -66); g.lineTo(ngoi ? 44 : 30, ngoi ? -44 : 0); g.lineTo(ngoi ? -22 : -30, ngoi ? -44 : 0); g.lineTo(-19, -66); g.closePath(); g.fill(); g.beginPath(); g.ellipse(0, -160, 7, 6, 0, 0, 7); g.fill(); if (ngoi) { g.fillRect(-22, -52, 70, 14); g.fillRect(36, -50, 11, 50); } };
  const tay = (x, y, a, l = 70) => { g.save(); g.translate(x, y); g.rotate(a); g.fillRect(0, -5, l * 0.5, 10); g.translate(l * 0.5, 0); g.rotate(0.25); g.fillRect(0, -4, l * 0.5, 8); g.restore(); };
  k.capNhat.push(t => { const d = t - (o.tu ?? 0);
    if (o.vach) { g.clearRect(0, 0, cw, ch); const gr = g.createRadialGradient(cw * 0.5, ch * 0.8, 20, cw * 0.5, ch * 0.6, cw * 0.7); gr.addColorStop(0, 'rgba(255,190,110,0.45)'); gr.addColorStop(1, 'rgba(120,70,30,0.0)'); g.fillStyle = gr; g.fillRect(0, 0, cw, ch); }
    else { const gr = g.createRadialGradient(cw * 0.5, ch * 0.7, 10, cw * 0.5, ch * 0.5, cw * 0.75); gr.addColorStop(0, '#ffd89a'); gr.addColorStop(1, '#c88a48'); g.fillStyle = gr; g.fillRect(0, 0, cw, ch); }
    g.fillStyle = o.vach ? 'rgba(20,10,5,0.8)' : 'rgba(40,22,10,0.82)'; g.filter = o.vach ? 'blur(5px)' : 'blur(2px)';
    const sc = ch / 260, day = ch * 0.98;
    if ((o.kieu || 'cai') === 'cai') {
      const vung = Math.sin(t * 5) * 0.35 + Math.sin(t * 2.3) * 0.2;
      nguoi(cw * 0.32, day, sc, () => { than(false); tay(-26, -110, Math.PI + 0.9, 60); tay(26, -110, -0.5 + vung, 75); });
      nguoi(cw * 0.66, day, sc * 0.95, () => { g.scale(-1, 1); than(true); tay(-26, -105, Math.PI + 1.3, 55); tay(26, -105, 1.2, 50); });
    } else {
      const up = clamp(d / 0.6, 0, 1), chem = clamp((d - 0.6) / 0.8, 0, 1), gue = clamp((d - 1.4) / 0.6, 0, 1);
      const a = lerp(-0.4, -2.5, up) + chem * 2.9; // góc tay cầm rìu: giơ cao → bổ xuống
      nguoi(cw * 0.62, day, sc * 1.15, () => { g.scale(-1, 1); than(false); g.save(); g.translate(20, -112); g.rotate(a); g.fillRect(0, -5, 60, 10); g.fillRect(50, -3, 70, 6); g.beginPath(); g.moveTo(112, -3); g.lineTo(134, -20); g.quadraticCurveTo(142, 0, 136, 16); g.lineTo(114, 4); g.fill(); g.restore(); });
      nguoi(cw * 0.36, day + gue * 30 * sc, sc * 1.05, () => { g.rotate(-gue * 1.3); than(false); tay(-26, -110, Math.PI + 0.5 - gue, 65); tay(26, -110, -0.3 + gue, 65); });
    }
    g.filter = 'none';
    if (!o.vach) { g.strokeStyle = '#2a1a10'; g.lineWidth = 10; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * cw / 4, 0); g.lineTo(i * cw / 4, ch); g.stroke(); } for (let i = 0; i <= 3; i++) { g.beginPath(); g.moveTo(0, i * ch / 3); g.lineTo(cw, i * ch / 3); g.stroke(); } }
    tex.needsUpdate = true; });
  return pl;
}

// ---------- phòng Lưu (B26 phòng trong): cửa ở vách TRÁI (x=-2.6, z 0), TH dán lưng vách PHẢI (x=2.6), bàn + đèn dầu sau-giữa (0.3,·,-1.5), ghế LUU (0.2,·,-0.55) quay sang phải,
//     giường sát vách sau-trái (-1.5,·,-1.75) có ngăn bí mật (o.ngan t: bật ra), o.dap t: cửa bị đạp tung bật vào trong (gỗ vụn, bụi); o.cuaMo: cửa đã vỡ mở sẵn;
//     o.bongVach {tu}: bóng rìu trên vách sau (đèn dầu hắt) ----------
BOICANH['phong-luu'] = (k, o) => {
  const s = k.scene; const go = toon(0x6a4a30), goT = toon(0x3e2a1c), tuong = toon(0x8a7456);
  const san = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#5a4030'; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#644834' : '#553c2c'; g.fillRect(0, i * 32, w, 30); } g.fillStyle = 'rgba(20,10,5,0.5)'; for (let i = 0; i < 8; i++) g.fillRect(0, i * 32 + 30, w, 2); });
  san.wrapS = san.wrapT = THREE.RepeatWrapping; san.repeat.set(2, 2); mesh(new THREE.PlaneGeometry(5.2, 4.6), toon(0xffffff, san), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  box(s, 5.2, 2.7, 0.1, tuong, [0, 1.35, -2.3], { outline: false }); box(s, 0.1, 2.7, 4.6, tuong, [2.6, 1.35, 0], { outline: false });
  box(s, 0.1, 2.7, 1.8, tuong, [-2.6, 1.35, -1.4], { outline: false }); box(s, 0.1, 2.7, 1.8, tuong, [-2.6, 1.35, 1.4], { outline: false }); box(s, 0.1, 0.6, 1.0, tuong, [-2.6, 2.4, 0], { outline: false });
  if (o.tuongTruoc) box(s, 5.2, 2.7, 0.1, tuong, [0, 1.35, 2.3], { outline: false });
  mesh(new THREE.PlaneGeometry(5.2, 4.6), goT, s, [0, 2.7, 0], { rot: [Math.PI / 2, 0, 0], cast: false });
  for (const z of [-1.2, 0.2, 1.6]) box(s, 5.2, 0.14, 0.16, goT, [0, 2.62, z], { outline: false });
  for (const [x, z, w, d] of [[0, -2.24, 5.2, 0.04], [2.54, 0, 0.04, 4.6]]) box(s, w, 0.6, d, goT, [x, 0.3, z], { outline: false, cast: false }); // ván chân tường
  for (const z of [-0.55, 0.55]) box(s, 0.14, 2.1, 0.14, goT, [-2.58, 1.05, z]); box(s, 0.14, 0.14, 1.24, goT, [-2.58, 2.1, 0]);
  // ngoài cửa: sân đêm xanh trăng
  mesh(new THREE.PlaneGeometry(6, 6), new THREE.MeshBasicMaterial({ color: 0x1c2438 }), s, [-5.6, 1.5, 0], { rot: [0, Math.PI / 2, 0], cast: false, outline: false });
  mesh(new THREE.PlaneGeometry(3, 6), toon(0x3a3e48), s, [-4.1, 0.001, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  // cánh cửa: bản lề ở mép z=-0.5; đạp → xoay vào trong + gỗ vụn văng
  const cua = new THREE.Group(); cua.position.set(-2.58, 0, -0.5); s.add(cua); box(cua, 0.06, 2.0, 1.0, go, [0, 1.0, 0.5]); for (const y of [0.5, 1.5]) box(cua, 0.08, 0.08, 0.96, goT, [0.01, y, 0.5]);
  const VUN = []; for (let i = 0; i < 14; i++) { const v = box(s, 0.03 + hash(i, 1) * 0.05, 0.02, 0.15 + hash(i, 2) * 0.25, go, [-2.5, 1, 0], { outline: 0.003 }); v.visible = false; VUN.push(v); }
  k.capNhat.push(t => { let a = o.cuaMo ? 1.35 : 0; if (o.dap != null && t >= o.dap) { const u = clamp((t - o.dap) / 0.35, 0, 1); a = 1.35 * (1 - Math.pow(1 - u, 3)) + Math.sin(clamp((t - o.dap - 0.35) * 9, 0, 9)) * 0.06 * Math.exp(-(t - o.dap) * 3); }
    cua.rotation.y = a;
    if (o.dap != null) { const d = t - o.dap; VUN.forEach((v, i) => { v.visible = d > 0 && d < 3; if (!v.visible) return; const tt = Math.min(d, 0.9); const vx = 1.5 + hash(i, 3) * 2.5, vy = 1 + hash(i, 4) * 2.5, vz = (hash(i, 5) - 0.5) * 3; v.position.set(-2.5 + vx * tt, Math.max(0.02, 1.0 + hash(i, 6) * 0.8 + vy * tt - 4.9 * tt * tt), vz * tt); v.rotation.set(d * 9 * hash(i, 7), d * 7, d * 5 * hash(i, 8)); });
      if (d > 0 && d < 1.2) for (let i = 0; i < 40; i++) { const r = d * (0.6 + hash(i, 9) * 1.4); k.DUST.emit(V(-2.45 + r * 0.7, 0.3 + hash(i, 10) * 1.8, (hash(i, 11) - 0.5) * 2 * r), 0.3 + d * 0.6, [0.6, 0.55, 0.48], 0.45 * (1 - d / 1.2)); } } });
  // bàn + đèn dầu + ghế Lưu (quay sang phải) + đồ đạc
  banGhe(s, [0.3, 0, -1.5], 0, { w: 1.2, d: 0.6, h: 0.75 }); if (o.den !== false) denDau(k, s, [0.55, 0.78, -1.55]); if (o.ghe !== false) ghe(s, [0.2, 0, -0.55], 0.45, Math.PI / 2);
  for (const [x, z] of [[0.05, -1.45], [0.2, -1.6]]) mesh(new THREE.CylinderGeometry(0.04, 0.03, 0.07, 10), toon(0xd8ccb4), s, [x, 0.815, z], { outline: 0.003 });
  box(s, 0.22, 0.04, 0.3, toon(0x3a4a6a), [-0.05, 0.8, -1.6], { rot: [0, 0.3, 0], outline: 0.003 }); // sổ sách
  // giường + ngăn bí mật dưới ván
  box(s, 1.9, 0.42, 1.0, go, [-1.5, 0.21, -1.75]); box(s, 1.85, 0.06, 0.95, toon(0x8a7a60), [-1.5, 0.45, -1.75], { outline: false }); box(s, 0.45, 0.12, 0.3, toon(0x6a3a2a), [-2.2, 0.53, -1.8], { outline: 0.004 });
  const ngan = new THREE.Group(); ngan.position.set(-1.2, 0.12, -1.24); s.add(ngan); box(ngan, 0.5, 0.18, 0.4, goT, [0, 0, -0.2]); box(ngan, 0.52, 0.2, 0.03, go, [0, 0, 0.01]);
  k.capNhat.push(t => { ngan.position.z = -1.24 + (o.ngan != null ? 0.32 * clamp((t - o.ngan) / 0.4, 0, 1) : 0); });
  // củi góc phải sau, tranh chữ trên vách
  for (let i = 0; i < 6; i++) mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.8, 7), toon(i % 2 ? 0x8a6a48 : 0x7a5a3c), s, [2.2 - (i % 3) * 0.13, 0.06 + Math.floor(i / 3) * 0.12, -1.9], { rot: [Math.PI / 2, 0, 0.1], outline: 0.003 });
  const tranh = canvasTex(96, 240, (g, w, h) => { g.fillStyle = '#d8ccae'; g.fillRect(0, 0, w, h); g.fillStyle = '#5a2a1a'; g.font = 'bold 44px serif'; g.textAlign = 'center'; ['財', '源'].forEach((c, i) => g.fillText(c, w / 2, 90 + i * 80)); });
  mesh(new THREE.PlaneGeometry(0.35, 0.85), toon(0xffffff, tranh), s, [1.3, 1.7, -2.24], { cast: false, outline: false });
  if (o.bongVach) bongNguoi(k, { vi: [0.4, 1.35, -2.23], w: 3.6, h: 2.5, kieu: 'riu', vach: true, tu: o.bongVach.tu ?? 0 });
  return { cua: [-2.6, 0, 0] };
};

// ---------- B44 khe núi sâu đêm: bờ đá bên TRÁI (x < 0, mép ở x = 0), khe sâu sương mù x 0..7, vách bờ bên kia dựng ở x ≈ 7; trăng lạnh ----------
BOICANH['khe-nui'] = (k, o) => {
  const s = k.scene; const da = daMat('#4e4a44', 0.35, 5);
  const bo = new THREE.Mesh(new THREE.PlaneGeometry(30, 40, 40, 40), da); bo.rotation.x = -Math.PI / 2; bo.position.set(-15, 0, 0); const P = bo.geometry.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); P.setZ(i, (x > 14.7 ? -(x - 14.7) * 3 : 0) + 0.12 * nhieu(x * 0.5, y * 0.5, 0) + (x < 13.6 ? 0 : (hash(i, 3) - 0.5) * 0.1)); } bo.geometry.computeVertexNormals(); bo.receiveShadow = true; s.add(bo);
  const vach = new THREE.Mesh(new THREE.PlaneGeometry(40, 30, 40, 30), daMat('#3e3a36', 0.5, 6)); vach.position.set(0.05, -15, 0); vach.rotation.y = Math.PI / 2; const Q = vach.geometry.attributes.position; for (let i = 0; i < Q.count; i++) Q.setZ(i, 0.5 * nhieu(Q.getX(i) * 0.3, Q.getY(i) * 0.3, 1)); vach.geometry.computeVertexNormals(); s.add(vach); // vách khe phía ta
  const doi = new THREE.Mesh(new THREE.PlaneGeometry(40, 40, 40, 40), daMat('#5a5650', 0.5, 6)); doi.position.set(7.5, -8, 0); doi.rotation.y = -Math.PI / 2; const R = doi.geometry.attributes.position; for (let i = 0; i < R.count; i++) R.setZ(i, -0.8 * nhieu(R.getX(i) * 0.25, R.getY(i) * 0.25, 2) + (R.getY(i) > 14 ? (R.getY(i) - 14) * 0.6 : 0)); doi.geometry.computeVertexNormals(); s.add(doi); // vách bờ bên kia
  for (let i = 0; i < 14; i++) daKhoi(s, [-0.4 - hash(i, 1) * 3, 0, -8 + i * 1.2 + hash(i, 2) * 0.6], 0.25 + hash(i, 3) * 0.5, i + 50, { reu: 0.5 });
  for (let i = 0; i < 26; i++) cay(s, [-3.5 - hash(i, 4) * 12, 0, -14 + hash(i, 5) * 28], 1.1 + hash(i, 6), i + 80);
  for (let i = 0; i < 12; i++) cay(s, [9 + hash(i, 7) * 6, 12, -14 + hash(i, 8) * 28], 1.0 + hash(i, 9) * 0.6, i + 120); // rừng trên bờ bên kia
  const tc = new THREE.Group(); tc.position.set(-0.75, 0, 1.8); s.add(tc); const vo = toon(0x3a2c22); mesh(new THREE.CylinderGeometry(0.1, 0.16, 2.2, 7), vo, tc, [0.3, 0.9, 0], { rot: [0, 0, -0.5], outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.05, 0.08, 1.4, 6), vo, tc, [1.0, 1.7, 0.1], { rot: [0, 0, -1.2], outline: 0.006 }); // cây khô chĩa ra khe
  k.capNhat.push(t => { for (let i = 0; i < 90; i++) { const x = 0.5 + hash(i, 11) * 6.5, z = -12 + hash(i, 12) * 24 + Math.sin(t * 0.1 + i) * 0.5, y = -0.6 - hash(i, 13) * 4 + Math.sin(t * 0.2 + i) * 0.15; k.DUST.emit(V(x, y, z), 2.2 + hash(i, 14) * 2.5, [0.5, 0.55, 0.66], 0.09); } // sương mù trong khe
    for (let i = 0; i < 20; i++) { const ph = (t * 0.05 + hash(i, 15)) % 1; k.DUST.emit(V(-1 + ph * 9, 0.2 + hash(i, 16) * 0.6, -6 + hash(i, 17) * 12), 1.2, [0.7, 0.74, 0.8], 0.08 * Math.sin(Math.PI * ph)); } });
  return {};
};

// ---------- B46 bãi giao dịch: bãi trống tuyết phủ cuối đường núi, vách đá vòng cung phía sau (z âm), tùng đen, đá lởm chởm; tâm bãi (0,0), vòng cung bóng đen bán kính ~4 ----------
BOICANH['bai-hoi'] = (k, o) => {
  const s = k.scene; const dat = new THREE.Mesh(new THREE.CircleGeometry(40, 48), toon(0xdfe4ec)); dat.rotation.x = -Math.PI / 2; dat.receiveShadow = true; s.add(dat);
  for (let i = 0; i < 16; i++) { const a = Math.PI * (1.05 + i / 15 * 0.9), r = 9 + hash(i, 1) * 2; const g = new THREE.Mesh(new THREE.PlaneGeometry(5 + hash(i, 2) * 3, 8 + hash(i, 3) * 6, 8, 8), daMat('#3e3c3a', 0.5, 3)); const P = g.geometry.attributes.position; for (let j = 0; j < P.count; j++) P.setZ(j, 0.6 * nhieu(P.getX(j) * 0.4 + i, P.getY(j) * 0.4, 3)); g.geometry.computeVertexNormals();
    g.position.set(Math.cos(a) * r, 3.5, Math.sin(a) * r); g.lookAt(0, 3.5, 0); s.add(g); mesh(new THREE.PlaneGeometry(5, 1.0), toon(0xe8ecf2, null, { side: THREE.DoubleSide }), s, [Math.cos(a) * (r - 0.3), 7.8 + hash(i, 3) * 3, Math.sin(a) * (r - 0.3)], { rot: [-1.2, -a - Math.PI / 2, 0], cast: false, outline: false }); }
  const tung = toon(0x1e2a22); for (let i = 0; i < 26; i++) { const a = hash(i, 4) * 6.283, r = 7 + hash(i, 5) * 8; const x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 2 && Math.abs(x) < 5) continue; const h = 2.5 + hash(i, 6) * 2.5;
    mesh(new THREE.CylinderGeometry(0.08, 0.14, h * 0.4, 6), toon(0x2a1e16), s, [x, h * 0.2, z], { outline: 0.006 }); for (let q = 0; q < 3; q++) { mesh(new THREE.ConeGeometry(0.9 - q * 0.22, h * 0.45, 8), tung, s, [x, h * (0.35 + q * 0.2), z], { outline: 0.012 }); mesh(new THREE.ConeGeometry(0.75 - q * 0.2, h * 0.12, 8), toon(0xe8ecf2), s, [x, h * (0.52 + q * 0.2), z], { outline: false, cast: false }); } }
  for (let i = 0; i < 12; i++) daKhoi(s, [(hash(i, 7) - 0.5) * 16, 0, -4 - hash(i, 8) * 4], 0.3 + hash(i, 9) * 0.5, i + 200, { reu: 0 });
  return { tam: [0, 0, 0] };
};

// ---------- B48 hậu sơn: thung lũng trọc không cỏ, ánh sáng trắng dịu khắp nơi; vách đá khổng lồ bên PHẢI (mặt vách x = 8, nhìn về -x) chi chít hang tổ ong (o.hang: danh sách [y, z] các hang), bãi đất trái-dưới quanh (0,0) ----------
BOICANH['hau-son'] = (k, o) => {
  const s = k.scene; const dat = new THREE.Mesh(new THREE.PlaneGeometry(120, 120, 60, 60), daMat('#8a8276', 0.2, 20)); dat.rotation.x = -Math.PI / 2; const P = dat.geometry.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); const r = Math.hypot(x, y); P.setZ(i, (r > 14 ? (r - 14) * 0.35 : 0) + 0.15 * nhieu(x * 0.3, y * 0.3, 5)); } dat.geometry.computeVertexNormals(); dat.receiveShadow = true; s.add(dat);
  const vach = new THREE.Mesh(new THREE.PlaneGeometry(60, 40, 90, 60), daMat('#6e665c', 0.5, 6)); vach.rotation.y = -Math.PI / 2; vach.position.set(8, 20, 0); const Q = vach.geometry.attributes.position;
  for (let i = 0; i < Q.count; i++) Q.setZ(i, 0.8 * nhieu(Q.getX(i) * 0.15, Q.getY(i) * 0.15, 7) + 0.25 * nhieu(Q.getX(i), Q.getY(i), 8)); vach.geometry.computeVertexNormals(); vach.receiveShadow = true; s.add(vach);
  const toi = new THREE.MeshBasicMaterial({ color: 0x0c0a08 }), daBit = daMat('#5a544c', 0.4, 2); const HANG = [];
  for (let r = 0; r < 9; r++) for (let c = 0; c < 16; c++) { const y = 1.8 + r * 2.6 + (c % 2) * 1.2, z = -18 + c * 2.4 + (hash(r, c) - 0.5) * 0.8; if (y > 26) continue; HANG.push([y, z]);
    const m = new THREE.Mesh(new THREE.CircleGeometry(0.55 + hash(c, r) * 0.2, 10), toi); m.scale.set(1, 1.4, 1); m.rotation.y = -Math.PI / 2; m.position.set(7.92, y, z); s.add(m);
    box(s, 0.5, 0.15, 1.3, daBit, [7.7, y - 0.85, z], { outline: 0.006 }); if (hash(r + 3, c + 7) < 0.35) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.3, 1.7, 1.2), daBit); b.position.set(7.82, y, z); s.add(b); } }
  k.hang = HANG; for (let i = 0; i < 8; i++) daKhoi(s, [(hash(i, 1) - 0.5) * 10 - 2, 0, (hash(i, 2) - 0.5) * 14], 0.3 + hash(i, 3) * 0.5, i + 300, { reu: 0 });
  if (o.sap != null || o.nang != null) { const PH = HANG.map(([y, z], i) => { const b = new THREE.Mesh(new THREE.BoxGeometry(0.3, 1.7, 1.2), daBit); b.position.set(7.82, y + 2.2, z); s.add(b); return [b, y, z, hash(i, 31) * 0.8]; }); // o.sap t: mọi phiến đá cửa hang đồng loạt sập xuống; o.nang t: nâng lên mở hang
    k.capNhat.push(t => { for (const [b, y, z, lech] of PH) { let u = o.sap != null ? clamp((t - o.sap - lech * 0.4) / 0.25, 0, 1) : 1 - clamp((t - o.nang - lech) / 0.8, 0, 1); b.position.y = y + 2.2 * (1 - u * u);
      if (o.sap != null && t > o.sap + lech * 0.4 + 0.25 && t < o.sap + lech * 0.4 + 1.2) { const d = t - o.sap - lech * 0.4 - 0.25; for (let i = 0; i < 3; i++) k.DUST.emit(V(7.4 - d * 0.8, y - 0.8 + d * 0.5 + hash(i, z) * 0.6, z + (hash(i, y) - 0.5) * 1.6), 0.3 + d * 0.8, [0.6, 0.57, 0.52], 0.5 * (1 - d)); } } }); }
  if (o.song) { dongNuoc(k, s, [[-7, 0.04, -26], [-5.5, 0.04, -8], [-6.5, 0.04, 8], [-5, 0.04, 26]], 2.2, { toc: 0.4 }); k.capNhat.push(t => { for (let i = 0; i < 40; i++) { const ph = (t * 0.2 + hash(i, 41)) % 1; k.DUST.emit(V(-6 + (hash(i, 42) - 0.5) * 1.8, 0.1 + ph * 0.8, -12 + hash(i, 43) * 24), 0.4 + ph * 0.5, [0.85, 0.95, 0.92], 0.15 * (1 - ph)); } }); } // sông nhỏ có linh khí mờ bốc
  for (const z of [-30, 30]) { const v2 = new THREE.Mesh(new THREE.PlaneGeometry(60, 30), daMat('#7a7268', 0.5, 4)); v2.position.set(-8, 12, z); v2.rotation.y = z > 0 ? Math.PI : 0; s.add(v2); }
  const am = new THREE.HemisphereLight(0xf2f0ea, 0x8a8276, 1.1); s.add(am); s.fog = new THREE.Fog(0xe6e4de, 20, 90);
  k.capNhat.push(t => { for (let i = 0; i < 60; i++) { const p = V((hash(i, 11) - 0.5) * 20, 1 + hash(i, 12) * 12, (hash(i, 13) - 0.5) * 30); p.y += Math.sin(t * 0.3 + i) * 0.3; k.FX.emit(p, 0.04, [0.8, 1, 0.9], 0.35 * (0.5 + 0.5 * Math.sin(t + i))); } }); // linh khí lơ lửng
  return {};
};
// ---------- B49 hang đá tu luyện: hang nhỏ ~3x3, giường đá giữa-sau, tay nắm đá vách TRÁI (-1.4, 1.2, 0), cửa hang phía +z (z = 1.6); o.cua: 0 mở → 1 đóng, hoặc o.ha [t0,t1] phiến đá hạ xuống / o.nang [t0,t1] nâng lên ----------
BOICANH['hang-da'] = (k, o) => {
  const s = k.scene; const da = daMat('#5e5850', 0.5, 3);
  const geo = new THREE.SphereGeometry(2.2, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.62); const P = geo.attributes.position; for (let i = 0; i < P.count; i++) { const v = V(P.getX(i), P.getY(i), P.getZ(i)); v.multiplyScalar(1 + 0.08 * nhieu(v.x * 2, v.y * 2, v.z * 2)); P.setXYZ(i, v.x * 1.1, v.y * 0.95, v.z); } geo.computeVertexNormals();
  const vom = new THREE.Mesh(geo, da); vom.material.side = THREE.BackSide; s.add(vom); mesh(new THREE.CircleGeometry(2.5, 24), daMat('#4e4840', 0.2, 2), s, [0, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  box(s, 1.8, 0.45, 0.8, daMat('#6a645a', 0.3, 1), [0, 0.225, -1.2], { outline: 0.01 }); // giường đá
  box(s, 0.12, 0.3, 0.12, daMat('#7a7468', 0.3, 1), [-1.95, 1.2, 0], { outline: 0.006 }); mesh(new THREE.TorusGeometry(0.1, 0.03, 6, 12), toon(0x6a645a), s, [-1.88, 1.05, 0], { rot: [0, Math.PI / 2, 0], outline: 0.004 }); // tay nắm đá
  const ngoai = mesh(new THREE.PlaneGeometry(4, 3), new THREE.MeshBasicMaterial({ color: 0xf4f2ec }), s, [0, 1.3, 2.4], { rot: [0, Math.PI, 0], cast: false, outline: false });
  const phien = box(s, 2.4, 2.6, 0.3, daMat('#6a6258', 0.4, 2), [0, 3.6, 1.75], { outline: 0.01 });
  const sang = new THREE.PointLight(0xf8f4ea, 3, 7, 1.2); sang.position.set(0, 1.4, 1.9); s.add(sang);
  k.capNhat.push(t => { let c = o.cua ?? 0; if (o.ha && t >= o.ha[0]) c = clamp((t - o.ha[0]) / (o.ha[1] - o.ha[0]), 0, 1); if (o.nang && t >= o.nang[0]) c = 1 - clamp((t - o.nang[0]) / (o.nang[1] - o.nang[0]), 0, 1);
    phien.position.y = 3.6 - 2.3 * c; sang.intensity = 3 * (1 - c) + 0.05; ngoai.visible = c < 0.99;
    if ((o.ha && t > o.ha[0] && t < o.ha[1] + 0.6) || (o.nang && t > o.nang[0] && t < o.nang[1])) for (let i = 0; i < 12; i++) k.DUST.emit(V((hash(i, 1) - 0.5) * 2.2, phien.position.y - 1.3 + hash(i, 2) * 0.4 - ((t * 2 + hash(i, 3)) % 1) * 1.2, 1.6), 0.05 + hash(i, 4) * 0.06, [0.55, 0.52, 0.48], 0.7); });
  if (o.lanQuang !== false) { const l = new THREE.PointLight(0x7af0d0, 1.2, 4, 1.5); l.position.set(0.6, 0.6, -1.0); s.add(l); k.capNhat.push(t => k.FX.emit(V(0.6, 0.55, -1.0), 0.18, [0.5, 1, 0.85], 0.8)); } // viên đá lân quang
  return { tayNam: [-1.9, 1.05, 0] };
};

// ---------- B52 Thương Tùng phong: đỉnh núi có tùng cổ thụ, thạch đài vuông giữa (0,0) cao 0.6 rộng 8x8, tám khối bạch ngọc khổng lồ đứng vòng quanh (bán kính 9); biển mây dưới chân.
//     o.cau: thêm cây cầu đá vòm cong như trăng khuyết vắt qua biển mây (từ (-40, ·, 0) tới (-8, ·, 0)); o.ngoc_sang t: bạch ngọc bừng sáng; o.ngoc_vo [t, i]: khối bạch ngọc thứ i vỡ nát; o.may_re t: mây quanh đỉnh rẽ ra ----------
BOICANH['thuong-tung'] = (k, o) => {
  const s = k.scene; const demT = /dem/.test(k.gio || ''); const da = daMat(demT ? '#8b8f8c' : '#9a917c', 0.35, 8);
  const dinh = new THREE.Mesh(new THREE.CylinderGeometry(16, 22, 6, 40, 1), da); dinh.position.y = -3; dinh.receiveShadow = true; s.add(dinh);
  box(s, 8, 0.6, 8, daMat('#b8b2a6', 0.15, 3), [0, 0.3, 0], { outline: 0.02 }); for (const [x, z, r] of [[0, 4.6, 0], [0, -4.6, 0], [4.6, 0, 1.5708], [-4.6, 0, 1.5708]]) box(s, 2.4, 0.3, 1.2, daMat('#a8a296', 0.2, 2), [x, 0.15, z], { rot: [0, r, 0], outline: 0.01 }); // bậc lên đài
  const ngoc = new THREE.MeshStandardMaterial({ color: 0xf2f0ea, roughness: 0.35, metalness: 0.05, emissive: 0x000000 }); const NG = [];
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + 0.39; const m = new THREE.Mesh(new THREE.BoxGeometry(2.2, 6.5, 1.0), ngoc); m.position.set(Math.cos(a) * 10, 3.25, Math.sin(a) * 10); m.lookAt(0, 3.25, 0); m.castShadow = true; s.add(m); NG.push(m);
    const kh = canvasTex(128, 384, (g, w, h) => { g.canvas.width = w * 4; g.canvas.height = h * 4; g.scale(4, 4); g.fillStyle = '#eeeae0'; g.fillRect(0, 0, w, h); const CHU = '恒岳開山五百年祖師御劍鎮妖魔趙國群宗皆俯首靈泉洞府聚仙霞結丹長老傳真法弟子三千守正心青松作證雲為海白玉留名萬古存'; // bia khắc lại lịch sử Hằng Nhạc: cột chữ Hán, khung viền, hoa văn mây
      g.strokeStyle = 'rgba(120,108,84,0.7)'; g.lineWidth = 3; g.strokeRect(8, 8, w - 16, h - 16); g.lineWidth = 1.2; g.strokeRect(13, 13, w - 26, h - 26);
      for (const y of [30, h - 30]) for (let q = 0; q < 5; q++) { g.beginPath(); g.arc(24 + q * 20, y, 8, Math.PI * (y < 99 ? 1 : 0), Math.PI * (y < 99 ? 2 : 1)); g.stroke(); g.beginPath(); g.arc(24 + q * 20, y, 3.5, 0, 6.3); g.stroke(); }
      g.font = '22px "Noto Serif CJK SC","Songti SC","STSong",serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
      for (let c = 0; c < 4; c++) for (let q = 0; q < 12; q++) { const ch = CHU[(i * 7 + c * 12 + q) % CHU.length], x = w - 28 - c * 24, y = 58 + q * 24.5; g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillText(ch, x + 1, y + 1.2); g.fillStyle = 'rgba(92,80,58,0.85)'; g.fillText(ch, x, y); } });
    const f = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 6.2), new THREE.MeshBasicMaterial({ map: kh, transparent: true, opacity: 0.8 })); f.position.set(0, 0, 0.51); m.add(f); }
  for (let i = 0; i < 14; i++) { const a = hash(i, 1) * 6.283, r = 12 + hash(i, 2) * 3; tungDep(s, Math.cos(a) * r, Math.sin(a) * r, 1.5 + hash(i, 3) * 0.9, i + 400); }
  // B3: bớt toàn thông chóp — phong đỏ/ vàng + cây tán tròn quanh rìa, cờ tông môn hai bên đài
  const LA = [0xffa06a, 0xffc870, 0xffffff, 0xff8a66, 0xffffff]; for (let i = 0; i < 11; i++) { const a = i / 11 * 6.283 + 0.1 + hash(i, 51) * 0.3, r = 13.2 + hash(i, 52) * 2.2, c = new THREE.Group(); s.add(c); cay(c, [Math.cos(a) * r, 0, Math.sin(a) * r], 1.0 + hash(i, 53) * 0.6, i + 70); const mau = new THREE.Color(LA[i % 5]); if (i % 5 !== 2 && i % 5 !== 4) c.traverse(m => { if (m.isMesh && m.geometry.type !== 'CylinderGeometry' && !m.material.isShaderMaterial && m.material.side !== THREE.BackSide) { m.material = m.material.clone(); m.material.color.set(mau).multiplyScalar(1.5); m.material.vertexColors && m.material.color.multiplyScalar(1.1); } }); }
  for (const [x, z, c] of [[-8.8, -8.8, 0xa82a20], [8.8, -8.8, 0x2a5aa0], [-8.8, 8.8, 0x2a5aa0], [8.8, 8.8, 0xa82a20]]) coPhuon(k, s, [x, 0, z], c, 4.2);
  // biển mây + đỉnh núi nhô (Mac 02/01): che chân trời xám phẳng
  const mauM = k.gio === 'hoang-hon' ? [0.9, 0.72, 0.68] : /dem/.test(k.gio || '') ? [0.3, 0.36, 0.52] : k.gio === 'may-xam' ? [0.72, 0.8, 0.9] : [0.88, 0.92, 0.97]; manSuong(k, s, mauM, -18);
  const vachN = new THREE.MeshToonMaterial({ color: 0xffffff, vertexColors: true, gradientMap: toon(0xffffff).gradientMap }); const cD = new THREE.Color(demT ? 0x4f5f6c : 0x8a7c66), cR = new THREE.Color(demT ? 0x42565a : 0x5c7a48), cT = new THREE.Color(demT ? 0x3a4a5a : 0x54656e); for (const [x, z, r, h, x0] of [[-34, -40, 11, 27, 1], [-10, -56, 14, 33, 2], [22, -50, 12, 28, 3], [50, -24, 13, 30, 4], [56, 18, 11, 26, 5], [26, 50, 13, 30, 6], [-8, 58, 12, 27, 7], [-86, 24, 15, 33, 8], [-66, -30, 12, 29, 9]]) { const pts = []; for (let i = 0; i <= 12; i++) { const y = i / 12; pts.push(new THREE.Vector2(r * Math.pow(1 - y, 0.62) * (1 + 0.12 * Math.sin(y * 9 + x0)) + 0.05, y * h)); }
    const g = new THREE.LatheGeometry(pts, 16), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const n = 1 + 0.45 * nhieu(P.getX(i) * 0.22 + x0, P.getY(i) * 0.16, P.getZ(i) * 0.22); P.setX(i, P.getX(i) * n); P.setZ(i, P.getZ(i) * n); } g.computeVertexNormals(); { const C = [], N = g.attributes.normal, c = new THREE.Color(); for (let i = 0; i < P.count; i++) { const y = P.getY(i) / h, v = nhieu(P.getX(i) * 0.5, P.getY(i) * 0.35 + x0, P.getZ(i) * 0.5); c.copy(cT).lerp(cD, clamp(y * 1.7)); c.lerp(cR, clamp((y - 0.42 + v * 0.5) * 2.2) * clamp(0.35 + N.getY(i) * 1.4)); c.multiplyScalar(1 + v * 0.28); C.push(c.r, c.g, c.b); } g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); } mesh(g, vachN, s, [x, -16, z], { cast: false });
    for (let q = 0; q < 5; q++) tungDep(s, x + (hash(q, x0) - 0.5) * 3.2, z + (hash(q, x0 + 9) - 0.5) * 3.2, 1.5 + hash(q, x0 + 3), q + x0 * 7).position.y = h - 18.6; }
  const MAY = []; for (let i = 0; i < 60; i++) { const a = hash(i, 5) * 6.283, r = 20 + hash(i, 6) * 40; MAY.push([Math.cos(a) * r, -5.5 - hash(i, 7) * 5, Math.sin(a) * r, 6 + hash(i, 8) * 8]); }
  k.capNhat.push(t => { const re = o.may_re != null ? clamp((t - o.may_re) / 2, 0, 1) : 0; for (const [x, y, z, c] of MAY) { const f = 1 + re * 0.6; k.DUST.emit(V(x * f + Math.sin(t * 0.1 + c) * 2, y, z * f), c * 1.5, mauM, 0.4); }
    if (o.ngoc_vo) for (const [tv, iv] of (Array.isArray(o.ngoc_vo[0]) ? o.ngoc_vo : [o.ngoc_vo])) { const m = NG[iv]; if (m) { m.visible = t < tv; if (t >= tv && t < tv + 1.5) { const dv = t - tv; for (let q = 0; q < 60; q++) { const a = hash(q, 31) * 6.283, v = 2 + hash(q, 32) * 5; k.FX.emit(m.position.clone().add(V(Math.cos(a) * v * dv, (hash(q, 33) - 0.3) * 6 + 3 * dv - 4.9 * dv * dv, Math.sin(a) * v * dv)), 0.18 * (1 - dv / 1.5) + 0.05, [0.95, 0.95, 0.92], 0.9); } } } }
    if (o.ngoc_sang != null && t >= o.ngoc_sang) { const u = clamp((t - o.ngoc_sang) / 0.8, 0, 1); ngoc.emissive.setRGB(0.5 * u, 0.5 * u, 0.55 * u); for (const m of NG) for (let q = 0; q < 14; q++) { const ph = (t * 0.8 + hash(q, m.id)) % 1; k.FX.emit(m.position.clone().lerp(V(0, 1.5, 0), ph).add(V(0, (hash(q, 3) - 0.5) * 4, 0)), 0.25, [0.95, 0.97, 1], 0.5 * u * (1 - ph)); } } });
  if (o.cau) { const cauM = daMat('#9a948a', 0.2, 6); const NUA = [new THREE.Group(), new THREE.Group()]; NUA[0].position.set(-44, -1.5, 0); NUA[1].position.set(-8, -1.5, 0); s.add(NUA[0], NUA[1]); for (let i = 0; i <= 40; i++) { const u = i / 40; const x = -44 + u * 36, y = -1.5 + Math.sin(u * Math.PI) * 5; const G = NUA[u < 0.5 ? 0 : 1]; const O = G.position; box(G, 0.95, 0.5, 3.0, cauM, [x - O.x, y - O.y, 0], { rot: [0, 0, Math.cos(u * Math.PI) * 0.45], outline: 0.008 }); if (i % 2 === 0) for (const z of [-1.55, 1.55]) box(G, 0.12, 0.6, 0.12, cauM, [x - O.x, y + 0.5 - O.y, z], { outline: 0.004 }); }
    if (o.cau_gay != null) k.capNhat.push(t => { const d = Math.max(0, t - o.cau_gay); const r = Math.min(1.2, d * d * 0.5); NUA[0].rotation.z = -r; NUA[1].rotation.z = r; if (d > 0 && d < 3) for (let q = 0; q < 30; q++) { const x = -26 + (hash(q, 41) - 0.5) * 3, ph = (d * 0.6 + hash(q, 42)) % 1; k.DUST.emit(V(x, 3.5 - ph * 14, (hash(q, 43) - 0.5) * 3), 0.3 + ph * 0.6, [0.6, 0.58, 0.54], 0.6 * (1 - ph)); } }); k.cau = u => V(-44 + u * 36, -1.25 + Math.sin(u * Math.PI) * 5, 0); } // o.cau_gay t: cầu gãy giữa, hai nửa sập xuống vực
  KT.quanTheNui(k, { vi: [-165, -36, 0], huong: 90, cao: 125, tang: 5, ten: '恒岳', suong: 0.5 }); // Hằng Nhạc phong: cầu đá vòm đáp vào tầng đài thứ hai
  nuiXa(k, { lop: [[92, 24, '#5f7a6e', 11], [125, 34, '#7d93b0', 3], [170, 52, '#a3b6d2', 5]] }); return { dai: [0, 0.6, 0] };
};

// ---------- B56/B57 (ch.71–73): núi trọc + hang bịt đá; thung lũng trước hang — vách đá phủ dây leo/rêu (cửa hang đá chồng ở (0,·,−4)), dã thú nằm phục ----------
//   o.mua 'bit' (đá mới chồng, chưa rêu) | 'xuan' | 'ha' | 'thu' | 'dong' | 'rau' (bốn năm: dây leo kín mít, mặc định); o.vo t: đá bịt rơi xuống, lộ cửa hang tối; o.tron: núi trọc xám nâu (không cỏ)
BOICANH['vach-reu'] = (k, o) => {
  const s = k.scene; const mua = o.mua || 'rau'; const tron = !!o.tron;
  const dat = tron ? daMat('#7a6a58', 0.3, 8) : mua === 'dong' ? toon(0xe8eef2) : mua === 'thu' ? toon(0x9a8a4a) : co(k);
  mesh(new THREE.PlaneGeometry(90, 90), dat, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const da = daMat(tron ? '#8a7a66' : '#6e685e', 0.5, 4);
  const geo = new THREE.BoxGeometry(26, 14, 4, 26, 14, 2); const P = geo.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); if (z > 1.9) P.setZ(i, z + nhieu(x * 0.4, y * 0.4, 1) * 0.3); if (z > 1.5 && Math.abs(x) < 1.6 && y < -3.6) P.setZ(i, P.getZ(i) - 1.5); P.setY(i, y + (y > 6.9 ? nhieu(x * 0.3, 2, 2) * 3 : 0)); } geo.computeVertexNormals();
  const vach = new THREE.Mesh(geo, da); vach.position.set(0, 7, -6.45); vach.receiveShadow = true; s.add(vach);
  for (const [x, z, r] of [[-16, -12, 9], [15, -14, 11], [-24, 4, 7], [26, 2, 8]]) { const m = new THREE.Mesh(new THREE.ConeGeometry(r, r * 1.3, 7), da); m.position.set(x, r * 0.55, z); s.add(m); }
  // đá bịt cửa hang
  const DA_BIT = []; const daBit = daMat('#7a7266', 0.4, 2);
  for (let i = 0; i < 14; i++) { const x = -1.1 + (i % 4) * 0.72 + (Math.floor(i / 4) % 2) * 0.3, y = 0.35 + Math.floor(i / 4) * 0.6; const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.42 + hash(i, 1) * 0.12, 0), daBit); m.position.set(x, y, -4.1 + hash(i, 2) * 0.15); m.rotation.set(hash(i, 3) * 3, hash(i, 4) * 3, 0); m.castShadow = true; s.add(m); DA_BIT.push([m, m.position.clone()]); }
  if (o.chong != null) k.capNhat.push(t => { DA_BIT.forEach(([m, p0], i) => { const u = clamp((t - o.chong - i * 0.17) / 0.75, 0, 1), e = u * u * (3 - 2 * u); m.visible = u > 0; const tu = V((hash(i, 91) - 0.5) * 11, 0.6 + hash(i, 92) * 2, -1 + hash(i, 93) * 4); m.position.copy(tu).lerp(p0, e); m.position.y += Math.sin(Math.PI * e) * 2.2; m.rotation.x = hash(i, 3) * 3 + (1 - e) * 5; if (u > 0.9 && u < 1) for (let q = 0; q < 5; q++) k.DUST.emit(p0.clone().add(V((hash(q, i) - 0.5) * 0.8, -0.2, 0.3)), 0.35, [0.6, 0.55, 0.48], 0.4); }); }); // o.chong t: đá bay tới chồng bít cửa hang
  const hinh = new THREE.Shape(); for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI, rr = 1 + (hash(i, 51) - 0.5) * 0.22, x = Math.cos(a) * 1.35 * rr, y = Math.pow(Math.sin(a), 0.75) * 2.55 * rr; i ? hinh.lineTo(x, y) : hinh.moveTo(x, y); } // miệng hang méo tự nhiên + đá viền
  const lo = new THREE.Group(); s.add(lo); const loM = new THREE.Mesh(new THREE.ShapeGeometry(hinh), new THREE.MeshBasicMaterial({ color: 0x050505 })); loM.position.set(0, 0, -4.42); lo.add(loM);
  for (let i = 0; i < 17; i++) { const a = (i + 0.3) / 17 * Math.PI, m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.3 + hash(i, 52) * 0.24, 0), da); m.position.set(Math.cos(a) * 1.55, Math.pow(Math.sin(a), 0.75) * 2.72, -4.38); m.rotation.set(i, i * 2, i * 3); m.scale.z = 0.8; m.castShadow = true; lo.add(m); }
  // dây leo/ rêu theo mùa
  const mauLa = { bit: null, xuan: 0x7aa84a, ha: 0x3f7a30, thu: 0xc08a30, dong: 0xe8eef0, rau: 0x3a6a2a }[mua];
  const nLa = { bit: 0, xuan: 60, ha: 220, thu: 220, dong: 160, rau: 520 }[mua];
  const LA = []; if (mauLa) { // chùm lá thường xuân: mỗi chùm 8–11 lá nhọn nhỏ, ba sắc, mọc quanh dây
    const hl = new THREE.Shape(); hl.moveTo(0, -0.5); hl.bezierCurveTo(0.12, -0.3, 0.52, -0.34, 0.5, 0.02); hl.bezierCurveTo(0.3, 0.04, 0.22, 0.3, 0, 0.62); hl.bezierCurveTo(-0.22, 0.3, -0.3, 0.04, -0.5, 0.02); hl.bezierCurveTo(-0.52, -0.34, -0.12, -0.3, 0, -0.5); const g0 = new THREE.ShapeGeometry(hl, 3).toNonIndexed(); const gp = g0.attributes.position; const c0 = new THREE.Color(mauLa);
    const CHUM = [0, 1, 2, 3, 4, 5].map(v => { const n = 8 + v % 4, A = new Float32Array(n * gp.count * 3), q = V(), e = new THREE.Euler(); for (let i = 0; i < n; i++) { const h = (a) => hash(i * 7 + a, v + 70), sz = 0.11 + h(1) * 0.09; e.set((h(2) - 0.5) * 1.1, (h(3) - 0.5) * 1.1, 3.14 + (h(4) - 0.5) * 2.0); const ox = (h(5) - 0.5) * 0.42, oy = (h(6) - 0.5) * 0.5, oz = h(7) * 0.12; for (let j = 0; j < gp.count; j++) { q.set(gp.getX(j), gp.getY(j), -Math.abs(gp.getX(j)) * 0.25).multiplyScalar(sz).applyEuler(e); A.set([q.x + ox, q.y + oy, q.z + oz], (i * gp.count + j) * 3); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(A, 3)); g.computeVertexNormals(); return g; });
    const vl = [0.72, 1, 1.28].map(f => toon(c0.clone().multiplyScalar(f).getHex(), null, { side: THREE.DoubleSide }));
    for (let i = 0; i < nLa; i++) { const gan = i < nLa * 0.45, x = (hash(i, 11) - 0.5) * (gan ? 4.0 : 18), y = hash(i, 12) * (gan ? 3.1 : 9.5); const m = new THREE.Mesh(CHUM[i % 6], vl[(hash(i, 13) * 3) | 0]); m.position.set(x, y, -4.0 + hash(i, 15) * 0.2 + (Math.abs(x) > 1.6 || y > 2.9 ? -0.05 : 0.35)); m.rotation.z = (hash(i, 18) - 0.5) * 0.9; m.scale.setScalar(0.85 + hash(i, 19) * 0.7); m.castShadow = i % 3 === 0; s.add(m); LA.push([m, m.position.clone()]); }
    if (mua !== 'dong') { const day = toon(0x2e5020); for (let i = 0; i < Math.min(40, nLa / 8); i++) { const x = (hash(i, 21) - 0.5) * 12; const H = 2.5 + hash(i, 22) * 5, y0 = 1 + H * 0.8 + hash(i, 23) * 3, L = []; for (let q = 0; q <= 7; q++) L.push(V(x + Math.sin(q * 1.3 + i) * 0.22 + (hash(i, 24) - 0.5) * q * 0.16, Math.max(0.05, y0 - H * q / 7), -3.98 + hash(q, i) * 0.14)); mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(L), 28, 0.018 + hash(i, 25) * 0.016, 5), day, s, [0, 0, 0], {}); } } }
  if (mua === 'dong') k.capNhat.push(t => { for (let i = 0; i < 80; i++) { const ph = (t * 0.12 + hash(i, 31)) % 1; k.FX.emit(V((hash(i, 32) - 0.5) * 24, 10 - ph * 10, (hash(i, 33) - 0.5) * 16), 0.05, [1, 1, 1], 0.7); } });
  if (!tron && mua !== 'dong' && mua !== 'bit') for (const [x, z] of [[-9, 2], [-11, -1], [10, 1], [12, -2], [-7, 6], [8, 7]]) cay(s, [x, 0, z], 1.4, (x * 7) | 0);
  if (o.vo != null) k.capNhat.push(t => { const d = Math.max(0, t - o.vo); for (const [m, p0] of DA_BIT) { const j = hash(p0.x * 10, p0.y * 10); const dd = Math.max(0, d - j * 0.5); m.position.set(p0.x + dd * (j - 0.5) * 1.2, Math.max(0.3, p0.y - 4.9 * dd * dd), p0.z + dd * 1.4); m.visible = true; } for (const [m, p0] of LA) if (Math.abs(p0.x) < 1.8 && p0.y < 3) { const dd = Math.max(0, d - hash(p0.x * 13, p0.y * 7) * 0.6); m.position.set(p0.x, Math.max(0.02, p0.y - 3 * dd * dd), p0.z + dd * 0.8); } if (d > 0 && d < 2.5) for (let i = 0; i < 30; i++) k.DUST.emit(V((hash(i, 41) - 0.5) * 3, hash(i, 42) * 2.5 * (1 - d / 2.5), -3.6 + hash(i, 43)), 0.3 + d * 0.3, [0.6, 0.58, 0.5], 0.5 * (1 - d / 2.5)); });
  lo.visible = o.vo != null || o.chong != null; nuiXa(k); return { cua: [0, 0, -4] };
};

// bản đồ tranh cổ: giấy ố, núi thuỷ mặc, sông, chấm địa danh [[tên, x 0..1, y 0..1, cỡ]], vệt son chạy từ điểm đầu tới điểm cuối từ o.tu trong o.lau giây
BOICANH['ban-do'] = (k, o) => {
  const s = k.scene, W = 2048, H = 1152, D = o.diem || [['Hằng Nhạc', 0.16, 0.2, 1], ['Thiên Thuỷ thành', 0.76, 0.66, 2]]; const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  const nen = document.createElement('canvas'); nen.width = W; nen.height = H; const n = nen.getContext('2d'); n.fillStyle = '#d9bf8c'; n.fillRect(0, 0, W, H); for (let i = 0; i < 260; i++) { const x = hash(i, 1) * W, y = hash(i, 2) * H, r = 40 + hash(i, 3) * 220, q = n.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, hash(i, 4) > 0.5 ? 'rgba(120,80,36,0.07)' : 'rgba(255,240,200,0.08)'); q.addColorStop(1, 'rgba(0,0,0,0)'); n.fillStyle = q; n.fillRect(0, 0, W, H); } for (let i = 0; i < 9000; i++) { n.fillStyle = `rgba(90,60,30,${hash(i, 5) * 0.12})`; n.fillRect(hash(i, 6) * W, hash(i, 7) * H, 1 + hash(i, 8) * 9, 1); }
  n.strokeStyle = 'rgba(70,40,20,0.75)'; n.lineWidth = 8; n.strokeRect(50, 50, W - 100, H - 100); n.lineWidth = 2.5; n.strokeRect(68, 68, W - 136, H - 136);
  const song = [[0.02, 0.5], [0.2, 0.46], [0.36, 0.56], [0.52, 0.5], [0.66, 0.74], [0.84, 0.8], [0.98, 0.9]]; for (const [w, m] of [[30, 'rgba(70,100,110,0.35)'], [3, 'rgba(50,70,80,0.6)']]) { n.strokeStyle = m; n.lineWidth = w; n.beginPath(); song.forEach(([x, y], i) => { if (!i) n.moveTo(x * W, y * H); else { const [a, b] = song[i - 1]; n.quadraticCurveTo(a * W + 90, b * H + (i % 2 ? 50 : -50), x * W, y * H); } }); n.stroke(); }
  const nui = (x, y, r) => { n.beginPath(); n.moveTo(x - r, y); n.quadraticCurveTo(x - r * 0.4, y - r * 0.5, x - r * 0.1, y - r * 1.25); n.quadraticCurveTo(x + r * 0.15, y - r * 1.35, x + r * 0.35, y - r * 0.7); n.quadraticCurveTo(x + r * 0.7, y - r * 0.4, x + r, y); const q = n.createLinearGradient(0, y - r * 1.3, 0, y); q.addColorStop(0, 'rgba(52,58,50,0.85)'); q.addColorStop(1, 'rgba(120,110,80,0)'); n.fillStyle = q; n.fill(); n.strokeStyle = 'rgba(40,30,20,0.7)'; n.lineWidth = 3; n.stroke(); for (let i = 0; i < 4; i++) { n.beginPath(); n.moveTo(x - r * 0.05 + i * r * 0.1, y - r * (1.1 - i * 0.16)); n.quadraticCurveTo(x + i * r * 0.14, y - r * 0.5, x - r * 0.1 + i * r * 0.2, y - r * 0.15); n.lineWidth = 1.6; n.stroke(); } };
  for (let i = 0; i < 46; i++) { const x = 0.07 + hash(i, 11) * 0.86, y = 0.16 + Math.pow(hash(i, 12), 1.3) * 0.72; if (D.some(([, a, b]) => Math.abs(a - x) < 0.13 && y - b > -0.05 && y - b < 0.17) && i > 5) continue; nui(x * W, y * H, 34 + hash(i, 13) * 52 * (1.3 - y)); } nui(D[0][1] * W, D[0][2] * H + 20, 120);
  for (let i = 0; i < 16; i++) { const x = (0.1 + hash(i, 21) * 0.8) * W, y = (0.3 + hash(i, 22) * 0.6) * H; n.fillStyle = 'rgba(60,40,25,0.75)'; for (let q = 0; q < 3; q++) { const a = x + q * 22, b = y + (q % 2) * 10; n.beginPath(); n.moveTo(a - 12, b); n.lineTo(a, b - 10); n.lineTo(a + 12, b); n.fill(); n.fillRect(a - 8, b, 16, 9); } }
  const [tx, ty] = [D[1][1] * W, D[1][2] * H]; n.fillStyle = '#5a3a22'; n.fillRect(tx - 90, ty - 44, 180, 52); for (let i = 0; i < 9; i++) n.fillRect(tx - 90 + i * 21, ty - 56, 12, 14); n.fillStyle = '#d9bf8c'; n.beginPath(); n.arc(tx, ty - 8, 15, Math.PI, 0); n.fill(); n.fillRect(tx - 15, ty - 9, 30, 17); n.fillStyle = '#5a3a22'; for (const q of [-62, 0, 62]) { n.beginPath(); n.moveTo(tx + q - 34, ty - 58); n.lineTo(tx + q, ty - 92); n.lineTo(tx + q + 34, ty - 58); n.fill(); n.fillRect(tx + q - 1.5, ty - 128, 3, 40); n.fillStyle = '#a82418'; n.fillRect(tx + q, ty - 128, 26, 16); n.fillStyle = '#5a3a22'; }
  n.textAlign = 'center'; for (const [ten, x, y, z] of D) { n.font = `bold ${z > 1 ? 58 : 46}px "Songti SC","Times New Roman",serif`; n.lineWidth = 9; n.strokeStyle = 'rgba(226,202,150,0.9)'; n.strokeText(ten, x * W, y * H + 72); n.fillStyle = '#3a1c10'; n.fillText(ten, x * W, y * H + 72); }
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; const bd = new THREE.Mesh(new THREE.PlaneGeometry(16, 9), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false })); bd.position.set(0, 0, 0); s.add(bd);
  const P = new THREE.CatmullRomCurve3([[D[0][1] + 0.05, D[0][2] - 0.01], [0.3, 0.3], [0.42, 0.37], [0.58, 0.52], [D[1][1] - 0.05, D[1][2] - 0.03]].map(([x, y]) => V(x * W, y * H, 0))); k.capNhat.push(t => { const u = clamp((t - (o.tu ?? 0.5)) / (o.lau ?? 3.5), 0, 1); g.drawImage(nen, 0, 0); g.strokeStyle = '#a8180e'; g.lineWidth = 9; g.lineCap = 'round'; g.setLineDash([26, 20]); g.beginPath(); for (let i = 0; i <= 90; i++) { const q = P.getPointAt(Math.max(0.0001, u * i / 90)); i ? g.lineTo(q.x, q.y) : g.moveTo(q.x, q.y); } g.stroke(); g.setLineDash([]); g.fillStyle = '#a8180e'; for (const q of [P.getPointAt(0), P.getPointAt(Math.max(0.0001, u))]) { g.beginPath(); g.arc(q.x, q.y, 15, 0, 6.3); g.fill(); } tex.needsUpdate = true; });
  return {};
};

// ---------- B58/B59 (ch.73–74): QUAN ĐẠO đất vàng chạy dọc trục x (rộng 5, z −2.5…2.5), hàng cây hai bên (z ±5), rừng ven đường (x 6…18, z −7…−16), núi xa;
//   o.trai: bãi trại bên đường — tâm (0,·,9): 10 thùng xe xếp vòng r=5, 3 lều, cọc buộc ngựa, lửa trại ở tâm (đặt hu 'vat' lo-suoi ở (0,0,9)) ----------
BOICANH['quan-dao'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(160, 160), co(k), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const dat = canvasTex(512, 64, (g, w, h) => { g.fillStyle = '#b89a68'; g.fillRect(0, 0, w, h); const r = rnd(7); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${[[150, 120, 80], [200, 175, 130], [120, 95, 60]][i % 3]},${0.3 + r() * 0.4})`; g.fillRect(r() * w, r() * h, 2 + r() * 5, 1 + r() * 2); } g.strokeStyle = 'rgba(110,85,55,0.5)'; g.lineWidth = 3; for (const y of [20, 44]) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } });
  dat.wrapS = THREE.RepeatWrapping; dat.repeat.set(24, 1); mesh(new THREE.PlaneGeometry(160, 5.4), toon(0xffffff, dat), s, [0, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  for (let i = 0; i < 24; i++) for (const z of [-5.2, 5.2]) { const x = -46 + i * 4 + (z > 0 ? 2 : 0); if (o.trai && z > 0 && Math.abs(x) < 9) continue; cay(s, [x, 0, z + (hash(i, z) - 0.5) * 0.8], 1.1 + hash(i, 3) * 0.4, (i * 13 + (z > 0 ? 5 : 0)) | 0); }
  for (let i = 0; i < 40; i++) { const x = 6 + hash(i, 61) * 12, z = -7 - hash(i, 62) * 9; cay(s, [x, 0, z], 1.5 + hash(i, 63) * 0.7, (i * 7 + 3) | 0); }
  if (o.cayTo) { const [x, z] = o.cayTo; cay(s, [x, 0, z], 3.4, 77); const go = daMat('#4a3322', 0.3, 2); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.19, 3.4, 9), go); c.position.set(x - 1.35, 3.02, z - 0.55); c.rotation.set(0, 0.38, Math.PI / 2 - 0.1); c.castShadow = true; s.add(c); const la = new THREE.Shape(); la.moveTo(0, -0.5); la.quadraticCurveTo(0.42, -0.1, 0, 0.6); la.quadraticCurveTo(-0.42, -0.1, 0, -0.5); const gl = new THREE.ShapeGeometry(la, 3); for (let c3 = 0; c3 < 3; c3++) { const N = 420, im = new THREE.InstancedMesh(gl, toon([0x35602a, 0x4a7c36, 0x27481f][c3], null, { side: THREE.DoubleSide }), N), M4 = new THREE.Matrix4(); for (let i = 0; i < N; i++) { const q = (i % 14) + c3 * 14, cx = x - 3.6 + hash(q, 82) * 6, cy = 4.55 + hash(q, 83) * 1.9 + Math.abs(cx - x + 1.6) * -0.12, cz = z - 2.0 + hash(q, 84) * 3, r = 0.55, a = hash(i, c3 + 85) * 6.283, b = Math.acos(2 * hash(i, c3 + 88) - 1); M4.compose(V(cx + Math.sin(b) * Math.cos(a) * r * 1.3, cy + Math.cos(b) * r * 0.6, cz + Math.sin(b) * Math.sin(a) * r), new THREE.Quaternion().setFromEuler(new THREE.Euler(hash(i, 91) * 6, hash(i, 92) * 6, hash(i, 93) * 6)), V(1, 1, 1).multiplyScalar(0.2 + hash(i, 94) * 0.14)); im.setMatrixAt(i, M4); } im.frustumCulled = false; s.add(im); } } // cây lớn có cành ngang cao 3,1 m ngồi được (ngồi ở [x−1.6, 3.2, z−0.62])
  if (o.trai) { const C = V(0, 0, 9); const go = toon(0x6a4a2e), goT = toon(0x4a3220), vai = toon(0xd8cdb0);
    for (let i = 0; i < 10; i++) { if (o.bo_xe?.includes(i)) continue; /* bo_xe: bỏ thùng xe số i (góc i*36°) khi có người đứng đúng chỗ đó */ const a = i / 10 * 6.283; const g = new THREE.Group(); g.position.set(C.x + Math.cos(a) * 5, 0, C.z + Math.sin(a) * 5); g.rotation.y = -a; s.add(g); xeTieu(g, [0, 0, 0], 0, { hat: i * 3 + 1, cang_dai: 1.1, co: i % 3 === 0 }); } // xe tiêu gỗ (trai.js; trước: hộp đỏ + 4 đĩa)
    for (const [x, z] of [[-9, 11], [-10, 7.5], [9, 12]]) leuVai(s, [x, 0, z], Math.atan2(-(C.z - z), C.x - x), { hat: x * 3 + z }); // lều vải mái chữ A, cửa quay vào lửa (trước: chóp trắng trơn)
    for (let i = 0; i < 4; i++) box(s, 0.1, 1.1, 0.1, goT, [8 + i * 0.9, 0.55, 5.6], { outline: 0.004 }); box(s, 3.2, 0.06, 0.06, goT, [9.35, 1.0, 5.6], { outline: false }); }
  nuiXa(k); return { trai: [0, 0, 9] };
};

// ---------- B63 (ch.82): hoang mạc — cát vàng gợn sóng, đụn cát, đá lẻ, cây khô; xa phía tây (−x) bìa rừng Man Hoang phủ sương tím đen (o.rung_xa) ----------
BOICANH['hoang-mac'] = (k, o) => {
  const s = k.scene; const cat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#d2b074'; g.fillRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 1800; i++) { g.fillStyle = `rgba(${[[190, 150, 90], [230, 200, 140], [170, 130, 80]][i % 3]},${0.2 + r() * 0.3})`; g.fillRect(r() * w, r() * h, 3 + r() * 10, 1 + r() * 2); } });
  cat.wrapS = cat.wrapT = THREE.RepeatWrapping; cat.repeat.set(30, 30);
  const geo = new THREE.PlaneGeometry(200, 200, 80, 80); const P = geo.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); const r = Math.hypot(x, y); P.setZ(i, r < 6 ? 0 : (Math.sin(x * 0.08 + y * 0.03) * 1.2 + Math.sin(x * 0.02 - y * 0.05) * 2.5) * Math.min(1, (r - 6) / 20)); } geo.computeVertexNormals();
  const dat = new THREE.Mesh(geo, toon(0xffffff, cat)); dat.rotation.x = -Math.PI / 2; dat.receiveShadow = true; s.add(dat);
  for (let i = 0; i < 14; i++) daKhoi(s, [(hash(i, 1) - 0.5) * 60, 0, (hash(i, 2) - 0.5) * 60], 0.3 + hash(i, 3) * 0.9, i + 300, {});
  const kho = toon(0x5a4632); for (let i = 0; i < 5; i++) { const g = new THREE.Group(); g.position.set((hash(i, 4) - 0.5) * 40, 0, (hash(i, 5) - 0.5) * 40); s.add(g); box(g, 0.14, 2.2, 0.14, kho, [0, 1.1, 0], { rot: [0, 0, 0.1], outline: 0.004 }); for (let j = 0; j < 3; j++) box(g, 0.06, 0.9, 0.06, kho, [0.2 * (j - 1), 1.7 + j * 0.2, 0], { rot: [0, j, 0.9 * (j - 1)], outline: false }); }
  if (o.rung_xa) { const la = toon(0x1e2a1c); for (let i = 0; i < 60; i++) { const z = -60 + i * 2, x = -70 - hash(i, 6) * 8; const m = new THREE.Mesh(new THREE.ConeGeometry(3 + hash(i, 7) * 2, 14 + hash(i, 8) * 8, 7), la); m.position.set(x, 7, z); s.add(m); }
    k.capNhat.push(t => { for (let i = 0; i < 50; i++) { const z = -60 + hash(i, 9) * 120; k.DUST.emit(V(-72 + Math.sin(t * 0.2 + i) * 2, 16 + hash(i, 10) * 6, z), 8, [0.3, 0.15, 0.35], 0.18); } }); }
  nuiXa(k); return {};
};
// ---------- B64 (ch.82): Man Hoang tùng lâm — cổ thụ chọc trời, lá mục, dây leo, chướng khí vàng đục, tán trên phủ sương tím đen, chùm sáng lọt lá; o.ngoai: nhìn từ ngoài bìa rừng (đất cát phía +x) ----------
BOICANH['man-hoang'] = (k, o) => {
  const s = k.scene; const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#2e2a1c'; g.fillRect(0, 0, w, h); const r = rnd(9); for (let i = 0; i < 2200; i++) { g.fillStyle = `rgba(${[[90, 70, 40], [60, 50, 30], [110, 90, 50], [50, 60, 30]][i % 4]},${0.3 + r() * 0.4})`; g.save(); g.translate(r() * w, r() * h); g.rotate(r() * 6); g.fillRect(0, 0, 4 + r() * 9, 2 + r() * 4); g.restore(); } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(20, 20); mesh(new THREE.PlaneGeometry(160, 160), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  if (o.ngoai) mesh(new THREE.PlaneGeometry(80, 160), toon(0xc8a870), s, [40, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const vo = toon(0x3a2e22), reu = toon(0x2a3a1c), la = toon(0x1e3a1a, null, { side: THREE.DoubleSide });
  for (let i = 0; i < (o.ngoai ? 110 : 46); i++) { const x = o.ngoai ? -2.5 - hash(i, 1) * 34 : (hash(i, 1) - 0.5) * 70, z = (hash(i, 2) - 0.5) * (o.ngoai ? 150 : 70); if (!o.ngoai && Math.abs(x) < 16 && Math.abs(z) < 5.5) continue; if (o.trong && Math.hypot(x, z) < 9) continue; if (o.song && Math.abs(x - 5) < 3) continue; const r = 0.6 + hash(i, 3) * 1.1, h = 26 + hash(i, 4) * 18;
    const t = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.7, r * 1.25, h, 9), i % 3 ? vo : reu); t.position.set(x, h / 2, z); t.castShadow = true; s.add(t);
    for (let j = 0; j < 4; j++) { const rr = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.32, 2.2, 5), vo); rr.position.set(x + Math.cos(j * 1.6) * r, 0.5, z + Math.sin(j * 1.6) * r); rr.rotation.set(Math.sin(j * 1.6) * 0.9, 0, -Math.cos(j * 1.6) * 0.9); s.add(rr); }
    const tan = new THREE.Mesh(new THREE.IcosahedronGeometry(6 + hash(i, 5) * 4, 1), la); tan.position.set(x, h, z); tan.scale.y = 0.45; s.add(tan); }
  { // màn rừng sâu: lớp lớp thân cây mờ dần trong chướng khí, trên tối tím, dưới xanh đục → không thủng ra chân trời
    const nen = canvasTex(2048, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1a1224'); gr.addColorStop(0.45, '#26302a'); gr.addColorStop(0.8, '#4a5638'); gr.addColorStop(1, '#2a2e1e'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(77); for (let l = 0; l < 3; l++) for (let i = 0; i < 70; i++) { const b = 6 + r() * 16 * (l + 1) * 0.6, x = r() * w; g.fillStyle = ['rgba(58,68,48,0.55)', 'rgba(38,46,34,0.7)', 'rgba(20,24,20,0.85)'][l]; g.beginPath(); g.moveTo(x - b * 0.4, 0); g.lineTo(x + b * 0.4, 0); g.lineTo(x + b * 0.7, h); g.lineTo(x - b * 0.7, h); g.fill(); } for (let i = 0; i < 9; i++) { const x = r() * w, gg = g.createLinearGradient(0, 0, 0, h); gg.addColorStop(0, 'rgba(210,225,150,0.20)'); gg.addColorStop(1, 'rgba(210,225,150,0)'); g.fillStyle = gg; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 30, 0); g.lineTo(x + 120, h); g.lineTo(x + 40, h); g.fill(); } });
    nen.wrapS = THREE.RepeatWrapping; const m = new THREE.Mesh(o.ngoai ? new THREE.PlaneGeometry(300, 40) : new THREE.CylinderGeometry(40, 40, 40, 48, 1, true), new THREE.MeshBasicMaterial({ map: nen, side: THREE.DoubleSide, fog: false })); m.position.set(o.ngoai ? -40 : 0, 19, 0); if (o.ngoai) m.rotation.y = Math.PI / 2; s.add(m); }
  if (o.song) { const nuoc = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 120), new THREE.MeshStandardMaterial({ color: 0x2a4a5a, roughness: 0.5, metalness: 0.1, transparent: true, opacity: 0.85 })); nuoc.rotation.x = -Math.PI / 2; nuoc.position.set(5, 0.03, 0); s.add(nuoc); for (let i = 0; i < 20; i++) daKhoi(s, [3.3 + (i % 2) * 3.4, 0, -20 + i * 2], 0.3 + hash(i, 61) * 0.3, i + 400, { reu: 0.8 }); k.capNhat.push(t => { for (let i = 0; i < 30; i++) { const z = -15 + ((t * 0.6 + hash(i, 62) * 30) % 30); k.FX.emit(V(5 + (hash(i, 63) - 0.5) * 2.6, 0.05, z), 0.03, [0.8, 0.9, 1], 0.4); } }); } // o.song: suối nhỏ dọc z ở x=5
  if (o.trong) { for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283 + 0.3, r = 9.5 + hash(i, 71) * 2; if (Math.sin(a) > 0.3) continue; /* chừa phía máy quay +z */ const t = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.9, 14, 8), vo); t.position.set(Math.cos(a) * (r + 5), 0.7, Math.sin(a) * (r + 5)); t.rotation.set(0, Math.PI / 2 - a, Math.PI / 2); s.add(t); const gr = new THREE.Mesh(new THREE.IcosahedronGeometry(1.6, 0), toon(0x3a2a1a)); gr.position.set(Math.cos(a) * (r + 1.5), 0.9, Math.sin(a) * (r + 1.5)); gr.scale.set(1, 0.8, 1); s.add(gr); } } // o.trong: khoảng trống cây bị nhổ gốc (thi mị)
  if (o.co_thu) { // o.co_thu [x, z, r]: cây cổ thụ khổng lồ làm điểm nhấn; o.hoc: giây cửa hốc hiện ra (0 = có sẵn), o.hoc_huong độ cửa nhìn về (0 = +z)
    const [cx, cz, cr = 1.7] = o.co_thu; const vt = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#4a3a2a'; g.fillRect(0, 0, w, h); const r = rnd(41); for (let i = 0; i < 260; i++) { g.strokeStyle = ['rgba(22,16,10,0.75)', 'rgba(104,84,58,0.5)', 'rgba(62,76,40,0.45)'][i % 3]; g.lineWidth = 2 + r() * 6; g.beginPath(); let x = r() * w; g.moveTo(x, 0); for (let y = 0; y < h; y += 30) { x += (r() - 0.5) * 12; g.lineTo(x, y); } g.stroke(); } }); vt.wrapS = vt.wrapT = THREE.RepeatWrapping; vt.repeat.set(3, 5);
    const pp = [[1.9, 0], [1.4, 0.5], [1.12, 1.3], [1, 3], [0.92, 10], [0.8, 30]].map(q => new THREE.Vector2(q[0] * cr, q[1])); const tg = new THREE.LatheGeometry(pp, 48), TP = tg.attributes.position; for (let i = 0; i < TP.count; i++) { const x = TP.getX(i), y = TP.getY(i), z = TP.getZ(i), a = Math.atan2(z, x), n = 1 + 0.07 * Math.sin(a * 7) * (1 + 1.6 * Math.exp(-y)) + 0.03 * Math.sin(a * 17 + y); TP.setXYZ(i, x * n, y, z * n); } tg.computeVertexNormals(); const th = new THREE.Mesh(tg, toon(0xffffff, vt)); th.position.set(cx, 0, cz); th.castShadow = th.receiveShadow = true; s.add(th);
    if (o.hoc != null) { const hh = (o.hoc_huong || 0) * Math.PI / 180, hg = new THREE.Group(); hg.position.set(cx + Math.sin(hh) * cr * 1.2, 1.25, cz + Math.cos(hh) * cr * 1.2); hg.rotation.y = hh; s.add(hg); const lo = new THREE.Mesh(new THREE.CircleGeometry(0.6, 32), new THREE.MeshBasicMaterial({ color: 0x160d08 })); lo.scale.set(0.85, 1.3, 1); hg.add(lo); const go = new THREE.MeshBasicMaterial({ color: 0x9a6a3a }); for (let i = 0; i < 24; i++) { const a = i / 24 * 6.283, c = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.2, 0.1), i % 3 ? toon(0x4a3524) : toon(0x33251a)); c.position.set(Math.cos(a) * 0.54, Math.sin(a) * 0.82, -0.06 + hash(i, 6) * 0.06); c.rotation.z = a; hg.add(c); }
      const den = new THREE.PointLight(0xffa860, 0, 5, 1.4); den.position.set(0, 0.1, 0.5); hg.add(den); k.capNhat.push(t => { hg.visible = t >= o.hoc; den.intensity = hg.visible ? 0.8 : 0; if (hg.visible) k.FX.emit(hg.position, 0.9, [1, 0.6, 0.25], 0.16); }); } }
  const day = toon(0x2e4a22); for (let i = 0; i < 30; i++) { const x = (hash(i, 11) - 0.5) * 30 - (o.ngoai ? 18 : 0); let z = (hash(i, 12) - 0.5) * 30; if (!o.ngoai && Math.abs(z) < 4) z += z > 0 ? 4 : -4; if (o.trong && Math.hypot(x, z) < 11.5) continue; /* khoảng trống: không có dây leo che người */ box(s, 0.05, 10 + hash(i, 13) * 10, 0.05, day, [x, 6, z], { rot: [hash(i, 14) * 0.3, 0, hash(i, 15) * 0.3], outline: false }); }
  for (let i = 0; i < 40; i++) { const g = new THREE.Group(); g.position.set((hash(i, 21) - 0.5) * 30 - (o.ngoai ? 17 : 0), 0, (hash(i, 22) - 0.5) * 30); s.add(g); const cao = 0.35 + hash(i, 23) * 0.5; for (let q = 0; q < 7; q++) { const sh = new THREE.Shape(); sh.moveTo(-0.02, 0); sh.quadraticCurveTo(-0.07, cao * 0.5, 0, cao); sh.quadraticCurveTo(0.07, cao * 0.5, 0.02, 0); const b = mesh(new THREE.ShapeGeometry(sh), la, g, [0, 0, 0], { cast: false, outline: false }); b.rotation.order = 'YXZ'; b.rotation.set(0.35 + hash(i * 7 + q, 24) * 0.55, q * 0.9 + i, 0); } } // dương xỉ lá nhọn toả tròn
  if (k.gio === 'trang-dem' || k.gio === 'dem') s.traverse(m => { const v = m.material; if (!m.isMesh || !v || v.userData?.dem) return; // trăng lọt tán: nền + thân cây hắt xanh lạnh, khỏi phải đẩy sáng cả khung (cháy mặt)
    if (v.emissive) { v.userData.dem = 1; if (v.map) { v.emissiveMap = v.map; v.emissive.setRGB(0.5, 0.72, 1.25); } else v.emissive.copy(v.color).multiply(new THREE.Color(0.42, 0.62, 1.05)); } else if (v.isMeshBasicMaterial && v.map) { v.userData.dem = 1; v.color.setRGB(0.75, 1.05, 1.75); } });
  k.capNhat.push(t => { for (let i = 0; i < 70; i++) { const x = (hash(i, 31) - 0.5) * 30 + Math.sin(t * 0.15 + i) * 1.5, z = (hash(i, 32) - 0.5) * 30; k.DUST.emit(V(x, 0.3 + hash(i, 33) * 1.2, z), 1.6 + hash(i, 34), [0.55, 0.5, 0.25], 0.06); }
    for (let i = 0; i < 40; i++) { const x = (hash(i, 41) - 0.5) * 60, z = (hash(i, 42) - 0.5) * 60; k.DUST.emit(V(x, 24 + hash(i, 43) * 10, z), 9, [0.25, 0.12, 0.3], 0.22); } });
  { const cot = canvasTex(64, 256, (g, w, h) => { const im = g.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const u = Math.sin(x / (w - 1) * Math.PI), v = 1 - y / h; im.data.set([216, 232, 160, 255 * u * u * (0.25 + 0.75 * v)], (y * w + x) * 4); } g.putImageData(im, 0, 0); }); const mc = new THREE.MeshBasicMaterial({ map: cot, transparent: true, opacity: 0.16, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending }); for (let i = 0; i < 7; i++) { const c = new THREE.Mesh(new THREE.PlaneGeometry(2.4 + hash(i, 53) * 2, 26), mc); c.position.set((o.ngoai ? -10 : 0) + (i - 3) * 5 + hash(i, 51) * 3, 12, -7 - hash(i, 52) * 9); c.rotation.z = 0.16; s.add(c); } } // chùm sáng lọt tán, mép mềm, luôn ở sau lưng người
  return {};
};

// ---------- B65 (ch.84–86): HỐC CÂY cổ thụ khoét rỗng — lòng gỗ tối vân dọc, cửa hốc trăng xanh rọi vào từ +x, nấm phát quang, rễ tơ rủ; VL ngồi (0,0.75) nhìn −z, lô đỉnh (0,−0.65); máy quay nên ở phía −x, |x| ≤ 2.5 ----------
BOICANH['hoc-cay'] = (k, o) => {
  const s = k.scene; const go = canvasTex(1024, 512, (g, w, h) => { g.fillStyle = '#4a3320'; g.fillRect(0, 0, w, h); const r = rnd(31); for (let i = 0; i < 520; i++) { const x = r() * w, b = 1 + r() * 5; g.strokeStyle = ['rgba(30,18,10,0.6)', 'rgba(112,78,46,0.5)', 'rgba(140,100,60,0.35)', 'rgba(58,40,24,0.6)'][i % 4]; g.lineWidth = b; g.beginPath(); g.moveTo(x, 0); let y = 0, q = x; while (y < h) { y += 24; q += Math.sin(y * 0.02 + i) * 2.5 + (r() - 0.5) * 3; g.lineTo(q, y); } g.stroke(); }
    for (let i = 0; i < 9; i++) { const x = r() * w, y = 60 + r() * (h - 120); for (let j = 6; j > 0; j--) { g.strokeStyle = j % 2 ? 'rgba(26,15,8,0.8)' : 'rgba(120,84,50,0.6)'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y, j * 4, j * 8, 0, 0, 7); g.stroke(); } } });
  go.wrapS = go.wrapT = THREE.RepeatWrapping; go.repeat.set(2, 1);
  const pts = [[3.1, -0.05], [2.95, 0.7], [2.8, 1.8], [2.6, 3.0], [2.0, 4.2], [0.9, 5.2], [0.05, 5.5]].map(q => new THREE.Vector2(q[0], q[1])); const geo = new THREE.LatheGeometry(pts, 72), P = geo.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), a = Math.atan2(z, x); const n = 1 - 0.05 * Math.abs(Math.sin(a * 9 + y * 0.5)) - 0.05 * nhieu(x * 1.2, y * 0.7, z * 1.2); P.setXYZ(i, x * n, y, z * n); } geo.computeVertexNormals();
  const vach = new THREE.Mesh(geo, toon(0xffffff, go, { side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: go, emissiveIntensity: 0.1 })); vach.receiveShadow = true; s.add(vach);
  const san = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#3e2b1b'; g.fillRect(0, 0, w, h); for (let j = 60; j > 0; j--) { g.strokeStyle = j % 2 ? 'rgba(24,15,9,0.7)' : 'rgba(104,74,46,0.55)'; g.lineWidth = 3; g.beginPath(); for (let a = 0; a <= 64; a++) { const q = a / 64 * 6.283, R = j * 4.2 * (1 + 0.05 * Math.sin(q * 3 + j * 0.2) + 0.03 * Math.sin(q * 7)); g.lineTo(w / 2 + Math.cos(q) * R, h / 2 + Math.sin(q) * R); } g.stroke(); } const r = rnd(8); for (let i = 0; i < 260; i++) { g.fillStyle = ['rgba(120,90,40,0.55)', 'rgba(70,84,38,0.55)', 'rgba(30,20,12,0.6)'][i % 3]; g.save(); g.translate(r() * w, r() * h); g.rotate(r() * 6); g.fillRect(0, 0, 5 + r() * 8, 3 + r() * 3); g.restore(); } });
  mesh(new THREE.CircleGeometry(3.2, 48), toon(0xffffff, san, { emissive: 0xffffff, emissiveMap: san, emissiveIntensity: 0.08 }), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false, outline: false });
  // cửa hốc: bầu dục trăng xanh + viền vỏ cây + chùm sáng đổ vào
  const cua = new THREE.Group(); cua.position.set(2.5, 1.75, o.cua_z ?? -0.5); cua.lookAt(0, 1.5, o.cua_z ?? -0.5); s.add(cua);
  const troi = canvasTex(256, 384, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#16264e'); gr.addColorStop(0.55, '#4a78b0'); gr.addColorStop(1, '#8fb8d8'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(4); for (let i = 0; i < 12; i++) { g.fillStyle = `rgba(12,20,38,${0.45 + r() * 0.4})`; const x = r() * w, b = 6 + r() * 18; g.fillRect(x, 0, b, h); } });
  const lo = new THREE.Mesh(new THREE.CircleGeometry(0.62, 40), new THREE.MeshBasicMaterial({ map: troi, fog: false })); lo.scale.set(0.8, 1.25, 1); cua.add(lo);
  for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283; const c = new THREE.Mesh(new THREE.DodecahedronGeometry(0.13 + hash(i, 3) * 0.07, 0), toon(i % 3 ? 0x3a281a : 0x5a4028)); c.position.set(Math.cos(a) * 0.55, Math.sin(a) * 0.84, 0.02); c.scale.set(0.8, 1.5, 0.7); c.rotation.z = a; cua.add(c); }
  const cot = canvasTex(64, 256, (g, w, h) => { const im = g.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const u = Math.sin(x / (w - 1) * Math.PI), v = 1 - y / h; im.data.set([150, 195, 255, 255 * u * u * v], (y * w + x) * 4); } g.putImageData(im, 0, 0); });
  for (let i = 0; i < 3; i++) { const c = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 3.4), new THREE.MeshBasicMaterial({ map: cot, transparent: true, opacity: 0.16, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); c.position.set(1.3, 1.05, (o.cua_z ?? -0.5) + (i - 1) * 0.25); c.rotation.set(0, 0, -1.05); c.rotateY(i * 1.05); s.add(c); }
  const trang = new THREE.PointLight(0x8fb8ff, 5, 7, 1.1); trang.position.set(1.9, 2.1, o.cua_z ?? -0.5); s.add(trang); const am = new THREE.PointLight(0xffb070, 1.5, 6, 1.2); am.position.set(-1.9, 1.6, 1.2); s.add(am); // trăng viền sau, nấm cam hắt mặt trước
  const NAM = []; for (let i = 0; i < 26; i++) { const c = i % 2 ? 0 : 1, a = (c ? 0.55 : 2.5) + (i % 3) * 2.0 + hash(i, 11) * 0.35, y = 0.25 + hash(i, 12) * 2.2, R = 2.62 - y * 0.06; const mau = c ? 0x59e0c0 : 0xffa050; const g = new THREE.Group(); g.position.set(Math.cos(a) * R, y, Math.sin(a) * R); g.lookAt(0, y + 0.3, 0); s.add(g); const co = 0.05 + hash(i, 13) * 0.09; const mu = new THREE.Mesh(new THREE.SphereGeometry(co, 14, 7, 0, 6.283, 0, 1.6), new THREE.MeshBasicMaterial({ color: mau })); mu.scale.y = 0.55; g.add(mu); NAM.push([g.position.clone().multiply(V(0.96, 1, 0.96)), co, c ? [0.3, 0.9, 0.75] : [1, 0.6, 0.28]]); }
  const re = toon(0x35241a); for (let i = 0; i < 26; i++) { const a = hash(i, 21) * 6.283, R = 1.5 + hash(i, 22) * 1.0, L = 0.5 + hash(i, 23) * 1.5; const c = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.022, L, 5), re); c.position.set(Math.cos(a) * R, 4.0 - R * 0.35 - L / 2, Math.sin(a) * R); c.rotation.set((hash(i, 24) - 0.5) * 0.3, 0, (hash(i, 25) - 0.5) * 0.3); s.add(c); }
  k.capNhat.push(t => { NAM.forEach((n, i) => k.FX.emit(n[0], n[1] * 3.4, n[2], 0.2 + 0.07 * Math.sin(t * 1.3 + i))); for (let i = 0; i < 46; i++) { const ph = (t * 0.05 + hash(i, 31)) % 1; k.FX.emit(V((hash(i, 32) - 0.5) * 4 + Math.sin(t * 0.4 + i) * 0.15, 0.1 + ph * 2.8, (hash(i, 33) - 0.5) * 4), 0.014, i % 3 ? [1, 0.8, 0.5] : [0.6, 0.85, 1], 0.55 * Math.sin(ph * Math.PI)); } });
  return {};
};

// ---------- B66/B67 (ch.86–87): PHẾ TÍCH thành chết — nhà sập xám quấn dây leo, đất nứt đen như sẹo, khối kim loại khổng lồ tàn khuyết; tháp gãy: trụ đá tròn gãy ngang (0,·,−22),
//   hai tượng cầm cự kiếm ở x ±7 (z −16), chóp tháp dài ~26 m đè lên hai tượng, thạch châu Ø6 m ở đầu chóp (−9,6,−14); o.cot [[t0,t1],...]: cột sáng trắng rọi từ thạch châu xuống o.cot_vi [x,z];
//   o.han (0..1): hàn khí xanh lam nhạt bốc khắp phế tích (đêm); chừa khoảng trống quanh (0,·,0) cho nhân vật ----------
BOICANH['phe-tich'] = (k, o) => {
  const s = k.scene; const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#6e6a62'; g.fillRect(0, 0, w, h); const r = rnd(13); for (let i = 0; i < 1600; i++) { g.fillStyle = `rgba(${[[90, 86, 78], [120, 116, 106], [60, 58, 52], [70, 90, 50]][i % 4]},${0.25 + r() * 0.35})`; g.fillRect(r() * w, r() * h, 2 + r() * 8, 2 + r() * 5); } g.strokeStyle = 'rgba(34,31,28,0.5)'; for (let i = 0; i < 16; i++) { let x = r() * w, y = r() * h, hg = r() * 6.28; for (let j = 0; j < 7; j++) { g.lineWidth = 2.2 * (1 - j / 8); g.beginPath(); g.moveTo(x, y); hg += (r() - 0.5) * 1.5; x += Math.cos(hg) * 24; y += Math.sin(hg) * 24; g.lineTo(x, y); g.stroke(); } } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(16, 16); mesh(new THREE.PlaneGeometry(200, 200), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const da = daMat('#7a766c', 0.35, 4), da2 = daMat('#5e5a52', 0.3, 3), sat = toon(0x4a4e56), la = toon(0x3e6a2c, null, { side: THREE.DoubleSide });
  const CO = new THREE.ConeGeometry(0.03, 0.42, 4);
  { const n = 260, vun = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), da2, n), M = new THREE.Object3D(); // đá vụn rải rác
    for (let i = 0; i < n; i++) { const a = hash(i, 61) * 6.283, R = 3.6 + Math.pow(hash(i, 62), 1.4) * 42, c = 0.05 + Math.pow(hash(i, 63), 3) * 0.3; M.position.set(Math.cos(a) * R, c * 0.35, Math.sin(a) * R); M.rotation.set(hash(i, 64) * 3, hash(i, 65) * 3, 0); M.scale.set(c * (1 + hash(i, 66)), c * 0.8, c); M.updateMatrix(); vun.setMatrixAt(i, M.matrix); } vun.castShadow = vun.receiveShadow = true; vun.frustumCulled = false; s.add(vun); }
  for (let i = 0; i < 70; i++) { const x = (hash(i, 1) - 0.5) * 120, z = (hash(i, 2) - 0.5) * 120; if (Math.hypot(x, z) < 7 || (Math.abs(x) < 14 && z < -8 && z > -30)) continue; const w = 3 + hash(i, 3) * 5, h = 0.8 + hash(i, 4) * 3.2;
    if (i % 5 < 3) KT.nhaDo(s, { vi: [x, 0, z], huong: hash(i, 7) * 180, w: w + 1.5, d: 3 + hash(i, 5) * 2.5, h: 2.2 + h * 0.6, seed: i + 1, reu: 0.5 + hash(i, 9) * 0.4, xa: Math.hypot(x, z) > 38 }); // nhà sập có cột gãy/ tường răng cưa/ mái đổ (trước: khối hộp trơn)
    else box(s, w, h, 2.5 + hash(i, 5) * 3, i % 2 ? da : da2, [x, h / 2, z], { rot: [(hash(i, 6) - 0.5) * 0.3, hash(i, 7) * 3, (hash(i, 8) - 0.5) * 0.3], outline: 0.006 });
    for (let q = 0; q < 9; q++) { const g = 6.283 * hash(i, q + 9), rr = 0.5 * Math.max(w, 3) + 0.2; const c = new THREE.Mesh(CO, la); c.position.set(x + Math.cos(g) * rr, 0.16, z + Math.sin(g) * rr); c.rotation.set((hash(i, q) - 0.5) * 0.7, q, (hash(i, q + 3) - 0.5) * 0.7); c.scale.setScalar(0.7 + hash(i, q + 4) * 0.9); s.add(c); } }
  for (let i = 0; i < 6; i++) { const x = (hash(i, 31) - 0.5) * 70, z = -10 - hash(i, 32) * 40; if (Math.abs(x) < 14) continue; const m = new THREE.Mesh(new THREE.DodecahedronGeometry(3 + hash(i, 33) * 3, 0), sat); m.position.set(x, 2, z); m.scale.set(1, 1.6, 0.7); m.rotation.set(hash(i, 34), hash(i, 35), 0.4); m.castShadow = true; s.add(m); }
  // chân trời thành chết: tường thành đổ, tháp gãy ngọn, điện sập mái ở xa (trước: núi trống)
  for (let i = 0; i < 7; i++) { const a0 = i / 7 * 6.283 + 0.3, a1 = a0 + 0.55, R = 78 + hash(i, 41) * 10; KT.tuongThanhDo(s, [Math.cos(a0) * R, Math.sin(a0) * R], [Math.cos(a1) * R, Math.sin(a1) * R], { cao: 6 + hash(i, 42) * 5, seed: i + 3, xa: true }); }
  for (const [a, R, t] of [[0.9, 62, 6], [2.6, 70, 4], [4.1, 58, 5], [5.3, 66, 3]]) KT.thap(s, { vi: [Math.cos(a) * R, 0, Math.sin(a) * R], r: 2.8, tang: t, ngoi: 'den', xa: true, mau: 0x6a645a, gay: true }).rotation.set(0.06 * Math.cos(a * 3), 0, 0.07 * Math.sin(a * 5)); // tháp gãy ngọn
  for (const [a, R] of [[1.7, 52], [3.4, 55], [4.8, 48], [0.2, 58]]) KT.nhaDo(s, { vi: [Math.cos(a) * R, 0, Math.sin(a) * R], huong: a * 57 + 90, w: 16, d: 10, h: 6, seed: Math.round(a * 10), mai: 0.9, xa: true });
  // trụ đá gãy + hai tượng + chóp tháp đổ + thạch châu
  const tru = new THREE.Mesh(new THREE.CylinderGeometry(5, 6, 18, 20), da); tru.position.set(0, 9, -26); s.add(tru); const gay = new THREE.Mesh(new THREE.ConeGeometry(5, 3, 20, 1, true), da2); gay.position.set(0, 19.2, -26); gay.rotation.x = Math.PI; s.add(gay);
  for (const sx of [-1, 1]) { const g = new THREE.Group(); g.position.set(sx * 7, 0, -16); s.add(g); box(g, 2.4, 1.2, 2.4, da2, [0, 0.6, 0], { outline: 0.006 }); const than = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.4, 7, 10), da); than.position.y = 4.7; g.add(than); const dau = new THREE.Mesh(new THREE.SphereGeometry(0.9, 12, 10), da); dau.position.y = 8.8; g.add(dau);
    box(g, 0.5, 11, 0.2, sat, [sx * -1.3, 5.6, 0.9], { rot: [0, 0, sx * 0.1], outline: 0.006 }); box(g, 1.8, 0.3, 0.4, sat, [sx * -1.3, 2.2, 0.9], { outline: 0.004 }); }
  const chop = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 3.2, 26, 14), da); chop.position.set(0, 9.6, -16); chop.rotation.z = Math.PI / 2; chop.rotation.y = 0.35; s.add(chop);
  const CHAU = V(-11.5, 9.6, -11.8); const chau = new THREE.Mesh(new THREE.SphereGeometry(3, 20, 16), daMat('#9a968c', 0.2, 2)); chau.position.copy(CHAU); s.add(chau);
  const cv = o.cot_vi ? V(o.cot_vi[0], 0, o.cot_vi[1]) : V(-6, 0, -4);
  // cột sáng chữa thương: hai ống sáng lồng nhau rọi chéo từ thạch châu xuống đất + quầng dưới chân + bụi vàng bay lên
  const van = canvasTex(64, 256, (g, w, h) => { const G = g.createLinearGradient(0, 0, 0, h); G.addColorStop(0, 'rgba(255,255,255,1)'); G.addColorStop(0.75, 'rgba(255,255,255,0.75)'); G.addColorStop(1, 'rgba(255,255,255,0.15)'); g.fillStyle = G; g.fillRect(0, 0, w, h); });
  const quang = canvasTex(128, 128, (g, w, h) => { const G = g.createRadialGradient(64, 64, 4, 64, 64, 62); G.addColorStop(0, 'rgba(255,255,255,1)'); G.addColorStop(0.5, 'rgba(255,255,255,0.45)'); G.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = G; g.fillRect(0, 0, w, h); });
  const mSang = (m, c) => new THREE.MeshBasicMaterial({ map: m, color: c, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  const cotG = new THREE.Group(); cotG.visible = false; s.add(cotG); const ong = [];
  if (o.cot) { const DAU = CHAU.clone().add(cv.clone().sub(CHAU).normalize().multiplyScalar(2.8)), L = DAU.distanceTo(cv); [[1.15, 1.9, 0.2, 0xfff0c8], [0.75, 1.3, 0.24, 0xfff6de], [0.35, 0.7, 0.3, 0xffffff]].forEach(([a, b, m, c]) => { const q = new THREE.Mesh(new THREE.CylinderGeometry(a, b, L, 28, 1, true), mSang(van, c)); q.position.copy(DAU).lerp(cv, 0.5); q.quaternion.setFromUnitVectors(V(0, 1, 0), DAU.clone().sub(cv).normalize()); cotG.add(q); ong.push([q, m]); });
    const d = new THREE.Mesh(new THREE.PlaneGeometry(6.4, 6.4), mSang(quang, 0xffeec0)); d.rotation.x = -Math.PI / 2; d.position.set(cv.x, 0.04, cv.z); cotG.add(d); ong.push([d, 0.75]); }
  const den = o.cot ? new THREE.PointLight(0xfff0cc, 0, 9, 1.6) : null; if (den) { den.position.set(cv.x, 1.6, cv.z); s.add(den); }
  // hàn khí ban đêm: các lớp sương là là mặt đất trôi chậm (không bị cắt đáy như hạt tròn)
  const han = o.han ?? 0, lop = [];
  if (han > 0) { const sg = canvasTex(512, 512, (g, w, h) => { const r = rnd(29); for (let i = 0; i < 150; i++) { const x = r() * w, y = r() * h, R = 30 + r() * 70, al = 0.05 + r() * 0.1; for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { const G = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, R); G.addColorStop(0, `rgba(255,255,255,${al})`); G.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = G; g.fillRect(x + dx - R, y + dy - R, R * 2, R * 2); } } });
    for (let i = 0; i < 6; i++) { const m = sg.clone(); m.needsUpdate = true; m.wrapS = m.wrapT = THREE.RepeatWrapping; m.repeat.set(7 - i * 0.5, 7 - i * 0.5); m.offset.set(hash(i, 71), hash(i, 72)); const q = new THREE.Mesh(new THREE.PlaneGeometry(130, 130), new THREE.MeshBasicMaterial({ map: m, color: 0x9cc4ec, transparent: true, opacity: Math.min(0.5, 0.34 * han) * (1 - i * 0.12), depthWrite: false })); q.rotation.x = -Math.PI / 2; q.position.set(0, 0.05 + i * 0.06 * Math.min(1.3, 0.5 + han * 0.5), -6); q.renderOrder = 2 + i; s.add(q); lop.push([m, i]); } }
  k.capNhat.push(t => { let sang = 0; for (const [a, b] of (o.cot || [])) if (t >= a && t <= b) sang = Math.max(sang, Math.min(1, (t - a) / 0.5, (b - t) / 0.5));
    cotG.visible = sang > 0; for (const [q, m] of ong) q.material.opacity = m * sang * (0.92 + 0.08 * Math.sin(t * 5)); if (den) den.intensity = 9 * sang;
    if (sang > 0) { k.FX.emit(CHAU, 4 * sang, [1, 0.96, 0.82], 0.35); for (let i = 0; i < 34; i++) { const a = i * 2.4 + t * 0.5, u = (t * 0.28 + hash(i, 5)) % 1; k.FX.emit(V(cv.x + Math.cos(a) * 1.5 * hash(i, 6), 0.1 + u * 3.6, cv.z + Math.sin(a) * 1.5 * hash(i, 6)), 0.07, [1, 0.92, 0.6], 0.9 * sang * Math.sin(u * 3.14)); } }
    for (const [m, i] of lop) { m.offset.x = hash(i, 71) + t * 0.006 * (i % 2 ? 1 : -1); m.offset.y = hash(i, 72) + t * 0.004; }
    if (han > 0) for (let i = 0; i < 26; i++) { const a = hash(i, 51) * 6.283, R = 16 + hash(i, 52) * 26; k.DUST.emit(V(Math.cos(a) * R + Math.sin(t * 0.2 + i) * 1.5, 2.6 + hash(i, 53) * 1.5, Math.sin(a) * R - 4), 4 + hash(i, 54) * 2, [0.55, 0.7, 0.9], 0.07 * Math.min(1.2, han)); } });
  // o.quan_tai {vi [x,z], mo: t nắp hé một góc, tay: t bàn tay khô thò ra, nam: t nắm lại} — nơi sâu nhất phế tích (ch.90); trả về qt_tay = điểm lòng bàn tay lúc nắm
  if (o.quan_tai) { const Q = o.quan_tai, qv = Q.vi || [0, 0], go = toon(0x5c3f2c), go2 = toon(0x74523a), kho = toon(0x9c88ac); go.emissive?.setHex(0x1e1712); go2.emissive?.setHex(0x2a2019);
    const g = new THREE.Group(); g.position.set(qv[0], 0, qv[1]); s.add(g); box(g, 0.9, 0.2, 2.3, go2, [0, 0.1, 0], { outline: 0.005 }); box(g, 0.8, 0.55, 2.2, go, [0, 0.45, 0], { outline: 0.005 });
    const bl = new THREE.Group(); bl.position.set(-0.42, 0.73, -1.12); g.add(bl); box(bl, 0.88, 0.1, 2.28, go2, [0.42, 0.05, 1.12], { outline: 0.005 });
    const tay = new THREE.Group(); g.add(tay); tay.visible = false; const cang = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.036, 0.4, 7), kho); cang.position.set(0, -0.2, 0); tay.add(cang);
    const ban = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.1, 0.03), kho); ban.position.set(0, 0.03, 0); tay.add(ban); const ngon = [];
    for (let i = 0; i < 5; i++) { const pv = new THREE.Group(); pv.position.set(i < 4 ? -0.03 + i * 0.02 : 0.045, i < 4 ? 0.08 : 0.02, 0); tay.add(pv); const L = i < 4 ? 0.075 + (i === 1 || i === 2 ? 0.012 : 0) : 0.05; const f = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.009, L, 5), kho); f.position.y = L / 2; pv.add(f); if (i === 4) pv.rotation.z = -0.7; ngon.push(pv); }
    const GOC = V(0.3, 0.66, 0.5); k.capNhat.push(t => { const m = Q.mo != null ? clamp((t - Q.mo) / 1.6, 0, 1) : 0; bl.rotation.z = m * 0.16; bl.rotation.x = -m * 0.06;
      if (Q.tay == null || t < Q.tay) { tay.visible = false; return; } tay.visible = true; const e = clamp((t - Q.tay) / 2.2, 0, 1); const ee = e * e * (3 - 2 * e); tay.position.set(GOC.x + 0.33 * ee, GOC.y + 0.3 * ee, GOC.z + 0.05 * ee); tay.rotation.set(0, 0, -0.9); // luồn qua khe hở cạnh phải, không xuyên nắp
      const n = Q.nam != null ? clamp((t - Q.nam) / 0.35, 0, 1) : 0; ngon.forEach((f, i) => { f.rotation.x = (i < 4 ? 0.35 + n * 1.5 : 0.2 + n * 0.9) + Math.sin(t * 1.3 + i) * 0.04 * (1 - n); });
      const P = ban.getWorldPosition(V(0, 0, 0)); for (let i = 0; i < 5; i++) { const tip = ngon[i].children[0].getWorldPosition(V(0, 0, 0)); k.FX.emit(tip, 0.05 + 0.015 * Math.sin(t * 7 + i), [0.6, 0.25, 0.85], 0.8); } k.FX.emit(P, 0.22, [0.45, 0.15, 0.65], 0.45); });
  }
  // o.tuong: [[x, z, độ xoay, t mất?]] — vách đá đổ nát (vẽ sơ đồ / bị đấm vỡ)
  for (const [x, z, r, den] of (o.tuong || [])) { const w = box(s, 0.35, 2.2, 2.4, da, [x, 1.1, z], { rot: [0, (r || 0) * Math.PI / 180, 0.03], outline: 0.006 }); if (den != null) k.capNhat.push(t => { w.visible = t < den; }); }
  nuiXa(k); return { chau: [CHAU.x, CHAU.y, CHAU.z] };
};

// ===== chương 91 =====
// B69 hố tổ ong (gần trung tâm phế tích): quần thể kiến trúc đổ nát quanh một hố tròn khổng lồ (o.r, sâu o.sau), đáy đầy hang như tổ ong; không nước.
//   Nhân vật dưới đáy: dùng cao = -o.sau. o.khi [[t0, t1, mạnh]]: từng sợi hàn khí chàm bốc từ hang; o.han: sương lạnh (như phe-tich); mép hố ở bán kính o.r quanh (0,0).
BOICANH['ho-to-ong'] = (k, o) => {
  const s = k.scene, R = o.r ?? 22, D = o.sau ?? 6;
  const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#66625a'; g.fillRect(0, 0, w, h); const r = rnd(21); for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${[[88, 84, 76], [70, 68, 62], [110, 104, 94]][i % 3].join(',')},${0.25 + r() * 0.4})`; g.fillRect(r() * w, r() * h, 2 + r() * 14, 2 + r() * 10); } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(20, 20);
  const vanh = new THREE.Mesh(new THREE.RingGeometry(R, 220, 64, 1), toon(0xffffff, dat)); vanh.rotation.x = -Math.PI / 2; vanh.receiveShadow = true; s.add(vanh);
  const da = daMat('#77736a', 0.35, 4), da2 = daMat('#5c5850', 0.3, 3);
  const vach = new THREE.Mesh(new THREE.CylinderGeometry(R, R * 0.93, D, 72, 4, true), daMat('#5a564e', 0.45, 5)); vach.material.side = THREE.BackSide; if (vach.material.map) { vach.material.map = vach.material.map.clone(); vach.material.map.wrapS = vach.material.map.wrapT = THREE.RepeatWrapping; vach.material.map.repeat.set(26, 1.2); vach.material.map.needsUpdate = true; } vach.position.y = -D / 2; s.add(vach);
  // vách hố có gờ đá, tảng lồi so le + đá rơi dưới chân vách → không còn mặt phẳng lì
  { const go = new THREE.DodecahedronGeometry(1, 0), N = 260, I = new THREE.InstancedMesh(go, daMat('#665f54', 0.4, 1.2), N), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), c = new THREE.Color(); I.castShadow = I.receiveShadow = true;
    for (let i = 0; i < N; i++) { const a = hash(i, 81) * 6.283, chan = i % 4 === 0, y = chan ? -D + 0.05 : -D * hash(i, 82), rr = R * (0.93 + 0.07 * (1 + y / D)) + (chan ? -0.5 - hash(i, 83) * 1.6 : 0.15), co = chan ? 0.18 + hash(i, 84) * 0.5 : 0.5 + hash(i, 84) * 1.1; Q.setFromEuler(new THREE.Euler(hash(i, 85) * 6, -a, hash(i, 86) * 6)); M.compose(V(Math.cos(a) * rr, y, Math.sin(a) * rr), chan ? Q : Q.setFromEuler(new THREE.Euler(0, -a, (hash(i, 86) - 0.5) * 0.3)), chan ? V(co, co * 0.7, co) : V(0.35 + hash(i, 87) * 0.5, co * 0.5, co * 1.7)); I.setMatrixAt(i, M); const g = 0.72 + hash(i, 88) * 0.4; I.setColorAt(i, c.setRGB(g, g * 0.98, g * 0.94)); } s.add(I); }
  // đáy: hang tổ ong — miệng lục giác có gờ đất nổi + lòng hang tối sâu dần; chừa chỗ trống o.cho [[x, z, r]] cho người đứng/ ngồi
  const RD = R * 0.93, CHO = o.cho || [[-14, 0, 1.0]], LO = []; { const r = rnd(5), a = 22 / 512 * RD; for (let j = -60; j <= 60; j++) for (let i = -60; i <= 60; i++) { const x = (i + (j & 1) * 0.5) * a * 1.732 + (r() - 0.5) * a * 0.35, z = j * a * 1.5 + (r() - 0.5) * a * 0.35, rr = a * (0.42 + r() * 0.24), bo = r() < 0.1; if (bo || Math.hypot(x, z) > RD - 1.4 || CHO.some(c => Math.hypot(x - c[0], z - c[1]) < c[2] + rr)) continue; LO.push([x, z, rr, r()]); } }
  const to = canvasTex(1024, 1024, (g, w, h) => { g.fillStyle = '#544f47'; g.fillRect(0, 0, w, h); const r = rnd(6); for (let i = 0; i < 5200; i++) { g.fillStyle = `rgba(${[[36, 33, 30], [104, 98, 86], [72, 76, 60], [60, 54, 48]][i % 4]},${0.12 + r() * 0.3})`; g.beginPath(); g.ellipse(r() * w, r() * h, 1 + r() * 7, 1 + r() * 4, r() * 6, 0, 7); g.fill(); } });
  to.wrapS = to.wrapT = THREE.RepeatWrapping; to.repeat.set(5, 5);
  const day = new THREE.Mesh(new THREE.CircleGeometry(RD, 64), toon(0xffffff, to)); day.rotation.x = -Math.PI / 2; day.position.y = -D + 0.01; day.receiveShadow = true; s.add(day);
  { const gP = new THREE.LatheGeometry([[1.42, 0], [1.2, 0.12], [1.06, 0.2], [0.93, 0.17], [0.86, 0.02]].map(q => new THREE.Vector2(q[0], q[1])), 6), gH = new THREE.CircleGeometry(0.93, 6, Math.PI / 2); gH.rotateX(-Math.PI / 2); { const n = gH.attributes.position.count, C = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const v = i === 0 ? 0.001 : 0.022; C.set([v, v * 0.95, v * 0.9], i * 3); } gH.setAttribute('color', new THREE.BufferAttribute(C, 3)); }
    const gm = toon(0x6a6358); gm.flatShading = true; const A = new THREE.InstancedMesh(gP, gm, LO.length), B = new THREE.InstancedMesh(gH, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false }), LO.length), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), c = new THREE.Color(); A.castShadow = A.receiveShadow = true;
    LO.forEach(([x, z, rr, q], i) => { Q.setFromAxisAngle(V(0, 1, 0), (q - 0.5) * 0.5); M.compose(V(x, -D + 0.01, z), Q, V(rr, rr * (0.7 + q * 0.6), rr)); A.setMatrixAt(i, M); M.compose(V(x, -D + 0.03, z), Q, V(rr, rr, rr)); B.setMatrixAt(i, M); const g = 0.78 + ((q * 7) % 1) * 0.4; A.setColorAt(i, c.setRGB(g, g, g * 0.97)); }); s.add(A, B); }
  // quần thể kiến trúc sập quanh hố
  for (let i = 0; i < 46; i++) { const a = hash(i, 61) * 6.283, d = R + 4 + hash(i, 62) * 45; const x = Math.cos(a) * d, z = Math.sin(a) * d; const w = 3 + hash(i, 63) * 7, h = 1 + hash(i, 64) * (i % 5 === 0 ? 12 : 5);
    if (i % 3 < 2) KT.nhaDo(s, { vi: [x, 0, z], huong: -a * 57.3, w: w + 3, d: 3 + hash(i, 65) * 4, h: 2.5 + h * 0.5, seed: i + 80, mai: i % 5 === 0 ? 0.9 : 0.5, xa: d > R + 25 }); else box(s, w, h, 2 + hash(i, 65) * 4, i % 2 ? da : da2, [x, h / 2 - 0.2, z], { rot: [(hash(i, 66) - 0.5) * 0.25, -a, (hash(i, 67) - 0.5) * 0.25], outline: 0.006 }); } // quần thể đồ sộ đã sập quanh miệng hố
  for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283 + 0.2, d = R + 2.5; const c = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.6, 3 + hash(i, 68) * 5, 10), da2); c.position.set(Math.cos(a) * d, 1.5, Math.sin(a) * d); c.rotation.z = (hash(i, 69) - 0.5) * 0.4; s.add(c); }
  const HANG = []; for (let i = 0; i < 40; i++) { const q = LO[Math.floor(hash(i, 71) * LO.length)]; HANG.push(V(q[0], -D + 0.05, q[1])); } // hàn khí bốc đúng từ miệng hang
  k.capNhat.push(t => { let m = 0; for (const [a, b, mm] of (o.khi || [])) if (t >= a && t <= b) m = Math.max(m, (mm ?? 1) * Math.min(1, (t - a) / 0.8, (b - t) / 0.8));
    if (m > 0) HANG.forEach((P, i) => { for (let j = 0; j < 4; j++) { const ph = (t * 0.35 + hash(i * 7 + j, 73)) % 1; k.DUST.emit(P.clone().add(V(Math.sin(ph * 6 + i) * 0.3, ph * D * 0.9, Math.cos(ph * 5 + i) * 0.3)), 0.35 + ph * 0.9, [0.3, 0.4, 0.75], 0.35 * m * Math.sin(Math.PI * ph)); } });
    const han = o.han ?? 0; if (han > 0) for (let i = 0; i < 80; i++) { const x = (hash(i, 74) - 0.5) * 60 + Math.sin(t * 0.2 + i) * 1.5, z = (hash(i, 75) - 0.5) * 60; k.DUST.emit(V(x, (Math.hypot(x, z) < R ? -D : 0) + 0.4 + hash(i, 76) * 1.5, z), 1.6, [0.55, 0.62, 0.78], 0.12 * han); } });
  nuiXa(k); return { ho: [R, D] };
};

// ===== chương 92 =====
// B70 trung tâm phế tích: quảng trường đá vỡ, pho tượng trăm trượng (nam tử tóc dài cầm trường thương, cự long quấn thân) ở (0,·,−12), mặt quay về −x.
//   o.len [t0, t1]: tượng trồi từ dưới đất lên nửa chừng (đất rung, bụi tuôn) — không có thì tượng đã trồi sẵn; o.mat t: mắt tượng sáng dần; o.cot8 t: tám cột sáng từ tám phía hội tụ lên tượng;
//   o.vong_do [t0, t1]: vòng sáng đỏ bọc đầu rồng; o.quan_troi t: sương đen ngưng thành quan tài khổng lồ hạ xuống từ trên-phải; o.toi t: trời tối sầm.
//   Trả về dau_rong [x,y,z] (đỉnh đầu rồng — VL ngồi: vi [x,z], cao = y).
BOICANH['trung-tam'] = (k, o) => {
  const s = k.scene; const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#6a665e'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(40,38,34,0.7)'; g.lineWidth = 3; for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, h); g.stroke(); g.beginPath(); g.moveTo(0, i * 64); g.lineTo(w, i * 64); g.stroke(); } const r = rnd(9); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${[[90, 86, 78], [60, 58, 52]][i % 2].join(',')},${0.2 + r() * 0.4})`; g.fillRect(r() * w, r() * h, 2 + r() * 10, 2 + r() * 8); } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(30, 30); mesh(new THREE.PlaneGeometry(240, 240), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const da = daMat('#7c776c', 0.35, 4), da2 = daMat('#5e5a52', 0.3, 3), tuong = daMat('#8c877a', 0.3, 3), rong = daMat('#6f6a5e', 0.4, 4);
  for (let i = 0; i < 40; i++) { const a = hash(i, 81) * 6.283, d = 26 + hash(i, 82) * 50; const w = 3 + hash(i, 83) * 7, h = 1 + hash(i, 84) * (i % 4 === 0 ? 14 : 5); if (i % 4 === 0) KT.nhaDo(s, { vi: [Math.cos(a) * d, 0, Math.sin(a) * d - 12], huong: -a * 57.3, w: 14 + w, d: 9, h: 5 + h * 0.3, seed: i + 50, mai: 0.9, xa: d > 45 }); else if (i % 4 < 3) KT.nhaDo(s, { vi: [Math.cos(a) * d, 0, Math.sin(a) * d - 12], huong: -a * 57.3, w: w + 2, d: 3 + hash(i, 85) * 3, h: 2.5 + h * 0.4, seed: i + 50, xa: d > 45 }); else box(s, w, h, 2 + hash(i, 85) * 4, i % 2 ? da : da2, [Math.cos(a) * d, h / 2 - 0.2, Math.sin(a) * d - 12], { rot: [(hash(i, 86) - 0.5) * 0.2, -a, (hash(i, 87) - 0.5) * 0.2], outline: 0.006 }); } // quảng trường trung tâm: điện lớn sập + nhà đổ (trước: khối hộp)
  for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + 0.5, R = 95 + hash(i, 97) * 15; KT.tuongThanhDo(s, [Math.cos(a) * R, Math.sin(a) * R - 12], [Math.cos(a + 0.7) * R, Math.sin(a + 0.7) * R - 12], { cao: 9 + hash(i, 98) * 6, seed: i + 20, xa: true }); KT.thap(s, { vi: [Math.cos(a + 0.35) * (R - 18), 0, Math.sin(a + 0.35) * (R - 18) - 12], r: 3.2, tang: 3 + (i % 3), ngoi: 'den', xa: true, mau: 0x6a645a, gay: true }); }
  // tượng (cao ~44 m, gốc ở y = 0 của nhóm); nhóm trồi tới y = −14. Người = nhân vật VRM hoá đá: nv tuong {da:true, gan:'tuong', co:24} (Mac)
  const T = new THREE.Group(); T.position.set(0, -14, -12); T.rotation.y = -Math.PI / 2; s.add(T); T.updateMatrixWorld(true); k.tuongDa = T; // mặt tượng hướng −x
  const matM = new THREE.MeshBasicMaterial({ color: 0xfff2c0, transparent: true, opacity: 0 });
  const dt = daMat('#6b665c', 0.3, 3); const thuong = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 50, 10), dt); thuong.position.set(10.2, 25, 6.2); T.add(thuong); const mui = new THREE.Mesh(new THREE.OctahedronGeometry(1, 0), daMat('#8d8a82', 0.2, 2)); mui.scale.set(1.0, 4.2, 0.35); mui.position.set(10.2, 53, 6.2); T.add(mui); for (let i = 0; i < 9; i++) { const q = new THREE.Mesh(new THREE.ConeGeometry(0.28, 3, 5), dt); q.position.set(10.2 + Math.cos(i * 0.7) * 0.6, 48.2, 6.2 + Math.sin(i * 0.7) * 0.6); q.rotation.set(Math.PI + Math.sin(i * 0.7) * 0.25, 0, Math.cos(i * 0.7) * 0.25); T.add(q); }
  const TH = new THREE.Group(); T.add(TH); for (const q of T.children.filter(q => q.isMesh)) { q.position.x -= 10.2; q.position.z -= 6.2; TH.add(q); } TH.position.set(10.2, 0, 6.2); k.capNhat.push(() => { if (!k.tayTuong) return; const h = T.worldToLocal(k.tayTuong()); TH.position.set(h.x, 0, h.z); }); // thương theo bàn tay tượng
  const P = []; for (let i = 0; i <= 80; i++) { const u = i / 80, a = u * 6.283 * 2.2 + 0.6, r = 11 - u * 2.6; P.push(V(Math.cos(a) * r, 1 + u * 27, Math.sin(a) * r)); }
  const dauR = rongDa(T, P);
  T.updateMatrixWorld(true); const DAU = dauR.localToWorld(V(0, 1.72, 0.7)); const yLen = T.position.y;
  // tám cột sáng
  const NGUON = []; for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + 0.2; NGUON.push(V(Math.cos(a) * 160, 12 + hash(i, 88) * 10, Math.sin(a) * 160 - 12)); } const DICH = V(0, o.dich_y ?? 33, -12);
  const quan = quanTai(16); quan.rotation.y = 0.5; quan.visible = false; s.add(quan); const CHUM = NGUON.map(A => chumSang(s, A, DICH, 0.55));
  k.capNhat.push(t => {
    if (o.len) { const u = clamp((t - o.len[0]) / (o.len[1] - o.len[0]), 0, 1); const e = u * u * (3 - 2 * u); T.position.y = lerp(-64, yLen, e); T.position.x = u > 0 && u < 1 ? Math.sin(t * 40) * 0.08 : 0;
      if (u > 0 && u < 1) for (let i = 0; i < 40; i++) { const a = hash(i, 89) * 6.283, r = 7 + hash(i, 90) * 3; k.DUST.emit(V(Math.cos(a) * r, 0.3 + hash(i, 91) * 3, Math.sin(a) * r - 12), 1.6 + hash(i, 92) * 2, [0.45, 0.42, 0.38], 0.5); } }
    const m = o.mat != null ? clamp((t - o.mat) / 1.5, 0, 1) : 0; matM.opacity = m; if (m > 0) { for (const sx of [-1, 1]) { const E = k.matTuong ? k.matTuong(sx) : T.localToWorld(V(sx * 0.9, 39, 2.6)); k.FX.emit(E, 1.5 * m, [1, 0.95, 0.75], 0.9 * m); k.FX.emit(E, 4 * m, [1, 0.88, 0.5], 0.35 * m); } }
    const c8 = o.cot8 != null ? clamp((t - o.cot8) / 1.2, 0, 1) : 0; CHUM.forEach((f, j) => f(c8 * (o.cot_sang ?? 1) * (0.9 + 0.1 * Math.sin(t * 5 + j)), c8)); if (c8 >= 1) k.FX.emit(DICH, 5, [1, 0.92, 0.7], 0.12 * (o.cot_sang ?? 1));
    if (o.vong_do && t >= o.vong_do[0] && t <= o.vong_do[1]) for (let i = 0; i < 60; i++) { const a = i / 60 * 6.283 + t * 0.5; k.FX.emit(DAU.clone().add(V(Math.cos(a) * 4.2, 0.6 + Math.sin(a * 3 + t) * 0.3, Math.sin(a) * 4.2)), 0.5, [1, 0.25, 0.2], 0.55); }
    if (o.quan_troi != null && t >= o.quan_troi) { const d = t - o.quan_troi, u = clamp((d - 1.2) / 2.5, 0, 1); quan.visible = d > 1.0; quan.position.set(lerp(34, 20, u), lerp(56, 34, u), lerp(-30, -22, u)); quan.scale.setScalar(clamp((d - 1.0) / 0.8, 0.01, 1)); quan.position.y += Math.sin(t * 0.8) * 0.15;
      for (let i = 0; i < 90; i++) { const ph = (t * 0.3 + hash(i, 93)) % 1; const a = hash(i, 94) * 6.283, r = (1 - Math.min(1, d / 1.4)) * 14 * ph + 4; k.DUST.emit(quan.position.clone().add(V(Math.cos(a) * r, (hash(i, 95) - 0.5) * 5, Math.sin(a) * r * 0.6)), 3 + ph * 3, [0.06, 0.05, 0.08], 0.55); } }
  });
  nuiXa(k); if (o.in_dau) console.warn('KIEM dauRong ' + [DAU.x, DAU.y, DAU.z].map(x => x.toFixed(2))); return { dau_rong: [DAU.x, DAU.y, DAU.z] };
};

// ===== chương 93–94 =====
// B70b trong pho tượng: hư không tối xanh tím, tinh thể trắng lơ lửng; giữa trên: thạch nhân đen ngồi xếp bằng ở (0, 2.2, −2) với dải sáng tím nối vách;
//   màn sáng (cảnh ngoài: trời đen, quan tài, thi khôi) ở phải sau (3.2, 1.8, −3.4) quay về camera.
//   o.man [t0, t1] màn sáng hiện; o.nut t vết nứt lan trên vách; o.rung [[t0, t1, mạnh]]; o.vo t: vỡ nát — vách tan, trời đen ập vào.
BOICANH['trong-tuong'] = (k, o) => {
  const s = k.scene; s.background = new THREE.Color(0x0a0814); s.fog = new THREE.FogExp2(0x1a1530, 0.028);
  // vách trong lòng tượng: đá ghép khối, mạch phù văn tím phát sáng; sàn đá khắc vòng tròn
  const veVach = (sang) => canvasTex(2048, 1024, (g, w, h) => { const r = rnd(41); if (!sang) { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2a2440'); gr.addColorStop(0.55, '#4a4168'); gr.addColorStop(1, '#3a3350'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 2600; i++) { const v = r(); g.fillStyle = `rgba(${v < 0.5 ? '24,20,38' : '108,98,140'},${0.08 + r() * 0.16})`; g.fillRect(r() * w, r() * h, 3 + r() * 26, 2 + r() * 12); }
      for (let y = 0, d = 0; y < h; y += 92, d++) { g.strokeStyle = 'rgba(14,11,24,0.85)'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); g.strokeStyle = 'rgba(150,140,190,0.22)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, y + 5); g.lineTo(w, y + 5); g.stroke(); for (let x = (d % 2) * 85; x < w; x += 170) { g.strokeStyle = 'rgba(14,11,24,0.8)'; g.lineWidth = 5; g.beginPath(); g.moveTo(x + r() * 12, y); g.lineTo(x + r() * 12, y + 92); g.stroke(); } } }
    else { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.lineCap = 'round'; for (const [mo, rong] of [[0.22, 12], [0.95, 3]]) { const q = rnd(53); g.strokeStyle = `rgba(150,90,255,${mo})`; g.lineWidth = rong; for (let i = 0; i < 16; i++) { const x = (i + 0.5) / 16 * w; g.beginPath(); g.moveTo(x, 0); let y = 0, xx = x; while (y < h) { const b = 40 + q() * 90; y += b; g.lineTo(xx, y); xx = x + (q() - 0.5) * 70; g.lineTo(xx, y + 24); y += 24; } g.stroke(); const cy = h * (0.45 + q() * 0.25), R = 20 + q() * 22; g.beginPath(); g.arc(x, cy, R, 0, 6.283); g.moveTo(x - R * 0.6, cy); g.lineTo(x + R * 0.6, cy); g.moveTo(x, cy - R * 0.6); g.lineTo(x, cy + R * 0.6); g.stroke(); } } } });
  const phuTex = veVach(true); const vach = new THREE.Mesh(new THREE.SphereGeometry(9, 56, 32, 0, Math.PI * 2, 0, Math.PI * 0.62), toon(0xffffff, veVach(false), { emissive: 0xffffff, emissiveMap: phuTex, emissiveIntensity: 0.5 })); vach.material.side = THREE.BackSide; vach.position.y = -1.5; s.add(vach);
  const sanTex = canvasTex(1024, 1024, (g, w, h) => { g.fillStyle = '#4c4564'; g.fillRect(0, 0, w, h); const r = rnd(42); for (let i = 0; i < 2400; i++) { g.fillStyle = `rgba(${i % 2 ? '28,24,42' : '112,104,142'},${0.06 + r() * 0.14})`; g.fillRect(r() * w, r() * h, 3 + r() * 18, 2 + r() * 12); } g.translate(w / 2, h / 2); for (const R of [70, 150, 165, 290, 410, 428]) { g.strokeStyle = 'rgba(16,12,28,0.85)'; g.lineWidth = 6; g.beginPath(); g.arc(0, 0, R, 0, 6.283); g.stroke(); g.strokeStyle = 'rgba(160,110,255,0.5)'; g.lineWidth = 2; g.stroke(); } for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; g.strokeStyle = 'rgba(16,12,28,0.7)'; g.lineWidth = 4; g.beginPath(); g.moveTo(Math.cos(a) * 165, Math.sin(a) * 165); g.lineTo(Math.cos(a) * 500, Math.sin(a) * 500); g.stroke(); } });
  const san = new THREE.Mesh(new THREE.CircleGeometry(8.6, 64), toon(0xffffff, sanTex)); san.rotation.x = -Math.PI / 2; san.receiveShadow = true; s.add(san);
  const nutTex = canvasTex(2048, 1024, (g, w, h) => { g.clearRect(0, 0, w, h); g.lineCap = 'round'; const r = rnd(43); const nhanh = (x, y, a, d, rong) => { const P = [[x, y]]; for (let i = 0; i < d; i++) { a += (r() - 0.5) * 1.1; x += Math.cos(a) * (18 + r() * 34); y += Math.sin(a) * (18 + r() * 34); P.push([x, y]); if (rong > 1.4 && r() < 0.34) nhanh(x, y, a + (r() < 0.5 ? -0.9 : 0.9), d * 0.55 | 0, rong * 0.6); } for (const [m, k2] of [['rgba(10,6,18,0.95)', 3.2], ['rgba(196,160,255,0.35)', 2.2], ['rgba(238,226,255,0.95)', 0.7]]) { g.strokeStyle = m; g.lineWidth = rong * k2; g.beginPath(); P.forEach(([X, Y], i) => g[i ? 'lineTo' : 'moveTo'](X, Y)); g.stroke(); } }; for (let i = 0; i < 26; i++) nhanh(r() * w, h * (0.1 + r() * 0.75), r() * 6.283, 9, 3); });
  const nut = new THREE.Mesh(new THREE.SphereGeometry(8.95, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.62), new THREE.MeshBasicMaterial({ map: nutTex, transparent: true, opacity: 0, side: THREE.BackSide, depthWrite: false })); nut.position.y = -1.5; s.add(nut);
  // tinh thể trắng lơ lửng
  const TT = []; const ttM = toon(0xdfe6ff, null, { emissive: 0x8d9cff, emissiveIntensity: 0.55 }); for (let i = 0; i < 44; i++) { const m = new THREE.Mesh(new THREE.OctahedronGeometry(0.025 + hash(i, 1) * 0.05, 0), ttM); const a = hash(i, 2) * 6.283, r = 3.4 + hash(i, 3) * 4.6; m.position.set(Math.cos(a) * r, 0.6 + hash(i, 4) * 4.5, Math.sin(a) * r); m.scale.y = 1.8; s.add(m); TT.push([m, m.position.clone(), hash(i, 5) * 6]); }
  // thạch nhân đen ngồi xếp bằng
  const den = toon(0x3a3446), TN = new THREE.Group(); TN.position.set(0, 2.2, -2); s.add(TN);
  const gap = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.6, 0.28, 14), den); gap.scale.z = 0.7; TN.add(gap); const than = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.32, 0.6, 12), den); than.position.y = 0.42; TN.add(than);
  const dau = new THREE.Mesh(new THREE.SphereGeometry(0.15, 14, 10), den); dau.position.y = 0.86; TN.add(dau); const toc = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.22, 0.42, 12, 1, true), den); toc.material.side = THREE.DoubleSide; toc.position.set(0, 0.72, -0.04); TN.add(toc);
  for (const sx of [-1, 1]) { const tay = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.05, 0.42, 8), den); tay.position.set(sx * 0.27, 0.36, 0.1); tay.rotation.x = -0.9; TN.add(tay); }
  if (o.tn) TN.children.forEach(m => { m.visible = m === gap; }); // thạch nhân = nhân vật VRM hoá đá đen (nv tn: da [0.2,0.18,0.24], hd toa-thien cao 2.34)
  const DIEM = [V(-6, 3.5, -5), V(5.5, 4.2, -4.5), V(-4, 5.5, 2), V(4.5, 2.5, 3), V(0, 6.2, -6)];
  // màn sáng: tranh vẽ trời đen, quan tài, thi khôi
  const manTex = canvasTex(512, 320, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#05040a'); gr.addColorStop(1, '#1c1828'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(47); for (let i = 0; i < 30; i++) { g.fillStyle = `rgba(20,16,26,${0.5 + r() * 0.4})`; g.beginPath(); g.arc(r() * w, r() * h * 0.6, 20 + r() * 50, 0, 6.283); g.fill(); }
    g.fillStyle = '#0c0a10'; g.fillRect(w * 0.55, h * 0.34, w * 0.3, h * 0.1); g.fillStyle = '#2a2230'; g.fillRect(w * 0.53, h * 0.32, w * 0.34, h * 0.03);
    g.fillStyle = '#3a3440'; g.fillRect(w * 0.68, h * 0.14, w * 0.035, h * 0.19); g.beginPath(); g.arc(w * 0.697, h * 0.12, w * 0.02, 0, 6.283); g.fill(); g.fillStyle = '#2e2a26'; g.fillRect(w * 0.62, h * 0.2, w * 0.025, h * 0.13);
    g.fillStyle = '#4a4238'; g.beginPath(); g.moveTo(w * 0.05, h); g.lineTo(w * 0.2, h * 0.55); g.lineTo(w * 0.35, h); g.fill(); });
  const man = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2.0), new THREE.MeshBasicMaterial({ map: manTex, transparent: true, opacity: 0, depthWrite: false })); man.position.set(3.2, 1.9, -3.4); man.rotation.y = -0.55; s.add(man);
  const vien = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 2.2), new THREE.MeshBasicMaterial({ color: 0x8aa8ff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending })); vien.position.copy(man.position).add(V(0.02, 0, -0.03)); vien.rotation.y = -0.55; s.add(vien);
  if (o.song) { // màn sáng chiếu cảnh thật: quan tài + nv tk/tm đứng ở x = 60 (cao 3.6), máy phụ vẽ vào màn
    const Q = quanTai(16), troi = new THREE.Mesh(new THREE.SphereGeometry(40, 32, 20), new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, map: canvasTex(1024, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0e0a18'); gr.addColorStop(0.6, '#3a3152'); gr.addColorStop(1, '#171222'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(47); for (let i = 0; i < 130; i++) { const x = r() * w, y = r() * h * 0.75, R = 20 + r() * 70; const q = g.createRadialGradient(x, y, 2, x, y, R); q.addColorStop(0, i % 3 ? 'rgba(14,10,24,0.5)' : 'rgba(96,84,128,0.3)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - R, y - R, R * 2, R * 2); } }) }));
    Q.position.set(60, 0, 0); Q.rotation.y = 0.25; troi.position.set(60, 4, 0); s.add(Q, troi); const den2 = new THREE.PointLight(0xe8dcff, 70, 26, 1.3); den2.position.set(56, 8, 7); s.add(den2);
    const rt = new THREE.WebGLRenderTarget(768, 480, { samples: 4 }), c2 = new THREE.PerspectiveCamera(38, 1.6, 0.1, 120); c2.position.set(58.6, 4.75, 3.6); c2.lookAt(60.45, 4.8, 0.1); man.material.map = rt.texture; man.material.color.setRGB(1.25, 1.25, 1.35); troi.visible = false;
    k.capNhat.push(() => { const a = man.visible, b = vien.visible, f = s.fog; man.visible = vien.visible = false; troi.visible = true; s.fog = null; k.renderer.setRenderTarget(rt); k.renderer.render(s, c2); k.renderer.setRenderTarget(null); s.fog = f; man.visible = a; vien.visible = b; troi.visible = false; }); }
  const DAI = DIEM.map(D => chumSang(s, V(0, 2.75, -1.95), D, 0.045, 0x9a5cff)), TIMM = k.tim_manh = { v: 1 };
  const ngoai = new THREE.Group(); ngoai.visible = false; s.add(ngoai); { const d2 = daMat('#6c6578', 0.3, 4), d3 = daMat('#565062', 0.3, 3); const dat = new THREE.Mesh(new THREE.CircleGeometry(90, 48), toon(0x4a4556)); dat.rotation.x = -Math.PI / 2; dat.position.y = -0.03; ngoai.add(dat); for (let i = 0; i < 34; i++) { const a = hash(i, 61) * 6.283, d = 8.5 + hash(i, 62) * 22; if (Math.sin(a) > 0.5 && d < 16) continue; const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.5 + hash(i, 63) * 1.9, 0), i % 2 ? d2 : d3); m.position.set(Math.cos(a) * d, 0.1, Math.sin(a) * d); m.rotation.set(i, i * 2, i * 3); m.scale.y = 0.6 + hash(i, 64); m.castShadow = true; ngoai.add(m); }
    ngoai.add(new THREE.Mesh(new THREE.SphereGeometry(85, 32, 16), new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, map: canvasTex(1024, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0c0916'); gr.addColorStop(0.48, '#4a4066'); gr.addColorStop(0.53, '#2a2438'); gr.addColorStop(1, '#1a1626'); g.fillStyle = gr; g.fillRect(0, 0, w, h); const r = rnd(49); for (let i = 0; i < 160; i++) { const x = r() * w, y = r() * h * 0.48, R = 16 + r() * 60; const q = g.createRadialGradient(x, y, 2, x, y, R); q.addColorStop(0, i % 3 ? 'rgba(12,8,20,0.5)' : 'rgba(112,98,150,0.25)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - R, y - R, R * 2, R * 2); } }) }))); }
  const MV = o.vo != null ? Array.from({ length: 60 }, (_, i) => { const th = hash(i, 71) * 6.283, ph = 0.25 + hash(i, 72) * 1.35; const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.25 + hash(i, 73) * 0.9, 0), toon(0x6a6080)); m.userData.P = V(Math.cos(th) * Math.sin(ph) * 8.6, Math.cos(ph) * 8.6 - 1.5, Math.sin(th) * Math.sin(ph) * 8.6); m.castShadow = true; s.add(m); return m; }) : [];
  const key = new THREE.DirectionalLight(0xffe0c4, 0.9); key.position.set(-3, 5, 5); s.add(key);
  const am = new THREE.AmbientLight(0xa39aae, 1.0); s.add(am); const tim = new THREE.PointLight(0xa070ff, 6, 14, 1.6); tim.position.set(0, 3, -1.5); s.add(tim);
  k.capNhat.push(t => { const v = o.vo != null && t >= o.vo; vach.visible = nut.visible = !v; ngoai.visible = v; DAI.forEach((f, j) => f(v ? 0 : TIMM.v * (0.75 + 0.25 * Math.sin(t * 3 + j * 1.7)), 1)); vach.material.emissiveIntensity = 0.5 + 0.14 * Math.sin(t * 1.7);
    MV.forEach((m, i) => { const d = t - o.vo - hash(i, 74) * 0.35; m.visible = d > 0 && d < 2.6 && m.userData.P.z < 0.8; if (!m.visible) return; const P = m.userData.P; m.position.set(P.x * (1 + d * 0.28), P.y + 1.2 * d - 5.5 * d * d, P.z * (1 + d * 0.28)); if (m.position.y < 0.1) m.position.y = 0.1; m.rotation.set(d * 4 + i, d * 3, i); });
    TT.forEach(([m, P, ph]) => { m.position.y = P.y + Math.sin(t * 0.6 + ph) * 0.12; m.rotation.y = t * 0.4 + ph; });
    let rg = 0; for (const [a, b, mm] of (o.rung || [])) if (t >= a && t <= b) rg = Math.max(rg, mm ?? 1); vach.position.x = nut.position.x = Math.sin(t * 47) * 0.04 * rg; TT.forEach(([m]) => { m.position.x += Math.sin(t * 53 + m.id) * 0.01 * rg; });
    nut.material.opacity = o.nut != null ? clamp((t - o.nut) / 1.5, 0, 1) * (0.7 + 0.3 * Math.sin(t * 9)) : 0;
    const mn = o.man ? clamp(Math.min((t - o.man[0]) / 0.8, (o.man[1] - t) / 0.5), 0, 1) : 0; man.material.opacity = mn * (0.85 + 0.1 * Math.sin(t * 7)); vien.material.opacity = mn * 0.25;
    if (!v && TIMM.v > 0.05) { const C = TN.position.clone().add(V(0, 0.5, 0)); DIEM.forEach((D, j) => { for (let i = 0; i < 14; i++) { const u = (i / 14 + t * 0.12 + j * 0.2) % 1; k.FX.emit(C.clone().lerp(D, u), 0.06, [0.62, 0.35, 1], 0.6 * Math.sin(Math.PI * u)); } }); k.FX.emit(C, 1.1, [0.5, 0.28, 0.95], 0.16); } });
  return { thach_nhan: [0, 2.2, -2], man: [3.2, 1.9, -3.4] };
};
// ống truyền tống: đường ống tròn vô tận dọc trục +x, sao trắng vụt qua; o.sang t: cuối ống loé trắng lớn dần, nuốt trọn khung.
BOICANH['ong-sao'] = (k, o) => {
  const s = k.scene; s.background = new THREE.Color(0x010104); s.fog = null;
  const ong = new THREE.Mesh(new THREE.CylinderGeometry(4, 4, 400, 32, 20, true), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { t: { value: 0 } }, vertexShader: 'varying vec2 q; varying float x; void main(){ q = uv; vec4 w = modelMatrix * vec4(position, 1.0); x = w.x; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: 'varying vec2 q; varying float x; uniform float t; float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); } void main(){ float a = q.x * 6.28318; float X = x + t * 26.0; float m = n(vec2(sin(a) * 2.2 + X * 0.045, cos(a) * 2.2)) * 0.6 + n(vec2(sin(a) * 5.0 + X * 0.1, cos(a) * 5.0 + 7.0)) * 0.4; vec3 c = mix(vec3(0.02, 0.03, 0.10), vec3(0.20, 0.16, 0.48), smoothstep(0.3, 0.75, m)); c += vec3(0.05, 0.20, 0.34) * smoothstep(0.55, 0.85, n(vec2(sin(a) * 3.0 + 9.0, cos(a) * 3.0 + X * 0.06))); float s = 0.0; for (int i = 0; i < 2; i++) { float K = i == 0 ? 120.0 : 210.0; float o = floor(q.x * K), g = h(vec2(o, float(i))); float u = fract(x * (0.02 + 0.02 * g) + t * (1.1 + g * 1.4) + g * 9.0); float e = abs(fract(q.x * K) - 0.5) * 2.0; s += step(0.45, g) * smoothstep(0.0, 0.25, u) * smoothstep(0.34, 0.25, u) * (1.0 - e * e); } c += vec3(0.62, 0.72, 1.0) * s * 0.75; float d = clamp((x + 4.0) / 70.0, 0.0, 1.0); c = mix(c, vec3(0.5, 0.58, 0.95), d * d * 0.5); gl_FragColor = vec4(c, 0.0); }' })); ong.rotation.z = Math.PI / 2; s.add(ong); const keyO = new THREE.DirectionalLight(0xdfe6ff, 1.5); keyO.position.set(-2, 3, 5); s.add(keyO); k.capNhat.push(t => { ong.material.uniforms.t.value = t; });
  const vong = []; for (let i = 0; i < 24; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(3.9, 0.02, 6, 48), new THREE.MeshBasicMaterial({ color: 0x5a70c0, transparent: true, opacity: 0.35 })); m.rotation.y = Math.PI / 2; s.add(m); vong.push(m); }
  const cuoi = new THREE.Mesh(new THREE.CircleGeometry(3.9, 48), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.0, depthWrite: false, toneMapped: false, map: canvasTex(256, 256, (g, w) => { const d = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); d.addColorStop(0, 'rgba(255,255,255,1)'); d.addColorStop(0.22, 'rgba(240,246,255,0.9)'); d.addColorStop(0.5, 'rgba(170,200,255,0.4)'); d.addColorStop(1, 'rgba(120,160,255,0)'); g.clearRect(0, 0, w, w); g.fillStyle = d; g.fillRect(0, 0, w, w); }) })); cuoi.rotation.y = -Math.PI / 2; s.add(cuoi);
  const am = new THREE.AmbientLight(0x8090c0, 0.9); s.add(am);
  k.capNhat.push(t => { vong.forEach((m, i) => { m.position.x = ((i * 8 - t * 30) % 192 + 192) % 192 - 60; });
    for (let i = 0; i < 260; i++) { const a = hash(i, 1) * 6.283, r = 1.2 + hash(i, 2) * 2.6; const x = ((hash(i, 3) * 120 - t * (30 + hash(i, 4) * 40)) % 120 + 120) % 120 - 40; k.FX.emit(V(x, Math.cos(a) * r, Math.sin(a) * r), 0.03 + hash(i, 5) * 0.05, [0.9, 0.93, 1], 0.9); }
    const sg = o.sang != null ? clamp((t - o.sang) / 2.2, 0, 1) : 0; cuoi.position.x = lerp(80, 6, sg * sg); cuoi.material.opacity = 0.3 + 0.7 * sg; cuoi.scale.setScalar(0.98); if (sg > 0) k.FX.emit(V(cuoi.position.x + 1, 0, 0), 2 + sg * 4, [0.85, 0.92, 1], 0.25 * sg); });
  return {};
};

// ===== chương 94–95 =====
// B71–B73 sơn môn Thi Âm Tông dưới lòng đất: o.kieu
//   'chinh' — hang chính: tám cây gỗ tím khắc phù văn thành vòng r=9 (đỉnh y=4.6, có bệ ngồi), trận 49 vòng sáng lồng nhau dưới đất (tâm 0,0); quan tài lơ lửng sau mỗi bệ (o.quan_tai != false);
//             o.vong [[t, số vòng sáng]...] (bước nhảy; loé khi tăng); cửa hang tối quanh vách r=17.
//   'duong' — đường hang chạy dọc +x (rộng 3.2, cao 3), đá ẩm, lân quang xanh nhạt; cửa ra sáng ở x = o.ra (mặc định 30).
//   'nam-cot' — hang năm cột đá (cột giữa (2,·,−1) cao 3.2, bốn cột quanh r=4.5), cầu lửa lam lơ lửng trên mỗi cột; o.toi t: lửa tối sầm, khói xanh tụ thành bóng người ở (2, 4.2, −1).
//   Trả về: be [[x,y,z,huong]...] (8 bệ, huong quay về tâm), cot_giua [2, 3.2, −1], cau [[x,y,z]...].
BOICANH['hang-thi-am'] = (k, o) => {
  const s = k.scene, kieu = o.kieu || 'chinh'; s.background = new THREE.Color(0x06070a); s.fog = new THREE.FogExp2(0x0a0c10, kieu === 'duong' ? 0.06 : 0.035);
  const da = daMat('#6a6474', 0.35, 6), da2 = daMat('#57505f', 0.3, 3), am = new THREE.AmbientLight(0x8a8cb4, 1.5); s.add(am); const tran = new THREE.HemisphereLight(0x9aa4dc, 0x4a3a58, 1.1); s.add(tran);
  // vách hang lồi lõm + nhũ đá rủ (đá thật, không còn vòm trơn)
  const go_ = (x, y, z) => Math.sin(x * 0.9 + y * 1.3) * Math.cos(z * 0.8 - y) * 0.5 + Math.sin(x * 2.3 - z * 1.9 + y * 2.1) * 0.3 + Math.sin(x * 4.7 + z * 5.3 + y * 3.1) * 0.12;
  const vomDa = (R, sy, rep) => { const g = new THREE.SphereGeometry(R, 88, 36, 0, Math.PI * 2, 0, Math.PI / 2), P = g.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); const u = Math.atan2(v.z, v.x) * 3, d = go_(Math.cos(u / 3) * 6, v.y * 0.5, Math.sin(u / 3) * 6) * R * 0.045; v.multiplyScalar(1 - Math.abs(d) / R); P.setXYZ(i, v.x, v.y * sy, v.z); } g.computeVertexNormals(); const m = new THREE.Mesh(g, daMat('#6e677c', 0.3, rep)); m.material.side = THREE.BackSide; s.add(m); return m; };
  const nhuDa = (R, sy, n, h0) => { const g = new THREE.ConeGeometry(1, 1, 7); for (let i = 0; i < n; i++) { const a = hash(i, 81) * 6.283, r = R * (0.3 + hash(i, 82) * 0.6), y = R * sy * Math.sqrt(1 - (r / R) ** 2) * 0.97, h = h0 * (0.35 + hash(i, 83)); if (y - h < (R > 15 ? 6.6 : 5.4)) continue; const m = new THREE.Mesh(g, da2); m.scale.set(h * 0.16, h, h * 0.16); m.rotation.x = Math.PI; m.position.set(Math.cos(a) * r, y - h / 2 + 0.15, Math.sin(a) * r); s.add(m); if (i % 3 === 0 && r > R * 0.8) { const b = new THREE.Mesh(g, da2); b.scale.set(h * 0.2, h * 0.7, h * 0.2); b.position.set(Math.cos(a + 0.2) * R * 0.9, h * 0.33, Math.sin(a + 0.2) * R * 0.9); s.add(b); } } };
  // cầu lửa lam: mặt phẳng hướng máy, lõi trắng xanh + lưỡi lửa cuộn
  const cauLam = (P, r, ph) => { const uni = { t: { value: 0 }, s: { value: ph }, m: { value: 1 } }; const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, uniforms: uni, vertexShader: 'varying vec2 u; void main(){ u = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `varying vec2 u; uniform float t, s, m; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 4375.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      void main(){ float r = length(u), g = n(u * 3.0 + vec2(s, -t * 2.4)) * 0.6 + n(u * 7.0 + vec2(-s, -t * 4.0)) * 0.4; float d = 0.56 + (g - 0.45) * 0.5 + max(0.0, u.y) * 0.3 * g - r; if (d < 0.0) discard; vec3 c = d > 0.42 ? vec3(0.86, 0.96, 1.0) : d > 0.25 ? vec3(0.42, 0.76, 1.0) : d > 0.09 ? vec3(0.16, 0.44, 0.98) : vec3(0.10, 0.18, 0.66); gl_FragColor = vec4(c * m, 0.95); }` })); m.renderOrder = 6; m.userData.khongTinh = 1; m.position.copy(P); s.add(m); return { m, uni, r }; };
  const datTex = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#6f6880'; g.fillRect(0, 0, w, h); const r = rnd(61); for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${[[92, 86, 110], [78, 72, 92], [140, 132, 158]][i % 3].join(',')},${0.15 + r() * 0.25})`; g.beginPath(); g.ellipse(r() * w, r() * h, 3 + r() * 14, 2 + r() * 8, r() * 3, 0, 6.283); g.fill(); } g.strokeStyle = 'rgba(38,32,50,0.75)'; for (let i = 0; i < 26; i++) { let x = r() * w, y = r() * h, a = r() * 6.283; g.lineWidth = 1.5 + r() * 2; g.beginPath(); g.moveTo(x, y); for (let j = 0; j < 6; j++) { a += (r() - 0.5) * 1.4; x += Math.cos(a) * 26; y += Math.sin(a) * 26; g.lineTo(x, y); } g.stroke(); } });
  datTex.wrapS = datTex.wrapT = THREE.RepeatWrapping; datTex.repeat.set(...(kieu === 'duong' ? [26, 1.2] : [7, 7]));
  const ra = { be: [], cot_giua: [2, 3.2, -1], cau: [] };
  if (kieu === 'chinh') {
    mesh(new THREE.CircleGeometry(19, 64), toon(0xffffff, datTex), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    vomDa(19, 0.55, 9); nhuDa(18, 0.55, 46, 2.4);
    const cuaHang = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, map: canvasTex(128, 128, (g, w) => { const d = g.createRadialGradient(64, 70, 8, 64, 64, 64); d.addColorStop(0, 'rgba(10,8,16,1)'); d.addColorStop(0.62, 'rgba(16,13,26,0.96)'); d.addColorStop(0.8, 'rgba(30,25,44,0.6)'); d.addColorStop(1, 'rgba(60,52,80,0)'); g.clearRect(0, 0, w, w); g.fillStyle = d; g.fillRect(0, 0, w, w); }) }); // cửa nhánh hang: rìa mờ vào đá
    for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283 + 0.13; const c = new THREE.Mesh(new THREE.CircleGeometry(1.9, 28), cuaHang); c.position.set(Math.cos(a) * 16.2, 1.5, Math.sin(a) * 16.2); c.lookAt(0, 1.5, 0); c.scale.y = 1.4; s.add(c); }
    const goTex = canvasTex(256, 512, (g, w, h) => { g.fillStyle = '#4a2a52'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(30,14,36,0.8)'; g.lineWidth = 3; for (let y = 0; y < h; y += 18) { g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + 6, w * 0.7, y - 6, w, y + 3); g.stroke(); }
      g.strokeStyle = 'rgba(200,160,230,0.75)'; g.lineWidth = 4; const r = rnd(63); for (let i = 0; i < 14; i++) { const x = 40 + r() * (w - 80), y = 30 + i * 34; g.beginPath(); g.arc(x, y, 8 + r() * 6, 0, 5); g.moveTo(x - 14, y + 12); g.lineTo(x + 14, y + 12); g.stroke(); } });
    const go = toon(0xffffff, goTex), be = toon(0x2e2232), quan = toon(0x5a3030), quan2 = toon(0x7a4a38), bua = toon(0xe8c860, null, { emissive: 0xc89a30, emissiveIntensity: 0.5 });
    for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + Math.PI / 8; const x = Math.cos(a) * 9, z = Math.sin(a) * 9;
      const c = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.7, 4.6, 12), go); c.position.set(x, 2.3, z); s.add(c); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.7, 0.2, 12), be); b.position.set(x, 4.7, z); s.add(b);
      const huong = Math.atan2(-x, -z) * 180 / Math.PI; ra.be.push([+x.toFixed(2), 4.8, +z.toFixed(2), Math.round(huong)]);
      if (o.quan_tai !== false) { const q = new THREE.Group(); q.position.set(x * 1.09, 5.6, z * 1.09); q.rotation.y = Math.atan2(x, z); s.add(q); box(q, 0.7, 1.9, 0.5, quan, [0, 0, 0], { outline: 0.004 }); box(q, 0.76, 0.08, 0.56, quan2, [0, 0.96, 0], { outline: 0.003 }); box(q, 0.76, 0.08, 0.56, quan2, [0, -0.96, 0], { outline: 0.003 }); for (const zz of [0.27, -0.27]) { box(q, 0.16, 0.7, 0.012, bua, [0, 0.35, zz], { outline: false }); box(q, 0.5, 1.5, 0.02, quan2, [0, 0, zz * 0.95], { outline: false }); } q.userData.ph = i; k.capNhat.push(t => { q.position.y = 5.6 + Math.sin(t * 0.8 + i) * 0.06; }); } }
    // 49 vòng sáng
    const VONG = []; for (let i = 0; i < 49; i++) { const r = 0.5 + i * 0.15; const m = new THREE.Mesh(new THREE.RingGeometry(r, r + 0.045, 72), new THREE.MeshBasicMaterial({ color: 0x9fffd8, transparent: true, opacity: 0.06, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; m.position.y = 0.02; s.add(m); VONG.push(m); }
    for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + Math.PI / 8, b2 = (i + 3) / 8 * 6.283 + Math.PI / 8; const P = [V(Math.cos(a) * 9, 3.8, Math.sin(a) * 9), V(Math.cos(b2) * 9, 3.8, Math.sin(b2) * 9)]; const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints(P), new THREE.LineBasicMaterial({ color: 0x7fe8c0, transparent: true, opacity: 0.35 })); s.add(l); }
    const den = new THREE.PointLight(0xd8fff0, 0, 14, 1.4); den.position.set(0, 1.2, 0); s.add(den); const tim = new THREE.PointLight(0xb890ff, 26, 34, 1.2); tim.position.set(0, 6, 0); s.add(tim); for (let i = 0; i < 4; i++) { const l = new THREE.PointLight([0xa880f0, 0x70a8e8][i % 2], 12, 18, 1.3); l.position.set(Math.cos(i * 1.57) * 9, 3, Math.sin(i * 1.57) * 9); s.add(l); }
    let truoc = 0, loe = -9; k.capNhat.push(t => { let n = 0; for (const [tt, v] of (o.vong || [])) if (t >= tt) n = v; if (n > truoc) loe = t; truoc = n; const f = Math.max(0, 1 - (t - loe) / 0.6);
      VONG.forEach((m, i) => { m.material.opacity = i < n ? 0.55 + 0.35 * Math.sin(t * 3 + i * 0.4) * 0.5 + f * 0.4 : 0.05; }); den.intensity = n > 0 ? 0.8 + n * 0.03 + f * 5 : 0;
      for (let i = 0; i < 40; i++) { const a = hash(i, 64) * 6.283 + t * 0.2, r = hash(i, 65) * 9; k.DUST.emit(V(Math.cos(a) * r, 0.3 + hash(i, 66) * 4, Math.sin(a) * r), 0.5, [0.5, 0.45, 0.6], 0.08); } });
  } else if (kieu === 'duong') {
    const L = 80; const dat = mesh(new THREE.PlaneGeometry(L, 3.4), toon(0xffffff, datTex), s, [L / 2 - 10, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const og = new THREE.CylinderGeometry(2.35, 2.35, L, 40, 220, true); { const P = og.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), d = Math.abs(go_(x * 1.1, y * 1.2, z * 1.1)) * 0.42, r = Math.hypot(x, z), q = (r - d) / r; P.setXYZ(i, x * q, y, z * q); } og.computeVertexNormals(); } const dm = daMat('#726b80', 0.35, 1); dm.map.repeat.set(3, 18); dm.side = THREE.BackSide; const ong = new THREE.Mesh(og, dm); ong.rotation.z = Math.PI / 2; ong.position.set(L / 2 - 10, 0.5, 0); s.add(ong); { const c = new THREE.Mesh(new THREE.CircleGeometry(2.6, 24), new THREE.MeshBasicMaterial({ color: 0x14121c })); c.rotation.y = Math.PI / 2; c.position.set(-9.9, 0.5, 0); s.add(c); }
    // cụm tinh thể lân quang bám vách + đèn đi theo máy
    const tt1 = toon(0x9af0d8, null, { emissive: 0x3fd0a8, emissiveIntensity: 0.9 }), tt2 = toon(0xa8b8ff, null, { emissive: 0x5a70f0, emissiveIntensity: 0.9 }); const tg = new THREE.ConeGeometry(0.05, 0.34, 5); for (let i = 0; i < 46; i++) { const x = -9 + i * 1.7 + hash(i, 71), b = i % 2 ? 1 : -1, y = 0.15 + hash(i, 72) * 0.5, n = 3 + (hash(i, 73) * 4 | 0); for (let j = 0; j < n; j++) { const c = new THREE.Mesh(tg, i % 3 ? tt1 : tt2); c.position.set(x + (hash(i, j) - 0.5) * 0.4, y + hash(j, i) * 0.25 - 0.1, b * (1.78 + hash(j, 74) * 0.12)); c.rotation.set(-b * (0.5 + hash(j, 75) * 0.7), 0, (hash(j, 76) - 0.5) * 1.2); c.scale.setScalar(0.6 + hash(i * 7, j) * 0.9); s.add(c); } }
    const D = [[0x6fe8c8, -3.5, 1.1], [0x90a0ff, 1.5, -1.1], [0x6fe8c8, 6, 1.1], [0x90a0ff, 11, -1.1]].map(([c, dx, z]) => { const l = new THREE.PointLight(c, 7, 11, 1.2); l.position.set(dx, 1.9, z); l.userData.dx = dx; s.add(l); return l; }); k.capNhat.push(() => { const x = Math.round(k.camera.position.x / 3.4) * 3.4; for (const l of D) l.position.x = x + l.userData.dx; });
    const LAN = []; for (let i = 0; i < 70; i++) { const x = -10 + hash(i, 67) * L, a = (hash(i, 68) - 0.5) * 2.6; LAN.push(V(x, 0.4 + Math.cos(a) * 1.95, Math.sin(a) * 1.95)); }
    const ra_x = o.ra ?? 30; const cua = new THREE.Mesh(new THREE.CircleGeometry(1.8, 24), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, depthWrite: false, map: canvasTex(128, 128, (g, w) => { const d = g.createRadialGradient(64, 64, 4, 64, 64, 64); d.addColorStop(0, 'rgba(226,236,255,1)'); d.addColorStop(0.55, 'rgba(150,180,255,0.8)'); d.addColorStop(1, 'rgba(90,110,220,0)'); g.clearRect(0, 0, w, w); g.fillStyle = d; g.fillRect(0, 0, w, w); }) })); cua.position.set(ra_x, 1.4, 0); cua.rotation.y = -Math.PI / 2; s.add(cua);
    k.capNhat.push(t => { LAN.forEach((P, i) => k.FX.emit(P, 0.06, [0.45, 0.9, 0.75], 0.5 + 0.3 * Math.sin(t * 2 + i))); k.FX.emit(V(ra_x - 0.5, 1.4, 0), 2.4, [0.6, 0.7, 1], 0.4); });
  } else if (kieu === 'bang') { // B76 tu luyện thất: hang nhỏ ~5 m, nền băng dày ánh lam, vách lỗ li ti toả hàn khí; cửa ở +x (x = 2.6); o.dong t: vách cửa khép lại; o.khi t: khí trắng tuôn ầm từ mọi lỗ, o.hut [t0, t1]: khí cuộn vào miệng người ở (0, 1.1, 0)
    s.fog = new THREE.FogExp2(0x0a1018, 0.05);
    const bang = new THREE.Mesh(new THREE.CircleGeometry(3, 40), new THREE.MeshToonMaterial({ color: 0x7ab0e0, emissive: 0x16344e })); bang.rotation.x = -Math.PI / 2; bang.position.y = 0.01; s.add(bang);
    const lo = canvasTex(512, 256, (g, w, h) => { g.fillStyle = '#3a4048'; g.fillRect(0, 0, w, h); const r = rnd(87); for (let i = 0; i < 600; i++) { g.fillStyle = 'rgba(14,16,20,0.9)'; g.beginPath(); g.arc(r() * w, r() * h, 1.5 + r() * 2.5, 0, 6.283); g.fill(); } });
    const vom = new THREE.Mesh(new THREE.SphereGeometry(3, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), toon(0xffffff, lo)); vom.material.side = THREE.BackSide; vom.scale.y = 0.85; s.add(vom);
    const cua = new THREE.Mesh(new THREE.CircleGeometry(0.9, 20), new THREE.MeshBasicMaterial({ color: 0x1a2a3a })); cua.position.set(2.95, 0.9, 0); cua.rotation.y = -Math.PI / 2; s.add(cua);
    const kin = new THREE.Mesh(new THREE.CircleGeometry(0.95, 20), toon(0x3a4048)); kin.position.set(2.9, 0.9, 0); kin.rotation.y = -Math.PI / 2; s.add(kin);
    const lam = new THREE.PointLight(0x7ab8ff, 3, 7, 1.5); lam.position.set(0, 1.6, 0); s.add(lam);
    const LO = []; for (let i = 0; i < 60; i++) { const a = hash(i, 88) * 6.283, e = 0.15 + hash(i, 89) * 1.2; LO.push(V(Math.cos(a) * Math.cos(e) * 2.9, Math.sin(e) * 2.5, Math.sin(a) * Math.cos(e) * 2.9)); }
    k.capNhat.push(t => { let d = o.dong != null ? clamp((t - o.dong) / 1.6, 0, 1) : 0; if (o.mo != null) d *= 1 - clamp((t - o.mo) / 1.0, 0, 1); kin.scale.setScalar(Math.max(0.01, d)); kin.visible = d > 0.01; // o.mo t: vách cửa tan chảy mở lại
      const kh = o.khi != null ? clamp((t - o.khi) / 0.8, 0, 1) : 0; const hut = o.hut && t >= o.hut[0] && t <= o.hut[1];
      LO.forEach((P, i) => { const ph = (t * 0.5 + hash(i, 90)) % 1; const Q = P.clone().multiplyScalar(1 - ph * (0.3 + kh * 0.6)); if (hut) Q.lerp(V(0, 1.1, 0.15), ph * 0.8); if (Q.distanceTo(k.camera.position) < 1.1) return; /* hạt sát máy thành mảng trắng che người */ k.DUST.emit(Q, 0.13 + ph * (0.22 + kh * 0.5), [0.72, 0.82, 0.95], (0.1 + kh * 0.2) * Math.sin(Math.PI * ph)); }); });
  } else if (kieu === 'sau') { // B75 hang sâu nhất: tối tuyệt đối, giường đá đen ở (0,·,−1) (mặt giường y = 0.55), hàn khí dâng từ đáy; ánh lam mờ
    s.fog = new THREE.FogExp2(0x070a12, 0.07); am.intensity = 1.0; tran.intensity = 0.6; /* vách đủ sáng để thấy khối, mặt không cháy trên nền đen */
    const RG = o.rong || 1; if (RG > 1) { s.fog.density = 0.018; am.intensity = 1.3; tran.intensity = 0.9; } /* o.rong: hang khổng lồ (bán kính 7 × rong), không giường đá; o.cay [[x,y,z,cao]...]: cây tím xanh phát sáng */
    mesh(new THREE.CircleGeometry(8 * RG, 64), toon(0xffffff, datTex), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const vom = new THREE.Mesh(new THREE.SphereGeometry(7 * RG, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), da2); vom.material.side = THREE.BackSide; vom.scale.y = 0.55; s.add(vom);
    if (RG === 1) { box(s, 2.2, 0.55, 1.1, toon(0x141318), [0, 0.275, -1], { outline: 0.004 }); box(s, 2.3, 0.06, 1.2, toon(0x1e1c24), [0, 0.57, -1], { outline: 0.003 }); }
    if (RG > 1) for (const [x, y, z, c, n] of [[-9, 6, 6, 0x9a70ff, 60], [8, 7, 5, 0x5aa0ff, 60], [0, 9, -7, 0x8a60f0, 40]]) { const l = new THREE.PointLight(c, n, 40, 1.3); l.position.set(x, y, z); s.add(l); }
    if (o.cay) { const than = toon(0x5a3a9a, null, { emissive: 0x2a1a66, emissiveIntensity: 0.7 }), la = toon(0x58b8e8, null, { emissive: 0x2a80c8, emissiveIntensity: 0.9 }), la2 = toon(0x9a6af0, null, { emissive: 0x6a38d0, emissiveIntensity: 0.9 }), lg = new THREE.IcosahedronGeometry(1, 0);
      o.cay.forEach(([x, y, z, c], q) => { let n = 0; const canh = (P, D, L, r, cap) => { const E = P.clone().addScaledVector(D, L), m = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.62, r, L, 7), than); m.position.copy(P).add(E).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), D); m.castShadow = true; s.add(m);
          if (cap === 0) { for (let j = 0; j < 4; j++) { const h = q * 97 + (n++) * 7; const b = new THREE.Mesh(lg, n % 3 ? la : la2); b.scale.set(L * 0.3, L * 0.12, L * 0.3).multiplyScalar(0.7 + hash(h, 91)); b.position.copy(E).add(V(hash(h, 92) - 0.5, hash(h, 93) - 0.4, hash(h, 94) - 0.5).multiplyScalar(L * 0.9)); b.rotation.set(hash(h, 95), hash(h, 96) * 3, 0); s.add(b); } return; }
          const k2 = cap === 2 ? 4 : 3; for (let j = 0; j < k2; j++) { const h = q * 97 + (n++) * 7, a = (j + hash(h, 97) * 0.7) / k2 * 6.283; canh(E, D.clone().multiplyScalar(0.9).add(V(Math.cos(a) * 0.75, 0.15 + hash(h, 98) * 0.3, Math.sin(a) * 0.75)).normalize(), L * (0.6 + hash(h, 99) * 0.2), r * 0.62, cap - 1); } };
        canh(V(x, y, z), V((hash(q, 91) - 0.5) * 0.4, 1, (hash(q, 92) - 0.5) * 0.4).normalize(), c * 0.4, c * 0.055, 2); for (let j = 0; j < 5; j++) { const a = j * 1.3 + q; canh2(V(x, y + c * 0.06, z), a, c); } });
      function canh2(P, a, c) { const g = new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(P, P.clone().add(V(Math.cos(a) * c * 0.14, c * 0.03, Math.sin(a) * c * 0.14)), P.clone().add(V(Math.cos(a) * c * 0.3, -c * 0.12, Math.sin(a) * c * 0.3))), 8, c * 0.02, 6); s.add(new THREE.Mesh(g, than)); } }
    const lam = new THREE.PointLight(0x5080ff, 1.5, 9, 1.4); lam.position.set(0, 2.4, 0.5); s.add(lam);
    k.capNhat.push(t => { for (let i = 0; i < 40; i++) { const ph = (t * 0.15 + hash(i, 71)) % 1; const a = hash(i, 72) * 6.283, r = 1 + hash(i, 73) * 4.5; k.DUST.emit(V(Math.cos(a) * r, ph * 2.5, Math.sin(a) * r - 0.5), 0.6 + ph, [0.3, 0.38, 0.6], 0.15 * Math.sin(Math.PI * ph)); } });
  } else {
    const RV = kieu === 'dong36' ? 15 : 12; mesh(new THREE.CircleGeometry(RV, 48), toon(0xffffff, datTex), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    vomDa(RV + 1, 0.66, 6); nhuDa(RV, 0.66, 34, 1.9); { const xa = new THREE.PointLight(0xffd8c0, 13, 24, 1.2); xa.position.set(-3, 6, 5); s.add(xa); }
    const COT = kieu === 'dong36' ? [[0, 0, 0.01]].concat(Array.from({ length: 16 }, (_, i) => { const a = i / 16 * 6.283; return [Math.cos(a) * 10, Math.sin(a) * 10, 4.2]; })) : [[2, -1, 3.2]].concat([0, 1, 2, 3].map(i => { const a = i / 4 * 6.283 + 0.5; return [2 + Math.cos(a) * 4.5, -1 + Math.sin(a) * 4.5, 2.6]; })); // kieu 'dong36' (B80): 16 cột vòng r=10, bóng Dạ Tự Tại giữa không (0, 5, 0)
    const lua = []; COT.forEach(([x, z, h], i) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.85, h, 14), i ? da : da2); c.position.set(x, h / 2, z); c.castShadow = c.receiveShadow = true; s.add(c); for (const [y, r] of [[0.12, 1.0], [h - 0.1, 0.84], [h * 0.5, 0.82]]) { const v = new THREE.Mesh(new THREE.CylinderGeometry(r, r + 0.04, 0.16, 18), da2); v.position.set(x, y, z); s.add(v); } if (i === 0) return; const P = V(x, h + 1.1, z); ra.cau.push([+x.toFixed(2), +(h + 1.1).toFixed(2), +z.toFixed(2)]);
      const m = cauLam(P, 0.95, i * 2.7); const l = new THREE.PointLight(0x8aacff, 10, 13, 1.25); l.position.copy(P); s.add(l); lua.push([m, l, P]); });
    const BONG = o.bong ? V(...o.bong) : kieu === 'dong36' ? V(0, 5, 0) : V(2, 4.6, -1);
    k.capNhat.push(t => { const toi = o.toi != null ? clamp((t - o.toi) / 0.8, 0, 1) : 0; lua.forEach(([m, l, P], i) => { const nh = 1 + 0.08 * Math.sin(t * 7 + i); m.m.scale.setScalar(m.r * nh * (1 - 0.5 * toi)); m.m.quaternion.copy(k.camera.quaternion); m.uni.t.value = t; m.uni.m.value = 1 - 0.5 * toi; l.intensity = 10 * (1 - 0.7 * toi);
        for (let j = 0; j < 14; j++) { const ph = (t * 0.8 + j / 14 + i * 0.3) % 1; k.FX.emit(P.clone().add(V(Math.sin(j * 2.3 + t) * 0.4 * ph, 0.3 + ph * 0.9, Math.cos(j * 1.7 + t) * 0.4 * ph)), 0.12 * (1 - ph), [0.45, 0.7, 1], 0.6 * (1 - ph)); }
        if (toi > 0) for (let j = 0; j < 20; j++) { const u = ((j / 20) + t * 0.4) % 1; k.DUST.emit(P.clone().lerp(BONG, u), 0.35, [0.15, 0.4, 0.3], 0.35 * toi); } });
      if (toi > 0.3) for (let j = 0; j < 80; j++) { const a = hash(j, 69) * 6.283, y = hash(j, 70) * 2.1 - 1.05, r = 0.25 + 0.2 * Math.cos(y * 1.5); k.DUST.emit(BONG.clone().add(V(Math.cos(a + t) * r, y, Math.sin(a + t) * r)), 0.25, [0.1, 0.35, 0.28], 0.5 * toi); } });
  }
  return ra;
};

// ===== chương 97–98 =====
// B77 Thông Thiên tháp: bình nguyên, tháp bát giác chọc mây ở (0,·,−20) (cửa tháp (0,·,−15.6), cao 70), hào quang vàng trắng.
//   o.may7 true|t: mây bảy sắc phủ kín trời (tan khi o.tat); o.mau7 t: bảy luồng đỏ→tím lần lượt giáng xuống tháp (mỗi luồng 0.6 s); o.cot t: cột sáng xoáy trắng phóng từ chóp lên trời;
//   o.ho t: hố đen trên trời (0, 160, −20) viền chớp trắng; o.dau [t0, t1]: đầu khổng lồ Cự Ma (da xám đá, mắt đỏ) thò ra nhìn xuống; o.tay t: cánh tay khổng lồ chộp cột sáng kéo vào hố;
//   o.hinh_chau [t0, t1]: mây hoá hình hạt châu đá khắc mây giữa trời; o.tat t: hố đen, cột sáng, mây bảy sắc biến mất — trời trở lại.
const may7Tex = () => canvasTex(1024, 512, (g, w, h) => { const C = ['#ff5a5a', '#ffa24a', '#ffe66a', '#6ae08a', '#5aa8ff', '#5a5aff', '#b05aff']; const r = rnd(81); g.fillStyle = '#c8c0d8'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 260; i++) { const x = r() * w, y = r() * h, rr = 30 + r() * 110; const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, C[(Math.floor(x / w * 7) + Math.floor(r() * 2)) % 7] + 'cc'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rr, 0, 6.283); g.fill(); } });
export function troi7(k, o) { // mây bảy sắc phủ trời (dùng được ở mọi bối cảnh ngoài trời): o {tu, den, co (bán kính vòm, 300)}
  const m = new THREE.Mesh(new THREE.SphereGeometry(o.co ?? 300, 48, 24, 0, Math.PI * 2, 0, Math.PI * 0.5), new THREE.MeshBasicMaterial({ map: may7Tex(), transparent: true, opacity: 0, side: THREE.BackSide, depthWrite: false, fog: false })); m.renderOrder = -5; k.scene.add(m); { const P = m.geometry.attributes.position, U = m.geometry.attributes.uv, R = o.co ?? 300; for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), q = Math.acos(clamp(P.getY(i) / R, 0, 1)) / Math.PI * 0.98, d = Math.hypot(x, z) || 1; U.setXY(i, 0.5 + x / d * q, 0.5 + z / d * q); } } /* trải phẳng từ đỉnh vòm: hết mép nối dọc và chùm tia ở đỉnh */
  k.capNhat.push(t => { const a = clamp((t - (o.tu ?? -9)) / 1.5, 0, 1) * clamp(((o.den ?? 1e9) - t) / 0.8, 0, 1); m.material.opacity = 0.92 * a; m.rotation.y = t * 0.01; m.visible = a > 0; });
  return m;
}
BOICANH['thong-thien'] = (k, o) => {
  const s = k.scene; const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#7a8060'; g.fillRect(0, 0, w, h); const r = rnd(83); for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(${[[96, 104, 74], [120, 122, 90], [84, 88, 64]][i % 3].join(',')},${0.25 + r() * 0.4})`; g.fillRect(r() * w, r() * h, 2 + r() * 12, 2 + r() * 8); } });
  dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(40, 40); mesh(new THREE.PlaneGeometry(600, 600), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  const TV = V(0, 0, -20), H = 70; const da = daMat('#8a8478', 0.3, 4), vang = toon(0xd8c890);
  const thap = new THREE.Group(); thap.position.copy(TV); s.add(thap);
  for (let i = 0; i < 9; i++) { const r = 4.4 - i * 0.38, h = H / 9; const m = new THREE.Mesh(new THREE.CylinderGeometry(r - 0.2, r, h, 8), da); m.position.y = h * (i + 0.5); thap.add(m); const mai = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.7, r + 0.9, 0.5, 8), vang); mai.position.y = h * (i + 1); thap.add(mai); }
  const chop = new THREE.Mesh(new THREE.ConeGeometry(1.2, 6, 8), vang); chop.position.y = H + 3; thap.add(chop);
  box(thap, 2.2, 3.2, 0.3, toon(0x5e4a34), [0, 1.6, 4.35], { outline: 0.004 }); for (const x of [-0.55, 0.55]) { box(thap, 0.98, 2.9, 0.06, toon(0x74593c), [x, 1.55, 4.52], { outline: 0.004 }); box(thap, 0.98, 0.09, 0.05, vang, [x, 2.2, 4.57], { outline: false }); box(thap, 0.98, 0.09, 0.05, vang, [x, 0.8, 4.57], { outline: false }); } /* cửa gỗ hai cánh nẹp đồng, hết mảng đen */
  const CHOP = V(0, H + 6, -20), HO = V(0, 160, -20);
  // mây bảy sắc
  const m7 = o.may7 != null ? troi7(k, { tu: o.may7 === true ? -9 : o.may7, den: o.tat }) : null;
  // bảy luồng màu
  const MAU = [[1, 0.25, 0.25], [1, 0.6, 0.2], [1, 0.9, 0.3], [0.35, 0.9, 0.45], [0.3, 0.6, 1], [0.35, 0.3, 1], [0.7, 0.35, 1]];
  // cột sáng xoáy + hố đen
  const cot = new THREE.Mesh(new THREE.CylinderGeometry(6, 6, 1, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); s.add(cot);
  const ho = new THREE.Mesh(new THREE.CircleGeometry(40, 48), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0, fog: false, side: THREE.DoubleSide })); ho.position.copy(HO); ho.rotation.x = Math.PI / 2; s.add(ho);
  // đầu + tay Cự Ma
  const xam = daMat('#3c3834', 0.5, 4); const dau = new THREE.Group(); dau.visible = false; s.add(dau);
  const so = new THREE.Mesh(new THREE.SphereGeometry(22, 24, 18), xam); so.scale.set(1, 1.15, 1); dau.add(so);
  for (const sx of [-1, 1]) { const mat = new THREE.Mesh(new THREE.SphereGeometry(3, 12, 10), new THREE.MeshBasicMaterial({ color: 0xff2a1a, fog: false })); mat.position.set(sx * 8, -6, -19); dau.add(mat); const may = new THREE.Mesh(new THREE.BoxGeometry(9, 2, 4), xam); may.position.set(sx * 8, -2, -19); may.rotation.z = sx * 0.2; dau.add(may); }
  const mieng = new THREE.Mesh(new THREE.BoxGeometry(14, 2, 3), toon(0x1a1210)); mieng.position.set(0, -18, -18); dau.add(mieng);
  { const may = new THREE.Mesh(new THREE.BoxGeometry(34, 5, 10), xam); may.position.set(0, -1, -15); dau.add(may); const ham = new THREE.Mesh(new THREE.BoxGeometry(26, 10, 18), xam); ham.position.set(0, -20, -8); dau.add(ham); for (const sx of [-1, 1]) { const sung = new THREE.Mesh(new THREE.ConeGeometry(3, 16, 8), xam); sung.position.set(sx * 14, 14, 0); sung.rotation.z = sx * -0.5; dau.add(sung); } } // mày u, hàm bạnh, sừng — bớt tròn
  dau.traverse(m => { if (m.isMesh && m.material.color && m.material.color.r > 0.9) m.material.fog = false; });
  const tay = new THREE.Group(); tay.visible = false; s.add(tay); const cang = new THREE.Mesh(new THREE.CylinderGeometry(6, 7, 70, 12), xam); cang.position.y = 35; tay.add(cang); const ban = new THREE.Mesh(new THREE.BoxGeometry(18, 14, 8), xam); tay.add(ban);
  for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.8, 14, 8), xam); f.position.set(-6 + i * 4, -10, 2); f.rotation.x = 0.6; tay.add(f); }
  // hình hạt châu trên mây
  const chauTex = canvasTex(512, 512, (g, w, h) => { g.clearRect(0, 0, w, h); const gr = g.createRadialGradient(w * 0.42, h * 0.4, 20, w / 2, h / 2, w * 0.42); gr.addColorStop(0, 'rgba(235,232,225,0.95)'); gr.addColorStop(1, 'rgba(150,145,138,0.9)'); g.fillStyle = gr; g.beginPath(); g.arc(w / 2, h / 2, w * 0.4, 0, 6.283); g.fill();
    g.strokeStyle = 'rgba(90,86,80,0.9)'; g.lineWidth = 8; for (const [x, y, r] of [[0.38, 0.42, 0.08], [0.5, 0.4, 0.1], [0.62, 0.43, 0.08], [0.45, 0.6, 0.07], [0.57, 0.6, 0.07]]) { g.beginPath(); g.arc(w * x, h * y, w * r, Math.PI, 0); g.stroke(); } });
  const hinh = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ map: chauTex, transparent: true, opacity: 0, depthWrite: false, fog: false })); hinh.position.set(0, 105, 0); hinh.renderOrder = 5; s.add(hinh);
  k.capNhat.push(t => { const tat = o.tat != null && t >= o.tat; const C = TV.clone().add(V(0, H + 2, 0));
    k.FX.emit(C, 8, [1, 0.92, 0.7], 0.25);
    if (o.mau7 != null && !tat) { const d = t - o.mau7; for (let j = 0; j < 7; j++) { const a = d - j * 0.6; if (a < 0) continue; const u = clamp(a / 0.5, 0, 1); for (let i = 0; i < 30; i++) { const y = lerp(220, H + 4, i / 29 * u); k.FX.emit(V(Math.sin(j) * 3, y, -20 + Math.cos(j) * 3), 3.5, MAU[j], 0.35 * (j === Math.min(6, Math.floor(d / 0.6)) ? 1 : 0.5)); } } }
    const c = o.cot != null && !tat ? clamp((t - o.cot) / 1.2, 0, 1) : 0; cot.visible = c > 0; if (c > 0) { const top = lerp(H + 6, 160, c); cot.scale.set(1, top - (H + 6), 1); cot.position.set(0, (top + H + 6) / 2, -20); cot.material.opacity = 0.35 + 0.1 * Math.sin(t * 9); cot.rotation.y = t * 3;
      for (let i = 0; i < 60; i++) { const y = lerp(H + 6, top, hash(i, 84)), a = hash(i, 85) * 6.283 + t * 4; k.FX.emit(V(Math.cos(a) * 6, y, -20 + Math.sin(a) * 6), 2.2, [1, 1, 1], 0.5); } }
    const hh = o.ho != null && !tat ? clamp((t - o.ho) / 1.0, 0, 1) : 0; ho.material.opacity = hh * 0.96; ho.visible = hh > 0; ho.scale.setScalar(0.2 + 0.8 * hh);
    if (hh > 0) for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283 + t * 0.8; if (Math.sin(t * 13 + i) > 0.6) k.FX.emit(HO.clone().add(V(Math.cos(a) * 40 * hh, -1, Math.sin(a) * 40 * hh)), 5, [0.95, 0.95, 1], 0.8); }
    if (o.dau && t >= o.dau[0] && t <= o.dau[1] && !tat) { dau.visible = true; const u = clamp(Math.min((t - o.dau[0]) / 1.4, (o.dau[1] - t) / 1.0), 0, 1); dau.position.set(0, lerp(185, 140, u), -8); dau.rotation.x = -0.9; } else dau.visible = false;
    if (o.tay != null && t >= o.tay && !tat) { tay.visible = true; const u = clamp((t - o.tay) / 1.2, 0, 1), v = clamp((t - o.tay - 2.6) / 1.2, 0, 1); tay.position.set(lerp(30, 0, u), lerp(170, H + 30, u) + v * 60, -20); tay.rotation.z = lerp(0.6, 0, u); if (v > 0) { cot.scale.y *= (1 - v); } } else tay.visible = false;
    const hc = o.hinh_chau ? clamp(Math.min((t - o.hinh_chau[0]) / 1.2, (o.hinh_chau[1] - t) / 0.8), 0, 1) : 0; hinh.material.opacity = hc * 0.9; hinh.visible = hc > 0; });
  nuiXa(k); return { thap: [0, 0, -20], cua: [0, -15.6], chop: [0, H + 6, -20], ho: [0, 160, -20] };
};
