// HanhDong: mỗi hành động là hàm (nv, u = giây tính từ lúc bắt đầu, a = tham số, ctx) -> tư thế p (hệ nhân vật, đơn vị Seed-san)
// Lớp phủ: nhìn (quay đầu), nói (nhép miệng theo tệp giọng), chớp mắt, thở, biểu cảm.
import { THREE, V, V3, clamp, sm, seg, lin, lerp, eOut, deg, hash } from './core.js';
import { coDongTac, tocTuNhien, tenClip } from './dongtac.js';
import { tgKhop } from './trandau.js'; // cảnh đánh: clip có `khop` → đỉnh đòn rơi đúng lúc va chạm (chuẩn bị – bật – quán tính)
import { NANG } from './camnam.js';
import { batDX, nhinDX, thanDX, matLiec } from './dienxuat.js'; // diễn xuất tự động theo thoại + cảm xúc + tính cách (phim-dien-xuat)

const F = 0.076; // cổ chân khi đứng (đơn vị Seed-san)
const W = (x, z, y = 0) => V(x, y, z);
const unitK = nv => nv.s * nv.root.scale.x; // đổi đơn vị Seed-san -> mét thế giới

// tư thế tay dựng sẵn (toạ độ hệ nhân vật)
const TAY = {
  buong: () => ({ handL: V(0.2, 0.82, 0.02), handR: V(-0.2, 0.82, 0.02), elbowL: V(0.5, 0, -0.5), elbowR: V(-0.5, 0, -0.5) }),
  sau: () => ({ handL: V(0.04, 0.86, -0.16), handR: V(-0.04, 0.88, -0.17), elbowL: V(0.3, -0.35, -1), elbowR: V(-0.3, -0.35, -1), fingL: 'om', fingR: 'om' }),
  khoanh: () => ({ handL: V(-0.1, 1.05, 0.2), handR: V(0.11, 1.07, 0.18), elbowL: V(0.6, -0.5, 0.3), elbowR: V(-0.6, -0.5, 0.3), fingL: 'om', fingR: 'om' }),
  'om-sach': () => ({ handL: V(0.07, 1.04, 0.16), handR: V(-0.07, 1.02, 0.16), elbowL: V(0.6, -0.5, 0), elbowR: V(-0.6, -0.5, 0), fingL: 'om', fingR: 'om', wristL: [0, 0, 0.6], wristR: [0, 0, 0.6] }),
  chap: () => ({ handL: V(0.02, 1.04, 0.2), handR: V(-0.02, 1.05, 0.2), elbowL: V(0.6, -0.4, 0), elbowR: V(-0.6, -0.4, 0), fingL: 'om', fingR: 'fist', wristL: [0, 0, 1.0], wristR: [0, 0, 1.0] }),
  'nam-tay': () => ({ handL: V(0.2, 0.84, 0.04), handR: V(-0.2, 0.84, 0.04), elbowL: V(0.5, 0, -0.5), elbowR: V(-0.5, 0, -0.5), fingL: 'fist', fingR: 'fist' }),
  'cam': () => ({ handL: V(0.2, 0.82, 0.02), handR: V(-0.19, 0.86, 0.08), elbowL: V(0.5, 0, -0.5), elbowR: V(-0.5, 0, -0.5), fingR: 'cam' }),
  'trao': () => ({ handL: V(0.08, 1.0, 0.32), handR: V(-0.08, 1.0, 0.32), elbowL: V(0.6, -0.5, 0), elbowR: V(-0.6, -0.5, 0), fingL: 'cam', fingR: 'cam', wristL: [0, 0, 0.3], wristR: [0, 0, 0.3] }),
  'vay': (u) => ({ handL: V(0.2, 0.82, 0.02), handR: V(-0.3 - 0.05 * Math.sin(u * 12), 1.55, 0.12), elbowR: V(-0.6, -0.4, 0), fingR: 'palm', wristR: [0, 0, -1.2] }),
  'chong-hong': () => ({ handL: V(0.17, 0.92, 0.0), handR: V(-0.17, 0.92, 0.0), elbowL: V(1, 0, -0.2), elbowR: V(-1, 0, -0.2), fingL: 'fist', fingR: 'fist' }),
  'tau': () => ({ handL: V(0.2, 0.82, 0.02), handR: V(-0.07, 1.1, 0.3), elbowR: V(-0.6, -0.6, 0), fingR: 'cam' }), // tay cầm tẩu thấp trước cằm → thân tẩu chúc xuống từ miệng
  'tay-nai': () => ({ handL: V(0.14, 1.32, -0.02), handR: V(-0.2, 0.82, 0.02), elbowL: V(0.5, -0.5, 0.2), fingL: 'fist' }),
  ganh: () => ({ handR: V(-0.15, 1.12, 0.27), elbowR: V(-0.35, -1, 0.1), fingR: 'fist', handL: V(0.2, 0.86, 0.08), fingL: 'relax' }), // gánh đòn trên vai phải, tay phải giữ đòn
  'xach-thung': () => ({ handR: V(-0.24, 0.74, 0.04), elbowR: V(-0.3, 0, -0.2), fingR: 'fist', handL: V(0.2, 0.86, 0.06), fingL: 'relax' }),
  thien: () => ({ handL: V(0.02, 0.0, 0.2), handR: V(-0.02, 0.0, 0.2), elbowL: V(0.7, -0.3, 0.2), elbowR: V(-0.7, -0.3, 0.2), fingL: 'palm', fingR: 'palm' }), // (toạ độ y do 'toa-thien' đặt lại theo hông)
  'lau-mat': () => ({ handL: V(0.2, 0.82, 0.02), handR: V(-0.06, 1.2, 0.15), elbowR: V(-0.5, -0.6, 0.1), fingR: 'om', wristR: [0, 0, 0.6] }),
  // ---- tư thế cổ trang/ tiên hiệp tự nhiên (phim-my-thuat) ----
  'om-quyen': () => ({ handL: V(0.01, 1.06, 0.27), handR: V(-0.02, 1.05, 0.24), elbowL: V(0.9, -0.2, 0), elbowR: V(-0.9, -0.2, 0), fingL: 'om', fingR: 'fist', wristL: [0, 0, 1.0], wristR: [0, 0, 1.0] }), // bão quyền: tay trái ốp nắm đấm phải trước ngực
  'ket-an': (u) => ({ handL: V(0.015, 1.12, 0.2), handR: V(-0.015, 1.12, 0.2), elbowL: V(0.7, -0.5, 0), elbowR: V(-0.7, -0.5, 0), fingL: 'seal', fingR: 'seal', wristL: [0, 0, 1.5], wristR: [0, 0, 1.5] }), // hai tay kết ấn trước ngực
  'ket-an-1': (u) => ({ handL: V(0.03, 0.88, -0.16), handR: V(-0.06, 1.34, 0.24), elbowL: V(0.6, 0, -0.3), elbowR: V(-0.7, -0.6, 0), fingL: 'om', fingR: 'sword', wristR: [0, 0, 1.4] }), // kiếm chỉ trước mặt, tay kia sau lưng
  'mot-tay-sau': () => ({ handL: V(0.04, 0.88, -0.16), handR: V(-0.1, 0.98, 0.16), elbowL: V(0.6, 0, -0.3), elbowR: V(-0.6, -0.4, 0), fingL: 'om', fingR: 'relax', wristR: [0, 0, 0.5] }), // bậc trên: một tay chắp sau lưng, tay kia trước bụng
  'vuot-rau': (u) => ({ handL: V(0.04, 0.88, -0.16), handR: V(-0.02, 1.3 - 0.05 * (0.5 + 0.5 * Math.sin(u * 1.6)), 0.14), elbowL: V(0.6, 0, -0.3), elbowR: V(-0.6, -0.6, 0), fingL: 'om', fingR: 'om', wristR: [0, 0, 0.8] }),
  'tay-cam': () => ({ handL: V(-0.08, 1.02, 0.16), handR: V(-0.02, 1.36, 0.12), elbowL: V(0.5, -0.6, 0.3), elbowR: V(-0.3, -0.8, 0.3), fingL: 'om', fingR: 'om', wristR: [0, 0, 0.9] }), // tay chống cằm suy nghĩ
  'chi': () => ({ handL: V(0.2, 0.84, 0.02), handR: V(-0.2, 1.2, 0.4), elbowR: V(-0.8, -0.6, -0.1), fingR: 'sword', wristR: [0, 0, 0.3] }), // chỉ tay về trước — khuỷu gập, tay dưới vai (trước: y 1.3 z 0.5 = duỗi thẳng ngang vai 'cương thi')
  'giai-thich': (u) => { const w = Math.sin(u * 1.7); return { handL: V(0.18, 1.0 + 0.02 * w, 0.26), handR: V(-0.2, 1.04 - 0.03 * w, 0.3), elbowL: V(0.7, -0.5, 0), elbowR: V(-0.7, -0.5, 0), fingL: 'palm', fingR: 'palm', wristL: [0, 0, -0.5], wristR: [0, 0, -0.6] }; },
  'om-nguc': () => ({ handL: V(0.2, 0.84, 0.02), handR: V(0.0, 0.98, 0.18), elbowR: V(-0.7, -0.5, 0), fingR: 'relax', wristR: [0, 0, 0.9] }),
  'nam-chuoi': () => ({ handL: V(0.16, 0.92, 0.06), handR: V(0.1, 0.94, 0.12), elbowL: V(0.6, 0, -0.2), elbowR: V(-0.4, -0.4, 0.2), fingL: 'fist', fingR: 'fist' }), // tay đặt lên chuôi kiếm bên hông trái
  'cam-kiem': () => ({ handL: V(0.2, 0.84, 0.02), handR: V(-0.22, 0.86, 0.1), elbowR: V(-0.5, 0, -0.4), fingR: 'fist', wristR: [0.3, 0, 0] }),
  'vung-tay': (u) => { const k = sm(clamp(u / 0.35)); return { handL: V(0.2, 0.84, 0.02), handR: V(lerp(-0.05, -0.55, k), lerp(1.2, 1.3, k), lerp(0.25, 0.35, k)), elbowR: V(-0.6, -0.4, 0), fingR: 'palm', wristR: [0, 0, -0.8] }; }, // phất tay áo ra chiêu
};
// trọng tâm tự nhiên (contrapposto): dồn trọng lượng lên một chân, hông nghiêng, vai nghiêng ngược, đổi chân chậm theo thời gian
export function trongTam(p, t, ben, chuKy = 9, manh = 1) {
  const ph = (t / chuKy) % 1; const w = ben * (ph < 0.5 ? 1 : -1) * 1; // đổi chân mỗi nửa chu kỳ, chuyển mềm 1.4 s
  const x = t % (chuKy / 2), chuyen = chuKy / 2 - x < 1.4 ? sm((x - (chuKy / 2 - 1.4)) / 1.4) : 0; const v = lerp(w, -w, chuyen) * manh;
  p.hipX = (p.hipX || 0) + 0.028 * v; p.hipRoll = (p.hipRoll || 0) + 0.055 * v; p.drop = (p.drop || 0) + 0.008 * Math.abs(v);
  p.spine = [...(p.spine || [0, 0, 0])]; p.spine[2] -= 0.04 * v; p.chest = [...(p.chest || [0, 0, 0])]; p.chest[2] -= 0.03 * v; p.head = [...(p.head || [0, 0, 0])]; p.head[2] += 0.03 * v;
  const tu = v > 0 ? 'footR' : 'footL'; const f = p[tu]; if (f?.isVector3) p[tu] = f.clone().add(V((v > 0 ? -0.035 : 0.035) * Math.abs(v), 0, 0.07 * Math.abs(v))); // chân nghỉ hơi bước ra trước
  p.hipYaw = (p.hipYaw || 0) + 0.05 * v;
  return p;
}
function tayPose(p, kind, u = 0) { if (kind && TAY[kind]) Object.assign(p, TAY[kind](u)); }
const tron = (a, b, k) => { // trộn hai tư thế (số, mảng, Vector3)
  if (k <= 0) return a; if (k >= 1) return b; const o = { ...a };
  for (const key of Object.keys(b)) {
    const x = a[key], y = b[key];
    if (typeof y === 'number') o[key] = key === 'heading' && typeof x === 'number' ? x + Math.atan2(Math.sin(y - x), Math.cos(y - x)) * k : lerp(typeof x === 'number' ? x : 0, y, k); // hướng người: đường ngắn nhất (trước: đi −179° → đứng 180° quay gần cả vòng tại chỗ)
    else if (y?.isVector3) o[key] = x?.isVector3 ? x.clone().lerp(y, k) : y;
    else if (Array.isArray(y) && typeof y[0] === 'number') o[key] = y.map((v, i) => lerp(x?.[i] ?? 0, v, k));
    else o[key] = k > 0.5 ? y : (x ?? y);
  }
  return o;
};
export { tron };

