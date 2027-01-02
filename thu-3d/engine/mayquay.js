// MayQuay: danh sách mốc máy trong shot. Mỗi mốc là một cú máy (cắt cứng khi sang mốc mới).
// Kiểu cũ: {t, vi:[x,y,z] | {nv, bo, goc, xa, cao}, nhin:[x,y,z] | "nv:ma:bo", fov, den:{vi,nhin,fov} (máy đẩy/lia tới cuối mốc), lac (rung tay máy), nghieng}
// Kiểu ĐIỆN ẢNH (phim-my-thuat): {t, kieu, nv, doi, ong (mm), co, goc, xa, cao, khung, ben, den:{goc,xa,cao,ong,...}, em, tay, dof, tien_canh}
//   kieu: toan-canh | toan-than | trung | can | dac-ta | ots | hai-nguoi | goc-thap | goc-cao | theo-lung | quay-vong | duong (spline)
//   ong: tiêu cự 24–135 mm (thay fov). co: toan | trung | can | dac-ta (cỡ cảnh → tự tính khoảng cách theo ống kính)
//   khung: 'trai' | 'phai' | 'giua' | số -1..1 — đặt chủ thể theo 1/3 khung (mặc định: chừa khoảng nhìn phía trước mặt)
//   ben: phía trục 180° (1 | -1) — mọi cú ots/can của cùng một cặp nhân vật tự đứng cùng phía trục
//   em: 'sm' | 'lin' | 'vao' | 'ra' | 'mem' (nhịp đẩy máy); tay: rung tay máy tự nhiên (0.2–1); dof: {mo, nv} (mặc định theo cỡ cảnh)
//   tien_canh: {loai: la|cot|rem|da|co|canh, ben: 'trai'|'phai', xa: 0.9} — vật tiền cảnh che mép khung tạo chiều sâu (tối, nhoè)
import { THREE, V, V3, sm, clamp, lerp, hash, deg, toon } from './core.js';
import { diemNhin } from './hanhdong.js';

export const ongSangFov = mm => 2 * Math.atan(10.125 / mm) * 180 / Math.PI; // khổ 36 mm, khung 16:9
const EM = { sm: x => sm(x), lin: x => clamp(x), vao: x => { x = clamp(x); return x * x * x; }, ra: x => { x = clamp(x); return 1 - Math.pow(1 - x, 3); }, mem: x => { x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10); } };
const CO = { toan: [2.3, 'hong', 0.05], 'toan-than': [2.3, 'hong', 0.05], trung: [1.15, 'nguc', 0.12], can: [0.62, 'dau', 0.0], 'dac-ta': [0.32, 'dau', -0.02] }; // [cao khung (m), bộ phận nhìn, nâng điểm nhìn]
const MAC = { // mặc định theo kiểu
  'qua-vai-diem': { ong: 35, co: 'trung', dof: 0.2 },
  'toan-canh': { ong: 24, co: 'toan', goc: 35, xa: 14, cao: 4.5, khung: 'giua', y: -0.18 },
  'toan-than': { ong: 35, co: 'toan', goc: 30, cao: 0.2 },
  trung: { ong: 50, co: 'trung', goc: 30, cao: 0.0, dof: 0 },
  can: { ong: 85, co: 'can', goc: 28, cao: -0.03, dof: 0.35 },
  'dac-ta': { ong: 135, co: 'dac-ta', goc: 20, cao: 0.0, dof: 0.5 },
  ots: { ong: 60, co: 'trung', dof: 0.3 },
  'hai-nguoi': { ong: 35, co: 'toan', dof: 0 },
  'goc-thap': { ong: 28, co: 'trung', goc: 22, xa: 2.6, cao: null },
  'goc-cao': { ong: 35, co: 'trung', goc: 20, xa: 3.0, cao: 3.2 },
  'theo-lung': { ong: 35, co: 'trung', goc: 165, xa: 2.6, cao: 0.15, dof: 0 },
  'quay-vong': { ong: 35, co: 'toan', goc: 0, xa: 4.5, cao: 0.4, dof: 0 },
};
// XOAY VÒNG (phim-my-thuat 03/01/2027): máy đặt theo hướng người được tính lại MỖI KHUNG → người xoay (dù do lỗi diễn xuất) là cả cảnh quay tít theo (mau-dung T46 s30).
// Máy chỉ bám hướng người qua "hướng máy": lấy đúng hướng thật ở đầu mỗi mốc máy, sau đó đuổi theo đường ngắn nhất tối đa HMAY rad/s; nhảy thời gian/ đổi mốc → lấy lại hướng thật.
const HMAY = 0.6; let _T = 0, _moc = null;
const heading = nv => { const h = nv.root.rotation.y, s = nv._hMay;
  if (!s || s.moc !== _moc || _T < s.t || _T - s.t > 0.25) { nv._hMay = { h, t: _T, moc: _moc }; return h; }
  if (_T > s.t) { const d = Math.atan2(Math.sin(h - s.h), Math.cos(h - s.h)), b = HMAY * (_T - s.t); s.h += clamp(d, -b, b); s.t = _T; } return s.h; };
const truoc = h => V(Math.sin(h), 0, Math.cos(h));

