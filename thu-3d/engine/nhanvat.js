import { ngonCam } from './camnam.js';
import { NGON, NGON_CU, apNgon } from './anquyet.js';
import { apDongTac } from './dongtac.js';
// NhanVat: nạp .vrm theo mã (thiếu thì dùng tạm Seed-san/Twist đổi màu), tư thế bằng IK, biểu cảm, nhép miệng, cầm đồ
import { THREE, V, clamp, lerp, hash } from './core.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { VRMLoaderPlugin, VRMUtils, VRMSpringBoneCollider, VRMSpringBoneColliderShapeCapsule, VRMSpringBoneColliderShapeSphere, VRMSpringBoneColliderShapePlane } from '@pixiv/three-vrm';

const loader = new GLTFLoader(); loader.register(p => new VRMLoaderPlugin(p));
// Vai dùng tạm khi chưa có .vrm của Mac: mẫu gốc + màu áo/tóc + cỡ người
export const TAM = {
  'vuong-lam-15t': { goc: 'seed', cloth: [0.48, 0.43, 0.37], hair: [0.2, 0.2, 0.24], scale: 1.0 },
  'cha': { goc: 'seed', cloth: [0.42, 0.3, 0.2], hair: [0.18, 0.17, 0.17], scale: 1.1, trim: [0.3, 0.22, 0.15] },
  'me': { goc: 'twist', cloth: [0.55, 0.68, 0.72], bottom: [0.3, 0.32, 0.35], hair: [0.12, 0.1, 0.1], scale: 1.0 },
  'chu-tu': { goc: 'seed', cloth: [0.16, 0.24, 0.34], hair: [0.12, 0.12, 0.14], scale: 1.1, trim: [0.35, 0.25, 0.15] },
  'bac-ca': { goc: 'seed', cloth: [0.36, 0.16, 0.34], hair: [0.35, 0.33, 0.32], scale: 1.08, trim: [0.8, 0.62, 0.2] },
  'vuong-trac': { goc: 'seed', cloth: [1.0, 0.98, 0.93], hair: [0.3, 0.2, 0.13], scale: 1.05, trim: [0.85, 0.65, 0.2] },
  'tien-nhan': { goc: 'seed', cloth: [0.95, 0.97, 1.0], hair: [0.1, 0.1, 0.12], scale: 1.12, trim: [0.6, 0.8, 1.0] },
  'tam-to': { goc: 'seed', cloth: [0.42, 0.36, 0.3], hair: [0.75, 0.74, 0.72], scale: 1.02, trim: [0.3, 0.25, 0.2] },
  'truong-su-huynh': { goc: 'seed', cloth: [0.95, 0.97, 1.0], hair: [0.1, 0.1, 0.12], scale: 1.12, trim: [0.6, 0.8, 1.0] },
  'vuong-hao': { goc: 'seed', cloth: [0.5, 0.42, 0.3], hair: [0.12, 0.1, 0.1], scale: 0.97, trim: [0.4, 0.3, 0.2] },
  'tam-su-huynh': { goc: 'seed', cloth: [0.08, 0.08, 0.1], hair: [0.08, 0.08, 0.1], scale: 1.12, trim: [0.7, 0.72, 0.78] },
  'thieu-nu-linh-can': { goc: 'twist', cloth: [0.9, 0.75, 0.8], bottom: [0.55, 0.42, 0.5], hair: [0.1, 0.08, 0.08], scale: 0.98 },
  'de-tu-hnp': { goc: 'seed', cloth: [0.92, 0.94, 0.98], hair: [0.1, 0.1, 0.12], scale: 1.1, trim: [0.4, 0.6, 0.85] },
  'thi-sinh-1': { goc: 'seed', cloth: [0.5, 0.44, 0.36], hair: [0.12, 0.12, 0.12], scale: 1.0 },
  'thi-sinh-2': { goc: 'seed', cloth: [0.36, 0.42, 0.5], hair: [0.15, 0.12, 0.1], scale: 1.03 },
  'thi-sinh-3': { goc: 'twist', cloth: [0.62, 0.55, 0.45], bottom: [0.35, 0.3, 0.25], hair: [0.1, 0.08, 0.08], scale: 0.97 },
  'thi-sinh-4': { goc: 'seed', cloth: [0.45, 0.52, 0.4], hair: [0.2, 0.17, 0.14], scale: 0.98 },
  'trung-nien-mat-vang': { goc: 'seed', cloth: [0.55, 0.55, 0.52], hair: [0.15, 0.14, 0.13], scale: 1.1, trim: [0.4, 0.4, 0.38] },
  'nu-de-tu': { goc: 'twist', cloth: [0.95, 0.96, 0.98], bottom: [0.85, 0.88, 0.95], hair: [0.08, 0.07, 0.07], scale: 1.04 },
  'thanh-nien-kiem-linh-cac': { goc: 'seed', cloth: [0.96, 0.96, 0.98], hair: [0.1, 0.1, 0.12], scale: 1.12, trim: [0.5, 0.5, 0.55] },
  'tam-thuc': { goc: 'seed', cloth: [0.55, 0.4, 0.28], hair: [0.12, 0.1, 0.1], scale: 1.08, trim: [0.4, 0.3, 0.2] },
  'chu-sau': { goc: 'seed', cloth: [0.55, 0.25, 0.2], hair: [0.12, 0.1, 0.1], scale: 1.05, trim: [0.4, 0.2, 0.15] },
  'ngu-thuc': { goc: 'seed', cloth: [0.38, 0.36, 0.3], hair: [0.7, 0.68, 0.66], scale: 1.03, trim: [0.3, 0.28, 0.24] },
  'nu-quyen-1': { goc: 'twist', cloth: [0.62, 0.2, 0.3], bottom: [0.35, 0.15, 0.2], hair: [0.1, 0.08, 0.08], scale: 0.99 },
  'nu-quyen-2': { goc: 'twist', cloth: [0.75, 0.55, 0.3], bottom: [0.4, 0.3, 0.2], hair: [0.1, 0.08, 0.08], scale: 0.98 },
  'nu-quyen-3': { goc: 'twist', cloth: [0.4, 0.5, 0.35], bottom: [0.25, 0.3, 0.2], hair: [0.1, 0.08, 0.08], scale: 0.97 },
  'ma-truong-lao': { goc: 'seed', cloth: [0.55, 0.12, 0.1], hair: [0.78, 0.76, 0.74], scale: 1.1, trim: [0.8, 0.62, 0.2] },
  'trung-nien-mat-lanh': { goc: 'seed', cloth: [0.3, 0.45, 0.6], hair: [0.12, 0.12, 0.14], scale: 1.1, trim: [0.2, 0.3, 0.45] },
  'cam-bao-lao': { goc: 'seed', cloth: [0.65, 0.5, 0.25], hair: [0.82, 0.8, 0.78], scale: 1.04, trim: [0.8, 0.6, 0.2] },
  'ly-truong-lao': { goc: 'seed', cloth: [0.85, 0.83, 0.78], hair: [0.9, 0.9, 0.9], scale: 1.0, trim: [0.5, 0.5, 0.5] },
  'hoang-thu-lang': { goc: 'seed', cloth: [0.8, 0.65, 0.2], hair: [0.15, 0.12, 0.1], scale: 1.06, trim: [0.5, 0.4, 0.1] },
  'hoang-y-de-tu': { goc: 'seed', cloth: [0.75, 0.62, 0.22], hair: [0.12, 0.1, 0.1], scale: 1.05, trim: [0.5, 0.4, 0.1] },
  'truong-ho': { goc: 'seed', cloth: [0.5, 0.5, 0.5], hair: [0.12, 0.1, 0.1], scale: 0.98, trim: [0.35, 0.35, 0.35] },
  'ky-danh-de-tu': { goc: 'seed', cloth: [0.5, 0.5, 0.5], hair: [0.12, 0.12, 0.12], scale: 1.05, trim: [0.35, 0.35, 0.35] },
  'thay-do': { goc: 'seed', cloth: [0.3, 0.32, 0.4], hair: [0.6, 0.58, 0.55], scale: 1.02, trim: [0.2, 0.2, 0.25] },
  'ton-dai-tru': { goc: 'seed', cloth: [0.12, 0.15, 0.12], hair: [0.82, 0.8, 0.78], scale: 1.0, trim: [0.25, 0.35, 0.25] },
  'bach-y-de-tu': { goc: 'seed', cloth: [0.96, 0.96, 0.98], hair: [0.1, 0.1, 0.12], scale: 1.1, trim: [0.35, 0.5, 0.8] },
  'vuong-lam-20t-ao-do': { goc: 'seed', cloth: [0.78, 0.16, 0.12], hair: [0.08, 0.08, 0.1], scale: 1.06 },
  'vuong-trac-21t': { goc: 'seed', cloth: [0.8, 0.2, 0.14], hair: [0.3, 0.2, 0.13], scale: 1.07 },
  'beo-kiem-linh-cac': { goc: 'seed', cloth: [0.95, 0.95, 0.96], hair: [0.1, 0.1, 0.1], scale: 1.08 }, // tạm, chờ .vrm của Mac
  'dao-hu': { goc: 'seed', cloth: [0.3, 0.32, 0.4], hair: [0.85, 0.85, 0.85], scale: 1.1 },
  'tong-su-thuc': { goc: 'seed', cloth: [0.45, 0.38, 0.3], hair: [0.7, 0.7, 0.68], scale: 1.05 },
  'au-duong-su-muoi': { goc: 'seed', cloth: [0.55, 0.24, 0.66], hair: [0.06, 0.06, 0.08], scale: 0.98 },
  'ly-son': { goc: 'seed', cloth: [0.5, 0.22, 0.6], hair: [0.05, 0.05, 0.06], scale: 1.04 }, // Lý Sơn (tạm)
  'trieu-long': { goc: 'seed', cloth: [0.1, 0.1, 0.12], hair: [0.06, 0.06, 0.06], scale: 1.1 }, // Triệu Long (tạm)
  'lu-tung': { goc: 'seed', cloth: [0.42, 0.16, 0.55], hair: [0.06, 0.06, 0.06], scale: 1.12 }, // Lữ Tung (tạm)
  'lieu-mi': { goc: 'seed', cloth: [0.52, 0.2, 0.62], hair: [0.05, 0.05, 0.07], scale: 1.0 },
  'nam-thuy-linh-can': { goc: 'seed', cloth: [0.48, 0.2, 0.6], hair: [0.05, 0.05, 0.07], scale: 1.08 },
  'truong-cuong': { goc: 'seed', cloth: [0.36, 0.14, 0.48], hair: [0.06, 0.06, 0.08], scale: 1.12, trim: [0.75, 0.65, 0.3] }, // nhị sư huynh áo tím (tạm, chờ .vrm của Mac)
  'tu-su-muoi': { goc: 'twist', cloth: [0.78, 0.22, 0.2], bottom: [0.6, 0.15, 0.15], hair: [0.06, 0.05, 0.05], scale: 0.98 },
  'chu-su-ty': { goc: 'twist', cloth: [0.8, 0.24, 0.24], bottom: [0.62, 0.16, 0.18], hair: [0.08, 0.06, 0.06], scale: 1.0 },
  'mat-ngua': { goc: 'seed', cloth: [0.78, 0.22, 0.2], hair: [0.1, 0.1, 0.1], scale: 1.1 },
  'dan-lang-1': { goc: 'seed', cloth: [0.45, 0.38, 0.3], hair: [0.15, 0.14, 0.14], scale: 1.08 },
  'dan-lang-2': { goc: 'twist', cloth: [0.55, 0.45, 0.35], bottom: [0.3, 0.26, 0.22], hair: [0.15, 0.12, 0.1], scale: 1.0 },
  'dan-lang-3': { goc: 'seed', cloth: [0.3, 0.36, 0.3], hair: [0.2, 0.18, 0.16], scale: 1.1 },
  'dan-lang-4': { goc: 'twist', cloth: [0.62, 0.42, 0.38], bottom: [0.28, 0.24, 0.24], hair: [0.1, 0.09, 0.09], scale: 0.98 },
};
// vai quần chúng chưa có .vrm riêng: mượn mẫu VRoid cùng loại của Mac (theo thứ tự ưu tiên)
const MUON = { 'trieu-long': ['truong-su-huynh-ao-den', 'de-tu-hnp'], 'ton-dai-tru': ['ly-truong-lao', 'tam-to'], 'bach-y-de-tu': ['thanh-nien-kiem-linh-cac', 'de-tu-hnp'], 'tu-su-muoi': ['thieu-nu-linh-can', 'nu-de-tu'], 'chu-su-ty': ['nu-de-tu', 'thieu-nu-linh-can'], 'mat-ngua': ['de-tu-hnp'], 'thay-do': ['ngu-thuc'], 'dan-lang-3': ['dan-lang-1'], 'dan-lang-4': ['dan-lang-2'], 'thi-sinh-1': ['dan-lang-1'], 'thi-sinh-2': ['dan-lang-2'], 'thi-sinh-3': ['dan-lang-2'], 'thi-sinh-4': ['dan-lang-1'],
  'ky-danh-de-tu': ['truong-ho', 'dan-lang-1'], 'nu-quyen-1': ['nu-quyen', 'dan-lang-2'], 'nu-quyen-2': ['nu-quyen', 'dan-lang-2'], 'nu-quyen-3': ['nu-quyen', 'dan-lang-2'], 'tam-thuc': ['dan-lang-1'], 'chu-sau': ['dan-lang-1'], 'nu-de-tu': ['de-tu-hnp'], 'thanh-nien-kiem-linh-cac': ['de-tu-hnp'], 'hoang-y-de-tu': ['hoang-thu-lang', 'dan-lang-1'] };
