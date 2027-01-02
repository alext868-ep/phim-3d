// HieuUng3 (phim-my-thuat): hiệu ứng tiên hiệp dựng bằng shader, sáng HDR (>1) để bloom toả đẹp.
//  phap-tran  {vi, co, mau, tu, den, xoay, dung:[hx,hz] (dựng đứng quay về hướng), nv (bám chân nhân vật)} — pháp trận vòng chữ phù văn xoay, mở/ đóng mềm
//  kiem-khi   {a, b, tu, den, mau, rong, cong} — kiếm khí: dải sáng lõi trắng + viền màu, đuôi mờ dần, cong nhẹ
//  vong-chem  {tam, truc, r, tu, goc0, goc1, mau, rong} — vệt chém hình cung (trăng lưỡi liềm) lõi trắng
//  vet-tay    {nv, bo:'tayP', tu, den, mau, rong} — vệt sáng theo tay/ kiếm (ribbon lưu vết)
//  va-cham    {vi, tu, mau, co, da:true} — loé cầu + vòng sóng mặt đất + tia lửa + đá vụn rơi có trọng lực, nảy + méo hình (nếu có hậu kỳ điện ảnh)
//  hat-linh   {tam, r, n, mau, cao} — hạt linh khí lơ lửng phát sáng (chậm, mềm)
import { THREE, V, V3, clamp, lerp, sm, hash, deg, eOut, eIn } from './core.js';

const MAU = { lam: [0.35, 0.7, 1.0], tim: [0.7, 0.4, 1.0], vang: [1.0, 0.75, 0.3], do: [1.0, 0.3, 0.2], luc: [0.4, 1.0, 0.6], trang: [0.9, 0.95, 1.0], bac: [0.75, 0.85, 1.0], lua: [1.0, 0.5, 0.15], den: [0.35, 0.1, 0.5] };
const mau = m => Array.isArray(m) ? m : (MAU[m] || MAU.lam);
const danhDau = m => { m.userData._tt = 1; return m; }; // đã ghi màu tuyến tính HDR, hậu kỳ khỏi đổi

// ---------- pháp trận ----------
const FS_TRAN = `uniform float sang; uniform float t, mo, xoay; uniform vec3 mau; varying vec2 vUv;
float h(float x){ return fract(sin(x*91.3)*43758.5); }
float vong(float r, float r0, float w){ return smoothstep(w, 0., abs(r - r0)); }
void main(){ vec2 p = vUv*2. - 1.; float r = length(p); if (r > 1.) discard; float a = atan(p.y, p.x);
  float a1 = a + t*xoay, a2 = a - t*xoay*1.6;
  float v = vong(r, .97, .012) + vong(r, .9, .008) + vong(r, .62, .01) + vong(r, .55, .006) + vong(r, .2, .01)*.8;
  // phù văn: ô chữ trên vành giữa 0.9–0.62
  float seg = floor((a1 + 3.1416)/6.2832*36.); float fa = fract((a1 + 3.1416)/6.2832*36.); float band = step(.66, r)*step(r, .86);
  float ch = step(.25, fa)*step(fa, .75) * step(.3, h(seg)) ; float cy = fract((r - .66)/.2*3.); ch *= step(.2, cy)*step(cy, .8)*(.5 + .5*step(.5, h(seg*7.+floor((r-.66)/.2*3.))));
  v += band*ch*.9;
  // ngôi sao lục giác nội tâm
  float st = 0.; for (int i=0;i<6;i++){ float an = float(i)*1.0472 + t*xoay*.5; vec2 d = vec2(cos(an), sin(an)); float l = abs(dot(p, vec2(-d.y, d.x)) - .0); float m = abs(dot(p, d)); st += smoothstep(.012, 0., abs(l - .31))*step(m, .54)*step(r,.56); }
  v += st*.7;
  // tia vạch chia vành ngoài
  float tk = step(.93, fract((a2 + 3.1416)/6.2832*72.))*step(.9, r)*step(r, .97); v += tk*.8;
  float glow = exp(-abs(r - .62)*8.)*.15 + exp(-r*3.)*.25;
  float mo2 = smoothstep(0., 1., clamp(mo*1.4 - r*.4, 0., 1.)); // mở từ tâm ra
  vec3 c = mau*(v*3.2 + glow*2.) + vec3(1.)*v*v*.8;
  gl_FragColor = vec4(c*mo2*sang, 1.); }`;
