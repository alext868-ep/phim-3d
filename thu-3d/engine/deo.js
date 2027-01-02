// Deo (phim-my-thuat 02/01/2027): HỆ ĐỒ ĐEO — điểm gắn chuẩn trên xương, đo bề mặt thân/ áo/ tóc thật của từng nhân vật (bắn tia từ ngoài vào) → đồ nằm sát mặt áo, không xuyên, theo tỉ lệ người.
//  - Đồ treo (hồ lô, túi, ngọc bội, lệnh bài, vỏ kiếm) lắc con lắc theo gia tốc người + luôn rủ theo trọng lực; ngồi → đồ hông xoay theo đùi.
//  - Shot: nv "deo": ["vo-kiem", "ho-lo", ["tui", "truoc-phai"], ["ngoc-boi", {"diem": "truoc-trai", "scale": 0.9}]] — hoặc cách cũ "cam": [[ten, "hips"|"upperChest"|"spine", {...}]] (tự chuyển sang hệ này nếu đồ có trong DO_DEO; giữ cách cũ: "cu": true).
//  - Rút/ tra: nv "rut": [[t, "vo-kiem", "R"]] (tay với tới đồ 0,35 s → đồ sang tay, t+... "tra": [[t, "vo-kiem", "R"]] ngược lại) — xem rutTra() bên dưới.
import { THREE, V, clamp, hash } from './core.js';

// điểm gắn: xương gốc + cách tìm bề mặt. goc = góc quanh trục đứng (0 = trước mặt, +90 = bên TRÁI nhân vật), cao = lệch cao so với xương (m, theo chiều cao 1,6 m)
export const DIEM = {
  'hong-trai': { xuong: 'hips', tam: 'eo', goc: 104 }, 'hong-phai': { xuong: 'hips', tam: 'eo', goc: -104 }, // hơi ra sau: không trùng chỗ bàn tay buông
  'truoc-trai': { xuong: 'hips', tam: 'eo', goc: 32 }, 'truoc-phai': { xuong: 'hips', tam: 'eo', goc: -32 }, 'truoc': { xuong: 'hips', tam: 'eo', goc: 0 },
  'sau': { xuong: 'hips', tam: 'eo', goc: 180 }, 'sau-trai': { xuong: 'hips', tam: 'eo', goc: 140 }, 'sau-phai': { xuong: 'hips', tam: 'eo', goc: -140 },
  'lung': { xuong: 'upperChest', tam: 'nguc', goc: 180 }, 'nguc': { xuong: 'upperChest', tam: 'nguc', goc: 0, cao: -0.03 }, 'nguc-trai': { xuong: 'upperChest', tam: 'nguc', goc: 28, cao: -0.02 }, 'nguc-phai': { xuong: 'upperChest', tam: 'nguc', goc: -28, cao: -0.02 },
  'co': { xuong: 'upperChest', tam: 'co', goc: 0 }, 'vai-trai': { xuong: 'leftShoulder', tam: 'vai', ben: 1 }, 'vai-phai': { xuong: 'rightShoulder', tam: 'vai', ben: -1 },
  'co-tay-trai': { xuong: 'leftHand', tam: 'co-tay', ben: 1 }, 'co-tay-phai': { xuong: 'rightHand', tam: 'co-tay', ben: -1 }, 'bui-toc': { xuong: 'head', tam: 'toc' },
};
// đồ: diem (ưu tiên theo thứ tự nếu chỗ đã có đồ), treo = điểm treo trên đồ (toạ độ đồ), kieu: 'treo' (rủ con lắc) | 'ap' (áp sát mặt, lắc rất nhẹ) | 'xien' (kiếm hông xiên), lech = [ngang, cao] thêm (m)
export const DO_DEO = {
  'vo-kiem': { diem: ['hong-trai', 'hong-phai', 'lung'], kieu: 'xien', treo: [0, 0.04, -0.24], day: 0.025 }, // kiếm đeo hông: miệng vỏ ra trước chếch lên, đuôi ra sau chúc xuống (đeo lưng: DEO lưng cũ)
  'ho-lo': { diem: ['hong-phai', 'hong-trai', 'sau-phai'], kieu: 'treo', treo: [0, 0.235, 0], day: 0.075, thap: 0.03 }, 'ho-lo-kho': { diem: ['hong-phai', 'hong-trai'], kieu: 'treo', treo: [0, 0.235, 0], day: 0.075, thap: 0.03 }, 'ho-lo-tia': { diem: ['hong-phai', 'hong-trai'], kieu: 'treo', treo: [0, 0.235, 0], day: 0.075, thap: 0.03 },
  'tui': { diem: ['truoc-phai', 'truoc-trai', 'hong-phai'], kieu: 'treo', treo: [0, 0.13, 0], day: 0.045, thap: 0.02 }, // túi trữ vật buộc thắt lưng
  'ngoc-boi': { diem: ['truoc-trai', 'truoc-phai', 'truoc'], kieu: 'treo', treo: [0, -0.008, 0.02], day: 0.02, thap: 0.0 }, 'lenh-bai': { diem: ['truoc-phai', 'truoc-trai', 'hong-trai'], kieu: 'treo', treo: [0, 0.11, 0], day: 0.01, thap: 0.03 },
  'the-bai': { diem: ['truoc-phai', 'truoc-trai'], kieu: 'treo', treo: [0, 0.042, 0], day: 0.008, thap: 0.02 }, 'dao-gam': { diem: ['sau-phai', 'hong-phai', 'hong-trai'], kieu: 'ap', treo: [0, 0.1, 0], day: 0.02 },
  'hat-chau-la': { diem: ['co'], kieu: 'ap', treo: [0, 0.08, 0], day: 0.05, thap: 0 }, 'hat-chau': { diem: ['co'], kieu: 'ap', treo: [0, 0.05, 0], day: 0.04, thap: 0 }, 'hat-chau-do': { diem: ['co'], kieu: 'ap', treo: [0, 0.05, 0], day: 0.04, thap: 0 }, 'hat-chau-so': { diem: ['co'], kieu: 'ap', treo: [0, 0.05, 0], day: 0.04, thap: 0 },
  'quan-tai-nho': { diem: ['lung'], kieu: 'ap', treo: [0, 0.05, -0.243], day: 0, dai: [0.3, -0.25], than_rong: 0.72 }, // quan tài đeo lưng bằng hai đai (T47: trước lơ lửng cạnh người) — mặt quan tài áp lưng, đỉnh cao hơn đầu
  'bua-vang': { diem: ['nguc-trai', 'nguc-phai'], kieu: 'ap', treo: [0, 0, 0], day: 0.004, quay: [Math.PI / 2, 0, 0] }, // bùa dán/ giắt vạt áo ngực
};