// phía trục 180° của một cặp nhân vật: cố định theo thứ tự tên → cú ngược chiều vẫn cùng phía
function trucBen(ctx, a, b, ben = 1) {
  const [x, y] = [a, b].sort(); const A = ctx.nv[x]?.root.position, B = ctx.nv[y]?.root.position; if (!A || !B) return V(1, 0, 0);
  const d = B.clone().sub(A); d.y = 0; d.normalize(); return V(-d.z, 0, d.x).multiplyScalar(ben);
}
function kc(fov, cao) { return (cao / 2) / Math.tan(deg(fov) / 2); }

// tính {p, n, fov, xs, ys, dof} cho một mốc kiểu điện ảnh với bộ tham số q
function kieuShot(q, ctx) {
  const K = q.kieu, nv = ctx.nv[q.nv], doi = q.doi ? ctx.nv[q.doi] : null;
  const fov = q.fov || ongSangFov(q.ong || 35); const co = CO[q.co] || CO.trung;
  if (K === 'duong') return null;
  if (!nv && !q.tam) return { p: V(0, 1.6, 6), n: V(0, 1, 0), fov };
  const bo = q.bo || co[1]; const T = q.tam ? V3(q.tam) : nv.diem(bo).add(V(0, co[2], 0));
  let p, n = T.clone(), xs = null, ys = null;
  const benV = doi ? trucBen(ctx, q.nv, q.doi, q.ben ?? 1) : null;
  if (K === 'ots') { // qua vai doi, nhìn nv
    const D = nv.root.position.clone().sub(doi.root.position); D.y = 0; const L = D.length(); D.normalize();
    const vai = doi.diem('co'); const lui = q.xa ?? (0.55 + 0.25 * (q.ong || 60) / 60);
    p = vai.clone().addScaledVector(D, -lui).addScaledVector(benV, 0.42 + (q.rong ?? 0)).add(V(0, 0.1 + (q.cao || 0), 0));
    n = nv.diem(q.co === 'can' ? 'dau' : 'co').add(V(0, q.co === 'can' ? 0 : 0.08, 0));
    xs = q.khung ?? 'tu'; ys = 0.12;
  } else if (K === 'qua-vai-diem') { // qua vai nv nhìn về điểm q.diem (nguồn tiếng, quầng sáng, vật ở xa); nhìn giữa đầu người và nguồn → cả hai trong khung
    const N = V3(q.diem || [0, 2, -4]); const D = N.clone().sub(nv.root.position); D.y = 0; D.normalize(); const lat = V(-D.z, 0, D.x).multiplyScalar(q.ben ?? 1);
    const Hd = nv.diem('dau'); const Nn = N.clone(); const quay = truoc(heading(nv)).dot(D) < -0.2; /* người nghe quay lưng về nguồn: lùi máy để trọn đầu vai, không cắt cụt mặt ở mép dưới */ Nn.y = Math.min(N.y, Hd.y + (quay ? 0.15 : 0.7)); p = nv.diem('co').addScaledVector(D, -(q.xa ?? (quay ? 2.3 : 1.1))).addScaledVector(lat, quay ? 0.7 : 0.45).add(V(0, 0.3 + (q.cao || 0), 0)); n = Hd.clone().lerp(Nn, 0.4); xs = q.khung ?? 0; ys = -0.12;
  } else if (K === 'hai-nguoi') { // hai người theo chiều sâu: nv gần máy (mép khung), doi sâu phía sau
    const D = doi.root.position.clone().sub(nv.root.position); D.y = 0; const L = D.length(); D.normalize();
    p = nv.diem('co').addScaledVector(D, -(q.xa ?? 1.6)).addScaledVector(benV, 0.9 + (q.rong ?? 0)).add(V(0, q.cao ?? 0.05, 0));
    n = nv.diem('nguc').lerp(doi.diem('nguc'), 0.62); xs = q.khung ?? 0; ys = 0.05;
  } else if (K === 'quay-vong') {
    const C = q.tam ? V3(q.tam) : (doi ? nv.diem('nguc').lerp(doi.diem('nguc'), 0.5) : nv.diem('nguc'));
    const h = deg(q.goc || 0); p = C.clone().add(V(Math.sin(h) * q.xa, q.cao, Math.cos(h) * q.xa)); n = C; xs = q.khung ?? 0; ys = 0;
  } else if (K === 'theo-lung') {
    const h = heading(nv) + deg(q.goc); const d = q.xa; p = nv.diem('dau').add(V(Math.sin(h) * d, q.cao, Math.cos(h) * d));
    n = nv.diem('dau').addScaledVector(truoc(heading(nv)), 4).add(V(0, -0.1, 0)); xs = q.khung ?? -0.33; ys = 0;
  } else { // toan-canh, toan-than, trung, can, dac-ta, goc-thap, goc-cao
    // hướng máy: quanh mặt nhân vật (hoặc quanh đường nhìn tới doi), lệch goc về phía trục
    let h0 = heading(nv); if (doi) { const D = doi.root.position.clone().sub(nv.root.position); h0 = Math.atan2(D.x, D.z); }
    let g = deg(q.goc ?? 25); if (benV) { const phai = V(Math.cos(h0), 0, -Math.sin(h0)); if (phai.dot(benV) < 0) g = -g; }
    let h = h0 + g; const d = q.xa ?? kc(fov, co[0]) * (K === 'toan-than' ? 1.05 : 1);
    // người đang cưỡi ngựa: máy trung/ cận/ đặc tả chính diện bị đầu + cổ ngựa che nửa khung → xoay ra tối thiểu 62° so với hướng ngựa, nâng máy lên ngang mắt (tắt: "ne_ngua": false)
    let nangNgua = 0; if (q.ne_ngua !== false && ['trung', 'can', 'dac-ta'].includes(K) && (ctx.defs?.[q.nv]?.hd || []).some(a => a.hd === 'cuoi-ngua')) { const hn = heading(nv); let df = Math.atan2(Math.sin(h - hn), Math.cos(h - hn)); const M = deg(62); if (Math.abs(df) < M) { h = hn + (df >= 0 ? M : -M); } nangNgua = 0.12; }
    const caoMay = K === 'goc-thap' ? (0.32 - T.y + (nv ? nv.root.position.y : 0)) : (q.cao ?? 0);
    p = T.clone().add(V(Math.sin(h) * d, caoMay + nangNgua, Math.cos(h) * d));
    if (K === 'goc-thap') n = nv.diem('dau').add(V(0, -0.25, 0));
    if (K === 'goc-cao') n = nv.diem('nguc');
    if (K === 'toan-canh') { ys = q.y ?? -0.18; xs = q.khung ?? 0; }
    else { ys = K === 'goc-thap' ? 0.05 : (q.co === 'can' || q.co === 'dac-ta' ? 0.18 : 0.12); xs = q.khung ?? 'tu'; }
  }
  // khung 'tu': chừa khoảng nhìn — chủ thể lệch về phía ngược hướng mặt trên màn hình
  return { p, n, fov, xs, ys, nhinH: nv ? heading(nv) : 0, nv };
}
// tự đóng khung cho mốc máy viết tay: một chủ thể gần tâm, cận/ trung → đặt theo 1/3 chừa khoảng nhìn, mắt ở 1/3 trên, xoá phông nhẹ. Chỉ xoay máy (không đâm tường).
function khungTuDong(cam, c, ctx) {
  cam.updateMatrixWorld(true); const gan = [];
  for (const [id, d] of Object.entries(ctx.defs || {})) { if (d.nen) continue; const nv = ctx.nv[id]; if (!nv || !nv.vrm?.scene.visible) continue; const H = nv.diem('dau'); const q = H.clone().project(cam); if (q.z > 1 || Math.abs(q.x) > 0.95 || Math.abs(q.y) > 0.95) continue; gan.push({ id, nv, H, q, d: H.distanceTo(cam.position) }); }
  if (gan.length !== 1 && !(gan.length > 1 && gan.filter(g => Math.abs(g.q.x) < 0.45).length === 1)) return; // hai người trở lên trong khung: giữ nguyên bố cục người viết
  const g = gan.length === 1 ? gan[0] : gan.find(x => Math.abs(x.q.x) < 0.45); if (g.d > 4.2 || Math.abs(g.q.x) > 0.2) return; // toàn cảnh hoặc đã lệch sẵn: để nguyên
  const vt = Math.tan(deg(cam.fov) / 2), ht = vt * (cam.aspect || 16 / 9); const caoKhung = 2 * vt * g.d; // chiều cao khung tại chủ thể (m)
  const f = truoc(heading(g.nv)); const ph = V(1, 0, 0).applyQuaternion(cam.quaternion); const sgn = f.dot(ph);
  const xs = Math.abs(sgn) < 0.2 ? 0 : -Math.sign(sgn) * (caoKhung < 1.4 ? 0.3 : 0.22); const muc = caoKhung < 0.9 ? 0.2 : caoKhung < 1.6 ? 0.3 : 0.38; // mắt ở ~1/3 trên
  const dx = xs - g.q.x, dy = muc - g.q.y;
  if (Math.abs(dx) > 0.02) cam.rotateOnWorldAxis(V(0, 1, 0), Math.atan(dx * ht) * 0.9);
  if (Math.abs(dy) > 0.02) cam.rotateX(-Math.atan(dy * vt) * 0.9);
  if (!cam.userData.dof && caoKhung < 0.9) cam.userData.dof = { tieu: g.d, mo: 0.3 }; // 03/01 chủ dự án 'xoá phông quá đà': chỉ cận (khung < 0,9 m), nhẹ
  cam.userData.chuThe = cam.userData.chuThe || g.id;
}
function dauKhung(x) { return x === 'trai' ? -0.33 : x === 'phai' ? 0.33 : x === 'giua' ? 0 : x; }

