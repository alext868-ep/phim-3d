// LamDep (phim-my-thuat 02/01/2027, backlog V3): bước chung sau khi dựng bối cảnh — thay "vật giả" khối trơn bằng dạng tự nhiên, mọi bối cảnh cùng đẹp lên, không sửa từng bối cảnh.
//  - Bụi/ tán lá khối cầu/ đa diện trơn màu lá → cụm lá liền gồ ghề (3–5 bướu), dưới sẫm trên sáng, mép lá lởm chởm nhẹ; cùng cỡ, cùng chỗ.
//  - Tắt: "bc": {"lam_dep": false}. Chỉ đụng mesh tĩnh (không instanced/ skinned), không đụng đạo cụ của nhân vật.
import { THREE, hash } from './core.js';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';

const laMau = c => { const h = {}; c.getHSL(h); return h.h > 0.14 && h.h < 0.45 && h.s > 0.18 && h.l < 0.55; }; // xanh lá/ rêu
const DA_DIEN = /^(Icosahedron|Dodecahedron|Octahedron|Sphere)Geometry$/;
function cumBui(r, seed, c) {
  let g = new THREE.IcosahedronGeometry(r, 3); g.deleteAttribute('normal'); g.deleteAttribute('uv'); g = mergeVertices(g, 1e-4);
  const P = g.attributes.position, col = [], A = c.clone().multiplyScalar(0.62), B = c.clone().multiplyScalar(1.08);
  const buou = []; const nb = 3 + Math.floor(hash(seed, 1) * 3); for (let i = 0; i < nb; i++) { const a = hash(seed, 2 + i) * 6.283, e = 0.2 + hash(seed, 9 + i) * 0.9; buou.push(new THREE.Vector3(Math.cos(a) * Math.cos(e), Math.sin(e), Math.sin(a) * Math.cos(e))); }
  const v = new THREE.Vector3();
  for (let i = 0; i < P.count; i++) { v.set(P.getX(i), P.getY(i), P.getZ(i)); const d = v.clone().normalize(); let b = 0; for (const q of buou) b = Math.max(b, Math.pow(Math.max(0, d.dot(q)), 3));
    const nh = 0.06 * Math.sin(d.x * 17 + seed) * Math.sin(d.y * 19 + seed * 2) * Math.sin(d.z * 15 + seed * 3) + 0.035 * Math.sin(d.x * 41 + d.z * 37 + seed); // mép lá lởm chởm nhẹ
    const k = 0.82 + 0.22 * b + nh; v.multiplyScalar(k); v.y *= v.y < 0 ? 0.62 : 1; P.setXYZ(i, v.x, v.y, v.z);
    const h = THREE.MathUtils.clamp((d.y + 1) / 2, 0, 1), m = A.clone().lerp(B, Math.pow(h, 1.3) * (0.8 + 0.4 * b)); const lo = 0.78 + 0.36 * hash(Math.round(d.x * 23) * 7 + Math.round(d.y * 23) * 131 + Math.round(d.z * 23) * 977, seed); m.multiplyScalar(lo); col.push(m.r, m.g, m.b); } // lốm đốm chùm lá
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
}
export function lamDep(k, o = {}) {
  if (o.lam_dep === false) return 0; let n = 0; const ds = [];
  k.scene.traverse(m => { if (!m.isMesh || m.isInstancedMesh || m.isSkinnedMesh || m.userData.lamDep === false || !m.geometry || !DA_DIEN.test(m.geometry.type)) return;
    const mt = Array.isArray(m.material) ? null : m.material; if (!mt || !mt.isMeshToonMaterial || mt.transparent || mt.map || mt.vertexColors || !mt.color || !laMau(mt.color)) return;
    let p = m.parent; while (p) { if (p.userData?.khongLamDep || p.isBone) return; p = p.parent; } ds.push(m); });
  const cache = new Map();
  for (const m of ds) { const pr = m.geometry.parameters || {}; const r = pr.radius ?? 1; const seed = Math.round(m.position.x * 7.3 + m.position.z * 3.1 + r * 11) % 97;
    const key = r.toFixed(3) + ':' + (seed % 6) + ':' + m.material.color.getHexString(); if (!cache.has(key)) cache.set(key, cumBui(r, seed % 6, m.material.color));
    m.geometry = cache.get(key); const mat = m.material.clone(); mat.color.setRGB(1, 1, 1); mat.vertexColors = true; m.material = mat; m.rotation.y += hash(seed, 21) * 6.283; n++;
    for (const c of m.children) if (c.material?.side === THREE.BackSide) c.geometry = m.geometry; } // viền mực (vỏ ngược) theo hình mới
  return n;
}
