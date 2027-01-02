// AnQuyet (phim-canh-danh 03/01/2027): THƯ VIỆN ẤN QUYẾT / THỦ THẾ TIÊN HIỆP + CHỐNG "CƯƠNG THI".
// Chủ dự án: "hay có kiểu nhân vật đưa tay ra trước song song mặt đất như cương thi" · "hành động ngón tay, bàn tay chưa có — tụ linh, dẫn lực, bấm quyết".
//
// 1) NGÓN: mỗi kiểu ngón = { f: [[gốc, giữa, đầu] × trỏ/giữa/áp út/út], xoe: [4 số] (xoè ngang), cai: [gập vào lòng, cong gốc, cong đầu] }, radian.
//    Dùng được ở mọi tư thế: "fingR": "kiem-chi" (tên trong NGON) hoặc object như trên. Tên cũ (relax/fist/sword/palm/seal/cam/om) giữ nguyên.
// 2) ẤN (AN): tư thế hai tay (vị trí hệ nhân vật kiểu Seed-san, khuỷu, cổ tay, ngón) + chuyển mượt + hiệu ứng theo tay. Shot gọi trong nhân vật (khoá `quyet` — `an` đã là 'ẩn nhân vật'):
//      "quyet": [[t, "tu-linh"], [t2, "ket-an", {"chuyen": 0.3}], [t3, "kiem-chi-chi", {"mau": "lam"}], [t4, null]]   (null = trả tay về hành động)
//    Đè lên mọi hành động (dung, di, toa-thien: tự hạ tay theo tư thế ngồi). Tuỳ chọn: chuyen (giây chuyển, mặc định 0.35), mau (màu linh lực), fx false (tắt hiệu ứng), tay "R"/"L" (chỉ một tay).
// 3) CHỐNG CƯƠNG THI (mọi shot): tay đích nằm gần ngang vai, đưa xa gần hết tầm (khuỷu sắp duỗi thẳng), giữ > 0,6 s → kéo tay về gần thân, hạ cổ tay, khuỷu gập, vai hạ
//    (ra đòn nhanh < 0,6 s vẫn duỗi được). Tắt: nhân vật hoặc shot "cuong_thi": "giu". Kiểm tự động: kiemCuongThi (cánh tay ±20° ngang + khuỷu > 160° liên tục > 1 s → KIEM).
import { THREE, V, clamp, sm, lerp } from './core.js';