function viTri(v, ctx) {
  if (Array.isArray(v)) return V3(v);
  if (v && v.nv) {
    const nv = ctx.nv[v.nv]; if (!nv) return V(0, 1.5, 5);
    const c = nv.diem(v.bo || 'dau'); const h = (v.huong_giu ?? heading(nv)) + deg(v.goc || 0); // huong_giu: người xoay mạnh giữa góc máy → máy giữ hướng (shot.html tự tính)
    return c.add(V(Math.sin(h) * (v.xa || 1.2), v.cao || 0, Math.cos(h) * (v.xa || 1.2)));
  }
  return V(0, 1.5, 5);
}
function nhinVao(n, ctx) { if (n && n.nv) { const nv = ctx.nv[n.nv]; const p = nv ? nv.diem(n.bo || 'dau') : V(); if (n.lech) p.add(V3(n.lech)); return p; } return diemNhin(n, ctx) || V(0, 1, 0); }
function catmull(pts, u) { // spline qua các điểm
  const P = pts.map(V3); if (P.length < 2) return P[0]; const n = P.length - 1; const x = clamp(u) * n; const i = Math.min(n - 1, Math.floor(x)); const t = x - i;
  const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(n, i + 2)];
  const t2 = t * t, t3 = t2 * t; return V(0, 0, 0).addScaledVector(p0, -0.5 * t3 + t2 - 0.5 * t).addScaledVector(p1, 1.5 * t3 - 2.5 * t2 + 1).addScaledVector(p2, -1.5 * t3 + 2 * t2 + 0.5 * t).addScaledVector(p3, 0.5 * t3 - 0.5 * t2);
}