const _r = new THREE.Raycaster(), _m4 = new THREE.Matrix4();
function beMat(nv) { if (nv._beMat) return nv._beMat; const a = []; nv.vrm.scene.traverse(m => { if (m.isMesh && m.visible && !/outline/i.test(m.name) && !(m.material?.side === THREE.BackSide)) a.push(m); }); return (nv._beMat = a); }
// điểm bề mặt ngoài cùng (áo/ tóc) theo hướng d từ tâm C (thế giới): bắn tia từ C + d·1 m vào trong, lấy va chạm đầu tiên
function matNgoai(nv, C, d, xa = 1) { _r.set(C.clone().addScaledVector(d, xa), d.clone().negate()); _r.far = xa; const h = _r.intersectObjects(beMat(nv), false)[0]; return h ? h.point : C.clone().addScaledVector(d, 0.12); }

// dựng khung đặt (thế giới, lúc nạp — tư thế nghỉ): trả {P: điểm trên mặt áo, n: pháp tuyến ngoài, len: hướng lên, xuong}
function khungDiem(nv, ten) {
  const D = DIEM[ten]; if (!D) return null; const B = nv.B, root = nv.root; root.updateMatrixWorld(true); nv.vrm.scene.updateMatrixWorld(true);
  const wp = n => B(n).getWorldPosition(new THREE.Vector3()); const q = root.getWorldQuaternion(new THREE.Quaternion()); const W = v => v.clone().applyQuaternion(q);
  const up = W(V(0, 1, 0)), k = nv.root.scale.x * (nv.s || 1);
  let C, d;
  if (D.tam === 'eo') { C = wp('hips').lerp(wp('spine'), 0.75); const a = D.goc * Math.PI / 180; d = W(V(Math.sin(a), 0, Math.cos(a))); }
  else if (D.tam === 'nguc') { C = wp('upperChest').lerp(wp('chest'), 0.4).addScaledVector(up, (D.cao || 0) * k); const a = D.goc * Math.PI / 180; d = W(V(Math.sin(a), 0, Math.cos(a))); }
  else if (D.tam === 'co') { C = wp('upperChest').lerp(wp('neck'), 0.2); d = W(V(0, 0, 1)); } // mặt dây chuyền: đo mặt ÁO ngang ngực trên (đo ở cổ hở chữ V rồi hạ xuống thì chui vào trong áo)
  else if (D.tam === 'vai') { const A = wp(D.ben > 0 ? 'leftUpperArm' : 'rightUpperArm'), S0 = wp(D.ben > 0 ? 'leftShoulder' : 'rightShoulder'); C = A.lerp(S0, 0.35); d = up.clone(); }
  else if (D.tam === 'co-tay') { const H = wp(D.ben > 0 ? 'leftHand' : 'rightHand'), L = wp(D.ben > 0 ? 'leftLowerArm' : 'rightLowerArm'); C = L.lerp(H, 0.9); d = up.clone(); }
  else { C = wp('head'); d = W(V(0, 0.55, -0.85)).normalize(); }
  const P = matNgoai(nv, C, d); return { P, n: d, len: up, xuong: D.xuong, C };
}

