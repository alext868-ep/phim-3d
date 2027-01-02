// DienXuat (phim-dien-xuat 02/01/2027): DIỄN XUẤT TỰ ĐỘNG ngoài cảnh đánh — theo thoại (giong.json: at/dur/env/text/cam) + cảm xúc câu + hồ sơ nhân vật.
//  - Người NÓI: biểu cảm theo cảm xúc câu (vào trước câu 0,3 s, nhả 1,2 s sau), cử chỉ tay theo cụm câu (chia ở chỗ ngắt hơi), nhấn tay + gật đầu đúng âm nhấn (đỉnh env),
//    lắc đầu ở "không/ chẳng/ đừng", tay lên ngực ở "ta/ tại hạ", chỉ/ mở tay ở "ngươi", nghiêng đầu cuối câu hỏi, lấy hơi trước khi nói, thở theo cảm xúc, chớp mắt ở chỗ ngắt.
//  - Người NGHE: quay đầu về người nói trễ 0,3–0,8 s (mắt đi trước đầu), phản ứng theo cảm xúc người nói × tính cách (gật, nhíu mày, giật mình, cúi mặt, mỉm cười, khinh, quay đi),
//    gật đệm theo nhịp nhấn của người nói, đổi trọng tâm, không đứng như tượng.
//  - ÁNH MẮT: nhìn người mình đáp lời (không phải "người gần nhất"), liếc nhỏ (saccade), cụp mắt khi buồn/ trầm tư, trợn khi giận/ sợ, nghe tiếng động (shot "tieng") thì quay về nguồn.
//  - HỒ SƠ tính cách (HOSO): Vương Lâm trầm gọn · kiêu ngạo ngẩng cằm chắp tay sau · lão giả chậm khom · đệ tử nhỏ nhanh lóng ngóng · nữ nhẹ nhàng · lạnh lùng.
//  - KIỂM TRA (kiemDienXuat, gọi mỗi khung trong shot.html): đứng đơ > 3 s khi đang thoại/ nghe, trượt chân, không nhìn người nói > 1,5 s → 'KIEM … diễn xuất'.
// Tắt: shot "dien_xuat": false · một người "dien_xuat": false · chỉnh hồ sơ một người "dien": {nang, bieu, phan, tre, gat, toc, chop, tay_nghe, cam, khom}
// Phản ứng tay: nv "phan_ung": [[t, "giat"|"gat"|"nhiu"|"cui"|"mim"|"ngac"|"khinh"|"lanh"|"quay"]] (giây thật).
import { THREE, V, V3, clamp, sm, seg, lerp, hash } from './core.js';

// ---------- cảm xúc câu (bản JS của am/cam_xuc.py doan — cùng luật để giọng và diễn khớp nhau) ----------
const B = s => new RegExp('(^|[^\\p{L}])(' + s + ')(?=$|[^\\p{L}])', 'u');
const RX_GIAN = B('cút|câm|dám|láo|hỗn|giết|đồ khốn|súc sinh|to gan|muốn chết|hừ|ngươi dám|quỳ xuống|đáng chết');
const RX_BUON = B('chết rồi|khóc|thương|nhớ|xin lỗi|con bất hiếu|cha ơi|mẹ ơi|vĩnh biệt|đừng đi|tội nghiệp|hu hu');
const RX_SO = B('cứu|tha cho|đừng giết|xin tha|ma|quỷ|chạy mau|chạy đi');
const RX_HOANG = B('xong rồi|chết cả rồi|nguy rồi|hết rồi|toi rồi');
const RX_NGAC = /^(cái gì|sao|hả|gì|thật ư|không thể nào|lẽ nào)(?=$|[^\p{L}])/u;
export function doanCam(l) {
  if (l.cam) return l.cam; const s = String(l.doc || l.text || '').trim().toLowerCase(); if (!s) return 'thuong';
  if (l.thi_tham) return 'thi-tham';
  if (RX_HOANG.test(s) || (RX_SO.test(s) && s.includes('!'))) return 'so';
  if (RX_GIAN.test(s)) return (s.split('!').length - 1) >= 2 ? 'het' : 'gian';
  if (RX_BUON.test(s)) return (s.includes('...') || s.includes('…')) ? 'nghen' : 'buon';
  if (RX_NGAC.test(s) && (s.includes('?') || s.includes('!'))) return 'ngac';
  if ((s.split('!').length - 1) >= 2) return 'het';
  if (l.nghi) return 'tram-tu';
  if (s.endsWith('!')) return s.length < 40 ? 'gian' : 'thuong';
  if (s.includes('...') || s.includes('…')) return 'tram-tu';
  return 'thuong';
}

// ---------- bảng cảm xúc → mặt / thân / cử chỉ ----------
// mặt: khoá VRM chuẩn + khoá riêng (BC_RIENG trong nhanvat.js: nhiu-may, tro-mat, lanh-lung, dau-don, tho-doc — mẫu chưa nâng thì tự bỏ qua)
const MAT = {
  thuong: { relaxed: 0.08 }, gian: { angry: 0.6, 'nhiu-may': 0.5 }, het: { angry: 0.95, 'tro-mat': 0.45, 'nhiu-may': 0.7 },
  buon: { sad: 0.7, blink: 0.22 }, nghen: { sad: 0.85, 'dau-don': 0.4, blink: 0.28 }, 'thi-tham': { relaxed: 0.2, 'nhiu-may': 0.15 },
  so: { surprised: 0.5, sad: 0.45, 'tro-mat': 0.35 }, 'tho-doc': { sad: 0.3, relaxed: 0.3, 'tho-doc': 0.5, blink: 0.3 },
  lanh: { relaxed: 0.35, 'lanh-lung': 0.5, blink: 0.15 }, kieu: { relaxed: 0.35, angry: 0.18, happy: 0.12, blink: 0.25 }, vui: { happy: 0.6, relaxed: 0.2 },
  ngac: { surprised: 0.7, 'tro-mat': 0.4 }, 'tram-tu': { relaxed: 0.3, 'nhiu-may': 0.2, blink: 0.15 }, uy: { 'lanh-lung': 0.3, angry: 0.2, relaxed: 0.2 },
};
// thân người nói: [cúi người (spine), cúi đầu (+ = cúi), độ mạnh cử chỉ, nhịp chớp (× chu kỳ), rung nhấn đầu]
const THAN = {
  thuong: [0, 0, 0.85, 1, 1], gian: [0.06, 0.02, 1.2, 1.6, 1.5], het: [0.1, 0, 1.4, 1.8, 1.8], buon: [0.06, 0.12, 0.55, 1, 0.5], nghen: [0.08, 0.15, 0.5, 0.9, 0.4],
  'thi-tham': [0.07, 0.04, 0.45, 1, 0.5], so: [-0.05, -0.03, 1.0, 0.5, 0.8], 'tho-doc': [0.08, 0.05, 0.4, 0.8, 0.5], lanh: [0, 0, 0.45, 1.5, 0.5],
  kieu: [-0.03, -0.08, 0.8, 1.2, 0.8], vui: [0, -0.02, 1.0, 0.9, 1.1], ngac: [-0.04, -0.04, 1.0, 0.7, 1], 'tram-tu': [0.03, 0.06, 0.45, 1.1, 0.5], uy: [-0.02, -0.04, 0.7, 1.4, 0.8],
};
// bảng cử chỉ theo cảm xúc ('-' = tay nghỉ; '2' = hai tay)
const CHI = {
  thuong: ['mo', 'nhan', '-', 'mo', 'ngua'], gian: ['chi', 'nam', 'nhan', 'chi'], het: ['chi', 'nam', 'mo2', 'nam'], buon: ['nguc', '-', '-'], nghen: ['nguc', '-', 'nguc'],
  'thi-tham': ['-', 'mo'], so: ['so2', '-', 'so2'], 'tho-doc': ['-'], lanh: ['-', '-', 'nhan'], kieu: ['xua', '-', 'chi', '-'], vui: ['mo2', 'mo', 'ngua'],
  ngac: ['mo2', '-'], 'tram-tu': ['-', '-', 'nhan'], uy: ['mo', '-', 'nhan'],
};
// tư thế tay cử chỉ (tay PHẢI, toạ độ hệ nhân vật khi đứng; tay trái = lật x): [bàn tay, khuỷu, ngón, cổ tay]
const CU = { // khuỷu chúc xuống-ra sau (hết dang tay/ chống nạnh), bàn tay trước thân ngang bụng-ngực
  mo: [[-0.19, 0.98, 0.3], [-0.45, -0.85, -0.2], 'palm', [0, 0, -0.7]], nhan: [[-0.15, 1.0, 0.3], [-0.4, -0.85, -0.2], 'relax', [0, 0, -0.2]],
  chi: [[-0.14, 1.1, 0.38], [-0.5, -0.8, -0.2], 'sword', [0, 0, 0.3]], nam: [[-0.12, 1.02, 0.26], [-0.45, -0.85, -0.2], 'fist', [0, 0, 0.2]],
  nguc: [[-0.03, 1.05, 0.2], [-0.6, -0.7, 0], 'palm', [0, 0, 0.9]], xua: [[-0.27, 0.97, 0.22], [-0.5, -0.8, -0.2], 'palm', [0, 0, -1.0]],
  ngua: [[-0.18, 0.95, 0.3], [-0.45, -0.85, -0.2], 'palm', [0, 0, -1.2]], so: [[-0.09, 1.1, 0.28], [-0.45, -0.8, -0.1], 'palm', [0, 0, -0.3]],
};
// phản ứng người nghe: mặt, [đầu gật(+)/ngẩng(−), nghiêng, thân], kiểu động (giat = nảy nhanh tắt dần; gat = gật; giu = giữ tới hết câu)
const PU = {
  gat: { mat: { relaxed: 0.15 }, dau: [0, 0, 0], kieu: 'gat' }, nhiu: { mat: { 'nhiu-may': 0.55, angry: 0.22 }, dau: [0.02, 0.05, 0.02], kieu: 'giu' },
  giat: { mat: { surprised: 0.7, 'tro-mat': 0.6 }, dau: [-0.14, 0, -0.08], kieu: 'giat' }, cui: { mat: { sad: 0.5, blink: 0.2 }, dau: [0.14, 0.03, 0.04], kieu: 'giu' },
  mim: { mat: { happy: 0.45, relaxed: 0.2 }, dau: [0.03, 0.05, 0], kieu: 'giu' }, ngac: { mat: { surprised: 0.5, 'tro-mat': 0.3 }, dau: [-0.07, 0, -0.03], kieu: 'giat' },
  khinh: { mat: { relaxed: 0.3, angry: 0.2, happy: 0.1 }, dau: [-0.08, 0.06, -0.02], kieu: 'giu' }, lanh: { mat: { 'lanh-lung': 0.4, relaxed: 0.2 }, dau: [0.02, 0, 0], kieu: 'giu' },
  quay: { mat: { relaxed: 0.3, angry: 0.15 }, dau: [0.03, 0, 0], kieu: 'quay' },
};

