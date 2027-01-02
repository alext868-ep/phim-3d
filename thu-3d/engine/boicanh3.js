// Bối cảnh kiến trúc tông môn (phiên phim-kien-truc, 02/01/2027): dùng thư viện engine/kientruc.js. Đăng ký thẳng vào BOICANH.
import { THREE, V, hash, toon, mesh, box, deg, canvasTex } from './core.js';
import { tiaSang, daMat, nhieu } from './chatlieu.js';
import { BOICANH, nuiXa, tungDep, manSuong, khoi, cay } from './boicanh.js';
import { dien, phong, lauCac, thap, dinh, baiLau, hanhLang, cauVom, bacDa, nenDai, lanCan, luHuong, denDa, coPhuon, quanTheNui, texLat, bienHieu, texTaoTinh, texBichHoa, tuongTienHien, cotDien, gheTL, denDong, maiCong, suTuDa, nhaDo, phoXa as KT_phoXa } from './kientruc.js';
const _c = {}; const giaM2 = (k, f) => _c[k] || (_c[k] = f());

// bàn thử thư viện (không dùng trong phim): hàng mẫu điện/ lầu/ tháp/ đình/ bài lâu/ cầu trên sân lát đá
BOICANH['kt-mau'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(400, 400), toon(0xffffff, texLat('#cfc8b8', 60)), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  dien(s, { vi: [0, 0, -14], gian: 7, rg: 4, sau: 3, cot: 4.4, nen: 2.2, kep: true, kieu: 'vu', ngoi: 'vang', bien: '恒岳殿', mo: true, den: true });
  lauCac(s, { vi: [-30, 0, -12], w: 10, d: 8, tang: 3, hT: 3.4, ngoi: 'luc', bien: '藏经阁' });
  thap(s, { vi: [30, 0, -14], r: 3.2, tang: 7, ngoi: 'luc' });
  dinh(s, { vi: [16, 0, 6], r: 2.4, cot: 3, ngoi: 'luc' });
  baiLau(s, { vi: [0, 0, 14], rong: 14, cao: 9, chu: '恒岳派', ngoi: 'luc' });
  phong(s, { vi: [-16, 0, 6], huong: 90, w: 8, d: 4, ngoi: 'xam' });
  hanhLang(s, [[-30, 0], [-16, -2]], {});
  cauVom(s, [8, 0, 20], [8, 0, 34], { rong: 3 });
  for (const x of [-5, 5]) { luHuong(s, [x, 0, 2], 1.4); denDa(s, [x * 1.8, 0, 6], 1.2); coPhuon(s, [x * 2.6, 0, 9], { cao: 8, chu: '恒岳' }); }
  if (o.nui !== false) quanTheNui(k, { vi: [0, 0, o.nuiZ ?? -150], cao: 90, tang: 5, ten: '恒岳' });
  nuiXa(k, { lop: [[220, 50, '#7a8aa0', 3], [300, 80, '#98a8bc', 5]] });
  return {};
};