export function datMay(cam, list, t, ctx, dai) {
  let i = 0; for (let k = 0; k < list.length; k++) if ((list[k].t ?? 0) <= t) i = k;
  let c = list[i]; const t0 = c.t ?? 0, t1 = list[i + 1]?.t ?? dai;
  _T = t; _moc = i + ":" + t0; // hướng máy (xem heading); theo chỉ số mốc, bản thử (M = S.may.slice()) không làm mất đà
  if (c.vi?.nv && c.vi.bo === 'nguc' && c.nhin?.bo === 'nguc' && (c.vi.xa ?? 9) < 1 && (c.fov ?? 40) <= 34 && !c.can_vat) c = { ...c, vi: { ...c.vi, xa: 1.2, goc: Math.abs(c.vi.goc || 0) < 12 ? 18 : c.vi.goc, cao: 0.16 }, nhin: { ...c.nhin, lech: [0, 0.13, 0] }, fov: 32 }; // cận ngực không đầu (ngọc bội nói): lùi để có cả mặt lẫn hạt châu; muốn cận vật thật thì ghi can_vat: true
  const x = (t - t0) / Math.max(t1 - t0, 1e-3);
  const u = c.tuyen ? clamp(x) : (EM[c.em] || EM.sm)(x);
  cam.up.set(0, 1, 0); cam.userData.dof = null; cam.userData.chuThe = null;
  if (c.kieu && c.kieu !== 'duong') {
    const M = MAC[c.kieu] || {}; const q0 = { ...M, ...c }; if (q0.cao === null) delete q0.cao;
    const q1 = c.den ? { ...q0, ...c.den } : q0;
    // hai người đứng/ ngồi sát nhau: ống dài cắt đầu → tự mở góc (chỉ khi người viết không ghi ong)
    if (c.ong == null && (c.kieu === 'ots' || c.kieu === 'hai-nguoi') && ctx.nv[c.nv] && ctx.nv[c.doi]) { const kc2 = ctx.nv[c.nv].root.position.distanceTo(ctx.nv[c.doi].root.position);
      const ngoi = ctx.nv[c.nv].diem('dau').y - ctx.nv[c.nv].root.position.y < 1.2; if (c.kieu === 'ots') q0.ong = kc2 < 1.0 || ngoi ? 40 : kc2 < 1.6 ? 50 : 60; else if (kc2 < 1.0) q0.ong = 28; }
    const q = { ...q0 }; for (const key of ['goc', 'xa', 'cao', 'ong', 'rong', 'y']) if (typeof q1[key] === 'number' && typeof q0[key] === 'number') q[key] = lerp(q0[key], q1[key], u);
    if (typeof q1.khung === 'number' && typeof q0.khung === 'number') q.khung = lerp(q0.khung, q1.khung, u);
    const r = kieuShot(q, ctx);
    cam.fov = r.fov; cam.position.copy(r.p); cam.lookAt(r.n); cam.updateMatrixWorld(true);
    let xs = r.xs; if (xs === 'tu' && r.nv) { // chừa khoảng nhìn
      const f = truoc(r.nhinH); const ph = V(1, 0, 0).applyQuaternion(cam.quaternion); const s = f.dot(ph); xs = Math.abs(s) < 0.15 ? 0 : -Math.sign(s) * 0.3;
      if (c.kieu === 'ots' && ctx.nv[c.doi]) { const dq = ctx.nv[c.doi].diem('co').project(cam); xs = dq.x > 0 ? -0.3 : 0.3; }
    }
    xs = dauKhung(xs ?? 0); const a = cam.aspect || 16 / 9;
    const vt = Math.tan(deg(cam.fov) / 2), ht = vt * a;
    if (xs) cam.rotateOnWorldAxis(V(0, 1, 0), Math.atan(xs * ht));
    if (r.ys) cam.rotateX(-Math.atan(r.ys * vt));
    const dm = c.dof ?? M.dof; if (dm && r.nv !== undefined) { const nvF = ctx.nv[(typeof dm === 'object' && dm.nv) || c.nv]; if (nvF) cam.userData.dof = { tieu: nvF.diem('dau').distanceTo(cam.position), mo: typeof dm === 'object' ? (dm.mo ?? 1) : dm }; }
    cam.userData.chuThe = c.nv;
  } else {
    let p, n = nhinVao(c.nhin, ctx), f = c.fov || (c.ong ? ongSangFov(c.ong) : 35);
    if (c.kieu === 'duong' || c.duong) p = catmull(c.duong, u); else p = viTri(c.vi, ctx);
    if (c.den) { if (!c.duong) p = p.lerp(viTri(c.den.vi ?? c.vi, ctx), u); n = n.lerp(nhinVao(c.den.nhin ?? c.nhin, ctx), u); f = lerp(f, c.den.fov ?? (c.den.ong ? ongSangFov(c.den.ong) : f), u); }
    if (c.lac) { const a = c.lac * 0.01; p.add(V(Math.sin(t * 1.3) * a, Math.sin(t * 1.7 + 1) * a, Math.sin(t * 1.1 + 2) * a)); }
    // cận mặt viết tay bằng ống rộng đặt sát mặt → méo phình (mũi, trán to): lùi máy + thu góc, giữ nguyên cỡ khung (như ống 50–85 mm từ xa)
    if (c.ong_tu_dong !== false && ctx.ongTuDong !== false && !c.den && !c.duong) { const D = p.clone().sub(n); const dd = D.length(); const fMuc = dd < 0.8 ? 16 : 20;
      if (dd < 1.35 && f > fMuc + 3) { const k2 = Math.tan(deg(f) / 2) / Math.tan(deg(fMuc) / 2); p = n.clone().addScaledVector(D.normalize(), dd * k2); f = fMuc; } }
    // máy thở (lượt 30): mốc đứng yên > 3,5 s → đẩy máy cực chậm về chủ thể (≤ 6% khoảng cách, nhịp mềm) — cận thoại dài không thành ảnh tĩnh
    if (!c.den && !c.duong && c.tho !== false && ctx.mayTho !== false && (t1 - t0) > 3.5) { const D = n.clone().sub(p); p = p.clone().addScaledVector(D, (c.tho ?? 0.06) * sm(x)); }
    cam.fov = f; cam.position.copy(p); cam.lookAt(n);
    if (c.dof) { const nvF = ctx.nv[c.dof.nv]; const tieu = nvF ? nvF.diem('dau').distanceTo(p) : (c.dof.tieu ?? n.distanceTo(p)); cam.userData.dof = { tieu, mo: c.dof.mo ?? 1 }; }
    if (c.khung !== 'giua' && c.khung !== false && ctx.khungTuDong !== false) khungTuDong(cam, c, ctx);
  }
  const tayM = c.tay ?? (!c.kieu && !c.den && !c.duong && (t1 - t0) > 3.5 && ctx.mayTho !== false ? 0.12 : 0); // tay máy rất nhẹ cho mốc tay đứng yên lâu
  if (tayM) { // rung tay máy: nhiều tần số, rất nhỏ (giống máy vác vai)
    const a = tayM; const s = (f, k) => Math.sin(t * f + k) * 0.6 + Math.sin(t * f * 2.3 + k * 1.7) * 0.3 + Math.sin(t * f * 5.1 + k * 0.3) * 0.1;
    cam.rotateY(s(0.9, 1) * 0.004 * a); cam.rotateX(s(1.1, 2) * 0.003 * a); cam.rotateZ(s(0.7, 3) * 0.002 * a);
  }
  if (c.nghieng) cam.rotateZ(deg(c.nghieng));
  cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); return i;
}

