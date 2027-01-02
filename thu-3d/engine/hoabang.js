// HoaBang (phim-canh-danh 03/01/2027): HOÁ TƯỢNG BĂNG + VỠ VỤN — cực cảnh Vương Lâm (Tập 53–59: "người bị giết hoá tượng băng lam rồi đổ, không máu").
// Nhân vật: "bang": t (giây cảnh bắt đầu đóng băng; -1 = đã là tượng băng từ đầu shot), "bang_dai": 0.7 (thời gian băng lan từ chân lên đầu),
//           "bang_vo": t2 (vỡ vụn: người biến mất, mảnh băng văng + rơi nảy), "bang_mau": [r,g,b] (mặc định lam băng).
// Khi băng: toàn thân (da, tóc, áo) chuyển sang băng lam trong — sáng viền, bóng lạnh; tư thế + tóc áo đứng yên; lấp lánh tinh thể; hơi lạnh bốc.
// Tự nhận: nhân vật có "khong_chop": true và "mau" ngả lam (kiểu viết tay cũ của Tập 53) → bang: -1.
import { THREE, V, clamp, hash } from './core.js';

const LAM = [0.62, 0.82, 1.0];
export function tuNhanBang(S) {
  for (const d of Object.values(S.nv || {})) if (d.bang == null && d.khong_chop && Array.isArray(d.mau) && d.mau[2] > d.mau[0] + 0.25) d.bang = -1;
}
export const dangBang = (d, t) => d.bang != null && t >= d.bang;
export const thoiGianBang = (d, t) => (d.bang != null && t >= d.bang ? Math.max(0, d.bang) + 0.02 : t); // tư thế đứng yên từ lúc đóng băng