export function phapTran(k, o) {
  const co = o.co || 1.6; const g = new THREE.PlaneGeometry(co * 2, co * 2);
  const m = danhDau(new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { t: { value: 0 }, mo: { value: 0 }, xoay: { value: o.xoay ?? 0.6 }, sang: { value: o.sang ?? 1 }, mau: { value: new THREE.Vector3(...mau(o.mau)) } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: FS_TRAN }));
  const me = new THREE.Mesh(g, m); me.renderOrder = 8; me.frustumCulled = false; k.scene.add(me);
  const den = new THREE.PointLight(new THREE.Color(...mau(o.mau)), 0, co * 4, 1.5); den.userData.khongTinh = 1; k.scene.add(den);
  const ctxNv = () => o.nv && k._ctx?.nv[o.nv];
  k.capNhat.push(t => {
    const tu = o.tu ?? 0, het = o.den ?? 1e9; const a = clamp((t - tu) / (o.mo ?? 0.6)) * (1 - clamp((t - het) / 0.5));
    me.visible = a > 0.001; den.intensity = 1.8 * a * (o.sang ?? 1);
    m.uniforms.t.value = t; m.uniforms.mo.value = a;
    const nv = ctxNv(); const P = nv ? nv.root.position.clone() : V3(o.vi || [0, 0, 0]);
    if (o.dung) { me.position.copy(P); if (nv && !o.vi) me.position.y += 1.2; me.rotation.set(0, Math.atan2(o.dung[0], o.dung[1]), 0); }
    else { me.position.copy(P).add(V(0, 0.03, 0)); me.rotation.set(-Math.PI / 2, 0, 0); }
    den.position.copy(me.position).add(V(0, 0.4, 0));
    if (a > 0.05) for (let i = 0; i < 24; i++) { const an = hash(i, 3) * 6.283 + t * 0.3, r = co * (0.2 + 0.8 * hash(i, 4)); const ph = (t * 0.5 + hash(i, 5)) % 1;
      const q = o.dung ? me.localToWorld(V(Math.cos(an) * r, Math.sin(an) * r, ph * 0.6)) : me.position.clone().add(V(Math.cos(an) * r, ph * 1.4, Math.sin(an) * r));
      k.FX.emit(q, 0.05, mau(o.mau), a * Math.sin(Math.PI * ph)); }
  });
  return me;
}

// ---------- dải sáng (ribbon) dùng chung ----------
const FS_DAI = `uniform vec3 mau; uniform float sang; varying vec2 vUv; varying float vA;
void main(){ float x = abs(vUv.y*2. - 1.); float core = exp(-x*x*28.); float edge = exp(-x*x*4.);
  vec3 c = mau*edge*1.6 + vec3(1.)*core*2.4; float a = vA*(edge*.9 + core); gl_FragColor = vec4(c*a*sang, 1.); }`;