const F0 = [0, 0, 0];
const f4 = (a, b, c, d) => [a, b, c, d];
export const NGON = {
  'duoi': { f: f4(F0, F0, F0, F0), xoe: [0.04, 0, -0.04, -0.08], cai: [0.1, 0.05, 0.05] },
  'mem': { f: f4([0.25, 0.3, 0.2], [0.3, 0.35, 0.25], [0.35, 0.4, 0.3], [0.4, 0.45, 0.35]), xoe: [0.05, 0, -0.05, -0.1], cai: [0.25, 0.15, 0.2] }, // buông tự nhiên
  'kiem-chi': { f: f4([0, 0, 0], [0.02, 0, 0], [1.45, 1.5, 1.1], [1.5, 1.55, 1.1]), xoe: [0.02, -0.02, 0, 0], cai: [0.95, 0.5, 0.6] }, // trỏ + giữa duỗi khép, cái đè áp út + út
  'chuong': { f: f4([0.05, 0.05, 0.02], [0.05, 0.05, 0.02], [0.08, 0.06, 0.03], [0.1, 0.08, 0.04]), xoe: [0.12, 0.02, -0.1, -0.22], cai: [0.05, 0.1, 0.1] }, // bàn mở đẩy ra
  'trao': { f: f4([0.55, 1.0, 0.8], [0.55, 1.05, 0.85], [0.6, 1.05, 0.85], [0.65, 1.0, 0.8]), xoe: [0.2, 0.05, -0.12, -0.28], cai: [0.4, 0.6, 0.7] }, // móng vuốt
  'om-cau': { f: f4([0.45, 0.35, 0.25], [0.5, 0.4, 0.3], [0.55, 0.45, 0.3], [0.6, 0.5, 0.35]), xoe: [0.14, 0.03, -0.08, -0.18], cai: [0.3, 0.25, 0.2] }, // ôm khối cầu: cong mềm
  'sen': { f: f4([0.2, 0.15, 0.1], [0.12, 0.1, 0.08], [0.2, 0.15, 0.1], [0.3, 0.2, 0.15]), xoe: [0.22, 0.06, -0.12, -0.3], cai: [0.2, 0.1, 0.1] }, // liên hoa: ngón xoè như cánh sen
  'nam-quyet': { f: f4([1.3, 1.45, 1.2], [1.35, 1.5, 1.2], [1.4, 1.5, 1.2], [1.45, 1.5, 1.2]), xoe: [0, 0, 0, 0], cai: [0.7, 0.35, 0.5] }, // nắm (tay bọc kiếm chỉ)
  'bam-quyet': { f: f4([0.6, 0.9, 0.6], [0.2, 0.2, 0.1], [0.9, 1.1, 0.8], [1.2, 1.3, 1.0]), xoe: [0.05, 0, -0.05, -0.1], cai: [0.9, 0.8, 0.7] }, // cái bấm đốt ngón (bấm quyết tính toán)
  'dinh': { f: f4([0.2, 0.2, 0.15], [0.2, 0.2, 0.15], [0.25, 0.2, 0.15], [0.3, 0.25, 0.2]), xoe: [0.03, 0, -0.03, -0.06], cai: [0.35, 0.05, 0.1] }, // thiền định: ngửa, duỗi mềm, cái chạm nhau
};
// kiểu ngón cũ của nhanvat.js (CURL: cong đều mọi khớp quanh một trục, ngón cái một trục) → kiểu chi tiết. 'cam' giữ cũ (cầm đồ do camnam lo).
export const NGON_CU = { sword: 'kiem-chi', seal: 'kiem-chi', palm: 'chuong', fist: 'nam-quyet', relax: 'mem', om: 'om-cau' };
// ngón: áp cho một bên (s = 1 phải, -1 trái; cùng quy ước fingers() trong nhanvat.js: cong quanh Z)
const FNG = ['Index', 'Middle', 'Ring', 'Little'], KH = ['Proximal', 'Intermediate', 'Distal'];
export function apNgon(nv, side, spec) {
  const g = typeof spec === 'string' ? NGON[spec] : spec; if (!g?.f) return false; const s = side === 'left' ? -1 : 1;
  FNG.forEach((f, i) => KH.forEach((k, j) => { const b = nv.B(side + f + k); if (b) b.rotation.set(0, j === 0 ? -s * (g.xoe?.[i] || 0) : 0, s * (g.f[i][j] || 0)); }));
  const c = g.cai || [0.2, 0.1, 0.1]; const m = nv.B(side + 'ThumbMetacarpal'), pr = nv.B(side + 'ThumbProximal'), di = nv.B(side + 'ThumbDistal');
  if (m) m.rotation.set(0, -s * c[0] * 0.6, 0); if (pr) pr.rotation.set(0, -s * c[0] * 0.25, -s * c[1]); if (di) di.rotation.set(0, 0, -s * c[2]);
  return true;
}