function coBan(a) {
  return { pos: W(a.vi?.[0] ?? 0, a.vi?.[1] ?? 0, a.cao || 0), heading: deg(a.huong ?? 0), drop: 0.02, footL: V(0.1, F, 0.03), footR: V(-0.1, F, -0.03), spine: [0, 0, 0], neck: [0, 0, 0], head: [0, 0, 0], ...TAY.buong() };
}

// chu kỳ bước chân (hệ nhân vật)
function footRel(p, S) { p = ((p % 1) + 1) % 1; if (p < 0.6) return { z: S * (0.3 - p), lift: 0 }; const u = (p - 0.6) / 0.4; return { z: -0.3 * S + 0.6 * S * sm(u), lift: 0.09 * Math.sin(Math.PI * u) }; }

export const HD = {
  dung(nv, u, a) {
    const p = coBan(a); tayPose(p, a.tay, u);
    if (a.tu_huong != null) { // xoay người tại chỗ (nhích chân)
      const k = seg(u, 0, a.xoay || 0.6); const h0 = deg(a.tu_huong), h1 = deg(a.huong ?? 0); p.heading = h0 + Math.atan2(Math.sin(h1 - h0), Math.cos(h1 - h0)) * k; // xoay tại chỗ theo đường ngắn nhất (≤ 180°)
      const st = clamp(u / (a.xoay || 0.6)); p.footL.y += 0.05 * Math.max(0, Math.sin(Math.PI * clamp(st * 2))); p.footR.y += 0.05 * Math.max(0, Math.sin(Math.PI * clamp(st * 2 - 1)));
    }
    if (a.cui) { p.spine[0] += a.cui; p.hipPitch = a.cui * 0.3; }
    return p;
  },
  di(nv, u, a) {
    const A = W(a.tu[0], a.tu[1], a.cao || 0), Bp = W(a.den[0], a.den[1], a.cao || 0); const D = (a.t1 ?? 3) - (a.t0 ?? 0); // cao: đi trên đài/ cầu
    const dir = Bp.clone().sub(A); const Ld = dir.length(); dir.normalize();
    const k = unitK(nv); const x = clamp(u / D);
    const g = x => x - Math.sin(2 * Math.PI * x) / (2 * Math.PI) * (a.em ?? 1);
    const s = Ld * g(x), v = Ld / D * (1 - (a.em ?? 1) * Math.cos(2 * Math.PI * x));
    const p = coBan({ ...a, vi: [0, 0] }); p._quang = s; p._toc = Ld / Math.max(D, 1e-3); p.pos = A.clone().addScaledVector(dir, s); const nguoc = a.lui ? -1 : 1; p.heading = Math.atan2(dir.x * nguoc, dir.z * nguoc); // lui: true = bước giật lùi, mặt vẫn hướng trước
    const vu = v / k; // tốc độ theo đơn vị Seed-san
    const vDinh = Ld / Math.max(D, 1e-3) / k * (1 + Math.abs(a.em ?? 1)); // tốc độ đỉnh (đơn vị Seed-san/s): nhịp bước tự nhanh lên để sải không vượt 1,1 → chân không trượt khi đi nhanh/ chạy (dự phòng khi không có clip)
    const T = Math.max(0.32, Math.min(a.chuky || 1.0, 1.1 / Math.max(vDinh, 1e-3))), S = clamp(vu * T, 0.02, 1.2), ph = u / T + (a.pha || 0), amp = clamp(vu / 0.8);
    const Lf = footRel(ph, S), Rf = footRel(ph + 0.5, S); if (a.lui) { Lf.z *= -1; Rf.z *= -1; }
    p.drop = 0.035 * amp - 0.018 * amp * Math.cos(4 * Math.PI * (ph - 0.3)) + 0.01;
    p.hipPitch = 0.04 * amp; p.hipYaw = 0.08 * amp * Math.sin(2 * Math.PI * ph);
    p.footL = V(0.09, F + Lf.lift * amp, Lf.z); p.footR = V(-0.09, F + Rf.lift * amp, Rf.z);
    p.chest = [0, -0.12 * amp * Math.sin(2 * Math.PI * ph), 0];
    const sw = (z) => z / Math.max(S, 0.05) * 0.8 * amp;
    p.handL = V(0.19, 0.83, 0.02 - sw(Rf.z) * 0.22); p.handR = V(-0.19, 0.83, 0.02 - sw(Lf.z) * 0.22);
    tayPose(p, a.tay && a.tay !== 'buong' ? a.tay : null, u);
    return p;
  },
  ngoi(nv, u, a) { // a.ghe: [x, caoGhe, z]
    const k = unitK(nv); const seat = a.ghe[1];
    const hipJu = nv.hipJ.y / nv.s; const L1 = nv.L1 / nv.s, L2 = nv.L2 / nv.s;
    const p = coBan({ ...a, vi: [a.ghe[0], a.ghe[2]] });
    const sitDrop = hipJu - (seat / k + 0.085);
    const fz = Math.min(L1 * 0.95, Math.sqrt(Math.max(0.01, (L1 + L2) ** 2 * 0.9 - (seat / k + 0.085 - F) ** 2)) * 0.8);
    const sitP = { ...p, drop: sitDrop, footL: V(0.11, F, fz), footR: V(-0.11, F, fz - 0.02), kneeL: V(0.3, 0.3, 1), kneeR: V(-0.3, 0.3, 1), spine: [0.08, 0, 0],
      handL: V(0.1, seat / k + 0.1 + 0.085, 0.2), handR: V(-0.1, seat / k + 0.1 + 0.085, 0.2), elbowL: V(0.5, 0, -0.5), elbowR: V(-0.5, 0, -0.5), fingL: 'om', fingR: 'om', wristL: [0, 0, 0.4], wristR: [0, 0, 0.4] };
    const hy = seat / k + 0.085; // chiều cao khớp háng khi ngồi
    if (a.tay === 'tau') { sitP.handR = V(-0.07, hy + 0.32, 0.32); /* thấp + trước cằm: thân tẩu chúc xuống từ miệng */ sitP.elbowR = V(-0.7, -0.6, 0); sitP.fingR = 'cam'; sitP.wristR = [0, 0, 0]; }
    if (a.tay === 'tau-nghi') { sitP.handR = V(-0.13, hy + 0.2, 0.26); sitP.fingR = 'cam'; sitP.wristR = [0, 0, 0]; }
    if (a.tay === 'an') { sitP.handR = V(-0.1, hy + 0.27, 0.27); sitP.handL = V(0.06, hy + 0.21, 0.24); sitP.fingR = 'cam'; sitP.fingL = 'om'; sitP.spine = [0.18, 0, 0]; sitP.wristL = [0, 0, 1.2]; }
    if (a.tay === 'gap') { const g = 0.5 + 0.5 * Math.sin(u * 2.2); sitP.handR = V(-0.12 - 0.15 * g, hy + 0.34, 0.3 + 0.12 * g); sitP.fingR = 'cam'; sitP.spine = [0.2, 0, 0]; }
    if (a.tay === 'om-sach') Object.assign(sitP, { handL: V(0.07, hy + 0.32, 0.18), handR: V(-0.07, hy + 0.3, 0.18), fingL: 'om', fingR: 'om', wristL: [0, 0, 0.6], wristR: [0, 0, 0.6] });
    if (a.tay === 'sach-dui') Object.assign(sitP, { handL: V(0.1, hy + 0.14, 0.24), handR: V(-0.1, hy + 0.14, 0.24), fingL: 'om', fingR: 'om' });
    if (a.tay === 'ban') Object.assign(sitP, { handL: V(0.15, hy + 0.32, 0.4), handR: V(-0.15, hy + 0.32, 0.4), fingL: 'palm', fingR: 'palm', wristL: [0, 0, -0.2], wristR: [0, 0, -0.2], spine: [0.15, 0, 0] });
    if (a.p) for (const [key, v] of Object.entries(a.p)) sitP[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v;
    if (a.tay === 'chen') { sitP.handR = V(-0.1, hy + 0.36, 0.24); sitP.fingR = 'cam'; }
    if (a.tu_dung) { // đang đứng rồi ngồi xuống
      const s = seg(u, 0, a.tu_dung); const stand = { ...p, pos: p.pos.clone().add(V(Math.sin(p.heading), 0, Math.cos(p.heading)).multiplyScalar(0.3 * k)) };
      const mid = { ...sitP, spine: [0.5, 0, 0] };
      return s < 0.5 ? tron(stand, mid, s * 2) : tron(mid, sitP, (s - 0.5) * 2);
    }
    if (a.dung_day != null) { // đứng dậy tại giây a.dung_day
      const s = seg(u, a.dung_day, a.dung_day + 0.9); const stand = { ...coBan({ ...a, vi: [a.ghe[0], a.ghe[2]] }) }; stand.pos = p.pos.clone().add(V(Math.sin(p.heading), 0, Math.cos(p.heading)).multiplyScalar(0.3 * k));
      if (s > 0) { const mid = { ...sitP, spine: [0.5, 0, 0], drop: sitP.drop * 0.6 }; return s < 0.5 ? tron(sitP, mid, s * 2) : tron(mid, stand, (s - 0.5) * 2); }
    }
    return sitP;
  },
  quy(nv, u, a) { // quỳ rồi dập đầu (a.lay: giây bắt đầu cúi)
    const p = coBan(a); const L1 = nv.L1 / nv.s, L2 = nv.L2 / nv.s, hipJu = nv.hipJ.y / nv.s;
    const kq = seg(u, 0, a.quy ?? 0.6);
    const kd = hipJu - (L1 * 0.98 + 0.05); const ch = TAY.chap(); ch.handL.y -= kd; ch.handR.y -= kd;
    const kneel = { ...p, drop: kd, footL: V(0.1, 0.05, 0.12 - L2 * 0.95), footR: V(-0.1, 0.05, 0.1 - L2 * 0.95), kneeL: V(0.1, -0.2, 1), kneeR: V(-0.1, -0.2, 1), toe: 1.2, spine: [0.05, 0, 0], ...ch };
    let q = tron(p, kneel, kq);
    if (a.lay != null) {
      const kl = seg(u, a.lay, a.lay + 0.6); const kb = seg(u, a.lay + (a.giu ?? 1.4), a.lay + (a.giu ?? 1.4) + 0.5);
      const bow = { ...kneel, drop: hipJu - 0.3, hipZ: -0.18, hipPitch: 0.9, spine: [0.6, 0, 0], chest: [0.3, 0, 0], head: [0.3, 0, 0], handL: V(0.13, 0.05, 0.42), handR: V(-0.13, 0.05, 0.42), elbowL: V(0.6, 0.3, 0), elbowR: V(-0.6, 0.3, 0), fingL: 'palm', fingR: 'palm', wristL: [0, 0, -0.6], wristR: [0, 0, -0.6] };
      q = tron(q, bow, kl * (1 - kb));
    }
    return q;
  },
  nam(nv, u, a) { // nằm ngửa trên giường: a.vi [x, z], a.cao = mặt giường
    const p = coBan(a); p.rootX = -Math.PI / 2; p.rotOrder = a.nghieng ? 'XYZ' : 'YXZ'; p.pos.y = (a.cao ?? 0.45) + (a.nghieng ? 0.16 : 0.08) * unitK(nv);
    p.footL = null; p.footR = null; p.legRot = { left: [0, 0, 0.04], right: [0, 0, -0.04] };
    p.handL = V(0.22, 0.62, 0.06); p.handR = V(-0.22, 0.62, 0.06); p.elbowL = V(0.8, 0, -0.2); p.elbowR = V(-0.8, 0, -0.2); p.fingL = p.fingR = 'relax'; // tay xuôi hai bên
    return p;
  },
  trao(nv, u, a) { const p = coBan(a); tayPose(p, 'trao'); if (a.cui) p.spine[0] += a.cui; const k = seg(u, 0, 0.5); return tron({ ...coBan(a) }, p, k); },
  'xoa-dau'(nv, u, a, ctx) {
    const p = coBan(a); const o = ctx.nv[a.nv]; if (!o) return p;
    const h = o.diem('dau'); h.y += 0.05 * unitK(o); const k = seg(u, 0, 0.5);
    const rub = V(Math.sin(u * 9) * 0.03, 0, Math.cos(u * 9) * 0.02); const T = h.add(rub); T.isWorld = true;
    if (k > 0) { p.handR = T; p.elbowR = V(-0.6, -0.3, 0); p.fingR = 'palm'; p.wristR = [0, 0, 0.3]; p.spine = [0.1, 0, 0]; }
    return p;
  },
  'tay-vai'(nv, u, a, ctx) {
    const p = coBan(a); const o = ctx.nv[a.nv]; if (!o) return p; const T = o.diem(a.vai === 'trai' ? 'vaiT' : 'vaiP'); T.y += 0.05 * unitK(o); T.isWorld = true;
    if (a.vo) T.y += 0.035 * unitK(o) * Math.max(0, Math.sin((u - 0.4) * Math.PI * 2 * a.vo)) * (u > 0.4 ? 1 : 0); // vỗ vai: a.vo = số cái/ giây
    if (seg(u, 0, 0.4) > 0.5) { p.handL = T; p.elbowL = V(0.6, -0.4, -0.2); p.fingL = 'palm'; } tayPose(p, a.tay); return p;
  },
  'nhay-xuong'(nv, u, a) { // từ độ cao a.tu_cao nhảy xuống đất, khuỵu gối đáp
    const p = coBan(a); const k = unitK(nv); const j = lin(u, 0, 0.45), land = seg(u, 0.45, 0.6) * (1 - seg(u, 0.7, 1.1));
    p.pos.y = (a.tu_cao || 0.6) * (1 - j) + 0.35 * Math.sin(Math.PI * j) * (j < 1 ? 1 : 0);
    p.pos.add(V(Math.sin(p.heading), 0, Math.cos(p.heading)).multiplyScalar(0.5 * j * k));
    p.drop = 0.02 + 0.18 * land; p.spine[0] = 0.2 * land; p.footL = V(0.12, F + (j < 1 ? 0.08 : 0), 0.08); p.footR = V(-0.12, F + (j < 1 ? 0.08 : 0), -0.05);
    if (j < 1) { p.handL = V(0.35, 1.2, 0.1); p.handR = V(-0.35, 1.2, 0.1); }
    return p;
  },
  'cuoi-ngua'(nv, u, a) { // cưỡi ngựa (ch.73): a.duong [[t,x,z]...] (cùng đường với thú 'ngua'), a.yen = cao yên (m, mặc định 1.47 = lưng ngựa 1,42 + yên); a.tay 'cuong' (cầm cương) | 'buong'; a.huong cố định nếu đứng yên
    const pts = a.duong || [[0, ...(a.vi || [0, 0])]]; let i = 0; while (i < pts.length - 2 && u > pts[i + 1][0]) i++;
    const A = pts[i], B = pts[Math.min(i + 1, pts.length - 1)]; const x = B[0] > A[0] ? clamp((u - A[0]) / (B[0] - A[0])) : 0;
    const px = lerp(A[1], B[1], x), pz = lerp(A[2], B[2], x); const dx = B[1] - A[1], dz = B[2] - A[2]; const di = Math.hypot(dx, dz) > 1e-3 && u < B[0] && u >= A[0];
    const toc = di ? Math.hypot(dx, dz) / Math.max(1e-3, B[0] - A[0]) : 0; const huong = di ? Math.atan2(dx, dz) * 180 / Math.PI : (a.huong ?? 0);
    const yen = (a.yen ?? 1.47) + (toc > 0.1 ? Math.abs(Math.sin(u * Math.min(14, 4 + toc * 1.5))) * Math.min(0.07, toc * 0.012) : 0);
    const lui = a.lui ?? 0.3, hr = huong * Math.PI / 180; // ngoi() đặt hông trước gốc ghế → lùi lại cho hông vào giữa yên (yên ở gốc ngựa)
    const p = HD.ngoi(nv, u, { ...a, ghe: [px - Math.sin(hr) * lui, yen, pz - Math.cos(hr) * lui], huong, tay: null, p: null }); const k = unitK(nv); const hy = yen / k + 0.085;
    p.footL = V(0.3 / k, (yen - 0.64) / k, 0.1 / k); p.footR = V(-0.3 / k, (yen - 0.64) / k, 0.1 / k); /* chân xỏ bàn đạp của yên (engine ngựa: bàn đạp ở lưng − 0,6 m, cách tâm 0,3 m) */ p.kneeL = V(0.7, 0, 0.6); p.kneeR = V(-0.7, 0, 0.6); p.spine = [0.12 + Math.min(0.2, toc * 0.03), 0, 0];
    if ((a.tay ?? 'cuong') === 'cuong') { p.handL = V(0.09, hy + 0.2, 0.3); p.handR = V(-0.09, hy + 0.2, 0.3); p.fingL = p.fingR = 'cam'; p.elbowL = V(0.4, -0.6, -0.35); p.elbowR = V(-0.4, -0.6, -0.35); /* tay thấp trên vai ngựa, khuỷu gập sát sườn (trước: duỗi thẳng ra trước) */ }
    if (a.p) for (const [key, v] of Object.entries(a.p)) p[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v;
    return p;
  },
  'dung-kiem'(nv, u, a) { // đứng trên phi kiếm bay theo đường a.duong [[t,x,y,z]...]
    const pts = a.duong; let i = 0; while (i < pts.length - 2 && u > pts[i + 1][0]) i++;
    const [t0, ...p0] = pts[i], [t1, ...p1] = pts[i + 1]; const x = clamp((u - t0) / (t1 - t0));
    const pos = V3(p0).lerp(V3(p1), x); const dir = V3(p1).sub(V3(p0)); const p = coBan(a);
    p.pos = pos; p.heading = a.huong != null ? deg(a.huong) : Math.atan2(dir.x, dir.z) + deg(a.lech ?? 60); // a.huong: nhảy/ bay quãng ngắn mà giữ nguyên hướng mặt (T46 s25 quay gần một vòng)
    p.footL = V(0.13, F, 0.12); p.footR = V(-0.12, F, -0.14); p.drop = 0.06; p.handL = V(0.15, 0.84, -0.12); p.elbowL = V(0.3, -0.35, -1); p.handR = V(-0.07, 1.0, 0.27); p.fingR = 'sword'; p.elbowR = V(-0.5, -0.8, 0);
    const vn = Math.hypot(dir.x, dir.z), toc = vn / Math.max(0.05, t1 - t0), suc = 2.2 * clamp(toc / 2.5); /* gió theo tốc độ NGANG: đứng yên / chỉ bay lên thì tóc rủ, không dựng ngược */ p.wind = vn > 1e-3 ? V(-dir.x / vn * suc, 0.2 * suc, -dir.z / vn * suc) : V(0, 0, 0);
    for (const [key, v] of Object.entries(a.p || {})) p[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v; // a.p: đè tay/đầu khi đang bay
    return p;
  },
  'tu-the'(nv, u, a, ctx) { // tư thế tự do: a.p = {handR:[x,y,z], spine:[...], drop, ...}; a.dao = {handR:[dx,dy,dz,tanSo]} dao động; a.tay = tay dựng sẵn
    const p = coBan({ ...a, cao: a.cao ?? a.p?.cao }); tayPose(p, a.tay, u);
    for (const [key, v] of Object.entries(a.p || {})) p[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v;
    if (a.dat_tay && ctx?.nv[a.dat_tay]) { const o = ctx.nv[a.dat_tay]; const T = o.diem('dau'); T.y += (0.12 + (a.nang ? a.nang * clamp(1 - u / 0.4) : 0)) * o.root.scale.x; T.isWorld = true; p.handR = T; p.elbowR = V(-0.7, 0.2, -0.2); p.fingR = 'palm'; p.wristR = [0, 0, 0.9]; }
    for (const [key, v] of Object.entries(a.dao || {})) if (p[key]?.isVector3) { const w = Math.sin(u * v[3] * 2 * Math.PI); p[key] = p[key].clone().add(V(v[0] * w, v[1] * w, v[2] * w)); }
    return p;
  },
  'cuoi-lon'(nv, u, a) { const p = coBan(a); tayPose(p, a.tay || 'chong-hong'); const k = 0.5 + 0.5 * Math.sin(u * 14); p.spine[0] -= 0.22 + 0.04 * k; p.head = [-0.25 - 0.05 * k, 0, 0]; p.expr = { happy: 1, aa: 0.6 + 0.3 * k }; return p; },
  'kum-num'(nv, u, a) { const p = coBan(a); p.spine[0] += 0.45; p.hipPitch = 0.15; p.head = [-0.3, 0, 0]; p.drop = 0.05; const w = Math.sin(u * 9) * 0.03; p.handL = V(0.03 + w, 0.98, 0.3); p.handR = V(-0.03 - w, 0.98, 0.3); p.elbowL = V(0.6, -0.4, 0); p.elbowR = V(-0.6, -0.4, 0); p.fingL = p.fingR = 'om'; p.expr = { happy: 0.6 }; return p; },
  'dang'(nv, u, a) { const p = coBan(a); const k = seg(u, 0, 0.35); p.handL = V(0.08, lerp(0.9, 1.75, k), lerp(0.1, 0.25, k)); p.handR = V(-0.08, lerp(0.9, 1.75, k), lerp(0.1, 0.25, k)); p.elbowL = V(0.6, -0.2, 0); p.elbowR = V(-0.6, -0.2, 0); p.fingL = p.fingR = 'cam'; p.wristL = [0, 0, 1.2]; p.wristR = [0, 0, 1.2]; if (a.quy) { const q = HD.quy(nv, 9, a); Object.assign(p, { drop: q.drop, footL: q.footL, footR: q.footR, kneeL: q.kneeL, kneeR: q.kneeR, toe: q.toe }); p.handL.y -= q.drop; p.handR.y -= q.drop; } return p; },
  'gai-dau'(nv, u, a) { const p = coBan(a); tayPose(p, a.tay); const T = nv.diem('dau'); T.y += 0.06 * unitK(nv); T.x += Math.sin(u * 14) * 0.02; T.isWorld = true; p.handR = T; p.elbowR = V(-0.7, 0, 0.1); p.fingR = 'om'; p.expr = { happy: 0.6, blink: 0.3 }; return p; },
  'nga'(nv, u, a) { // ngã xuống cỏ rồi bò dậy (a.day: giây bắt đầu dậy)
    const p = coBan(a); const L1 = nv.L1 / nv.s, hipJu = nv.hipJ.y / nv.s; const f = seg(u, 0, 0.35), d = seg(u, a.day ?? 1.2, (a.day ?? 1.2) + 0.9);
    const nam = { ...p, rootX: 1.35, pos: p.pos.clone().add(V(Math.sin(p.heading), 0, Math.cos(p.heading)).multiplyScalar(0.1)), footL: null, footR: null, legRot: { left: [-0.4, 0, 0.1], right: [0.2, 0, -0.1], leftK: 0.6, rightK: 0.3 }, handL: V(0.3, 1.1, 0.35), handR: V(-0.3, 1.1, 0.35) }; nam.pos.y = 0.12;
    const bo = { ...HD.quy(nv, 0.6, a), spine: [0.5, 0, 0], handL: V(0.15, 0.05, 0.35), handR: V(-0.15, 0.05, 0.35), fingL: 'palm', fingR: 'palm' };
    if (d <= 0) return tron(p, nam, f); return d < 0.5 ? tron(nam, bo, d * 2) : tron(bo, p, (d - 0.5) * 2);
  },
  'leo'(nv, u, a) { // leo bậc: a.tu [x,z,y], a.den [x,z,y], a.bac (độ cao bậc), a.met 0..2 (mệt dần)
    const D = (a.t1 ?? 3) - (a.t0 ?? 0); const x = clamp(u / D); const A = V(a.tu[0], a.tu[2] || 0, a.tu[1]), Bp = V(a.den[0], a.den[2] || 0, a.den[1]);
    const p = HD.di(nv, u, { ...a, tu: [A.x, A.z], den: [Bp.x, Bp.z], em: 0.15, chuky: (a.chuky || 1.0) * (1 + 0.4 * (a.met || 0)) });
    const h = a.bac || 0.2, y = lerp(A.y, Bp.y, x); p.pos.y = Math.floor(y / h) * h + h * sm((y / h) % 1);
    p.spine[0] += 0.15 + 0.15 * (a.met || 0); p.head[0] -= 0.1; if ((a.met || 0) > 1) { p.handL = V(0.15, 0.55, 0.3); p.handR = V(-0.15, 0.55, 0.3); }
    return p;
  },
  'bi-kep'(nv, u, a) { // bị kẹp nách bay: thân nghiêng về trước, chân buông, tay quơ
    const p = coBan(a); p.rootX = 0.9; p.footL = null; p.footR = null; p.legRot = { left: [0.3 + 0.1 * Math.sin(u * 7), 0, 0.1], right: [0.5 + 0.1 * Math.sin(u * 7 + 1), 0, -0.1], leftK: 0.4, rightK: 0.5 };
    p.handL = V(0.35, 1.0, 0.25 + 0.05 * Math.sin(u * 9)); p.handR = V(-0.35, 1.0, 0.25); p.head = [-0.5, 0, 0]; p.wind = V(0, 0.3, -2.5); return p;
  },
  'bo'(nv, u, a) { // bò lên bậc: tư thế quỳ cúi (tay chống phía trước) nghiêng theo dốc; a.tu [x,z,y] -> a.den [x,z,y] trong t0..t1
    const D = (a.t1 ?? 3) - (a.t0 ?? 0); const x = clamp(u / D); const A = V(a.tu[0], a.tu[2] || 0, a.tu[1]), Bp = V(a.den[0], a.den[2] || 0, a.den[1]);
    const p = HD.quy(nv, 9, { ...a, vi: [0, 0], quy: 0.01, lay: 0, giu: 99 }); p.pos = A.clone().lerp(Bp, x); p.heading = Math.abs(Bp.x - A.x) + Math.abs(Bp.z - A.z) > 0.02 ? Math.atan2(Bp.x - A.x, Bp.z - A.z) : deg(a.huong ?? 90);
    const w = Math.sin(u * (a.nhip || 1.2) * 2 * Math.PI);
    p.rootX = -0.36; p.pos.y += 0.04; p.handL = V(0.13, 0.1 + 0.06 * Math.max(0, w), 0.45 + 0.05 * w); p.handR = V(-0.13, 0.1 + 0.06 * Math.max(0, -w), 0.45 - 0.05 * w);
    const ng = a.ngang || 0; p.head = [-0.1 - 0.75 * ng, 0, 0]; p.spine = [0.45 - 0.2 * ng, 0, 0.04 * w]; /* ngang 0..1: ngẩng đầu để cận cảnh thấy mặt */
    if (a.met) p.expr = { sad: 0.5, blink: 0.35 }; return p;
  },
  'roi'(nv, u, a) { // rơi khỏi mép: a.tu [x,y,z], bay theo hướng a.huong_roi (độ), xoay người, tay quơ
    const p = coBan({ ...a, vi: [a.tu[0], a.tu[2]] }); const d = deg(a.huong_roi ?? 0); const v = a.toc || 2.2;
    p.pos = V(a.tu[0] + Math.sin(d) * v * u, a.tu[1] + 1.5 * u - 4.9 * u * u, a.tu[2] + Math.cos(d) * v * u); p.rootX = -1.2 * u; p.rootZ = 0.8 * Math.sin(u * 3); p.rotOrder = 'XYZ';
    p.footL = null; p.footR = null; p.legRot = { left: [-0.6 + 0.4 * Math.sin(u * 9), 0, 0.2], right: [0.3 - 0.4 * Math.sin(u * 9), 0, -0.2], leftK: 0.6, rightK: 0.3 };
    p.handL = V(0.5, 1.5 + 0.2 * Math.sin(u * 11), 0.2); p.handR = V(-0.5, 1.5 + 0.2 * Math.cos(u * 11), 0.2); p.fingL = p.fingR = 'palm'; p.expr = { surprised: 1, aa: 0.8 }; return p;
  },
  'ngoi-bet'(nv, u, a) { // ngồi bệt dưới đất, hai tay chống sau
    const k = unitK(nv); const p = HD.ngoi(nv, u, { ...a, tay: 'dui', ghe: [a.vi[0], 0.1 * k, a.vi[1]] }); p.footL = V(0.14, F, 0.42); p.footR = V(-0.12, F, 0.36); p.spine = [-0.15, 0, 0];
    p.handL = V(0.2, 0.18, -0.2); p.handR = V(-0.2, 0.18, -0.2); p.elbowL = V(0.5, 0, -0.5); p.elbowR = V(-0.5, 0, -0.5); p.fingL = p.fingR = 'palm'; p.wristL = null; p.wristR = null; return p;
  },
  'bi-day'(nv, u, a) { // bị lực vô hình hất lùi: tay che mặt, trượt gót, bay lùi rồi ngã ngồi ở a.den
    const A = V(a.vi[0], 0, a.vi[1]), Bp = V(a.den[0], 0, a.den[1]); const b = a.bay || 0.7; const x = clamp(u / b);
    const p = coBan({ ...a }); p.pos = A.clone().lerp(Bp, 1 - Math.pow(1 - x, 2)); p.pos.y = (a.san || 0) + (a.nen || 0) * (1 - x * x) + 0.5 * Math.sin(Math.PI * Math.min(1, x * 1.1)) * (a.cao ?? 1); // nen: đứng trên đài cao rồi rơi xuống đất; san: bay lùi rồi đáp xuống sàn cao đó (đài đấu)
    p.spine = [-0.45, 0, 0]; p.head = [-0.35, 0, 0]; p.handL = V(0.05, 1.32, 0.18); p.handR = V(-0.05, 1.3, 0.2); p.fingL = p.fingR = 'palm'; p.wristL = [0, 0, 1.0]; p.wristR = [0, 0, 1.0];
    p.footL = V(0.12, F, 0.35); p.footR = V(-0.12, F, 0.25); p.drop = 0.12; p.expr = { surprised: 0.7, blink: 0.6 }; p.wind = V(Math.sin(p.heading), 0.3, Math.cos(p.heading)).multiplyScalar(3);
    if (x >= 1) { const q = HD['ngoi-bet'](nv, u, { ...a, vi: a.den, cao: a.san || 0 }); return tron(p, q, seg(u, b, b + 0.3)); }
    return p;
  },
  'nam-ngat'(nv, u, a) { // từ tư thế bò đổ nghiêng rồi nằm im (ngất)
    const p0 = HD.bo(nv, 9, { ...a, tu: [a.vi[0], a.vi[1], a.cao || 0], den: [a.vi[0] + 0.01, a.vi[1], a.cao || 0], t0: 0, t1: 10 }); const q = HD.nam(nv, u, { ...a, nghieng: true, cao: (a.cao || 0) + 0.02 });
    q.heading = p0.heading + Math.PI / 2; return tron(p0, q, seg(u, 0, 0.45));
  },
  'om'(nv, u, a, ctx) { // (đã bỏ ôm vòng tay — hay xuyên người/áo) đứng/quỳ sát bên, một tay đặt lên vai người kia (a.nv), tay kia nắm tay/để trước ngực
    const p = a.quy ? HD.quy(nv, 9, { ...a }) : coBan(a); const o = ctx.nv[a.nv]; if (!o) return p; const k = seg(u, 0, 0.4);
    o.root.updateMatrixWorld(true); const op = o.root.getWorldPosition(V()); const d = V(p.pos.x - op.x, 0, p.pos.z - op.z); const L = d.length() || 1;
    const MIN = (a.quy ? 0.62 : 0.45) * unitK(nv); /* đứng sát hơn (0,45) để tay nắm khuỷu người kia còn gập, không duỗi ngang */ if (L < MIN) p.pos.add(d.multiplyScalar((MIN - L) / L)); // không đứng lọt vào người kia
    p.heading = Math.atan2(op.x - p.pos.x, op.z - p.pos.z) + deg(a.lech_huong ?? 25); // hơi chéo người cho tay phải với tới vai
    const bt = (u1, u2) => { const A = o.B(u1).getWorldPosition(V()), Bq = o.B(u2).getWorldPosition(V()); const T = A.lerp(Bq, 0.62); T.y += 0.01; T.isWorld = true; return T; }; // tay đặt xuống bắp tay trên (không phải đỉnh vai) → khuỷu gập, hết duỗi thẳng ngang vai khi người thấp đặt tay lên người cao
    const TL = bt('leftUpperArm', 'leftLowerArm'), TR = bt('rightUpperArm', 'rightLowerArm'); const T = TR.distanceTo(p.pos) < TL.distanceTo(p.pos) ? TR : TL; // đặt tay lên vai phía gần
    const hL = o.B('leftHand').getWorldPosition(V()), hR = o.B('rightHand').getWorldPosition(V()); const chap = hL.distanceTo(hR) < 0.22 && hL.distanceTo(p.pos) < 0.75 * unitK(nv) + 0.3;
    if (k > 0.2 && chap) { const c = hL.clone().lerp(hR, 0.5); const ph = V(Math.cos(p.heading), 0, -Math.sin(p.heading)); const A = c.clone().addScaledVector(ph, 0.07), B = c.clone().addScaledVector(ph, -0.07); A.y -= 0.03; B.y += 0.03; A.isWorld = B.isWorld = true;
      p.handL = A; p.handR = B; p.elbowL = V(0.6, -0.6, 0); p.elbowR = V(-0.6, -0.6, 0); p.fingL = p.fingR = 'om'; } // người kia đang chắp tay → nắm lấy hai bàn tay
    else if (k > 0.2) { p.handR = T; p.elbowR = V(-0.7, -0.6, 0); p.fingR = 'relax'; p.handL = V(0.08, (a.quy ? 0.72 : 0.98), 0.2); p.elbowL = V(0.6, -0.5, 0); p.fingL = 'om'; }
    p.spine = [(p.spine?.[0] || 0) + 0.12, 0, 0]; p.head = [0.1, 0, 0]; p.expr = { sad: 0.7, blink: 0.3 }; return p;
  },
  'vac-ghe'(nv, u, a) { const p = coBan(a); const k = seg(u, 0, 0.5); p.handL = V(0.25, lerp(0.7, 1.75, k), 0.15); p.handR = V(-0.25, lerp(0.7, 1.75, k), 0.15); p.elbowL = V(0.6, -0.3, 0); p.elbowR = V(-0.6, -0.3, 0); p.fingL = p.fingR = 'cam'; p.wristL = [0, 0, 1.3]; p.wristR = [0, 0, 1.3]; p.spine = [0.3 * (1 - k) - 0.1 * k, 0, 0]; p.expr = { angry: 1, aa: 0.5 }; return p; },
  'tut-day'(nv, u, a) { // tụt dây sát vách (mặt quay vào vách, a.huong), từ a.tu [x,y,z] xuống a.den [x,y,z]
    const D = (a.t1 ?? 3) - (a.t0 ?? 0); const x = clamp(u / D); const p = coBan({ ...a, vi: [a.tu[0], a.tu[2]] }); p.pos = V3(a.tu).lerp(V3(a.den), x);
    const w = Math.sin(u * 5); p.footL = null; p.footR = null; p.legRot = { left: [-0.5 - 0.3 * w, 0, 0.15], right: [-0.5 + 0.3 * w, 0, -0.15], leftK: 0.7 + 0.2 * w, rightK: 0.7 - 0.2 * w };
    p.handL = V(0.03, 1.55 + 0.08 * w, 0.18); p.handR = V(-0.03, 1.35 - 0.08 * w, 0.18); p.fingL = p.fingR = 'fist'; p.spine = [-0.2, 0, 0]; p.head = [0.2, 0, 0]; return p;
  },
  'treo'(nv, u, a) { // treo một tay trên cành (a.vi [x,y,z] = điểm nắm)
    const k = unitK(nv); const p = coBan({ ...a, vi: [a.vi[0], a.vi[2]] }); p.pos = V(a.vi[0], a.vi[1] - 1.9 * k, a.vi[2]); p.footL = null; p.footR = null;
    p.legRot = { left: [0.1 * Math.sin(u * 2), 0, 0.05], right: [-0.1 * Math.sin(u * 2), 0, -0.05], leftK: 0.15, rightK: 0.3 };
    const T = V(a.vi[0], a.vi[1], a.vi[2]); T.isWorld = true; p.handR = T; p.elbowR = V(-0.3, 0, -0.3); p.fingR = 'fist'; p.handL = a.tay_kia ? V(0.15, 1.0, 0.2) : V(0.3, 1.0, 0.1); p.fingL = a.tay_kia ? 'cam' : 'relax';
    p.expr = { sad: 0.5, angry: 0.3 }; return p;
  },
  'lan'(nv, u, a) { // tiếp đất cuộn tròn lăn 2 vòng theo hướng a.huong, từ a.vi
    const k = unitK(nv); const p = coBan(a); const x = clamp(u / (a.lan || 0.9)); const d = V(Math.sin(p.heading), 0, Math.cos(p.heading));
    p.pos.addScaledVector(d, x * 1.6 * k); p.pos.y = 0.35 * k; p.rootX = x * Math.PI * 4; p.rotOrder = 'YXZ'; p.footL = null; p.footR = null;
    p.legRot = { left: [-1.8, 0, 0.1], right: [-1.8, 0, -0.1], leftK: 2.2, rightK: 2.2 }; p.handL = V(0.15, 0.9, 0.35); p.handR = V(-0.15, 0.9, 0.35); p.fingL = p.fingR = 'fist'; p.spine = [0.6, 0, 0]; p.head = [0.5, 0, 0];
    if (x >= 1) { const q = HD.nam(nv, u, { ...a, vi: [p.pos.x, p.pos.z], cao: 0, nghieng: true }); return tron(p, q, seg(u, a.lan || 0.9, (a.lan || 0.9) + 0.3)); }
    return p;
  },
  'toa-thien'(nv, u, a) { // ngồi xếp bằng tĩnh toạ (thổ nạp): a.vi [x,z], a.cao = mặt ngồi; hai tay đặt lên gối, lòng bàn tay ngửa; thở chậm
    const k = unitK(nv); const p = HD.ngoi(nv, u, { ...a, tay: 'dui', ghe: [a.vi[0], 0.1 * k, a.vi[1]] }); const hy = 0.1 + 0.085; // gốc đặt ở a.cao (mặt đá), hông cao hơn gốc 0.1
    p.footL = V(-0.16, F + 0.01, 0.2); p.footR = V(0.16, F + 0.06, 0.16); p.kneeL = V(1.0, 0.15, 0.35); p.kneeR = V(-1.0, 0.15, 0.35); // bàn chân gác dưới gối bên kia, gối dạt hai bên
    p.handL = V(0.2, hy + 0.06, 0.24); p.handR = V(-0.2, hy + 0.06, 0.24); p.elbowL = V(0.7, -0.3, -0.3); p.elbowR = V(-0.7, -0.3, -0.3); p.fingL = p.fingR = 'palm'; p.wristL = [0, 0, -0.4]; p.wristR = [0, 0, -0.4];
    const br = Math.sin(u * 2 * Math.PI / 5.5); p.spine = [0.02 + 0.02 * br, 0, 0]; p.chest = [0.015 * br, 0, 0]; p.head = [0.08, 0, 0]; p.expr = { blink: a.mo_mat ? 0 : 1, relaxed: 0.4 };
    if (a.p) { if (a.p.handL) p.wristL = null; if (a.p.handR) p.wristR = null; for (const [key, v] of Object.entries(a.p)) p[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v;
      for (const q of ['handL', 'handR']) if (a.p[q] && Math.abs(p[q].x) < 0.2 && p[q].z < 0.25) p[q].y = Math.min(p[q].y, 1.2); /* tay chống cằm khi ngồi: không quá miệng, không thì nắm tay đặt lên đỉnh đầu (T54 s35) */ for (const q of ['handL', 'handR']) if (a.p[q]) p[q].y = p[q].y > 0.88 ? p[q].y - 0.58 : Math.max(0.2, p[q].y - 0.24); } return p; // a.p đè tay/ đầu khi ngồi; độ cao tay: > 0,88 = số đo theo người đứng (ngực 1,0 · miệng 1,2), còn lại = số đo ngồi (đùi 0,5 · ngực 0,66 · chỉ tay 0,8)
  },
  'ngoi-xom'(nv, u, a) { // ngồi xổm (vd Tôn trưởng lão rình trên cành): a.vi [x,z], a.cao = chỗ đặt chân
    const p = coBan(a); p.drop = 0.42; p.footL = V(0.14, F, 0.08); p.footR = V(-0.14, F, 0.02); p.kneeL = V(0.3, 0, 1); p.kneeR = V(-0.3, 0, 1); p.hipPitch = 0.5; p.spine = [0.45, 0, 0]; p.head = [-0.35, 0, 0];
    p.handL = V(0.2, 0.55, 0.32); p.handR = V(-0.2, 0.55, 0.32); p.elbowL = V(0.6, 0, 0); p.elbowR = V(-0.6, 0, 0); p.fingL = p.fingR = 'relax';
    for (const [key, v] of Object.entries(a.p || {})) p[key] = (Array.isArray(v) && /^(hand|foot|elbow|knee)/.test(key)) ? V(...v) : v; /* a.p: đè tay/đầu khi ngồi xổm */ return p;
  },
  'mu-nuoc'(nv, u, a) { // quỳ bên suối múc nước bằng thùng/ vốc nước: a.vi, a.huong; tay chìa ra trước, lên xuống theo nhịp
    const p = HD.quy(nv, 9, { ...a, quy: 0.01 }); const w = 0.5 - 0.5 * Math.cos(u * 2 * Math.PI / (a.chuky || 2.2));
    p.spine = [0.55, 0, 0]; p.head = [-0.2, 0, 0]; p.handL = V(0.14, 0.05 + 0.3 * w, 0.62 - 0.15 * w); p.handR = V(-0.14, 0.05 + 0.3 * w, 0.62 - 0.15 * w); p.elbowL = V(0.6, -0.3, 0); p.elbowR = V(-0.6, -0.3, 0); p.fingL = p.fingR = 'cam'; return p;
  },
  nhay(nv, u, a) { // nhảy tại chỗ: a.vi, a.huong, a.cao (độ cao bật, m) hoặc a.cao_dan [đầu, cuối] tăng dần theo từng nhịp, a.chuky (giây/nhịp)
    const k = unitK(nv); const p = coBan({ ...a, cao: 0 }); const T = a.chuky || 0.9; const n = Math.floor(u / T), x = (u % T) / T; const h = a.cao_dan ? lerp(a.cao_dan[0], a.cao_dan[1], Math.min(1, n / Math.max(1, (a.so || 6) - 1))) : (a.cao ?? 0.4);
    const bay = x > 0.25 && x < 0.85 ? Math.sin(Math.PI * (x - 0.25) / 0.6) : 0, nen = x <= 0.25 ? Math.sin(Math.PI * x / 0.25) : x >= 0.85 ? Math.sin(Math.PI * (x - 0.85) / 0.15) : 0;
    p.pos.y += h * bay; p.drop = 0.18 * nen; p.footL = V(0.11, F + 0.05 * bay / k, 0.03); p.footR = V(-0.11, F + 0.05 * bay / k, -0.03); p.spine = [0.15 * nen - 0.05 * bay, 0, 0];
    p.handL = V(0.25, 0.95 + 0.35 * bay, 0.1); p.handR = V(-0.25, 0.95 + 0.35 * bay, 0.1); p.fingL = p.fingR = 'fist'; return p;
  },
  'nhin-xa'(nv, u, a) { const p = coBan(a); tayPose(p, a.tay); p.head = [-0.15, 0, 0]; return p; },
  // ---- hành động đời thường có ngữ cảnh (phim-dien-xuat 02/01/2027) — a.ghe [x, cao, z] = làm khi đang ngồi ----
  'thi-le'(nv, u, a) { // vái chào cổ trang: đưa tay bão quyền lên (0,35 s) → cúi a.cui rad (0,45) giữ a.giu s (0,9) → ngẩng → hạ tay; a.lay giây bắt đầu
    const p = coBan(a); const l0 = a.lay ?? 0.1, c = a.cui ?? 0.45, g = a.giu ?? 0.9, hip = nv.hipJ.y / nv.s;
    const kt = seg(u, l0, l0 + 0.35) * (1 - seg(u, l0 + 1.05 + g, l0 + 1.45 + g)), kc = seg(u, l0 + 0.25, l0 + 0.6) * (1 - seg(u, l0 + 0.6 + g, l0 + 1.05 + g));
    const q = TAY['om-quyen'](); const th = c * kc; const xoay = v => V(v.x, hip + (v.y - hip) * Math.cos(th), v.z + (v.y - hip) * Math.sin(th)); // tay đi theo thân khi cúi
    p.handL = p.handL.clone().lerp(xoay(q.handL), kt); p.handR = p.handR.clone().lerp(xoay(q.handR), kt); if (kt > 0.4) Object.assign(p, { elbowL: q.elbowL, elbowR: q.elbowR, fingL: q.fingL, fingR: q.fingR, wristL: q.wristL, wristR: q.wristR });
    p.spine[0] += th * 0.75; p.hipPitch = th * 0.25; p.head[0] += th * 0.3; p.expr = { relaxed: 0.3 * kc }; return p; },
  uong(nv, u, a) { // uống: đồ uống ở tay phải ("cam": [["chen"|"ho-lo"|"bat", "rightHand"]]); a.tu giây đưa lên (0,3), a.hop thời gian nhấp (1,0); đứng hoặc ngồi (a.ghe)
    const p = a.ghe ? HD.ngoi(nv, u, a) : coBan(a); const dy = a.ghe ? 0.02 - (p.drop || 0) : 0; const t0 = a.tu ?? 0.3, h = a.hop ?? 1.0;
    const k = seg(u, t0, t0 + 0.5) * (1 - seg(u, t0 + 0.5 + h, t0 + 0.9 + h)), ng = seg(u, t0 + 0.35, t0 + 0.6) * (1 - seg(u, t0 + 0.4 + h, t0 + 0.7 + h));
    p.handR = V(-0.12, 1.0 + dy, 0.26).lerp(V(-0.03, 1.33 + dy, 0.15), k); p.elbowR = V(-0.7, -0.6, 0); p.fingR = 'cam'; p.wristR = [0, 0, 0.2 + 0.5 * ng];
    p.head[0] -= 0.16 * ng; p.neck[0] -= 0.06 * ng; p.expr = { blink: 0.5 * ng }; return p; },
  'rot-tra'(nv, u, a) { // rót trà: ấm/ bình ở tay phải ("cam": [["binh-su", "rightHand"]]) nghiêng rót vào chén tại a.chen [x,y,z] (thế giới; thiếu = trước mặt), tay trái đỡ ống tay áo; a.tu (0,2), a.rot thời gian rót (1,4)
    const p = a.ghe ? HD.ngoi(nv, u, a) : coBan(a); const dy = a.ghe ? 0.02 - (p.drop || 0) : 0, k0 = unitK(nv); let C = V(-0.05, 0.9 + dy, 0.42);
    if (a.chen) { const dx = a.chen[0] - p.pos.x, dz = a.chen[2] - p.pos.z, hh = p.heading; C = V((dx * Math.cos(hh) - dz * Math.sin(hh)) / k0, (a.chen[1] - p.pos.y) / k0, (dx * Math.sin(hh) + dz * Math.cos(hh)) / k0); }
    const t0 = a.tu ?? 0.2, r = a.rot ?? 1.4; const k = seg(u, t0, t0 + 0.5) * (1 - seg(u, t0 + 0.6 + r, t0 + 1.1 + r)), ng = seg(u, t0 + 0.45, t0 + 0.8) * (1 - seg(u, t0 + 0.5 + r, t0 + 0.8 + r));
    p.handR = p.handR.clone().lerp(C.clone().add(V(-0.1, 0.22, -0.03)), k); p.elbowR = V(-0.8, -0.3, -0.1); p.fingR = 'cam';
    p.handL = p.handL.clone().lerp(V(-0.02, 1.0 + dy, 0.3), 0.8 * k); if (k > 0.5) { p.fingL = 'palm'; p.elbowL = V(0.6, -0.5, 0); }
    p.spine[0] += 0.12 * k; p._nghieng = ['binh-su', 1.1 * ng]; if (k > 0.3) p._nhin = C.clone(); return p; },
  'doc-sach'(nv, u, a) { // cầm sách đọc ("cam": [["sach", "leftHand"]]): hai tay đỡ sách mở trước ngực, mắt nhìn trang, lật trang mỗi a.lat s (4; 0 = không lật); đứng hoặc ngồi (a.ghe)
    const p = a.ghe ? HD.ngoi(nv, u, a) : coBan(a); const dy = a.ghe ? 0.02 - (p.drop || 0) : 0; const S0 = V(0, 1.0 + dy, 0.3);
    Object.assign(p, { handL: V(0.1, S0.y, S0.z), handR: V(-0.1, S0.y, S0.z), elbowL: V(0.6, -0.5, 0), elbowR: V(-0.6, -0.5, 0), fingL: 'om', fingR: 'om', wristL: [0, 0, -0.5], wristR: [0, 0, -0.5] });
    const lat = a.lat ?? 4; if (lat > 0) { const x = u % lat, kk = x > lat - 0.9 ? Math.sin(Math.PI * (x - lat + 0.9) / 0.7) * (x < lat - 0.2 ? 1 : 0) : 0; p.handR = p.handR.clone().add(V(0.13 * kk, 0.05 * kk, 0.02 * kk)); }
    p.spine[0] += 0.05; p._nhin = S0.clone().add(V(0, 0.02, 0.04)); return p; },
  'day-cua'(nv, u, a) { // đẩy cửa: hai tay áp cánh cửa (a.tu giây chạm, 0,3) rồi đẩy a.day s (0,8), người đổ tới, chân sau trụ; a.xa độ đẩy (0,22)
    const p = coBan(a); const t0 = a.tu ?? 0.3, D = a.day ?? 0.8; const k = seg(u, 0, t0), kd = seg(u, t0, t0 + D), kr = seg(u, t0 + D + 0.2, t0 + D + 0.6), w = k * (1 - kr);
    const z = 0.34 + (a.xa ?? 0.22) * kd; p.handL = p.handL.clone().lerp(V(0.16, 1.1, z), w); p.handR = p.handR.clone().lerp(V(-0.16, 1.1, z), w);
    if (w > 0.4) Object.assign(p, { fingL: 'palm', fingR: 'palm', wristL: [0.9, 0, 0], wristR: [0.9, 0, 0], elbowL: V(0.8, -0.5, 0), elbowR: V(-0.8, -0.5, 0) });
    p.spine[0] += 0.12 * kd * (1 - kr); p.footR = V(-0.1, F, -0.03 - 0.1 * kd * (1 - kr)); return p; },
};


// huong/ tu_huong dạng "nv:th" (quay mặt về nhân vật) hoặc [x, z] (quay về điểm) → độ. Hết lỗi đoán sai 0/180 làm hai người quay lưng nhau.
function viTriNv(ctx, id) { const o = ctx?.nv?.[id]; const dd = ctx?.defs?.[id]; const a = (dd?.hd || [])[0] || {}; const v = a.vi || a.tu || (a.ghe ? [a.ghe[0], a.ghe[2]] : null);
  if (o && (o.root.position.x || o.root.position.z)) return [o.root.position.x, o.root.position.z]; return v ? [v[0], v.length > 2 && a.hd !== 'dung' ? v[2] : v[1]] : null; }
function gocToi(a, dich, ctx, id) { const p = typeof dich === 'string' ? viTriNv(ctx, dich.replace(/^nv:/, '')) : dich; const me = a.vi || a.tu; if (!p || !me) return 0; return Math.atan2(p[0] - me[0], p[1] - me[1]) * 180 / Math.PI + (a.lech_huong || 0); }
function giaiHuong(a, nv, ctx) { if (!a || (typeof a.huong !== 'string' && !Array.isArray(a.huong) && typeof a.tu_huong !== 'string')) return a; const b = { ...a };
  if (typeof a.huong === 'string' || Array.isArray(a.huong)) b.huong = gocToi(a, a.huong, ctx); if (typeof a.tu_huong === 'string') b.tu_huong = gocToi(a, a.tu_huong, ctx); return b; }
// ---------- BIỂU CẢM TRỘN (backlog N3, phim-my-thuat): tên biểu cảm riêng → trộn từ 14 biểu cảm chuẩn VRM ----------
// dùng trong shot: "bieucam": [[0, {"dau-don": 1}], [2, {"quyet-tam": 0.8, "aa": 0.2}]] — số = độ mạnh 0..1, trộn được với biểu cảm chuẩn
export const BIEUCAM = {
  'dau-don': { sad: 0.7, blink: 0.45, angry: 0.35, ee: 0.3 }, 'nghien-rang': { angry: 0.9, ee: 0.5, blink: 0.15 }, 'gian-du': { angry: 1, blink: 0.1, aa: 0.15 },
  'cuoi-khay': { happy: 0.35, relaxed: 0.45, blink: 0.25, angry: 0.12 }, 'kinh-hai': { surprised: 0.95, sad: 0.35, oh: 0.45 }, 'quyet-tam': { angry: 0.45, relaxed: 0.15, blink: 0.12 },
  'met-la': { relaxed: 0.55, sad: 0.4, blink: 0.55, aa: 0.25 }, 'nghi-ngo': { angry: 0.3, blink: 0.3, relaxed: 0.2 }, 'buon-lang': { sad: 0.85, blink: 0.35 }, 'ngac-nhien': { surprised: 0.75, aa: 0.3 },
  'cam-dong': { sad: 0.5, happy: 0.4, blink: 0.25 }, 'lanh-lung': { relaxed: 0.5, blink: 0.2, angry: 0.1 }, 'so-hai': { surprised: 0.6, sad: 0.55, ih: 0.2 }, 'mim-cuoi': { happy: 0.45, relaxed: 0.3 },
  'khinh-bi': { angry: 0.35, relaxed: 0.4, blink: 0.3, happy: 0.1 }, 'ngu-ngac': { surprised: 0.4, aa: 0.45, relaxed: 0.2 },
};
function moBieuCam(e) { let o = null; for (const k of Object.keys(e)) { const r = BIEUCAM[k]; if (!r) continue; o = o || { ...e }; delete o[k]; for (const [b, v] of Object.entries(r)) o[b] = Math.max(o[b] || 0, v * e[k]); } return o || e; }
// ---------- đánh giá một nhân vật tại thời điểm t ----------
const LINE_ON = (ctx, id, t) => !!(ctx.dangNoi && ctx.dangNoi(id, t));
// bước ngắn (< 1,6 m) ngược hướng đang đứng (> 125°) → bước lùi, mặt giữ nguyên (T53 s33: quay 180° đi 1 m rồi quay lại 180° = xoay vòng). Tắt: nv "tu_lui": false hoặc mục di ghi "lui": false
function tuLui(list, k, nv, d, ctx) { const a = giaiHuong(list[k], nv, ctx); if (!a || a.hd !== 'di' || a.lui != null || k < 1 || !a.tu || !a.den || d.tu_lui === false) return a;
  const L = Math.hypot(a.den[0] - a.tu[0], a.den[1] - a.tu[1]); if (L < 0.05 || L > 1.6) return a; const pv = list[k - 1]; if (pv.hd === 'di') return a;
  const hp = (HD[pv.hd] || HD.dung)(nv, (a.t0 ?? 0) - (pv.t0 ?? 0), { ...d, ...giaiHuong(pv, nv, ctx) }, ctx).heading; const hd = Math.atan2(a.den[0] - a.tu[0], a.den[1] - a.tu[1]);
  return Math.abs(Math.atan2(Math.sin(hd - hp), Math.cos(hd - hp))) > 2.18 ? { ...a, lui: true } : a; }
export function tuThe(nv, d, t, ctx) {
  const list = d.hd || [{ hd: 'dung' }];
  let i = 0; for (let k = 0; k < list.length; k++) if ((list[k].t0 ?? 0) <= t) i = k;
  const cur = tuLui(list, i, nv, d, ctx); const fn = HD[cur.hd] || HD.dung;
  let p = fn(nv, t - (cur.t0 ?? 0), { ...d, ...cur }, ctx);
  // trộn mềm 0.35 s sang hành động mới (trừ khi hành động tự lo chuyển)
  const prev = list[i - 1];
  if (prev && !cur.cat && !(cur.hd === 'ngoi' && cur.tu_dung)) {
    const bl = cur.tron ?? 0.35; const k = (t - (cur.t0 ?? 0)) / bl;
    if (k < 1 && prev) { const pp = (HD[prev.hd] || HD.dung)(nv, (cur.t0 ?? 0) - (prev.t0 ?? 0), { ...d, ...tuLui(list, i - 1, nv, d, ctx) }, ctx); p = tron(pp, p, sm(k)); }
  }
  p.spine = [...(p.spine || [0, 0, 0])]; p.neck = [...(p.neck || [0, 0, 0])]; p.head = [...(p.head || [0, 0, 0])];
  // đứng: dồn trọng tâm một chân (contrapposto) — tắt bằng "trong_tam": 0
  if (['dung', 'nhin-xa'].includes(cur.hd || 'dung') && !cur.cui && cur.tu_huong == null && (d.trong_tam ?? cur.trong_tam) !== 0) {
    const h = hash(nv.ma.length * 7 + (nv.id || '').length, 21); const ben = (d.trong_tam ?? cur.trong_tam) || (h < 0.5 ? 1 : -1);
    const kp = prev && !cur.cat ? sm((t - (cur.t0 ?? 0)) / 0.5) : 1; trongTam(p, t + h * 5, ben, 8 + h * 5, 0.9 * kp);
  }
  // thở
  const br = Math.sin((t + hash(ctx.seed || 1, nv.ma.length) * 3) * 2 * Math.PI / (d.tho || 3.4));
  p.spine[0] += 0.014 * br; p.chest = [...(p.chest || [0, 0, 0])]; p.chest[0] += 0.008 * br;
  // đưa tay tới vật/ người (IK cánh tay): d.tay_toi = [[t0, t1, đích, 'R'|'L', cao]] — đích: [x,y,z] | "nv:id:bo" | "vat:id:ten" (đạo cụ người khác đang cầm, vd "vat:vl:bat")
  let nhinDo = null; // tay với tới đồ → mắt nhìn theo đồ (khi shot không ghi nhin)
  for (const q of d.tay_toi || []) { const [a0, a1, dich, ben = 'R', cao = 0.06] = q; if (t < a0 - 0.4 || t > a1 + 0.4) continue; const k2 = sm((t - a0 + 0.4) / 0.4) * (1 - sm((t - a1) / 0.4));
    let W = null; if (Array.isArray(dich)) W = V3(dich); else if (typeof dich === 'string' && dich.startsWith('vat:')) { const [, id2, ten2] = dich.split(':'); const o2 = ctx.nv?.[id2]; const pr = o2 && (o2.props[ten2 + 'rightHand'] || o2.props[ten2 + 'leftHand']); if (pr) { W = pr.getWorldPosition(V()); } }
    else if (typeof dich === 'string' && dich.startsWith('deo:')) { const g = (nv._deo || []).find(x => x.userData.ten === dich.slice(4)); if (g) { g.updateMatrixWorld(true); W = g.localToWorld(V(0, 0.02, 0)); } } // đồ đang đeo (deo.js): với tới để rút/ lấy
    else W = diemNhin(dich, ctx, nv);
    if (W && k2 > 0) { W = W.clone().add(V(0, cao, 0)); const key = ben === 'L' ? 'handL' : 'handR'; nv.root.updateMatrixWorld(true); const cur = p[key]?.isWorld ? p[key].clone() : nv.root.localToWorld((p[key] || V(0, 0.9, 0.2)).clone().multiplyScalar(nv.s));
      const M = cur.lerp(W, k2); M.isWorld = true; p[key] = M; p[ben === 'L' ? 'elbowL' : 'elbowR'] = V(ben === 'L' ? 0.7 : -0.7, -0.5, 0); if (k2 > 0.3) nhinDo = W; } }
  // cầm đồ nặng (camnam NANG): tay chùng + khuỷu thẳng, thân nghiêng đối trọng; ≥ 2,5 và tay kia rảnh → tay kia đỡ dưới đồ
  for (const [sd, key, ok, sg] of [['right', 'handR', 'handL', -1], ['left', 'handL', 'handR', 1]]) { const c = nv.camTay?.[sd]; if (!c || !c.obj.visible || !p[key] || p[key].isWorld) continue; const n = NANG[c.ten] || 0; if (!n) continue;
    p[key] = p[key].clone(); p[key].y -= 0.025 * Math.min(n, 4); p.spine[2] = (p.spine[2] || 0) - sg * 0.022 * Math.min(n, 4); p.chest[2] = (p.chest[2] || 0) - sg * 0.012 * Math.min(n, 4);
    const kia = sd === 'right' ? 'left' : 'right'; if (n >= 2.5 && !nv.camTay?.[kia]?.obj.visible && !(p[ok]?.isWorld) && d.do_ho !== false) { c.obj.updateMatrixWorld(true); const W2 = c.obj.localToWorld(V(0, 0, 0)).add(V(0, -0.04, 0)); W2.isWorld = true; p[ok] = W2; p[ok === 'handL' ? 'elbowL' : 'elbowR'] = V(ok === 'handL' ? 0.7 : -0.7, -0.6, 0); p[ok === 'handL' ? 'fingL' : 'fingR'] = 'om'; } }
  // quay đầu nhìn
  let look = giaTri(d.nhin, t); if (!d.nhin && nhinDo) look = [nhinDo.x, nhinDo.y, nhinDo.z];
  if (!d.nhin && !nhinDo && p._nhin?.isVector3) { nv.root.updateMatrixWorld(true); const w = nv.root.localToWorld(p._nhin.clone().multiplyScalar(nv.s)); look = [w.x, w.y, w.z]; } // hành động tự nhìn (đọc sách, rót trà…)
  const DX = !d.nhin && !nhinDo && !p._nhin && d.tu_nhin !== false && ctx.defs && batDX(d, ctx) ? nhinDX(nv, d, t, ctx) : null; // ánh mắt tự động: nhìn người mình đáp lời, nghe thì quay về người nói trễ 0,3–0,8 s, liếc, cụp mắt
  if (DX) look = [DX.dau.x, DX.dau.y, DX.dau.z];
  else if (!d.nhin && !p._nhin && !d.nen && d.tu_nhin !== false && ctx.defs) { // không ghi nhin: người nghe nhìn người đang nói; người nói nhìn người gần nhất
    const chinh = Object.keys(ctx.defs).filter(id => id !== nv.id && !ctx.defs[id].nen && ctx.nv[id]);
    const noi = chinh.find(id => LINE_ON(ctx, id, t)); if (noi) look = 'nv:' + noi;
    else if (LINE_ON(ctx, nv.id, t) && chinh.length) { const me = nv.root.position; look = 'nv:' + chinh.reduce((a, b) => ctx.nv[a].root.position.distanceTo(me) <= ctx.nv[b].root.position.distanceTo(me) ? a : b); }
  }
  if (look) {
    const tgt = diemNhin(look, ctx, nv); if (tgt) {
      nv.root.updateMatrixWorld(true);
      const head = nv.diem('dau'); const loc = tgt.clone().sub(head).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion()).invert());
      let yaw = Math.atan2(loc.x, loc.z), pitch = -Math.atan2(loc.y, Math.hypot(loc.x, loc.z));
      // (Mac) đầu không lật trong một khung: đích sau lưng (±180°) giữ nguyên bên đang quay; quay đầu tối đa 7 rad/s. Khung nhảy cóc (soát trước, đầu shot) thì lấy thẳng đích
      const dtq = t - (nv._yawT ?? -9), lien = dtq >= 0 && dtq < 0.1; if (lien && Math.abs(yaw) > 2.5 && nv._yawCu) yaw = Math.abs(yaw) * Math.sign(nv._yawCu);
      yaw = clamp(yaw, -1.2, 1.2); pitch = clamp(pitch, -0.6, 0.5);
      if (lien) { const b = 7 * dtq; yaw = clamp(yaw, nv._yawCu - b, nv._yawCu + b); pitch = clamp(pitch, nv._pitCu - b, nv._pitCu + b); } nv._yawT = t; nv._yawCu = yaw; nv._pitCu = pitch;
      const kk = d._lookK ?? 1; // mượt do khung trước
      p.neck[1] += yaw * 0.4; p.head[1] += yaw * 0.5; p.chest[1] += yaw * 0.12; p.neck[0] += pitch * 0.4; p.head[0] += pitch * 0.5;
      nv._lookTgt = DX ? DX.mat : (d.nhin && batDX(d, ctx) ? matLiec(nv, d, t, ctx, tgt) : tgt); // mắt đi trước đầu + liếc nhỏ; shot ghi nhin chỗ khác → mắt liếc người đang nói
    }
  } else nv._lookTgt = null;
  // biểu cảm theo mốc
  const ex = { ...(p.expr || {}) };
  let daNham = false; for (const [tt, e0] of (d.bieucam || [])) { const e = moBieuCam(e0); const k = seg(t, tt, tt + (daNham && e.blink == null ? 0.12 : 0.3)); if (k > 0) { for (const key of Object.keys(e)) ex[key] = lerp(ex[key] || 0, e[key], k); if (daNham && e.blink == null) ex.blink = lerp(ex.blink || 0, 0, k); } if (e.blink != null) daNham = e.blink > 0.3; } // mốc trước nhắm mắt, mốc sau không nhắc tới → mở mắt lại (trước đây nhắm luôn tới hết cảnh)
  if (d.bieucam_co) Object.assign(ex, moBieuCam(d.bieucam_co));
  // nhép miệng
  const m = (ctx.nghi?.(nv.id, t) ? 0 : ctx.mieng?.(nv.id, t)) || 0; let dxChop = false; // độc thoại nội tâm (nghi): không nhép miệng
  if (!d.khong_dien && batDX(d, ctx)) dxChop = thanDX(nv, d, t, ctx, p, ex, { cur, TAY }); // cử chỉ theo nhịp câu, biểu cảm theo cảm xúc, phản ứng người nghe, chớp theo nhịp nói
  else if (!d.khong_dien) {
    const sd = hash(nv.ma.length, 13) * 6;
    if (m > 0 || (ctx.mieng && LINE_ON(ctx, nv.id, t))) { // đang nói cả câu (kể cả khoảng lặng giữa câu) p.dangNoi = 1;
      p.head[0] += 0.045 * Math.sin(t * 4.3 + sd) + 0.03 * Math.sin(t * 1.7); p.spine[1] = (p.spine[1] || 0) + 0.05 * Math.sin(t * 0.9 + sd); p.head[2] = (p.head[2] || 0) + 0.04 * Math.sin(t * 0.7 + sd);
      const cur = (d.hd || [])[0] || {}; const tay = cur.tay; const dung = ['dung', 'nhin-xa', undefined].includes(cur.hd) && (!tay || tay === 'buong');
      if (dung && p.handR && !p.handR.isWorld) { const g = sm(clamp((Math.sin(t * 1.1 + sd) - 0.2) / 0.5)); p.handR = p.handR.clone().lerp(V(-0.2, 1.02, 0.3), g * 0.85); p.elbowR = V(-0.7, -0.5, 0.1); if (g > 0.3) p.fingR = 'palm'; }
    } else { if (typeof look === 'string' && look.startsWith('nv:')) { const id = look.split(':')[1]; if (ctx.mieng && LINE_ON(ctx, id, t)) p.head[0] += 0.07 * Math.max(0, Math.sin(t * 1.9 + sd)) ** 3; } }
  }
  const vs = m > 0 ? ctx.vis?.(nv.id, t) : null; const VIS = { a: 'aa', i: 'ih', u: 'ou', e: 'ee', o: 'oh' };
  if (vs && vs[0] != null) { const [c, c0] = vs; // nhép theo âm tiết tiếng Việt; '-' = khép môi
    if (VIS[c]) ex[VIS[c]] = Math.max(ex[VIS[c]] || 0, clamp(m * 1.15 * 0.75));
    if (VIS[c0] && c0 !== c) ex[VIS[c0]] = Math.max(ex[VIS[c0]] || 0, clamp(m * 1.15 * 0.3));
  } else if (m > 0) { const vw = Math.sin(t * 24 * 1.7 + nv.ma.length) * 0.5 + 0.5; ex.aa = Math.max(ex.aa || 0, clamp(m * 1.1 * (0.55 + 0.45 * vw))); ex.oh = Math.max(ex.oh || 0, clamp(m * 0.5 * (1 - vw))); ex.ih = Math.max(ex.ih || 0, clamp(m * 0.3 * vw)); }
  for (const [tg, q] of (d.gat || [])) { const x = (t - tg) / 0.4; if (x > 0 && x < 1) p.head[0] += q * Math.sin(Math.PI * x); }
  // chớp mắt tự nhiên
  if (!ex.blink && !d.khong_chop && !dxChop) { const per = 3.1 + hash(nv.ma.length, 7) * 1.8; const ph = (t + hash(nv.ma.length, 9) * per) % per; if (ph < 0.15) ex.blink = Math.sin(Math.PI * ph / 0.15); }
  // mí khép quá 0,8 (hoặc cộng dồn với relaxed/happy/sad cũng khép mi) làm hàng mi mỏng dần rồi mất → chặn lại
  if (ex.blink > 0) ex.blink = Math.min(ex.blink, Math.max(0, 0.84 - 0.55 * (ex.relaxed || 0) - 0.7 * (ex.happy || 0) - 0.2 * (ex.sad || 0)));
  p.expr = ex; nv._nghieng = p._nghieng || null; // rót trà: đồ cầm nghiêng (camnam.js)
  if (d.gio_toc) { const g = giaTri(d.gio_toc, t); if (g) p.wind = V3(g); } if (d.toc_che_mat ?? ctx.tocCheMat) p.tocCheMat = true; // K12: cố ý cho tóc bay trùm mặt
  // động tác clip (dongtac.js): hành động hiện tại + hành động trước để trộn mềm (tính từ dòng thời gian → render chia đoạn không giật)
  if (d.dong_tac !== false && ctx.dongTac !== false) { p.clip = chonClip({ ...d, ...cur }, t - (cur.t0 ?? 0), nv, p);
    if (prev && !cur.cat) { const bl = cur.tron ?? 0.35, kk = (t - (cur.t0 ?? 0)) / bl; if (kk < 1) { const pv = { ...d, ...tuLui(list, i - 1, nv, d, ctx) }; p.clip0 = chonClip(pv, t - (prev.t0 ?? 0), nv, null); p.clipK = sm(kk); if (!p.clip0 && !p.clip) delete p.clip0; } } }
  // V2 DIỄN HỘI THOẠI (phim-my-thuat 03/01/2027): người nói đổi cử chỉ theo câu, người nghe gật/ nghiêng đầu — chồng nửa trên, trộn mượt theo dòng thời gian. Tắt: nv/ shot "dien_thoai": false
  if (d.dong_tac !== false && ctx.dongTac !== false && d.dien_thoai !== false && ctx.dienThoai !== false && !cur.clip && ['dung', 'ngoi', 'ngoi-bet', 'tu-the', undefined].includes(cur.hd)) {
    const cau = ctx.cauNoi?.(nv.id, t), tay = !cur.tay || cur.tay === 'buong' || cur.tay === 'dui';
    let g = null, t0g = 0, dai = 0, bo = 'tren', w = 0.8;
    if (cau && tay) { const x = cau.text.toLowerCase(); const id = /đa tạ|cảm ơn|tạ ơn/.test(x) ? 'thankful' : /\?/.test(x) ? 'shrugging' : /(^|\s)(không|đừng|chớ|thôi)(\s|[,.!])/.test(x) ? 'dismissing_gesture'
        : /!/.test(x) ? (/(giết|chết|cút|to gan|láo|hỗn|dám)/.test(x) ? 'angry_gesture' : /!!|quát|gầm/.test(x) ? 'yelling' : 'pointing_forward') : null;
      if (id && coDongTac(id)) { g = id; t0g = cau.at; dai = Math.min(cau.dur, 3.2); } }
    else if (!cau && !batDX(d, ctx)) { /* người nghe: dienxuat.js đã lo (gật/ phản ứng giữ hướng nhìn) — clip gật chỉ chạy khi tắt diễn xuất */ const kh = ctx.cauNguoiKhac?.(nv.id, t); if (kh && (d.phan_ung ?? true)) { const id = kh.i % 2 ? 'head_nod_yes' : 'acknowledging'; if (coDongTac(id)) { g = id; t0g = kh.at + 0.5; dai = Math.min(kh.dur - 0.5, 2.4); bo = 'dau'; w = 0.55; } } }
    if (g && t >= t0g && t < t0g + dai) { const u = t - t0g, k = Math.min(sm(u / 0.35), sm((t0g + dai - t) / 0.4)); const cg = { id: g, t: u, w, bo, tay: bo === 'tren', lap: false };
      if (k >= 1) { p.clip = cg; delete p.clip0; } else { if (p.clip) { p.clip0 = p.clip; } p.clip = cg; p.clipK = k; if (!p.clip0) { p.clip = { ...cg, w: w * k }; delete p.clipK; } } } }
  return p;
}
// chọn clip cho hành động a tại u giây (p: tư thế engine để biết đang nói/ quãng đi). null = giữ động tác tự viết
const IDLE = ['breathing_idle', 'neutral_idle', 'standing_idle'];
export function chonClip(a, u, nv, p) {
  const ex = a.clip; if (ex) { const o0 = typeof ex === 'string' ? { id: ex } : ex, o = { ...o0, id: tenClip(o0.id) }; if (!coDongTac(o.id)) return null; // "clip": "formal_bow" | {id, tu, toc, w, bo, tay, dich, lap, tu0}
    return { id: o.id, t: o.khop != null ? tgKhop(u, o) : (u - (o.tu0 ?? 0)) * (o.toc ?? 1) + (o.tu ?? 0), w: o.w ?? 1, bo: o.bo || 'than', tay: o.tay ?? true, giu_tay: o.giu_tay, dich: o.dich, lap: o.lap }; }
  if (a.tu_dong_tac === false) return null;
  const hH = (nv.restHips?.y || 0.9) * (nv.root?.scale.x || 1);
  if (a.hd === 'di') { const v = p?._toc ?? (Math.hypot((a.den?.[0] ?? 0) - (a.tu?.[0] ?? 0), (a.den?.[1] ?? 0) - (a.tu?.[1] ?? 0)) / Math.max((a.t1 ?? 3) - (a.t0 ?? 0), 1e-3));
    const id = a.lui ? 'walk_backward' : a.met ? 'injured_walk' : a.buon ? 'sad_walk' : a.rinh ? 'sneak_walk' : v > 4.2 ? 'fast_run' : v > 2.4 ? 'standard_run' : v > 1.7 ? 'jogging' : 'standard_walk';
    if (!coDongTac(id)) return null; const s = p?._quang ?? u * v, buoc = a.buoc ?? (/run|jog/.test(id) ? 0.75 : 0.62); return { id, t: s / (tocTuNhien(id, hH) * buoc), w: 1, bo: 'than', tay: !(a.tay && a.tay !== 'buong'), buoc }; } // buoc: sải chân so với clip (áo dài mặc định 0,62; nhịp bước tự nhanh lên để chân không trượt)
  if ((a.hd || 'dung') === 'dung' && !a.cui && !a.p && a.tu_huong == null) { const h = hash((nv.ma || '').length * 7 + (nv.id || '').length, 23);
    const id = tenClip(a.cho || (a.buon ? 'sad_idle' : IDLE[Math.floor(h * IDLE.length)])); if (!coDongTac(id)) return null;
    return { id, t: u + h * 7, w: a.cho_w ?? 1, bo: 'than', tay: (!a.tay || a.tay === 'buong') && !p?.dangNoi }; }
  return null;
}
// giá trị theo mốc [[t, v], ...] (bậc thang)
export function giaTri(list, t) { if (!list) return null; if (!Array.isArray(list[0])) return list; let v = null; for (const [tt, x] of list) if (tt <= t) v = x; return v; }
export function diemNhin(look, ctx, nv) {
  if (Array.isArray(look)) return V3(look);
  if (look === 'may') return ctx.camera.position.clone();
  if (typeof look === 'string' && look.startsWith('nv:')) { const [, ma, bo] = look.split(':'); const o = ctx.nv[ma]; return o ? o.diem(bo || 'dau') : null; }
  if (typeof look === 'string' && look.startsWith('vat:')) { const [, ma, ten] = look.split(':'); const o = ctx.nv[ma]; const pr = o && (o.props[ten + 'rightHand'] || o.props[ten + 'leftHand']); return pr ? pr.getWorldPosition(new THREE.Vector3()) : null; }
  return null;
}
