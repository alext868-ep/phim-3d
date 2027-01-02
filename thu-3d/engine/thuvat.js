// ThuVat: thú có khung xương + animation (GLB Quaternius CC0 / diều hâu CC-BY, xem GIAY-PHEP.md)
//  - nạp GLB (cache + SkeletonUtils.clone cho nhiều con), chỉnh cỡ thật theo loài, tô toon + viền mực như nhân vật VRM
//  - chạy clip theo thời gian khung (deterministic): lịch [[t0, clip, {toc, lap, tron}]] hoặc hàm tuDong(t) → {clip, toc}
//  - nhịp sống: thở, đuôi vẫy, đầu quay nhìn mục tiêu; bạch hổ: lông trắng sọc đen, tỉ lệ mèo lớn, mắt đỏ, khí trắng
import { THREE, V, V3, clamp, lerp, hash, deg } from './core.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

const _grad = new THREE.DataTexture(new Uint8Array([90, 90, 90, 255, 180, 180, 180, 255, 255, 255, 255, 255]), 3, 1);
_grad.minFilter = _grad.magFilter = THREE.NearestFilter; _grad.needsUpdate = true;

// loài: tệp, chiều dài thân thật (m, theo trục dài nhất), tên clip mặc định, màu
export const LOAI = {
  ho: { file: '/tai-ve/thu/ho.glb', dai: 2.9, mac: 'dung', soc: true, mat: 0xff2010,
    mau: { Main: [0.95, 0.93, 0.88], Main_Light: [1, 1, 1], Nose: [0.16, 0.11, 0.11] },
    xuong: { Head: [1.08, 0.78, 1.12], 'Ear1.L': [0.55, 0.45, 0.55], 'Ear1.R': [0.55, 0.45, 0.55], 'Ear2.L': [0.8, 0.6, 0.8], 'Ear2.R': [0.8, 0.6, 0.8], 'Ear3.L': [0.8, 0.5, 0.8], 'Ear3.R': [0.8, 0.5, 0.8], 'Ear4.L': [0.8, 0.5, 0.8], 'Ear4.R': [0.8, 0.5, 0.8], Neck1: [1.25, 1.05, 1.25], Neck2: [1.2, 1, 1.2], Neck3: [1.1, 0.9, 1.1], Back: [1.1, 1.15, 1.1], Torso: [1.15, 1.18, 1.1], Torso2: [1.18, 1.15, 1.12], Torso3: [1.12, 1.12, 1.1],
      'FrontUpperLeg.L': [1.3, 0.92, 1.3], 'FrontUpperLeg.R': [1.3, 0.92, 1.3], 'FrontLowerLeg.L': [1.25, 0.9, 1.25], 'FrontLowerLeg.R': [1.25, 0.9, 1.25], 'BackUpperLeg.L': [1.2, 0.92, 1.2], 'BackUpperLeg.R': [1.2, 0.92, 1.2],
      Tail1: [0.75, 1.1, 0.75], Tail2: [0.75, 1.1, 0.75], Tail3: [0.8, 1.1, 0.8] } },
  ngua: { file: '/tai-ve/thu/ngua.glb', dai: 2.3, mac: 'dung' },
  'mac-tinh': { file: '/tai-ve/thu/ho.glb', dai: 1.5, mac: 'dung', mat: 0x60ffe0, mau: { Main: [0.012, 0.014, 0.024], Main_Light: [0.05, 0.06, 0.1], Nose: [0.05, 0.05, 0.05] } }, // mặc tinh thú (ch.72): thú đen bóng, mắt lam ngọc
  soi: { file: '/tai-ve/thu/ho.glb', dai: 1.7, mac: 'dung', mau: { Main: [0.13, 0.13, 0.145], Main_Light: [0.32, 0.31, 0.3], Nose: [0.08, 0.08, 0.08] } }, // sói xám: cùng khung, không sọc, không đổi tỉ lệ
  chim: { file: '/tai-ve/thu/chim.glb', dai: 0.32, mac: 'bay', vien: 0.004 },
  ga: { file: '/tai-ve/thu/ga.glb', dai: 0.42, mac: 'dung', vien: 0.005 },
};