// ---------- ẤN: hai tay (R = tay phải, x âm; L = tay trái, x dương). y theo người đứng (ngực ≈ 1.05–1.12, vai ≈ 1.32) ----------
const T = (hR, hL, o = {}) => ({ hR, hL, ...o });
export const AN = {
  'kiem-chi': T([-0.1, 1.2, 0.26], [0.05, 0.9, -0.15], { eR: [-0.75, -0.55, 0], eL: [0.6, 0, -0.3], wR: [0, 0, 1.35], nR: 'kiem-chi', nL: 'mem', fx: 'dau-ngon', ten: 'kiếm chỉ dựng trước ngực, tay kia chắp sau lưng' }),
  'kiem-chi-chi': T([-0.18, 1.2, 0.34], [0.05, 0.9, -0.15], { eR: [-0.8, -0.6, -0.1], eL: [0.6, 0, -0.3], wR: [0, 0, 0.35], nR: 'kiem-chi', nL: 'mem', fx: 'dau-ngon', vach: true, ten: 'kiếm chỉ chỉ hướng — điều khiển phi kiếm (vạch theo `vach`)' }),
  'ket-an': T([-0.025, 1.1, 0.21], [0.025, 1.1, 0.21], { eR: [-0.75, -0.5, 0], eL: [0.75, -0.5, 0], wR: [0, 0, 1.5], wL: [0, 0, 1.5], nR: 'sen', nL: 'sen', fx: 'xung', ten: 'liên hoa ấn trước ngực' }),
  'kiem-quyet': T([-0.02, 1.14, 0.24], [0.03, 1.07, 0.22], { eR: [-0.7, -0.5, 0], eL: [0.7, -0.5, 0], wR: [0, 0, 1.5], wL: [0, 0, 1.3], nR: 'kiem-chi', nL: 'nam-quyet', fx: 'xung', ten: 'kiếm quyết hai tay: kiếm chỉ phải dựng, tay trái nắm bọc' }),
  'ti-ngo': T([-0.03, 0.98, 0.19], [0.03, 1.0, 0.2], { eR: [-0.7, -0.4, 0], eL: [0.7, -0.4, 0], wR: [0, 0, 1.1], wL: [0, 0, 1.1], nR: 'nam-quyet', nL: 'bam-quyet', fx: 'xung', ten: 'tí ngọ quyết trước bụng' }),
  'thai-cuc': T([-0.06, 0.95, 0.2], [0.06, 0.97, 0.21], { eR: [-0.8, -0.3, 0], eL: [0.8, -0.3, 0], wR: [-1.0, 0, 0.4], wL: [-1.0, 0, 0.4], nR: 'om-cau', nL: 'om-cau', fx: 'cau', ten: 'thái cực ấn: hai tay vòng tròn trước đan điền' }),
  'chuong': T([-0.14, 1.08, 0.3], [0.2, 0.9, 0.06], { eR: [-0.85, -0.5, -0.1], eL: [0.6, 0, -0.4], wR: [0, 0, -1.25], nR: 'chuong', nL: 'mem', fx: 'long-tay', ten: 'chưởng: mở bàn đẩy ra (khuỷu vẫn hơi gập)' }),
  'song-chuong': T([-0.1, 1.06, 0.3], [0.1, 1.06, 0.3], { eR: [-0.85, -0.5, -0.1], eL: [0.85, -0.5, -0.1], wR: [0, 0, -1.25], wL: [0, 0, -1.25], nR: 'chuong', nL: 'chuong', fx: 'long-tay', ten: 'song chưởng' }),
  'trao': T([-0.16, 1.16, 0.32], [0.2, 0.95, 0.08], { eR: [-0.8, -0.5, 0], eL: [0.6, 0, -0.4], wR: [0.35, 0, -0.9], nR: 'trao', nL: 'mem', fx: 'long-tay', ten: 'trảo: móng vuốt' }),
  'tu-linh': T([-0.07, 0.98, 0.25], [0.06, 1.14, 0.23], { eR: [-0.8, -0.4, 0], eL: [0.8, -0.3, 0.1], wR: [-1.2, 0, 0.3], wL: [1.3, 0, 0.3], nR: 'om-cau', nL: 'om-cau', fx: 'tu-linh', ten: 'tụ linh: hai tay ôm khối cầu trước bụng/ ngực (dưới ngửa, trên úp)' }),
  'dan-luc': T([-0.3, 1.02, 0.2], [0.28, 1.08, 0.18], { eR: [-0.8, -0.5, 0], eL: [0.8, -0.5, 0], wR: [0, 0, -0.6], wL: [0, 0, -0.6], nR: 'mem', nL: 'mem', fx: 'vet', dan: true, ten: 'dẫn lực: hai tay lướt theo đường cong dẫn luồng linh khí' }),
  'thu-cong': T([-0.05, 0.93, 0.17], [0.05, 0.95, 0.18], { eR: [-0.7, -0.3, 0], eL: [0.7, -0.3, 0], wR: [-0.6, 0, 0.5], wL: [-0.6, 0, 0.5], nR: 'mem', nL: 'mem', fx: 'thu', tu: [[-0.09, 1.22, 0.22], [0.09, 1.22, 0.22]], ten: 'thu công: hai tay từ ngực hạ xuống đan điền' }),
  'chap-le': T([-0.02, 1.05, 0.24], [0.01, 1.06, 0.27], { eR: [-0.9, -0.2, 0], eL: [0.9, -0.2, 0], wR: [0, 0, 1.0], wL: [0, 0, 1.0], nR: 'nam-quyet', nL: 'duoi', ten: 'chắp tay thi lễ (bão quyền: tay trái ốp nắm tay phải)' }),
  'dinh-an': T([-0.04, 0.0, 0.2], [0.04, 0.0, 0.21], { eR: [-0.7, -0.3, 0.2], eL: [0.7, -0.3, 0.2], wR: [-1.3, 0, 0.2], wL: [-1.3, 0, 0.2], nR: 'dinh', nL: 'dinh', ngoi: true, ten: 'thiền định ấn: ngửa hai tay trong lòng, cái chạm nhau (toạ thiền)' }),
};
export const AN_TEN = Object.fromEntries(Object.entries(AN).map(([k, v]) => [k, v.ten]));

