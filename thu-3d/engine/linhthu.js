// LinhThu (phim-canh-danh 03/01/2027): THÚ TRIỆU HỒI bằng NĂNG LƯỢNG — chủ dự án: "để ý mấy con thú triệu hồi… nó đẹp ở mấy cái đó".
// Không khối đặc: thân bán trong suốt tự phát sáng theo màu công pháp (lõi sáng + viền fresnel + vân chảy bên trong + vảy mờ), râu/ bờm/ vây bằng dải hạt,
// mắt rực, tự chiếu sáng cảnh; thành hình từ hạt (tan vào từ đầu tới đuôi), gầm có vòng sóng âm, tan biến thành bụi sáng.
//
// 1) "linh-long" (rồng/ giao long khí): {mau, co, dai (m thân), r (bán kính thân), duong: [[t,x,y,z]…] (đường đầu rồng, thời gian cảnh),
//     tu, hien (giây thành hình, 1.2), tu_nv: "id" (chui ra từ thân người này), gam: [t…] (gầm: há hàm + vòng sóng âm), tan: t, tan_dai: 0.9,
//     xuyen: [t0, t1] (thân trong hơn — hồn/ đòn xuyên qua), den: true/ false (đèn màu rọi cảnh, mặc định có)}
// 2) "dam-hon" (du hồn chỉ có cái đầu, khói xám): {tu, den, tu_vi: [x,y,z] (nguồn, vd mặt cờ), dich: [x,y,z] | "nv:id" | "long:<chỉ số hu>", n, toc, xuyen: true (bay xuyên qua rồi ra phía sau), mau}
// 3) Pháp tướng khổng lồ sau lưng: dùng nhân vật phụ `"hon": [r,g,b], "hon_mo": 0.3, "co": 5` đứng sau người (xem canh-danh.md) + `cot-sang` xuyên qua.
import { THREE, V, clamp, hash } from './core.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

