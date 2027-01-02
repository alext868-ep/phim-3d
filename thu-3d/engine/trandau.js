// TranDau (phim-canh-danh 02/01/2027): phần engine của HỆ THỐNG CẢNH ĐÁNH. Công thức sinh shot: shot/tran_dau.py; luật: .claude/skills/phim-3d/canh-danh.md
//  1. Bảng thời gian theo khung: speed ramp `toc_do` + hit-stop (khựng) ở va chạm + `cham` cũ → thời gian cảnh t theo thời gian thật tt.
//       "toc_do": [[tt, tốc], ...]  (giây THẬT, nội suy tuyến tính, ngoài hai đầu giữ nguyên) — 1 = thường, 0.2 = chậm 5 lần, 1.3 = nhanh
//       "hk": {"va": [[tt, mạnh, khung_khựng, kiểu]]}  khung_khựng 2–4 = cảnh đứng hình (tốc 0.03) đúng lúc trúng; kiểu: nhe|nang|kiem|no (tiếng, am_tap.py)
//     Máy quay, hành động, hiệu ứng chạy theo t (cảnh); phụ đề, hậu kỳ (hk), âm thanh theo tt (thật). Python tính y hệt (tran_dau.py: bang_tg) để đổi mốc.
//  2. Khớp đỉnh đòn của clip: "clip": {"id": "chem-ra", "khop": 0.45} → đỉnh đòn (lúc tay/ chân quét nhanh nhất, tự dò) rơi đúng 0.45 s sau t0 của hành động;
//     trước đó clip chạy chậm dần thành thế chuẩn bị (anticipation, f = x^2.2 — giữ thế rồi bật), sau đỉnh chạy `toc_sau` (0.85) = quán tính + hồi thế.
//  3. Đổi màu toàn khung: "hk": {"doi_mau": [[tu, den, "#ff5020", manh, "overlay"]]} (giây thật, vào/ ra 0.25 s) — đại chiêu, sát ý.
//  4. Linh lực theo nhịp tim: hiệu ứng `hao-quang` có "xung": 72 (nhịp/ phút) → sáng bùng theo nhịp đập đôi lub-dub (hieuung.js gọi nhipTim).
import { DT, tenClip } from './dongtac.js';

const FPS0 = 24;
const noiSuy = (ks, x) => { if (!ks?.length) return 1; if (x <= ks[0][0]) return ks[0][1]; for (let i = 1; i < ks.length; i++) if (x < ks[i][0]) { const [a, ra] = ks[i - 1], [b, rb] = ks[i]; return ra + (rb - ra) * (x - a) / Math.max(1e-6, b - a); } return ks[ks.length - 1][1]; };
// tốc độ cảnh tại giây thật tt
export function tocTai(S, tt, FPS = FPS0) {
  let r = noiSuy(S.toc_do, tt);
  for (const [a, b, c] of S.cham || []) if (tt >= a && tt < b) r *= c;
  for (const v of S.hk?.va || []) { const n = v[2] || 0; if (n > 0 && tt >= v[0] - 1e-6 && tt < v[0] + n / FPS - 1e-6) r *= 0.03; }
  return Math.max(0, r);
}
// bảng thời gian cảnh theo khung; null = không cần (shot cũ giữ nguyên cách tính `cham` trong shot.html)
export function bangThoiGian(S, DAI, FPS = FPS0) {
  const coKhung = (S.hk?.va || []).some(v => (v[2] || 0) > 0);
  if (!S.toc_do && !coKhung) return null;
  const n = Math.ceil(DAI * FPS) + 2, T = new Float64Array(n + 1), R = new Float64Array(n + 1);
  for (let f = 0; f <= n; f++) { R[f] = tocTai(S, f / FPS, FPS); if (f < n) T[f + 1] = T[f] + R[f] / FPS; }
  return (tt) => { const x = tt * FPS, f = Math.max(0, Math.min(n - 1, Math.floor(x))), u = x - f; return [T[f] + (T[f + 1] - T[f]) * u, R[f]]; };
}