// ---------- hồ sơ diễn xuất theo nhân vật (mã mẫu nv.ma) ----------
// nang: biên độ cử chỉ · bieu: độ đậm biểu cảm · phan: mức phản ứng khi nghe · tre: hệ số độ trễ phản ứng · gat: hay gật đệm · toc: nhịp nhanh/ chậm
// chop: chu kỳ chớp (s) · liec: hay liếc · tay_nghe: tay khi đứng nghe (thay 'buong') · cam: ngẩng cằm (−) · khom: khom lưng · loay: lóng ngóng (đổi chân, tay táy máy)
const MAC_DINH = { loai: 'thuong', nang: 0.75, bieu: 0.9, phan: 0.7, tre: 1, gat: 0.4, toc: 1, chop: 3.6, liec: 0.7 };
export const HOSO = [
  [/^vuong-lam/, { loai: 'tram', nang: 0.35, bieu: 0.6, phan: 0.4, tre: 1.15, gat: 0.2, toc: 0.9, chop: 4.6, liec: 0.35, nen: { relaxed: 0.12, 'lanh-lung': 0.15 } }],
  [/truong-cuong|trieu-long|trung-nien-mat-lanh|trung-nien-huyen-dao|hac-y-nhan/, { loai: 'lanh', nang: 0.4, bieu: 0.6, phan: 0.35, tre: 1.2, gat: 0.1, toc: 0.85, chop: 5, liec: 0.3, nen: { 'lanh-lung': 0.3, relaxed: 0.15 } }],
  [/vuong-trac|ton-hao|bach-y-de-tu|mat-ngua|tu-do-nam|beo-kiem|thanh-nien-kiem|tu-y-hnp|tam-su-huynh|tan-co-loi|vuong-hao-mat-tu-vi|lu-tung/, { loai: 'kieu', nang: 0.75, bieu: 1, phan: 0.7, tre: 0.9, gat: 0.06, toc: 0.95, chop: 4.2, liec: 0.6, tay_nghe: 'sau', cam: -0.07, nen: { relaxed: 0.2, angry: 0.05, happy: 0.06 } }],
  [/lao|truong-lao|chuong-mon|dao-hu|ton-dai-tru|^au-duong$|bac-ca|tong-su-thuc|tam-to|tam-thuc-to|cha-gia|me-gia|vuong-tien-sinh/, { loai: 'lao', nang: 0.55, bieu: 0.8, phan: 0.5, tre: 1.3, gat: 0.35, toc: 0.7, chop: 3.8, liec: 0.4, tay_nghe: 'mot-tay-sau', khom: 0.1 }],
  [/me$|^nu-|lieu-mi|chu-su-ty|su-muoi|su-ty|thi-mi|nu-quyen|thieu-nu|nu-de-tu/, { loai: 'nu', nang: 0.55, bieu: 1, phan: 0.85, tre: 0.9, gat: 0.5, toc: 1.05, chop: 3.2, liec: 0.8 }],
  [/dong-tu|de-tu|^vuong-hao|ky-danh|tieu-luc|tieu-su|nhan-khoi|dan-lang|^truong-ho|hoang-thu-lang|chu-sap-sach/, { loai: 'nhat', nang: 1.0, bieu: 1.1, phan: 1.0, tre: 0.75, gat: 0.6, toc: 1.35, chop: 2.8, liec: 1.2, loay: 1 }],
];
const _hs = new Map();
export function hoSo(nv, d) { const key = (nv.ma || '') + '|' + (d.dien ? JSON.stringify(d.dien) : ''); if (_hs.has(key)) return _hs.get(key);
  const g = HOSO.find(([r]) => r.test(nv.ma || '')); const o = { ...MAC_DINH, ...(g ? g[1] : {}), ...(d.dien || {}) }; _hs.set(key, o); return o; }

