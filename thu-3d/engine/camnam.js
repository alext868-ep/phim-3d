// CamNam (phim-my-thuat): hệ CẦM NẮM chuẩn — mỗi đạo cụ có điểm cầm + hướng cầm định nghĩa sẵn trong hệ bàn tay,
// ngón tay tự ôm theo kiểu cầm, tay thứ hai tự IK tới điểm cầm thứ hai (thư, hộp quà, sách hai tay).
// Hệ bàn tay (xương normalized VRM, tư thế T): ngón chỉ theo hướng 'ngon' (tay phải −X, tay trái +X), lòng bàn tay úp 'long' = −Y, ngón cái 'cai' = +Z.
// Shot không đổi: "cam": [["dua", "rightHand"]] là đủ; pos/rot cũ của shot bị bỏ qua khi đạo cụ có điểm cầm (muốn giữ cách cũ: {"cu": true}); chỉnh nhỏ: {"lech": [x,y,z], "xoay": độ}.
import { THREE, V } from './core.js';

// kieu: nam (nắm chặt quanh thân que) | kep (kẹp đầu ngón cái–trỏ–giữa: đũa, bút) | do (đỡ trên lòng bàn tay ngửa: bát, hộp) | sach (sách đặt lòng tay, ngón cái đè trên)
//       om (vật tròn nằm trong lòng bàn tay khum) | ngon (kẹp mép vật mỏng giữa ngón cái–trỏ: thư, bùa, thẻ) | xach (xách quai/ nút buộc, vật treo dưới tay)
// y / z: trục +Y / +Z của đạo cụ hướng về đâu trong hệ bàn tay ('ngon','cai','long' hoặc thêm dấu '-'); diem: điểm trên đạo cụ đặt vào điểm cầm của bàn tay; hai: điểm cho tay kia
export const GRIP = {
  dua: { kieu: 'kep', y: '-ngon', z: 'long', diem: [0, 0.15, 0] },
  but: { kieu: 'kep', y: 'ngon', z: 'long', diem: [0, 0.12, 0] },
  bat: { kieu: 'do', y: '-long', z: 'ngon', diem: [0, 0, 0] , thang: true },
  'bat-thuoc': { kieu: 'do', y: '-long', z: 'ngon', diem: [0, -0.055, 0] , thang: true },
  chen: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0, 0] , thang: true },
  tau: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.3, 0], mieng: true }, // tay gần mặt: đầu ngậm tự đặt vào miệng, thân tẩu đi qua nắm tay
  gay: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0, 0] , thang: true },
  bua: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.03, 0] },
  'dao-gam': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0, 0] },
  'kiem-tien': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.012, 0] },
  'binh-su': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.035, 0] , thang: true },
  'hoa-vang': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.04, 0] },
  quat: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0, 0] },
  'ho-lo': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.15, 0] }, 'ho-lo-kho': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.15, 0] }, 'ho-lo-tia': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.15, 0] },
  sach: { kieu: 'sach', y: '-long', z: 'ngon', diem: [0, -0.0125, 0], thang: true },
  'hai-sach': { kieu: 'sach', y: '-long', z: 'ngon', diem: [0, -0.0125, 0], hai: [0, -0.0125, 0.09], thang: true },
  'hop-ngoc': { kieu: 'do', y: '-long', z: 'ngon', diem: [0, -0.045, 0], hai: [0.1, -0.045, 0] , thang: true },
  qua: { kieu: 'do', y: '-long', z: 'ngon', diem: [0, -0.09, 0], hai: [0.12, -0.09, 0] , thang: true },
  'ao-xam': { kieu: 'do', y: '-long', z: 'ngon', diem: [0, -0.04, 0] , thang: true },
  'hat-chau': { kieu: 'om', diem: [0, 0, 0] }, 'hat-chau-do': { kieu: 'om', diem: [0, 0, 0] }, 'hat-chau-so': { kieu: 'om', diem: [0, 0, 0] }, 'hat-chau-la': { kieu: 'om', diem: [0, 0, 0] },
  'linh-thach': { kieu: 'om', diem: [0, 0.03, 0] }, 'bom-den': { kieu: 'om', diem: [0, 0.045, 0] }, khoai: { kieu: 'om', diem: [0, 0, 0] },
  thu: { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.07, 0], hai: [0.1, -0.07, 0] },
  'the-bai': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.035, 0] },
  'phu-do': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.06, 0] }, 'bua-vang': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.06, 0] },
  'tay-nai': { kieu: 'xach', y: '-ngon', z: 'cai', diem: [0, 0.15, 0] },
  tui: { kieu: 'xach', y: '-ngon', z: 'cai', diem: [0, 0.12, 0] },
  // bổ sung (các đạo cụ còn lại trong shot tập 1–43)
  'kiem-bac': { kieu: 'nam', y: 'cai', z: 'long', diem: [0, 0.0, 0] }, riu: { kieu: 'nam', y: 'cai', z: 'long', diem: [0, -0.05, 0] },
  'vo-kiem': { kieu: 'nam', y: 'long', z: 'cai', diem: [0, 0, 0.1] },
  thung: { kieu: 'xach', y: '-ngon', z: 'cai', diem: [0, 0.4, 0] }, 'bao-tai': { kieu: 'xach', y: '-ngon', z: 'cai', diem: [0, 0.12, 0] },
  'lenh-bai': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.04, 0] }, 'the-go': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.035, 0] }, 'ngoc-phu': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.03, 0] }, 'ngoc-gian': { kieu: 'ngon', y: 'ngon', z: 'long', diem: [0, -0.04, 0] },
  'boc-phu': { kieu: 'do', y: '-long', z: 'ngon', diem: [0, 0, 0], thang: true }, 'ao-khau': { kieu: 'do', y: '-long', z: 'ngon', diem: [0, 0, 0] },
  'tinh-thiet': { kieu: 'om', diem: [0, 0, 0] }, 'hon-da': { kieu: 'om', diem: [0, 0, 0] }, 'dan-xanh': { kieu: 'om', diem: [0, 0, 0] }, 'nhan-sam': { kieu: 'kep', y: 'cai', z: 'long', diem: [0, 0, 0] },
};
for (let n = 0; n <= 12; n++) GRIP['hat-chau-' + n] = GRIP['hat-chau'];

