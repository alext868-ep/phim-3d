// KIỂM CHỐT (K19 backlog, phim-dien-xuat 03/01/2027): mỗi bản sửa lỗi nặng để lại một "chốt" (chuỗi mã bắt buộc) ở đây.
// Phiên nào đẩy engine/ shot.html mà lỡ ghi đè mất bản sửa của phiên khác → kiểm này báo ngay, không âm thầm tái phát.
// Dùng: node kiem_chot.mjs            → 0 = đủ chốt; 1 = thiếu (in tên lỗi + commit gốc). Mac: chạy trước khi dựng/ upload, thiếu chốt thì dừng.
//       node kiem_chot.mjs <thư-mục>  → kiểm một bản checkout/ bản nháp khác (mặc định thư mục chứa tệp này).
// Thêm chốt: một dòng [tệp, chuỗi hoặc /regex/, 'lỗi nặng đã sửa — commit/ phiên'].
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = process.argv[2] || path.dirname(fileURLToPath(import.meta.url));
const CHOT = [
  // —— xoay vòng (03/01/2027) ——
  ['engine/dienxuat.js', '!ctx.defs?.[L.nv]?.theo_nv', 'xoay vòng: người nghe không xoay về người nói bám vai (a4069a4, cf25bbd, 3f5f0f1)'],
  ['engine/dienxuat.js', '!d.theo_nv', 'xoay vòng: người nghe đang bám người khác không tự xoay (a4069a4)'],
  ['engine/dienxuat.js', 'CHỐT CHỐNG XOAY', 'xoay vòng: chú thích chốt trong dienxuat (3f5f0f1)'],
  ['shot.html', 'CHỐT CHỐNG XOAY', 'xoay vòng: chốt độc lập ở shot.html (3f5f0f1)'],
  ['shot.html', /toc_quay_max/, 'xoay vòng: giới hạn tốc độ quay người trước datTuThe (d0b9065)'],
  ['engine/hanhdong.js', "key === 'heading' && typeof x === 'number'", 'xoay vòng: tron() nội suy hướng đường ngắn nhất (65f237e)'],
  ['engine/hanhdong.js', 'Math.atan2(Math.sin(h1 - h0), Math.cos(h1 - h0))', 'xoay vòng: tu_huong xoay tại chỗ ≤ 180° (65f237e)'],
  ['engine/hanhdong.js', 'function tuLui', 'xoay vòng: bước ngắn ngược hướng tự thành bước lùi (f66e98e)'],
  ['engine/dienxuat.js', 'XOAY VÒNG: quay', 'kiểm tự động người xoay > 360°/2 s (65f237e)'],
  ['engine/dienxuat.js', 'export function kiemMayXoay', 'kiểm tự động máy xoay > 90°/1 s (64d7783)'],
  ['shot.html', 'kiemMayXoay(k.camera', 'kiểm máy xoay được gọi mỗi khung (64d7783)'],
  // —— diễn xuất (02/01/2027) ——
  ['engine/dienxuat.js', '|| l.nghi) continue', 'độc thoại nội tâm: người khác không phản ứng như nghe thấy (4823310)'],
  ['shot.html', 'ctx.nghi = ', 'độc thoại nội tâm: ctx.nghi trong shot.html'],
  ['engine/hanhdong.js', 'ctx.nghi?.(nv.id, t) ? 0', 'độc thoại nội tâm: miệng khép'],
  ['engine/dienxuat.js', 'export function giuMatMay', 'cận không còn chỉ thấy gáy (713e492)'],
];
let thieu = 0; const cache = {};
for (const [tep, chuoi, loi] of CHOT) {
  const p = path.join(ROOT, tep); if (!(tep in cache)) cache[tep] = fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null;
  const s = cache[tep]; const co = s != null && (chuoi instanceof RegExp ? chuoi.test(s) : s.includes(chuoi));
  if (!co) { thieu++; console.log(`THIẾU CHỐT ${tep}: ${loi}`); }
}
console.log(thieu ? `KIEM_CHOT: THIẾU ${thieu}/${CHOT.length} — có bản sửa bị ghi đè, KHÔNG dựng/ upload` : `KIEM_CHOT: đủ ${CHOT.length} chốt`);
process.exit(thieu ? 1 : 0);