// độ hạ tay khi ngồi (theo hành động hiện tại)
const HA_NGOI = { 'toa-thien': -0.58, ngoi: -0.38, quy: -0.45 };
const tim = (L, t) => { let i = -1; for (let k = 0; k < L.length; k++) if (L[k][0] <= t) i = k; return i; };
// trả về tư thế hai tay của ấn tại thời gian u kể từ khi vào ấn
function tayAn(a, u, o, dy) {
  const r = { handR: V(a.hR[0], a.hR[1] + dy, a.hR[2]), handL: V(a.hL[0], a.hL[1] + dy, a.hL[2]),
    elbowR: V(...(a.eR || [-0.7, -0.5, 0])), elbowL: V(...(a.eL || [0.7, -0.5, 0])), wristR: a.wR || [0, 0, 0], wristL: a.wL || [0, 0, 0], fingR: a.nR || 'mem', fingL: a.nL || 'mem' };
  if (a.ngoi) { r.handR.y = 0.185 + 0.06 + 0.58 + dy; r.handL.y = 0.185 + 0.07 + 0.58 + dy; } // thiền định: lòng tay trên đùi ngồi (như toa-thien)
  const br = Math.sin(u * 2 * Math.PI / 4.2); r.handR.y += 0.006 * br; r.handL.y += 0.006 * br; // tay thở theo nhịp, không đứng đơ
  if (a.tu) { const k = sm(clamp(u / (o.dai ?? 1.2))); r.handR.lerpVectors(V(a.tu[0][0], a.tu[0][1] + dy, a.tu[0][2]), r.handR, k); r.handL.lerpVectors(V(a.tu[1][0], a.tu[1][1] + dy, a.tu[1][2]), r.handL, k); }
  if (a.dan) { const w = u * 2 * Math.PI / (o.chu_ky ?? 2.4); r.handR.add(V(0.2 * Math.sin(w), 0.16 * Math.sin(2 * w), 0.08 * Math.cos(w))); r.handL.add(V(0.2 * Math.sin(w + 2.2), 0.16 * Math.sin(2 * w + 1.1), 0.08 * Math.cos(w + 2.2))); }
  if (a.vach && o.vach) { const P = o.vach, n = P.length - 1, x = clamp(u / (o.vach_dai ?? 1.6)) * n, i = Math.min(n - 1, Math.floor(x)), f = sm(x - i); // vạch quyết: tay lướt qua các điểm lệch [dx,dy,dz]
    if (n > 0) r.handR.add(V(lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f), lerp(P[i][2], P[i + 1][2], f))); }
  return r;
}
// lớp phủ ấn lên tư thế p (gọi sau tuThe, trước datTuThe)
export function apAn(p, d, t, hdCur) {
  const L = d.quyet; if (!Array.isArray(L) || !L.length) return;
  const i = tim(L, t); if (i < 0) return;
  const dy = HA_NGOI[hdCur] ?? 0;
  const [t0, ten, o = {}] = L[i]; const chuyen = o.chuyen ?? 0.35; const k = sm(clamp((t - t0) / chuyen));
  const moi = ten && AN[ten] ? tayAn(AN[ten], t - t0, o, dy) : null;
  let cu = null; if (i > 0 && k < 1) { const [tp, tenp, op = {}] = L[i - 1]; if (tenp && AN[tenp]) cu = tayAn(AN[tenp], t - tp, op, dy); }
  const base = { handR: p.handR, handL: p.handL, elbowR: p.elbowR, elbowL: p.elbowL, wristR: p.wristR, wristL: p.wristL, fingR: p.fingR, fingL: p.fingL };
  const a = cu || base, b = moi || base; const chi = o.tay || null;
  for (const key of ['hand', 'elbow', 'wrist', 'fing']) for (const s of ['R', 'L']) {
    if (chi && s !== chi) continue; const K = key + s; const x = a[K], y = b[K];
    if (y == null) continue;
    if (y.isVector3) p[K] = (x?.isVector3 ? x.clone().lerp(y, k) : y.clone());
    else if (Array.isArray(y)) p[K] = y.map((v, j) => lerp(x?.[j] ?? 0, v, k));
    else p[K] = k > 0.5 ? y : (x ?? y);
  }
  p._an = ten; p._an_t = t - t0;
}