// tư thế ngón cho từng kiểu cầm: [trỏ, giữa, áp út, út] độ cong (rad) + ngón cái [xoay vào lòng, gập]
export const NGON = {
  nam: { f: [1.2, 1.3, 1.36, 1.42], cai: [0.9, 0.5] },
  kep: { f: [0.5, 0.62, 1.05, 1.2], cai: [0.55, 0.25] },
  do: { f: [0.18, 0.18, 0.22, 0.28], cai: [0.15, 0.05] },
  sach: { f: [0.12, 0.12, 0.16, 0.2], cai: [0.05, -0.15] },
  om: { f: [0.72, 0.78, 0.84, 0.9], cai: [0.6, 0.35] },
  ngon: { f: [0.42, 0.55, 0.95, 1.05], cai: [0.5, 0.25] },
  xach: { f: [1.25, 1.35, 1.4, 1.45], cai: [0.85, 0.45] },
};

function heTay(nv, tay) { // các trục + điểm cầm trong hệ xương bàn tay
  const sd = tay.startsWith('left') ? 'left' : 'right';
  const mp = nv.B(sd + 'MiddleProximal'); const vGiua = mp ? mp.position.clone() : V(sd === 'left' ? 0.08 : -0.08, 0, 0);
  const L = vGiua.length() || 0.08; const ngon = vGiua.clone().normalize(); const long = V(0, -1, 0), cai = V(0, 0, 1);
  const C = vGiua.clone().multiplyScalar(0.45); const k = L / 0.08; // cỡ bàn tay so với mẫu
  const P = {
    nam: C.clone().addScaledVector(ngon, 0.012 * k).addScaledVector(long, 0.028 * k),
    kep: C.clone().addScaledVector(ngon, 0.07 * k).addScaledVector(cai, 0.028 * k).addScaledVector(long, 0.012 * k),
    do: C.clone().addScaledVector(long, 0.012 * k),
    sach: C.clone().addScaledVector(ngon, 0.035 * k).addScaledVector(long, 0.012 * k),
    om: C.clone().addScaledVector(long, 0.034 * k),
    ngon: C.clone().addScaledVector(ngon, 0.078 * k).addScaledVector(cai, 0.02 * k).addScaledVector(long, 0.01 * k),
  }; P.xach = P.nam;
  return { sd, ngon, long, cai, P, k };
}
const truc = (h, s) => { const neg = s[0] === '-'; const v = h[neg ? s.slice(1) : s].clone(); return neg ? v.negate() : v; };

// đặt đạo cụ vào bàn tay theo điểm cầm; trả về true nếu có định nghĩa
export function ganCam(nv, ten, tay, obj, o = {}) {
  const g = GRIP[ten]; if (!g || o.cu || !/Hand$/.test(tay)) return false;
  const h = heTay(nv, tay); const b = nv.B(tay); if (!b) return false;
  const q = new THREE.Quaternion();
  if (g.y) { const Y = truc(h, g.y); const Z0 = g.z ? truc(h, g.z) : V(0, 0, 1); const Z = Z0.clone().addScaledVector(Y, -Z0.dot(Y)).normalize(); const X = Y.clone().cross(Z);
    q.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); }
  if (o.xoay) q.multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), o.xoay * Math.PI / 180));
  const P = h.P[g.kieu].clone(); if (o.lech) P.add(V(...o.lech));
  const sc = o.scale || 1; obj.quaternion.copy(q); obj.position.copy(P).sub(V(...g.diem).multiplyScalar(sc).applyQuaternion(q));
  b.add(obj); nv.props[ten + tay] = obj;
  const bb = new THREE.Box3().setFromObject(obj, true); const inv = obj.matrixWorld.clone().invert(); bb.applyMatrix4(inv); // hộp bao trong hệ đạo cụ (trước khi gắn vào tay: obj chưa có cha → bb đã là toạ độ riêng)
  (nv.camTay ||= {})[h.sd] = { obj, ten, kieu: g.kieu, g, P, diem: V(...g.diem).multiplyScalar(sc), vanh: V(0, bb.max.y * sc, 0), q0: q.clone(), long: h.long.clone() };
  if (g.hai && o.hai !== false) (nv.tay2 ||= {})[h.sd === 'left' ? 'right' : 'left'] = { obj, diem: V(...g.hai).multiplyScalar(sc) };
  return true;
}
// ngón tay theo kiểu cầm (gọi trong datTuThe thay cho tư thế ngón của tay nếu tay đang cầm đồ đang hiện)
export function ngonCam(nv, sd) { const c = nv.camTay?.[sd]; if (!c || !c.obj.visible) return null; let p = c.obj.parent; while (p && p.visible !== false) { if (p === nv.root || !p.parent) break; p = p.parent; } return NGON[c.kieu]; }