// gắn đồ obj (đã dựng bằng doVat) theo hệ đeo. Trả true nếu đã gắn.
export function ganDeo(nv, ten, obj, o = {}) {
  const Dd = DO_DEO[ten]; if (!Dd) return false; nv._choDeo ||= {};
  const ds = o.diem ? [o.diem] : Dd.diem; let dm = ds.find(x => !nv._choDeo[x]) || ds[0]; if (dm === 'lung' && ten === 'vo-kiem') return false; // đeo lưng: để DEO cũ (camDo) lo
  const K = khungDiem(nv, dm); if (!K) return false; nv._choDeo[dm] = ten;
  const sc = o.scale ?? 1; obj.scale.setScalar(sc);
  const n = K.n.clone(), up = K.len.clone(); const ngang = up.clone().cross(n).normalize(); // ngang: tiếp tuyến mặt áo
  // khung đồ: trục y đồ = lên, z đồ = ra ngoài (pháp tuyến)… riêng kiếm hông: dọc thân người
  const grp = new THREE.Group(); grp.userData = { ten, dm, kieu: Dd.kieu, th: [0, 0], w: [0, 0] };
  const truoc = V(0, 0, 1).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion())); let R;
  if (Dd.kieu === 'xien') { const zDo = truoc.clone().multiplyScalar(-0.85).addScaledVector(up, -0.53).normalize(); // miệng vỏ (−z đồ) ra trước chếch lên ~32°, đuôi ra sau chúc xuống
    const xDo = n.clone().addScaledVector(zDo, -n.dot(zDo)).normalize(), yDo = zDo.clone().cross(xDo).normalize(); R = new THREE.Matrix4().makeBasis(xDo, yDo, zDo); }
  else { const zDo = n.clone(); zDo.addScaledVector(up, -zDo.dot(up)).normalize(); const yDo = up.clone(), xDo = yDo.clone().cross(zDo).normalize(); R = new THREE.Matrix4().makeBasis(xDo, yDo, zDo); }
  grp.quaternion.setFromRotationMatrix(R);
  // điểm treo của đồ nằm trên mặt áo, đẩy ra ngoài nửa bề dày + 6 mm; đồ treo hạ thấp thêm 'thap' (dây buộc)
  const treo = V(...(Dd.treo || [0, 0, 0])).multiplyScalar(sc); const lech = o.lech || [0, 0];
  const Ptreo = K.P.clone().addScaledVector(n, (Dd.day ?? 0.02) * sc * 0.5 + 0.006).addScaledVector(up, -(Dd.thap ?? 0) + (lech[1] || 0)).addScaledVector(ngang, lech[0] || 0);
  grp.position.copy(Ptreo); obj.position.copy(treo.clone().negate()); if (Dd.quay) obj.rotation.set(...Dd.quay); grp.add(obj);
  if (Dd.dai) { const bb = new THREE.Box3().setFromObject(obj); const sz = bb.getSize(V()), c = bb.getCenter(V()); const mD = new THREE.MeshToonMaterial({ color: 0x5a4030 }); // đai buộc quanh đồ mang lưng + quai vắt vai
    for (const y of Dd.dai) { const d = new THREE.Mesh(new THREE.BoxGeometry(sz.x + 0.02, 0.045, sz.z + 0.02), mD); d.position.set(c.x, c.y + y * sz.y * 0.5 * 2 / 1.86, c.z); obj.add(d); d.position.applyMatrix4(new THREE.Matrix4().copy(obj.matrix).invert()); }
    for (const sd of [1, -1]) { const q = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.5, 0.012), mD); q.position.set(sd * 0.11, 0.08, 0.02); q.rotation.x = -0.35; grp.add(q); } }
  nv.vrm.scene.add(grp); grp.updateMatrixWorld(true); const xb = nv.B(K.xuong); xb.attach(grp); // gắn xương, giữ đúng chỗ đã đo
  grp.userData.q0 = grp.quaternion.clone(); grp.userData.p0 = grp.position.clone(); grp.userData.xb = xb;
  (nv._deo ||= []).push(grp); nv.props[ten + K.xuong] = obj; obj.userData.deoGrp = grp; return true;
}