// ---------- đỉnh đòn của clip: lúc các xương tay/ chân/ thân quay nhanh nhất ----------
const XUONG = { rightLowerArm: 1, rightHand: 0.7, leftLowerArm: 1, leftHand: 0.7, rightUpperArm: 0.8, leftUpperArm: 0.8, rightLowerLeg: 0.9, leftLowerLeg: 0.9, rightUpperLeg: 0.6, leftUpperLeg: 0.6, spine: 0.5, chest: 0.5 };
export function dinhClip(id) {
  const C = DT[tenClip(id)]; if (!C) return null; if (C.dinh != null) return C.dinh;
  const N = Math.max(24, Math.round(C.dai * 60)), tr = C.tr.filter(x => XUONG[x.bone]); let best = -1, tBest = C.dai * 0.45; const q0 = {}, q1 = {};
  const lay = (t, out) => { for (const { bone, ip } of tr) { const v = ip.evaluate(t); out[bone] = [v[0], v[1], v[2], v[3]]; } };
  lay(0, q0);
  for (let i = 1; i <= N; i++) { const t = C.dai * i / N; lay(t, q1); let s = 0;
    for (const { bone } of tr) { const a = q0[bone], b = q1[bone]; const d = Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]); s += XUONG[bone] * 2 * Math.acos(Math.min(1, d)); }
    if (i > N * 0.12 && i < N * 0.92 && s > best) { best = s; tBest = t; } // bỏ đoạn đầu/ cuối clip (chuyển về thế nghỉ)
    for (const k in q1) q0[k] = q1[k]; }
  C.dinh = tBest; return tBest;
}
// thời gian trong clip khi hành động đã chạy u giây (o = mục clip của shot)
export function tgKhop(u, o) {
  const C = DT[tenClip(o.id)]; if (!C) return u; const A = o.dinh ?? dinhClip(o.id) ?? C.dai * 0.45;
  const K = Math.max(0.05, o.khop), s0 = o.tu ?? Math.max(0, A - (o.chuan_bi ?? 0.7)); const x = u - (o.tu0 ?? 0);
  if (x < K) { const f = Math.pow(Math.max(0, x) / K, o.mu ?? 2.2); return s0 + (A - s0) * f; }
  const g = o.giu ?? 0; if (x < K + g) return A; // giữ dáng ở đỉnh đòn (hold) `giu` giây
  return Math.min(C.dai - 1e-3, A + (x - K - g) * (o.toc_sau ?? 0.85));
}

// ---------- đổi màu toàn khung ----------
export function mauKhung(S, tt) {
  let best = null;
  for (const [a, b, mau, manh = 0.35, kieu = 'overlay'] of S.hk?.doi_mau || []) { if (tt < a || tt > b) continue;
    const w = Math.min(1, (tt - a) / 0.25, (b - tt) / 0.25) * manh; if (!best || w > best.w) best = { w, mau, kieu }; }
  if (!best || best.w < 0.01) return null;
  const h = best.mau.replace('#', ''), r = parseInt(h.slice(0, 2), 16), g = parseInt(h.slice(2, 4), 16), b = parseInt(h.slice(4, 6), 16);
  return [`rgba(${r},${g},${b},${best.w.toFixed(3)})`, best.kieu];
}

// ---------- nhịp tim (lub-dub) cho linh lực toả ----------
export function nhipTim(t, bpm = 72) { const ph = ((t * bpm / 60) % 1 + 1) % 1; const a = (ph - 0.05) / 0.05, b = (ph - 0.27) / 0.05; return Math.exp(-a * a) + 0.6 * Math.exp(-b * b); }