// mỗi khung (sau datTuThe): đồ "thang" (bát, chén, hộp, bình, gậy) giữ thẳng đứng theo thế giới — miệng bát luôn ngửa, gậy thẳng — vị trí vẫn bám điểm cầm
const _qP = new THREE.Quaternion(), _qY = new THREE.Quaternion(), _Y = V(0, 1, 0);
export function capNhatCam(nv) {
  for (const c of Object.values(nv.camTay || {})) { if (!c.obj.visible || !c.obj.parent) continue;
    if (c.g.mieng) { // tẩu/ sáo: tay đưa gần miệng → đầu ngậm (y = 0) vào miệng, thân đi qua điểm cầm
      c.obj.parent.updateMatrixWorld(true); const G = c.obj.parent.localToWorld(c.P.clone()); const h = nv.root.rotation.y; const M = nv.diem('dau').add(V(Math.sin(h) * 0.085 * nv.root.scale.x, -0.075 * nv.root.scale.x, Math.cos(h) * 0.085 * nv.root.scale.x));
      if (G.distanceTo(M) < 0.4 * nv.root.scale.x) { const dir = G.clone().sub(M).normalize(); c.obj.parent.getWorldQuaternion(_qP); const qW = new THREE.Quaternion().setFromUnitVectors(_Y, dir);
        c.obj.quaternion.copy(_qP.clone().invert().multiply(qW)); c.obj.position.copy(c.obj.parent.worldToLocal(M.clone())); c.obj.updateMatrixWorld(true); continue; }
      c.obj.quaternion.copy(c.q0); c.obj.position.copy(c.P).sub(c.diem.clone().applyQuaternion(c.q0)); continue; }
    if (!c.g.thang) continue;
    c.obj.parent.updateMatrixWorld(true); c.obj.parent.getWorldQuaternion(_qP);
    const up = c.long.clone().applyQuaternion(_qP); // pháp tuyến lòng bàn tay trong thế giới
    if (c.kieu === 'sach' && up.y < 0.2) { c.obj.quaternion.copy(c.q0); c.obj.position.copy(c.P).sub(c.diem.clone().applyQuaternion(c.q0)); continue; } // sách: tay buông/ úp → kẹp dọc theo bàn tay như cặp sách
    _qY.setFromAxisAngle(_Y, nv.root.rotation.y + (c.g.yaw || 0)); if (nv._nghieng && nv._nghieng[0] === c.ten && nv._nghieng[1]) { const h = nv.root.rotation.y; _qY.premultiply(new THREE.Quaternion().setFromAxisAngle(V(Math.cos(h), 0, -Math.sin(h)), nv._nghieng[1])); } // hành động 'rot-tra' (hanhdong.js): đồ thẳng đứng được nghiêng đổ về trước
    const loc = _qP.clone().invert().multiply(_qY);
    const diem = (c.kieu === 'do' && up.y < -0.2) ? c.vanh : c.diem; // lòng tay úp: cầm miệng/ vành, đồ treo dưới tay; lòng tay ngửa: đáy đặt lên lòng tay
    c.obj.quaternion.copy(loc); c.obj.position.copy(c.P).sub(diem.clone().applyQuaternion(loc)); c.obj.updateMatrixWorld(true); }
}
// trọng lượng (kg-tương đối) đồ cầm tay: tay chùng, khuỷu thẳng, thân nghiêng đối trọng; ≥ 2,5 tay kia đỡ (hanhdong.js tuThe)
export const NANG = { thung: 3, 'xach-thung': 3, 'bao-tai': 2.6, 'tang-da': 4, 'quan-tai-nho': 3, 'ghe-bang': 2.2, 'binh-hoa': 1, 'cu-phu': 2.5, 'hop-sam': 0.6, 'hop-dan': 0.6, 'binh-su': 0.8, riu: 1.5, 'dan-xanh': 1.2, 'ho-lo': 0.8, 'hon-da': 2.5 };