// ---------- tiền cảnh che mép khung ----------
// Dựng một lần cho mỗi mốc có tien_canh; vị trí chốt ở khung đầu của mốc (vật đứng yên trong cảnh, máy chuyển động thì thấy thị sai thật)
function vatTienCanh(loai, seed = 1) {
  const g = new THREE.Group(); const r = (k) => hash(seed, k);
  if (loai === 'la' || loai === 'canh') { // cành lá rủ
    const mLa = toon(0x1f3a22), mCanh = toon(0x2a1c14);
    const canh = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.025, 1.4, 5), mCanh); canh.rotation.z = 1.1; canh.position.set(0.3, 0.2, 0); g.add(canh);
    const la = new THREE.SphereGeometry(1, 5, 3); la.scale(0.09, 0.02, 0.05);
    for (let i = 0; i < 46; i++) { const m = new THREE.Mesh(la, mLa); const u = r(i); m.position.set(-0.3 + u * 1.1 + (r(i + 50) - 0.5) * 0.2, 0.55 - u * 0.5 + (r(i + 90) - 0.5) * 0.35, (r(i + 130) - 0.5) * 0.2); m.rotation.set(r(i + 170) * 3, r(i + 210) * 3, r(i + 250) * 3); g.add(m); }
  } else if (loai === 'cot') { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.12, 6, 10), toon(0x3a1c14)); g.add(m); }
  else if (loai === 'rem') { const c = document.createElement('canvas'); c.width = 64; c.height = 256; const x = c.getContext('2d'); for (let i = 0; i < 64; i++) { const v = 90 + 40 * Math.sin(i * 0.5); x.fillStyle = `rgb(${v},${v * 0.35 | 0},${v * 0.3 | 0})`; x.fillRect(i, 0, 1, 256); }
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 3, 12, 1), new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity: 0.92, side: THREE.DoubleSide }));
    const pp = m.geometry.attributes.position; for (let i = 0; i < pp.count; i++) pp.setZ(i, Math.sin(pp.getX(i) * 18) * 0.04); m.geometry.computeVertexNormals(); g.add(m); }
  else if (loai === 'da') { const geo = new THREE.IcosahedronGeometry(0.5, 1); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { const k = 0.8 + 0.35 * hash(i, seed); pp.setXYZ(i, pp.getX(i) * k * 1.4, pp.getY(i) * k * 0.8, pp.getZ(i) * k); } geo.computeVertexNormals(); g.add(new THREE.Mesh(geo, toon(0x3a3530))); }
  else if (loai === 'co') { const mC = toon(0x2c4a22); for (let i = 0; i < 60; i++) { const b = new THREE.Mesh(new THREE.ConeGeometry(0.012, 0.25 + r(i) * 0.3, 3), mC); b.position.set((r(i + 40) - 0.5) * 1.6, 0.12, (r(i + 80) - 0.5) * 0.3); b.rotation.set((r(i + 120) - 0.5) * 0.6, 0, (r(i + 160) - 0.5) * 0.6); g.add(b); } }
  g.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; } });
  return g;
}
export function tienCanh(k, list) {
  const muc = list.map((c, i) => { if (!c.tien_canh) return null; const tc = typeof c.tien_canh === 'string' ? { loai: c.tien_canh } : c.tien_canh; const g = vatTienCanh(tc.loai, i + 3); g.userData.tienCanh = true; g.traverse(o => o.userData.tienCanh = true); g.visible = false; k.scene.add(g); return { tc, g, chot: false }; });
  let truocDo = -1;
  return (iMoc, cam) => {
    muc.forEach((m, j) => { if (m) m.g.visible = j === iMoc; });
    const m = muc[iMoc]; if (!m) { truocDo = iMoc; return; }
    if (!m.chot) {
      const tc = m.tc; const ben = tc.ben === 'trai' ? -1 : tc.ben === 'phai' ? 1 : (hash(iMoc, 9) < 0.5 ? -1 : 1); const d = tc.xa ?? 0.9;
      const vt = Math.tan(deg(cam.fov) / 2), ht = vt * (cam.aspect || 16 / 9);
      const loc = tc.loai === 'co' ? V(ben * 0.2 * ht * d, -vt * d * 1.05, -d) : tc.loai === 'la' || tc.loai === 'canh' ? V(ben * 0.95 * ht * d, vt * d * 0.75, -d) : V(ben * (0.92 * ht * d + 0.05), 0, -d);
      cam.updateMatrixWorld(true); m.g.position.copy(cam.localToWorld(loc)); m.g.quaternion.copy(cam.quaternion);
      if (tc.loai === 'la' || tc.loai === 'canh') m.g.scale.set(ben, 1, 1).multiplyScalar(d * 0.9);
      if (tc.loai === 'co') m.g.scale.setScalar(d); m.chot = true;
    }
    truocDo = iMoc;
  };
}

