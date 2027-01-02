// Bối cảnh kiến trúc tông môn (phiên phim-kien-truc, 02/01/2027): dùng thư viện engine/kientruc.js. Đăng ký thẳng vào BOICANH.
import { THREE, V, hash, rnd, toon, mesh, box, deg, canvasTex } from './core.js';
import { tiaSang, daMat, nhieu, daKhoi } from './chatlieu.js';
import { BOICANH, nuiXa, tungDep, manSuong, khoi, cay } from './boicanh.js';
import { dien, phong, lauCac, thap, dinh, baiLau, hanhLang, cauVom, bacDa, nenDai, lanCan, luHuong, denDa, coPhuon, quanTheNui, texLat, bienHieu, texTaoTinh, texBichHoa, tuongTienHien, cotDien, gheTL, denDong, maiCong, suTuDa, nhaDo, phoXa as KT_phoXa, nuiDa, phoiCanhXa, mT as KT_mT, mT, matVach, cotPhong, maiChop } from './kientruc.js';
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
  bienHieu(s, o.bien || '恒岳殿', [0, 6.15, -5.9], { w: 3.6, h: 1.0 }); // bc.bien: tên điện (vd '玄道殿' đại điện Huyền Đạo Tông)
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
  const da = daMat(o.bang ? '#8aa4b8' : o.tho ? '#7a6a5a' : '#6e665a', o.bang || o.tho ? 0 : 0.25, 3), tho = o.tho ? 1.5 : 1, da2 = daMat(o.bang ? '#a8c4d8' : '#7e766a', 0.15, 2);
  mesh(new THREE.PlaneGeometry(W, D), da2, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  // vách khoét: mặt phẳng lồi lõm vết đục (vân dọc), trần vòm thấp
  const vach = (w, h, pos, rot) => { const g = new THREE.PlaneGeometry(w, h, Math.round(w * 6), Math.round(h * 6)), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, (0.05 * Math.sin(P.getX(i) * 9 + P.getY(i) * 0.7) + 0.08 * nhieu(P.getX(i) * 0.8, P.getY(i) * 0.8, pos[0] + pos[2])) * tho); g.computeVertexNormals(); const m = mesh(g, da, s, pos, { rot, cast: false }); m.material.side = THREE.DoubleSide; return m; };
  vach(W, H, [0, H / 2, -D / 2], [0, 0, 0]); vach(D, H, [-W / 2, H / 2, 0], [0, Math.PI / 2, 0]); vach(D, H, [W / 2, H / 2, 0], [0, -Math.PI / 2, 0]);
  for (const x of [-W / 2, W / 4]) vach(W / 2 - 0.8, H, [x < 0 ? -W / 4 - 0.4 : W / 4 + 0.4, H / 2, D / 2], [0, Math.PI, 0]); vach(1.6, H - 2.2, [0, H - (H - 2.2) / 2, D / 2], [0, Math.PI, 0]); // vách trước chừa cửa 1,6×2,2
  for (const [x, z] of [[-W / 2, -D / 2], [W / 2, -D / 2], [-W / 2, D / 2], [W / 2, D / 2]]) mesh(new THREE.CylinderGeometry(0.42, 0.55, H + 0.2, 9), da, s, [x, H / 2, z], { cast: false }); // trụ đá góc che khe nối vách
  vach(W + 0.8, D + 0.8, [0, H - 0.05, 0], [Math.PI / 2, 0, 0]); // trần đá đục (rộng hơn phòng, gối lên mép vách → không lọt trời)
  box(s, 1.2, 0.55, 2.2, da2, [-W / 2 + 0.9, 0.27, -D / 2 + 1.4], { outline: 0.008 }); box(s, 0.9, 0.5, 0.9, da2, [1.4 * L, 0.25, -0.6 * L], { outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.25, 0.28, 0.4, 10), da2, s, [1.4 * L - 0.9, 0.2, -0.6 * L], { outline: 0.006 }); // giường, bàn, đôn đá
  for (const x of [-1.2, 1.2]) { box(s, 0.8, 0.55, 0.3, toon(0x3e372e), [x * L, 1.6, -D / 2 + 0.1], { outline: false, cast: false }); box(s, 0.96, 0.08, 0.36, da2, [x * L, 1.29, -D / 2 + 0.14], { outline: 0.004 }); } // hốc vách (đặt ngọc giản/ hồ lô)
  const ngoai = new THREE.SpotLight(o.bang ? 0xc8dcff : 0xd8dce4, 6, 12, 0.5, 0.7, 1.4); ngoai.position.set(0, 1.9, D / 2 + 2.5); ngoai.target.position.set(0, 0, 0); ngoai.castShadow = true; s.add(ngoai); s.add(ngoai.target);
  mesh(new THREE.PlaneGeometry(1.6, 2.2), new THREE.MeshBasicMaterial({ color: o.bang ? 0xdce8f4 : 0xb8bcc2 }), s, [0, 1.1, D / 2 + 0.6], { rot: [0, Math.PI, 0], cast: false }); // lối sáng ngoài cửa
  tiaSang(k, [0, 2.0, D / 2 + 0.5], [0, 0, D / 2 - 2.2], 0.6, 1.0, { manh: 0.1, bui: 30, mau: 0xd8e0ea });
  if (o.cuaTren) { mesh(new THREE.PlaneGeometry(1.0, 0.7), new THREE.MeshBasicMaterial({ color: 0xe8e0d0 }), s, [-W / 2 + 0.12, H - 0.75, -0.4], { rot: [0, Math.PI / 2, 0], cast: false }); tiaSang(k, [-W / 2 - 0.3, H - 0.6, -0.4], [0.6, 0, 0.2], 0.4, 0.9, { manh: 0.14, bui: 40, mau: 0xf0e6d0 }); const sp = new THREE.SpotLight(0xf0e0c0, 7, 10, 0.4, 0.6, 1.4); sp.position.set(-W / 2 - 0.2, H - 0.6, -0.4); sp.target.position.set(0.6, 0, 0.2); s.add(sp); s.add(sp.target); } // bc.cuaTren: cửa sáng trên vách trái, tia nắng xiên xuống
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
    if (o.ngoc) { const ng = new THREE.InstancedMesh(new THREE.BoxGeometry(0.05, 0.22, 0.28), new THREE.MeshStandardMaterial({ color: 0x6fae8a, roughness: 0.35, emissive: 0x0a2a1a }), 6 * 22), O = new THREE.Object3D(); let q = 0; for (let t = 0; t < 6; t++) for (let j = 0; j < 22; j++) { O.position.set(-1.6 + j * 0.15, 0.3 + t * 1.45 + 0.15, 0.05); O.rotation.set(0, 0, (hash(j, t + i) - 0.5) * 0.15); O.updateMatrix(); ng.setMatrixAt(q++, O.matrix); } g.add(ng); } // bc.ngoc: mấy trăm ngọc giản xếp kệ
    for (let t = 0; t < 6; t++) { const con = o.ngoc ? 0 : o.day ? 14 : (hash(i * 7 + t, sx + 3) < 0.18 ? 1 + Math.floor(hash(i, t) * 3) : 0); for (let q = 0; q < con; q++) { const x = -1.5 + (o.day ? q * 0.22 : hash(q, i + t) * 2.8); box(g, 0.14, 0.9 + hash(q, t) * 0.3, 0.55, toon(sach[(q + t) % 5]), [x, 0.34 + t * 1.45 + 0.48, 0.05], { rot: [0, 0, o.day ? 0 : (hash(q, t * 3) - 0.5) * 0.5], outline: 0.003 }); } } }
  for (const sx of [-1, 1]) { box(s, 1.2, 0.12, 30, goK, [sx * 5.6, 5.0, -9], { outline: 0.006 }); lanCan(s, [[sx * 5.05, 5.06, 5.5], [sx * 5.05, 5.06, -23.5]], { mau: 0x8a2a1e, cao: 0.8 }); } // hành lang tầng hai
  for (const sx of [-1, 1]) { const g = new THREE.Group(); g.position.set(sx * 5.9, 0, -6); g.rotation.z = sx * 0.12; s.add(g); for (const z of [-0.3, 0.3]) box(g, 0.06, 7, 0.06, goK, [0, 3.5, z], { outline: false }); for (let i = 0; i < 18; i++) box(g, 0.06, 0.05, 0.6, goK, [0, 0.3 + i * 0.38, 0], { outline: false }); } // thang
  const bia = canvasTex(256, 64, (g, w, h) => { g.fillStyle = '#6a5a3a'; g.fillRect(0, 0, w, h); g.fillStyle = '#2a2018'; g.font = 'bold 40px serif'; g.textAlign = 'center'; g.fillText('極 ○ ○', w / 2, 46); });
  for (const [x, y, z] of [[-6.3, 3.3, -11], [6.3, 6.2, -3]]) { const b = mesh(new THREE.BoxGeometry(0.12, 0.35, 0.8), toon(0xffffff, bia), s, [x, y, z], { outline: 0.004 }); } // cuốn "Cực" còn sót
  { const g = new THREE.Group(); g.position.set(0, 0, -23.3); s.add(g); for (const x of [-4.5, -1.5, 1.5, 4.5]) box(g, 0.16, 7.5, 0.9, goK, [x, 3.75, 0], { outline: 0.006 }); for (let t = 0; t <= 5; t++) box(g, 9.2, 0.08, 0.9, goK, [0, 0.3 + t * 1.45, 0], { outline: false }); for (let q = 0; q < 6; q++) box(g, 0.16, 1.0, 0.55, toon(sach[q % 5]), [-4 + hash(q, 41) * 8, 0.36 + Math.floor(hash(q, 42) * 5) * 1.45 + 0.5, 0.05], { rot: [0, 0, (hash(q, 43) - 0.5) * 0.6], outline: 0.003 }); } // kệ lớn vách sau
  bienHieu(s, '藏經閣', [0, 9.0, -23.7], { w: 4.2, h: 1.2 });
  if (o.lo) { const n = o.lo === true ? 12 : o.lo, L = []; for (let i = 0; i < n; i++) { const m = mesh(new THREE.BoxGeometry(0.08, 0.34, 0.42), new THREE.MeshBasicMaterial({ color: [0x9affd0, 0xffe08a, 0xb8a0ff, 0x9ad8ff][i % 4] }), s, [0, 0, 0], { cast: false }); L.push(m); }
    k.capNhat.push(t => L.forEach((m, i) => { const a = i / n * 6.283 + t * 0.15; m.position.set(Math.cos(a) * 3.2, 6.6 + Math.sin(t * 0.8 + i) * 0.25, -11 + Math.sin(a) * 3.2); m.rotation.y = -a + t * 0.3; k.FX.emit(m.position, 0.5, [0.7, 1, 0.85], 0.25); })); const pl = new THREE.PointLight(0xa0ffd8, 3, 12, 1.5); pl.position.set(0, 6.6, -11); s.add(pl); } // bc.lo: tầng hai — ngọc giản lơ lửng xoay vòng, toả sáng
  if (o.an) { const g = new THREE.Group(); g.position.set(0, 0, -1); s.add(g); const go2 = toon(0x3a1a10); box(g, 1.6, 0.08, 0.8, goK, [0, 1.1, 0], { outline: 0.006 }); for (const [x, z] of [[-0.72, -0.32], [0.72, -0.32], [-0.72, 0.32], [0.72, 0.32]]) box(g, 0.08, 1.06, 0.08, go2, [x, 0.53, z], { outline: false }); box(g, 1.5, 0.06, 0.7, go2, [0, 0.18, 0], { outline: false }); mesh(new THREE.CylinderGeometry(0.06, 0.08, 0.1, 10), toon(0x7a5a2a), g, [0.6, 1.19, -0.25], { outline: false }); const pl = new THREE.PointLight(0xffb060, 4, 7, 1.5); pl.position.set(0.6, 1.45, -0.25); g.add(pl); const w = V(0.6, 1.3, -1.25); k.capNhat.push(t => { k.FX.emit(w, 0.04, [1, 0.8, 0.4], 0.9); k.FX.emit(w, 0.22, [1, 0.55, 0.2], 0.3 + 0.03 * Math.sin(t * 13)); }); } // bc.an: án thư giữa lối (sách đặt lên y ≈ 1,2), đèn dầu nhỏ
  for (const z of [-18, -10, -2]) tiaSang(k, [-8.4, 9.5, z], [-1, 0, z + 3], 0.8, 2.2, { manh: 0.1, bui: 60, mau: 0xffe6b8 });
  k.capNhat.push(t => { for (let i = 0; i < 80; i++) k.DUST.emit(V((hash(i, 1) - 0.5) * 12, 1 + hash(i, 2) * 9 + Math.sin(t * 0.3 + i) * 0.2, -22 + hash(i, 3) * 26), 0.05, [1, 0.95, 0.82], 0.5); });
  const pl = new THREE.PointLight(0xffc880, 2.2, 20, 1.5); pl.position.set(0, 6, -12); s.add(pl); if (/dem|chang/.test(k.gio || '')) { s.add(new THREE.AmbientLight(0x7a5a40, 0.9)); for (const z of [-15, -5]) { const l = new THREE.PointLight(0xffb070, 3, 14, 1.4); l.position.set(0, 4, z); s.add(l); } } // đêm: đèn lồng trong lầu sách
  return {};
};