const loader = new GLTFLoader(); const CACHE = new Map();
async function napGoc(file) { if (!CACHE.has(file)) CACHE.set(file, loader.loadAsync(file)); return CACHE.get(file); }

// viền mực cho SkinnedMesh: vỏ ngược mặt phình theo pháp tuyến (chạy sau skinning nên bám theo xương)
function vien(mesh, w) {
  const m = new THREE.MeshBasicMaterial({ color: 0x23160e, side: THREE.BackSide });
  m.onBeforeCompile = sh => { sh.uniforms.uW = { value: w }; sh.vertexShader = 'uniform float uW;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n#ifdef USE_SKINNING\ntransformed += normalize(objectNormal) * uW;\n#else\ntransformed += normalize(normal) * uW;\n#endif'); };
  const o = mesh.isSkinnedMesh ? new THREE.SkinnedMesh(mesh.geometry, m) : new THREE.Mesh(mesh.geometry, m);
  if (mesh.isSkinnedMesh) o.bind(mesh.skeleton, mesh.bindMatrix);
  o.position.copy(mesh.position); o.quaternion.copy(mesh.quaternion); o.scale.copy(mesh.scale); o.frustumCulled = false; o.raycast = () => { };
  mesh.parent.add(o); return o;
}
// sọc hổ: dải tối vuông góc trục thân, gợn sóng, nhạt dần xuống bụng
function socHo(mat, ax, len, up, c0) {
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { uAx: { value: ax }, uLen: { value: len }, uUp: { value: up }, uC0: { value: c0 } });
    sh.vertexShader = 'varying vec3 vOP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvOP = position;');
    sh.fragmentShader = 'varying vec3 vOP; uniform vec3 uAx, uUp, uC0; uniform float uLen;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
      { vec3 q = vOP - uC0; float u = dot(q, uAx) / uLen; vec3 sd = normalize(cross(uAx, uUp)); float h = dot(q, uUp) / uLen; float s = dot(q, sd) / uLen;
        float w = sin(u * 6.2832 * 14.0 + sin(h * 24.0) * 1.1 + sin(s * 30.0) * 0.7 + sin(u * 41.0) * 0.5);
        float band = smoothstep(0.42, 0.62, w) * smoothstep(-0.2, 0.05, h + 0.02 * sin(u * 80.0));
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.07, 0.06, 0.06), band); }`);
  };
}

export class ThuVat {
  static async nap(k, loai, o = {}) {
    const L = typeof loai === 'string' ? { ...LOAI[loai], ten: loai } : { ...loai }; const t = new ThuVat(); t.k = k; t.L = L; t.o = o;
    const gltf = await napGoc(L.file); const goc = SkeletonUtils.clone(gltf.scene);
    t.g = new THREE.Group(); t.than = new THREE.Group(); t.g.add(t.than); t.than.add(goc); (o.cha || k.scene).add(t.g);
    // cỡ thật: trục dài nhất = chiều dài loài, chân chạm đất
    goc.updateMatrixWorld(true); let bb = new THREE.Box3().setFromObject(goc, true); const sz = bb.getSize(V());
    const s = (o.dai || L.dai || 1) / Math.max(sz.x, sz.z); goc.scale.multiplyScalar(s); goc.updateMatrixWorld(true);
    bb = new THREE.Box3().setFromObject(goc, true); goc.position.y -= bb.min.y; goc.position.x -= (bb.min.x + bb.max.x) / 2; goc.position.z -= (bb.min.z + bb.max.z) / 2; goc.updateMatrixWorld(true);
    t.kich = new THREE.Box3().setFromObject(goc, true).getSize(V());
    // xương
    t.B = {}; goc.traverse(n => { if (n.isBone) t.B[n.name] = n; });
    t.rest = Object.values(t.B).map(b => [b, b.position.clone(), b.quaternion.clone(), b.scale.clone()]); // tư thế gốc: đặt lại mỗi khung trước khi trộn clip (xương không có track khỏi bị cộng dồn)
    t.duoi = Object.keys(t.B).filter(n => /^Tail\d/.test(n)).sort().map(n => t.B[n]);
    t.dau = t.B.Head || t.B.head || null; t.co = t.B.Neck3 || t.B['neck.003'] || null;
    // vật liệu toon + viền
    const meshes = []; goc.traverse(m => { if (m.isMesh) meshes.push(m); });
    for (const m of meshes) {
      m.frustumCulled = false; m.castShadow = true;
      const mats = [].concat(m.material).map(x => {
        const c = L.mau?.[x.name] ? new THREE.Color(...L.mau[x.name]) : (x.color ? x.color.clone() : new THREE.Color(1, 1, 1));
        const n = new THREE.MeshToonMaterial({ color: c, map: x.map || null, gradientMap: _grad, vertexColors: !!x.vertexColors, name: x.name });
        if (L.mat && /^Eyes?(_Black)?$/i.test(x.name)) { n.color.set(0x000000); n.emissive = new THREE.Color(L.mat); n.emissiveIntensity = 1.2; } // mắt rực đúng chỗ con mắt (hạt sáng đặt theo xương đầu rơi vào sống mũi)
        if (L.soc && /^Main$/.test(x.name)) { m.geometry.computeBoundingBox(); const gb = m.geometry.boundingBox, gs = gb.getSize(V()), gc = gb.getCenter(V());
          const ax = gs.x >= gs.y && gs.x >= gs.z ? V(1, 0, 0) : gs.z >= gs.y ? V(0, 0, 1) : V(0, 1, 0); const up = ax.y ? V(0, 0, 1) : (Math.abs(gs.y) > 0 ? V(0, 1, 0) : V(0, 0, 1));
          socHo(n, ax, Math.max(gs.x, gs.y, gs.z), up, gc); }
        return n; });
      m.material = Array.isArray(m.material) ? mats : mats[0];
      m.geometry.computeBoundingBox(); const gS = m.geometry.boundingBox.getSize(V()).length(), wS = new THREE.Box3().setFromObject(m, true).getSize(V()).length(); vien(m, (o.vien ?? L.vien ?? 0.012) * gS / Math.max(wS, 1e-6));
    }
    // tỉ lệ xương (vd. bạch hổ từ khung sói: đầu tròn to, tai nhỏ, cổ/ thân/ chân trước dày)
    t.tiLe = Object.entries(L.xuong || {}).filter(([n]) => t.B[n]).map(([n, v]) => [t.B[n], V3(v)]);
    // clip
    t.mixer = new THREE.AnimationMixer(goc); t.ac = {}; t.clips = gltf.animations.map(a => a.name);
    for (const a of gltf.animations) { const x = t.mixer.clipAction(a); x.play(); x.weight = 0; x.enabled = true; t.ac[a.name] = x; }
    t.lich = [[0, L.mac || t.clips[0], {}]]; t.cur = null; t.tl = 0; t.tPrev = null; t.doi = 0; t.prev = null; t.prevT = 0;
    t.vi = V3(o.vi || [0, 0, 0]); t.huong = deg(o.huong || 0); t.mp = hash((o.vi || [1])[0] * 7 | 0, 3) * 6;
    if (L.mat) t.matDo = true;
    return t;
  }
  phat(lich) { this.lich = lich.map(x => [x[0], x[1], x[2] || {}]); return this; }
  // clip tại t: theo lịch, hoặc theo hàm tuDong(t)
  _clip(t) { if (this.tuDong) return this.tuDong(t); let c = this.lich[0]; for (const x of this.lich) if (x[0] <= t) c = x; return { clip: c[1], toc: c[2].toc ?? 1, lap: c[2].lap ?? true, tron: c[2].tron ?? 0.25, t0: c[0] }; }
  capNhat(t, dt = 1 / 24, moi = false) {
    const c = this._clip(t); const A = this.ac[c.clip] || this.ac[this.L.mac] || Object.values(this.ac)[0]; if (!A) return;
    if (moi || this.cur !== A) { if (this.cur && !moi) { this.prev = this.cur; this.prevT = this.cur.time; } this.cur = A; this.doi = t; this.tl = c.t0 != null && !this.tuDong ? Math.max(0, (t - c.t0)) * c.toc : 0; }
    else this.tl += Math.max(0, dt) * c.toc;
    const D = A.getClip().duration; const lt = c.lap ? ((this.tl % D) + D) % D : Math.min(this.tl, D - 1e-3);
    const w = this.prev ? clamp((t - this.doi) / (c.tron || 0.25)) : 1;
    for (const x of Object.values(this.ac)) { x.weight = 0; }
    A.time = lt; A.weight = w; if (this.prev && w < 1) { this.prev.weight = 1 - w; this.prev.time = this.prevT; } else this.prev = null;
    for (const [b, p, q, sc] of this.rest) { b.position.copy(p); b.quaternion.copy(q); b.scale.copy(sc); }
    this.mixer.update(0);
    // tỉ lệ xương (sau animation)
    for (const [b, s] of this.tiLe) b.scale.multiply(s);
    // thở + đuôi vẫy
    this.than.scale.set(1, 1 + 0.012 * Math.sin(t * 2.2 + this.mp), 1);
    this.duoi.forEach((b, i) => { const q = new THREE.Quaternion().setFromAxisAngle(V(0, 0, 1), 0.06 * (i + 1) / this.duoi.length * Math.sin(t * 2.4 - i * 0.5 + this.mp) * (this.vay ?? 1)); b.quaternion.multiply(q); });
    // nhìn mục tiêu (quay đầu quanh trục đứng thế giới, tối đa ~45°)
    if (this.nhin && this.dau) { this.g.updateMatrixWorld(true); const hp = this.dau.getWorldPosition(V()); const tg = typeof this.nhin === 'function' ? this.nhin(t) : V3(this.nhin);
      if (tg) { const fw = V(Math.sin(this.huong), 0, Math.cos(this.huong)); const d = tg.clone().sub(hp); d.y = 0; const yaw = clamp(Math.atan2(fw.x * d.z - fw.z * d.x, fw.dot(d)) * -1, -0.8, 0.8);
        for (const [b, k] of [[this.co, 0.45], [this.dau, 0.55]]) { if (!b) continue; const pq = b.parent.getWorldQuaternion(new THREE.Quaternion()); const qw = new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), yaw * k); b.quaternion.premultiply(pq.clone().invert().multiply(qw).multiply(pq)); } } }
    this.g.position.copy(this.vi); this.g.rotation.y = this.huong;
    this.g.updateMatrixWorld(true);
    // bạch hổ: mắt đỏ rực + khí trắng quanh thân
    if (this.matDo && this.dau && this.k.FX) { const hp = this.dau.getWorldPosition(V()); const fw = V(Math.sin(this.huong), 0, Math.cos(this.huong)), sd = V(Math.cos(this.huong), 0, -Math.sin(this.huong)); const S = this.kich.z > this.kich.x ? this.kich.z : this.kich.x;
      if (this.khi !== false) for (let i = 0; i < 10; i++) { const a = hash(i, 5) * 6.283, r = 0.35 + hash(i, 6) * 0.35; const yy = ((t * 0.35 + hash(i, 7)) % 1); this.k.FX.emit(this.vi.clone().add(V(Math.cos(a + t * 0.3) * r * S * 0.4, yy * this.kich.y * 1.2, Math.sin(a + t * 0.3) * r * S * 0.4)), 0.35 * (1 - yy), [0.92, 0.95, 1], 0.12 * (1 - yy)); } }
  }
}