// ---------- phân tích câu thoại (tính một lần, lưu l._dx) ----------
const TU_VAT = /^(này|đây|vật|đan|kiếm|châu|hạt|bình|sách|ngọc|phù|túi|hồ|lô|thư|giản|lệnh|bài|hộp|chén|bát)$/u;
const TU_CHI = /^(ngươi|mày|nhà ngươi|các ngươi|bọn ngươi|ngươi\.)$/u, TU_TA = /^(ta|tôi|tại|vãn|bổn|lão|đệ)$/u, TU_KHONG = /^(không|chẳng|đừng|chớ|chưa|không\.)$/u, TU_VANG = /^(vâng|dạ|được|phải|đúng|ừ|ừm)$/u;
function phanTich(l, fps) {
  if (l._dx) return l._dx; const dur = l.dur || 0, env = l.env || [], cam = doanCam(l);
  const nhan = []; for (let i = 2; i < env.length - 2; i++) { const e = env[i]; if (e > 0.55 && e >= env[i - 1] && e >= env[i + 1] && e >= env[i - 2] && e >= env[i + 2]) { const tt = i / fps, q = nhan[nhan.length - 1]; if (!q || tt - q[0] > 0.45) nhan.push([tt, e]); else if (e > q[1]) nhan[nhan.length - 1] = [tt, e]; } }
  const nghi = []; let s = -1; for (let i = 0; i <= env.length; i++) { const lo = i < env.length && env[i] < 0.08; if (lo && s < 0) s = i; if (!lo && s >= 0) { if ((i - s) / fps >= 0.16 && s > 0 && i < env.length) nghi.push([s / fps, i / fps]); s = -1; } }
  const bien = [0, ...nghi.map(g => (g[0] + g[1]) / 2), dur]; const cum = []; for (let i = 0; i < bien.length - 1; i++) if (bien[i + 1] - bien[i] > 0.3) cum.push([bien[i], bien[i + 1]]);
  if (!cum.length && dur > 0) cum.push([0, dur]);
  const txt = String(l.text || '').toLowerCase(), am = txt.split(/\s+/).filter(Boolean), N = Math.max(1, am.length), hoi = /\?\s*["”»]?$/.test(txt.trim()) || txt.includes('?');
  const tu = []; am.forEach((w, i) => { const w2 = w.replace(/[^\p{L}]/gu, ''); const tt = (i + 0.5) / N * dur;
    if (TU_CHI.test(w2)) tu.push({ t: tt, k: 'chi' }); else if (TU_TA.test(w2) && (i === 0 || /[,.!?…:]$/.test(am[i - 1]))) tu.push({ t: tt, k: 'nguc' });
    else if (TU_KHONG.test(w2) && !(hoi && i >= N - 2)) tu.push({ t: tt, k: 'lac' }); else if (TU_VANG.test(w2) && i < 2) tu.push({ t: tt, k: 'gat' }); if (TU_VAT.test(w2)) tu.push({ t: tt, k: 'vat' }); });
  const seed = Math.round((l.at || 0) * 97) + (l.text || '').length;
  const bang = CHI[cam] || CHI.thuong; const cu = cum.map((c, j) => { const q = tu.find(x => x.t >= c[0] && x.t < c[1] && (x.k === 'chi' || x.k === 'nguc'));
    let g = q ? q.k : bang[Math.floor(hash(seed + j * 7, 5) * bang.length)]; if (g === 'chi' && !['gian', 'het', 'kieu', 'uy'].includes(cam)) g = 'mo'; return [c[0], c[1], g]; });
  if (hoi && cu.length && cu[cu.length - 1][2] === '-') cu[cu.length - 1][2] = 'ngua';
  return (l._dx = { cam, dur, nhan, nghi, cum: cu, tu, hoi, seed, than: (txt.split('!').length - 1) });
}

// ---------- tiện ích thời gian ----------
const nay = (x, a = 0.08, r = 0.35) => x < 0 ? 0 : x < a ? sm(x / a) : Math.exp(-(x - a) / r); // xung nảy: lên nhanh, tắt dần
const xung = (x, w) => x > 0 && x < w ? Math.sin(Math.PI * x / w) : 0;
const FPS = ctx => ctx.fps || 24;
const TT = (ctx, t) => ctx.tt ?? t;
const chinhCua = (ctx, id) => Object.keys(ctx.defs || {}).filter(k => k !== id && !ctx.defs[k].nen && ctx.nv[k] && ctx.defs[k].dien_xuat !== false);
export const batDX = (d, ctx) => ctx.dienXuat !== false && d.dien_xuat !== false && !d.nen && !d.khong_dien;
// câu của id đang nói/ sắp nói (trước 0,4 s)/ vừa nói (sau 1,4 s) tại T
function cauCua(ctx, id, T, truoc = 0.4, sau = 1.4) { let best = null; for (const l of ctx.thoai || []) { if (l.nv !== id) continue; const a = l.at, b = l.at + (l.dur || 0); if (T >= a - truoc && T < b + sau) { if (!best || Math.abs(T - (a + b) / 2) < Math.abs(T - (best.at + best.dur / 2))) best = l; } } return best; }
// câu người khác đang nói (gần nhất) — để người nghe phản ứng
function cauKhac(ctx, id, T, sau = 1.6) { let best = null; for (const l of ctx.thoai || []) { if (!l.nv || l.nv === id || !ctx.nv[l.nv] || l.nghi) continue; /* độc thoại nội tâm: người khác không nghe */ if (T >= l.at - 0.05 && T < l.at + (l.dur || 0) + sau && (!best || l.at > best.at)) best = l; } return best; }
function nguoiTruoc(ctx, l, tru) { let b = null; for (const x of ctx.thoai || []) if (x !== l && x.nv && x.nv !== tru && ctx.nv[x.nv] && !x.nghi && x.at < l.at && x.at > l.at - 10 && (!b || x.at > b.at)) b = x; return b?.nv || null; }
const dau = (ctx, id) => ctx.nv[id]?.diem('dau');

// ---------- ÁNH MẮT + HƯỚNG ĐẦU (gọi trong tuThe khi shot không ghi `nhin`) ----------
// trả { dau: Vector3 (đích quay đầu), mat: Vector3 (đích mắt — đi trước đầu, có liếc) } hoặc null
export function nhinDX(nv, d, t, ctx) {
  const T = TT(ctx, t), id = nv.id, hs = hoSo(nv, d), ds = chinhCua(ctx, id), me = nv.diem('dau'); if (!me) return null;
  const truoc = V(Math.sin(nv.root.rotation.y), 0, Math.cos(nv.root.rotation.y));
  let P = null, M = null, giu = false;
  // 1) tiếng động: quay về nguồn trễ 0,15–0,5 s, giữ 1,8 s
  for (const [ts, src] of ctx.tieng || []) { const tre = 0.15 + 0.35 * hash(id.length * 5 + ts, 3) * hs.tre; const u = T - ts - tre; if (u > -0.12 && u < 1.8) { const Q = typeof src === 'string' ? dau(ctx, src.replace(/^nv:/, '')) : V3(src); if (Q) { P = Q; M = Q; giu = true; } } }
  for (const [ts, src, lon] of suKien(ctx)) { if (src.ai === id) continue; const tre = 0.12 + 0.3 * hash(id.length * 9 + ts, 5) * hs.tre; const u = T - ts - tre; if (u > -0.1 && u < (lon ? 2.2 : 1.6)) { const Q = src.nv ? dau(ctx, src.nv) : src.vi; if (Q && Q.distanceTo(me) < 25) { P = Q; M = Q; giu = true; } } }
  const L0 = cauCua(ctx, id, T, 0.15, 0.3);
  if (!giu) { const Lv = L0 || cauKhac(ctx, id, T, 0); const Av = Lv && phanTich(Lv, FPS(ctx)); const ai = Lv && (L0 ? id : Lv.nv); const dv = ai && doCam(ctx.nv[ai]);
    if (Av && dv) for (const q of Av.tu) { if (q.k !== 'vat') continue; const x = T - Lv.at - q.t; if (x > -0.15 && x < 1.0) { const k = seg(x, -0.15, 0.1) * (1 - seg(x, 0.7, 1.0)); const base = L0 ? (dau(ctx, gan(ctx, nv, ds) || id) || dv) : dau(ctx, ai); P = base.clone().lerp(dv, L0 ? 0.75 * k : 0.45 * k); M = base.clone().lerp(dv, k); return { dau: P, mat: M }; } } } // nhắc tới đồ đang cầm: người nói liếc xuống đồ, người nghe nhìn theo
  if (!giu && L0) { // người nói: nhìn người mình đáp lời
    const ai = nguoiTruoc(ctx, L0, id); const dich = ai && ds.includes(ai) ? ai : gan(ctx, nv, ds); P = dich ? dau(ctx, dich) : null;
    const A = phanTich(L0, FPS(ctx)); const u = T - L0.at;
    if (P && L0.nghi && A.dur > 4) { // NHỊP NGHĨ (độc thoại dài): mỗi 3–4,5 s đổi điểm nhìn (xuống đất, xa, sang bên, về người/ vật), đầu theo chậm, mắt đi trước
      const n = nhipNghi(A, u); const Q = (k) => k < 0 ? P : me.clone().addScaledVector(truoc, 2.2).add(V(truoc.z * (hash(A.seed + k, 51) - 0.5) * 2.2, -1.2 + 1.3 * hash(A.seed + k, 52), -truoc.x * (hash(A.seed + k, 51) - 0.5) * 2.2));
      const k0 = n.i % 3 === 2 ? -1 : n.i; const k1 = (n.i + 1) % 3 === 2 ? -1 : n.i + 1; const Pa = Q(k0), Pb = Q(k1); P = Pa.clone().lerp(Pb, seg(n.x, n.d - 0.7, n.d)); M = Pa.clone().lerp(Pb, seg(n.x, n.d - 0.85, n.d - 0.6)); return { dau: P, mat: M }; }
    if (P && (['tram-tu', 'buon', 'nghen'].includes(A.cam) || L0.nghi) && A.dur > 1.2) { // cụp mắt/ nhìn xa khi buồn, trầm tư
      const k = seg(u, A.dur * 0.2, A.dur * 0.2 + 0.5) * (1 - seg(u, A.dur * 0.75, A.dur * 0.75 + 0.5)); const ben = hash(A.seed, 2) < 0.5 ? 1 : -1;
      const X = me.clone().addScaledVector(truoc, 2).add(V(truoc.z * 0.6 * ben, A.cam === 'tram-tu' ? -0.5 : -1.1, -truoc.x * 0.6 * ben)); P = P.clone().lerp(X, k); }
    if (!P) P = me.clone().addScaledVector(truoc, 4);
    M = P;
  } else if (!giu) {
    const L = cauKhac(ctx, id, T);
    if (L) { // người nghe: quay về người nói trễ 0,3–0,8 s; mắt đi trước
      const tre = clamp((0.3 + 0.5 * hash(id.length * 13 + Math.round(L.at * 10), 4)) * hs.tre, 0.25, 0.95); const u = T - L.at;
      const S = dau(ctx, L.nv); const pv = nguoiTruoc(ctx, L, L.nv); const Pv = (pv && pv !== id && ds.includes(pv) ? dau(ctx, pv) : null) || S;
      P = Pv.clone().lerp(S, seg(u, tre, tre + 0.45 / hs.toc)); M = Pv.clone().lerp(S, seg(u, tre - 0.14, tre + 0.04));
    } else if (dangDi(d, T)) { // ĐANG ĐI/ CHẠY (im lặng): nhìn đường phía trước về đích, 0,8 s cuối chuyển sang người/ điểm gần đích; thỉnh thoảng liếc sang bên
      const a = dangDi(d, T), dich = V(a.den[0], me.y, a.den[1]), huongDi = dich.clone().sub(V(a.tu[0], me.y, a.tu[1])); if (huongDi.lengthSq() < 1e-4) huongDi.copy(truoc); huongDi.normalize(); if (huongDi.dot(truoc) < -0.3) huongDi.copy(truoc); // đang bước lùi: nhìn phía trước mặt
      const xa = me.clone().addScaledVector(huongDi, 6).add(V(0, -0.35, 0)); const conLai = (a.t1 ?? 3) - T; let toi = null;
      if (conLai < 0.9) { const gd = ds.map(k => [k, ctx.nv[k].root.position.distanceTo(dich)]).sort((x, y) => x[1] - y[1])[0]; toi = gd && gd[1] < 3 ? dau(ctx, gd[0]) : dich.clone().addScaledVector(huongDi, 2); }
      const per = 2.6 + hash(id.length, 85), n = Math.floor(T / per), x = T - n * per; const liec = hash(n + id.length, 87) < 0.3 * hs.liec ? xung(x - 0.4, 0.9) : 0;
      const ben = me.clone().addScaledVector(huongDi, 3).add(V(huongDi.z * 2.5 * (hash(n, 88) < 0.5 ? 1 : -1), -0.3, -huongDi.x * 2.5 * (hash(n, 88) < 0.5 ? 1 : -1)));
      P = xa.clone().lerp(ben, liec * 0.6); if (toi) P.lerp(toi, seg(conLai, 0.9, 0.3)); M = xa.clone().lerp(ben, liec); if (toi) M.lerp(toi, seg(conLai, 1.0, 0.5));
    } else { // im lặng: nhìn người vừa nói/ người gần, thỉnh thoảng đưa mắt đi chỗ khác (không nhìn vô định)
      const ban = ds.length ? (lastNoi(ctx, T, id) || gan(ctx, nv, ds)) : null; const per = 5 + 2 * hash(id.length, 8), n = Math.floor((T + 3 * hash(id.length, 9)) / per), x = (T + 3 * hash(id.length, 9)) % per;
      const di = hash(n * 3 + id.length, 6) < 0.35 * hs.liec; const k = di ? seg(x, 0.3, 0.7) * (1 - seg(x, 1.9, 2.3)) : 0;
      const khac = me.clone().addScaledVector(truoc, 3).add(V(truoc.z * (hash(n, 4) - 0.5) * 2.4, -0.6 - 0.5 * hash(n, 5), -truoc.x * (hash(n, 4) - 0.5) * 2.4));
      const B0 = ban ? dau(ctx, ban) : me.clone().addScaledVector(truoc, 4).add(V(0, -0.15, 0)); P = B0.clone().lerp(khac, k); M = B0.clone().lerp(khac, seg(x, 0.2, 0.45) * (di ? 1 : 0) * (1 - seg(x, 1.8, 2.0)));
    }
  }
  if (!P) return null;
  // liếc nhỏ (saccade) chỉ ở mắt; giận = nhìn trừng không liếc; sợ = liếc nhanh hơn, rộng hơn
  const L1 = L0 || cauKhac(ctx, id, T); const cam = L1 ? phanTich(L1, FPS(ctx)).cam : 'thuong';
  const bien = cam === 'gian' || cam === 'het' ? 0 : (cam === 'so' ? 2 : 1) * hs.liec; const per = cam === 'so' ? 0.5 : 0.9 + 0.5 * hash(id.length, 11);
  const n = Math.floor(T / per); const r = me.distanceTo(M) || 1; const o = V((hash(n, 21) - 0.5) * 0.05, (hash(n, 22) - 0.5) * 0.03, (hash(n, 23) - 0.5) * 0.05).multiplyScalar(bien * r / 1.5);
  return { dau: P, mat: M.clone().add(o) };
}
// độc thoại dài chia nhịp 3–4,5 s (theo hạt giống câu): trả { i: nhịp thứ mấy, x: giây trong nhịp, d: dài nhịp }
function nhipNghi(A, u) { let a = 0, i = 0; while (i < 40) { const d = 3 + 1.5 * hash(A.seed + i, 53); if (u < a + d || a + d > A.dur + 2) return { i, x: u - a, d }; a += d; i++; } return { i, x: 0, d: 3 }; }
// sự kiện thu hút ánh mắt: hiệu ứng lớn trong shot (hu có `tu`) → [giờ, {vi|nv, ai (người gây ra)}, lớn?]; tính một lần
const SK_LON = new Set(['va-cham', 'no', 'bui-no', 'chay-tan', 'may-den', 'set', 'sam-set', 'hoa-cau']), SK = new Set([...SK_LON, 'phap-tran', 'cot-sang', 'kiem-khi', 'vong-chem', 'phi-kiem-la', 'cu-kiem', 'ban-tay-khi', 'khien-sang', 'hao-quang', 'loe-dau']);
function suKien(ctx) { if (ctx._sk) return ctx._sk; const o = [];
  for (const h of ctx.hu || []) { if (!SK.has(h.loai) || h.tu == null || h.nhin === false) continue; const vi = Array.isArray(h.vi) ? V3(h.vi) : Array.isArray(h.b) ? V3(h.b) : Array.isArray(h.tam) ? V3(h.tam) : null; const nvId = typeof h.nv === 'string' ? h.nv : null; if (!vi && !nvId) continue;
    o.push([h.tu, { vi, nv: vi ? null : nvId, ai: h.nv || h.a || null }, SK_LON.has(h.loai)]); }
  return (ctx._sk = o.sort((a, b) => a[0] - b[0]).filter((x, i, A) => !i || x[0] - A[i - 1][0] > 0.8)); }
function doCam(o) { if (!o?.camTay) return null; for (const c of Object.values(o.camTay)) if (c.obj?.visible) { c.obj.updateMatrixWorld(true); return c.obj.getWorldPosition(V()); } return null; }
function dangDi(d, T) { let c = null; for (const x of d.hd || []) if ((x.t0 ?? 0) <= T) c = x; return c && c.hd === 'di' && c.tu && c.den && T < (c.t1 ?? 3) ? c : null; }
function gan(ctx, nv, ds) { const me = nv.root.position; let b = null, bd = 1e9; for (const k of ds) { const dd = ctx.nv[k].root.position.distanceTo(me); if (dd < bd) { bd = dd; b = k; } } return b; }
function lastNoi(ctx, T, tru) { let b = null; for (const l of ctx.thoai || []) if (l.nv && l.nv !== tru && ctx.nv[l.nv] && l.at + (l.dur || 0) <= T && l.at + (l.dur || 0) > T - 6 && (!b || l.at > b.at)) b = l; return b?.nv || null; }

// ---------- chọn phản ứng người nghe ----------
function chonPU(cam, hs, A) {
  const l = hs.loai;
  switch (cam) {
    case 'gian': case 'het': return l === 'nhat' || l === 'nu' ? 'giat' : l === 'kieu' ? 'khinh' : (l === 'tram' || l === 'lanh') ? 'lanh' : cam === 'het' ? 'giat' : 'nhiu';
    case 'buon': case 'nghen': return l === 'kieu' || l === 'lanh' ? 'lanh' : 'cui';
    case 'so': case 'ngac': return l === 'tram' || l === 'lanh' ? 'nhiu' : 'ngac';
    case 'vui': return l === 'tram' || l === 'lanh' ? 'gat' : l === 'kieu' ? 'khinh' : 'mim';
    case 'kieu': return l === 'tram' || l === 'lanh' ? 'lanh' : l === 'kieu' ? 'khinh' : l === 'nhat' ? 'cui' : 'nhiu';
    case 'lanh': case 'uy': return l === 'kieu' ? 'nhiu' : 'gat';
    case 'tram-tu': case 'thi-tham': return l === 'kieu' ? 'khinh' : 'nhiu';
    default: return A.hoi ? 'nhiu' : 'gat';
  }
}

// ---------- THÂN + MẶT + TAY (gọi trong tuThe thay khối "đang nói" cũ) ----------
// o: { cur: hành động hiện tại, TAY: bảng tay dựng sẵn (hanhdong.js) }; trả true nếu đã lo chớp mắt
export function thanDX(nv, d, t, ctx, p, ex, o) {
  nv._dxCoY = false;
  const T = TT(ctx, t), id = nv.id, hs = hoSo(nv, d), cur = o.cur || {}, hd = cur.hd || 'dung', fps = FPS(ctx);
  const dung = hd === 'dung' || hd === 'nhin-xa', ngoi = hd === 'ngoi' || hd === 'toa-thien', di = hd === 'di';
  const tuDo = !cur.cui && !cur.tu_huong && !(cur.p && (cur.p.spine || cur.p.head || cur.p.drop)); // không phá tư thế người viết đặt riêng
  const mat = {}; const addM = (e, w) => { for (const [k, v] of Object.entries(e)) mat[k] = Math.max(mat[k] || 0, v * w); };
  let chop = 0; const blinkAt = (x) => { chop = Math.max(chop, xung(x, 0.15)); };
  // tư thế nền theo tính cách (đứng/ đi)
  if ((dung || di) && tuDo) { if (hs.cam) { p.head[0] += hs.cam; p.chest[0] -= 0.02; } if (hs.khom) { p.spine[0] += hs.khom; p.head[0] -= hs.khom * 0.6; } }
  if (hs.nen) addM(hs.nen, 1);
  // tay nghe theo tính cách (chỉ khi tay đang buông, đứng yên, không cầm đồ)
  // ĐỔI THẾ TAY THEO NHỊP HỘI THOẠI (K5 KINH-NGHIEM-TAP-52: > 3 câu liền phải đổi tư thế): tay buông (người viết không chọn) → cứ mỗi 2 câu trong shot chọn lại thế nghỉ theo tính cách, chuyển 0,7 s + nhích chân
  let curT = cur; if (dung && tuDo && (!cur.tay || cur.tay === 'buong') && d.doi_the !== false && o.TAY && tayRanh(nv, d, p, 'R', cur) && tayRanh(nv, d, p, 'L', cur)) {
    const ds2 = THE[hs.loai] || THE.thuong; const lines = (ctx.thoai || []).filter(l => !l.nghi).map(l => l.at).sort((x, y) => x - y); const tre = 0.5 * hash(id.length * 11 + (nv.ma || '').length, 71);
    const moc = []; for (let i = 1; i < lines.length; i += 2) moc.push(lines[i] + tre - 0.2); for (let x = 7 + 2 * tre; x < T + 0.1; x += 7) if (!moc.some(m => Math.abs(m - x) < 2.5)) moc.push(x); moc.sort((x, y) => x - y); // mốc đổi thế: mỗi 2 câu, hoặc mỗi ~7 s nếu lâu không có câu mới
    const kh = moc.filter(m => m <= T).length; const chon = k => k <= 0 ? (hs.tay_nghe || ds2[0]) : ds2[Math.floor(hash(id.length * 7 + k, 73 + (nv.ma || '').length) * ds2.length)];
    const moi = chon(kh), cu = chon(kh - 1); const tS = kh > 0 ? moc[kh - 1] : -9; const k = kh > 0 && moi !== cu ? seg(T, tS, tS + 0.7) : 1;
    const ap = (ten, w) => { if (!ten || ten === 'buong' || !o.TAY[ten] || w <= 0) return; const q = o.TAY[ten](t); for (const key of Object.keys(q)) { const x = p[key], y = q[key]; p[key] = y?.isVector3 && x?.isVector3 ? x.clone().lerp(y, w) : (w > 0.5 ? y : x); } };
    if (k < 1) { const h0 = { ...p }; ap(cu, 1); const pa = { handL: p.handL, handR: p.handR }; Object.assign(p, { handL: h0.handL, handR: h0.handR, elbowL: h0.elbowL, elbowR: h0.elbowR }); ap(moi, 1); p.handL = pa.handL.clone().lerp(p.handL, k); p.handR = pa.handR.clone().lerp(p.handR, k);
    }
    else ap(moi, 1);
    if (kh > 0) { const bk = xung(T - tS - 0.1, 0.45), sg = kh % 2 ? 1 : -1, dd = seg(T, tS, tS + 0.6); if (p.footL?.isVector3) p.footL = p.footL.clone().add(V(0, 0.035 * bk, 0.02 * bk)); p.hipX = (p.hipX || 0) + 0.02 * sg * dd; p.hipRoll = (p.hipRoll || 0) + 0.035 * sg * dd; } // mỗi mốc: nhích chân + dồn trọng tâm sang bên kia
    if (k >= 1 ? moi && moi !== 'buong' : true) { p.dangNoi = 1; curT = { ...cur, tay: k < 0.5 ? cu : moi }; } }
  const rR = tayRanh(nv, d, p, 'R', curT), rL = tayRanh(nv, d, p, 'L', curT);
  const L0 = cauCua(ctx, id, T); let noiK = 0;
  if (L0) { // ======== NGƯỜI NÓI ========
    const A = phanTich(L0, fps), u = T - L0.at, th = THAN[A.cam] || THAN.thuong, nang = hs.nang * th[2];
    const w = seg(u, -0.35, 0) * (1 - seg(u, A.dur + 0.2, A.dur + 1.2)); noiK = seg(u, -0.1, 0.1) * (1 - seg(u, A.dur, A.dur + 0.3));
    addM(MAT[A.cam] || MAT.thuong, w * hs.bieu);
    // nhấn: đầu gật nhẹ + mặt đậm lên một chút
    let beat = 0; for (const [tb, e] of A.nhan) beat = Math.max(beat, nay((u - tb + 0.05) * hs.toc, 0.08, 0.3) * e);
    if (!L0.nghi) { p.head[0] += 0.05 * th[4] * Math.min(1.2, hs.nang + 0.3) * beat * noiK; for (const k of Object.keys(MAT[A.cam] || {})) if (k !== 'blink') mat[k] = Math.min(1, (mat[k] || 0) * (1 + 0.25 * beat)); }
    // lắc/ gật theo từ
    for (const q of A.tu) { const x = (u - q.t) * hs.toc; if (q.k === 'lac' && x > 0 && x < 0.6) p.head[1] += 0.1 * Math.sin(x / 0.6 * Math.PI * 4) * xung(x, 0.6) * (0.5 + hs.nang); if (q.k === 'gat' && x > 0 && x < 0.5) p.head[0] += 0.09 * xung(x, 0.5); }
    // câu hỏi: nghiêng đầu cuối câu · câu thường: đầu đưa nhẹ theo lời (giữ nhịp sống cũ, nhỏ hơn với người trầm)
    if (A.hoi) { const k = seg(u, A.dur - 0.7, A.dur - 0.2) * (1 - seg(u, A.dur + 0.5, A.dur + 1.2)); p.head[2] += 0.07 * k; p.head[0] -= 0.03 * k; addM({ surprised: 0.2 }, k); }
    const sd = hash((nv.ma || '').length, 13) * 6, sg = Math.min(1, hs.nang + 0.25) * noiK;
    p.head[0] += (0.03 * Math.sin(t * 4.3 * hs.toc + sd) + 0.02 * Math.sin(t * 1.7)) * sg; p.spine[1] = (p.spine[1] || 0) + 0.04 * Math.sin(t * 0.9 + sd) * sg; p.head[2] += 0.03 * Math.sin(t * 0.7 + sd) * sg;
    // DIỄN BẰNG CẢ THÂN: giận/ quát → nửa bước tới người nghe; sợ/ ngạc nhiên → lùi nửa bước; buồn/ nghẹn → chùng người (hông hạ, gối khuỵu nhẹ)
    if (dung && tuDo && p.pos && !L0.nghi && d.buoc_cam !== false) { const bc = { gian: 0.1, het: 0.16, so: -0.1, ngac: -0.07 }[A.cam] || 0;
      const ai2 = gan(ctx, nv, chinhCua(ctx, id)), gd = ai2 ? ctx.nv[ai2].root.position.distanceTo(p.pos) : 9; const du = bc > 0 ? clamp((gd - 0.9) / 0.6) : 1; // đứng gần rồi thì không bước tới nữa
      if (bc && du > 0) { const kb = seg(u, -0.15, 0.3) * (1 - seg(u, A.dur + 0.8, A.dur + 1.6)) * Math.min(1, hs.nang + 0.3) * du; const hh = p.heading; p.pos = p.pos.clone().add(V(Math.sin(hh), 0, Math.cos(hh)).multiplyScalar(bc * kb * (nv.root.scale.x || 1)));
        const st = xung(u + 0.1, 0.4) + xung(u - A.dur - 0.9, 0.4); const chan = bc > 0 ? 'footR' : 'footL'; if (p[chan]?.isVector3) p[chan] = p[chan].clone().add(V(0, 0.04 * st, 0)); }
      if (A.cam === 'buon' || A.cam === 'nghen') { const kb = seg(u, -0.2, 0.6) * (1 - seg(u, A.dur + 0.5, A.dur + 1.5)); p.drop = (p.drop || 0) + 0.02 * kb; p.chest[0] += 0.04 * kb; } }
    // thân theo cảm xúc
    if (tuDo && (dung || ngoi)) { p.spine[0] += th[0] * w; p.head[0] += th[1] * w; }
    // lấy hơi trước câu: ngực nhô, hé môi
    { const x = u + 0.45; const k = xung(x, 0.5); p.chest[0] -= 0.02 * k; p.head[0] -= 0.015 * k; mat.aa = Math.max(mat.aa || 0, 0.08 * k); }
    // thở theo cảm xúc + thở dài sau câu buồn
    if (A.cam === 'tho-doc') { p.chest[0] += 0.03 * Math.sin(T * 2 * Math.PI / 1.1); p.spine[0] += 0.012 * Math.sin(T * 2 * Math.PI / 1.1); }
    if (A.cam === 'so') p.chest[0] += 0.015 * Math.sin(T * 2 * Math.PI / 1.5);
    if (A.cam === 'buon' || A.cam === 'nghen') { const x = u - A.dur - 0.1; const k = xung(x, 1.3); p.chest[0] -= 0.025 * Math.sin(Math.PI * clamp(x / 0.5)) * (x < 0.5 ? 1 : 0); p.spine[0] += 0.03 * k; p.head[0] += 0.04 * k; }
    // nhịp nghĩ: mỗi lần đổi điểm nhìn thì nghiêng đầu khác đi, thở ra nhẹ, chớp
    if (L0.nghi && A.dur > 4) { const n = nhipNghi(A, u); const lech = (hash(A.seed + n.i, 55) - 0.5) * 0.1, truocL = (hash(A.seed + n.i - 1, 55) - 0.5) * 0.1; p.head[2] += lerp(truocL, lech, seg(n.x, 0, 0.8)) * seg(u, 0, 0.5) * (1 - seg(u, A.dur, A.dur + 0.8)); const k = xung(n.x - 0.1, 1.2) * (n.i ? 1 : 0); p.chest[0] += 0.015 * k; p.spine[0] += 0.012 * k; blinkAt(n.x - (n.d - 0.8)); }
    // cử chỉ tay theo cụm câu (không cử chỉ khi độc thoại nội tâm)
    if (!L0.nghi && (dung || ngoi) && (rR || rL)) { const ai3 = gan(ctx, nv, chinhCua(ctx, id)); const gan3 = ai3 && p.pos && ctx.nv[ai3].root.position.distanceTo(p.pos) < 1.15; // đứng sát: chỉ tay → nắm tay (không chọc vào mặt)
      cuChi(p, gan3 ? { ...A, cum: A.cum.map(c => c[2] === 'chi' ? [c[0], c[1], 'nam'] : c) } : A, u, nang, hs, rR, rL, ngoi, o.TAY); }
    // TAY KHOÁ (chắp/ bão quyền/ khoanh/ hai tay trước bụng): cả cụm tay nhấn theo âm nhấn + nhấc nhẹ theo cụm câu → không đứng im suốt câu dài
    if (!L0.nghi && !rR && !rL && (dung || ngoi) && KHOA.has(curT.tay || '') && p.handR && p.handL && !p.handR.isWorld && !p.handL.isWorld) {
      let b2 = 0; for (const [tb, e] of A.nhan) b2 = Math.max(b2, nay((u - tb + 0.06) * hs.toc, 0.07, 0.25) * e);
      let c2 = 0; A.cum.forEach(([a0, b0], j) => { if (hash(A.seed + j, 61) < 0.5) c2 = Math.max(c2, seg(u, a0 - 0.2, a0 + 0.2) * (1 - seg(u, b0, b0 + 0.4))); });
      const dyk = (-0.03 * b2 + 0.035 * c2) * Math.min(1, hs.nang + 0.3) * noiK; const dzk = (0.012 * b2 + 0.03 * c2) * noiK;
      p.handR = p.handR.clone().add(V(0, dyk, dzk)); p.handL = p.handL.clone().add(V(0, dyk, dzk)); p.dangNoi = 1; }
    // ĐỔI DÁNG THEO CỤM CÂU: mỗi cụm một thế đầu/ thân (nghiêng, xoay nhẹ, dồn hông) — câu dài, cận dài không còn tĩnh lặp
    if (!L0.nghi && A.cum.length) { let hy = 0, hr = 0, hx = 0; for (let j = 0; j < A.cum.length; j++) { const [a0, b0] = A.cum[j]; const w = seg(u, a0 - 0.3, a0 + 0.35) * (j === A.cum.length - 1 ? 1 - seg(u, A.dur + 0.3, A.dur + 1.2) : 1 - seg(u, b0 - 0.1, b0 + 0.35));
        hy += (hash(A.seed + j, 63) - 0.5) * 0.14 * w; hr += (hash(A.seed + j, 64) - 0.5) * 0.09 * w; hx += (hash(A.seed + j, 65) < 0.5 ? -1 : 1) * 0.018 * w; }
      const m2 = Math.min(1, hs.nang + 0.35); p.head[1] += hy * m2; p.head[2] += hr * m2; p.neck[1] += hy * 0.4 * m2; if (dung && tuDo) { p.hipX = (p.hipX || 0) + hx * m2; p.hipRoll = (p.hipRoll || 0) + hx * 1.6 * m2; } }
    // chớp ở chỗ ngắt hơi + sau câu
    for (const [g0] of A.nghi) if (hash(A.seed + Math.round(g0 * 10), 3) < 0.6) blinkAt(u - g0 - 0.02);
    blinkAt(u - A.dur - 0.12);
    chop = Math.max(chop, chopNen(T, id, hs, th[3]));
    p.dangNoi = 1;
  } else { // ======== NGƯỜI NGHE / IM LẶNG ========
    const L = cauKhac(ctx, id, T, 2.2);
    let chuKy = 1;
    for (const [ts, src, lon] of suKien(ctx)) { if (!lon || src.ai === id || d.phan_ung === false) continue; const Q = src.vi || (src.nv && dau(ctx, src.nv)); if (!Q || Q.distanceTo(nv.diem('dau')) > 8) continue; const k = nay(T - ts - 0.1, 0.07, 0.5) * hs.phan; if (k < 0.01) continue;
      p.head[0] -= 0.12 * k; p.spine[0] -= 0.06 * k; addM({ surprised: 0.6, 'tro-mat': 0.5 }, k); blinkAt(T - ts - 0.55); } // sự kiện lớn gần: giật mình
    if (L && d.phan_ung !== false) {
      const A = phanTich(L, fps), u = T - L.at, tre = clamp((0.3 + 0.5 * hash(id.length * 13 + Math.round(L.at * 10), 4)) * hs.tre, 0.25, 0.95);
      const thu = (d.phan_ung || []).filter(([tp]) => T >= tp - 0.05 && T < tp + 3).pop(); // phản ứng viết tay
      const loai = thu ? thu[1] : chonPU(A.cam, hs, A); const R = PU[loai] || PU.gat; const k0 = thu ? T - thu[0] : u - (R.kieu === 'giat' ? tre * 0.55 : tre);
      const giu = seg(k0, 0, 0.35 / hs.toc) * (1 - seg(u, A.dur + 0.6, A.dur + 1.8)); const phan = hs.phan;
      if (R.kieu === 'giat' && dung && tuDo && p.pos && d.buoc_cam !== false) { const kl = seg(k0, 0, 0.25) * (1 - seg(u, A.dur + 1.0, A.dur + 1.8)) * phan; const S2 = ctx.nv[L.nv]?.root.position; if (S2 && S2.distanceTo(p.pos) < 3.5) { const dx = p.pos.x - S2.x, dz = p.pos.z - S2.z, n = Math.hypot(dx, dz) || 1; p.pos = p.pos.clone().add(V(dx / n, 0, dz / n).multiplyScalar(0.09 * kl * (nv.root.scale.x || 1))); if (p.footL?.isVector3) p.footL = p.footL.clone().add(V(0, 0.04 * xung(k0, 0.35), 0)); } } // giật mình khi bị quát gần: lùi nửa bước
      if (R.kieu === 'giat') { const k = nay(k0, 0.07, 0.6); p.head[0] += R.dau[0] * k * phan; p.head[2] += R.dau[2] * k * phan; p.spine[0] -= 0.07 * k * phan; p.hipZ = (p.hipZ || 0) - 0.02 * k * phan; addM(R.mat, Math.max(k, 0.35 * giu) * phan); blinkAt(k0 - 0.35); chuKy = 0.6; }
      else if (R.kieu === 'gat') { const x = k0 * hs.toc; p.head[0] += 0.09 * phan * (xung(x, 0.45) + (hs.loai === 'nhat' ? 0.7 * xung(x - 0.5, 0.4) : 0)); addM(R.mat, giu); blinkAt(x - 0.05); }
      else if (R.kieu === 'quay') { const k = seg(u, A.dur - 0.2, A.dur + 0.4) * (1 - seg(u, A.dur + 1.8, A.dur + 2.2)); p.head[1] += 0.45 * k * (hash(id.length, 2) < 0.5 ? 1 : -1); p.neck[1] += 0.15 * k; addM(R.mat, Math.max(k, giu)); nv._dxCoY = k > 0.2; }
      else { p.head[0] += R.dau[0] * giu * phan; p.head[1] += R.dau[1] * giu * phan * (hash(id.length, 2) < 0.5 ? 1 : -1); p.head[2] += R.dau[2] * giu * phan; addM(R.mat, giu * phan); if (loai === 'khinh' && A.dur > 2.5) { const k = seg(u, A.dur - 0.1, A.dur + 0.5) * (1 - seg(u, A.dur + 1.6, A.dur + 2.1)); p.head[1] += 0.35 * k; nv._dxCoY = k > 0.2; } }
      blinkAt(u - tre + 0.06); // chớp khi đảo mắt sang người nói
      // người nói ở sau lưng/ bên hông (> 60°): xoay người về phía họ (nhích hai chân), không chỉ vặn cổ — T52: quần chúng quay lưng người nói
      if (dung && tuDo && d.xoay_nghe !== false && ctx.nv[L.nv] && p.pos && !d.theo_nv && !ctx.defs?.[L.nv]?.theo_nv && !d.theo && !ctx.defs?.[L.nv]?.theo && Math.hypot(ctx.nv[L.nv].root.position.x - p.pos.x, ctx.nv[L.nv].root.position.z - p.pos.z) > 0.6 * (nv.root.scale.x || 1)) { /* CHỐT CHỐNG XOAY VÒNG — ĐỪNG XOÁ (chốt thứ hai ở shot.html) */ const sp = ctx.nv[L.nv].root.position; let lech = Math.atan2(sp.x - p.pos.x, sp.z - p.pos.z) - p.heading; lech = Math.atan2(Math.sin(lech), Math.cos(lech));
        if (Math.abs(lech) > 1.05) { const kx = seg(u, tre + 0.1, tre + 0.1 + Math.max(0.7 / hs.toc, (Math.abs(lech) - 0.7) / Math.PI * 1.5)) * (1 - seg(u, A.dur + 1.4, A.dur + 2.2)); p.heading += (Math.abs(lech) - 0.7) * Math.sign(lech) * kx;
          const b1 = xung(u - tre - 0.1, 0.35), b2 = xung(u - tre - 0.42, 0.35); if (p.footR?.isVector3) p.footR = p.footR.clone().add(V(0, 0.04 * b1, 0)); if (p.footL?.isVector3) p.footL = p.footL.clone().add(V(0, 0.04 * b2, 0)); } }
      // gật đệm theo nhịp nhấn người nói (trễ 0,35 s)
      if (!['giat', 'quay', 'khinh'].includes(loai)) for (let i = 0; i < A.nhan.length; i++) { if (hash(i * 7 + A.seed + id.length, 17) > hs.gat) continue; p.head[0] += 0.045 * phan * xung((u - A.nhan[i][0] - 0.35) * hs.toc, 0.4); }
      // đổi trọng tâm một lần mỗi câu nghe (nhích hông) — hết "tượng"
      { const x = u - tre - 0.6; const k = xung(x, 1.6); const b = hash(A.seed + id.length, 19) < 0.5 ? 1 : -1; p.hipX = (p.hipX || 0) + 0.02 * k * b; p.hipRoll = (p.hipRoll || 0) + 0.035 * k * b; p.spine[2] = (p.spine[2] || 0) - 0.02 * k * b; }
      // sắp tới lượt mình: lấy hơi, hé môi
      const toi = (ctx.thoai || []).find(x => x.nv === id && x.at > T && x.at - T < 0.5); if (toi) { const k = xung(T - toi.at + 0.5, 0.5); p.chest[0] -= 0.02 * k; mat.aa = Math.max(mat.aa || 0, 0.06 * k); }
    }
    // nhịp sống khi nghe/ im lặng: đầu trôi chậm, thân lắc rất nhẹ (chu kỳ riêng mỗi người) — hết "tượng" giữa hai phản ứng
    { const f = 1 / Math.max(0.85, hs.toc), ph = 7 * hash(id.length * 3 + (nv.ma || '').length, 29); p.head[0] += 0.022 * Math.sin(T * 0.83 / f + ph) + 0.016 * Math.sin(T * 1.9 + ph * 2.3); p.head[1] += 0.05 * Math.sin(T * 0.68 / f + ph * 1.7); p.head[2] += 0.018 * Math.sin(T * 0.37 / f + ph * 0.6); p.spine[2] = (p.spine[2] || 0) + 0.012 * Math.sin(T * 0.29 + ph); }
    // NHẤP TRÀ/ RƯỢU trong khoảng lặng: tay đang cầm chén/ bát/ hồ lô, không ai nói ≥ 2,2 s quanh đó → đưa lên miệng 0,5 s, nhấp 0,8 s, hạ xuống (V2 backlog: ngồi nói có động tác với đồ)
    { const UONG = new Set(['chen', 'bat', 'ho-lo', 'ho-lo-kho', 'ho-lo-tia', 'binh-su']); for (const [sd, key] of [['right', 'handR'], ['left', 'handL']]) { const c = nv.camTay?.[sd]; if (!c?.obj?.visible || !UONG.has(c.ten) || !p[key] || p[key].isWorld || d.nhap === false) continue;
        const moc = (ctx.thoai || []).filter(l => !l.nghi).map(l => [l.at, l.at + (l.dur || 0)]); let t0 = null; const per = 5 + 3 * hash(id.length, 91); const n = Math.floor(T / per), tc = n * per + per * (0.2 + 0.5 * hash(n + id.length, 93));
        if (hash(n * 5 + id.length, 95) < 0.55 && !moc.some(([a0, b0]) => a0 < tc + 2.0 && b0 > tc - 0.2)) t0 = tc; if (t0 == null) continue; const x = T - t0; if (x < 0 || x > 2) continue;
        const k = seg(x, 0, 0.5) * (1 - seg(x, 1.3, 1.9)), ng = seg(x, 0.4, 0.6) * (1 - seg(x, 1.2, 1.4)); const dy = ngoi ? 0.02 - (p.drop || 0) : 0, sx = sd === 'left' ? -1 : 1;
        nv.root.updateMatrixWorld(true); const sc = nv.root.scale.x || 1, h = nv.root.rotation.y; const Mw = nv.diem('dau').add(V(Math.sin(h) * 0.14 * sc, -0.13 * sc, Math.cos(h) * 0.14 * sc)); // trước miệng thật của người này (đồ cầm ở dưới lòng tay)
        const Hw = nv.root.localToWorld(p[key].clone().multiplyScalar(nv.s)); const W2 = Hw.lerp(Mw, k); W2.isWorld = true; p[key] = W2; p['elbow' + (sd === 'left' ? 'L' : 'R')] = V(-0.7 * sx, -0.6, 0); p.head[0] -= 0.14 * ng; p.neck[0] -= 0.05 * ng; p.dangNoi = 1; break; } }
    // VẬN CÔNG khi toạ thiền im lặng (review T54: tu luyện dài một người): mỗi 6–8 s hít sâu, ngực nâng, đầu ngẩng nhẹ, mày nhíu (gắng sức), thở ra chậm
    if (hd === 'toa-thien' && !L) { const per = 6 + 2 * hash(id.length, 81), n = Math.floor(T / per), x = T - n * per; const kh = xung(x - 0.3, 2.2), kth = xung(x - 2.3, 2.6); const gs = hash(n + id.length, 83) < 0.6 ? 1 : 0.3;
      p.chest[0] -= 0.035 * kh; p.spine[0] -= 0.015 * kh; p.head[0] -= 0.03 * kh; p.chest[0] += 0.02 * kth; addM({ 'nhiu-may': 0.4 * gs, angry: 0.12 * gs }, xung(x - 0.8, 2.4)); }
    // lóng ngóng (đệ tử nhỏ): nhích chân, tay táy máy
    if (hs.loay && dung && tuDo) { const x = T + 2 * hash(id.length, 31); p.hipX = (p.hipX || 0) + 0.012 * Math.sin(x * 1.3); if (rR && p.handR && !p.handR.isWorld) p.handR = p.handR.clone().add(V(0.02 * Math.sin(x * 2.1), 0.015 * Math.sin(x * 1.7), 0.02 * Math.sin(x * 2.9))); if (rL && p.handL && !p.handL.isWorld) p.handL = p.handL.clone().add(V(0.015 * Math.sin(x * 1.9 + 1), 0, 0.015 * Math.sin(x * 2.3))); }
    // tay khi nghe theo tính cách (kiêu: chắp sau lưng; lão: một tay sau lưng) — chỉ thay tay buông
    if (false && hs.tay_nghe && dung && tuDo && (!cur.tay || cur.tay === 'buong') && o.TAY?.[hs.tay_nghe] && rR && rL) { /* đã gộp vào ĐỔI THẾ TAY */ const q = o.TAY[hs.tay_nghe](t); const k = sm(clamp((T - (cur.t0 ?? 0)) / 0.6)); for (const key of Object.keys(q)) { const a = p[key], b = q[key]; p[key] = b?.isVector3 && a?.isVector3 ? a.clone().lerp(b, k) : (k > 0.5 ? b : a); } }
    chop = Math.max(chop, chopNen(T, id, hs, chuKy));
  }
  if (L0) { const f = 1 / Math.max(0.85, hs.toc), ph = 7 * hash(id.length * 3 + (nv.ma || '').length, 29); p.head[1] += 0.03 * Math.sin(T * 0.68 / f + ph * 1.7); p.head[2] += 0.012 * Math.sin(T * 0.37 / f + ph * 0.6); } // người nói cũng trôi đầu chậm (clip đứng trên Mac chỉ để lại 65% chuyển động đầu)
  // trộn mặt: biểu cảm shot viết tay (bieucam/ bieucam_co) là chính — hệ tự động chỉ phụ hoạ
  const coTay = ['happy', 'angry', 'sad', 'surprised', 'relaxed'].some(k => (ex[k] || 0) > 0.15);
  for (const [k, v] of Object.entries(mat)) { if (k === 'blink') { if (!(ex.blink > 0.3)) ex.blink = Math.max(ex.blink || 0, v); continue; } ex[k] = Math.max(ex[k] || 0, v * (coTay ? 0.35 : 1)); }
  if (!d.khong_chop && !(ex.blink > 0.5)) ex.blink = Math.max(ex.blink || 0, chop);
  nv._dxNoi = noiK;
  return true;
}
// chớp nền: chu kỳ theo hồ sơ × cảm xúc, lệch ngẫu nhiên mỗi lần, đôi khi chớp đôi
function chopNen(T, id, hs, mul) { const per = hs.chop * mul; const n = Math.floor(T / per); let c = 0;
  for (const m of [n - 1, n]) { const s = m * per + hash(m * 3 + id.length, 41) * per * 0.6; c = Math.max(c, xung(T - s, 0.15)); if (hash(m + id.length, 43) < 0.15) c = Math.max(c, xung(T - s - 0.3, 0.13)); } return c; }
// thế tay nghỉ luân phiên theo tính cách (null = buông); không dùng chống nạnh (B6)
const THE = { thuong: [null], tram: [null, 'sau', null, 'sau'], lanh: ['sau', null, 'sau'], kieu: ['sau', 'sau', null, 'sau'], lao: ['mot-tay-sau', 'sau', 'mot-tay-sau', null], nu: [null], nhat: [null] }; // khoanh: IK bẻ một tay chìa ra; một-tay-sau nhìn nghiêng như chống nạnh → chỉ lão giả dùng
const KHOA = new Set(['chap', 'om-quyen', 'khoanh', 'om-sach', 'trao', 'om-nguc', 'ket-an']); // tư thế tay hai tay liền nhau: cả cụm nhấn theo nhịp
function tayRanh(nv, d, p, s, cur) { const key = 'hand' + s; if (!p[key] || p[key].isWorld) return false; if (nv.camTay?.[s === 'R' ? 'right' : 'left']?.obj?.visible) return false;
  if ((d.cam || []).some(c => c[1] === (s === 'R' ? 'rightHand' : 'leftHand'))) return false; const tay = cur.tay; const hd = cur.hd || 'dung';
  if (hd === 'ngoi') return (!tay || tay === 'dui') ? (s === 'R' ? true : 'hai') : false; // ngồi: tay trái chỉ theo cử chỉ hai tay if (hd === 'toa-thien') return false;
  if (hd === 'tu-the') return !cur.p?.['hand' + s] && (!tay || tay === 'buong');
  if (!tay || tay === 'buong' || tay === 'giai-thich') return true; if (tay === 'mot-tay-sau' || tay === 'sau') return s === 'R' ? (tay === 'sau' ? 'sau' : true) : false; return false; } // chắp sau lưng: chỉ rút tay phải ra khi câu có lực
// cử chỉ theo cụm: mỗi cụm một kiểu, vào trước 0,25 s (chuẩn bị), nhấn theo âm nhấn, nhả 0,45 s sau cụm; hai cụm liền nhau chuyển thẳng
function cuChi(p, A, u, nang, hs, rR, rL, ngoi, TAY) {
  const amp = clamp(nang, 0, 1.15) * (ngoi ? 0.7 : 1); const dy = ngoi ? -(p.drop || 0) + 0.02 : 0, dz = ngoi ? 0.05 : 0; const tocv = hs.toc;
  for (const [s, ok] of [['R', rR], ['L', rL]]) { if (!ok || (ok === 'sau' && nang < 0.6)) continue; let W = 0; const acc = { h: V(), e: V(), w: [0, 0, 0] }; let fing = null, fw = 0;
    for (const [a, b, g] of A.cum) { if (g === '-') continue; const hai = /2$/.test(g), gg = g.replace('2', ''); if (s === 'L' && !hai && !(rL && !rR)) continue; const q = CU[gg]; if (!q) continue;
      const w = seg(u, a - 0.25 / tocv, a + 0.08) * (1 - seg(u, b + 0.1, b + 0.45 / tocv)); if (w <= 0) continue;
      let beat = 0; for (const [tb, e] of A.nhan) if (tb >= a - 0.1 && tb < b) beat = Math.max(beat, nay((u - tb + 0.06) * tocv, 0.07, 0.22) * e);
      const sx = s === 'L' ? -1 : 1; const h = V(q[0][0] * sx, q[0][1] + dy - (gg === 'nhan' ? 0.06 : 0.035) * beat, q[0][2] + dz + 0.015 * beat);
      acc.h.addScaledVector(h, w); acc.e.addScaledVector(V(q[1][0] * sx, q[1][1], q[1][2]), w); for (let i = 0; i < 3; i++) acc.w[i] += q[3][i] * w; W += w; if (w > fw) { fw = w; fing = q[2]; } }
    if (W <= 0.001) continue; const key = 'hand' + s; const rest = p[key]; const k = Math.min(1, W) * Math.min(1, amp);
    const H = acc.h.multiplyScalar(1 / W); const a2 = Math.min(1, 0.5 + 0.5 * amp); const tgt = V(H.x, lerp(0.88 + dy, H.y, a2), lerp(0.14 + dz, H.z, a2)); p[key] = rest.clone().lerp(tgt, Math.min(1, W)); // người trầm: cử chỉ nhỏ, thấp, vẫn ở trước thân
    if (k > 0.25) { p['elbow' + s] = acc.e.multiplyScalar(1 / W); p['wrist' + s] = acc.w.map(x => x / W * Math.min(1, W)); if (k > 0.4) p['fing' + s] = fing; } p.dangNoi = 1; }
}

// ---------- KIỂM TRA TỰ ĐỘNG mỗi khung (shot.html gọi sau khi đặt tư thế mọi nhân vật) ----------
const KD = { im: {}, truot: {}, mat: {}, xoay: {}, bao: new Set() };
export function kiemDienXuat(NV, defs, ctx, tt, frame, fps, S) {
  if (S.dien_xuat === false || S.kiem_dien_xuat === false) return;
  const bao = (key, s) => { if (KD.bao.has(key)) return; KD.bao.add(key); const m = 'KIEM ' + (S.ma || '') + ': diễn xuất — ' + s; console.warn(m); (window._kiemDX ||= []).push(m); };
  const coThoai = (ctx.thoai || []).some(l => !l.nghi && tt >= l.at - 0.2 && tt < l.at + (l.dur || 0) + 0.5); // độc thoại nội tâm không tính (không ai nghe)
  const BAY = new Set(['dung-kiem', 'cuoi-ngua', 'bi-kep', 'roi', 'bi-day', 'nga', 'lan', 'nhay', 'nhay-xuong', 'treo', 'tut-day', 'nam', 'nam-ngat', 'bo']); // không xét trượt chân (bay, cưỡi, ngã, nằm)
  for (const [id, d] of Object.entries(defs)) { const nv = NV[id]; if (!nv || d.nen || d.da || !nv.vrm?.scene?.visible) continue;
    const hdNay = (() => { let c = (d.hd || [])[0]; for (const x of d.hd || []) if ((x.t0 ?? 0) <= tt) c = x; return c?.hd || 'dung'; })();
    const TINH = new Set(['quy', 'nam', 'nam-ngat', 'toa-thien', 'bo', 'treo', 'ngoi-bet']); // quỳ lạy, nằm, toạ thiền: tĩnh là đúng
    // 1) đứng đơ: lấy mẫu 4 lần/ s, cửa sổ 3 s, đầu xoay < 0,03 rad và hai tay nhích < 2 cm trong lúc có thoại
    if (frame % Math.max(1, Math.round(fps / 4)) === 0) { const q = nv.B('head')?.getWorldQuaternion(new THREE.Quaternion()); const hR = nv.B('rightHand')?.getWorldPosition(V()), hL = nv.B('leftHand')?.getWorldPosition(V());
      const r = (KD.im[id] ||= []); if (!coThoai || TINH.has(hdNay)) r.length = 0; else if (q && hR && hL) { r.push([q, hR, hL, tt]); while (r.length && tt - r[0][3] > 3.0) r.shift();
        if (r.length >= 11 && tt - r[0][3] >= 2.9) { let gq = 0, gh = 0; for (const x of r) { gq = Math.max(gq, x[0].angleTo(r[0][0])); gh = Math.max(gh, x[1].distanceTo(r[0][1]), x[2].distanceTo(r[0][2])); }
          if (gq < 0.03 && gh < 0.02) bao('im' + id, `${id} (${nv.ma}) đứng đơ > 3 s lúc có thoại (t≈${tt.toFixed(1)}) — thêm hành động/ bỏ "khong_dien"`); } } }
    // 2) trượt chân: bàn chân sát đất mà trượt ngang > 0,45 m/s cộng dồn > 0,5 s
    { const fL = nv.B('leftFoot')?.getWorldPosition(V()), fR = nv.B('rightFoot')?.getWorldPosition(V()); const k = id + 'chan'; const tr = KD.truot[k];
      const t0Nay = (() => { let c = 0; for (const x of d.hd || []) if ((x.t0 ?? 0) <= tt) c = x.t0 ?? 0; return c; })(); const sc = nv.root.scale.x || 1;
      if (fL && fR && !BAY.has(hdNay) && !d.theo && !d.theo_nv && tt - t0Nay > 0.6) { const tru = fL.y <= fR.y ? 'L' : 'R', f = tru === 'L' ? fL : fR; const sat = f.y - nv.root.position.y < 0.11 * sc && Math.abs(fL.y - fR.y) > 0.015 * sc; // chỉ bàn chân trụ (thấp hơn rõ) — chân đang vung sát đất khi chạy không tính
        if (tr && tr.f === frame - 1 && sat && tr.sat && tr.tru === tru) { const v = Math.hypot(f.x - tr.x, f.z - tr.z) * fps; if (v > 0.45 && v < 6) { tr.n = (tr.n || 0) + 1; tr.vmax = Math.max(tr.vmax || 0, v); }
          if (tr.n > fps * 0.5) bao('tr' + id, `${id} (${nv.ma}) trượt chân (${tr.vmax.toFixed(2)} m/s, t≈${tt.toFixed(1)}) — sửa tốc độ/ nhịp bước (hd di: t0/t1, chuky)`); }
        KD.truot[k] = { f: frame, x: f.x, z: f.z, sat, tru, n: tr?.n || 0, vmax: tr?.vmax || 0 }; } }
    // 4) XOAY VÒNG: hướng người (root) quay cộng dồn > 360° trong 2 s ⇒ lỗi nặng (T46 A Mộc quay 6 vòng/ s)
    { const h = nv.root.rotation.y; const x = (KD.xoay[id] ||= { h, f: frame, q: [] }); if (x.f === frame - 1) { let dh = h - x.h; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); x.q.push([tt, Math.abs(dh)]); } else x.q.length = 0; x.h = h; x.f = frame;
      while (x.q.length && tt - x.q[0][0] > 2) x.q.shift(); const tong = x.q.reduce((a, b) => a + b[1], 0); if (tong > 2 * Math.PI) { bao('xoay' + id, `${id} (${nv.ma}) XOAY VÒNG: quay ${(tong * 57.3).toFixed(0)}° trong 2 s (t≈${tt.toFixed(1)}) — LỖI NẶNG, không upload`); (window._loiNang ||= []).push('xoay ' + id); } }
    // 3) mắt: người nghe không hướng về người nói > 1,5 s (trừ phản ứng quay đi có chủ ý)
    const L = (ctx.thoai || []).find(l => l.nv && l.nv !== id && NV[l.nv] && !l.nghi && tt >= l.at + 1.0 && tt < l.at + (l.dur || 0));
    const m = (KD.mat[id] ||= { n: 0 }); if (L && !d.nhin && !nv._dxCoY && !(ctx.thoai || []).some(l => l.nv === id && tt >= l.at && tt < l.at + (l.dur || 0))) { const H = nv.diem('dau'), S2 = NV[L.nv].diem('dau'), tg = nv._lookTgt;
      let lech = Math.PI; if (tg) lech = tg.clone().sub(H).angleTo(S2.clone().sub(H)); const loc = S2.clone().sub(H).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion()).invert()); const yaw = Math.abs(Math.atan2(loc.x, loc.z));
      if (lech > 0.6 || yaw > 1.35) m.n++; else m.n = 0; if (m.n > fps * 1.5) bao('mat' + id + L.nv, `${id} (${nv.ma}) không nhìn người nói ${L.nv} (t≈${tt.toFixed(1)}${yaw > 1.35 ? ', người nói ở sau lưng — xoay người "huong": "nv:' + L.nv + '"' : ', shot ghi nhin chỗ khác'})`); } else m.n = 0; }
}