// ---------- B86 ngoài Quyết Minh cốc (T57–60) ----------
// Trục: miệng cốc ở −z. Hai núi cao tâm x ±19 z −42 kẹp lối nhỏ |x| < 3 chạy z −22 → −58; cuối lối trận bát giác khắc đá tâm (0, 0.05, −62) bán kính 7.
// Đồi thấp trống cho người đứng: z −18 … 18, |x| < 30. Thị trấn lều sạp: z 28 … 60 (phố chính dọc z, |x| < 3 để trống). Quyết Minh cốc (vành núi hình hồ lô, sương trong lòng) sau miệng: tâm z −100 và −160.
// bc.tran: [[t, mức 0..1], …] trận sáng; bc.pho:false bỏ thị trấn; bc.nguoi: số bóng tu sĩ đứng rải trên đồi (quần chúng qua CHO_NGUOI do shot tự thêm)
BOICANH['ngoai-coc'] = (k, o) => {
  const s = k.scene; // bc.tran_vi [x, z] + bc.tran_r: đặt bàn trận đá khắc đúng chỗ hiệu ứng trận của shot (T57/T58: [0, −8], r 3,6) — hai núi canh miệng đứng sau lưng trận, lối nhỏ từ trận vào khe núi, vành núi hồ lô lùi sau
  const GAN = !!o.tran_vi, TX0 = GAN ? o.tran_vi[0] : 0, TZ0 = GAN ? o.tran_vi[1] : -62, RT0 = o.tran_r ?? 7, NZ = GAN ? TZ0 - RT0 - 9 : -42, NX = GAN ? RT0 + 14 : 19, LZ0 = GAN ? TZ0 - RT0 : -19, LZ1 = GAN ? TZ0 - RT0 - 40 : -61, HZ = GAN ? [TZ0 - 52, TZ0 - 115] : [-100, -165];
  { const g = new THREE.PlaneGeometry(260, 260, 90, 90), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = -y; let h = 1.6 * Math.sin(x * 0.045 + 1.3) * Math.cos(z * 0.05) + 0.8 * Math.sin(x * 0.11 + z * 0.07); h *= Math.min(1, Math.max(0, (Math.hypot(x, z - 0) - 14) / 25)); if (Math.abs(x) < 4 && z < LZ0 + 1) h = 0; if (GAN && Math.hypot(x - TX0, z - TZ0) < RT0 + 14) h *= 0.2; P.setZ(i, h); } g.computeVertexNormals();
    const co = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#6a7a48'; c.fillRect(0, 0, w, h); const r = rnd(41); for (let i = 0; i < 3200; i++) { c.fillStyle = `rgba(${[[88, 104, 58], [120, 122, 78], [70, 84, 48], [138, 124, 88]][i % 4].join(',')},${0.2 + r() * 0.3})`; c.fillRect(r() * w, r() * h, 2 + r() * 6, 1 + r() * 3); } }); co.wrapS = co.wrapT = THREE.RepeatWrapping; co.repeat.set(40, 40);
    mesh(g, toon(0xffffff, co), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  { const t = texLat('#b8b0a0', 1).clone(); t.needsUpdate = true; t.repeat.set(1.5, 14); mesh(new THREE.PlaneGeometry(5.5, LZ0 - LZ1), toon(0xffffff, t), s, [TX0, 0.03, (LZ0 + LZ1) / 2], { rot: [-Math.PI / 2, 0, 0], cast: false }); } // lối nhỏ lát đá
  // hai núi canh miệng cốc + vành núi hồ lô
  for (const sx of [-1, 1]) nuiDa(s, [TX0 + sx * NX, 0, NZ], { r: GAN ? 8 : 10, h: 62, seed: 30 + sx, mau: 0x6e7466, co: 0x56704a, n: GAN ? 4 : 6, tung: 3 }).userData.tung?.forEach(([x, y, z, c]) => tungDep(s, x, z, c, Math.round(x + z)).position.y = y);
  const hoLo = [[TX0, HZ[0], 30], [TX0, HZ[1], 46]]; for (const [cx, cz, R] of hoLo) for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const x = cx + Math.cos(a) * R, z = cz + Math.sin(a) * R; if (z > HZ[0] + 30 && Math.abs(x - TX0) < 20) continue; phoiCanhXa(k, nuiDa(s, [x, 0, z], { r: 9 + hash(i, cz) * 5, h: 40 + hash(i, cz + 1) * 30, seed: i + cz, mau: 0x6a7266, co: 0x526c48, n: 5, xa: true }), 0.3); }
  if (k.DUST) { const mau = /dem/.test(k.gio || '') ? [0.3, 0.35, 0.5] : [0.9, 0.92, 0.95]; const M = []; for (const [cx, cz, R] of hoLo) for (let i = 0; i < 40; i++) { const a = hash(i, cz) * 6.283, r = Math.sqrt(hash(i, cz + 2)) * R * 0.85; M.push([cx + Math.cos(a) * r, 6 + hash(i, cz + 3) * 14, cz + Math.sin(a) * r, 14 + hash(i, cz + 4) * 10]); } k.capNhat.push(t => { for (const [x, y, z, c] of M) k.DUST.emit(V(x + Math.sin(t * 0.07 + z) * 3, y, z), c, mau, 0.42); }); } // sương phủ lòng cốc
  // trận bát giác khắc đá cuối lối
  const TT = V(TX0, 0.05, TZ0), RT = RT0;
  const texTran = (sang) => canvasTex(1024, 1024, (c, w, h) => { const cx = w / 2, cy = h / 2; if (!sang) { c.fillStyle = '#7e786c'; c.fillRect(0, 0, w, h); } else c.clearRect(0, 0, w, h);
    const net = sang ? 'rgba(160,255,220,0.95)' : 'rgba(40,36,30,0.85)'; c.strokeStyle = net; c.fillStyle = net;
    const bat = (r, lw) => { c.lineWidth = lw; c.beginPath(); for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI * 2 + Math.PI / 8; const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); };
    bat(500, 14); bat(470, 4); bat(330, 8); bat(300, 3); bat(150, 6); c.lineWidth = 5; c.beginPath(); c.arc(cx, cy, 90, 0, 7); c.stroke();
    c.font = 'bold 86px serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; const QUE = '☰☱☲☳☴☵☶☷'; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; c.save(); c.translate(cx + Math.cos(a) * 400, cy + Math.sin(a) * 400); c.rotate(a + Math.PI / 2); c.fillText(QUE[i], 0, 0); c.restore(); c.save(); c.translate(cx + Math.cos(a) * 225, cy + Math.sin(a) * 225); c.rotate(a + Math.PI / 2); c.font = 'bold 54px serif'; c.fillText('封禁鎮守乾坤'[i % 6], 0, 0); c.restore(); c.font = 'bold 86px serif'; c.lineWidth = 3; c.beginPath(); c.moveTo(cx + Math.cos(a) * 150, cy + Math.sin(a) * 150); c.lineTo(cx + Math.cos(a) * 300, cy + Math.sin(a) * 300); c.stroke(); }
    c.beginPath(); c.arc(cx, cy, 90, -Math.PI / 2, Math.PI / 2); c.arc(cx, cy + 45, 45, Math.PI / 2, -Math.PI / 2, true); c.arc(cx, cy - 45, 45, Math.PI / 2, -Math.PI / 2); c.fill(); });
  { const g = new THREE.CylinderGeometry(RT, RT + 0.3, 0.35, 8); g.rotateY(Math.PI / 8); const mats = [KT_mT(0x9a9486, 'da'), toon(0xffffff, texTran(false)), KT_mT(0x9a9486, 'da')]; const m = new THREE.Mesh(g, mats); m.position.set(TT.x, 0.17, TT.z); m.receiveShadow = true; s.add(m); }
  const sang = new THREE.Mesh(new THREE.CircleGeometry(RT * 1.02, 8), new THREE.MeshBasicMaterial({ map: texTran(true), transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); sang.rotation.x = -Math.PI / 2; sang.rotation.z = Math.PI / 8; sang.position.set(TT.x, 0.37, TT.z); s.add(sang);
  const denT = new THREE.PointLight(0x9fffd8, 0, 30, 1.3); denT.position.set(TT.x, 3, TT.z); s.add(denT);
  k.capNhat.push(t => { let m0 = 0; for (const [tt, v] of (o.tran || [])) if (t >= tt) m0 = v; const f = m0 * (0.85 + 0.15 * Math.sin(t * 3)); sang.material.opacity = f; denT.intensity = 14 * f; if (f > 0.05) for (let i = 0; i < 30; i++) { const a = hash(i, 5) * 6.283, r = hash(i, 6) * RT, ph = (t * 0.4 + hash(i, 7)) % 1; k.FX.emit(V(TT.x + Math.cos(a) * r, 0.4 + ph * 6 * f, TT.z + Math.sin(a) * r), 0.12, [0.6, 1, 0.85], 0.6 * f * (1 - ph)); } });
  // rừng thưa trên đồi (chừa đồi trước mặt cốc cho người đứng)
  for (let i = 0; i < 46; i++) { const x = (hash(i, 51) - 0.5) * 160, z = (hash(i, 52) - 0.5) * 120 + 10; if (Math.abs(x) < 32 && z > -22 && z < 22) continue; if (Math.abs(x - TX0) < 24 && z < LZ0 - 1) continue; if (GAN && Math.hypot(x - TX0, z - TZ0) < RT0 + 16) continue; if (Math.abs(x) < 18 && z > 24 && z < 64) continue; (i % 3 ? tungDep(s, x, z, 1.3 + hash(i, 53), i + 900) : cay(s, [x, 0, z], 1.4 + hash(i, 54), i + 900)); }
  // thị trấn giao dịch: phố chính dọc z (|x| < 3 trống), sạp gỗ mái vải hai bên, lều, cờ hiệu các phái, vài nhà gỗ phía sau
  if (o.pho !== false) { const vai = [0xb8402a, 0x3a6a9a, 0xd8b050, 0x5a8a4a, 0x8a4a9a, 0x2a5a5a], goS = toon(0x7a5434), goT = toon(0x4a3220);
    for (let i = 0; i < 16; i++) { const sd = i % 2 ? 1 : -1, z = 30 + Math.floor(i / 2) * 4, g = new THREE.Group(); g.position.set(sd * 4.6, 0, z); g.rotation.y = sd > 0 ? -Math.PI / 2 : Math.PI / 2; s.add(g);
      box(g, 3.0, 0.08, 1.1, goS, [0, 0.82, 0], { outline: 0.005 }); for (const [a, b] of [[-1.4, -0.5], [1.4, -0.5], [-1.4, 0.5], [1.4, 0.5]]) box(g, 0.08, 0.82, 0.08, goT, [a, 0.41, b], { outline: false }); for (const a of [-1.5, 1.5]) box(g, 0.08, 2.5, 0.08, goT, [a, 1.25, -0.75], { outline: false });
      mesh(new THREE.BoxGeometry(3.3, 1.7, 0.03), toon(vai[i % 6]), g, [0, 2.25, -0.1], { rot: [-1.1, 0, 0], outline: 0.006 }).receiveShadow = false;
      for (let q = 0; q < 6; q++) { const loai = (i + q) % 3; mesh(loai === 0 ? new THREE.OctahedronGeometry(0.12) : loai === 1 ? new THREE.CylinderGeometry(0.07, 0.09, 0.22, 8) : new THREE.BoxGeometry(0.3, 0.06, 0.2), loai === 0 ? new THREE.MeshBasicMaterial({ color: [0x9affd8, 0xffd070, 0xc09aff][q % 3] }) : toon([0x6a8aa0, 0xc8b070, 0x8a5a3a][q % 3]), g, [-1.2 + q * 0.45, 0.95, (q % 2) * 0.2 - 0.1], { outline: loai === 0 ? false : 0.003 }); } } // quặng sáng, bình đan, pháp bảo
    for (let i = 0; i < 8; i++) { const sd = i % 2 ? 1 : -1, z = 32 + Math.floor(i / 2) * 8, g = new THREE.Group(); g.position.set(sd * (10 + hash(i, 61) * 3), 0, z); s.add(g); mesh(new THREE.ConeGeometry(2.0, 1.4, 6, 1, true), toon([0xe8e0d0, 0xd8d0c0, 0xc8b89a][i % 3], null, { side: THREE.DoubleSide }), g, [0, 2.7, 0], { outline: 0.008 }); mesh(new THREE.CylinderGeometry(2.0, 2.0, 2.0, 6, 1, true), toon([0xe8e0d0, 0xd8d0c0, 0xc8b89a][i % 3], null, { side: THREE.DoubleSide }), g, [0, 1.0, 0], { outline: false }); box(g, 1.2, 1.8, 0.05, toon(0x2a2018), [0, 0.9, 2.0], { outline: false, rot: [0, 0, 0] }); } // lều tu sĩ
    const coMau = ['#2a4a8a', '#8a2a2a', '#d8b040', '#2a6a4a', '#5a2a6a', '#222']; for (let i = 0; i < 10; i++) { const sd = i % 2 ? 1 : -1; coPhuon(s, [sd * 7.2, 0, 29 + i * 3.2], { cao: 6, mau: coMau[i % 6], chu: ['玄道', '天道', '合歡', '無風', '縹緲', '滕'][i % 6] }); }
    for (let i = 0; i < 10; i++) { const sd = i % 2 ? 1 : -1; phong(s, { vi: [sd * 17, 0, 30 + Math.floor(i / 2) * 7], huong: -sd * 90, w: 6, d: 4, h: 2.6, ngoi: 'xam', xa: true, nen: 0.3 }); }
    k.capNhat.push(t => { for (let i = 0; i < 4; i++) { const ph = (t * 0.15 + i / 4) % 1; k.DUST.emit(V(-10 + i * 6 + ph, 2 + ph * 6, 44 + i * 3), 1 + ph * 2, [0.8, 0.78, 0.74], 0.3 * (1 - ph)); } }); }
  nuiXa(k, { lop: [[150, 35, '#7a8aa0', 3], [210, 55, '#98a8bc', 5]] });
  return { tran: [TT.x, TT.y, TT.z], loi: [0, 0, -30], doi: [0, 0, 0], pho: [0, 0, 44] };
};

// ---------- Huyền Đạo Tông (T60): sân đá trước đại điện ngói lam 玄道殿, hai dãy phòng ngói lam, lư hương, đèn đá, cờ lam; hậu cảnh quần thể núi ngói lam ----------
// Trục: đại điện ở −z (bậc tới z ≈ −9,6), sân lát đá |x| < 14, z −9 … 12 trống cho người; dãy phòng x ±16 quay vào sân. Bên trong điện: dùng `dai-dien` với bc { bien: '玄道殿' }.
BOICANH['huyen-dao'] = (k, o) => {
  const s = k.scene, dem = /dem|chang/.test(k.gio || '');
  mesh(new THREE.PlaneGeometry(200, 200), toon(0x7a7a6a), s, [0, -0.02, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  { const t = texLat('#c8c2b4', 1).clone(); t.needsUpdate = true; t.repeat.set(9, 7); mesh(new THREE.PlaneGeometry(34, 28), toon(0xffffff, t), s, [0, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  dien(s, { vi: [0, 0, -17], gian: 7, rg: 3.2, sau: 3, cot: 4.2, nen: 2.0, kep: true, kieu: 'vu', ngoi: 'lam', bien: '玄道殿', den: dem, sang: dem });
  for (const sx of [-1, 1]) { phong(s, { vi: [sx * 17.5, 0, 0], huong: -sx * 90, w: 18, d: 4.5, h: 3.2, ngoi: 'lam', hien: true, nen: 0.45, sangDen: dem }); coPhuon(s, [sx * 6, 0, -6], { cao: 8, mau: '#2a4a8a', chu: '玄道' }); luHuong(s, [sx * 3.5, 0, -4], 1.1); denDa(s, [sx * 9, 0, 6], 1.2, { sang: dem }); }
  baiLau(s, { vi: [0, 0, 14], rong: 12, cao: 8, chu: '玄道宗', ngoi: 'lam' });
  for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) tungDep(s, sx * (24 + i * 4), -10 + i * 9, 1.6, i * 7 + sx);
  quanTheNui(k, { vi: [0, 0, -175], cao: 115, tang: 5, ten: '玄道', sonMon: '玄道宗', ngoi: 'lam', ngoiDinh: 'lam', suong: 0.45 });
  nuiXa(k, { lop: [[150, 35, '#7a8aa0', 3], [210, 55, '#98a8bc', 5]] });
  return { dien: [0, 2.0, -9.6], san: [0, 0, 2], cong: [0, 0, 14] };
};

// ---------- MINH HOẠ LỜI DẪN (K13, KINH-NGHIEM-TAP-53): cảnh thật có ánh sáng thay khoảng không đen ----------
// co-dien: quảng trường cổ thượng cổ — trục −z: hai hàng tượng cổ nhân khổng lồ (cao ~20 m) tâm x ±18, cột x ±9,5, z 0…−90; cổng đá cổ z −100; đài tế giữa z −40; sàn đá cổ nứt có rêu. Người xem đứng quanh (0, 0, 8).
//   bc.sang: tượng toả hào quang (0..1); bc.do: sụp đổ một phần (tượng đầu gãy, cột đổ). Giờ hợp: hoang-hon/ chieu/ trang-dem.
BOICANH['co-dien'] = (k, o) => {
  const s = k.scene;
  { const t = texLat('#b8b0a0', 1).clone(); t.needsUpdate = true; t.repeat.set(6, 30); mesh(new THREE.PlaneGeometry(40, 200), new THREE.MeshStandardMaterial({ color: 0x9a9284, map: t, roughness: 0.95 }), s, [0, 0, -50], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  mesh(new THREE.PlaneGeometry(500, 500), toon(0x6a6456), s, [0, -0.05, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  for (const sx of [-1, 1]) for (let i = 0; i < 7; i++) { const z = -4 - i * 14, gay = o.do && i % 3 === 1; const g = tuongTienHien(s, [sx * 18, 0, z], { rot: -sx * Math.PI / 2, co: 5.6, seed: i * 2 + (sx > 0 ? 1 : 0), mau: i % 2 ? 0x8a8478 : 0x9a9488, haoQuang: !!o.sang });
    if (gay) { g.rotation.z = sx * 0.12; g.position.y = -0.8; } // tượng nghiêng lún
    const cot = cotDien(s, [sx * 9.5, 0, z - 7], 12, 0.6); if (o.do && i % 2) { cot.rotation.z = sx * 1.45; cot.position.y = 0.6; } }
  nenDai(s, { vi: [0, 0, -40], w: 12, d: 12, h: 1.5, mau: 0xb0a898 }); luHuong(s, [0, 1.5, -40], 2.2);
  baiLau(s, { vi: [0, 0, -100], rong: 28, cao: 22, chu: '太古', ngoi: 'den', da: true });
  for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI - Math.PI / 2 + Math.PI, R = 150; phoiCanhXa(k, nuiDa(s, [Math.sin(a) * R, 0, -60 + Math.cos(a) * R], { r: 18, h: 60 + hash(i, 3) * 40, seed: i + 70, mau: 0x6a6460, co: 0x5a6448, n: 5, xa: true }), 0.45); }
  if (o.sang) { const pl = new THREE.PointLight(0xffd890, 6 * o.sang, 60, 1.2); pl.position.set(0, 14, -30); s.add(pl); k.capNhat.push(t => { for (let i = 0; i < 40; i++) { const z = -4 - (i % 7) * 14, sx = i % 2 ? 1 : -1, ph = (t * 0.2 + hash(i, 5)) % 1; k.FX.emit(V(sx * 18 + (hash(i, 6) - 0.5) * 3, 14 + ph * 10, z), 0.3, [1, 0.88, 0.6], 0.5 * o.sang * (1 - ph)); } }); }
  if (k.DUST) k.capNhat.push(t => { for (let i = 0; i < 50; i++) k.DUST.emit(V((hash(i, 1) - 0.5) * 30 + Math.sin(t * 0.1 + i) * 2, 1 + hash(i, 2) * 8, -hash(i, 3) * 100), 5 + hash(i, 4) * 6, [0.85, 0.78, 0.68], 0.18); });
  nuiXa(k, { lop: [[220, 50, '#6a6a78', 3], [300, 80, '#8a8898', 5]] });
  return { tam: [0, 0, 8], dai: [0, 1.5, -40], cong: [0, 0, -100] };
};

// vuc-ngoai: vực ngoại chiến trường (B88; bc.dai = B90 đài truyền tống; bc.rach số vết rách trắng chớp tắt, bc.manh:false tắt pháp bảo vỡ trôi, bc.sup giây lỗ hổng đen bắt đầu sụp, bc.quang độ quầng sáng trắng) — đảo đá lơ lửng nhiều tầng quanh (0, 0, −30), khe nứt tím rạch trời, cương phong (vệt gió sáng quét ngang), kiếm khổng lồ gãy cắm đá, mảnh vỡ trôi. Nền: đảo chính dưới chân (0, 0, 0) r 10 cho người đứng.
//   bc.nut: độ sáng khe nứt (0..1, mặc định 0.8); bc.gio: cương phong (0..1, mặc định 0.7)
BOICANH['vuc-ngoai'] = (k, o) => {
  const s = k.scene, daV = daMat('#5a5260', 0.1, 4);
  const dao = (x, y, z, r, seed) => { const g = new THREE.IcosahedronGeometry(1, 3), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const v = V(P.getX(i), P.getY(i), P.getZ(i)); const n = 1 + 0.3 * nhieu(v.x * 2 + seed, v.y * 2, v.z * 2 - seed); if (v.y > 0.2) v.y = 0.2 + (v.y - 0.2) * 0.15; else v.y *= 1.6; v.multiplyScalar(n); P.setXYZ(i, v.x, v.y, v.z); } g.computeVertexNormals(); const m = mesh(g, daV, s, [x, y, z], { scale: [r, r, r], cast: false }); return m; };
  if (!o.dai) dao(0, -2.2, 0, 10, 1); if (!o.dai) { const mat = mesh(new THREE.CircleGeometry(9.5, 32), daMat('#6a6270', 0.1, 6), s, [0, 0.02, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); mat.receiveShadow = true; } // đảo chính (mặt phẳng y 0)
  for (let i = 0; i < 26; i++) { const a = hash(i, 11) * 6.283, R = (o.dai ? 38 : 22) + hash(i, 12) * 90, y = -20 + hash(i, 13) * 55, r = 2 + hash(i, 14) * 9; dao(Math.cos(a) * R, y, -30 + Math.sin(a) * R, r, i + 3); }
  // kiếm khổng lồ gãy cắm trên một đảo xa
  { const g = new THREE.Group(); g.position.set(-34, 6, -52); g.rotation.set(0.15, 0.6, -0.25); s.add(g); dao(-34, 2, -52, 9, 41); const thep = new THREE.MeshStandardMaterial({ color: 0x8a909a, roughness: 0.4, metalness: 0.6 }); box(g, 2.2, 26, 0.5, thep, [0, 13, 0], { outline: 0.02 }); mesh(new THREE.ConeGeometry(1.6, 4, 4), thep, g, [0.3, 27.5, 0], { rot: [0, Math.PI / 4, 0.3], scale: [1, 1, 0.25], outline: 0.02 }); box(g, 7, 1.2, 1.2, toon(0x5a4a30), [0, 0, 0], { outline: 0.02 }); }
  // khe nứt tím rạch trời
  const nut = o.nut ?? 0.8; { const t = canvasTex(1024, 256, (c, w, h) => { c.clearRect(0, 0, w, h); const g0 = c.createLinearGradient(0, 0, 0, h); g0.addColorStop(0, 'rgba(140,60,255,0)'); g0.addColorStop(0.5, 'rgba(230,200,255,1)'); g0.addColorStop(1, 'rgba(140,60,255,0)'); c.fillStyle = g0; c.beginPath(); c.moveTo(0, h / 2); let x = 0; const r = rnd(9); while (x < w) { x += 20 + r() * 40; c.lineTo(x, h / 2 - (6 + r() * 30) * Math.sin(x / w * Math.PI)); } x = w; while (x > 0) { x -= 20 + r() * 40; c.lineTo(x, h / 2 + (6 + r() * 30) * Math.sin(x / w * Math.PI)); } c.fill(); });
    const m = mesh(new THREE.PlaneGeometry(160, 40), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: nut, fog: false }), s, [10, 70, -150], { rot: [0.2, 0, -0.35], cast: false }); m.renderOrder = 5;
    const pl = new THREE.PointLight(0xb070ff, 5 * nut, 260, 1.0); pl.position.set(10, 60, -120); s.add(pl); }
  // cương phong + mảnh vỡ trôi
  const gio = o.gio ?? 0.7; k.capNhat.push(t => { for (let i = 0; i < 80 * gio; i++) { const ph = (t * (0.6 + hash(i, 21) * 0.6) + hash(i, 22)) % 1; k.FX.emit(V(-80 + ph * 160, -10 + hash(i, 23) * 60, -20 - hash(i, 24) * 120), 0.25 + hash(i, 25) * 0.4, [0.75, 0.7, 1], 0.35 * gio * Math.sin(ph * Math.PI)); } for (let i = 0; i < 40; i++) k.DUST.emit(V((hash(i, 31) - 0.5) * 100 + Math.sin(t * 0.2 + i) * 4, (hash(i, 32) - 0.2) * 50, -30 + (hash(i, 33) - 0.5) * 120), 0.6 + hash(i, 34), [0.4, 0.36, 0.44], 0.6); });
  // ---- B88 chi tiết: vết rách trắng chớp tắt, pháp bảo vỡ trôi, lỗ hổng đen sụp ----
  { const n = o.rach ?? 3, R = []; for (let i = 0; i < n; i++) { const t = canvasTex(256, 64, (c, w, h) => { c.clearRect(0, 0, w, h); const g0 = c.createLinearGradient(0, 0, 0, h); g0.addColorStop(0, 'rgba(255,255,255,0)'); g0.addColorStop(0.5, 'rgba(255,255,255,1)'); g0.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g0; c.beginPath(); c.moveTo(0, h / 2); let x = 0; const r = rnd(i + 30); while (x < w) { x += 10 + r() * 20; c.lineTo(x, h / 2 - (3 + r() * 12) * Math.sin(x / w * Math.PI)); } x = w; while (x > 0) { x -= 10 + r() * 20; c.lineTo(x, h / 2 + (3 + r() * 12) * Math.sin(x / w * Math.PI)); } c.fill(); });
      const a = hash(i, 71) * 6.283, m = mesh(new THREE.PlaneGeometry(30 + hash(i, 72) * 30, 7), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), s, [Math.cos(a) * 120, 20 + hash(i, 73) * 50, -40 + Math.sin(a) * 120], { rot: [0, -a - Math.PI / 2, (hash(i, 74) - 0.5) * 1.2], cast: false }); R.push(m); }
    k.capNhat.push(t => R.forEach((m, i) => { const p = (t * (0.35 + hash(i, 75) * 0.3) + hash(i, 76)) % 1; m.material.opacity = p < 0.12 ? Math.sin(p / 0.12 * Math.PI) : p > 0.55 && p < 0.6 ? 0.6 : 0.06; })); } // vết rách trắng chớp tắt
  if (o.manh !== false) { const thep = new THREE.MeshStandardMaterial({ color: 0x8a8690, roughness: 0.5, metalness: 0.5 }), dong = toon(0x6a5a3a), M = [];
    for (let i = 0; i < 16; i++) { const g = new THREE.Group(), a = hash(i, 81) * 6.283, R = 16 + hash(i, 82) * 40; g.position.set(Math.cos(a) * R, 2 + hash(i, 83) * 22, -20 + Math.sin(a) * R); g.rotation.set(hash(i, 84) * 3, hash(i, 85) * 3, hash(i, 86) * 3); s.add(g); const loai = i % 3;
      if (loai === 0) { box(g, 0.18, 2.2 + hash(i, 87) * 1.5, 0.05, thep, [0, 0, 0], { outline: 0.004 }); box(g, 0.7, 0.12, 0.12, dong, [0, -1.1, 0], { outline: 0.003 }); } // kiếm gãy
      else if (loai === 1) { mesh(new THREE.CylinderGeometry(1.0, 1.0, 0.12, 8, 1, false, 0, Math.PI * (1.2 + hash(i, 88) * 0.6)), dong, g, [0, 0, 0], { rot: [Math.PI / 2, 0, 0], outline: 0.006 }); } // khiên nứt
      else { mesh(new THREE.CylinderGeometry(0.35, 0.6, 0.9, 10, 1, true, 0, Math.PI * 1.5), dong, g, [0, 0, 0], { outline: 0.005 }).material.side = THREE.DoubleSide; } // chuông vỡ
      M.push([g, hash(i, 89)]); }
    k.capNhat.push(t => M.forEach(([g, h], i) => { g.rotation.y += 0.002 + h * 0.003; g.position.y += Math.sin(t * 0.4 + i) * 0.004; })); } // pháp bảo vỡ trôi
  if (o.sup != null) { const ho = mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 1, fog: false, side: THREE.DoubleSide }), s, [40, 30, -90], { cast: false }); ho.lookAt(0, 2, 0); const vien = mesh(new THREE.RingGeometry(1, 1.25, 48), new THREE.MeshBasicMaterial({ color: 0xb080ff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, side: THREE.DoubleSide }), s, [40, 30, -90], { cast: false }); vien.lookAt(0, 2, 0);
    k.capNhat.push(t => { const u = Math.max(0, t - o.sup); const r = 0.1 + Math.min(40, u * u * 2 + u * 3); ho.scale.setScalar(r); vien.scale.setScalar(r); vien.material.opacity = u > 0 ? 0.7 : 0; ho.visible = vien.visible = t >= o.sup; if (u > 0) for (let i = 0; i < 20; i++) { const a = hash(i, 91) * 6.283, ph = (t * 0.5 + hash(i, 92)) % 1, rr = r * (2.2 - ph * 1.2); k.DUST.emit(V(40 + Math.cos(a) * rr, 30 + Math.sin(a) * rr, -90), 1.2, [0.35, 0.3, 0.42], 0.5 * ph); } }); } // lỗ hổng đen sụp cắn nuốt (bc.sup = giây bắt đầu)
  // ---- B90 đài truyền tống lớn: đài đá bát giác ba tầng khắc trận văn + quầng sáng trắng úp như bát + vòng xác khô lơ lửng ----
  if (o.dai) { const RD = 13, da1 = mT(0x8a8494, 'da'), da2 = mT(0x6e6878, 'da');
    for (let i = 0; i < 3; i++) { const r = RD + 2 - i * 1.4, g = new THREE.CylinderGeometry(r, r + 0.4, 0.6, 8); g.rotateY(Math.PI / 8); mesh(g, i % 2 ? da2 : da1, s, [0, -1.3 + i * 0.5, 0], { outline: 0.02 }); } dao(0, -4.6, 0, 15, 7); // đá gốc dưới đài
    const van = canvasTex(1024, 1024, (c, w, h) => { c.clearRect(0, 0, w, h); const cx = w / 2; c.strokeStyle = 'rgba(200,220,255,0.95)'; c.fillStyle = 'rgba(200,220,255,0.95)'; for (const [r, l] of [[490, 10], [455, 3], [320, 6], [300, 2], [160, 5]]) { c.lineWidth = l; c.beginPath(); c.arc(cx, cx, r, 0, 7); c.stroke(); } c.font = 'bold 60px serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; const CH = '乾坤離坎震巽艮兌傳送陣樞'; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; c.save(); c.translate(cx + Math.cos(a) * 390, cx + Math.sin(a) * 390); c.rotate(a + Math.PI / 2); c.fillText(CH[i % CH.length], 0, 0); c.restore(); } for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; c.lineWidth = 4; c.beginPath(); c.moveTo(cx + Math.cos(a) * 160, cx + Math.sin(a) * 160); c.lineTo(cx + Math.cos(a) * 455, cx + Math.sin(a) * 455); c.stroke(); } });
    const vm = mesh(new THREE.CircleGeometry(RD - 0.4, 64), new THREE.MeshBasicMaterial({ map: van, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.55, fog: false }), s, [0, 0.012, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); k.datTruyenTong = V(0, 0, 0);
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2 + Math.PI / 8; box(s, 0.9, 4.5, 0.9, da1, [Math.cos(a) * (RD + 0.6), 0.7, Math.sin(a) * (RD + 0.6)], { outline: 0.01 }); mesh(new THREE.OctahedronGeometry(0.45), new THREE.MeshBasicMaterial({ color: 0xcfe0ff }), s, [Math.cos(a) * (RD + 0.6), 3.3, Math.sin(a) * (RD + 0.6)], { cast: false }); } // tám trụ trận nhãn
    const quang = o.quang ?? 1; if (quang > 0) { const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { a: { value: 0.35 * quang }, t: { value: 0 } },
        vertexShader: 'varying vec3 vn, vv; varying float vy; void main(){ vy = position.y; vec4 mv = modelViewMatrix*vec4(position,1.); vn = normalize(normalMatrix*normal); vv = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }',
        fragmentShader: 'uniform float a; uniform float t; varying vec3 vn, vv; varying float vy; void main(){ float f = 1. - abs(dot(vn, vv)); float g = pow(f, 2.2) * 1.4 + 0.08 + 0.05 * sin(vy * 2. - t * 2.); gl_FragColor = vec4(vec3(0.92, 0.95, 1.) * a * g, 1.); }' });
      const bat = new THREE.Mesh(new THREE.SphereGeometry(RD + 1.2, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), mat); bat.position.y = 0; bat.scale.y = 0.75; bat.renderOrder = 6; s.add(bat); k.capNhat.push(t => { mat.uniforms.t.value = t; }); const pl = new THREE.PointLight(0xe8f0ff, 3 * quang, 30, 1.3); pl.position.set(0, 6, 0); s.add(pl); }
    // vòng xác khô lơ lửng ngoài quầng (xám, mờ, co quắp)
    const xam = toon(0x6a6660), X = []; for (let i = 0; i < 28; i++) { const g = new THREE.Group(), a = i / 28 * Math.PI * 2, R = RD + 6 + hash(i, 61) * 3; g.position.set(Math.cos(a) * R, 1 + hash(i, 62) * 5, Math.sin(a) * R); g.rotation.set(hash(i, 63) * 1.5 - 0.7, a, hash(i, 64) * 2); s.add(g);
      mesh(new THREE.CapsuleGeometry(0.2, 0.6, 4, 8), xam, g, [0, 0, 0], { rot: [0.9, 0, 0], outline: 0.004 }); mesh(new THREE.SphereGeometry(0.15, 8, 6), xam, g, [0, 0.35, 0.3], { outline: 0.003 }); for (const sx of [-1, 1]) { mesh(new THREE.CylinderGeometry(0.05, 0.04, 0.55, 5), xam, g, [sx * 0.18, 0.05, 0.25], { rot: [1.6, 0, sx * 0.4], outline: false }); mesh(new THREE.CylinderGeometry(0.06, 0.05, 0.6, 5), xam, g, [sx * 0.1, -0.35, -0.15], { rot: [-0.8, 0, 0], outline: false }); }
      X.push([g, hash(i, 65)]); }
    k.capNhat.push(t => X.forEach(([g, h], i) => { const a = i / 28 * Math.PI * 2 + t * 0.02, R = RD + 6 + h * 3; g.position.x = Math.cos(a) * R; g.position.z = Math.sin(a) * R; g.position.y += Math.sin(t * 0.5 + i) * 0.003; })); }
  const am = new THREE.AmbientLight(0x6a5a9a, 0.8); s.add(am);
  return { dao: [0, 0, 0], nut: [10, 70, -150], kiem: [-34, 20, -52] };
};

// ---------- B42 đan phòng bên trong (T25c): lò đan đồng khổng lồ giữa phòng (0, 0, −1), lửa đỏ dưới lò, khói bốc; tủ thuốc trăm ngăn vách sau, giá dược liệu + chum vách bên, bó thảo dược treo xà; bồ đoàn trước lò (0, 0, 2) ----------
//   phòng x ±6, z −5…5, trần 5; cửa ở +z. bc.lua: cường độ lửa (mặc định 1), bc.khoi: khói (mặc định 1)
BOICANH['dan-phong'] = (k, o) => {
  const s = k.scene, goT = toon(0x4a2a18), goS = toon(0x7a4a2a), lua = o.lua ?? 1;
  mesh(new THREE.PlaneGeometry(12, 10), toon(0xffffff, texLat('#6a645a', 4)), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  box(s, 12, 5, 0.3, matVach(12), [0, 2.5, -5.15], { outline: false }); for (const sx of [-1, 1]) box(s, 0.3, 5, 10.3, matVach(10), [sx * 6.15, 2.5, 0], { outline: false });
  mesh(new THREE.PlaneGeometry(12, 10), toon(0x2a1a10), s, [0, 5, 0], { rot: [Math.PI / 2, 0, 0], cast: false }); for (const z of [-3, 0, 3]) box(s, 12, 0.3, 0.3, goT, [0, 4.8, z], { outline: 0.006 });
  for (const [x, z] of [[-6, -5], [6, -5], [-6, 5], [6, 5], [-6, 0], [6, 0]]) cotPhong(s, [x * 0.97, 0, z * 0.97], 5);
  // lò đan: đế ba chân, bầu tròn, tai, nắp chóp, lửa đỏ hắt dưới đáy
  { const g = new THREE.Group(); g.position.set(0, 0, -1); s.add(g); const dong = toon(0x7a5a2a), dong2 = toon(0xb08a3a);
    for (let i = 0; i < 3; i++) { const a = i * 2.094 + 0.5; mesh(new THREE.CylinderGeometry(0.18, 0.13, 1.1, 8), dong, g, [Math.cos(a) * 0.95, 0.55, Math.sin(a) * 0.95], { outline: 0.008 }); }
    mesh(new THREE.SphereGeometry(1.35, 24, 16), dong, g, [0, 2.0, 0], { scale: [1, 0.85, 1], outline: 0.015 }); mesh(new THREE.TorusGeometry(1.2, 0.09, 8, 28), dong2, g, [0, 2.75, 0], { rot: [Math.PI / 2, 0, 0], outline: false });
    for (const sx of [-1, 1]) mesh(new THREE.TorusGeometry(0.32, 0.08, 8, 14), dong2, g, [sx * 1.4, 2.6, 0], { rot: [0, Math.PI / 2, 0], outline: 0.006 });
    maiChop(g, { vi: [0, 2.85, 0], r: 1.0, h: 0.8, n: 8, ngoi: 'vang', lift: 0.15 }); for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; mesh(new THREE.PlaneGeometry(0.06, 0.2), new THREE.MeshBasicMaterial({ color: 0xff9040 }), g, [Math.cos(a) * 0.95, 1.42, Math.sin(a) * 0.95], { rot: [0, -a + Math.PI / 2, 0], cast: false }); } // khe lửa dọc quanh đáy bầu
    const pl = new THREE.PointLight(0xff7a30, 7 * lua, 12, 1.4); pl.position.set(0, 0.7, -1); s.add(pl); const pl2 = new THREE.PointLight(0xffa050, 2 * lua, 6, 1.6); pl2.position.set(0, 2, 0.6); s.add(pl2);
    k.capNhat.push(t => { pl.intensity = (6 + Math.sin(t * 9) * 1.2) * lua; for (let i = 0; i < 24; i++) { const a = hash(i, 3) * 6.283, ph = (t * 1.3 + hash(i, 4)) % 1; k.FX.emit(V(Math.cos(a) * 0.5 * (1 - ph), 0.15 + ph * 0.9, -1 + Math.sin(a) * 0.5 * (1 - ph)), 0.18 * (1 - ph) + 0.05, [1, 0.5 + ph * 0.3, 0.15], 0.8 * lua); }
      if ((o.khoi ?? 1) > 0) for (let i = 0; i < 18; i++) { const ph = (t * 0.25 + i / 18) % 1; k.DUST.emit(V(Math.sin(t * 0.6 + i) * 0.3 * ph, 3.8 + ph * 1.2, -1 + Math.cos(t * 0.5 + i) * 0.3 * ph + ph * 0.5), 0.3 + ph * 1.4, [0.85, 0.82, 0.78], 0.35 * (1 - ph) * (o.khoi ?? 1)); } }); }
  // tủ thuốc trăm ngăn (vách sau), giá dược liệu + chum (vách bên), thảo dược treo xà
  { const t = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#5a3420'; c.fillRect(0, 0, w, h); for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { c.fillStyle = '#7a4a2a'; c.fillRect(i * 42 + 4, j * 42 + 4, 36, 36); c.fillStyle = '#d8b060'; c.beginPath(); c.arc(i * 42 + 22, j * 42 + 26, 3.5, 0, 7); c.fill(); c.fillStyle = '#e8dcc0'; c.fillRect(i * 42 + 12, j * 42 + 8, 20, 9); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 1.6);
    for (const x of [-3.2, 3.2]) { box(s, 4.4, 3.2, 0.6, goT, [x, 1.6, -4.7], { outline: 0.008 }); mesh(new THREE.PlaneGeometry(4.2, 3.0), toon(0xffffff, t), s, [x, 1.6, -4.39], { cast: false }); } }
  for (const sx of [-1, 1]) { const g = new THREE.Group(); g.position.set(sx * 5.6, 0, 1); g.rotation.y = -sx * Math.PI / 2; s.add(g); for (const x of [-1.6, 1.6]) box(g, 0.1, 2.4, 0.5, goT, [x, 1.2, 0], { outline: false }); for (let t = 0; t < 4; t++) { box(g, 3.3, 0.06, 0.5, goS, [0, 0.3 + t * 0.6, 0], { outline: false }); for (let q = 0; q < 6; q++) mesh(q % 2 ? new THREE.CylinderGeometry(0.1, 0.12, 0.26, 10) : new THREE.SphereGeometry(0.13, 10, 8), toon([0x6a8a9a, 0xc8b070, 0x8a5a3a, 0x5a7a4a][(q + t) % 4]), g, [-1.35 + q * 0.54, 0.47 + t * 0.6, 0], { outline: 0.004 }); } }
  for (const [x, z] of [[-5.2, 3.8], [-4.6, 4.2], [5.2, 3.9]]) mesh(new THREE.CylinderGeometry(0.35, 0.28, 0.8, 14), toon(0x6a4a34), s, [x, 0.4, z], { outline: 0.008 });
  for (let i = 0; i < 9; i++) { const x = -4 + i, z = i % 2 ? -3 : 3; box(s, 0.01, 0.5, 0.01, goT, [x, 4.5, z], { outline: false }); mesh(new THREE.ConeGeometry(0.15, 0.5, 6), toon([0x6a7a3a, 0x8a6a3a, 0x5a6a2a][i % 3]), s, [x, 4.05, z], { rot: [Math.PI, 0, 0], outline: false }); }
  mesh(new THREE.CylinderGeometry(0.35, 0.4, 0.12, 16), toon(0x8a6a3a), s, [0, 0.06, 2], { outline: 0.005 }); // bồ đoàn
  return { lo: [0, 2, -1], bo_doan: [0, 0.12, 2], cua: [0, 0, 5] };
};

// ---------- B47n nội điện (T25c, T26): gian sau đại điện — bình phong đá khắc mây sau ghế chủ vị, ghế chủ vị trên ba bậc (0, 0.6, −3.2), cột gỗ đỏ sẫm, hai ghế khách, đèn đồng; phòng x ±6, z −5…5, trần 5,5 ----------
BOICANH['noi-dien'] = (k, o) => {
  const s = k.scene, do_ = toon(0x5a1a12);
  mesh(new THREE.PlaneGeometry(12, 10), toon(0xffffff, texLat('#5a544c', 5)), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  box(s, 12, 5.5, 0.3, toon(0x6a241a), [0, 2.75, -5.15], { outline: false }); for (const sx of [-1, 1]) box(s, 0.3, 5.5, 10.3, toon(0x6a241a), [sx * 6.15, 2.75, 0], { outline: false });
  mesh(new THREE.PlaneGeometry(12, 10), toon(0xffffff, texTaoTinh([4, 3])), s, [0, 5.5, 0], { rot: [Math.PI / 2, 0, 0], cast: false });
  for (const x of [-4.5, -2, 2, 4.5]) for (const z of [-3.6, 2]) { const c = cotDien(s, [x, 0, z], 5.5, 0.24); c.children[0].material = do_; }
  for (let i = 0; i < 3; i++) box(s, 4.2 - i * 0.6, 0.2, 2.2 - i * 0.3, mT(0xb8b2a4, 'da'), [0, 0.1 + i * 0.2, -3.6 + i * 0.15], { outline: 0.008 }); // ba bậc chủ vị
  gheTL(s, [0, 0.6, -3.4], 0, { vua: true });
  { const t = canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#b8b2a4'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(80,72,60,0.8)'; c.lineWidth = 4; c.strokeRect(10, 10, w - 20, h - 20); c.lineWidth = 3; const r = rnd(5); for (let i = 0; i < 9; i++) { const x = 40 + r() * (w - 80), y = 40 + r() * (h - 80); for (let q = 0; q < 3; q++) { c.beginPath(); c.arc(x + q * 18, y, 16 - q * 3, Math.PI, 0); c.stroke(); } c.beginPath(); c.moveTo(x - 20, y); c.bezierCurveTo(x + 10, y + 20, x + 50, y - 10, x + 80, y + 6); c.stroke(); } });
    box(s, 5.2, 3.2, 0.3, mT(0xb8b2a4, 'da'), [0, 2.2, -4.7], { outline: 0.01 }); mesh(new THREE.PlaneGeometry(4.9, 2.9), toon(0xffffff, t), s, [0, 2.2, -4.54], { cast: false }); box(s, 5.6, 0.35, 0.6, mT(0x9a9486, 'da'), [0, 0.5, -4.7], { outline: 0.01 }); } // bình phong đá khắc mây
  for (const sx of [-1, 1]) { gheTL(s, [sx * 3.2, 0, 0], -sx * Math.PI / 2, { ban: true }); const w = denDong(s, [sx * 1.6, 0.6, -2.8], 0.9); const pl = new THREE.PointLight(0xffa050, 1.8, 7, 1.6); pl.position.copy(w); s.add(pl); k.capNhat.push(t => { k.FX.emit(w, 0.04, [1, 0.75, 0.35], 0.9); }); }
  bienHieu(s, o.bien || '靜思', [0, 4.5, -4.9], { w: 2.2, h: 0.8 }); luHuong(s, [0, 0, -1.2], 0.55);
  return { chu_vi: [0, 0.6, -3.4], khach: [[-3.2, 0, 0], [3.2, 0, 0]] };
};

// ---------- B52c cấm địa Hằng Nhạc + B52t Tàng Kinh Các (mặt ngoài) (T27, T28) ----------
// Trục: vào từ +z. Ngoài: bãi đá lởm chởm z 20…40 (lối mòn |x| < 2). Cổng đá cổ z 18. Trong thung: sân đá cổ rêu z −6…14 |x| < 12; Tàng Kinh Các 3 tầng giữa z −14 (bậc tới z ≈ −7); lầu các cổ hai bên x ±16; vách núi ôm thung. bc.ngoai: máy ở bãi đá ngoài (chỉ thêm sương dày).
BOICANH['cam-dia'] = (k, o) => {
  const s = k.scene; mesh(new THREE.PlaneGeometry(240, 240), toon(0x6a6a5a), s, [0, -0.02, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  { const t = texLat('#a8a090', 1).clone(); t.needsUpdate = true; t.repeat.set(6, 5); mesh(new THREE.PlaneGeometry(26, 22), new THREE.MeshStandardMaterial({ color: 0x8a8a78, map: t, roughness: 0.95 }), s, [0, 0.01, 4], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  for (let i = 0; i < 60; i++) { const x = (hash(i, 1) - 0.5) * 50, z = 20 + hash(i, 2) * 30; if (Math.abs(x) < 2.2) continue; daKhoi(s, [x, 0, z], 0.5 + hash(i, 3) * 1.8, i + 11, { reu: 0.5, cao: 1.2 }); } // bãi đá lởm chởm ngoài
  baiLau(s, { vi: [0, 0, 18], rong: 9, cao: 7, chu: '禁地', ngoi: 'den', da: true, gian: 3 });
  for (const sx of [-1, 1]) { box(s, 20, 3.2, 1.2, mT(0x8a8478, 'da'), [sx * 14.5, 1.6, 18], { outline: 0.01 }); }
  lauCac(s, { vi: [0, 0, -14], w: 12, d: 9, tang: 3, hT: 3.6, ngoi: 'den', bien: '藏經閣', nen: 1.4 });
  for (const sx of [-1, 1]) for (let i = 0; i < 2; i++) { const z = -2 + i * 10; (i ? phong : lauCac)(s, { vi: [sx * 16, 0, z], huong: -sx * 90, w: 9, d: 6, h: 3.4, tang: 2, hT: 3.2, ngoi: 'den', cu: 0.5, reu: 0.5, nen: 0.6 }); }
  for (const sx of [-1, 1]) { denDa(s, [sx * 4, 0, 2], 1.1); denDa(s, [sx * 4, 0, 10], 1.1); }
  for (let i = 0; i < 12; i++) { const a = Math.PI * 0.95 + (i / 11) * Math.PI * 1.1, R = 38; nuiDa(s, [Math.cos(a) * R * 0.9, 0, -6 + Math.sin(a) * R * 0.7], { r: 8, h: 30 + hash(i, 7) * 18, seed: i + 200, mau: 0x6a6a62, co: 0x526a48, n: 4, xa: true }); } // vách núi ôm thung
  for (let i = 0; i < 10; i++) tungDep(s, (hash(i, 9) - 0.5) * 40, -20 - hash(i, 8) * 10, 1.4 + hash(i, 10), i + 300);
  if (k.DUST) { const mau = [0.86, 0.88, 0.9]; k.capNhat.push(t => { for (let i = 0; i < (o.ngoai ? 60 : 30); i++) k.DUST.emit(V((hash(i, 21) - 0.5) * 60 + Math.sin(t * 0.08 + i) * 2, 1 + hash(i, 22) * 6, (hash(i, 23) - 0.3) * 60), 6 + hash(i, 24) * 6, mau, 0.22); }); }
  nuiXa(k, { lop: [[140, 35, '#7a8aa0', 3], [200, 55, '#98a8bc', 5]] });
  return { cong: [0, 0, 18], san: [0, 0, 4], tkc: [0, 1.4, -7.5], ngoai: [0, 0, 30] };
};

// ---------- B51 khách phòng Huyền Đạo Tông ở Hằng Nhạc (T22, T23): sân lát đá |x| < 9, z −4…8 trống cho đám đông vây vòng; dãy phòng khách ngói lục z −8 (quay +z) có hiên, hai dãy ngang x ±12; dây đèn lồng giăng ngang sân; bức vách đơn (0, 0, 10) — bc.no: nứt mạng nhện + cháy đen (phích lịch đạn); bãi trống thử bom sau vách z 12…20 ----------
BOICANH['khach-phong'] = (k, o) => {
  const s = k.scene, dem = /dem|chang/.test(k.gio || '');
  mesh(new THREE.PlaneGeometry(160, 160), toon(0x6a6a56), s, [0, -0.02, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
  { const t = texLat('#c0baac', 1).clone(); t.needsUpdate = true; t.repeat.set(5, 4); mesh(new THREE.PlaneGeometry(22, 18), new THREE.MeshStandardMaterial({ color: 0x9a9486, map: t, roughness: 0.95 }), s, [0, 0.01, 1], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  phong(s, { vi: [0, 0, -10], w: 18, d: 4.5, h: 3, ngoi: 'luc', hien: true, nen: 0.45, sangDen: dem, cuaSo: [-6, -3, 3, 6], cua: 0 });
  for (const sx of [-1, 1]) phong(s, { vi: [sx * 12.5, 0, 1], huong: -sx * 90, w: 14, d: 4, h: 2.9, ngoi: 'luc', hien: true, nen: 0.45, sangDen: dem });
  bienHieu(s, '賓館', [0, 3.0, -7.3], { w: 1.6, h: 0.55 });
  // dây đèn lồng giăng ngang sân
  for (const z of [-3, 2, 6]) { const a = V(-9.5, 3.4, z), b = V(9.5, 3.4, z), n = 9; const d = new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a, V(0, 2.9, z), b), 20, 0.012, 4), toon(0x2a1a10)); s.add(d);
    for (let i = 1; i < n; i++) { const u = i / n, p = new THREE.QuadraticBezierCurve3(a, V(0, 2.9, z), b).getPoint(u); mesh(new THREE.SphereGeometry(0.16, 10, 8), toon(0xd83a22, null, dem ? { emissive: 0x7a2208 } : {}), s, [p.x, p.y - 0.25, p.z], { scale: [1, 1.2, 1], outline: 0.004 }); } }
  if (dem) for (const x of [-5, 0, 5]) { const pl = new THREE.PointLight(0xffa060, 2.2, 10, 1.5); pl.position.set(x, 3, 2); s.add(pl); }
  // bức vách đơn + bãi trống thử bom
  { const g = new THREE.Group(); g.position.set(0, 0, 10); s.add(g); box(g, 6, 3, 0.45, mT(0xe6dfcf, 'vo'), [0, 1.5, 0], { outline: 0.01 }); box(g, 6.05, 0.5, 0.47, mT(0x9a948a, 'gach'), [0, 0.25, 0], { outline: false }); maiCong(g, { w: 6, d: 0.7, h: 0.4, kieu: 'hiet', ngoi: 'luc', over: 0.3, lift: 0.05, sweep: 0, nocThu: false, khongXiVan: true, vi: [0, 3, 0] });
    if (o.no) { const t = canvasTex(512, 256, (c, w, h) => { c.clearRect(0, 0, w, h); const cx = w * 0.45, cy = h * 0.5; const gr = c.createRadialGradient(cx, cy, 5, cx, cy, 140); gr.addColorStop(0, 'rgba(10,8,6,0.95)'); gr.addColorStop(0.5, 'rgba(30,24,20,0.6)'); gr.addColorStop(1, 'rgba(30,24,20,0)'); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(20,16,12,0.9)'; const r = rnd(3); for (let i = 0; i < 16; i++) { let x = cx, y = cy, a = i / 16 * 6.283; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y); for (let q = 0; q < 9; q++) { a += (r() - 0.5) * 0.6; x += Math.cos(a) * 16; y += Math.sin(a) * 12; c.lineTo(x, y); } c.stroke(); } for (let q = 0; q < 4; q++) { c.beginPath(); c.arc(cx, cy, 30 + q * 28, 0, 7); c.lineWidth = 1.5; c.stroke(); } });
      for (const sz of [-1, 1]) mesh(new THREE.PlaneGeometry(6, 3), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }), g, [0, 1.5, sz * 0.235], { rot: [0, sz < 0 ? Math.PI : 0, 0], cast: false }); } // vết nổ nứt mạng nhện, cháy đen
    for (let i = 0; i < 8; i++) mesh(new THREE.CircleGeometry(0.5 + hash(i, 4) * 0.8, 12), new THREE.MeshBasicMaterial({ color: 0x2a241e, transparent: true, opacity: 0.6, depthWrite: false }), s, [(hash(i, 5) - 0.5) * 14, 0.02, 13 + hash(i, 6) * 7], { rot: [-Math.PI / 2, 0, 0], cast: false }); } // hố cháy bãi thử bom
  for (const [x, z] of [[-10, 10], [10, 12], [-12, 16]]) tungDep(s, x, z, 1.4, x * 3 + z);
  quanTheNui(k, { vi: [175, 0, -50], huong: -74, cao: 95, tang: 5, ten: '恒岳', suong: 0.45 });
  nuiXa(k); return { san: [0, 0, 1], vach: [0, 0, 10], phong: [0, 0.45, -7.2] };
};

// ---------- B54c Tượng Xà sơn (T30, T30b) — ngoài: hoang mạc phẳng, núi trọc xám nâu khổng lồ ở −z, cửa môn phủ khoét vào chân núi (0, 0, −24) có cổng đá thô + bậc, vài cột đá; người đứng quanh (0, 0, 0). Bên trong: `thach-phu` + bc { tho: true, cuaTren: true } ----------
BOICANH['tuong-xa'] = (k, o) => {
  const s = k.scene;
  { const g = new THREE.PlaneGeometry(300, 300, 60, 60), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); P.setZ(i, 0.6 * Math.sin(x * 0.05) * Math.cos(y * 0.04) * Math.min(1, Math.hypot(x, y) / 30)); } g.computeVertexNormals(); const t = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#a89070'; c.fillRect(0, 0, w, h); const r = rnd(8); for (let i = 0; i < 2400; i++) { c.fillStyle = `rgba(${[[140, 118, 88], [186, 160, 120], [120, 100, 76]][i % 3].join(',')},${0.2 + r() * 0.3})`; c.fillRect(r() * w, r() * h, 2 + r() * 8, 1 + r() * 3); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(40, 40); mesh(g, toon(0xffffff, t), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); }
  // núi trọc: khối lồi lõm lớn xám nâu (không cỏ)
  { const g = new THREE.SphereGeometry(1, 64, 32, 0, Math.PI * 2, 0, Math.PI / 2), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const v = V(P.getX(i), P.getY(i), P.getZ(i)), n = 1 + 0.18 * nhieu(v.x * 3, v.y * 3, v.z * 3) + 0.08 * nhieu(v.x * 9, v.y * 9, v.z * 9); P.setXYZ(i, v.x * n, v.y * n, v.z * n); } g.computeVertexNormals(); mesh(g, daMat('#7e6e5e', 0, 10), s, [0, 0, -70], { scale: [52, 60, 46], cast: false }); }
  for (const [x, z, r, h] of [[-60, -60, 26, 38], [64, -58, 24, 34], [-100, -20, 20, 26]]) { const g = new THREE.SphereGeometry(1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2); mesh(g, daMat('#8a7a68', 0, 6), s, [x, 0, z], { scale: [r, h, r], cast: false }); }
  // cửa môn phủ khoét chân núi + cổng đá thô + bậc
  { const g = new THREE.Group(); g.position.set(0, 0, -19); g.scale.setScalar(1.5); s.add(g); const da = mT(0x7a6e62, 'da'); box(g, 9, 7.5, 3, da, [0, 3.75, 0], { outline: 0.02 }); box(g, 3.2, 4.6, 3.2, new THREE.MeshBasicMaterial({ color: 0x120e0a }), [0, 2.3, 0.1], { outline: false });
    for (const sx of [-1, 1]) box(g, 0.9, 5.6, 0.9, da, [sx * 2.2, 2.8, 1.8], { outline: 0.01 }); box(g, 5.6, 0.8, 1.1, da, [0, 5.9, 1.8], { outline: 0.01 }); bienHieu(g, '象蛇', [0, 5.9, 2.4], { w: 1.8, h: 0.55, nen: '#2a2420' });
    for (let i = 0; i < 4; i++) box(g, 5 - i * 0.3, 0.18, 0.6, da, [0, 0.09 + i * 0.18, 4.2 - i * 0.6], { outline: 0.006 }); }
  for (let i = 0; i < 18; i++) { const a = hash(i, 3) * 6.283, R = 14 + hash(i, 4) * 40; daKhoi(s, [Math.cos(a) * R, 0, Math.sin(a) * R - 10], 0.6 + hash(i, 5) * 2.2, i + 40, { reu: 0, mau: '#8a7a66' }); }
  if (k.DUST) k.capNhat.push(t => { for (let i = 0; i < 30; i++) { const ph = (t * 0.2 + hash(i, 7)) % 1; k.DUST.emit(V(-40 + ph * 80, 0.5 + hash(i, 8) * 2, (hash(i, 9) - 0.5) * 60), 2 + hash(i, 10) * 3, [0.78, 0.68, 0.54], 0.25 * Math.sin(ph * Math.PI)); } }); // gió cát
  nuiXa(k, { lop: [[180, 30, '#9a8a78', 3], [240, 50, '#b0a090', 5]] });
  return { cua: [0, 0, -13], tam: [0, 0, 0] };
};