// ĐẦU RỒNG THẬT (chủ dự án 03/01: "đầu rồng như thổi bóng bay" → không tự nặn sinh vật phức tạp bằng khối): đầu cắt từ mô hình rồng Trung Hoa CC0
// (Mint free library, tai-ve/sinh-vat/GIAY-PHEP.md) bằng `python thu-3d/tai_sinh_vat.py` → dau-rong.glb (gáy ở gốc, mõm +Z dài 1, lưới "dau" + "ham").
// Thiếu tệp → đầu khối tạm + cảnh báo KIEM: KHÔNG quay cận đầu rồng (dùng góc xa/ bóng trong mây).
let DAU_RONG = null, MUOI = null;
export async function napLinhThu(S) {
  if (!MUOI && (S.hu || []).some(h => h.loai === 'muoi-mau')) { // muỗi máu: mô hình muỗi CC0 (Mint) nguyên con
    try { const g = await new GLTFLoader().loadAsync('/tai-ve/sinh-vat/mosquito.glb'); g.scene.traverse(o => { if (o.isMesh && !MUOI) MUOI = { geo: o.geometry, map: o.material.map }; }); }
    catch (e) { console.warn('KIEM ' + S.ma + ': thiếu tai-ve/sinh-vat/mosquito.glb (chạy python thu-3d/tai_sinh_vat.py) → bỏ muỗi máu', e.message); } }
  if (DAU_RONG || !(S.hu || []).some(h => h.loai === 'linh-long')) return;
  try { const g = await new GLTFLoader().loadAsync('/tai-ve/sinh-vat/dau-rong.glb'); const m = {}; g.scene.traverse(o => { if (o.isMesh) m[o.name] = o; });
    if (!m.dau) throw new Error('thiếu lưới dau'); DAU_RONG = { dau: m.dau.geometry, ham: m.ham?.geometry, map: m.dau.material.map, vl: m.dau.material }; }
  catch (e) { console.warn('KIEM ' + S.ma + ': thiếu tai-ve/sinh-vat/dau-rong.glb (chạy python thu-3d/tai_sinh_vat.py) → đầu rồng khối tạm, KHÔNG quay cận đầu', e.message); }
}
// vân năng lượng phủ lên hình đầu thật: giữ màu/ vân mô hình (sừng vàng, bờm trắng, vảy) pha màu công pháp, viền fresnel rực, vân chảy nhẹ; gần đặc để cận đọc rõ
function vatLieuDau(mat, map) {
  const u = mat.uniforms; return new THREE.ShaderMaterial({ transparent: true, depthWrite: true, side: THREE.DoubleSide,
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation,
    uniforms: { t: u.t, mau: u.mau, hien: u.hien, tan: u.tan, trong: u.trong, map: { value: map } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; varying vec3 vP; void main(){ vUv = uv; vP = position; vec4 w = modelMatrix * vec4(position,1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; varying vec3 vP; uniform float t, hien, tan, trong; uniform vec3 mau; uniform sampler2D map;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){
        float nz = n2(vP.zy * 14.); if (nz > hien * 6.) discard; if (nz < tan) discard;   // thành hình lấm tấm (đầu hiện trước thân), tan biến
        vec3 N = normalize(vN); if (!gl_FrontFacing) N = -N; vec3 tx = texture2D(map, vUv).rgb; float lum = dot(tx, vec3(0.3, 0.59, 0.11));
        float fr = pow(1. - abs(dot(N, normalize(vV))), 2.);
        float lam = 0.5 + 0.5 * max(dot(N, normalize(vec3(0.3, 0.85, 0.35))), 0.);
        float chay = 0.5 + 0.5 * sin(vP.z * 22. - t * 6. + n2(vP.xy * 9. + t) * 4.);
        vec3 c = mix(tx * lam * 1.2, mau * (0.45 + 1.1 * lum) * lam, 0.55) + mau * fr * 1.1 + vec3(pow(fr, 5.) * 0.6) + mau * chay * 0.1;
        float sung = smoothstep(0.5, 0.72, vP.y); c = mix(c, mix(mau, vec3(1., 0.92, 0.7), 0.5) * (0.85 + 0.4 * lam) + mau * fr, sung * 0.65); // sừng hươu: texture gốc tối → ánh vàng năng lượng cho đọc rõ trên trời
        float a = clamp(0.9 + 0.1 * fr, 0., 1.) * trong * (1. - tan); gl_FragColor = vec4(c * a, a); }` });
}

const MAU = { tim: [0.72, 0.35, 1.0], lam: [0.3, 0.6, 1.0], luc: [0.3, 1.0, 0.55], vang: [1.0, 0.78, 0.3], do: [1.0, 0.3, 0.22], trang: [0.9, 0.95, 1.0], den: [0.35, 0.2, 0.5], lua: [1.0, 0.5, 0.15] };
const mau = m => (Array.isArray(m) ? m : MAU[m] || MAU.tim);

// ---------- vật liệu năng lượng ----------
function vatLieu(M) {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, // alpha nhân sẵn: vừa che nền (đọc rõ giữa trời sáng) vừa cộng sáng
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation,
    uniforms: { dac: { value: 0.62 }, t: { value: 0 }, mau: { value: new THREE.Vector3(...M) }, hien: { value: 1 }, tan: { value: 0 }, trong: { value: 1 } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position,1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; uniform float t, hien, tan, trong, dac; uniform vec3 mau;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){
        float s = vUv.x; float nz = n2(vec2(s * 60., vUv.y * 8.));
        if (s > hien + nz * 0.08 - 0.04) discard;                                   // thành hình từ đầu → đuôi
        if (nz < tan) discard;                                                       // tan biến lấm tấm
        float fr = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.2);           // viền fresnel
        float chay = 0.5 + 0.5 * sin(s * 46. - t * 7. + n2(vec2(s * 12. - t * 2., vUv.y * 4.)) * 6.); // vân năng lượng chảy dọc thân
        // vảy cá chép: hàng so le, mỗi vảy là cung tròn có viền sáng + lòng đậm dần về gốc (thay lưới kẻ ô cũ — nhìn như lưới thép)
        vec2 g = vec2(s * 64., vUv.y * 9.); g.x += mod(floor(g.y), 2.) * 0.5; vec2 f = fract(g) - vec2(0.5, 0.); float d = length(f * vec2(1., 1.25));
        float vay = smoothstep(0.36, 0.46, d) * (1. - smoothstep(0.46, 0.6, d)) * 0.7; float long_ = 0.5 + 0.75 * (1. - clamp(d * 1.5, 0., 1.));
        float bung = smoothstep(-0.02, -0.42, vN.y) * step(0.001, s);                // bụng (mặt hướng xuống): tấm vảy ngang màu vàng kim
        float tam = smoothstep(0.78, 0.95, fract(s * 52.));
        float mep = smoothstep(hien - 0.06, hien, s) * 1.5;                          // mép đang thành hình sáng rực
        vec3 c = mix(mau * 0.6, mix(mau, vec3(1.), 0.3), fr) * long_ + mau * chay * 0.35 + mix(mau, vec3(1.), 0.4) * vay + vec3(mep);
        c = mix(c, mix(mau, vec3(1., 0.86, 0.5), 0.6) * (0.75 + 0.3 * chay) * (1. - 0.3 * tam), bung * 0.9);
        float a = (0.16 + 0.75 * fr + 0.2 * chay + vay * 0.6 + mep + bung * 0.35) * trong * (1. - tan);
        float che = clamp(dac + 0.3 * fr, 0., 1.) * trong * (1. - tan); gl_FragColor = vec4(c * a + mau * 0.32 * che * (0.55 + 0.45 * abs(vN.y)), che); }` });
}

// ---------- đường đầu rồng: Catmull-Rom qua các mốc [t,x,y,z] ----------
function diemDuong(D, t) {
  if (t <= D[0][0]) return V(D[0][1], D[0][2], D[0][3]); const n = D.length - 1; if (t >= D[n][0]) return V(D[n][1], D[n][2], D[n][3]);
  let i = 0; while (i < n - 1 && t > D[i + 1][0]) i++; const u = (t - D[i][0]) / Math.max(1e-4, D[i + 1][0] - D[i][0]);
  const P = k => D[Math.max(0, Math.min(n, k))]; const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2); const r = [];
  for (let k = 1; k <= 3; k++) r.push(0.5 * (2 * p1[k] + (-p0[k] + p2[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * u * u * u));
  return V(...r);
}

export function linhLong(k, ctx, o) {
  const M = mau(o.mau), co = o.co ?? 1, DAI = (o.dai ?? 14) * co, R0 = (o.r ?? 0.45) * co, NS = 72, NR = 12, D = o.duong;
  if (!Array.isArray(D) || D.length < 2) return;
  const mat = vatLieu(M); const geo = new THREE.BufferGeometry(); const pos = new Float32Array(NS * NR * 3), nor = new Float32Array(NS * NR * 3), uv = new Float32Array(NS * NR * 2), idx = [];
  for (let i = 0; i < NS; i++) for (let j = 0; j < NR; j++) { uv[(i * NR + j) * 2] = i / (NS - 1); uv[(i * NR + j) * 2 + 1] = j / NR; if (i < NS - 1) { const a = i * NR + j, b = i * NR + (j + 1) % NR, c = a + NR, d = b + NR; idx.push(a, c, b, b, c, d); } }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(idx);
  const than = new THREE.Mesh(geo, mat); than.frustumCulled = false; than.renderOrder = 6; than.userData.khongTinh = 1; k.scene.add(than);
  // đầu: sọ + mõm + hàm dưới + hai sừng + bờm gáy — cùng vật liệu năng lượng (uv.x = 0 → luôn hiện cùng đầu)
  const dau = new THREE.Group(); k.scene.add(dau); const mk = (g, p, r, s) => { const uvA = g.attributes.uv; for (let q = 0; q < uvA.count; q++) uvA.setX(q, 0.001); const m = new THREE.Mesh(g, mat); m.position.set(...p); if (r) m.rotation.set(...r); if (s) m.scale.set(...s); m.renderOrder = 6; m.userData.khongTinh = 1; dau.add(m); return m; };
  const S = R0 * 1.45; // đầu hơi to hơn thân
  const DR = DAU_RONG, HS = S * 2.6; // đầu thật: dài gáy→mõm = 2,6 S (≈ đầu khối cũ)
  const ong = (P, r0, r1, n = 14) => { const c = new THREE.CatmullRomCurve3(P.map(q => V(q[0] * S, q[1] * S, q[2] * S))), g = new THREE.TubeGeometry(c, n, 1, 8, false), a = g.attributes.position, q = V(), e = V(); // ống thuôn: sừng, bờm
    for (let v = 0; v < a.count; v++) { const u = Math.floor(v / 9) / n; c.getPointAt(Math.min(1, u), e); q.fromBufferAttribute(a, v).sub(e).multiplyScalar((r0 + (r1 - r0) * u) * S).add(e); a.setXYZ(v, q.x, q.y, q.z); } return g; };
  const ham = new THREE.Group(); dau.add(ham); const mh = (g, p, r, s) => { const m = mk(g, p, r, s); ham.add(m); return m; };
  let VLD = null, VIEN = null;
  if (DR) { // chủ dự án "QUAN TRỌNG ĐẦU RỒNG": giữ nguyên vật liệu mô hình (vân màu + normal map vảy, ánh sáng cảnh) — chỉ pha nhẹ màu công pháp + tự phát sáng theo vân + viền năng lượng (lớp phủ 55% cũ làm mất chi tiết, trông như bóng bay)
    VLD = DR.vl.clone(); VLD.metalness = 0.05; VLD.metalnessMap = null; VLD.roughness = 0.55;
    VLD.emissive = new THREE.Color(...M); VLD.emissiveMap = DR.map; VLD.emissiveIntensity = 0.35; VLD.transparent = true; VLD.side = THREE.DoubleSide; VLD.color = new THREE.Color(1, 1, 1);
    VLD.onBeforeCompile = sh => { sh.uniforms.mauT = mat.uniforms.mau; sh.fragmentShader = 'uniform vec3 mauT;\n' + sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n  { float l = dot(diffuseColor.rgb, vec3(0.3, 0.59, 0.11)); vec3 c0 = diffuseColor.rgb; float vang = smoothstep(0.24, 0.4, c0.g / (c0.r + 0.01)) * smoothstep(0.08, 0.2, c0.r - c0.b); vec3 nhuom = mix(mauT * (0.25 + 1.7 * l), vec3(0.95 + 0.1 * l), smoothstep(0.5, 0.8, l) * 0.8); nhuom = mix(nhuom, mix(vec3(1.0, 0.8, 0.42), mauT, 0.25) * (0.5 + 0.9 * l), vang); diffuseColor.rgb = mix(c0, nhuom, 0.85); }'); }; // nhuộm vân theo màu công pháp, giữ sáng tối (vảy/ nếp) — bờm sáng vẫn gần trắng
    VIEN = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { mau: mat.uniforms.mau, a: { value: 1 }, t: mat.uniforms.t },
      vertexShader: 'varying vec3 vN; varying vec3 vV; varying vec3 vP; void main(){ vP = position; vec4 w = modelMatrix * vec4(position, 1.); vN = normalize(mat3(modelMatrix) * normal); vV = normalize(cameraPosition - w.xyz); gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: 'varying vec3 vN; varying vec3 vV; varying vec3 vP; uniform vec3 mau; uniform float a, t; void main(){ float fr = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.6); float chay = 0.75 + 0.25 * sin(vP.z * 20. - t * 5.); gl_FragColor = vec4(mix(mau, vec3(1.), 0.25) * fr * 1.3 * chay * a, 1.); }' });
    const lop = (geo, cha) => { const g0 = new THREE.Mesh(geo, VLD); g0.scale.setScalar(HS); g0.renderOrder = 7; g0.userData.khongTinh = 1; cha.add(g0); const g1 = new THREE.Mesh(geo, VIEN); g1.scale.setScalar(HS); g1.renderOrder = 8; g1.userData.khongTinh = 1; cha.add(g1); };
    lop(DR.dau, dau); if (DR.ham) { lop(DR.ham, ham); ham.position.set(0, -0.02 * HS, 0.35 * HS); } }
  else {
  mk(new THREE.SphereGeometry(S, 24, 16), [0, 0, 0], null, [0.92, 0.78, 1.15]); // sọ
  mk(new THREE.SphereGeometry(S, 24, 16), [0, -S * 0.08, S * 1.35], null, [0.55, 0.4, 1.2]); // mõm
  mk(new THREE.SphereGeometry(S * 0.23, 14, 10), [0, S * 0.2, S * 2.25], null, [1.5, 0.8, 0.9]); // chóp mũi
  for (const sx of [-1, 1]) {
    mk(new THREE.SphereGeometry(S * 0.36, 12, 8), [sx * S * 0.5, S * 0.48, S * 0.6], [0.35, 0, sx * -0.4], [0.9, 0.45, 1.6]); // gờ mày
    mk(ong([[sx * 0.4, 0.6, -0.1], [sx * 0.75, 1.25, -0.9], [sx * 0.95, 1.45, -1.9], [sx * 0.85, 1.9, -2.8]], 0.17, 0.02), [0, 0, 0]); // sừng cong
    mk(ong([[sx * 0.78, 1.28, -1.0], [sx * 1.2, 1.75, -1.2], [sx * 1.45, 2.2, -1.7]], 0.09, 0.01, 8), [0, 0, 0]); // nhánh sừng
    for (let b = 0; b < 5; b++) mk(ong([[sx * 0.75, 0.3 - b * 0.22, -0.35], [sx * (1.35 - b * 0.06), 0.45 - b * 0.34, -1.2], [sx * (1.5 - b * 0.1), 0.35 - b * 0.42, -2.3 + b * 0.12]], 0.15, 0.01, 8), [0, 0, 0]); // bờm má
    for (let q = 0; q < 4; q++) mk(new THREE.ConeGeometry(S * (q === 3 ? 0.1 : 0.065), S * (q === 3 ? 0.42 : 0.24), 6), [sx * S * (0.44 - q * 0.05), -S * 0.42, S * (1.1 + q * 0.34)], [Math.PI, 0, 0]); // răng trên
  }
  ham.position.set(0, -S * 0.42, S * 0.3);
  mh(new THREE.SphereGeometry(S, 20, 12), [0, -S * 0.08, S * 0.95], null, [0.46, 0.2, 1.05]); // hàm dưới
  for (const sx of [-1, 1]) for (let q = 0; q < 3; q++) mh(new THREE.ConeGeometry(S * 0.06, S * 0.24, 6), [sx * S * (0.36 - q * 0.04), S * 0.16, S * (0.9 + q * 0.34)]);
  mh(ong([[0, -0.2, 1.5], [0, -0.65, 1.4], [0, -1.15, 0.95]], 0.14, 0.01, 8), [0, 0, 0]); // râu cằm
  } // hết đầu khối tạm
  const RAU = DR ? [-1, 1].map(sx => { const m = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: new THREE.Color(...M).lerp(new THREE.Color(1, 1, 1), 0.45), transparent: true, opacity: 0.9, depthWrite: false })); m.renderOrder = 7; m.userData.khongTinh = 1; m.userData.sx = sx; dau.add(m); return m; }) : [];
  const rauMoi = (m, t) => { const sx = m.userData.sx, P = []; for (let i = 0; i <= 20; i++) { const u = i / 20; // râu long: từ mép mõm trên vươn ra hai bên rồi trôi về sau, uốn sóng mềm
      P.push(V((0.04 + sx * (0.07 + 0.6 * u + 0.14 * Math.sin(u * 5 - t * 3))) * HS, (0.12 + 0.05 * Math.sin(u * 3) - 0.3 * u + 0.1 * Math.sin(u * 7 - t * 4 + sx)) * HS, (0.86 - 1.6 * u) * HS)); } // mọc từ lỗ mũi
    m.geometry.dispose(); m.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), 40, 0.02 * HS, 5, false);
    const r = m.geometry.attributes.position, c = new THREE.CatmullRomCurve3(P), q = V(), e = V(); for (let v = 0; v < r.count; v++) { const u = Math.floor(v / 6) / 40; c.getPointAt(Math.min(1, u), e); q.fromBufferAttribute(r, v).sub(e).multiplyScalar(1 - 0.85 * u).add(e); r.setXYZ(v, q.x, q.y, q.z); } }; // thuôn nhọn
  const MAT_DAU = DR ? [[-0.09, 0.22, 0.66], [0.17, 0.22, 0.66]].map(q => V(q[0] * HS, q[1] * HS, q[2] * HS)) : [-1, 1].map(sx => V(sx * S * 0.56, S * 0.3, S * 0.85)); // mắt (hệ đầu)
  const MIENG = DR ? V(0.04 * HS, 0.0, 0.9 * HS) : V(0, -S * 0.2, S * 2.4);
  // vây lưng răng cưa chạy dọc sống
  const vg = new THREE.BufferGeometry(), vp = new Float32Array(NS * 6), vn = new Float32Array(NS * 6), vu = new Float32Array(NS * 4), vi = [];
  for (let i = 0; i < NS; i++) { vu[i * 4] = vu[i * 4 + 2] = i / (NS - 1); vu[i * 4 + 3] = 1; if (i < NS - 1) vi.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
  vg.setAttribute('position', new THREE.BufferAttribute(vp, 3)); vg.setAttribute('normal', new THREE.BufferAttribute(vn, 3)); vg.setAttribute('uv', new THREE.BufferAttribute(vu, 2)); vg.setIndex(vi);
  const vay = new THREE.Mesh(vg, mat); vay.frustumCulled = false; vay.renderOrder = 6; vay.userData.khongTinh = 1; k.scene.add(vay); const lung = V(), tt3 = V();
  const den = o.den !== false ? new THREE.PointLight(new THREE.Color(...M), 0, 14 * co, 1.5) : null; if (den) { den.userData.khongTinh = 1; k.scene.add(den); }
  const tu = o.tu ?? D[0][0], HIEN = o.hien ?? 1.2, tanT = o.tan, TAN = o.tan_dai ?? 0.9;
  const sp = V(), up = V(0, 1, 0), tmp = V(), tmp2 = V(); const bodyPts = [];
  k.capNhat.push((t, frame) => {
    const on = t >= tu && !(tanT != null && t > tanT + TAN); than.visible = dau.visible = vay.visible = on; if (den) den.intensity = 0; if (!on) return;
    const hienK = clamp((t - tu) / HIEN), tanK = tanT != null ? clamp((t - tanT) / TAN) : 0, xuyen = o.xuyen && t >= o.xuyen[0] && t <= o.xuyen[1] ? 0.45 : 1;
    mat.uniforms.t.value = t; mat.uniforms.hien.value = hienK * 1.08; mat.uniforms.tan.value = tanK; mat.uniforms.trong.value = xuyen;
    // thân: lần ngược đường đầu theo độ dài cung; đường chưa đủ dài (rồng đứng/ vừa ra) → nối tiếp bằng đường cuộn uốn lượn
    bodyPts.length = 0; const H = diemDuong(D, t); bodyPts.push(H.clone()); let L = 0, last = H.clone(), tt = t;
    for (let j = 0; j < 400 && L < DAI; j++) { tt -= 0.02; const P = diemDuong(D, tt); const dl = P.distanceTo(last); if (dl > 0.05 * co) { L += dl; bodyPts.push(P.clone()); last = P; } if (tt < D[0][0] - 0.01) break; }
    if (L < DAI) { const dir = bodyPts.length > 1 ? bodyPts[bodyPts.length - 1].clone().sub(bodyPts[bodyPts.length - 2]).normalize() : V(0, -1, 0.3).normalize(); let p = bodyPts[bodyPts.length - 1].clone(); const sideA = V().crossVectors(dir, up).normalize(); if (sideA.lengthSq() < 0.01) sideA.set(1, 0, 0);
      const ra = o.tu_nv && ctx.nv[o.tu_nv] ? ctx.nv[o.tu_nv].diem('nguc') : null; // chui ra từ thân người: đuôi rút về ngực người đó
      while (L < DAI) { const st = 0.35 * co; const w = Math.sin(L / (2.2 * co) - t * 2.5) * 0.9; p = p.clone().addScaledVector(dir, st * 0.8).addScaledVector(sideA, w * st * 0.6); if (ra) p.lerp(ra, 0.18); L += st; bodyPts.push(p); if (bodyPts.length > 240) break; } }
    const curve = new THREE.CatmullRomCurve3(bodyPts.length > 3 ? bodyPts : [H, H.clone().add(V(0, -1, 0)), H.clone().add(V(0, -2, 0)), H.clone().add(V(0, -3, 0))]);
    const fr = curve.computeFrenetFrames(NS - 1, false);
    for (let i = 0; i < NS; i++) { const s = i / (NS - 1); curve.getPointAt(s, sp); const nn = fr.normals[i], bb = fr.binormals[i];
      const gon = Math.sin(s * 14 - t * 5) * 0.08 * R0; const rr = R0 * (s < 0.08 ? 0.75 + 3 * s : Math.pow(1 - s, 0.55) * (1.02 + 0.08 * Math.sin(s * 30))) + gon; // thuôn đuôi, phồng nhẹ theo nhịp
      for (let j = 0; j < NR; j++) { const a = j / NR * Math.PI * 2, cs = Math.cos(a), sn = Math.sin(a); const q = (i * NR + j) * 3;
        tmp.set(nn.x * cs + bb.x * sn, nn.y * cs + bb.y * sn, nn.z * cs + bb.z * sn); pos[q] = sp.x + tmp.x * rr; pos[q + 1] = sp.y + tmp.y * rr; pos[q + 2] = sp.z + tmp.z * rr; nor[q] = tmp.x; nor[q + 1] = tmp.y; nor[q + 2] = tmp.z; }
      curve.getTangentAt(s, tt3); lung.copy(up).addScaledVector(tt3, -up.dot(tt3)); if (lung.lengthSq() < 0.02) lung.copy(nn); lung.normalize(); const cao = R0 * (i % 3 === 0 ? 1.0 : 0.3) * Math.min(1, s * 12) * Math.pow(1 - s, 0.4), v = i * 6; // gai vây nghiêng ra sau
      vp[v] = sp.x + lung.x * rr * 0.9; vp[v + 1] = sp.y + lung.y * rr * 0.9; vp[v + 2] = sp.z + lung.z * rr * 0.9; vp[v + 3] = vp[v] + lung.x * cao + tt3.x * cao * 0.7; vp[v + 4] = vp[v + 1] + lung.y * cao + tt3.y * cao * 0.7; vp[v + 5] = vp[v + 2] + lung.z * cao + tt3.z * cao * 0.7; for (let q = 0; q < 2; q++) { vn[v + q * 3] = lung.x; vn[v + q * 3 + 1] = lung.y; vn[v + q * 3 + 2] = lung.z; } }
    vg.attributes.position.needsUpdate = true; vg.attributes.normal.needsUpdate = true;
    geo.attributes.position.needsUpdate = true; geo.attributes.normal.needsUpdate = true; geo.computeBoundingSphere();
    // đầu theo hướng tiếp tuyến
    const tg = curve.getTangentAt(0.001, tmp2).negate(); dau.position.copy(H); dau.lookAt(H.clone().add(tg)); dau.scale.setScalar(clamp(hienK * 3, 0.01, 1) * (1 - tanK * 0.3));
    const gam = (o.gam || []).map(g => t - g).filter(x => x >= 0 && x < 1.2)[0]; for (const m of RAU) rauMoi(m, t); if (VLD) { const op = clamp(hienK * 3) * (1 - tanK) * (xuyen < 1 ? 0.55 : 1); VLD.opacity = op; VLD.depthWrite = op > 0.95; VIEN.uniforms.a.value = op; } ham.rotation.x = (DR ? 0.02 : 0.15) + (gam != null ? (DR ? 0.42 : 0.55) * Math.sin(Math.PI * Math.min(1, gam / 1.0)) : 0.05 * Math.sin(t * 2));
    if (den) { den.position.copy(H); den.intensity = (2.5 + 1.5 * Math.sin(t * 4)) * hienK * (1 - tanK) * co; }
    const vis = hienK * (1 - tanK);
    // mắt rực
    for (const q of MAT_DAU) { const e = q.clone().applyMatrix4(dau.matrixWorld); k.FX.emit(e, (DR ? 0.12 : 0.22) * co, [1, 1, 1], vis); k.FX.emit(e, (DR ? 0.35 : 0.7) * co, M, 0.5 * vis); }
    // râu (hai dải hạt từ mõm, uốn theo thân lệch ra hai bên) + bờm/ vây lưng (hạt bốc theo gió linh lực)
    for (const sx of [-1, 1]) for (let j = 0; j < 26; j++) { const s = j / 26 * 0.22; curve.getPointAt(Math.min(1, s), sp); const fi = Math.min(NS - 1, Math.round(s * (NS - 1))); const off = fr.binormals[fi].clone().multiplyScalar(sx * (R0 * 1.2 + s * 6 * co) ).addScaledVector(fr.normals[fi], Math.sin(s * 30 - t * 6) * 0.3 * co);
      k.FX.emit(sp.clone().add(off), 0.07 * co * (1 - j / 26), j % 3 ? M : [1, 1, 1], 0.8 * vis * (1 - j / 30)); }
    for (let j = 0; j < 70; j++) { const s = 0.03 + j / 70 * 0.8; if (s > hienK) break; curve.getPointAt(s, sp); const fi = Math.min(NS - 1, Math.round(s * (NS - 1))); const ph = (t * 1.5 + hash(j, 3)) % 1;
      const p = sp.clone().addScaledVector(fr.normals[fi], R0 * (1 + ph * 1.4)).addScaledVector(fr.binormals[fi], Math.sin(t * 3 + j) * 0.15 * co); k.FX.emit(p, (0.09 + 0.06 * hash(j, 4)) * co * (1 - ph), M, 0.7 * vis * (1 - ph)); }
    // thành hình: linh khí hút về thân (từ người triệu hồi nếu có)
    if (hienK < 1) { const src = o.tu_nv && ctx.nv[o.tu_nv] ? ctx.nv[o.tu_nv].diem('nguc') : H; for (let j = 0; j < 80; j++) { const s = hash(j, 5) * hienK; curve.getPointAt(s, sp); const ph = (t * 2 + hash(j, 6)) % 1; k.FX.emit(src.clone().lerp(sp, ph), 0.08 * co, M, 0.8 * (1 - ph * 0.5)); } }
    // gầm: vòng sóng âm từ miệng toả ra phía trước
    if (gam != null) { const f = tg.clone().normalize(); const a1 = V().crossVectors(f, up).normalize(), a2 = V().crossVectors(a1, f).normalize(); const mieng = MIENG.clone().applyMatrix4(dau.matrixWorld);
      for (let w = 0; w < 3; w++) { const x = gam * 2.2 - w * 0.35; if (x < 0 || x > 1.6) continue; const rr = (0.5 + x * 4) * co; for (let j = 0; j < 48; j++) { const a = j / 48 * 6.283; k.FX.emit(mieng.clone().addScaledVector(f, x * 6 * co).addScaledVector(a1, Math.cos(a) * rr).addScaledVector(a2, Math.sin(a) * rr), 0.12 * co, j % 2 ? M : [1, 1, 1], 0.6 * (1 - x / 1.6)); } } }
    // tan biến thành bụi sáng bay lên
    if (tanK > 0) for (let j = 0; j < 140; j++) { const s = hash(j, 7); curve.getPointAt(s, sp); const ph = tanK; k.FX.emit(sp.clone().add(V((hash(j, 8) - 0.5) * 2, ph * 2.5 * hash(j, 9), (hash(j, 10) - 0.5) * 2).multiplyScalar(co)), 0.07 * co, M, 0.9 * (1 - ph)); }
  });
}