// ---------- B25/ B47 đại điện chính Hằng Nhạc (bên trong) — giữ mặt bằng cũ: lòng điện x ±9, z −6…7, trần 7; ghế chưởng môn (0.1, 0.4, −3.8) trên bậc, ghế trưởng lão (−3.2,−1.2) (−1.2,−2.2) (1.4,−2.2); lư hương (0, −1.2)
//   sàn đá bóng + thảm đỏ giữa, cột son đai vàng (hai cột rồng cạnh ngai), trần tảo tỉnh + xà thái hoạ, vách son có cửa sổ song cao (tia nắng), bích hoạ sơn thuỷ sau ngai, tượng tổ sư lớn + hai dãy tượng tiên hiền, hai dãy ghế trưởng lão có bàn trà, đèn đồng
//   o.tuongTruoc: vách cửa son phía trước (góc máy từ ngai nhìn ra); o.toi: đêm (nến mạnh hơn, không tia nắng)
BOICANH['dai-dien'] = (k, o) => {
  const s = k.scene, son = toon(0x8a2a1e), goToi = toon(0x3a1a10), dem = /dem|chang/.test(k.gio || '') || o.toi;
  mesh(new THREE.PlaneGeometry(30, 30), toon(0xffffff, texLat('#6a645a', 9)), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  { const t = canvasTex(64, 512, (g, w, h) => { g.fillStyle = '#8a1a14'; g.fillRect(0, 0, w, h); g.fillStyle = '#d8a838'; g.fillRect(3, 0, 4, h); g.fillRect(w - 7, 0, 4, h); for (let y = 24; y < h; y += 48) { g.beginPath(); g.arc(w / 2, y, 9, 0, 7); g.fill(); } }); mesh(new THREE.PlaneGeometry(2.2, 9.6), toon(0xffffff, t), s, [0, 0.012, 2.3], { rot: [-Math.PI / 2, 0, 0], cast: false }); } // thảm đỏ từ cửa tới bậc
  // vách: son trên, ván gỗ thẫm dưới; cửa sổ song cao hai bên
  box(s, 20, 7, 0.3, son, [0, 3.5, -6.15], { outline: false }); for (const x of [-9.15, 9.15]) { box(s, 0.3, 7, 14.3, son, [x, 3.5, 0.5], { outline: false }); box(s, 0.34, 1.2, 14.3, goToi, [x, 0.6, 0.5], { outline: false }); }
  box(s, 20, 1.2, 0.34, goToi, [0, 0.6, -6.1], { outline: false });
  const soS = toon(0xffffff, null); for (const x of [-8.98, 8.98]) for (const z of [-3.5, 0.5, 4.5]) { const w = mesh(new THREE.PlaneGeometry(1.8, 1.4), new THREE.MeshBasicMaterial({ color: dem ? 0x2a3450 : 0xf2e2b8 }), s, [x, 5.3, z], { rot: [0, x < 0 ? Math.PI / 2 : -Math.PI / 2, 0], cast: false }); for (let i = 0; i <= 6; i++) box(s, 0.06, 1.4, 0.05, goToi, [x, 5.3, z - 0.9 + i * 0.3], { outline: false, cast: false }); for (const y of [4.6, 5.3, 6.0]) box(s, 0.06, 0.05, 1.8, goToi, [x, y, z], { outline: false, cast: false }); }
  if (!dem) for (const z of [-3.5, 4.5]) tiaSang(k, [-9.4, 5.6, z], [-3.2, 0, z + 1.6], 0.6, 1.5, { manh: 0.12, bui: 40 }); // tia nắng xiên qua cửa sổ trái
  // trần tảo tỉnh + xà ngang thái hoạ
  mesh(new THREE.PlaneGeometry(18.4, 13), toon(0xffffff, texTaoTinh([7, 5])), s, [0, 7.0, 0.5], { rot: [Math.PI / 2, 0, 0], cast: false });
  for (const z of [-4, -1, 2, 5]) box(s, 18.4, 0.4, 0.34, giaM2('xaNoi', () => toon(0x24506a)), [0, 6.75, z], { outline: 0.006, cast: false });
  for (const x of [-6, -3, 3, 6]) for (const z of [-4, 2]) cotDien(s, [x, 0, z], 7, 0.28, { rong: Math.abs(x) === 3 && z === -4 });
  // mặt sau: bích hoạ sơn thuỷ, biển lớn, tượng tổ sư trên bệ cao
  mesh(new THREE.PlaneGeometry(11, 4.2), toon(0xffffff, texBichHoa(5)), s, [0, 3.4, -5.98], { cast: false });
  bienHieu(s, '恒岳殿', [0, 6.15, -5.9], { w: 3.6, h: 1.0 });
  tuongTienHien(s, [0, 0.4, -5.2], { co: 1.35, seed: 1, haoQuang: true });
  // hai dãy tượng tiên hiền dọc vách (mặt quay vào lòng điện)
  for (const sx of [-1, 1]) for (let i = 0; i < 6; i++) tuongTienHien(s, [sx * 8.1, 0, -4.6 + i * 2.2], { rot: -sx * Math.PI / 2, co: 1.05, seed: i * 2 + (sx > 0 ? 1 : 0), mau: i % 2 ? 0x9a7a44 : 0xb08a40 });
  // bậc ngai: ba cấp có lan can ngắn hai bên
  box(s, 6, 0.4, 2.4, toon(0xcfc8b8), [0, 0.2, -3.6], { outline: 0.01 }); box(s, 6.6, 0.14, 2.9, toon(0xbab4a6), [0, 0.07, -3.55], { outline: 0.006 }); for (const sx of [-1, 1]) lanCan(s, [[sx * 3, 0.4, -4.8], [sx * 3, 0.4, -2.4]], { cao: 0.6 });
  gheTL(s, [0.1, 0.4, -3.8], 0, { vua: true });
  for (const [x, z, r] of [[-3.2, -1.2, 0.6], [-1.2, -2.2, 0.25], [1.4, -2.2, -0.25]]) gheTL(s, [x, 0, z], r);
  for (const sx of [-1, 1]) for (const z of [0.4, 2.0, 3.6, 5.2]) gheTL(s, [sx * 4.6, 0, z], -sx * Math.PI / 2, { ban: z < 5 }); // hai dãy ghế trưởng lão
  // lư hương giữa + đèn đồng (giữ 4 ngọn lửa cũ)
  luHuong(s, [0, 0, -1.2], 0.7); khoi(k, [0, 1.35, -1.2], { cao: 3, n: 30, co: 0.2, a: 0.3, gio: 0.1, toc: 0.25 });
  for (const [x, z] of [[-4.5, -3], [4.5, -3], [-2.5, -4.6], [2.5, -4.6], [-1.8, 6], [1.8, 6]]) { const w = denDong(s, [x, 0, z], 1.1); const pl = new THREE.PointLight(0xff9a50, dem ? 2.6 : 1.6, 7, 1.6); pl.position.copy(w).add(V(0, 0.15, 0)); s.add(pl); k.capNhat.push(t => { k.FX.emit(w, 0.05, [1, 0.75, 0.35], 0.9); k.FX.emit(w, 0.5, [1, 0.5, 0.2], 0.25 + 0.03 * Math.sin(t * 13 + x)); }); }
  // mặt trước: hàng cột hiên + xà, biển ngoài; tuongTruoc = vách cửa chấn song
  for (const x of [-7.5, -4.5, -1.6, 1.6, 4.5, 7.5]) cotDien(s, [x, 0, 6.9], 7, 0.26);
  box(s, 18.6, 0.7, 0.4, giaM2('xaNoi', () => toon(0x24506a)), [0, 6.6, 6.9], { outline: 0.006, cast: false });
  if (o.tuongTruoc) for (const x of [-6, -3.05, 0, 3.05, 6]) { const w = Math.abs(x) < 1 ? 3.2 : 2.9; mesh(new THREE.PlaneGeometry(w, 5.2), giaM2('cuaDien', () => toon(0xffffff, (() => { const t = canvasTex(128, 256, (g, W, H) => { g.fillStyle = '#5a1e14'; g.fillRect(0, 0, W, H); g.fillStyle = '#e8d4a0'; g.fillRect(10, 10, W - 20, H * 0.62); g.strokeStyle = '#6a2418'; g.lineWidth = 4; for (let i = -8; i < 16; i++) { g.beginPath(); g.moveTo(10 + i * 16, 10); g.lineTo(10 + i * 16 + 150, 170); g.stroke(); g.beginPath(); g.moveTo(W - 10 - i * 16, 10); g.lineTo(W - 10 - i * 16 - 150, 170); g.stroke(); } g.strokeStyle = '#d8a838'; g.lineWidth = 3; g.strokeRect(18, H * 0.7, W - 36, H * 0.25); }); return t; })())), s, [x, 2.6, 6.8], { rot: [0, Math.PI, 0], cast: false }); }
  if (o.tuongTruoc) box(s, 18.6, 1.9, 0.2, son, [0, 6.1, 6.95], { outline: false });
  return {};
};

// ---------- B82 trấn + đại trạch tổ Vương gia (T52) / trấn biên thuỳ phía bắc (T51–52, bc.bien) ----------
// Trục: phố chính dọc x, mặt đường |z| < 3 (lát đá, để trống cho người). Đại trạch phía bắc (z âm): cổng (0, 0, −6) có sư tử đá, sân trong z −7…−15, nhà chính mái kép z −19, hai dãy nhà ngang x ±10.
// Dãy phố: phía nam z = 7 (quay −z), phía bắc hai bên cổng x ±(17…40), z = −7. Xưởng mộc (gỗ chất, bàn bào) ở (−24, 4.5) và (26, 4.5).
// bc.phe: đại trạch thành phế tích (sau cú giậm chân) — nền, cột gãy, mái sập, bụi khói; bc.bien: trấn biên thuỳ (không đại trạch, phố thưa, tường đất thấp, cờ rách); bc.dem: đèn lồng thắp
BOICANH['tran-vuong'] = (k, o) => {
  const s = k.scene, dem = /dem|chang/.test(k.gio || '');
  mesh(new THREE.PlaneGeometry(240, 240), toon(0x8a7a5e), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  { const t = texLat('#a8a090', 1).clone(); t.needsUpdate = true; t.repeat.set(30, 1.5); mesh(new THREE.PlaneGeometry(110, 6), toon(0xffffff, t), s, [0, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); } // phố lát đá
  const cua = (x, z, huong, i) => { const ten = ['王記木坊', '王家木器', '王氏木行', '雜貨', '茶', '酒'][i % 6]; const w = 6 + (i % 3);
    const g = (i % 4 === 1 ? lauCac : phong)(s, { vi: [x, 0, z], huong, w, d: 4, h: 2.9, tang: 2, hT: 2.9, ngoi: o.bien ? 'den' : 'xam', hien: !o.bien, cu: o.bien ? 0.5 : 0.15, reu: o.bien ? 0.4 : 0, nen: 0.3, sangDen: dem, cuaSo: [-w / 3, w / 3] });
    if (!o.bien || i % 2) { const b = bienHieu(s, ten, [x + Math.sin(deg(huong)) * 2.35, 2.6, z + Math.cos(deg(huong)) * 2.35], { doc: true, w: 0.55, h: 0.42 * ten.length + 0.3, nen: '#2a1a10', rot: deg(huong) }); b.position.x += Math.cos(deg(huong)) * (w / 2 - 0.5); b.position.z -= Math.sin(deg(huong)) * (w / 2 - 0.5); }
    if (dem) for (const sx of [-1, 1]) { const p = [x + Math.sin(deg(huong)) * 2.6 + Math.cos(deg(huong)) * sx * 1.6, 2.5, z + Math.cos(deg(huong)) * 2.6 - Math.sin(deg(huong)) * sx * 1.6]; mesh(new THREE.SphereGeometry(0.22, 10, 8), toon(0xd83a22, null, { emissive: 0x8a2a10 }), s, p, { scale: [1, 1.25, 1], outline: 0.006 }); } return g; };
  let n = 0; for (let x = -42; x <= 42; x += 8.5) { if (Math.abs(x + 24) < 4.5 || Math.abs(x - 26) < 4.5) { n++; continue; } cua(x + (hash(n, 3) - 0.5), 7.2, 180, n++); } // chừa chỗ hai xưởng mộc
  for (const sx of [-1, 1]) for (let x = 18; x <= 42; x += 8.5) cua(sx * x, -7.2, 0, n++);
  if (o.bien) for (let x = -40; x <= 40; x += 8.5) cua(x + 2, -7.2, 0, n++);
  // xưởng mộc: mái che cột gỗ, gỗ chất đống, bàn bào, phôi tượng
  const go = toon(0x8a5e3c), goT = toon(0x5a3a24);
  for (const [x0, z0] of [[-24, 4.2], [26, 4.2]]) { const g = new THREE.Group(); g.position.set(x0, 0, z0); s.add(g); for (const [a, b] of [[-2.2, -0.6], [2.2, -0.6], [-2.2, 1.6], [2.2, 1.6]]) box(g, 0.14, 2.4, 0.14, goT, [a, 1.2, b], { outline: 0.004 });
    const m = maiCong(g, { w: 4.6, d: 2.4, h: 0.7, kieu: 'hiet', ngoi: 'xam', over: 0.4, lift: 0.15, sweep: 0.1, nocThu: false, vi: [0, 2.4, 0.5], xa: true }); m.position.y = 2.4;
    for (let i = 0; i < 9; i++) mesh(new THREE.CylinderGeometry(0.13, 0.14, 2.6, 8), go, g, [-1.4 + (i % 3) * 0.3, 0.14 + Math.floor(i / 3) * 0.26, 1.0], { rot: [0, 0, Math.PI / 2], outline: 0.003 }).rotation.y = Math.PI / 2;
    box(g, 1.8, 0.1, 0.45, go, [1.0, 0.78, 0.2], { outline: 0.004 }); for (const [a, b] of [[0.2, 0.02], [1.8, 0.02], [0.2, 0.38], [1.8, 0.38]]) box(g, 0.07, 0.76, 0.07, goT, [a, 0.38, b], { outline: false }); mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.9, 8), go, g, [1.6, 0.45, -0.3], { outline: 0.004 }); }
  if (!o.bien) { // đại trạch tổ: tường bao vôi mũ ngói, cổng son 3 gian, sư tử đá, sân lát đá, nhà chính mái kép, hai dãy nhà ngang, chậu cây, lư đồng
    const vo = toon(0xe6dfcf), chan = toon(0x8a8478), tuongBao = (a, b) => { const A = V(a[0], 0, a[1]), B = V(b[0], 0, b[1]), L = A.distanceTo(B), g = new THREE.Group(); g.position.copy(A).add(B).multiplyScalar(0.5); g.rotation.y = -Math.atan2(B.z - A.z, B.x - A.x); s.add(g); box(g, L, 3.2, 0.45, vo, [0, 1.6, 0], { outline: 0.006 }); box(g, L + 0.02, 0.6, 0.47, chan, [0, 0.3, 0], { outline: false }); maiCong(g, { w: L, d: 0.7, h: 0.4, kieu: 'hiet', ngoi: 'xam', over: 0.3, lift: 0.04, sweep: 0, nocThu: false, khongXiVan: true, vi: [0, 3.2, 0] }); };
    if (!o.phe) { tuongBao([-15, -6.2], [-3.4, -6.2]); tuongBao([3.4, -6.2], [15, -6.2]); tuongBao([-15, -6.2], [-15, -28]); tuongBao([15, -6.2], [15, -28]); tuongBao([-15, -28], [15, -28]);
      baiLau(s, { vi: [0, 0, -6.2], rong: 7, cao: 6.2, chu: '王府', ngoi: 'xam', gian: 3 }); for (const sx of [-1, 1]) suTuDa(s, [sx * 4.4, 0, -4.6], { cai: sx < 0 });
      { const t = texLat('#b8b2a4', 1).clone(); t.needsUpdate = true; t.repeat.set(8, 6); mesh(new THREE.PlaneGeometry(29.5, 21.5), toon(0xffffff, t), s, [0, 0.02, -17], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
      dien(s, { vi: [0, 0, -22.5], gian: 7, rg: 2.8, sau: 2, cot: 3.6, nen: 0.9, kep: true, kieu: 'hiet', ngoi: 'xam', bien: '王氏宗祠', den: dem, sang: dem });
      for (const sx of [-1, 1]) phong(s, { vi: [sx * 10.5, 0, -15], huong: -sx * 90, w: 10, d: 4.2, h: 3, ngoi: 'xam', hien: true, nen: 0.45, sangDen: dem });
      luHuong(s, [0, 0, -13], 0.9); for (const sx of [-1, 1]) { denDa(s, [sx * 3.2, 0, -10], 1.1, { sang: dem }); cay(s, [sx * 6.5, 0, -10.5], 1.3, 60 + sx); }
    } else { // phế tích sau cú giậm chân: mọi thứ sập, bụi khói bốc
      for (const [x, z, w, d, h] of [[0, -22, 20, 7, 5], [-10.5, -15, 10, 4, 3], [10.5, -15, 10, 4, 3], [-9, -6.5, 11, 1.2, 2.5], [9, -6.5, 11, 1.2, 2.5], [0, -28, 28, 1.2, 2.5]]) nhaDo(s, { vi: [x, 0, z], w, d, h, seed: Math.round(x * 3 + z), mai: 0.9, reu: 0 });
      for (const sx of [-1, 1]) suTuDa(s, [sx * 4.4, 0, -4.6], { cai: sx < 0, rot: sx * 0.6 }).rotation.z = sx * 0.4;
      k.capNhat.push(t => { for (let i = 0; i < 40; i++) { const ph = (t * 0.15 + hash(i, 7)) % 1; k.DUST.emit(V((hash(i, 8) - 0.5) * 30, 0.5 + ph * 8, -8 - hash(i, 9) * 22), 2 + ph * 4, [0.55, 0.5, 0.44], 0.45 * (1 - ph)); } }); }
  } else { for (let i = 0; i < 6; i++) { const x = -30 + i * 12; coPhuon(s, [x, 0, (i % 2 ? 3.6 : -3.6)], { cao: 5, mau: '#5a4a3a', chu: '邊' }); } } // trấn biên: cờ bạc màu
  for (let i = 0; i < 24; i++) { const a = hash(i, 11) * 6.283, R = 48 + hash(i, 12) * 30; if (hash(i, 13) < 0.5) cay(s, [Math.cos(a) * R, 0, Math.sin(a) * R], 1.6 + hash(i, 14), i + 300); else tungDep(s, Math.cos(a) * R, Math.sin(a) * R, 1.4 + hash(i, 14), i + 310); }
  for (let i = 0; i < 16; i++) { const x = -60 + i * 8, z = (i % 2 ? 1 : -1) * (20 + hash(i, 21) * 10); phong(s, { vi: [x, 0, z], huong: z > 0 ? 180 : 0, w: 7, d: 4, h: 2.8, ngoi: o.bien ? 'den' : 'xam', xa: true, nen: 0.3 }); } // mái nhà trấn phía sau
  KT_phoXa(k, { r0: 48, r1: 85, n: 50, seed: 17, ngoi: o.bien ? 'den' : undefined, cay: (g, x, z, c, sd) => sd % 2 ? tungDep(g, x, z, c, sd) : cay(g, [x, 0, z], c, sd) }); // K11
  nuiXa(k, { lop: [[120, 30, o.bien ? '#6a707a' : '#7a8aa0', 3], [170, 50, o.bien ? '#8a9098' : '#98a8bc', 5]] });
  return { cong: [0, 0, -6], duong: [0, 0, 0], san: [0, 0, -12] };
};

// ---------- B83 thạch phủ khoét trong vách cốc (T54–56): phòng đá ~7×5 m cao 3 (o.lon: 10×7 cao 4), cửa hang ở +z, lối sáng xám; giường đá (−1.6, −1.2), bàn đá (1.4, −0.6), hốc vách; o.dom = số đốm sáng xanh lơ lửng (hạt gạo), o.bang = hang cũ phủ băng ----------
BOICANH['thach-phu'] = (k, o) => {
  const s = k.scene, L = o.lon ? 1.4 : 1, W = 7 * L, D = 5 * L, H = 3 * (o.lon ? 1.33 : 1);
  const da = daMat(o.bang ? '#8aa4b8' : '#6e665a', o.bang ? 0 : 0.25, 3), da2 = daMat(o.bang ? '#a8c4d8' : '#7e766a', 0.15, 2);
  mesh(new THREE.PlaneGeometry(W, D), da2, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  // vách khoét: mặt phẳng lồi lõm vết đục (vân dọc), trần vòm thấp
  const vach = (w, h, pos, rot) => { const g = new THREE.PlaneGeometry(w, h, Math.round(w * 6), Math.round(h * 6)), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, 0.05 * Math.sin(P.getX(i) * 9 + P.getY(i) * 0.7) + 0.08 * nhieu(P.getX(i) * 0.8, P.getY(i) * 0.8, pos[0] + pos[2])); g.computeVertexNormals(); const m = mesh(g, da, s, pos, { rot, cast: false }); m.material.side = THREE.DoubleSide; return m; };
  vach(W, H, [0, H / 2, -D / 2], [0, 0, 0]); vach(D, H, [-W / 2, H / 2, 0], [0, Math.PI / 2, 0]); vach(D, H, [W / 2, H / 2, 0], [0, -Math.PI / 2, 0]);
  for (const x of [-W / 2, W / 4]) vach(W / 2 - 0.8, H, [x < 0 ? -W / 4 - 0.4 : W / 4 + 0.4, H / 2, D / 2], [0, Math.PI, 0]); vach(1.6, H - 2.2, [0, H - (H - 2.2) / 2, D / 2], [0, Math.PI, 0]); // vách trước chừa cửa 1,6×2,2
  vach(W, D, [0, H, 0], [Math.PI / 2, 0, 0]); // trần đá đục
  box(s, 1.2, 0.55, 2.2, da2, [-W / 2 + 0.9, 0.27, -D / 2 + 1.4], { outline: 0.008 }); box(s, 0.9, 0.5, 0.9, da2, [1.4 * L, 0.25, -0.6 * L], { outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.25, 0.28, 0.4, 10), da2, s, [1.4 * L - 0.9, 0.2, -0.6 * L], { outline: 0.006 }); // giường, bàn, đôn đá
  for (const x of [-1.2, 1.2]) { box(s, 0.8, 0.55, 0.3, toon(0x3e372e), [x * L, 1.6, -D / 2 + 0.1], { outline: false, cast: false }); box(s, 0.96, 0.08, 0.36, da2, [x * L, 1.29, -D / 2 + 0.14], { outline: 0.004 }); } // hốc vách (đặt ngọc giản/ hồ lô)
  const ngoai = new THREE.SpotLight(o.bang ? 0xc8dcff : 0xd8dce4, 6, 12, 0.5, 0.7, 1.4); ngoai.position.set(0, 1.9, D / 2 + 2.5); ngoai.target.position.set(0, 0, 0); ngoai.castShadow = true; s.add(ngoai); s.add(ngoai.target);
  mesh(new THREE.PlaneGeometry(1.6, 2.2), new THREE.MeshBasicMaterial({ color: o.bang ? 0xdce8f4 : 0xb8bcc2 }), s, [0, 1.1, D / 2 + 0.6], { rot: [0, Math.PI, 0], cast: false }); // lối sáng ngoài cửa
  tiaSang(k, [0, 2.0, D / 2 + 0.5], [0, 0, D / 2 - 2.2], 0.6, 1.0, { manh: 0.1, bui: 30, mau: 0xd8e0ea });
  const dom = o.dom || 0; for (let i = 0; i < dom; i++) { const p = V((i - (dom - 1) / 2) * 0.6, 1.7, -0.6); const pl = new THREE.PointLight(0x70ff9a, 1.4, 4, 1.6); pl.position.copy(p); s.add(pl); k.capNhat.push(t => { const q = p.clone().add(V(0, Math.sin(t * 1.3 + i) * 0.06, 0)); k.FX.emit(q, 0.16, [0.6, 1, 0.7], 1); k.FX.emit(q, 0.7, [0.3, 0.9, 0.5], 0.35); }); }
  if (!dom) { const pl = new THREE.PointLight(0x7ab0ff, 0.8, 6, 1.6); pl.position.set(0, 2.2, 0); s.add(pl); }
  return { cua: [0, 0, D / 2], giuong: [-W / 2 + 0.9, 0.55, -D / 2 + 1.4], ban: [1.4 * L, 0.5, -0.6 * L] };
};

// ---------- tàng kinh các cổ (T53 minh hoạ): lòng lầu sách siêu đại phái — cao 11 m, hai dãy kệ sách khổng lồ nhiều tầng có lan can, thang, tia sáng xiên từ cửa sổ cao; kệ gần trống, chỉ còn vài cuốn "極" (o.day: kệ đầy) ----------
BOICANH['tang-kinh'] = (k, o) => {
  const s = k.scene, H = 11; mesh(new THREE.PlaneGeometry(30, 40), toon(0xffffff, texLat('#5a544c', 8)), s, [0, 0, -8], { rot: [-Math.PI / 2, 0, 0], cast: false });
  box(s, 16, H, 0.4, toon(0x6a241a), [0, H / 2, -24], { outline: false }); for (const sx of [-1, 1]) box(s, 0.4, H, 30, toon(0x6a241a), [sx * 8, H / 2, -9], { outline: false });
  mesh(new THREE.PlaneGeometry(16, 30), toon(0xffffff, texTaoTinh([5, 9])), s, [0, H, -9], { rot: [Math.PI / 2, 0, 0], cast: false });
  for (const sx of [-1, 1]) for (let i = 0; i < 6; i++) cotDien(s, [sx * 4.5, 0, -21 + i * 4], H, 0.26);
  for (const sx of [-1, 1]) for (const z of [-19, -11, -3]) { const l = new THREE.PointLight(0xffbe78, 2.4, 9, 1.5); l.position.set(sx * 5.4, 3.0, z); s.add(l); }
  const goK = toon(0x4a2014), sach = [0x8a6a3a, 0x5a4a3a, 0x6a3a2a, 0x3a4a5a, 0x7a7050];
  for (const sx of [-1, 1]) for (let i = 0; i < 6; i++) { const z = -21 + i * 4 + 2; const g = new THREE.Group(); g.position.set(sx * 6.8, 0, z); g.rotation.y = -sx * Math.PI / 2; s.add(g); // kệ cao 9 m, 6 tầng
    for (const x of [-1.7, 1.7]) box(g, 0.14, 9, 0.9, goK, [x, 4.5, 0], { outline: 0.006 }); for (let t = 0; t <= 6; t++) box(g, 3.5, 0.08, 0.9, goK, [0, 0.3 + t * 1.45, 0], { outline: false }); box(g, 3.5, 9, 0.06, toon(0x2a140c), [0, 4.5, -0.44], { outline: false });
    for (let t = 0; t < 6; t++) { const con = o.day ? 14 : (hash(i * 7 + t, sx + 3) < 0.18 ? 1 + Math.floor(hash(i, t) * 3) : 0); for (let q = 0; q < con; q++) { const x = -1.5 + (o.day ? q * 0.22 : hash(q, i + t) * 2.8); box(g, 0.14, 0.9 + hash(q, t) * 0.3, 0.55, toon(sach[(q + t) % 5]), [x, 0.34 + t * 1.45 + 0.48, 0.05], { rot: [0, 0, o.day ? 0 : (hash(q, t * 3) - 0.5) * 0.5], outline: 0.003 }); } } }
  for (const sx of [-1, 1]) { box(s, 1.2, 0.12, 30, goK, [sx * 5.6, 5.0, -9], { outline: 0.006 }); lanCan(s, [[sx * 5.05, 5.06, 5.5], [sx * 5.05, 5.06, -23.5]], { mau: 0x8a2a1e, cao: 0.8 }); } // hành lang tầng hai
  for (const sx of [-1, 1]) { const g = new THREE.Group(); g.position.set(sx * 5.9, 0, -6); g.rotation.z = sx * 0.12; s.add(g); for (const z of [-0.3, 0.3]) box(g, 0.06, 7, 0.06, goK, [0, 3.5, z], { outline: false }); for (let i = 0; i < 18; i++) box(g, 0.06, 0.05, 0.6, goK, [0, 0.3 + i * 0.38, 0], { outline: false }); } // thang
  const bia = canvasTex(256, 64, (g, w, h) => { g.fillStyle = '#6a5a3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#2a2018'; g.font = 'bold 40px serif'; g.textAlign = 'center'; g.fillText('極 ○ ○', w / 2, 46); });
  for (const [x, y, z] of [[-6.3, 3.3, -11], [6.3, 6.2, -3]]) { const b = mesh(new THREE.BoxGeometry(0.12, 0.35, 0.8), toon(0xffffff, bia), s, [x, y, z], { outline: 0.004 }); } // cuốn "Cực" còn sót
  { const g = new THREE.Group(); g.position.set(0, 0, -23.3); s.add(g); for (const x of [-4.5, -1.5, 1.5, 4.5]) box(g, 0.16, 7.5, 0.9, goK, [x, 3.75, 0], { outline: 0.006 }); for (let t = 0; t <= 5; t++) box(g, 9.2, 0.08, 0.9, goK, [0, 0.3 + t * 1.45, 0], { outline: false }); for (let q = 0; q < 6; q++) box(g, 0.16, 1.0, 0.55, toon(sach[q % 5]), [-4 + hash(q, 41) * 8, 0.36 + Math.floor(hash(q, 42) * 5) * 1.45 + 0.5, 0.05], { rot: [0, 0, (hash(q, 43) - 0.5) * 0.6], outline: 0.003 }); } // kệ lớn vách sau
  bienHieu(s, '藏經閣', [0, 9.0, -23.7], { w: 4.2, h: 1.2 });
  if (o.an) { const g = new THREE.Group(); g.position.set(0, 0, -1); s.add(g); const go2 = toon(0x3a1a10); box(g, 1.6, 0.08, 0.8, goK, [0, 1.1, 0], { outline: 0.006 }); for (const [x, z] of [[-0.72, -0.32], [0.72, -0.32], [-0.72, 0.32], [0.72, 0.32]]) box(g, 0.08, 1.06, 0.08, go2, [x, 0.53, z], { outline: false }); box(g, 1.5, 0.06, 0.7, go2, [0, 0.18, 0], { outline: false }); mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.1, 10), toon(0x7a5a2a), g, [0.6, 1.19, -0.25], { outline: false }); const pl = new THREE.PointLight(0xffb060, 4, 7, 1.5); pl.position.set(0.6, 1.45, -0.25); g.add(pl); const w = V(0.6, 1.3, -1.25); k.capNhat.push(t => { k.FX.emit(w, 0.04, [1, 0.8, 0.4], 0.9); k.FX.emit(w, 0.22, [1, 0.55, 0.2], 0.3 + 0.03 * Math.sin(t * 13)); }); } // bc.an: án thư giữa lối (sách đặt lên y ≈ 1,2), đèn dầu nhỏ
  for (const z of [-18, -10, -2]) tiaSang(k, [-8.4, 9.5, z], [-1, 0, z + 3], 0.8, 2.2, { manh: 0.1, bui: 60, mau: 0xffe6b8 });
  k.capNhat.push(t => { for (let i = 0; i < 80; i++) k.DUST.emit(V((hash(i, 1) - 0.5) * 12, 1 + hash(i, 2) * 9 + Math.sin(t * 0.3 + i) * 0.2, -22 + hash(i, 3) * 26), 0.05, [1, 0.95, 0.82], 0.5); });
  const pl = new THREE.PointLight(0xffc880, 2.2, 20, 1.5); pl.position.set(0, 6, -12); s.add(pl); if (/dem|chang/.test(k.gio || '')) { s.add(new THREE.AmbientLight(0x7a5a40, 0.9)); for (const z of [-15, -5]) { const l = new THREE.PointLight(0xffb070, 3, 14, 1.4); l.position.set(0, 4, z); s.add(l); } } // đêm: đèn lồng trong lầu sách
  return {};
};