// ---------- CHỐNG CƯƠNG THI ----------
const VAI = { R: V(-0.12, 1.12, 0.0), L: V(0.12, 1.12, 0.0) }, TAM = 0.37; // vai + tầm với cánh tay (hệ số tư thế; đo trên mẫu thật 03/01/2027 — số cũ 1,32/0,5 của Seed-san làm bộ chống bỏ sót thế thủ duỗi thẳng)
export function vaiThat(s, p) { // vai sau khi hạ người (drop) + cúi/ ngửa lưng — thủ thế hạ 0,1–0,25 m làm vai thấp ngang tay (mau-canh-danh kb/kd/ke)
  const sp = (p?.spine || [])[0] || 0, dr = p?.drop || 0; return VAI[s].clone().add(V(0, -dr - 0.45 * (1 - Math.cos(sp)), 0));
}
export function nguyCo(h, s, p) { // 0..1: mức "cương thi" của đích tay (ngang vai + duỗi gần hết tầm)
  if (!h?.isVector3 || h.isWorld) return 0; const vai = vaiThat(s, p); const v = h.clone().sub(vai); const L = v.length(); if (L < 1e-3) return 0;
  const ngang = 1 - clamp((Math.abs(v.y) / L - 0.26) / 0.2); const xa = clamp((L / TAM - 0.78) / 0.14); const raNgoai = clamp((Math.max(v.z, Math.abs(v.x) * 0.9) / L - 0.55) / 0.2);
  return ngang * xa * raNgoai;
}
export function chongCuongThi(p, d, S, giu) { // giu: giây tư thế tay hiện tại đã được giữ
  if (d.cuong_thi === 'giu' || S.cuong_thi === 'giu') return;
  const w0 = clamp((giu - 0.6) / 0.4); if (w0 <= 0) return;
  for (const s of ['R', 'L']) { const h = p['hand' + s]; const r = nguyCo(h, s, p) * w0; if (r <= 0.01) continue;
    const vai = vaiThat(s, p); const v = h.clone().sub(vai); const L = v.length(); const dir = v.clone().divideScalar(L); dir.y -= 0.45; dir.normalize();
    const moi = vai.clone().addScaledVector(dir, Math.min(L, TAM * 0.72)); moi.x += (s === 'R' ? 0.05 : -0.05); // về gần thân, thấp xuống, hơi vào giữa
    p['hand' + s] = h.clone().lerp(moi, r); p['elbow' + s] = V(s === 'R' ? -0.85 : 0.85, -0.7, -0.15); // khuỷu gập xuống/ ra ngoài → vai hạ
    const wr = p['wrist' + s] || [0, 0, 0]; p['wrist' + s] = [wr[0], wr[1], wr[2] * (1 - 0.5 * r)]; // cổ tay bớt bẻ
    (p._chongCT ||= []).push(s); }
}
// thời gian tư thế tay đã giữ: tính lại khi đích tay rời điểm neo > 15 cm (cử chỉ nhỏ của diễn xuất tự động không phá đếm — T55 s18/s19)
export function theoDoiGiu(nv, p, t) {
  const g = nv._giuTay ||= { R: { h: null, t0: t }, L: { h: null, t0: t } }; const out = {};
  for (const s of ['R', 'L']) { const h = p['hand' + s]; const x = g[s]; if (!h?.isVector3 || !x.h || h.distanceTo(x.h) > 0.15 || t < x.t0) { x.h = h?.isVector3 ? h.clone() : null; x.t0 = t; } out[s] = t - x.t0; }
  return Math.max(out.R, out.L);
}
const NAM_NGA = new Set(['nam', 'nam-ngat', 'nga', 'bi-day', 'ngoi-bet', 'roi', 'quy']);
// kiểm tra sau khi đặt xương: cánh tay gần ngang mặt đất + khuỷu gần thẳng liên tục > 1 s → báo
const _a = new THREE.Vector3(), _b = new THREE.Vector3(), _c = new THREE.Vector3();
export function kiemCuongThi(nv, id, tt, FPS, canh, hdCur) {
  const st = nv._ktCT ||= { R: 0, L: 0, bao: {} }; if (NAM_NGA.has(hdCur)) { st.R = st.L = 0; return; } // nằm/ ngã/ bị hất: tay ngang mặt đất là đúng
  for (const [s, sd] of [['R', 'right'], ['L', 'left']]) { const U = nv.B(sd + 'UpperArm'), Lo = nv.B(sd + 'LowerArm'), H = nv.B(sd + 'Hand'); if (!U || !Lo || !H) continue;
    U.getWorldPosition(_a); Lo.getWorldPosition(_b); H.getWorldPosition(_c);
    const u1 = _b.clone().sub(_a).normalize(), u2 = _c.clone().sub(_b).normalize(); const ngang = Math.abs(Math.asin(clamp(u1.y, -1, 1))) < 0.35, thang = u1.dot(u2) > Math.cos(0.35);
    st[s] = ngang && thang ? st[s] + 1 : 0;
    if (st[s] === Math.round(FPS * 1.0) && !st.bao[s]) { st.bao[s] = 1; canh(`tay ${id} ${s === 'R' ? 'phải' : 'trái'} "cương thi" (ngang mặt đất + duỗi thẳng > 1 s) t=${tt.toFixed(1)} — dùng ấn/ tay tự nhiên, khuỷu gập`); } }
}