// ---------- GIỮ MẶT VỀ MÁY khi đang cận/ trung (Mac T52: người nghe quay đầu về người nói ở sau lưng máy → cận chỉ còn tóc/ gáy) ----------
// gọi sau khi đặt máy (shot.html): người trong khung, cách máy < 3,2 m, phần quay đầu do NHÌN làm mặt lệch máy > 85° → hoàn bớt phần quay đó (không vặn thêm quá tư thế gốc).
// Tắt: shot "giu_mat_may": false · một người "giu_mat_may": false.
export function giuMatMay(NV, defs, camera, TUTHE, datTuThe, S) {
  if (S.giu_mat_may === false || !TUTHE) return;
  for (const [id, d] of Object.entries(defs)) { const nv = NV[id], p = TUTHE[id]; if (!nv || !p || d.nen || d.da || d.giu_mat_may === false || !nv.vrm?.scene?.visible || !p.head || !p.neck) continue;
    const H = nv.diem('dau'); if (!H) continue; const dist = camera.position.distanceTo(H); if (dist > 3.2) continue;
    const s = H.clone().project(camera); if (s.z > 1 || Math.abs(s.x) > 0.8 || Math.abs(s.y) > 0.95) continue;
    const loc = camera.position.clone().sub(H).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion()).invert()); const camYaw = Math.atan2(loc.x, loc.z);
    const F = (p.neck[1] || 0) + (p.head[1] || 0) + (p.chest?.[1] || 0); let gap = F - camYaw; gap = Math.atan2(Math.sin(gap), Math.cos(gap));
    const LIM = 1.48; if (Math.abs(gap) <= LIM || Math.abs(F) < 0.15) continue;
    let bot = Math.min(Math.abs(gap) - LIM, Math.abs(F), 0.9); if (Math.sign(gap) !== Math.sign(F)) continue; bot *= Math.sign(F);
    p.neck = [...p.neck]; p.head = [...p.head]; p.neck[1] -= bot * 0.42; p.head[1] -= bot * 0.5; if (p.chest) { p.chest = [...p.chest]; p.chest[1] -= bot * 0.08; }
    datTuThe(nv, p); if (!window._daGiuMat?.[id]) { (window._daGiuMat ||= {})[id] = 1; console.warn('KIEM ' + (S.ma || '') + ': diễn xuất — ' + id + ' quay đầu khỏi máy cận (' + (Math.abs(gap) * 57.3).toFixed(0) + '°) → engine xoay mặt về máy ' + (Math.abs(bot) * 57.3).toFixed(0) + '°'); } }
}