const GOC = { seed: '/tai-ve/Seed-san.vrm', twist: '/tai-ve/VRM1_Constraint_Twist_Sample.vrm' };
const HIDE = /arm_mat|arm_plastic|armgear|backpack|robo_face|green_emit|anim_logo|glass/;
export const daDungTam = new Set();

async function coTep(url) { try { const r = await fetch(url, { method: 'HEAD' }); return r.ok; } catch { return false; } }

// chống cháy sáng: nhiều đèn cộng lại > 1 thì da bị cắt thành trắng bệch → nén phần sáng quá ngưỡng, giữ nguyên sắc màu
function chongChay(x) { const d = 'gl_FragColor = vec4( col, diffuseColor.a );', f = x.fragmentShader; if (!f || x._cc) return; const i = f.lastIndexOf(d); if (i < 0) return; x._cc = true;
  x.fragmentShader = f.slice(0, i) + 'float mx = max( col.r, max( col.g, col.b ) ); if ( mx > 0.6 ) col *= ( 0.6 + 0.34 * ( 1.0 - exp( -( mx - 0.6 ) / 0.34 ) ) ) / mx;\n  ' + f.slice(i); x.needsUpdate = true; }

export class NhanVat {
  static async nap(scene, ma, o = {}) {
    const nv = new NhanVat(); nv.ma = ma; const cfg = { ...(TAM[ma] || TAM['dan-lang-1']), ...(o.tam || {}) };
    let url = `/nhan-vat/${ma}.vrm`; nv.tam = false;
    if (!o.batTam && !(await coTep(url)) && MUON[ma]) for (const m2 of MUON[ma]) { const u2 = `/nhan-vat/${m2}.vrm`; if (await coTep(u2)) { url = u2; break; } }
    nv.muon = url !== `/nhan-vat/${ma}.vrm`;
    if (o.batTam || !(await coTep(url))) { url = GOC[cfg.goc]; nv.tam = true; nv.muon = false; daDungTam.add(ma); }
    const gltf = await loader.loadAsync(url); const vrm = gltf.userData.vrm; lamKhoiMat(vrm, o.khoiMat ?? 0.5); VRMUtils.removeUnnecessaryVertices(gltf.scene);
    nv.vrm = vrm; nv.root = new THREE.Group(); nv.root.add(vrm.scene); scene.add(nv.root);
    const trong = [];
    vrm.scene.traverse(m => {
      if (!m.isMesh) return; m.castShadow = true; m.frustumCulled = false;
      const ms = Array.isArray(m.material) ? m.material : [m.material];
      for (const x of ms) chongChay(x);
      if (ms.every(x => x.transparent && x.depthWrite) && !m.userData.loc) trong.push(m); /* mẫu nửa trong suốt (trong_suot.py) */
      if (ms.every(x => HIDE.test(x.name))) m.visible = false;
      if ((nv.muon || o.nhuom) && !nv.tam && (o.tam || TAM[ma])) { // mẫu mượn của Mac: nhuộm áo theo màu của vai cho quần chúng khác nhau
        const c = cfg.cloth, mx = Math.max(...c, 1e-3), sang = Math.min(1, Math.max(0.3, mx * 1.6)), n = c.map(v => (o.nhuom ? v / mx : 0.25 + 0.75 * v / mx) * sang); // giữ độ tối (áo đen/ xám đậm không thành màu nhạt)
        for (const x of ms) if (/Tops|CLOTH/i.test(x.name) && !/Shoes/i.test(x.name)) { x.color?.setRGB(...n); x.shadeColorFactor?.multiply(new THREE.Color(...n)); }
        return;
      }
      if (!nv.tam) return;
      for (const x of ms) {
        const sh = (c, k = 0.55) => x.shadeColorFactor?.setRGB(c[0] * k, c[1] * k, c[2] * k);
        if (/huku|Tops/.test(x.name)) { x.color?.setRGB(...cfg.cloth); sh(cfg.cloth); }
        if (/Bottoms/.test(x.name) && cfg.bottom) { x.color?.setRGB(...cfg.bottom); sh(cfg.bottom); }
        if (/hair|HAIR/.test(x.name)) { x.color?.setRGB(...cfg.hair); sh(cfg.hair, 0.45); }
        if (/armgear|arm_plastic|green_emit|wear_metal|body_nm/.test(x.name)) { const t = cfg.trim || [cfg.cloth[0] * 0.7, cfg.cloth[1] * 0.7, cfg.cloth[2] * 0.7]; x.color?.setRGB(...t); sh(t); x.emissive?.setRGB(0, 0, 0); }
        if (cfg.toi) { x.color?.multiplyScalar(cfg.toi); x.shadeColorFactor?.multiplyScalar(cfg.toi); }
      }
    });
    for (const m of trong) { // thân trong suốt: ghi chiều sâu trước để chỉ thấy lớp ngoài cùng (không lộ mảng tam giác, không thấy tóc sau gáy qua mặt)
      const d = new THREE.MeshBasicMaterial({ map: (Array.isArray(m.material) ? m.material[0] : m.material).map, alphaTest: 0.02, colorWrite: false, transparent: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 4 });
      const c = m.isSkinnedMesh ? new THREE.SkinnedMesh(m.geometry, d) : new THREE.Mesh(m.geometry, d); if (m.isSkinnedMesh) c.bind(m.skeleton, m.bindMatrix);
      c.morphTargetInfluences = m.morphTargetInfluences; c.morphTargetDictionary = m.morphTargetDictionary; c.frustumCulled = false; c.castShadow = false; c.renderOrder = -0.5; c.userData.loc = true; m.castShadow = false; m.add(c);
    }
    nv.root.scale.setScalar(nv.tam ? cfg.scale : (o.scale || 1));
    const B = n => vrm.humanoid.getNormalizedBoneNode(n); nv.B = B;
    nv.root.updateMatrixWorld(true);
    const s0 = nv.root.scale.x; const wp = n => B(n).getWorldPosition(new THREE.Vector3()).divideScalar(s0);
    nv.restHips = B('hips').position.clone();
    nv.footH = wp('leftFoot').y; nv.s = nv.restHips.y / 0.796; // tỉ lệ so với Seed-san (các số tư thế viết theo Seed-san)
    nv.L1 = wp('leftUpperLeg').distanceTo(wp('leftLowerLeg')); nv.L2 = wp('leftLowerLeg').distanceTo(wp('leftFoot'));
    nv.hipJ = wp('leftUpperLeg'); nv.headY = wp('head').y;
    nv.vai = datVai(vrm); // vạt/tà áo rủ theo trọng lực, có cản, không xuyên chân/ đất/ ghế
    nv.joints = [...(vrm.springBoneManager?.joints || [])];
    for (const j of nv.joints) { j._g0 = j.settings.gravityPower; }
    nv.props = {}; return nv;
  }
  // gắn đồ vào xương (tay, đầu...)
  gan(ten, obj, xuong, pos = [0, 0, 0], rot = [0, 0, 0]) {
    const b = this.B(xuong); obj.position.set(...pos); obj.rotation.set(...rot); b.add(obj); this.props[ten] = obj; return obj;
  }
  diem(bo) { // vị trí thế giới của một bộ phận
    const map = { dau: 'head', nguc: 'upperChest', hong: 'hips', tayP: 'rightHand', tayT: 'leftHand', vaiP: 'rightShoulder', vaiT: 'leftShoulder', chanP: 'rightFoot', chanT: 'leftFoot', co: 'neck' };
    const b = this.B(map[bo] || bo) || this.B('chest'); const p = b.getWorldPosition(new THREE.Vector3());
    if (bo === 'dau') p.y += 0.07 * this.root.scale.x; if (bo === 'mat') p.y += 0.05;
    return p;
  }
}

