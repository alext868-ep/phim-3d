// Đặt thú vào shot (dùng ThuVat): bạch hổ (giữ tham số cũ rinh/gam/vo/vuot), ngựa kéo xe, thú chung 'thu' (chim, gà...)
import { THREE, V, V3, clamp, lerp, hash, deg } from './core.js';
import { ThuVat } from './thuvat.js';

const eio = u => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
// gắn vòng cập nhật theo thời gian khung (dt tính từ khung trước; khung đầu = hâm nóng)
function chay(k, thu, fn) { let t0 = null; k.capNhat.push(t => { const dt = t0 == null ? 0 : Math.max(0, t - t0); const moi = t0 == null; t0 = t; if (fn) fn(t, dt); thu.capNhat(t, dt, moi); }); }

// ---------- bạch hổ ----------
// h: {vi, huong, rinh:[t0,t1], buoc, gam: t, vo:[t0,t1,tu,den], vuot: t (vuốt bổ), chay: [[t,x,z],...], lich, dai (rãi), khi:false}
export async function taoHo(k, h) {
  const thu = await ThuVat.nap(k, 'ho', { vi: h.vi, huong: h.huong ?? 0 });
  const fw = V(Math.sin(deg(h.huong ?? 0)), 0, Math.cos(deg(h.huong ?? 0)));
  const lich = h.lich ? h.lich.map(x => [...x]) : [[-9, h.rinh && h.rinh[1] > h.rinh[0] ? 'rinh' : 'dung', {}]];
  if (!h.lich) {
    if (h.rinh && h.rinh[1] > h.rinh[0]) { lich.push([h.rinh[0], 'di', { toc: 0.42 }]); lich.push([h.rinh[1], 'rinh', {}]); }
    if (h.gam != null) { lich.push([h.gam, 'cau', { lap: false, toc: 0.75, tron: 0.15 }]); lich.push([h.gam + 1.3, 'rinh', { tron: 0.3 }]); }
    if (h.vo) { const d = h.vo[1] - h.vo[0]; lich.push([h.vo[0] - 0.12, 'vo', { lap: false, toc: 1.1 / Math.max(0.3, d + 0.2), tron: 0.1 }]); lich.push([h.vo[1] + 0.15, h.vuot != null ? 'cau' : 'dung', { lap: false, tron: 0.15 }]); }
    if (h.vuot != null) lich.push([h.vuot, 'cau', { lap: false, toc: 1.2, tron: 0.1 }]);
    if (h.chay) { lich.push([h.chay[0][0], 'chay', { toc: 1.1 }]); lich.push([h.chay[h.chay.length - 1][0], 'rinh', { tron: 0.3 }]); }
    lich.sort((a, b) => a[0] - b[0]);
  }
  thu.phat(lich); thu.nhin = h.nhin || null;
  const P0 = V3(h.vi || [0, 0, 0]);
  chay(k, thu, (t) => {
    let P = P0.clone(), hd = deg(h.huong ?? 0);
    if (h.rinh && t >= h.rinh[0]) { const u = clamp((t - h.rinh[0]) / Math.max(0.01, h.rinh[1] - h.rinh[0])); P.addScaledVector(fw, u * (h.buoc ?? 1.2)); }
    if (h.vo && t >= h.vo[0]) { const u = clamp((t - h.vo[0]) / (h.vo[1] - h.vo[0])); const A = V3(h.vo[2]), B = V3(h.vo[3]); P = A.clone().lerp(B, eio(u)); P.y += 0.55 * Math.sin(Math.PI * u); hd = Math.atan2(B.x - A.x, B.z - A.z);
      // đáp đất: bụi tung vòng quanh chân
      const dl = t - h.vo[1]; if (dl >= 0 && dl < 0.7) for (let i = 0; i < 26; i++) { const a = hash(i, 3) * 6.283, r = 0.4 + dl * 2.6 * (0.6 + hash(i, 4)); k.DUST.emit(B.clone().add(V(Math.cos(a) * r, 0.08 + hash(i, 5) * 0.4 * (1 - dl), Math.sin(a) * r)), 0.5 + dl, [0.78, 0.72, 0.62], 0.5 * (1 - dl / 0.7)); } }
    if (h.chay) { let a = h.chay[0], b = h.chay[h.chay.length - 1]; for (let i = 0; i < h.chay.length - 1; i++) if (t >= h.chay[i][0] && t <= h.chay[i + 1][0]) { a = h.chay[i]; b = h.chay[i + 1]; } const u = clamp((t - a[0]) / Math.max(0.01, b[0] - a[0])); P = V(lerp(a[1], b[1], u), 0, lerp(a[2], b[2], u)); if (b !== a) hd = Math.atan2(b[1] - a[1], b[2] - a[2]); }
    thu.vi.copy(P); thu.huong = hd;
    // gầm: sóng khí trắng toả vòng + hơi thở phụt từ mõm
    if (h.gam != null && t >= h.gam && t < h.gam + 1.4 && thu.dau) { const dg = t - h.gam; const m = thu.dau.getWorldPosition(V()).addScaledVector(V(Math.sin(hd), 0, Math.cos(hd)), 0.35);
      for (let r = 0; r < 2; r++) { const R = (dg - r * 0.35) * 5; if (R <= 0) continue; for (let i = 0; i < 48; i++) { const a = i / 48 * 6.283; k.FX.emit(m.clone().add(V(Math.cos(a) * R, Math.sin(a) * R * 0.6, Math.sin(a) * R * 0.3)), 0.25, [0.92, 0.96, 1], 0.35 * Math.max(0, 1 - R / 6)); } }
      for (let i = 0; i < 16; i++) { const ph = (dg * 2 + hash(i, 8)) % 1; k.DUST.emit(m.clone().add(V(Math.sin(hd) * ph * 1.2 + (hash(i, 9) - 0.5) * 0.3 * ph, (hash(i, 10) - 0.4) * 0.3 * ph, Math.cos(hd) * ph * 1.2)), 0.2 + ph * 0.5, [0.95, 0.97, 1], 0.4 * (1 - ph)); } }
    // rãi nhỏ giọt khi rình
    if (h.dai && thu.dau) { const m = thu.dau.getWorldPosition(V()).addScaledVector(V(Math.sin(hd), 0, Math.cos(hd)), 0.3); for (let i = 0; i < 3; i++) { const ph = (t * 0.8 + hash(i, 2)) % 1; k.FX.emit(m.clone().add(V(0, -0.15 - ph * 0.5, 0)), 0.025, [0.9, 0.92, 1], 0.6 * (1 - ph)); } }
  });
  thu.khi = h.khi ?? true; return thu;
}