// ---------- LIẾC NGƯỜI NÓI khi shot ghi `nhin` cố định vào người/ điểm khác (T54 s58/ s59: cả vòng quần chúng trừng một người, không ai liếc người đang nói) ----------
// chỉ đổi đích MẮT (đầu giữ theo shot): trễ 0,3–0,8 s sau khi câu bắt đầu, liếc người nói ~1,2 s rồi về; câu > 4 s liếc lần nữa ở 60 % câu
export function matLiec(nv, d, t, ctx, tgt) {
  if (!tgt || d.liec === false) return tgt; const T = TT(ctx, t), id = nv.id; const L = cauKhac(ctx, id, T, 0); if (!L) return tgt;
  const nh = giaTriNhin(d.nhin, T); if (nh === 'nv:' + L.nv || nh === 'may') return tgt; const S = dau(ctx, L.nv); if (!S) return tgt;
  const hs = hoSo(nv, d), tre = clamp((0.3 + 0.5 * hash(id.length * 13 + Math.round(L.at * 10), 4)) * hs.tre, 0.25, 0.95), u = T - L.at, dur = L.dur || 0;
  let k = seg(u, tre, tre + 0.12) * (1 - seg(u, tre + 1.2, tre + 1.35)); if (dur > 4) k = Math.max(k, seg(u, dur * 0.6, dur * 0.6 + 0.12) * (1 - seg(u, dur * 0.6 + 1.0, dur * 0.6 + 1.15)));
  return k > 0 ? tgt.clone().lerp(S, k) : tgt;
}
function giaTriNhin(l, t) { if (!Array.isArray(l) || !Array.isArray(l[0])) return l; let v = null; for (const [tt, x] of l) if (tt <= t) v = x; return v; }