// ---------- HIỆU ỨNG THEO TAY ----------
const MAU = { lam: [0.35, 0.65, 1], luc: [0.35, 1, 0.55], vang: [1, 0.82, 0.35], do: [1, 0.35, 0.25], tim: [0.7, 0.45, 1], trang: [0.92, 0.95, 1], bac: [0.8, 0.86, 0.95], lua: [1, 0.55, 0.2] };
const hs = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
export function anQuyetFx(k, ctx, S) {
  const ds = Object.entries(S.nv || {}).filter(([, d]) => Array.isArray(d.quyet) && d.quyet.length); if (!ds.length) return;
  const vet = {}; // vệt theo ngón (lịch sử vị trí đầu ngón)
  k.capNhat.push((t) => {
    for (const [id, d] of ds) { const nv = ctx.nv[id]; if (!nv || !nv.vrm.scene.visible) continue; const i = tim(d.quyet, t); if (i < 0) continue;
      const [t0, ten, o = {}] = d.quyet[i]; const a = AN[ten]; if (!a || o.fx === false) continue; const u = t - t0; const col = Array.isArray(o.mau) ? o.mau : MAU[o.mau || 'lam'] || MAU.lam; const m = o.manh ?? 1;
      const P = b => nv.B(b)?.getWorldPosition(V()); const tR = P('rightIndexDistal') || P('rightHand'), tL = P('leftIndexDistal') || P('leftHand'), hR = P('rightHand'), hL = P('leftHand');
      if (!hR || !hL) continue; const vao = clamp(u / 0.5);
      if (a.fx === 'dau-ngon' && tR) { const x = 0.75 + 0.25 * Math.sin(t * 9); k.FX.emit(tR, 0.12 * m * x, MAU.trang, 0.9 * vao); k.FX.emit(tR, 0.38 * m, col, 0.35 * vao); // đầu ngón sáng
        const H = vet[id] ||= []; H.push(tR.clone()); if (H.length > 14) H.shift(); for (let j = 0; j < H.length - 1; j++) { const w = j / H.length; if (H[j].distanceTo(H[H.length - 1]) > 0.02) k.FX.emit(H[j], 0.09 * m * w, col, 0.7 * w * vao); } } // vệt theo ngón khi vạch quyết
      if (a.fx === 'xung') { const c = hR.clone().lerp(hL, 0.5); const x = clamp((u - (o.chuyen ?? 0.35)) / 0.35); if (x > 0 && x < 1) { for (let j = 0; j < 36; j++) { const g = j / 36 * 6.283, r = 0.08 + 0.5 * x; k.FX.emit(c.clone().add(V(Math.cos(g) * r, Math.sin(g) * r * 0.6, Math.sin(g) * r * 0.3)), 0.09 * m, col, (1 - x) * 0.9); } k.FX.emit(c, 0.9 * m * (1 - x), MAU.trang, 0.6 * (1 - x)); } // xung sáng khi ấn thành
        k.FX.emit(c, 0.2 * m, col, 0.55 * vao); }
      if (a.fx === 'tu-linh' || a.fx === 'cau') { const c = hR.clone().lerp(hL, 0.5); const lon = (a.fx === 'cau' ? 0.6 : 1) * (0.14 + 0.3 * clamp(u / (o.tu_dai ?? 3))) * m; const nh = 0.85 + 0.15 * Math.sin(t * 5.5);
        k.FX.emit(c, lon * 2.2 * nh, col, 0.35 * vao); k.FX.emit(c, lon * nh, MAU.trang, 0.8 * vao); // khối cầu linh khí giữa hai lòng tay, lớn dần, đập nhẹ
        for (let j = 0; j < 40; j++) { const ph = (t * (0.35 + 0.3 * hs(j, 2)) + hs(j, 1)) % 1; const g = hs(j, 3) * 6.283 + ph * 2.5, R0 = 0.9 * (1 - ph) + lon; k.FX.emit(c.clone().add(V(Math.cos(g) * R0, (hs(j, 4) - 0.5) * 0.8 * (1 - ph), Math.sin(g) * R0)), 0.06 + 0.04 * ph, col, 0.75 * ph * vao); } } // linh khí xoáy tụ vào
      if (a.fx === 'long-tay') { const x = clamp(u / 0.25); k.FX.emit(hR, (0.25 + 0.3 * x) * m, col, 0.6 * (1 - 0.5 * x)); }
      if (a.fx === 'vet') for (const [key, h] of [['R', hR], ['L', hL]]) { const H = vet[id + key] ||= []; H.push(h.clone()); if (H.length > 18) H.shift(); for (let j = 0; j < H.length; j++) { const w = j / H.length; k.FX.emit(H[j], 0.11 * m * w, col, 0.6 * w * vao); } } // luồng linh khí theo tay
      if (a.fx === 'thu') { const c = hR.clone().lerp(hL, 0.5); const x = clamp(u / (o.dai ?? 1.2)); for (let j = 0; j < 24; j++) { const ph = (t * 0.8 + hs(j, 5)) % 1; k.FX.emit(c.clone().add(V((hs(j, 6) - 0.5) * 0.5 * (1 - ph), 0.5 * (1 - ph), (hs(j, 7) - 0.5) * 0.3)), 0.07, col, 0.55 * ph * (1 - x * 0.6)); } } // linh khí chảy về đan điền
    }
  });
}

