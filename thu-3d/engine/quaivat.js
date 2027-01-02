// QuaiVat (phim-my-thuat 02/01/2027): yêu thú/ quái hình người từ kho OpenGame (mô hình rig Mixamo, tải bằng `node opengame_tai.mjs --nv` vào tai-ve/opengame/nv/ — KHÔNG có trong git).
// Clip động tác dùng chung kho anim/ (cùng tên xương Mixamo → chạy thẳng, không cần retarget). Vật liệu PBR → toon + viền mực cho hợp phim; nhuộm màu, phóng cỡ, thêm sừng/ mắt rực theo truyện.
// shot: {"loai": "quai", "ma": "sorel-spindle-of-quarry", "vi": [x,0,z], "huong": độ, "cao": 2.6, "mau": [r,g,b] (nhân màu), "mat": 0xff3010 (mắt rực), "sung": true,
//        "dong_tac": [[0, "gam"], [1.8, "chuong", {"lap": false}], [3, "trung-don"]], "duong": [[t,x,z],...] (đi theo đường, tự chọn clip đi/ chạy)}
// Không có tệp → bỏ qua (shot vẫn render, cảnh báo KIEM).
import { THREE, V, V3, clamp, hash, deg } from './core.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { tenClip } from './dongtac.js';

const loader = new GLTFLoader(), CLIP = new Map();
const _grad = new THREE.DataTexture(new Uint8Array([80, 80, 80, 255, 170, 170, 170, 255, 255, 255, 255, 255]), 3, 1); _grad.minFilter = _grad.magFilter = THREE.NearestFilter; _grad.needsUpdate = true;
async function napClip(id) { id = tenClip(id); if (!CLIP.has(id)) CLIP.set(id, loader.loadAsync('/tai-ve/opengame/anim/' + id + '.glb').then(g => g.animations[0]).catch(() => null)); return CLIP.get(id); }
function vienMuc(mesh, w) { // vỏ ngược mặt phình theo pháp tuyến sau skinning (như thú)
  const m = new THREE.MeshBasicMaterial({ color: 0x1a120c, side: THREE.BackSide });
  m.onBeforeCompile = sh => { sh.uniforms.uW = { value: w }; sh.vertexShader = 'uniform float uW;\n' + sh.vertexShader.replace('#include <skinning_vertex>', '#include <skinning_vertex>\ntransformed += normalize(objectNormal) * uW;'); };
  const o = new THREE.SkinnedMesh(mesh.geometry, m); o.bind(mesh.skeleton, mesh.bindMatrix); o.frustumCulled = false; o.raycast = () => { }; mesh.parent.add(o); o.position.copy(mesh.position); o.quaternion.copy(mesh.quaternion); o.scale.copy(mesh.scale); }