// ---------- IK ----------
const _q = new THREE.Quaternion(), _a = new THREE.Vector3();
function aim(bone, restLocal, worldDir) {
  bone.parent.getWorldQuaternion(_q); _q.invert();
  const ld = worldDir.clone().applyQuaternion(_q).normalize();
  bone.quaternion.setFromUnitVectors(restLocal.clone().normalize(), ld); bone.updateMatrixWorld(true);
}
function ik2(up, lo, end, T, Pole) {
  up.updateWorldMatrix(true, false);
  const A = up.getWorldPosition(new THREE.Vector3()); const sc = up.getWorldScale(_a).x;
  const L1 = lo.position.length() * sc, L2 = end.position.length() * sc;
  const D = T.clone().sub(A); const len = D.length() || 1e-4; const d = clamp(len, 0.02, L1 + L2 - 1e-3); const dir = D.divideScalar(len);
  const a = (L1 * L1 - L2 * L2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, L1 * L1 - a * a));
  const n = Pole.clone().sub(A); n.addScaledVector(dir, -n.dot(dir)); if (n.lengthSq() < 1e-8) n.set(0, 0, 1); n.normalize();
  const E = A.clone().addScaledVector(dir, a).addScaledVector(n, h); const Tc = A.clone().addScaledVector(dir, d);
  aim(up, lo.position, E.clone().sub(A)); aim(lo, end.position, Tc.sub(E));
}
const FING = ['Index', 'Middle', 'Ring', 'Little'];
const CURL = { relax: [0.35, 0.35, 0.35, 0.4], fist: [1.4, 1.5, 1.5, 1.5], sword: [0, 0, 1.5, 1.5], palm: [0.05, 0.05, 0.08, 0.1], seal: [0, 0, 1.4, 1.4], cam: [0.9, 1.0, 1.05, 1.1], om: [0.5, 0.5, 0.55, 0.6] };
function ngonTheoCam(nv, side, g) { const s = side === 'left' ? -1 : 1;
  FING.forEach((f, i) => { for (const k of ['Proximal', 'Intermediate', 'Distal']) { const b = nv.B(side + f + k); if (b) b.rotation.set(0, 0, s * g.f[i] * (k === 'Proximal' ? 1 : 0.9)); } });
  for (const k of ['Metacarpal', 'Proximal', 'Distal']) { const b = nv.B(side + 'Thumb' + k); if (b) b.rotation.set(0, -s * g.cai[0] * 0.6, k === 'Metacarpal' ? 0 : -s * g.cai[1]); } }