// ---------- TỰ NÂNG SHOT ĐÁNH CŨ (phim-canh-danh, lượt 2) — áp cho MỌI tập không cần viết lại shot ----------
// Shot có hk.va mà không do tran_dau sinh (không có toc_do/ _cat_that): 1) mỗi va thêm khựng 2–4 khung + kiểu tiếng theo lực;
// 2) quay chậm tràn lan (cham > 35% shot) → speed ramp: thường trước đòn mạnh nhất, chậm 0,25 trong 0,45 s lúc trúng, sau đó tốc vừa sao cho
//    tổng thời gian cảnh giữ như cũ (hành động viết theo cham vẫn diễn hết); 3) shot một góc máy tĩnh → chèn cú cắt theo va chạm
//    (góc thấp người ra đòn trước đòn, toàn thân người nhận đúng lúc trúng, cận phản ứng, rồi trả về góc cũ); 4) người nhận: tóc áo giật + bụi chân.
// Lực va tối thiểu 0,3 (va cũ 0,1 gần như không rung/ loé). Tắt cả shot: "tran_tu_dong": false (hoặc chỉ phần máy: "may_danh": false).
const MANH_KIEU = (m, kiem) => m >= 1.1 ? 'no' : m >= 0.5 ? 'nang' : kiem ? 'kiem' : 'nhe';
export const KIEM_FX = new Set(['kiem-khi', 'vet-chem', 'vong-chem', 'cu-kiem', 'phi-kiem', 'phi-kiem-la', 'kiem-quang', 'tia-lua']);
// shot có hiệu ứng chiêu mà không ghi hk.va (T42 "thiếu va chạm/ dư âm") → sinh va từ lúc chiêu tới đích. Thời gian hiệu ứng là thời gian cảnh → đổi ra giây thật theo cham cũ.
const FX_VA = { 'va-cham': h => [h.tu, 0.5 + 0.4 * (h.co ?? 1)], 'kiem-khi': h => [h.den ?? (h.tu ?? 0) + 0.5, 0.45 + 0.2 * (h.rong ?? 0.35)], 'vet-chem': h => [h.den ?? (h.tu ?? 0) + 0.2, 0.4], 'vong-chem': h => [h.den ?? (h.tu ?? 0) + 0.3, 0.45], 'song-khi': h => [(h.tu ?? 0) + 0.3, 0.5 + 0.2 * (h.co ?? 1)], 'cu-kiem': h => [h.den ?? (h.tu ?? 0) + 0.6, 0.9], 'tan-cong': h => [(h.tu ?? 0) + 0.4, 0.6],
  'phi-kiem-la': h => { const D = h.duong; if (!Array.isArray(D) || D.length < 2) return null; const p = D[D.length - 1], q = D[D.length - 2]; const v = Math.hypot(p[1] - q[1], p[2] - q[2], p[3] - q[3]) / Math.max(1e-3, p[0] - q[0]); return v > 4 ? [p[0], 0.55] : null; }, // phi kiếm lao tới đích nhanh = trúng
  'khien-sang': h => h.va != null ? [typeof h.va === 'number' ? h.va : (h.tu ?? 0) + 0.2, 0.6] : h.nut ? [(h.tu ?? 0) + 0.15, 0.5 + 0.3 * h.nut] : null };