// ---------- đàn du hồn (đầu người khói xám, đuôi khói, mắt tối) ----------
export function damHon(k, ctx, o, HU) {
  const N = o.n ?? 240, M = mau(o.mau || [0.75, 0.78, 0.82]), tu = o.tu ?? 0, den = o.den ?? tu + 4, toc = o.toc ?? 1.0;
  const src = V(...(o.tu_vi || [0, 2, 0]));
  k.capNhat.push(t => { if (t < tu || t > den + 1.5) return; const mo = Math.min(1, (t - tu) / 0.4) * (t > den ? Math.max(0, 1 - (t - den) / 1.5) : 1);
    let dst = null; if (typeof o.dich === 'string' && o.dich.startsWith('nv:')) dst = ctx.nv[o.dich.slice(3)]?.diem('nguc'); else if (Array.isArray(o.dich)) dst = V(...o.dich); if (!dst) dst = src.clone().add(V(8, 0, 0));
    const dir = dst.clone().sub(src); const L = dir.length(); dir.normalize(); const a1 = V().crossVectors(dir, V(0, 1, 0)).normalize(), a2 = V().crossVectors(a1, dir).normalize();
    for (let i = 0; i < N; i++) { const bd = tu + hash(i, 1) * Math.max(0.2, den - tu - 1.2); if (t < bd) continue; let ph = (t - bd) * toc * (0.7 + 0.6 * hash(i, 2)) / 1.6; if (!o.xuyen && ph > 1) ph = 1 + (ph - 1) * 0.15; if (ph > 2.2) continue;
      const lan = (0.6 + 1.6 * hash(i, 3)) * Math.sin(Math.PI * Math.min(1, ph)) * (o.r ?? 1.5); const g = hash(i, 4) * 6.283 + t * (hash(i, 5) - 0.5) * 2;
      const p = src.clone().addScaledVector(dir, ph * L).addScaledVector(a1, Math.cos(g) * lan).addScaledVector(a2, Math.sin(g) * lan * 0.7);
      const s = 0.16 + 0.08 * hash(i, 6); k.DUST.emit(p, s, M, 0.7 * mo); // đầu khói
      const e = V().crossVectors(V(0, 1, 0), dir).normalize().multiplyScalar(s * 0.28); k.DUST.emit(p.clone().add(e).add(V(0, s * 0.1, 0)).addScaledVector(dir, s * 0.3), s * 0.18, [0.05, 0.04, 0.06], 0.9 * mo); k.DUST.emit(p.clone().sub(e).add(V(0, s * 0.1, 0)).addScaledVector(dir, s * 0.3), s * 0.18, [0.05, 0.04, 0.06], 0.9 * mo); // hai hốc mắt tối
      for (let q = 1; q < 6; q++) k.DUST.emit(p.clone().addScaledVector(dir, -q * s * 0.55).add(V(0, Math.sin(t * 6 + i + q) * 0.05, 0)), s * (1 - q / 7) * 0.8, M, 0.35 * mo * (1 - q / 6)); } // đuôi khói
  });
}