export async function taoQuai(k, h) {
  let g; try { const r = await fetch('/tai-ve/opengame/nv/' + h.ma + '.glb', { method: 'HEAD' }); if (!r.ok) throw new Error('chưa tải (node opengame_tai.mjs --nv)'); g = await loader.loadAsync('/tai-ve/opengame/nv/' + h.ma + '.glb'); }
  catch (e) { console.warn('KIEM quái ' + h.ma + ': ' + e.message); return null; }
  const goc = g.scene, nhom = new THREE.Group(); nhom.add(goc); k.scene.add(nhom);
  goc.traverse(m => { if (!m.isMesh) return; m.castShadow = true; m.frustumCulled = false; const x = m.material;
    const mau = new THREE.Color(1, 1, 1); if (h.mau) mau.setRGB(...h.mau);
    m.material = new THREE.MeshToonMaterial({ map: x.map || null, color: mau, gradientMap: _grad, emissive: new THREE.Color(0, 0, 0) }); });
  // cỡ: chiều cao theo h.cao (m), chân chạm đất
  goc.updateMatrixWorld(true); let bb = new THREE.Box3().setFromObject(goc, true); const s = (h.cao || 2.2) / Math.max(bb.getSize(V()).y, 0.1); goc.scale.multiplyScalar(s); goc.updateMatrixWorld(true);
  bb = new THREE.Box3().setFromObject(goc, true); goc.position.y -= bb.min.y;
  goc.traverse(m => { if (m.isSkinnedMesh && !m.userData.vien) { m.userData.vien = 1; vienMuc(m, (h.vien ?? 0.012) / s); } });
  const dau = goc.getObjectByName('mixamorigHead');
  if (h.sung && dau) { const mat = new THREE.MeshToonMaterial({ color: 0x2a1c14, gradientMap: _grad }); for (const sd of [1, -1]) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.035 / s * 1.0, 0.24 / s, 8), mat); c.position.set(sd * 0.06 / s, 0.14 / s, -0.01 / s); c.rotation.set(-0.5, 0, -sd * 0.45); dau.add(c); } }
  let den = null; if (h.mat && dau) { den = new THREE.PointLight(h.mat, 0.8, 2.5, 1.6); den.userData.khongTinh = 1; den.position.set(0, 0.08 / s, 0.1 / s); dau.add(den); }
  // động tác: lịch [[t, tên, {lap, toc, tron}]] (+ đi theo đường)
  const mixer = new THREE.AnimationMixer(goc), lich = (h.dong_tac || [[0, 'tho']]).map(x => [x[0], tenClip(x[1]), x[2] || {}]); const D = h.duong;
  if (D) { lich.push(...D.slice(0, -1).map((q, i) => [q[0], Math.hypot(D[i + 1][1] - q[1], D[i + 1][2] - q[2]) / Math.max(D[i + 1][0] - q[0], 1e-3) > 2.4 ? 'standard_run' : 'standard_walk', { lap: true }])); lich.sort((a, b) => a[0] - b[0]); }
  const AC = {}; for (const [, id] of lich) { const c = await napClip(id); if (!c || AC[id]) continue; const cl = c.clone(); cl.tracks = cl.tracks.filter(t => !(t.name.endsWith('.position') && !/Hips/.test(t.name))); // giữ tịnh tiến hông
    for (const t of cl.tracks) if (/Hips\.position$/.test(t.name)) { const v = t.values, x0 = v[0], z0 = v[2]; for (let i = 0; i < v.length; i += 3) { v[i] = x0; v[i + 2] = z0; } } // tại chỗ (gốc do đường/ shot dẫn)
    const a = mixer.clipAction(cl); a.play(); a.weight = 0; AC[id] = { a, dai: cl.duration }; }
  k.capNhat.push(t => { let i = 0; for (let j = 0; j < lich.length; j++) if (lich[j][0] <= t) i = j; const [t0, id, o] = lich[i], pv = lich[i - 1];
    const w = pv ? clamp((t - t0) / (o.tron ?? 0.3)) : 1; for (const x of Object.values(AC)) x.a.weight = 0;
    const dat = (q, tt, ww) => { const A = AC[q[1]]; if (!A) return; const u = (tt - q[0]) * (q[2].toc ?? 1); A.a.time = (q[2].lap ?? true) ? u % A.dai : Math.min(u, A.dai - 1e-3); A.a.weight += ww; };
    dat(lich[i], t, w); if (pv && w < 1) dat(pv, t, 1 - w); mixer.update(0);
    let P = V3(h.vi || [0, 0, 0]), hg = deg(h.huong || 0); if (D) { let a = D[0], b = D[D.length - 1]; for (let j = 0; j < D.length - 1; j++) if (t >= D[j][0] && t <= D[j + 1][0]) { a = D[j]; b = D[j + 1]; }
      const u = clamp((t - a[0]) / Math.max(b[0] - a[0], 1e-3)); P = V(a[1] + (b[1] - a[1]) * u, 0, a[2] + (b[2] - a[2]) * u); if (Math.hypot(b[1] - a[1], b[2] - a[2]) > 1e-3) hg = Math.atan2(b[1] - a[1], b[2] - a[2]); }
    nhom.position.copy(P); nhom.rotation.y = hg; if (den) den.intensity = 0.8 + 0.2 * Math.sin(t * 7); });
  return nhom;
}