// mỗi khung (sau datTuThe + vrm.update): con lắc + rủ theo trọng lực + đồ hông theo đùi khi ngồi. dt theo giây phim.
const _qa = new THREE.Quaternion(), _qb = new THREE.Quaternion(), _v = new THREE.Vector3(), _w = new THREE.Vector3();
export function capNhatDeo(nv, dt) {
  for (const g of nv._deo || []) { const u = g.userData; if (!g.parent) continue; g.quaternion.copy(u.q0); g.position.copy(u.p0);
    // đồ hông theo đùi khi ngồi/ nhấc chân: xoay quanh trục ngang của người một phần góc gập đùi
    if (/hong|truoc|sau/.test(u.dm)) { const ben = /trai/.test(u.dm) ? 'left' : /phai/.test(u.dm) ? 'right' : null; const legs = ben ? [ben] : ['left', 'right'];
      let gap = 0; for (const s of legs) { const ul = nv.B(s + 'UpperLeg'); if (ul) gap += Math.max(0, -ul.rotation.x) / legs.length; } // gập đùi ra trước = x âm (chuẩn hoá VRM)
      if (gap > 0.9) { const a = (gap - 0.9) * (u.kieu === 'xien' ? 1.3 : 0.9); /* chỉ khi ngồi/ quỳ (đùi gập > 0,9 rad) — bước đi không làm kiếm vểnh */ g.rotateOnWorldAxis(_v.set(1, 0, 0).applyQuaternion(nv.root.getWorldQuaternion(_qa)), -a); } }
    if (u.kieu === 'treo' || u.kieu === 'xien') { // rủ theo trọng lực (đồ treo) + con lắc theo gia tốc
      g.updateMatrixWorld(true); const wp = g.getWorldPosition(_w.set(0, 0, 0)); const vt = u.vt || wp.clone(), v0 = u.v0 || V(); const vel = dt > 0 ? wp.clone().sub(vt).divideScalar(dt) : V(), acc = dt > 0 ? vel.clone().sub(v0).divideScalar(dt) : V(); u.vt = wp.clone(); u.v0 = vel;
      const kc = u.kieu === 'xien' ? 0.25 : 1; // kiếm hông lắc ít
      // lực đẩy ngang (ngược gia tốc) → góc lệch mục tiêu; lò xo tắt dần
      const inv = g.getWorldQuaternion(_qb).invert(); const aL = acc.clone().applyQuaternion(inv); const muc = [clamp(aL.z * 0.012, -0.5, 0.5) * kc, clamp(-aL.x * 0.012, -0.5, 0.5) * kc];
      for (let i = 0; i < 2; i++) { const k = 60, c = 9; const f = k * (muc[i] - u.th[i]) - c * u.w[i]; u.w[i] += f * Math.min(dt, 0.05); u.th[i] += u.w[i] * Math.min(dt, 0.05); u.th[i] = clamp(u.th[i], -0.6, 0.6); }
      if (u.kieu === 'treo') { // giữ trục đồ thẳng đứng theo trọng lực (người cúi/ nghiêng thì đồ vẫn rủ)
        const yW = V(0, 1, 0).applyQuaternion(g.getWorldQuaternion(_qa)); const muon = V(0, 1, 0); const qq = new THREE.Quaternion().setFromUnitVectors(yW, muon); const gq = g.getWorldQuaternion(new THREE.Quaternion()); const pq = g.parent.getWorldQuaternion(new THREE.Quaternion());
        g.quaternion.copy(pq.clone().invert().multiply(qq.multiply(gq)).slerp(g.quaternion, 0.25)); }
      g.rotateX(u.th[0]); g.rotateZ(u.th[1]); }
    // kiểm tra tự động (một lần mỗi đồ): chạm đất/ chìm vào ghế, tuột xa điểm gắn
    if (!u.daKiem) { g.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(g); const xb = u.xb.getWorldPosition(new THREE.Vector3()); const c = bb.getCenter(new THREE.Vector3());
      if (bb.min.y < nv.root.position.y + 0.03) { u.daKiem = 1; console.warn('KIEM đồ đeo: "' + u.ten + '" của ' + nv.id + ' chạm đất (điểm ' + u.dm + ') → đổi "diem" hoặc "lech"'); }
      else if (c.distanceTo(xb) > 0.7) { u.daKiem = 1; console.warn('KIEM đồ đeo: "' + u.ten + '" của ' + nv.id + ' xa điểm gắn ' + c.distanceTo(xb).toFixed(2) + ' m'); } }
  }
}