// ---------- TỰ CHIA GÓC MÁY cho cảnh thoại (phim-my-thuat) ----------
// shot: "may": {"tu_dong": "doi-thoai", "nv": ["vl", "th"], "mo": "hai-nguoi" | "toan-canh" | "can", "ong": 60, "ben": 1, "tien_canh": "la"}
// → mở bằng cú thiết lập, mỗi câu thoại cắt sang OTS người nói (qua vai người nghe), câu dài cắt giữa sang cận phản ứng người nghe,
//   thỉnh thoảng đổi sang cận người nói; giữ trục 180° (cùng `ben`); cú cuối là phản ứng. Mốc nào cần tay thì viết danh sách như cũ.
export function phuMay(cfg, LINES, dai) {
  const [A, B] = cfg.nv || []; const ben = cfg.ben ?? 1; const ong = cfg.ong; const out = []; // ong bỏ trống → engine tự chọn theo khoảng cách hai người
  const moc = (t, m) => { if (out.length && t - out[out.length - 1].t < 1.1) { if (t - out[out.length - 1].t < 0.4) out.pop(); else return; } out.push({ t: +Math.max(0, t).toFixed(2), ben, ...m }); };
  const L = LINES.filter(l => l.nv === A || l.nv === B).sort((x, y) => x.at - y.at);
  const dau = L[0]?.nv || A, nghe0 = dau === A ? B : A;
  const mo = cfg.mo || 'hai-nguoi';
  if (mo === 'toan-canh') moc(0, { kieu: 'toan-canh', nv: dau, doi: nghe0, goc: 50, xa: 7, cao: 1.6, ong: 28, tien_canh: cfg.tien_canh });
  else if (mo === 'can') moc(0, { kieu: 'can', nv: dau, doi: nghe0 });
  else moc(0, { kieu: 'hai-nguoi', nv: nghe0, doi: dau, tien_canh: cfg.tien_canh });
  L.forEach((l, i) => {
    const noi = l.nv, nghe = noi === A ? B : A, D = l.dur || 2;
    const t0 = i === 0 && (out[0].t === 0) && l.at < 1.8 ? null : l.at - 0.12; // câu đầu nói ngay trong cú mở thì giữ
    if (t0 != null) moc(t0, i % 3 === 2 ? { kieu: 'can', nv: noi, doi: nghe, ong: 85 } : { kieu: 'ots', nv: noi, doi: nghe, ong });
    if (D > 3.2) moc(l.at + D * 0.6, { kieu: 'can', nv: nghe, doi: noi, ong: 85, den: { ong: 95 }, em: 'lin' }); // phản ứng người nghe giữa câu dài
  });
  const last = L[L.length - 1]; if (last) { const het = last.at + (last.dur || 2); if (dai - het > 1.0) moc(het + 0.1, { kieu: 'can', nv: last.nv === A ? B : A, doi: last.nv, ong: 85, den: { ong: 100 }, em: 'lin' }); }
  return out;
}

