// Bối cảnh kiến trúc tông môn (phiên phim-kien-truc, 02/01/2027): dùng thư viện engine/kientruc.js. Đăng ký thẳng vào BOICANH.
import { THREE, V, hash, toon, mesh, box, deg, canvasTex } from './core.js';
import { tiaSang } from './chatlieu.js';
import { BOICANH, nuiXa, tungDep, manSuong, khoi } from './boicanh.js';
import { dien, phong, lauCac, thap, dinh, baiLau, hanhLang, cauVom, bacDa, nenDai, lanCan, luHuong, denDa, coPhuon, quanTheNui, texLat, bienHieu, texTaoTinh, texBichHoa, tuongTienHien, cotDien, gheTL, denDong } from './kientruc.js';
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