function fingers(nv, side, kind) {
  if (typeof kind === 'string' && NGON_CU[kind] && !nv.ngon_cu) kind = NGON_CU[kind]; // kiểu ngón cũ (cong đều một trục) → ngón chi tiết tương ứng (phim-canh-danh lượt 8); giữ cũ: nv.ngon_cu = true
  if (typeof kind === 'object' || NGON[kind]) { if (apNgon(nv, side, kind)) return; } // ngón chi tiết: thư viện ấn quyết (anquyet.js)
  const s = side === 'left' ? -1 : 1; const curl = CURL[kind] || CURL.relax;
  FING.forEach((f, i) => { for (const k of ['Proximal', 'Intermediate', 'Distal']) { const b = nv.B(side + f + k); if (b) b.rotation.set(0, 0, s * curl[i] * (k === 'Proximal' ? 1 : 0.9)); } });
  const th = ['fist', 'sword', 'seal', 'cam'].includes(kind) ? 0.8 : 0.2;
  for (const k of ['Metacarpal', 'Proximal', 'Distal']) { const b = nv.B(side + 'Thumb' + k); if (b) b.rotation.set(0, -s * th * 0.6, 0); }
}
export const BC_RIENG = ['nhiu-may', 'nghien-rang', 'cuoi-khay', 'lanh-lung', 'dau-don', 'tro-mat', 'tho-doc', 'ha-mieng-rong', 'mim-cuoi-nhe', 'nhin-xeo', 'nhin-xeo-phai']; // có trong .vrm đã chạy nang_vrm.py; tệp chưa nâng thì bỏ qua
const EXPR = ['blink', 'angry', 'happy', 'surprised', 'aa', 'oh', 'ih', 'ou', 'ee', 'sad', 'relaxed'];

