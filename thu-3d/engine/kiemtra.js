// Kiểm tra lớp/ vị trí tự động khi nạp shot (không cần chụp khung):
//  - tấm phẳng nằm sát mặt đất (đường, vệt loang, vạch kẻ) → polygonOffset để khỏi nhấp nháy z-fighting
//  - dò mặt đất dưới chân (tia chiếu xuống các khối rộng, thấp: nền, thềm, sàn) → bù nhân vật lơ lửng/ chìm đất
//  - hộp bao đồ vật (bàn, ghế, chum, xe…) → đẩy nhân vật đứng yên ra khỏi đồ vật, bỏ chỗ quần chúng lọt vào đồ
//  - mọi điều chỉnh in ra console 'KIEM …' (render.mjs in lại vào log của Mac) và lưu window._kiem
import { THREE, V } from './core.js';

export const DAT = new Set(['dung', 'di', 'tu-the', 'nhin-xa', 'tay-vai', 'om', 'vac-ghe', 'quy', 'ngoi-bet', 'kum-num', 'trao', 'xoa-dau', 'cuoi-lon', 'dang', 'gai-dau', 'bi-day', 'nga', 'nam', 'nam-ngat', 'toa-thien', 'mu-nuoc', 'ngoi-xom']);
const DUNG_YEN = new Set(['dung', 'tu-the', 'nhin-xa', 'tay-vai', 'om', 'trao', 'xoa-dau', 'cuoi-lon', 'gai-dau', 'kum-num', 'vac-ghe', 'quy']);

export function hdIdx(d, t) { const l = d.hd || []; let i = 0; for (let k = 0; k < l.length; k++) if ((l[k].t0 ?? 0) <= t) i = k; return i; }

export function lap(k) {
  k.scene.updateMatrixWorld(true);
  const nen = [], vat = []; const bb = new THREE.Box3(), sz = new THREE.Vector3();
  k.scene.traverse(m => {
    if (!m.isMesh || m.isSkinnedMesh || !m.geometry || (m.parent?.isMesh && m.parent.geometry === m.geometry)) return; // bỏ viền (outline)
    const mat = [].concat(m.material)[0]; if (!mat || mat.isShaderMaterial && mat.side === THREE.BackSide) return; // bầu trời
    bb.setFromObject(m); if (bb.isEmpty()) return; bb.getSize(sz);
    // tấm phẳng nằm ngang sát đất → đẩy lớp lên trước mặt đất, khỏi nhấp nháy
    if (sz.y < 0.04 && bb.max.y > 0.001 && bb.max.y < 0.08 && (sz.x > 0.3 || sz.z > 0.3)) {
      m.material = Array.isArray(m.material) ? m.material.map(x => x.clone()) : m.material.clone(); // vật liệu dùng chung → tách riêng rồi mới đẩy lớp
      for (const x of [].concat(m.material)) { x.polygonOffset = true; x.polygonOffsetFactor = -1 - Math.round(bb.max.y * 100); x.polygonOffsetUnits = -4; }
    }
    if (mat.transparent && mat.opacity < 0.9) return;
    if ((sz.x > 2.4 || sz.z > 2.4) && bb.max.y < 1.0 && bb.max.y > -3) nen.push(m);
    else if (Math.max(sz.x, sz.z) <= 2.4 && sz.y > 0.25 && bb.min.y < 0.35 && bb.max.y > 0.3 && (bb.max.y < 2.2 || Math.max(sz.x, sz.z) < 0.8) && Math.min(sz.x, sz.z) > 0.12) vat.push(bb.clone()); // bàn ghế, chum, thân cây, cột
  });
  const ray = new THREE.Raycaster(); ray.far = 6; const cache = new Map();
  const matDat = (x, z) => { const key = Math.round(x * 20) + ',' + Math.round(z * 20); if (cache.has(key)) return cache.get(key);
    ray.set(V(x, 1.5, z), V(0, -1, 0)); const h = ray.intersectObjects(nen, false).find(i => !i.face || i.face.normal.clone().transformDirection(i.object.matrixWorld).y > 0.5);
    const y = h ? h.point.y : null; cache.set(key, y); return y; };
  const trongVat = (x, z, r = 0.2) => vat.find(b => x > b.min.x - r && x < b.max.x + r && z > b.min.z - r && z < b.max.z + r);
  return { nen, vat, matDat, trongVat };
}

// bù vị trí cho từng nhân vật (tính một lần lúc nạp): dy theo mặt đất dưới chân, dx/dz đẩy khỏi đồ vật nếu đứng yên cả shot
export function bu(KT, defs, S) {
  const out = {}, log = [];
  for (const [id, d] of Object.entries(defs)) {
    if (d.theo || d.theo_nv) continue; const l = d.hd || []; const a = l[0]; if (!a) continue;
    const r = { dx: 0, dy: 0, dz: 0 };
    const v = a.vi && a.vi.length === 2 ? a.vi : null;
    if (v && DAT.has(a.hd) && a.cao == null && a.p?.cao == null) {
      const g = KT.matDat(v[0], v[1]); if (g != null && Math.abs(g) > 0.03 && Math.abs(g) < 0.7) { r.dy = g; log.push(`${id} ${g > 0 ? 'chìm' : 'lơ lửng'} ${Math.abs(g).toFixed(2)}m → bù`); }
    }
    if (v && l.every(x => DUNG_YEN.has(x.hd) && (!x.vi || (x.vi[0] === v[0] && x.vi[1] === v[1])))) {
      const b = KT.trongVat(v[0], v[1], 0.12);
      if (b) { const c = [[b.min.x - 0.2 - v[0], 0], [b.max.x + 0.2 - v[0], 0], [0, b.min.z - 0.2 - v[1]], [0, b.max.z + 0.2 - v[1]]].sort((p, q) => Math.hypot(...p) - Math.hypot(...q))[0];
        if (Math.hypot(...c) < 0.9) { r.dx = c[0]; r.dz = c[1]; log.push(`${id} lọt vào đồ vật → đẩy ra ${Math.hypot(...c).toFixed(2)}m`); } else log.push(`${id} lọt sâu vào đồ vật (cần sửa shot)`); }
    }
    if (r.dx || r.dy || r.dz) out[id] = r;
  }
  if (log.length) console.warn('KIEM ' + (S.ma || '') + ': ' + log.join('; '));
  window._kiem = log; return out;
}
// Luật 'cương thi' (phim-canh-danh 03/01/2027): cánh tay gần song song mặt đất + khuỷu duỗi thẳng liên tục > 1 s → KIEM. Cài đặt ở anquyet.js, shot.html gọi mỗi khung.
export { kiemCuongThi, nguyCo } from './anquyet.js';
