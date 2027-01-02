// Bối cảnh kiến trúc tông môn (phiên phim-kien-truc, 02/01/2027): dùng thư viện engine/kientruc.js. Đăng ký thẳng vào BOICANH.
import { THREE, V, hash, toon, mesh, box, deg } from './core.js';
import { BOICANH, nuiXa, tungDep, manSuong } from './boicanh.js';
import { dien, phong, lauCac, thap, dinh, baiLau, hanhLang, cauVom, bacDa, nenDai, lanCan, luHuong, denDa, coPhuon, quanTheNui, texLat, bienHieu } from './kientruc.js';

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