// ---------- KIỂM MÁY XOAY (đề xoay vòng 03/01/2027): trong cùng một cú (không cắt), hướng máy đổi > 90° trong 1 s mà mốc không phải quay vòng/ đường bay/ có `den.goc` ⇒ LỖI NẶNG ----------
const KM = { q: [], dir: null, cam: -1, bao: new Set() };
export function kiemMayXoay(camera, cam, S, tt) {
  if (S.kiem_may === false) return; const m = Array.isArray(S.may) ? S.may[cam] : null; const coY = m && (m.kieu === 'quay-vong' || m.kieu === 'duong' || m.duong || m.den?.goc != null || m.xoay_may);
  const f = new THREE.Vector3(0, 0, -1).applyQuaternion(camera.quaternion);
  if (cam !== KM.cam || !KM.dir) { KM.q.length = 0; KM.cam = cam; KM.dir = f; return; }
  const a = KM.dir.angleTo(f); KM.dir = f; KM.q.push([tt, a]); while (KM.q.length && tt - KM.q[0][0] > 1) KM.q.shift();
  const tong = KM.q.reduce((s, x) => s + x[1], 0); const lim = coY ? Math.PI : Math.PI / 2;
  if (tong > lim && !KM.bao.has(cam)) { KM.bao.add(cam); const msg = 'KIEM ' + (S.ma || '') + ': MÁY XOAY mốc ' + cam + ' quay ' + (tong * 57.3).toFixed(0) + '° trong 1 s (t≈' + tt.toFixed(1) + (coY ? ', kể cả quay vòng' : ', mốc không ghi quay') + ') — LỖI NẶNG, không upload'; console.warn(msg); (window._kiemDX ||= []).push(msg); (window._loiNang ||= []).push('may ' + cam); }
}