function taoDai(k, n, mauV) {
  const g = new THREE.BufferGeometry(); const pos = new Float32Array(n * 2 * 3), uv = new Float32Array(n * 2 * 2), al = new Float32Array(n * 2); const idx = [];
  for (let i = 0; i < n; i++) { uv.set([i / (n - 1), 0, i / (n - 1), 1], i * 4); if (i < n - 1) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('a', new THREE.BufferAttribute(al, 1)); g.setIndex(idx);
  const m = danhDau(new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { mau: { value: new THREE.Vector3(...mauV) }, sang: { value: 1 } },
    vertexShader: `attribute float a; varying vec2 vUv; varying float vA; void main(){ vUv = uv; vA = a; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: FS_DAI }));
  const me = new THREE.Mesh(g, m); me.frustumCulled = false; me.renderOrder = 11; k.scene.add(me);
  // cập nhật: pts = [Vector3], rong(i) bề rộng, alpha(i)
  me.dat = (pts, rong, alpha) => { const cam = k.camera.position; const N = Math.min(n, pts.length); me.visible = N > 1;
    for (let i = 0; i < n; i++) { const j = Math.min(i, N - 1); const P = pts[j] || pts[N - 1] || V(); const Q = pts[Math.min(j + 1, N - 1)], R = pts[Math.max(j - 1, 0)];
      const tg = (Q && R) ? Q.clone().sub(R) : V(1, 0, 0); if (tg.lengthSq() < 1e-10) tg.set(1, 0, 0); const vd = cam.clone().sub(P); const sd = tg.cross(vd).normalize().multiplyScalar((rong(j / Math.max(N - 1, 1)) || 0) * 0.5);
      pos.set([P.x + sd.x, P.y + sd.y, P.z + sd.z, P.x - sd.x, P.y - sd.y, P.z - sd.z], i * 6); const aa = i < N ? alpha(j / Math.max(N - 1, 1)) : 0; al[i * 2] = al[i * 2 + 1] = aa; }
    g.attributes.position.needsUpdate = true; g.attributes.a.needsUpdate = true; };
  return me;
}

// kiếm khí: đầu lao từ a → b (tu → den), đuôi dài mờ, tan thành hạt
export function kiemKhi(k, o) {
  const A = V3(o.a), B = V3(o.b), n = 48; const d = taoDai(k, n, mau(o.mau)); d.visible = false; const rong = o.rong ?? 0.35;
  const cong = V3(o.cong || [0, 0.4, 0]);
  const diem = u => A.clone().lerp(B, u).addScaledVector(cong, Math.sin(Math.PI * u));
  k.capNhat.push(t => { if (t < o.tu || t > o.den + 0.6) { d.visible = false; return; }
    const u = eIn(clamp((t - o.tu) / (o.den - o.tu))); const fade = t > o.den ? 1 - (t - o.den) / 0.6 : 1; const L = o.duoi ?? 0.45;
    const pts = []; for (let i = 0; i < n; i++) pts.push(diem(Math.max(0, u - L * i / (n - 1))));
    d.dat(pts, s => rong * (1 - s * 0.85) * (t > o.den ? 1 + (t - o.den) * 2 : 1), s => (1 - s) * fade);
    const h = diem(u); k.FX.emit(h, rong * 5, mau(o.mau), 0.5 * fade); k.FX.emit(h, rong * 1.5, [1, 1, 1], 0.9 * fade);
    for (let i = 0; i < 6; i++) { const q = diem(Math.max(0, u - hash(i + Math.floor(t * 24) * 7, 2) * L)); q.add(V((hash(i, t * 24) - 0.5) * 0.3, (hash(i, t * 24 + 1) - 0.5) * 0.3, (hash(i, t * 24 + 2) - 0.5) * 0.3)); k.FX.emit(q, 0.05, mau(o.mau), 0.8 * fade); }
  });
}
// vòng chém hình cung
export function vongChem(k, o) {
  const C = V3(o.tam), n = V3(o.truc || [0, 0, 1]).normalize(); const u0 = Math.abs(n.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0); const e1 = u0.clone().cross(n).normalize(), e2 = n.clone().cross(e1);
  const r = o.r || 1.2, N = 40, d = taoDai(k, N, mau(o.mau)); d.visible = false; const g0 = deg(o.goc0 ?? -60), g1 = deg(o.goc1 ?? 120); const dai = o.dai ?? 0.18;
  k.capNhat.push(t => { const x = (t - o.tu) / dai; if (x < 0 || x > 2.2) { d.visible = false; return; }
    const head = eOut(clamp(x)), tail = clamp((x - 0.3) / 1.6); const pts = []; for (let i = 0; i < N; i++) { const s = lerp(head, tail * head, i / (N - 1)); const a = lerp(g0, g1, s); pts.push(C.clone().addScaledVector(e1, Math.cos(a) * r).addScaledVector(e2, Math.sin(a) * r)); }
    const f = x > 1 ? 1 - (x - 1) / 1.2 : 1; d.dat(pts, s => (o.rong ?? 0.3) * Math.sin(Math.PI * clamp(1 - s * 0.9)) * 1.2, s => (1 - s * 0.7) * f);
  });
}
// vệt theo tay/ kiếm (lưu 14 vị trí gần nhất — tính theo thời gian nên render nhảy khung vẫn đúng)
export function vetTay(k, o) {
  const N = 20; const d = taoDai(k, N, mau(o.mau)); d.visible = false; const lich = [];
  k.capNhat.push(t => { const nv = k._ctx?.nv[o.nv]; if (!nv || t < o.tu || t > o.den + 0.25) { d.visible = false; lich.length = 0; return; }
    const p = nv.diem(o.bo || 'tayP'); if (o.lech) p.add(V3(o.lech).applyQuaternion(nv.B(o.bo === 'tayT' ? 'leftHand' : 'rightHand').getWorldQuaternion(new THREE.Quaternion())));
    lich.unshift({ t, p }); while (lich.length > N || (lich.length && t - lich[lich.length - 1].t > 0.22)) lich.pop();
    const f = t > o.den ? 1 - (t - o.den) / 0.25 : 1; d.dat(lich.map(x => x.p), s => (o.rong ?? 0.18) * (1 - s), s => (1 - s) * f);
  });
}
// va chạm: loé + vòng sóng + tia lửa + đá vụn
export function vaCham(k, o) {
  const C = V3(o.vi), col = mau(o.mau || 'trang'), co = o.co || 1;
  const vong = new THREE.Mesh(new THREE.RingGeometry(0.8, 1, 64), danhDau(new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { a: { value: 0 }, mau: { value: new THREE.Vector3(...col) } }, vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform float a; uniform vec3 mau; varying vec2 vUv; void main(){ gl_FragColor = vec4((mau*1.5 + .6)*a, 1.); }` })));
  vong.rotation.x = -Math.PI / 2; vong.position.set(C.x, Math.max(0.05, (o.dat ?? 0) + 0.05), C.z); vong.visible = false; vong.renderOrder = 11; k.scene.add(vong);
  const den = new THREE.PointLight(new THREE.Color(...col), 0, 10 * co, 1.6); den.position.copy(C); den.userData.khongTinh = 1; k.scene.add(den);
  // đá vụn: khối nhỏ, quỹ đạo rơi tự do + nảy 1 lần (tính giải tích theo t → đúng khi nhảy khung)
  const da = []; if (o.da !== false) { const mat = new THREE.MeshToonMaterial({ color: o.mau_da ?? 0x6a625a }); for (let i = 0; i < (o.n_da ?? 18); i++) { const s = (0.04 + hash(i, 1) * 0.1) * co; const m = new THREE.Mesh(new THREE.DodecahedronGeometry(s, 0), mat); m.castShadow = true; m.visible = false; k.scene.add(m);
    const an = hash(i, 2) * 6.283, v = (2 + hash(i, 3) * 4) * Math.sqrt(co); da.push({ m, v: V(Math.cos(an) * v * 0.6, 3 + hash(i, 4) * 4 * co, Math.sin(an) * v * 0.6), w: V(hash(i, 5), hash(i, 6), hash(i, 7)).multiplyScalar(12), s }); } }
  // tảng đá bị đánh vỡ (tang: cỡ m): hiện tới lúc va chạm rồi biến thành đá vụn
  let tang = null; if (o.tang) { const geo = new THREE.IcosahedronGeometry(o.tang, 2); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { const x = pp.getX(i), y = pp.getY(i), z = pp.getZ(i); const k2 = 0.8 + 0.3 * Math.sin(x * 5.1 + z * 3.7) * Math.cos(y * 4.3) + 0.1 * Math.sin(x * 13 + y * 11); pp.setXYZ(i, x * k2 * 1.2, y * k2 * 0.85, z * k2); } geo.computeVertexNormals();
    tang = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ color: o.mau_da ?? 0x7a7268 })); tang.position.set(C.x, (o.dat ?? 0) + o.tang * 0.6, C.z); tang.castShadow = tang.receiveShadow = true; k.scene.add(tang);
    const vien = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: 0x23160e, side: THREE.BackSide })); vien.scale.setScalar(1.03); tang.add(vien); }
  let daSong = false;
  k.capNhat.push(t => { const d = t - o.tu; if (tang) tang.visible = d < 0; if (d < 0) { vong.visible = false; den.intensity = 0; da.forEach(x => x.m.visible = false); return; }
    if (!daSong && k.DA) { k.DA.themSong(o.tu, C, o.meo ?? 1.0 * co, 1.3); daSong = true; }
    const a = Math.exp(-d * 5); den.intensity = 9 * co * a;
    if (d < 0.6) { vong.visible = true; const r = 0.3 + eOut(d / 0.6) * 4 * co; vong.scale.setScalar(r); vong.material.uniforms.a.value = (1 - d / 0.6) * 0.9; } else vong.visible = false;
    if (d < 0.35) { k.FX.emit(C, 1.8 * co * (1 - d / 0.35), col, 0.55); k.FX.emit(C, 0.6 * co * (1 - d / 0.35), [1, 1, 1], 0.8); }
    if (d < 0.7) for (let i = 0; i < 60; i++) { const an = hash(i, 11) * 6.283, el = (hash(i, 12) - 0.2) * 1.4, v = (3 + hash(i, 13) * 6) * co; const dd = d; const q = C.clone().add(V(Math.cos(an) * Math.cos(el) * v * dd, Math.sin(el) * v * dd - 4.9 * dd * dd, Math.sin(an) * Math.cos(el) * v * dd));
      k.FX.emit(q, 0.035 * co, hash(i, 14) > 0.5 ? col : [1, 0.85, 0.5], (1 - d / 0.7)); }
    if (d < 1.8) for (let i = 0; i < 30; i++) { const an = hash(i, 21) * 6.283, r = (0.3 + eOut(d / 1.8) * 2.5 * (0.5 + hash(i, 22))) * co; k.DUST.emit(V(C.x + Math.cos(an) * r, (o.dat ?? 0) + 0.15 + hash(i, 23) * 0.5 * d, C.z + Math.sin(an) * r), (0.4 + d * 0.8) * co, [0.62, 0.58, 0.52], 0.4 * (1 - d / 1.8)); }
    const g = 9.8, y0 = o.dat ?? 0;
    for (const x of da) { x.m.visible = d < 3.5; let tt = d; const p = C.clone(); const vy = x.v.y; let ty = (vy + Math.sqrt(vy * vy + 2 * g * Math.max(C.y - y0 - x.s, 0))) / g; // thời điểm chạm đất
      if (tt < ty) { p.add(V(x.v.x * tt, vy * tt - 0.5 * g * tt * tt, x.v.z * tt)); x.m.rotation.set(x.w.x * tt, x.w.y * tt, x.w.z * tt); }
      else { const p1 = C.clone().add(V(x.v.x * ty, 0, x.v.z * ty)); const t2 = tt - ty, vy2 = 0.3 * Math.abs(vy - g * ty); const ty2 = 2 * vy2 / g; const t3 = Math.min(t2, ty2); p.set(p1.x + x.v.x * 0.3 * t3, y0 + x.s + Math.max(0, vy2 * t3 - 0.5 * g * t3 * t3), p1.z + x.v.z * 0.3 * t3); x.m.rotation.set(x.w.x * ty, x.w.y * ty, x.w.z * ty); }
      if (p.y < y0 + x.s) p.y = y0 + x.s; x.m.position.copy(p); }
  });
}
// hạt linh khí lơ lửng
export function hatLinh(k, o) {
  const C = V3(o.tam || [0, 0, 0]), col = mau(o.mau || 'lam'), n = o.n || 80, R = o.r || 4, H = o.cao || 3;
  k.capNhat.push(t => { for (let i = 0; i < n; i++) { const ph = (t * (0.04 + hash(i, 4) * 0.05) + hash(i, 3)) % 1; const an = hash(i, 1) * 6.283 + t * 0.1 * (hash(i, 6) - 0.5);
    const r = Math.sqrt(hash(i, 2)) * R; const q = V(C.x + Math.cos(an) * r + Math.sin(t * 0.7 + i) * 0.05, C.y + ph * H, C.z + Math.sin(an) * r);
    const a = Math.sin(Math.PI * ph) * (0.6 + 0.4 * Math.sin(t * 3 + i)); k.FX.emit(q, 0.03 + 0.03 * hash(i, 5), col, a); } });
}