// ---------- ngựa kéo xe ----------
export async function nguaXe(k, xe, h) {
  const thu = await ThuVat.nap(k, 'ngua', { cha: xe, vi: [0, 0, 2.55], huong: 0, dai: h.dai_ngua || 2.2, yen: false, hat: (h.ten || 'xe').length * 5 + (h.ten || '').charCodeAt((h.ten || 'x').length - 1), long: h.long });
  if (xe.userData.ng) xe.userData.ng.visible = false; // bỏ ngựa khối cũ
  const hi = h.hi, ph = hash((h.ten || 'xe').length, 7) * 3;
  thu.tuDong = t => { const sp = xe.userData.sp || 0;
    if (hi && t >= hi[0] && t < hi[1]) return { clip: 'giat', toc: 0.9, lap: false, tron: 0.15 };
    if (sp > 3.2) return { clip: 'chay', toc: clamp(sp / 6, 0.7, 1.4), lap: true, tron: 0.3 };
    if (sp > 0.05) return { clip: 'di', toc: clamp(sp / 1.5, 0.45, 1.6), lap: true, tron: 0.3 };
    return { clip: ((t + ph) % 9) < 6 ? 'dung' : 'dung2', toc: 1, lap: true, tron: 0.5 }; };
  chay(k, thu, (t) => {
    // phì hơi: khi đứng, mỗi ~3 s phụt hơi ở mũi (đêm/ sáng sớm rõ hơn)
    const sp = xe.userData.sp || 0; if (sp < 0.05 && thu.dau) { const c = (t + ph) % 3.2; if (c < 0.6) { xe.updateMatrixWorld(true); const m = thu.dau.getWorldPosition(V()); const f = V(0, 0, 1).applyQuaternion(xe.getWorldQuaternion(new THREE.Quaternion()));
      for (let i = 0; i < 8; i++) { const u = c / 0.6 * (0.6 + hash(i, 3) * 0.4); k.DUST.emit(m.clone().addScaledVector(f, 0.28 + u * 0.5).add(V((hash(i, 4) - 0.5) * 0.12 * u, -0.08 - u * 0.1, (hash(i, 5) - 0.5) * 0.12 * u)), 0.08 + u * 0.18, [0.95, 0.96, 1], 0.35 * (1 - u)); } } }
  });
  return thu;
}