// p: tư thế (toạ độ hệ nhân vật kiểu Seed-san: x = bên trái nhân vật, z = phía trước, y lên)
export function datTuThe(nv, p) {
  const { B, root } = nv; const s = nv.s;
  for (const n of ['hips', 'spine', 'chest', 'upperChest', 'neck', 'head', 'leftShoulder', 'rightShoulder', 'leftHand', 'rightHand']) B(n)?.rotation.set(0, 0, 0);
  root.position.copy(p.pos); root.rotation.set(p.rootX || 0, p.heading || 0, p.rootZ || 0, p.rotOrder || 'YXZ');
  B('hips').position.set(nv.restHips.x + (p.hipX || 0) * s, nv.restHips.y - (p.drop || 0) * s, nv.restHips.z + (p.hipZ || 0) * s);
  B('hips').rotation.set(p.hipPitch || 0, p.hipYaw || 0, p.hipRoll || 0);
  B('spine').rotation.set(...(p.spine || [0, 0, 0])); B('chest').rotation.set(...(p.chest || [0, 0, 0]));
  B('neck').rotation.set(...(p.neck || [0, 0, 0])); B('head').rotation.set(...(p.head || [0, 0, 0]));
  root.updateMatrixWorld(true);
  const L = v => root.localToWorld(v.clone().multiplyScalar(s));
  for (const sd of ['left', 'right']) {
    const f = p[sd === 'left' ? 'footL' : 'footR']; const up = B(sd + 'UpperLeg'), lo = B(sd + 'LowerLeg'), ft = B(sd + 'Foot');
    if (f) {
      const kp = p[sd === 'left' ? 'kneeL' : 'kneeR'] || V(sd === 'left' ? 0.15 : -0.15, 0.45, 1.0);
      ik2(up, lo, ft, L(f), L(f.clone().add(kp)));
      ft.parent.getWorldQuaternion(_q); _q.invert();
      const want = root.getWorldQuaternion(new THREE.Quaternion()).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(p.toe || 0, 0, 0)));
      ft.quaternion.copy(_q.multiply(want)); ft.updateMatrixWorld(true);
    } else { up.rotation.set(...(p.legRot?.[sd] || [0, 0, 0])); lo.rotation.set(p.legRot?.[sd + 'K'] || 0, 0, 0); ft.rotation.set(0, 0, 0); }
  }
  for (const sd of ['left', 'right']) {
    const k = sd === 'left' ? 1 : -1; const hT = p[sd === 'left' ? 'handL' : 'handR'];
    const up = B(sd + 'UpperArm'), lo = B(sd + 'LowerArm'), hd = B(sd + 'Hand');
    if (hT) {
      const pole = p[sd === 'left' ? 'elbowL' : 'elbowR'] || V(k * 0.6, -0.5, -0.4);
      const T = hT.isWorld ? hT.clone() : L(hT);
      if (!hT.isWorld) { // tay thả cạnh hông: đẩy bàn tay ra hết tầm theo đúng hướng vai->tay để cánh tay gần thẳng (không thành dáng chống nạnh vì tay VRoid dài hơn mẫu)
        const w = clamp((0.91 - hT.y) / 0.04) * clamp((hT.y - 0.7) / 0.06) * clamp((Math.abs(hT.x) - 0.13) / 0.05) * clamp((0.3 - Math.abs(hT.z)) / 0.12);
        if (w > 0) { const A = up.getWorldPosition(new THREE.Vector3()); const D = T.clone().sub(A), len = D.length(); const R = (lo.position.length() + hd.position.length()) * up.getWorldScale(_a).x * 0.975; if (R > len) T.addScaledVector(D, (R / len - 1) * w); }
      }
      const rq = root.getWorldQuaternion(new THREE.Quaternion());
      ik2(up, lo, hd, T, T.clone().add(pole.clone().multiplyScalar(s * root.scale.x).applyQuaternion(rq)));
    }
    else { up.rotation.set(0.05, 0, -k * 1.3); lo.rotation.set(0, -k * 0.25, 0); }
    const wr = p[sd === 'left' ? 'wristL' : 'wristR'];
    // backlog N4: xoắn cổ tay (quanh trục cẳng tay) chia 55% cho cẳng tay → hết "xoắn kẹo" ở cổ tay (mẫu không có xương twist)
    if (wr) { const tw = wr[0] * 0.55; lo.rotateX(tw); hd.rotation.set(wr[0] - tw, wr[1] * k, wr[2] * k); } else hd.rotation.set(0, 0, 0);
    const gc = ngonCam(nv, sd); if (gc) ngonTheoCam(nv, sd, gc); else fingers(nv, sd, p[sd === 'left' ? 'fingL' : 'fingR'] || 'relax'); // đang cầm đồ: ngón ôm theo kiểu cầm
  }
  if (p.clip || p.clip0) { nv._camTay = { L: !!ngonCam(nv, 'left'), R: !!ngonCam(nv, 'right') }; apDongTac(nv, p); } // động tác clip (dongtac.js) chồng lên, tay cầm đồ giữ nguyên
  const em = nv.vrm.expressionManager; if (em) for (const k of [...EXPR, ...BC_RIENG]) em.setValue(k, clamp((p.expr || {})[k] || 0));
  const wind = p.wind || V(0, 0, 0);
  const wdir = wind.clone().add(V(0, -0.35, 0)); const wpow = wdir.length(); wdir.normalize();
  // K12 (phim-my-thuat 03/01/2027): tóc không bị gió quất qua mặt — bỏ phần gió thổi RA TRƯỚC mặt (theo hướng đầu), đổi thành lệch ra sau/ sang bên; đầu quay nhanh → tóc cản mạnh hơn (hết văng trùm mặt khi quay đầu, T55 7:52). Tắt: nv/ shot "toc_che_mat": true
  let tdir = wdir, tpow = wpow, tcan = 0; if (!p.tocCheMat) { nv.B('head')?.getWorldQuaternion(_qDau); const f = V(0, 0, 1).applyQuaternion(_qDau); f.y = 0; if (f.lengthSq() > 1e-4) { f.normalize(); const w = wind.clone(), di = w.dot(f); if (di > 0) w.addScaledVector(f, -di * 1.3); tdir = w.add(V(0, -0.35, 0)); tpow = tdir.length(); tdir.normalize(); }
    const yq = Math.atan2(f.x, f.z); if (nv._tocY != null) { const dy = Math.abs(Math.atan2(Math.sin(yq - nv._tocY), Math.cos(yq - nv._tocY))); tcan = clamp(dy / 0.12) * 0.35; } nv._tocY = yq; }
  if (!nv._tocMaiXong && nv.B('head')) { nv._tocMaiXong = 1; const H = nv.B('head'); H.updateWorldMatrix(true, false); const inv = H.matrixWorld.clone().invert(), q = new THREE.Vector3(); for (const j of nv.joints) if (j.toc && j.bone) { j.bone.getWorldPosition(q).applyMatrix4(inv); j.maiToc = q.z > 0.03; } } // tóc mái/ mai (gốc trước tâm đầu): gió ngang kéo vắt qua mặt → chỉ nhận 25% gió
  for (const j of nv.joints) { const T = j.toc; j.settings.gravityDir.copy(T ? tdir : wdir); j.settings.gravityPower = Math.min(j._g0 + (T ? tpow * (j.maiToc && !p.tocCheMat ? 0.25 : 1) : wpow) * (j.mai ? 0.12 : j.tayAo ? 0.35 : j.vai ? 0.7 : 0.9), 2.6); if (T) { j._d0 ??= j.settings.dragForce; j.settings.dragForce = Math.min(0.9, j._d0 + tcan); } }
}