// ---------- CỨU KHUNG (phim-my-thuat): máy bị vật chắn → tiến qua vật; đầu chủ thể bị cắt → ngóc máy ----------
const _ray = new THREE.Raycaster(); let _vatCan = null;
export function cuuKhung(cam, k, ctx, id, o = {}) {
  const nv = ctx.nv[id]; if (!nv || !nv.vrm?.scene.visible) return null; const H = nv.diem('dau'); let sua = null;
  if (o.chan !== false) {
    if (!_vatCan) { _vatCan = []; k.scene.traverse(m => { if (!m.isMesh || m.isSkinnedMesh || m.userData.tienCanh || m.frustumCulled === false) return; const mt = [].concat(m.material)[0]; if (!mt || mt.side === THREE.BackSide || mt.transparent || mt.isShaderMaterial) return; let p = m.parent, vrm = false; while (p) { if (p.userData?.vrm || p.isVRM) { vrm = true; break; } p = p.parent; } if (!vrm && m.geometry?.boundingSphere !== undefined) _vatCan.push(m); }); }
    const D = cam.position.clone().sub(H); const L = D.length(); D.normalize(); _ray.set(H, D); _ray.far = L - 0.05; _ray.near = 0.35;
    const hit = _ray.intersectObjects(_vatCan, false).find(h => !NV_MESH.has(h.object) && h.object.visible); if (hit) { const d = Math.max(0.6, hit.distance - 0.25); cam.position.copy(H).addScaledVector(D, d); if (cam.userData.dof) cam.userData.dof.tieu = d; sua = 'chan'; }
  }
  if (o.dau !== false) { cam.updateMatrixWorld(true); const q = H.clone().add(V(0, 0.1, 0)).project(cam); const c = nv.diem('nguc').project(cam);
    if (q.z < 1 && q.y > 0.98 && Math.abs(c.x) < 1 && c.y < 1) { const vt = Math.tan(deg(cam.fov) / 2); cam.rotateX(Math.atan((q.y - 0.55) * vt)); sua = (sua ? sua + '+' : '') + 'dau'; } }
  cam.updateMatrixWorld(true); return sua;
}
export const NV_MESH = new Set();

// ---------- TỰ CHIA GÓC MÁY cho cảnh GIAO ĐẤU (phim-my-thuat) ----------
// shot: "may": {"tu_dong": "giao-dau", "nv": ["a", "b"], "nhip": 1.8, "ben": 1}
// → mở góc thấp uy người ra đòn trước, rồi luân phiên quay vòng/ OTS/ theo lưng/ cận với rung tay máy; trước mỗi va chạm (hk.va) 0,4 s cắt cận
//   người nhận đòn, đúng khoảnh khắc va chạm cắt sang toàn thân đổi góc (cắt theo hành động), sau va chạm là dư âm rộng chậm.
export function phuMayDanh(cfg, S, dai) {
  const [A, B] = cfg.nv || []; const ben = cfg.ben ?? 1; const nhip = cfg.nhip ?? 1.8; const out = [];
  const va = ((S.hk && S.hk.va) || []).map(x => x[0]).sort((a, b) => a - b);
  const moc = (t, m) => { t = +Math.max(0, t).toFixed(2); while (out.length && t - out[out.length - 1].t < 0.35) out.pop(); out.push({ t, ben, ...m }); };
  const mau = [
    (i) => ({ kieu: 'quay-vong', nv: A, doi: B, xa: 4.2, cao: 0.6, goc: 30 + i * 40, den: { goc: 75 + i * 40 }, em: 'lin', tay: 0.4 }),
    () => ({ kieu: 'ots', nv: B, doi: A, tay: 0.5 }),
    () => ({ kieu: 'theo-lung', nv: A, tay: 0.6 }),
    () => ({ kieu: 'can', nv: B, doi: A, ong: 70, tay: 0.5 }),
    () => ({ kieu: 'ots', nv: A, doi: B, tay: 0.5 }),
    () => ({ kieu: 'goc-thap', nv: B, ong: 26, tay: 0.5 }),
  ];
  moc(0, { kieu: 'goc-thap', nv: A, ong: 24, tay: 0.3 });
  let t = nhip, i = 0;
  while (t < dai - 0.6) {
    const v = va.find(x => x > t - nhip * 0.5 && x < t + nhip);
    if (v != null) { moc(v - 0.4, { kieu: 'can', nv: B, doi: A, ong: 60, tay: 1.0 }); moc(v, { kieu: 'toan-than', nv: B, goc: (i % 2 ? -1 : 1) * 60, ong: 30, tay: 1.6 });
      moc(v + 0.9, { kieu: 'toan-canh', nv: B, goc: 150, xa: 9, cao: 2.5, ong: 28, y: -0.1, den: { xa: 10 }, em: 'lin' }); t = v + 0.9 + nhip; va.splice(va.indexOf(v), 1); continue; }
    moc(t, mau[i % mau.length](i)); i++; t += nhip * (0.8 + 0.4 * ((i * 37) % 10) / 10);
  }
  return out;
}