// ---------- TỰ GÁN ẤN QUYẾT cho shot cũ (phim-canh-danh lượt 10; review v20: "mẫu ấn quyết nên thành mặc định mọi cảnh tu luyện/ ra chiêu") ----------
// Nhân vật không có `quyet`: hd 'toa-thien' không đè tay (p.handR/ handL) và không cầm đồ → 'dinh-an' (thiền định ấn); tay 'om-quyen' → 'chap-le'; tay 'ket-an' → 'ket-an';
// tay 'ket-an-1' → 'kiem-chi'. Tắt cả shot: "tu_an": false; một nhân vật: "tu_an": false.
const TU_AN = h => h.hd === 'toa-thien' && !(h.p?.handR || h.p?.handL) ? 'dinh-an' : ({ 'om-quyen': 'chap-le', 'ket-an': 'ket-an', 'ket-an-1': 'kiem-chi' })[h.tay] || null;
export function tuAnQuyet(S) {
  if (S.tu_an === false) return 0; let n = 0;
  for (const d of Object.values(S.nv || {})) { if (d.quyet || d.tu_an === false || d.nen || !Array.isArray(d.hd)) continue;
    const camTay = (d.cam || []).some(c => /Hand$/.test(c[1] || '')); const L = []; let cu = null;
    for (const h of d.hd) { let a = TU_AN(h); if (a === 'dinh-an' && camTay) a = null; if (a !== cu) { L.push([h.t0 ?? 0, a, { chuyen: h.tron ?? 0.35 }]); cu = a; } }
    if (L.some(x => x[1])) { d.quyet = L; n++; } }
  return n;
}
