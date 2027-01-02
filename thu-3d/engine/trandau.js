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
  return Math.min(C.dai - 1e-3, A + (x - K) * (o.toc_sau ?? 0.85));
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