// ---------- MUỖI MÁU (T58 S58-71: Đằng Hoá Nguyên cắn lưỡi phun búng máu → hoá một con muỗi to lớn chặn rồng) ----------
// hu: {"loai": "muoi-mau", "tu": t (phun máu), "tu_nv": "id" (miệng người phun) | "tu_vi": [x,y,z], "duong": [[t,x,y,z]…] (đường bay, thời gian cảnh),
//      "co": 3.5 (dài thân m), "mau": [r,g,b] (mặc định đỏ sẫm), "hien": 0.7 (giây tụ thành hình), "tan": t, "tan_dai": 0.6}
// Hình = mô hình muỗi thật CC0 (tai-ve/sinh-vat/mosquito.glb: đầu/ vòi +Z, dài 1,9) phủ shader năng lượng màu máu; cánh mờ đập nhanh; máu phun thành tia rồi tụ lại.
export function muoiMau(k, ctx, o) {
  if (!MUOI || !Array.isArray(o.duong) || o.duong.length < 2) return;
  const M = o.mau || [0.75, 0.04, 0.05], CO = (o.co ?? 3.5) / 1.9, tu = o.tu ?? o.duong[0][0], HIEN = o.hien ?? 0.7, tanT = o.tan, TAN = o.tan_dai ?? 0.6;
  const goc = vatLieu(M), md = vatLieuDau(goc, MUOI.map); const g = new THREE.Group(); k.scene.add(g);
  const than = new THREE.Mesh(MUOI.geo, md); than.scale.setScalar(CO); than.renderOrder = 7; than.userData.khongTinh = 1; g.add(than);
  const cm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { mau: goc.uniforms.mau, a: { value: 0 } },
    vertexShader: 'varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: 'varying vec2 vU; uniform vec3 mau; uniform float a; void main(){ vec2 q = (vU - 0.5) * 2.; float r = length(q * vec2(1., 1.)); float e = smoothstep(1., 0.6, r); gl_FragColor = vec4(mix(mau, vec3(1.), 0.35) * e * a, 1.); }' });
  const canh = [-1, 1].map(sx => { const p = new THREE.Group(); p.position.set(sx * 0.06 * CO, 0.38 * CO, 0.0); g.add(p); const m = new THREE.Mesh(new THREE.PlaneGeometry(0.34 * CO, 0.95 * CO), cm); m.rotation.x = -Math.PI / 2; m.position.set(sx * 0.17 * CO, 0, -0.42 * CO); m.renderOrder = 8; m.userData.khongTinh = 1; p.add(m); p.userData.sx = sx; return p; });
  const nguon = () => o.tu_nv && ctx.nv[o.tu_nv] ? ctx.nv[o.tu_nv].diem('dau') : V(...(o.tu_vi || o.duong[0].slice(1)));
  k.capNhat.push((t, frame) => {
    const on = t >= tu && !(tanT != null && t > tanT + TAN); g.visible = on; if (!on) return;
    const hk = clamp((t - tu) / HIEN), tk = tanT != null ? clamp((t - tanT) / TAN) : 0; goc.uniforms.t.value = t; goc.uniforms.hien.value = hk * hk; goc.uniforms.tan.value = tk;
    const P = diemDuong(o.duong, t), P2 = diemDuong(o.duong, t + 0.05); const rung = V(Math.sin(t * 17) * 0.04, Math.sin(t * 23 + 1) * 0.06, 0).multiplyScalar(CO); // lượn lờ rung rung kiểu muỗi
    g.position.copy(P).add(rung); if (P2.distanceTo(P) > 1e-3) g.lookAt(P2.clone().add(rung)); g.scale.setScalar(0.35 + 0.65 * hk);
    cm.uniforms.a.value = 0.55 * hk * (1 - tk); for (const c of canh) c.rotation.z = c.userData.sx * (0.25 + 0.55 * Math.abs(Math.sin(t * 60 + c.userData.sx))); // cánh đập nhanh (nhoè)
    const src = nguon(); // búng máu phun ra rồi tụ thành con muỗi
    if (hk < 1) for (let j = 0; j < 60; j++) { const ph = (hash(j, 41) + (t - tu) * 1.6) % 1; const q = src.clone().lerp(g.position, Math.min(1, ph + hk * 0.5)).add(V(hash(j, 42) - 0.5, hash(j, 43) - 0.5, hash(j, 44) - 0.5).multiplyScalar((1 - hk) * CO * 0.6)); k.FX.emit(q, 0.06 * CO * (1 - ph * 0.5), M, 0.9 * (1 - hk * 0.6)); }
    for (let j = 0; j < 10; j++) { const ph = (t * 1.2 + hash(j, 45)) % 1; const q = V((hash(j, 46) - 0.5) * 0.5, 0.15 - ph * 0.6, -0.5 * (hash(j, 47))).multiplyScalar(CO).applyMatrix4(g.matrixWorld); k.FX.emit(q, 0.05 * CO, M, 0.7 * (1 - ph) * (1 - tk)); } // giọt máu rỉ
    if (tk > 0) for (let j = 0; j < 90; j++) { const q = V((hash(j, 48) - 0.5) * 1.4, (hash(j, 49) - 0.5) * 0.8, (hash(j, 50) - 0.5) * 1.8).multiplyScalar(CO * (1 + tk)).applyMatrix4(g.matrixWorld); k.FX.emit(q, 0.06 * CO, M, 0.9 * (1 - tk)); } // tan thành sương máu
  });
}