// ---------- thú chung ----------
// h: {ten:'chim'|'ga'|'ngua'|'ho', vi, huong, lich:[[t,clip,{toc,lap}]], duong:[[t,x,y,z],...], xoay:[t0,t1,vòng/giây], an:[[t,bool]], dai, nhin}
export async function taoThu(k, h) {
  const thu = await ThuVat.nap(k, h.ten, { vi: h.vi || (h.duong ? h.duong[0].slice(1) : [0, 0, 0]), huong: h.huong ?? 0, dai: h.dai, long: h.long, yen: h.yen, chan_yen: h.chan_yen });
  if (h.lich) thu.phat(h.lich); thu.nhin = h.nhin || null; thu.khi = false;
  const D = h.duong; const xo = h.xoay;
  // N12: ngựa đi theo đường → chọn clip + nhịp theo tốc độ thật (hết trượt chân: trước lịch 'di' nhịp 1 cho mọi tốc độ). Tắt: "tu_dong": false
  if (h.ten === 'ngua' && D && D.length >= 2 && h.tu_dong !== false) { const tocAt = t => { for (let i = 0; i < D.length - 1; i++) if (t >= D[i][0] && t < D[i + 1][0]) return Math.hypot(D[i + 1][1] - D[i][1], D[i + 1][3] - D[i][3]) / Math.max(1e-3, D[i + 1][0] - D[i][0]); return 0; };
    thu.tuDong = t => { const sp = tocAt(t); if (sp > 3.2) return { clip: 'chay', toc: clamp(sp / 6, 0.7, 1.4), lap: true, tron: 0.3 }; if (sp > 0.05) return { clip: 'di', toc: clamp(sp / 1.5, 0.45, 1.6), lap: true, tron: 0.3 }; return { clip: ((t + 3) % 9) < 6 ? 'dung' : 'dung2', toc: 1, lap: true, tron: 0.5 }; }; }
  chay(k, thu, (t) => {
    if (D) { let a = D[0], b = D[D.length - 1]; for (let i = 0; i < D.length - 1; i++) if (t >= D[i][0] && t <= D[i + 1][0]) { a = D[i]; b = D[i + 1]; }
      const u = t <= D[0][0] ? 0 : t >= D[D.length - 1][0] ? 1 : clamp((t - a[0]) / Math.max(1e-3, b[0] - a[0])); if (t <= D[0][0]) b = a; if (t >= D[D.length - 1][0]) a = b;
      thu.vi.set(lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)); if (a !== b && h.huong == null) thu.huong = Math.atan2(b[1] - a[1], b[3] - a[3]); }
    thu.than.rotation.z = xo && t >= xo[0] ? Math.min(t, xo[1]) * 0 + (Math.min(t, xo[1]) - xo[0]) * xo[2] * 6.283 : 0;
    let hien = true; for (const [tt, v] of h.an || []) if (t >= tt) hien = !v; thu.g.visible = hien;
  });
  return thu;
}