// KHỐI MẶT (phim-my-thuat 03/01/2027, bước nhảy lớn mục 1–2): mặt VRoid có pháp tuyến bị làm đều (kiểu anime) → đèn chếch không tạo khối. Trộn k phần pháp tuyến HÌNH HỌC
// (tính theo chỉ số của da mặt, gộp đỉnh trùng vị trí để không lộ đường nối UV) vào pháp tuyến gốc, CHỈ trên đỉnh thuộc da mặt (mắt/ mày/ mi không đụng). k = 0 tắt; shot "khoi_mat": 0..1 (mặc định 0,5)
const _qDau = new THREE.Quaternion();
export function lamKhoiMat(vrm, k = 0.5) {
  if (!(k > 0)) return 0; let n = 0;
  vrm.scene.traverse(m => { if (!m.isMesh || !m.geometry?.index) return; const mats = [].concat(m.material); if (!mats.some(x => /Face_00_SKIN|FACE_SKIN|_Face_.*SKIN/i.test(x.name || ''))) return;
    const g = m.geometry, P = g.attributes.position, N = g.attributes.normal, I = g.index.array; if (!N || g.userData._khoiMat) return; g.userData._khoiMat = 1;
    const key = i => Math.round(P.getX(i) * 2e4) + ',' + Math.round(P.getY(i) * 2e4) + ',' + Math.round(P.getZ(i) * 2e4);
    const acc = new Map(), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), f = new THREE.Vector3(), dung = new Set();
    for (let t = 0; t < I.length; t += 3) { const i0 = I[t], i1 = I[t + 1], i2 = I[t + 2]; a.fromBufferAttribute(P, i0); b.fromBufferAttribute(P, i1); c.fromBufferAttribute(P, i2);
      f.subVectors(c, b).cross(a.clone().sub(b)); for (const i of [i0, i1, i2]) { const kk = key(i); (acc.get(kk) || acc.set(kk, new THREE.Vector3()).get(kk)).add(f); dung.add(i); } }
    const v = new THREE.Vector3(), o = new THREE.Vector3();
    for (const i of dung) { v.copy(acc.get(key(i))).normalize(); o.fromBufferAttribute(N, i); if (v.dot(o) < 0) v.negate(); o.lerp(v, k).normalize(); N.setXYZ(i, o.x, o.y, o.z); n++; }
    N.needsUpdate = true; });
  return n;
}