export function thatTuCanh(cham, t) { let tt = 0, p0 = 0; for (const [a, b, r] of [...(cham || [])].sort((x, y) => x[0] - y[0])) { const gap = a - p0; if (t <= tt + gap) return p0 + (t - tt); tt += gap; const sc = (b - a) * r; if (t <= tt + sc) return a + (t - tt) / Math.max(r, 1e-3); tt += sc; p0 = b; } return p0 + (t - tt); } // thời gian cảnh → giây thật theo cham
export function vaTuFx(S, DAI) {
  if (S.hk?.va?.length || S.tran_tu_dong === false || S.toc_do || S._cat_that) return;
  const L = []; for (const h of S.hu || []) { const f = FX_VA[h.loai]; if (!f || (h.tu ?? 0) < -0.5) continue; const r0 = f(h); if (!r0) continue; const [tc, m] = r0; const tt = thatTuCanh(S.cham, tc); if (tt > 0.15 && tt < DAI - 0.15) L.push([+tt.toFixed(3), +Math.min(1.3, m).toFixed(2)]); }
  L.sort((a, b) => a[0] - b[0]); const out = []; for (const v of L) { const p = out[out.length - 1]; if (p && v[0] - p[0] < 0.35) { p[1] = Math.max(p[1], v[1]); continue; } out.push(v); }
  if (out.length) { S.hk = S.hk || {}; S.hk.va = out.slice(0, 4); S._va_tu_fx = 1; }
}
export function laShotDanhCu(S) { return !!(S.hk?.va?.length) && S.tran_tu_dong !== false && !S.toc_do && !S._cat_that && (!!S._va_tu_fx || laDanhThat(S)); }
export function nangTran(S, DAI, FPS = FPS0) {
  vaTuFx(S, DAI); if (!laShotDanhCu(S)) return null;
  const kiem = (S.hu || []).some(h => KIEM_FX.has(h.loai));
  S.hk.va = S.hk.va.map(v => { const m = Math.max(0.3, v[1] ?? 1); return [v[0], m, v[2] ?? (m >= 1 ? 4 : m >= 0.5 ? 3 : 2), v[3] ?? MANH_KIEU(m, kiem)]; });
  const vaMax = S.hk.va.reduce((a, v) => (v[1] > a[1] ? v : a), S.hk.va[0]);
  const phu = (S.cham || []).reduce((s, [a, b, r]) => s + (r < 0.9 ? Math.max(0, Math.min(b, DAI) - a) : 0), 0);
  if (S.cham?.length && phu / DAI > 0.35) {
    const cu = { ...S, toc_do: null, hk: { va: [] } }; let tong = 0; for (let f = 0; f < DAI * FPS; f++) tong += tocTai(cu, f / FPS, FPS) / FPS; // thời gian cảnh theo cham cũ
    const t0 = Math.max(0, vaMax[0] - 0.05), t1 = Math.min(DAI, t0 + 0.45), truoc = t0, sau = DAI - t1;
    const r = Math.max(0.35, Math.min(1, (tong - truoc - 0.25 * (t1 - t0)) / Math.max(0.3, sau)));
    S.toc_do = [[0, 1], [Math.max(0, t0 - 0.08), 1], [t0, 0.25], [t1, 0.25], [Math.min(DAI, t1 + 0.25), r]]; S._cham_cu = S.cham; delete S.cham;
  }
  return vaMax;
}
const viNV = d => { const h = (d?.hd || [])[0] || {}; const v = h.vi || h.tu || h.den; return v ? [v[0], v.length > 2 ? v[2] : v[1]] : null; };
// hk.va cũng dùng cho rung đất/ đặt trận/ đáp mây/ nứt vật… → chỉ coi là ĐÁNH khi có ≥ 2 người chính VÀ (có chiêu thức hoặc có người bị hất/ ngã). Ép bật: "may_danh": true. (Mac: T09 s55 đặt trận bị chèn góc thấp cắt mất đầu)
const FX_DANH = new Set(['va-cham', 'kiem-khi', 'vet-chem', 'vong-chem', 'cu-kiem', 'phi-kiem', 'phi-kiem-la', 'song-khi', 'khien-sang', 'tan-cong', 'ban-tay-khi', 'vet-mau', 'sen-kiem', 'dan-luc']);
export function laDanhThat(S) { if (S.may_danh === true) return true; const C = Object.values(S.nv || {}).filter(d => !d.nen && viNV(d)); return C.length >= 2 && ((S.hu || []).some(h => FX_DANH.has(h.loai)) || C.some(d => (d.hd || []).some(h => ['bi-day', 'nga'].includes(h.hd)))); }
export function chenMayDanh(S, TG, DAI, vaMax) {
  if (!vaMax || S.may_danh === false) return;
  if (!laDanhThat(S)) return;
  const chinh = Object.entries(S.nv || {}).filter(([, d]) => !d.nen && viNV(d)); if (chinh.length < 1) return;
  // người nhận: có hd bị hất/ ngã; không thì gần điểm va chạm nhất; người ra đòn: người chính còn lại gần nhất
  const tc = x => (TG ? TG(x)[0] : x); const tva = tc(vaMax[0]);
  const diemVa = (S.hu || []).filter(h => ['va-cham', 'bui-no', 'tia-lua', 'kiem-khi'].includes(h.loai) && Math.abs((h.tu ?? 0) - tva) < 0.8).map(h => h.loai === 'kiem-khi' ? h.b : h.vi).find(Boolean);
  let B = chinh.find(([, d]) => (d.hd || []).some(h => ['bi-day', 'nga'].includes(h.hd)));
  if (!B && diemVa) B = chinh.reduce((a, c) => { const p = viNV(c[1]), q = viNV(a[1]); return Math.hypot(p[0] - diemVa[0], p[1] - diemVa[2]) < Math.hypot(q[0] - diemVa[0], q[1] - diemVa[2]) ? c : a; });
  if (!B) B = chinh[chinh.length - 1];
  const pb = viNV(B[1]); const A = chinh.filter(c => c !== B).sort((x, y) => { const p = viNV(x[1]), q = viNV(y[1]); return Math.hypot(p[0] - pb[0], p[1] - pb[1]) - Math.hypot(q[0] - pb[0], q[1] - pb[1]); })[0];
  const b = B[0], a = A ? A[0] : null, d = B[1];
  for (const x of [B, A]) if (x && x[1].dien_xuat == null) x[1].dien_xuat = false; // võ sĩ đang đánh: không chèn cử chỉ hội thoại tự động (dienxuat.js) — người xem vẫn diễn
  // 4) người nhận: tóc áo giật + bụi chân (nếu shot chưa có)
  if (!d.gio_toc && pb) { const pa = a ? viNV(A[1]) : [pb[0] - 1, pb[1]]; const dx = pb[0] - pa[0], dz = pb[1] - pa[1], L = Math.hypot(dx, dz) || 1; d.gio_toc = [[tva, [dx / L * 2.4, 0.6, dz / L * 2.4]], [tva + 0.9, [0, 0.2, 0]]]; }
  if (pb && !(S.hu || []).some(h => h.loai === 'bui-no' && Math.abs((h.tu ?? 0) - tva) < 0.6)) (S.hu ||= []).push({ loai: 'bui-no', vi: [pb[0], (((d.hd || [])[0] || {}).cao || 0) + 0.03, pb[1]], tu: tva + 0.03, co: 0.5 });
  // 4b) trúng người rõ (review v17): đòn mạnh nhất có méo không gian tại ngực người nhận + loé nhẹ (nếu shot chưa có)
  if (pb && vaMax[1] >= 0.4 && !(S.hk.song || []).some(x => Math.abs(x[0] - vaMax[0]) < 0.5)) { const cao = ((d.hd || [])[0] || {}).cao || 0; (S.hk.song ||= []).push([vaMax[0], [pb[0], cao + 1.2, pb[1]], Math.min(1, 0.4 + 0.5 * vaMax[1])]); (S.hk.loe ||= []).push([vaMax[0], 0.3]); }
  // 3) máy: chỉ shot một góc tĩnh, không đẩy/ lia, đủ dài
  const M = S.may; if (!Array.isArray(M) || M.length !== 1 || M[0].den || M[0].duong || M[0].kieu === 'quay-vong') return;
  const tEnd = tc(DAI); if (tEnd < 2.2) return;
  const out = [{ ...M[0], t: 0 }], ben = 1, s = (b.length + (a || '').length) % 2 ? 1 : -1;
  if (a && tva > 1.3) out.push({ t: +(tva - 0.55).toFixed(3), kieu: 'goc-thap', nv: a, doi: b, ong: 26, tay: 0.6, ben });
  out.push({ t: +tva.toFixed(3), kieu: 'toan-than', nv: b, goc: 60 * s, ong: 30, tay: 1.3, ben });
  if (tva + 0.8 < tEnd - 0.6) out.push({ t: +(tva + 0.8).toFixed(3), kieu: 'can', nv: a && tEnd - tva > 2.6 ? b : (a || b), doi: a || undefined, goc: -65 * s, ong: 75, tay: 0.5, ben });
  if (tva + 1.7 < tEnd - 0.9) out.push({ ...M[0], t: +(tva + 1.7).toFixed(3) });
  S.may = out; S._may_danh = 1;
}