// ---------- PHỦ THOẠI TỰ ĐỘNG (backlog B4, phim-my-thuat) ----------
// Mốc máy nào giữ một góc > gioi_han (8 s) trong khi có thoại → chèn góc phủ mỗi ~3,5 s: OTS/ cận người nói, phản ứng người nghe; người nói không có hình
// (giọng Tư Đồ Nam trong quầng đỏ, tiếng vọng) → qua vai người nghe nhìn vào nguồn (quang-do/ `nguon`), cận người nghe, cận nguồn, góc thấp người nghe.
// Tắt cả shot: "phu_thoai": false; một mốc: "phu": false; đổi ngưỡng/ nguồn: "phu_thoai": {"gioi_han": 10, "nguon": [x,y,z]}.
export function phuThoai(S, LINES, dai, defs) {
  const cfg = typeof S.phu_thoai === 'object' ? S.phu_thoai : {}; const GH = cfg.gioi_han ?? 8; const L0 = S.may || []; if (!Array.isArray(L0) || !L0.length) return L0;
  const chinh = Object.keys(defs || {}).filter(id => !defs[id].nen);
  const qd = (S.hu || []).find(h => h.loai === 'quang-do'); const nguon = cfg.nguon || (qd && (qd.ha_vi || qd.vi)) || null;
  // a có quay mặt về phía b lúc t? Cả nhóm cùng nhìn một hướng (đứng trên vách, hành lễ với hang) mà đặt máy từ phía b thì chỉ thấy LƯNG người đang nói (Mac: T32 s27/s34/s36) → bỏ doi, lấy góc trước mặt
  const the = (id, t) => { let r = null; for (const h of defs[id].hd || []) { if (r && (h.t0 ?? 0) > t) break; r = h; } return r; };
  const quayVe = (a, b, t) => { const A = the(a, t), B = the(b, t); const cho = H => { if (!H) return null; if (Array.isArray(H.duong)) { let r = H.duong[0]; for (const d of H.duong) if (d[0] <= t) r = d; return r && r.length > 2 ? [r[1], r[r.length - 1]] : null; } /* cưỡi ngựa: [t, x, z] */ return H.den && (H.t1 ?? 0) <= t ? H.den : H.vi || H.tu; }; const p = cho(A), q = cho(B);
    if (!Array.isArray(p) || !Array.isArray(q) || A.huong == null) return true; const dx = q[0] - p[0], dz = q[q.length - 1] - p[p.length - 1], L = Math.hypot(dx, dz); if (L < 0.05) return true; const g = A.huong * Math.PI / 180; return (Math.sin(g) * dx + Math.cos(g) * dz) / L > -0.3; };
  const out = [];
  L0.forEach((c, i) => { out.push(c); const t0 = c.t ?? 0, t1 = L0[i + 1]?.t ?? dai; if (t1 - t0 <= GH || c.phu === false) return;
    const nhip = []; for (const l of LINES) { if (!l.text) continue; const a = Math.max(l.at, t0 + 0.6), b = Math.min(l.at + (l.dur || 2), t1 - 0.8); for (let x = a; x < b - 1; x += 3.5) nhip.push({ t: x, l }); }
    if (!nhip.length) return; let lan = 0, tCuoi = t0;
    for (const { t: tc, l } of nhip) { if (tc - tCuoi < 2.2) continue; const noi = chinh.includes(l.nv) ? l.nv : null; const nghe = chinh.find(id => id !== noi) || null;
      let m = null;
      if (noi && nghe && !quayVe(noi, nghe, tc)) m = lan % 2 ? { kieu: 'can', nv: noi, ong: 80, goc: 32 } : { kieu: 'trung', nv: noi, ong: 50, goc: -38 };
      else if (noi && nghe) m = lan % 3 === 2 ? { kieu: 'can', nv: nghe, doi: noi, ong: 80 } : lan % 2 ? { kieu: 'can', nv: noi, doi: nghe, ong: 80 } : { kieu: 'ots', nv: noi, doi: nghe };
      else if (noi) m = lan % 2 ? { kieu: 'can', nv: noi, ong: 80, goc: 30 } : { kieu: 'trung', nv: noi, ong: 50, goc: -35 };
      else if (nghe && nguon) { const N = Array.isArray(nguon) ? nguon : [0, 2, -4]; const k3 = lan % 4;
        m = k3 === 0 ? { kieu: 'qua-vai-diem', nv: nghe, diem: N, ong: 32 } : k3 === 1 ? { kieu: 'can', nv: nghe, ong: 85, goc: 20 }
          : k3 === 2 ? { vi: [N[0] * 0.55, Math.max(1.2, N[1] * 0.7), N[2] * 0.55 + 2.2], nhin: N, fov: 46, khung: 'giua' } : { kieu: 'goc-thap', nv: nghe, ong: 28 }; }
      else if (nghe) m = lan % 2 ? { kieu: 'can', nv: nghe, ong: 85 } : { kieu: 'trung', nv: nghe, ong: 50, goc: -32 }; // trước là góc thấp: máy hay chui vào xe hàng/ tán cây → khung đen (tập 34 s31, s33)
      if (!m) continue; out.push({ ...m, chen: 1, t: +(tc - (tc === l.at ? 0.1 : 0)).toFixed(2), tay: 0.15 }); lan++; tCuoi = tc; }
  });
  out.sort((a, b) => (a.t ?? 0) - (b.t ?? 0)); const res = []; for (const m of out) { const tr = res[res.length - 1], g = tr ? (m.t ?? 0) - (tr.t ?? 0) : 9;
    // chỉ gộp khi dính góc máy TỰ CHÈN (giữ góc người viết); cú cắt nhanh viết tay (cảnh đánh 0,3–0,8 s) phải giữ nguyên — trước đây bị nuốt hết
    if (g < 0.9 && m.chen && !tr.chen) continue; if (g < 0.9 && (tr?.chen || g < 0.04)) { res[res.length - 1] = tr.chen && !m.chen ? m : { ...m }; continue; } res.push(m); } return res;
}