// ---------- vải áo ----------
// Mẫu VRoid của Mac có xương vạt áo J_Sec_*CoatSkirt* (3 tầng: trước/sau/hông mỗi bên) nhưng xuất ra cứng (stiffness 0.75, không trọng lực, không cản, không va chân).
// Chỉnh lại: gốc vạt mềm vừa, đuôi vạt mềm hơn + nặng hơn (rủ xuống, đung đưa khi đi/quay, bay khi có gió); thêm collider đùi/ống chân/hông để vải không xuyên chân.
// Tay áo KHÔNG có xương lò xo trong mẫu → không lắc được bằng code (đã ghi cho Mac: thu gọn tay áo). Tóc: thêm chút nặng + cản cho đỡ rung.
export const VAI = { goc: { stiffness: 0.3, gravityPower: 0.3, dragForce: 0.32, hitRadius: 0.03 }, duoi: { stiffness: 0.16, gravityPower: 0.45, dragForce: 0.3, hitRadius: 0.035 } };
function datVai(vrm) {
  const sbm = vrm.springBoneManager; if (!sbm) return;
  const raw = n => vrm.humanoid.getRawBoneNode(n);
  const capsule = (b, c, r) => { if (!b || !c) return null; const col = new VRMSpringBoneCollider(new VRMSpringBoneColliderShapeCapsule({ offset: new THREE.Vector3(0, 0, 0), tail: c.position.clone(), radius: r })); col.name = 'vai-chan'; b.add(col); return col; };
  const legs = [capsule(raw('leftUpperLeg'), raw('leftLowerLeg'), 0.085), capsule(raw('rightUpperLeg'), raw('rightLowerLeg'), 0.085), capsule(raw('leftLowerLeg'), raw('leftFoot'), 0.06), capsule(raw('rightLowerLeg'), raw('rightFoot'), 0.06)].filter(Boolean);
  const h = raw('hips'); if (h) { const sp = new VRMSpringBoneCollider(new VRMSpringBoneColliderShapeSphere({ offset: new THREE.Vector3(0, -0.02, -0.01), radius: 0.12 })); sp.name = 'vai-hong'; h.add(sp); legs.push(sp); }
  const phang = (cha, y) => { const c = new VRMSpringBoneCollider(new VRMSpringBoneColliderShapePlane({ offset: new THREE.Vector3(0, y, 0), normal: new THREE.Vector3(0, 1, 0) })); cha.add(c); return c; };
  legs.push(phang(vrm.scene, 0.02)); // mặt đất dưới chân: vạt không chui xuống đất khi quỳ/ ngồi bệt
  const ghe = h ? phang(h, -0.07) : null; // mặt ghế: chỉ bật khi đang ngồi (xem ngoiVai)
  const nhomChan = { name: 'chan-vai', colliders: legs };
  const cqua = (bone, off, r) => { const b = raw(bone); if (!b) return null; const c = new VRMSpringBoneCollider(new VRMSpringBoneColliderShapeSphere({ offset: new THREE.Vector3(...off), radius: r })); b.add(c); return c; };
  const nhomToc = { name: 'co-lung-toc', colliders: [cqua('neck', [0, 0.03, -0.01], 0.065), cqua('upperChest', [0, 0.06, -0.07], 0.11), cqua('chest', [0, 0.02, -0.08], 0.1)].filter(Boolean) }; // đuôi tóc không xuyên cổ/ lưng
  for (const j of sbm.joints) {
    const nm = j.bone?.name || '';
    if (/Sleeve/.test(nm)) { j.tayAo = true; continue; } // tay áo: giữ số trong .vrm (gân hơn vạt áo để không đổ trùm bàn tay)
    if (/CoatSkirt/.test(nm)) { Object.assign(j.settings, /end/.test(nm) ? VAI.duoi : VAI.goc); j.colliderGroups = [...j.colliderGroups, nhomChan]; j.vai = true; }
    else if (/Hair/.test(nm)) { j.toc = true; j.settings.dragForce = Math.max(j.settings.dragForce, 0.4); j.settings.gravityPower = Math.max(j.settings.gravityPower, 0.06); j.settings.hitRadius = Math.max(j.settings.hitRadius, 0.03); j.colliderGroups = [...j.colliderGroups, nhomToc]; 
      let g = j.bone; while (g && !/Hair1_/.test(g.name) && /Hair/.test(g.parent?.name || '')) g = g.parent; // gốc lọn tóc
      if (g && g.position.z > 0.02 && /Hair/.test(g.name)) { j.mai = true; j.settings.stiffness = Math.max(j.settings.stiffness * 2.4, 1.6); j.settings.dragForce = Math.max(j.settings.dragForce, 0.65); j.settings.gravityPower = Math.min(j.settings.gravityPower, 0.06); } } // tóc mái/ tóc bên trán: giữ dáng mẫu (B12), chỉ đuôi tóc sau mới bay
  }
  sbm._isSortedJointsDirty = true;
  return { nhom: nhomChan, ghe, sbm, ngoi: false };
}
// bật/tắt mặt ghế cho vạt áo khi nhân vật ngồi
export function ngoiVai(nv, on) { const v = nv.vai; if (!v || !v.ghe || v.ngoi === on) return; v.ngoi = on; const L = v.nhom.colliders; if (on) L.push(v.ghe); else L.splice(L.indexOf(v.ghe), 1); v.sbm._isSortedJointsDirty = true; }