function luuGoc(nv) {
  if (nv._bangGoc) return nv._bangGoc; const L = [];
  nv.vrm.scene.traverse(m => { if (!m.isMesh) return; for (const x of [].concat(m.material)) { if (!x || x.isOutline || L.some(q => q.x === x)) continue;
    L.push({ x, c: x.color?.clone(), s: x.shadeColorFactor?.clone(), e: x.emissive?.clone(), r: x.parametricRimColorFactor?.clone(), rl: x.rimLightingMixFactor, rf: x.parametricRimFresnelPowerFactor }); } });
  return (nv._bangGoc = L);
}
function voBang(nv, M) { // lớp vỏ băng: bản sao lưới theo cùng khung xương, lam trong — ăn với mọi vật liệu (kể cả texture tối mà nhuộm màu không đổi được)
  if (nv._voBang) return nv._voBang; const L = []; const mat = new THREE.MeshBasicMaterial({ color: new THREE.Color(...M), transparent: true, opacity: 0, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const ds = []; nv.vrm.scene.traverse(m => { if (m.isSkinnedMesh && !m.userData.voBang) ds.push(m); });
  for (const m of ds) { const v = new THREE.SkinnedMesh(m.geometry, mat); v.bind(m.skeleton, m.bindMatrix); v.userData.voBang = 1; v.userData.khongTinh = 1; v.frustumCulled = false; v.renderOrder = 5; m.parent.add(v); v.position.copy(m.position); v.quaternion.copy(m.quaternion); v.scale.copy(m.scale); L.push(v); }
  return (nv._voBang = { L, mat });
}
const XUONG = ['head', 'neck', 'upperChest', 'chest', 'spine', 'hips', 'leftUpperArm', 'rightUpperArm', 'leftLowerArm', 'rightLowerArm', 'leftHand', 'rightHand', 'leftUpperLeg', 'rightUpperLeg', 'leftLowerLeg', 'rightLowerLeg', 'leftFoot', 'rightFoot'];

export function hoaBang(k, ctx, S) {
  const ds = Object.entries(S.nv || {}).filter(([, d]) => d.bang != null); if (!ds.length) return;
  const manh = {};
  k.capNhat.push((t, frame) => {
    for (const [id, d] of ds) { const nv = ctx.nv[id]; if (!nv) continue; const G = luuGoc(nv); const M = d.bang_mau || LAM;
      const u = d.bang < 0 ? 1 : clamp((t - d.bang) / (d.bang_dai ?? 0.7)); const kk = u * u * (3 - 2 * u);
      for (const g of G) { const x = g.x; // vật liệu: pha về băng lam trong (giữ chút sắc gốc), bóng lạnh, viền sáng
        if (g.c && x.color) x.color.setRGB(g.c.r + (M[0] - g.c.r) * kk, g.c.g + (M[1] - g.c.g) * kk, g.c.b + (M[2] - g.c.b) * kk); // màu MToon NHÂN với texture → áo đen vẫn đen: phần nâng do emissive dưới
        if (g.s && x.shadeColorFactor) x.shadeColorFactor.setRGB(g.s.r + (M[0] * 0.7 - g.s.r) * kk, g.s.g + (M[1] * 0.78 - g.s.g) * kk, g.s.b + (M[2] * 0.92 - g.s.b) * kk);
        if (g.e && x.emissive) x.emissive.setRGB(g.e.r + (M[0] * 0.24 - g.e.r) * kk, g.e.g + (M[1] * 0.3 - g.e.g) * kk, g.e.b + (M[2] * 0.38 - g.e.b) * kk); // phát sáng lam phẳng: nâng vùng tối (áo đen, tóc đen) thành băng
        if (g.r && x.parametricRimColorFactor) { x.parametricRimColorFactor.setRGB(g.r.r + (0.75 - g.r.r) * kk, g.r.g + (0.9 - g.r.g) * kk, g.r.b + (1 - g.r.b) * kk); if (g.rf != null) x.parametricRimFresnelPowerFactor = g.rf + (2.2 - g.rf) * kk; if (g.rl != null) x.rimLightingMixFactor = g.rl + (1 - g.rl) * kk; } }
      const VB = voBang(nv, M); VB.mat.opacity = 0.38 * kk; VB.mat.color.setRGB(M[0] * 0.85, M[1] * 0.95, M[2]);
      if (t < Math.max(0, d.bang)) continue;
      const vo = d.bang_vo != null && t >= d.bang_vo;
      if (!vo) { nv.vrm.scene.visible = true;
        const P = XUONG.map(b => nv.B(b)?.getWorldPosition(V())).filter(Boolean); if (!P.length) continue;
        const yMin = Math.min(...P.map(p => p.y)), yMax = Math.max(...P.map(p => p.y)) + 0.12;
        if (u < 1) { const yb = yMin + (yMax - yMin) * u; for (let j = 0; j < 26; j++) { const a = hash(j, frame % 97) * 6.283, r = 0.16 + 0.06 * hash(j, 3); const c = P[j % P.length]; k.FX.emit(V(c.x + Math.cos(a) * r, yb + (hash(j, 5) - 0.5) * 0.06, c.z + Math.sin(a) * r), 0.05, M, 0.8); } } // băng lan từ chân lên
        for (let j = 0; j < 14; j++) { const c = P[Math.floor(hash(j, 7) * P.length)]; const fl = hash(j, frame); if (fl < 0.6) continue; k.FX.emit(V(c.x + (hash(j, 11) - 0.5) * 0.22, Math.min(yMax, c.y + (hash(j, 12) - 0.5) * 0.2), c.z + (hash(j, 13) - 0.5) * 0.22), 0.03 + 0.05 * fl, [0.92, 0.97, 1], (fl - 0.6) * 2 * kk); } // lấp lánh tinh thể
        for (let j = 0; j < 8; j++) { const ph = ((t * 0.4 + hash(j, 21)) % 1); const c = P[Math.floor(hash(j, 22) * P.length)]; k.DUST.emit(V(c.x + (hash(j, 23) - 0.5) * 0.3, c.y + ph * 0.5, c.z + (hash(j, 24) - 0.5) * 0.3), 0.1 + 0.1 * ph, [0.82, 0.9, 0.98], 0.18 * (1 - ph) * kk); } // hơi lạnh bốc
        manh[id] = P; }
      else { nv.vrm.scene.visible = false; const P = manh[id]; if (!P) continue; const dt = t - d.bang_vo; if (dt > 2.2) continue; const y0 = ((d.hd || [])[0] || {}).cao || 0;
        for (let j = 0; j < 90; j++) { const c = P[j % P.length]; const a = hash(j, 31) * 6.283, sp = 0.6 + 2.2 * hash(j, 32), up = 0.5 + 2.0 * hash(j, 33);
          let x = c.x + Math.cos(a) * sp * dt, z = c.z + Math.sin(a) * sp * dt, y = c.y + up * dt - 4.9 * dt * dt; if (y < y0 + 0.03) y = y0 + 0.03 + Math.abs(Math.sin(dt * 9 + j)) * 0.04 * Math.max(0, 1 - dt); // rơi nảy trên nền
          const s = 0.04 + 0.08 * hash(j, 34); k.DUST.emit(V(x, y, z), s, j % 3 ? M : [0.9, 0.96, 1], Math.max(0, 1 - dt / 2.2)); if (j % 4 === 0) k.FX.emit(V(x, y, z), s * 0.6, [0.9, 0.97, 1], 0.6 * Math.max(0, 1 - dt / 1.2)); }
        if (dt < 0.15) k.FX.emit(P[0], 1.2, M, 0.5 * (1 - dt / 0.15)); } // loé lúc vỡ
    }
  });
}

// ---------- SÓNG BĂNG (song-bang): vòng sóng lam thẫm lan trên mặt đất, ai trong bán kính hoá băng đúng lúc sóng chạm tới ----------
// hu: {"loai": "song-bang", "tam": [x,y,z], "tu": t, "toc": 14 (m/s, thời gian cảnh), "r": 40 (bán kính tối đa), "mau": [r,g,b], "mua": [t0, t1] (mưa tinh thể rơi — "gió hoá tinh thể"), "khong_bang": ["vl"] (ai không bị đóng băng), "dang": false (không tự đổi dáng hoảng)}
// Người (nhân vật chính + người xem có trong shot) chưa có `bang` → tự gán bang = tu + khoảng cách/ toc. Tượng băng ở shot sau: ghi "bang": -1 (hoặc khong_chop + mau lam như cũ).
export function ganSongBang(S) {
  for (const h of S.hu || []) { if (h.loai !== 'song-bang') continue; const C = h.tam || h.vi || [0, 0, 0], toc = h.toc ?? 14, R = h.r ?? 40, tru = new Set(h.khong_bang || []);
    for (const [id, d] of Object.entries(S.nv || {})) { if (d.bang != null || tru.has(id) || d.nen) continue; const v = ((d.hd || [])[0] || {}).vi; if (!v) continue;
      const dist = Math.hypot(v[0] - C[0], (v.length > 2 ? v[2] : v[1]) - C[2]); if (dist > R) continue; d.bang = +((h.tu ?? 0) + dist / toc).toFixed(3);
      // mỗi người một dáng hoảng trước khi đóng băng (kịch bản T55: "đang lùi, quay lưng chạy, giơ tay che mặt") — chỉ người đang đứng thường, không có tư thế riêng; sóng tới trong 0,2 s đầu thì chưa kịp phản ứng
      const h0 = (d.hd || [])[0]; if (h.dang !== false && d.bang - (h.tu ?? 0) > 0.2 && d.hd?.length === 1 && h0.hd === 'dung' && !h0.p) { const z = v.length > 2 ? v[2] : v[1], k = Math.floor(hashId(id) * 3), t0 = Math.max(0, d.bang - 0.45);
        const veNo = Math.atan2(C[0] - v[0], C[2] - z) * 180 / Math.PI; const D = [
          { huong: veNo, p: { handR: [-0.06, 1.42, 0.24], handL: [0.1, 1.34, 0.2], fingR: 'chuong', fingL: 'chuong', spine: [-0.18, 0.1, 0], head: [-0.2, 0.3, 0] } },            // giơ tay che mặt
          { huong: veNo, p: { handR: [-0.22, 1.12, 0.32], handL: [0.22, 1.08, 0.3], fingR: 'chuong', fingL: 'chuong', spine: [-0.3, 0, 0.05], drop: 0.12, footR: [-0.12, 0.1, -0.28] } }, // lùi thủ
          { huong: veNo + 160, p: { handR: [-0.25, 1.0, -0.2], handL: [0.24, 1.05, 0.25], spine: [0.35, 0, 0], head: [0.1, -0.6, 0], footL: [0.1, 0.12, 0.32], footR: [-0.1, 0.06, -0.3] } }][k]; // quay lưng bỏ chạy, ngoái lại
        d.hd = [h0, { hd: 'tu-the', t0, vi: h0.vi, cao: h0.cao, huong: D.huong, p: D.p, tron: 0.35 }]; } } }
function hashId(s) { let x = 7; for (const c of String(s)) x = (x * 131 + c.charCodeAt(0) * 7919) % 100003; const y = Math.sin(x * 12.9898) * 43758.5453; return y - Math.floor(y); }
}
export function songBang(k, S) {
  for (const h of S.hu || []) { if (h.loai !== 'song-bang') continue; const C = V(...(h.tam || h.vi || [0, 0, 0])), toc = h.toc ?? 14, R = h.r ?? 40, M = h.mau || [0.35, 0.55, 1.0];
    k.capNhat.push((t, frame) => { const dt = t - (h.tu ?? 0); if (dt < 0) return; const r = Math.min(R, toc * dt), mo = r >= R ? Math.max(0, 1 - (dt - R / toc) / 0.8) : 1;
      if (mo > 0) { const n = Math.min(420, 60 + Math.round(r * 9)); for (let j = 0; j < n; j++) { const a = j / n * 6.283 + hash(j, 1) * 0.05, rr = r - hash(j, 2) * Math.min(2.5, 0.15 * r);
          const y = C.y + 0.05 + hash(j, 3) * (0.35 + 0.02 * r) * (1 - (r - rr) / 2.6); k.FX.emit(V(C.x + Math.cos(a) * rr, y, C.z + Math.sin(a) * rr), 0.16 + 0.12 * hash(j, 4), j % 4 ? M : [0.85, 0.93, 1], 0.9 * mo); } // mép sóng: dải sáng cuộn như thuỷ triều
        if (dt < 0.25) k.FX.emit(C, 2.5 * (1 - dt / 0.25), [0.8, 0.9, 1], 0.9); } // loé tâm nổ
      for (let j = 0; j < 160; j++) { const rr = Math.sqrt(hash(j, 11)) * r; if (rr < 0.3) continue; const a = hash(j, 12) * 6.283; const fl = hash(j, frame % 50 + 13); if (fl < 0.7) continue; k.FX.emit(V(C.x + Math.cos(a) * rr, C.y + 0.03, C.z + Math.sin(a) * rr), 0.05 + 0.06 * fl, [0.9, 0.96, 1], (fl - 0.7) * 3); } // mặt đất phủ băng lấp lánh sau sóng
      if (h.mua && t >= h.mua[0] && t <= h.mua[1]) for (let j = 0; j < 220; j++) { const ph = ((t * (0.25 + 0.15 * hash(j, 21)) + hash(j, 22)) % 1); const x = C.x + (hash(j, 23) - 0.5) * 2 * Math.min(R, 16), z = C.z + (hash(j, 24) - 0.5) * 2 * Math.min(R, 16);
        k.FX.emit(V(x + Math.sin(t * 2 + j) * 0.2, C.y + 9 * (1 - ph), z), 0.06 + 0.05 * hash(j, 25), j % 3 ? M : [0.9, 0.96, 1], 0.8 * Math.sin(Math.PI * ph)); } // gió hoá tinh thể lam rơi từ trời
    }); }
}
