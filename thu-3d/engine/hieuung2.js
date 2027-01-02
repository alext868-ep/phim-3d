// Hiệu ứng tiên thuật chương 11–20: thổ nạp (hai làn khí trắng cuộn như rồng), mây lành bảy màu dưới chân, phù dán chân loé trắng,
// cấm chế (vòm tím loé, đá nát thành bụi), châu hút nước (giọt nước bay lơ lửng rồi hoá đốm sáng lao vào châu), sương giá phủ người, thần thức quét.
import { THREE, V, V3, clamp, lerp, hash, toon, deg, canvasTex, NHIEU_GLSL } from './core.js';
const trong = (t, o) => t >= (o.tu ?? 0) && t <= (o.den ?? 1e9);
const sm = x => x * x * (3 - 2 * x);
const mau7 = [[1, 0.35, 0.35], [1, 0.65, 0.3], [1, 0.95, 0.4], [0.45, 1, 0.5], [0.4, 0.85, 1], [0.5, 0.5, 1], [0.85, 0.5, 1]];

// o: {nv, tu, den, manh}
export function thoNap(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; nv.root.updateMatrixWorld(true);
    const h = nv.diem('dau'); const q = nv.root.getWorldQuaternion(new THREE.Quaternion()); const f = V(0, 0, 1).applyQuaternion(q), up = V(0, 1, 0), sd = V(1, 0, 0).applyQuaternion(q);
    const mui = h.clone().addScaledVector(f, 0.09).add(V(0, -0.05, 0)); const vao = Math.sin((t - (o.tu ?? 0)) * 2 * Math.PI / 5.5) > 0; // hít vào: khí chảy vào mũi; thở ra: cuộn ra
    for (const sx of [-1, 1]) for (let i = 0; i < 40; i++) { const u = ((t * 0.35 + i / 40) % 1); const uu = vao ? 1 - u : u; const r = 0.05 + uu * 0.35;
      const a = uu * 9 + sx * 1.2 + t * 0.6; const p = mui.clone().addScaledVector(f, 0.05 + uu * 0.55).addScaledVector(sd, sx * (0.03 + uu * 0.22) + Math.cos(a) * r * 0.35).addScaledVector(up, Math.sin(a) * r * 0.35 - uu * 0.1);
      k.FX.emit(p, 0.04 + uu * 0.06, [0.92, 0.96, 1], (o.manh ?? 0.55) * (1 - uu * 0.8)); } });
}
// mây lành bảy màu dưới chân (cưỡi mây bay): o {nv, tu, den, co}
export function mayBay(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const c = nv.root.getWorldPosition(V()); const s = o.co ?? 1;
    for (let i = 0; i < 70; i++) { const a = hash(i, 1) * 6.283 + t * 0.8, r = (0.25 + hash(i, 2) * 0.55) * s; const m = mau7[i % 7]; k.DUST.emit(c.clone().add(V(Math.cos(a) * r, -0.05 + hash(i, 3) * 0.2 * s, Math.sin(a) * r * 0.8)), (0.25 + hash(i, 4) * 0.25) * s, m, 0.55); }
    for (let i = 0; i < 20; i++) { const ph = (t * 1.5 + hash(i, 5)) % 1; k.FX.emit(c.clone().add(V((hash(i, 6) - 0.5) * 0.8 * s, -0.1 - ph * 0.4, (hash(i, 7) - 0.5) * 0.6 * s)), 0.05, mau7[i % 7], 0.6 * (1 - ph)); } });
}
// phù dán chân: hai chân loé trắng chói, chạy để lại vệt sáng: o {nv, tu, den}
export function phuChan(k, ctx, o) {
  const vet = []; k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return;
    for (const b of ['leftFoot', 'rightFoot', 'leftLowerLeg', 'rightLowerLeg']) { const bn = nv.vrm.humanoid.getNormalizedBoneNode(b); if (!bn) continue; const p = bn.getWorldPosition(V()); for (let i = 0; i < 6; i++) k.FX.emit(p.clone().add(V((hash(i, 1) - 0.5) * 0.12, (hash(i, 2) - 0.5) * 0.12, (hash(i, 3) - 0.5) * 0.12)), 0.12, [1, 1, 0.95], 0.8); if (b.endsWith('Foot')) vet.push([p.clone(), t]); }
    while (vet.length > 60) vet.shift(); for (const [p, t0] of vet) { const a = 1 - (t - t0) / 0.5; if (a > 0) k.FX.emit(p, 0.08, [0.95, 0.97, 1], 0.5 * a); } });
}
// cấm chế: vòm tím loé lên khi có vật chạm (o.tu), vật nát thành bụi: o {vi, r, tu, huong}
export function camChe(k, o) {
  const C = V3(o.vi), R = o.r ?? 1.4; const mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { a: { value: 0 }, t: { value: 0 } },
    vertexShader: 'varying vec3 vn, vv, vp; void main(){ vp = position; vec4 mv = modelViewMatrix*vec4(position,1.); vn = normalize(normalMatrix*normal); vv = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }',
    fragmentShader: 'uniform float a, t; varying vec3 vn, vv, vp; void main(){ float f = pow(1. - abs(dot(vn, vv)), 2.); float hex = step(0.92, abs(sin(vp.x*18.+t*2.))) + step(0.92, abs(sin(vp.y*18.))) ; gl_FragColor = vec4(vec3(0.7,0.3,1.)*(f*1.4+hex*0.5)*a, 1.); }' });
  const m = new THREE.Mesh(new THREE.SphereGeometry(R, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), mat); m.position.copy(C); k.scene.add(m); m.renderOrder = 8;
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); mat.uniforms.t.value = t; mat.uniforms.a.value = d >= 0 ? Math.exp(-d * 3) : 0.04 * (0.5 + 0.5 * Math.sin(t * 2));
    if (d >= 0 && d < 0.9) { const P = C.clone().add(V(Math.sin(o.huong ?? 0) * R, 0.9, Math.cos(o.huong ?? 0) * R)); for (let i = 0; i < 40; i++) { const a = hash(i, 4) * 6.283, r = d * (1.2 + hash(i, 5)); k.DUST.emit(P.clone().add(V(Math.cos(a) * r * 0.6, (hash(i, 6) - 0.3) * r, Math.sin(a) * r * 0.6)), 0.12 + d * 0.4, [0.55, 0.5, 0.48], 0.6 * (1 - d / 0.9)); k.FX.emit(P.clone().add(V(Math.cos(a) * r, Math.sin(a * 2) * r * 0.5, Math.sin(a) * r)), 0.05, [0.8, 0.45, 1], 0.9 * (1 - d / 0.9)); } } });
}
// châu hút nước (ch.14): mọi giọt nước trong phòng rung, bay lơ lửng, rồi hoá đốm sáng lao vào châu: o {vi: vị trí châu, tu, den, vung:[x0,x1,y0,y1,z0,z1]}
export function hutNuoc(k, o) {
  const C = V3(o.vi), vg = o.vung || [-2, 2, 0.2, 2.2, -2, 2]; const N = 220; const P0 = []; for (let i = 0; i < N; i++) P0.push(V(lerp(vg[0], vg[1], hash(i, 1)), lerp(vg[2], vg[3], hash(i, 2)), lerp(vg[4], vg[5], hash(i, 3))));
  const T0 = o.tu ?? 0, T1 = o.den ?? T0 + 4, D = T1 - T0;
  k.capNhat.push(t => { if (t < T0) return; const x = clamp((t - T0) / D);
    for (let i = 0; i < N; i++) { const bay = clamp((x - 0.15 - hash(i, 4) * 0.35) / 0.5); const p = P0[i].clone(); p.y += 0.15 * clamp(x / 0.15) + 0.03 * Math.sin(t * 20 + i) * (1 - bay); // rung rồi nổi
      if (bay >= 1) continue; const e = bay * bay; p.lerp(C, e); k.FX.emit(p, bay > 0.05 ? 0.05 : 0.035, bay > 0.05 ? [0.75, 0.9, 1] : [0.85, 0.92, 1], bay > 0.05 ? 0.95 : 0.55); }
    if (x > 0.3 && x < 1) for (let i = 0; i < 12; i++) k.FX.emit(C.clone().add(V((hash(i, 7) - 0.5) * 0.06, (hash(i, 8) - 0.5) * 0.06, (hash(i, 9) - 0.5) * 0.06)), 0.12, [0.7, 0.9, 1], 0.6); });
}
// sương giá phủ người (ch.14 Trương Hổ): o {nv, tu, den}
export function suongGia(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; for (const b of ['head', 'chest', 'hips', 'leftUpperArm', 'rightUpperArm', 'leftUpperLeg', 'rightUpperLeg']) { const bn = nv.vrm.humanoid.getNormalizedBoneNode(b); if (!bn) continue; const p = bn.getWorldPosition(V());
    for (let i = 0; i < 8; i++) k.FX.emit(p.clone().add(V((hash(i, 1) - 0.5) * 0.25, (hash(i, 2) - 0.5) * 0.2, (hash(i, 3) - 0.5) * 0.25)), 0.03, [0.9, 0.95, 1], 0.5 + 0.4 * Math.sin(t * 5 + i)); } });
}
// thần thức quét: vòng sóng trong suốt lan ra từ người/ điểm: o {vi hoặc nv, tu, r}
export function thanThuc(k, o) {
  let C = o.vi ? V3(o.vi) : null; const R = o.r ?? 6; k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0 || d > 1.6) return; if (!o.vi) { const nv = k._ctx?.nv[o.nv]; if (!nv) return; C = nv.root.position.clone(); } const r = R * d / 1.6; for (let i = 0; i < 90; i++) { const a = i / 90 * 6.283; for (const y of [0.3, 1.2, 2.1]) k.FX.emit(C.clone().add(V(Math.cos(a) * r, y, Math.sin(a) * r)), 0.05, [0.7, 0.85, 1], 0.35 * (1 - d / 1.6)); } });
}
// tờ phù bay (ch.12): lượn xoay như lá từ o.a tới o.b trong [tu, den], chạm đất loé viền vàng
export function phuBay(k, o, doVat) {
  const g = doVat('bua-vang'); k.scene.add(g); const A = V3(o.a), B = V3(o.b), T0 = o.tu ?? 0, T1 = o.den ?? T0 + 2;
  k.capNhat.push(t => { const u = clamp((t - T0) / (T1 - T0)); g.visible = t >= T0 - 0.01; const p = A.clone().lerp(B, u); p.x += Math.sin(u * 9) * 0.35 * (1 - u); p.y += Math.sin(u * Math.PI) * 0.6 + Math.sin(u * 14) * 0.06; g.position.copy(p);
    g.rotation.set(Math.PI / 2 * (1 - u) + Math.sin(u * 11) * 0.6 * (1 - u), u * 7, Math.cos(u * 9) * 0.5 * (1 - u));
    const d = t - T1; if (d >= 0 && d < 0.8) for (let i = 0; i < 24; i++) { const a = i / 24 * 6.283; k.FX.emit(B.clone().add(V(Math.cos(a) * 0.1 * (1 + d * 2), 0.01, Math.sin(a) * 0.1 * (1 + d * 2))), 0.03, [1, 0.85, 0.35], 0.9 * (1 - d / 0.8)); } });
}
// mưa: vệt mưa rơi quanh máy + gợn trên mặt đất: o {tu, den, manh, tam:[x,z], r}
export function mua(k, o) {
  const N = Math.round(500 * (o.manh ?? 1)), R = o.r ?? 9, C = o.tam || [0, 0];
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return;
    for (let i = 0; i < N; i++) { const x = C[0] + (hash(i, 1) - 0.5) * 2 * R, z = C[1] + (hash(i, 2) - 0.5) * 2 * R; const ph = (t * 1.6 + hash(i, 3)) % 1; const y = 6 * (1 - ph);
      for (let q = 0; q < 3; q++) k.DUST.emit(V(x - q * 0.02, y + q * 0.12, z), 0.03, [0.78, 0.84, 0.92], 0.35); if (ph > 0.97) k.DUST.emit(V(x, 0.02, z), 0.1, [0.85, 0.9, 1], 0.4); } });
}
// giọt mưa rơi trên người bị châu hút (ch.15): đọng thành hạt sáng rồi trượt về túi ngực: o {nv, tu, den}
export function muaHut(k, ctx, o) {
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const ng = nv.diem('nguc'); const q = nv.root.getWorldQuaternion(new THREE.Quaternion()); const f = V(0, 0, 1).applyQuaternion(q), s = V(1, 0, 0).applyQuaternion(q);
    for (let i = 0; i < 28; i++) { const ph = (t * 0.7 + hash(i, 4)) % 1; const bd = ng.clone().addScaledVector(s, (hash(i, 5) - 0.5) * 0.5).add(V(0, 0.1 + hash(i, 6) * 0.35, 0)).addScaledVector(f, 0.12); const p = bd.lerp(ng.clone().addScaledVector(f, 0.13).add(V(-0.05, 0.02, 0)), ph < 0.35 ? 0 : (ph - 0.35) / 0.65);
      k.FX.emit(p, ph < 0.35 ? 0.025 : 0.035, [0.75, 0.9, 1], ph < 0.35 ? 0.6 : 0.95 * (1 - ph)); } });
}
// tơ linh khí "kiến bò" (ch.17): sợi khí xanh nhạt trôi từ vùng quanh về tay/ người, đốm sáng bò trên da: o {nv, tu, den, tu_vung:[x0,x1,z0,z1]}
export function toLinhKhi(k, ctx, o) {
  const vg = o.tu_vung || [-3, 3, -3, 3];
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const dich = [nv.diem('tayT'), nv.diem('tayP'), nv.diem('nguc')];
    for (let i = 0; i < 90; i++) { const ph = (t * 0.25 + hash(i, 1)) % 1; const A = V(lerp(vg[0], vg[1], hash(i, 2)), 0.25 + hash(i, 3) * 0.4, lerp(vg[2], vg[3], hash(i, 4))); const B = dich[i % 3]; const p = A.lerp(B, ph * ph); p.y += Math.sin(ph * 9 + i) * 0.08 * (1 - ph);
      k.FX.emit(p, 0.03, o.mau || [0.65, 1, 0.8], 0.45 * Math.sin(Math.PI * ph)); }
    for (let i = 0; i < 24; i++) { const b = dich[i % 2]; k.FX.emit(b.clone().add(V((hash(i, 7) - 0.5) * 0.18 + Math.sin(t * 6 + i) * 0.02, (hash(i, 8) - 0.5) * 0.1, (hash(i, 9) - 0.5) * 0.18)), 0.012, [0.8, 1, 0.85], 0.9 * (0.5 + 0.5 * Math.sin(t * 9 + i))); } });
}
// khối nội công (ch.19): tơ sáng từ các khối linh thạch chảy vào người, đốm linh khí xanh xoáy tụ thành cầu ở bụng; tới o.vo trọc khí xám bùng ra phá tan: o {nv, tu, den, vo, da:[[x,y,z],...]}
export function noiCong(k, ctx, o) {
  const DA = (o.da || []).map(V3);
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const b = nv.diem('hong').add(V(0, 0.12, 0)).addScaledVector(V(0, 0, 1).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion())), 0.08);
    const vo = o.vo ?? 1e9, d = t - (o.tu ?? 0); const truoc = t < vo;
    if (truoc) { for (const A of DA) for (let i = 0; i < 18; i++) { const ph = (t * 0.6 + i / 18) % 1; const p = A.clone().lerp(b, ph); p.y += Math.sin(ph * Math.PI) * 0.25; k.FX.emit(p, 0.035, [1, 1, 0.95], 0.7 * Math.sin(Math.PI * ph)); }
      const R = Math.min(0.11, 0.02 + d * 0.025); for (let i = 0; i < 40; i++) { const a = hash(i, 1) * 6.283 + t * (2 + hash(i, 2) * 3), e = (hash(i, 3) - 0.5) * 2; const r = R * (0.6 + 0.6 * hash(i, 4)) + 0.25 * Math.max(0, 1 - d * 0.5) * hash(i, 5);
        k.FX.emit(b.clone().add(V(Math.cos(a) * r, e * r * 0.6, Math.sin(a) * r)), 0.03, [0.45, 1, 0.6], 0.85); }
      k.FX.emit(b, R * 2.4, [0.5, 1, 0.65], 0.35); }
    else { const dv = t - vo; if (dv < 1.2) for (let i = 0; i < 60; i++) { const a = hash(i, 6) * 6.283, e = (hash(i, 7) - 0.5) * 2; const r = dv * (0.6 + hash(i, 8)); k.DUST.emit(b.clone().add(V(Math.cos(a) * r, e * r * 0.5, Math.sin(a) * r)), 0.15 + dv * 0.4, [0.35, 0.34, 0.33], 0.55 * (1 - dv / 1.2)); if (i < 30) k.FX.emit(b.clone().add(V(Math.cos(a) * r * 1.3, e * r, Math.sin(a) * r * 1.3)), 0.03, [0.45, 1, 0.6], 0.8 * (1 - dv / 1.2)); } } });
}
// linh dịch xanh biếc trong bát (ch.21): mặt dịch phát sáng, hương xanh uốn lên; từ o.hut hương bị hút ngược xuống châu: o {vi, tu, den, hut, muc (0..1 mực còn)}
export function linhDich(k, o) {
  const C = V3(o.vi); const dia = new THREE.Mesh(new THREE.CircleGeometry(o.r ?? 0.075, 24), new THREE.MeshBasicMaterial({ color: 0x48e890, transparent: true, opacity: 0.85 })); dia.rotation.x = -Math.PI / 2; dia.position.copy(C).add(V(0, 0.02 * (o.muc ?? 1), 0)); dia.visible = false; k.scene.add(dia); // mặt linh dịch xanh biếc
  k.capNhat.push(t => { dia.visible = t >= (o.tu ?? 0) && t <= (o.den ?? 1e9); if (!dia.visible) return; const mat = C.clone().add(V(0, 0.02 * (o.muc ?? 1), 0)); dia.material.opacity = 0.7 + 0.15 * Math.sin(t * 3);
    for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; k.FX.emit(mat.clone().add(V(Math.cos(a) * 0.07, 0, Math.sin(a) * 0.07)), 0.05, [0.35, 1, 0.7], 0.5); }
    k.FX.emit(mat, 0.22, [0.3, 1, 0.65], 0.35);
    const hut = o.hut != null && t >= o.hut; for (let i = 0; i < 24; i++) { const ph = (t * 0.3 + hash(i, 1)) % 1; const u = hut ? 1 - ph : ph; const p = mat.clone().add(V(Math.sin(u * 7 + i) * 0.08 * u, u * 0.7, Math.cos(u * 5 + i) * 0.08 * u));
      k.FX.emit(p, 0.03 + u * 0.05, [0.55, 1, 0.75], 0.5 * (1 - u) * (hut ? 1.2 : 1)); } });
}
// tán công (ch.22): tơ sáng xanh lục thoát ra từ khắp người, uốn cong chảy về châu (o.dich); từ o.xam thoát khói xám đục bay lên tan: o {nv, dich, tu, den, xam}
export function tanCong(k, ctx, o) {
  const B = V3(o.dich); const BO = ['head', 'chest', 'hips', 'leftUpperArm', 'rightUpperArm', 'leftLowerArm', 'rightLowerArm', 'leftUpperLeg', 'rightUpperLeg'];
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const xam = o.xam != null && t >= o.xam;
    for (let j = 0; j < BO.length; j++) { const bn = nv.vrm.humanoid.getNormalizedBoneNode(BO[j]); if (!bn) continue; const A = bn.getWorldPosition(V());
      for (let i = 0; i < (xam ? 6 : 10); i++) { const ph = (t * (xam ? 0.35 : 0.55) + hash(i, j + 1)) % 1; const lech = V((hash(i, j + 2) - 0.5) * 0.18, (hash(i, j + 3) - 0.5) * 0.18, (hash(i, j + 4) - 0.5) * 0.18);
        if (!xam) { const p = A.clone().add(lech).lerp(B, ph * ph); p.y += Math.sin(ph * Math.PI) * 0.15; k.FX.emit(p, 0.025, [0.4, 1, 0.55], 0.75 * Math.sin(Math.PI * Math.min(1, ph * 1.2))); }
        else { const p = A.clone().add(lech).add(V(Math.sin(ph * 5 + i) * 0.1 * ph, ph * 0.9, Math.cos(ph * 4 + j) * 0.1 * ph)); k.DUST.emit(p, 0.08 + ph * 0.22, [0.42, 0.41, 0.4], 0.45 * (1 - ph)); } } }
    if (!xam) k.FX.emit(B, 0.18, [0.45, 1, 0.6], 0.5 + 0.2 * Math.sin(t * 9)); });
}
// gân xanh nổi (ch.22): đốm sáng xanh giật theo nhịp tim dọc tay/ cổ/ thái dương: o {nv, tu, den}; o.mau [r,g,b]; o.chi = giây: chỉ bạc bò từ cổ lên đầu trong o.chi giây (chỉ cổ–đầu)
export function ganXanh(k, ctx, o) {
  const BO = [['leftUpperArm', 'leftLowerArm'], ['leftLowerArm', 'leftHand'], ['rightUpperArm', 'rightLowerArm'], ['rightLowerArm', 'rightHand'], ['neck', 'head']];
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const nhip = 0.55 + 0.45 * Math.pow(Math.max(0, Math.sin(t * 2 * Math.PI * 2.2)), 3);
    const bo = o.chi ? [['upperChest', 'neck'], ['neck', 'head']] : BO; const lan = o.chi ? Math.min(1, (t - (o.tu ?? 0)) / o.chi) * 2 : 9; let ib = 0;
    for (const [a, b] of bo) { const lanB = lan - ib++; if (lanB <= 0) continue; const A = nv.vrm.humanoid.getNormalizedBoneNode(a), Bn = nv.vrm.humanoid.getNormalizedBoneNode(b); if (!A || !Bn) continue; const pa = A.getWorldPosition(V()), pb = Bn.getWorldPosition(V());
      for (let i = 0; i < 12; i++) { const u = i / 11; if (u > lanB) break; const p = pa.clone().lerp(pb, u).add(V(Math.sin(u * 17 + a.length) * 0.02, Math.cos(u * 13) * 0.015, Math.sin(u * 11 + 1) * 0.02)); if (o.chi) { p.x += Math.sin(u * 23 + t * 3) * 0.03; p.z += 0.05; } k.FX.emit(p, (0.016 * nhip + 0.006) * (o.chi ? 1.8 : 1), o.mau || [0.3, 0.75, 0.45], (o.chi ? 1 : 0.8) * nhip); } } });
}
// không gian rạn như kính (mộng cảnh bị "xé"): vết nứt trắng lan từ giữa khung ra, chớp trắng: o {tu, den}
export function ranKinh(k, o) {
  const N = 14, VET = []; for (let i = 0; i < N; i++) { let a = hash(i, 1) * 6.283, x = 0, y = 0; const p = [[0, 0]]; for (let j = 0; j < 8; j++) { a += (hash(i, j + 2) - 0.5) * 0.9; x += Math.cos(a) * 0.18; y += Math.sin(a) * 0.12; p.push([x, y]); } VET.push(p); }
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0 || t > (o.den ?? (o.tu ?? 0) + 1.2)) return; const c = k.camera; const f = V(0, 0, -1).applyQuaternion(c.quaternion), r = V(1, 0, 0).applyQuaternion(c.quaternion), u = V(0, 1, 0).applyQuaternion(c.quaternion);
    const C = c.position.clone().addScaledVector(f, 1.2); const len = Math.min(1, d / 0.5);
    for (const p of VET) { const n = Math.floor(len * (p.length - 1)); for (let j = 0; j < n; j++) for (let q = 0; q < 4; q++) { const a = p[j], b = p[j + 1], w = q / 4; k.FX.emit(C.clone().addScaledVector(r, a[0] + (b[0] - a[0]) * w).addScaledVector(u, a[1] + (b[1] - a[1]) * w), 0.012, [0.95, 0.97, 1], 0.9); } } });
}

// ===== chương 25–26: đột phá Ngưng Khí tầng một, ba pháp thuật sơ cấp, bàn tay vô hình =====
const BO_THAN = ['head', 'neck', 'chest', 'spine', 'hips', 'leftUpperArm', 'rightUpperArm', 'leftLowerArm', 'rightLowerArm', 'leftHand', 'rightHand', 'leftUpperLeg', 'rightUpperLeg'];
const xuong = (nv, b) => { const n = nv.vrm.humanoid.getNormalizedBoneNode(b); return n ? n.getWorldPosition(V()) : null; };
// kiến bò: đốm sáng li ti bò trên da, từ thưa → dày đặc như thuỷ triều (o.tu → o.day); o {nv, tu, den, day, mau}
export function kienBo(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const u = clamp((t - (o.tu ?? 0)) / ((o.day ?? 3) - (o.tu ?? 0) || 1), 0, 1); const n = Math.floor(4 + u * u * 26);
    for (let j = 0; j < BO_THAN.length - 1; j++) { const A = xuong(nv, BO_THAN[j]), B = xuong(nv, BO_THAN[j + 1]); if (!A || !B) continue;
      for (let i = 0; i < n; i++) { const ph = (t * (0.4 + hash(i, j) * 0.5) + hash(i, j + 7)) % 1; const p = A.clone().lerp(B, ph).add(V(Math.sin(i * 7.1 + j) * 0.07, Math.cos(i * 3.3 + t * 2) * 0.05, Math.cos(i * 5.7 + j) * 0.07));
        k.FX.emit(p, 0.016 + u * 0.012, o.mau || [0.85, 1, 0.9], 0.6 + 0.4 * Math.sin(t * 13 + i)); } } });
}
// tạp chất đen rịn ra từ lỗ chân lông, chảy xuống; khói hôi xám nhạt bốc lên: o {nv, tu, den}
export function tapChat(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const d = t - (o.tu ?? 0), u = clamp(d / 2, 0, 1);
    for (let j = 0; j < BO_THAN.length; j++) { const A = xuong(nv, BO_THAN[j]); if (!A) continue;
      for (let i = 0; i < 3 + Math.floor(u * 6); i++) { const ph = (t * 0.25 + hash(i, j)) % 1; const p = A.clone().add(V((hash(i, j + 1) - 0.5) * 0.16, (hash(i, j + 2) - 0.5) * 0.12 - ph * 0.12, (hash(i, j + 3) - 0.5) * 0.16));
        k.DUST.emit(p, 0.018 + ph * 0.012, [0.05, 0.045, 0.04], 0.9); }
      if (j % 2 === 0) for (let i = 0; i < 3; i++) { const ph = (t * 0.3 + hash(i, j + 9)) % 1; k.DUST.emit(A.clone().add(V((hash(i, j + 4) - 0.5) * 0.2 + Math.sin(ph * 5) * 0.05, ph * 0.6, (hash(i, j + 5) - 0.5) * 0.2)), 0.1 + ph * 0.2, [0.45, 0.44, 0.4], 0.22 * (1 - ph) * u); } } });
}
// quầng sáng trắng bạc toả từ trong người (đột phá): cầu sáng ở ngực phình ra + vòng sóng trắng lan trên mặt đất + tia sáng: o {nv, tu, den}
export function quangBac(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const d = t - (o.tu ?? 0); const C = nv.diem('nguc'); const g = C.clone(); g.y = 0.05;
    const a = Math.min(1, d / 0.6) * (0.8 + 0.2 * Math.sin(t * 7)); const Cf = C.clone().addScaledVector(k.camera.position.clone().sub(C).normalize(), 0.45); // đẩy quầng ra trước người (không bị thân che)
    for (let q = 0; q < 3; q++) k.FX.emit(Cf, 0.9 + q * 1.0 + a * 0.9, [0.85, 0.9, 1], (0.75 - q * 0.15) * a); k.FX.emit(Cf, 0.35, [1, 1, 1], 1.0 * a); k.FX.emit(C, 3.2, [0.7, 0.8, 1], 0.35 * a);
    for (let i = 0; i < 48; i++) { const an = i / 48 * 6.283 + t * 0.2, r = 0.15 + ((t * 0.5 + hash(i, 1)) % 1) * 0.6; k.FX.emit(C.clone().add(V(Math.cos(an) * r, Math.sin(an * 2 + t) * 0.15 + (hash(i, 2) - 0.5) * 0.9 * r, Math.sin(an) * r)), 0.03, [0.92, 0.95, 1], 0.7 * a); }
    for (let w = 0; w < 3; w++) { const ph = ((d * 0.45 + w / 3) % 1); const R = ph * 9; if (d < w * 0.7) continue; for (let i = 0; i < 90; i++) { const an = i / 90 * 6.283; k.FX.emit(g.clone().add(V(Math.cos(an) * R, 0.05 + Math.sin(ph * 3.14) * 0.3, Math.sin(an) * R)), 0.12 + ph * 0.25, [0.88, 0.93, 1], 0.8 * (1 - ph)); } }
    for (let i = 0; i < 10; i++) { const an = hash(i, 5) * 6.283 + t * 0.3; for (let s = 1; s < 10; s++) k.FX.emit(C.clone().add(V(Math.cos(an) * s * 0.25, (hash(i, 6) - 0.3) * s * 0.16, Math.sin(an) * s * 0.25)), 0.08, [1, 1, 1], 0.6 * a * (1 - s / 10)); } });
}
// đốm lửa tí hon ở đầu ngón tay (hoả cầu thuật hỏng): o {nv, tu, den, tay:'tayP'} — loé lên rồi tắt phụt thành sợi khói
export function luaNgon(k, ctx, o) {
  k.capNhat.push(t => { const nv = ctx.nv[o.nv]; if (!nv) return; const d = t - (o.tu ?? 0), dd = (o.den ?? (o.tu ?? 0) + 0.5) - (o.tu ?? 0); if (d < 0 || d > dd + 1.2) return;
    const h = nv.diem(o.tay || 'tayP'); const f = V(0, 0, 1).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion())); const p = h.addScaledVector(f, 0.08).add(V(0, 0.04, 0));
    if (d <= dd) { const a = Math.sin(Math.PI * Math.min(1, d / dd)); k.FX.emit(p, 0.05 * a + 0.01, [1, 0.6, 0.2], 0.95); k.FX.emit(p.clone().add(V(0, 0.015, 0)), 0.025 * a, [1, 0.95, 0.7], 1); k.FX.emit(p, 0.2 * a, [1, 0.45, 0.1], 0.3 * a); }
    else { const u = (d - dd) / 1.2; for (let i = 0; i < 6; i++) k.DUST.emit(p.clone().add(V(Math.sin(i + u * 4) * 0.02 * u, u * 0.25 + i * 0.02, 0)), 0.02 + u * 0.05, [0.6, 0.6, 0.62], 0.35 * (1 - u)); } });
}
// vết nứt mảnh bò trên mặt đá (địa liệt thuật yếu): o {vi, huong, dai, tu, toc} — nhánh nứt đen mọc dần + bụi
export function vetNut(k, o) { // o.rong: bề rộng khe (m); vết dài > 3 m tự rộng ra, nhiều đốt + nhánh để nhìn rõ từ xa
  const C = V3(o.vi), L = o.dai ?? 0.35, g = new THREE.Group(); g.position.copy(C); g.rotation.y = deg(o.huong ?? 0); k.scene.add(g); const mat = new THREE.MeshBasicMaterial({ color: 0x141010, side: THREE.DoubleSide }); const DOAN = []; const to = L > 3, N = to ? 26 : 9, R = o.rong ?? (to ? 0.24 : 0.012), vien = to ? new THREE.MeshBasicMaterial({ color: 0x5c564c, side: THREE.DoubleSide }) : null;
  const dot = (x0, z0, x1, z1, r0, r1) => { const d = V(x1 - x0, 0, z1 - z0), l = d.length() || 1, nx = -d.z / l, nz = d.x / l; const mk = (ra, rb, y, mt) => { const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.Float32BufferAttribute([x0 + nx * ra, y, z0 + nz * ra, x0 - nx * ra, y, z0 - nz * ra, x1 + nx * rb, y, z1 + nz * rb, x1 - nx * rb, y, z1 - nz * rb], 3)); b.setIndex([0, 1, 2, 2, 1, 3]); b.computeVertexNormals(); return new THREE.Mesh(b, mt); };
    const m = mk(r0 / 2, r1 / 2, to ? 0.014 : 0.003, mat); m.userData.tam = V((x0 + x1) / 2, 0, (z0 + z1) / 2); if (vien) m.add(mk(r0 / 2 + 0.045, r1 / 2 + 0.045, 0.008, vien)); g.add(m); DOAN.push(m); };
  let x = 0, z = 0, a = 0; for (let i = 0; i < N; i++) { a = a * 0.55 + (hash(i, 3) - 0.5) * 1.5; const l = L / N, w = q => R * (1 - q / N * 0.75) * (0.7 + hash(q, 5) * 0.6); const x1 = x + Math.cos(a) * l, z1 = z + Math.sin(a) * l; dot(x, z, x1, z1, w(i), w(i + 1)); x = x1; z = z1;
    if (i % 3 === 1) { const ab = a + (i % 2 ? 0.9 : -0.9), l2 = l * (to ? 1.3 : 0.8); const x2 = x + Math.cos(ab) * l2, z2 = z + Math.sin(ab) * l2; dot(x, z, x2, z2, w(i) * 0.6, to ? w(i) * 0.3 : w(i) * 0.4); if (to) dot(x2, z2, x2 + Math.cos(ab * 0.6) * l2, z2 + Math.sin(ab * 0.6) * l2, w(i) * 0.3, 0.01); } }
  k.capNhat.push(t => { const u = clamp((t - (o.tu ?? 0)) / (o.toc ?? 0.8), 0, 1); const n = Math.floor(u * DOAN.length); DOAN.forEach((m, i) => m.visible = i < n);
    const d = t - (o.tu ?? 0); if (d > 0 && d < 1.2) for (let i = 0; i < 10; i++) { const m = DOAN[Math.floor(hash(i, 7) * Math.max(1, n))]; if (!m) continue; const p = g.localToWorld(m.userData.tam.clone()); k.DUST.emit(p.add(V(0, 0.02 + d * 0.1 * hash(i, 8), 0)), 0.04 + d * 0.06, [0.6, 0.57, 0.52], 0.4 * (1 - d / 1.2)); } });
}
// dẫn lực thuật: hòn sỏi rung rồi nhấc lên lơ lửng, vệt khí mờ như bàn tay trong suốt ôm lấy: o {vi, tu, len (s), cao, den, roi}
export function danLuc(k, o, doVat) {
  const C = V3(o.vi); let soi; if (o.vat && doVat) { soi = doVat(o.vat); } else { soi = new THREE.Mesh(new THREE.DodecahedronGeometry(o.co ?? 0.045, 0), toon(0x8a8478)); soi.castShadow = true; soi.scale.set(1.2, 0.8, 1); } k.scene.add(soi);
  k.capNhat.push(t => { let d = t - (o.tu ?? 0), len = o.len ?? 1.0; let y = 0, rung = 0; if (o.lan) { const L = o.lan.filter(q => t >= q[0]).pop(); if (!L) { d = -1; } else { d = t - L[0] + 0.6; len = 0.25; if (t > L[1]) { d = -1; } } } if (d > 0 && d < 0.6) rung = 0.006; if (d >= 0.6) y = (o.cao ?? 0.2) * Math.min(1, (d - 0.6) / len); if (o.roi != null && t > o.roi) y = Math.max(0, y - (t - o.roi) * 3); if (o.den != null && t > o.den) y = Math.max(0, y * (1 - (t - o.den) * 4));
    soi.position.set(C.x + Math.sin(t * 60) * rung, C.y + (o.vat ? 0 : 0.035) + y + (y > 0 ? Math.sin(t * 3) * 0.008 : 0), C.z + Math.cos(t * 53) * rung); soi.rotation.y = y * 3; if (d > 0.6) k.DUST.emit(V(C.x, C.y + 0.012, C.z), 0.09 * (1 - y * 2), [0.05, 0.05, 0.04], 0.35); // bóng dưới sỏi cho thấy đang lơ lửng
    if (d > 0 && y > 0.005 || (d > 0 && d < 0.6)) { const P = soi.position; for (let f = 0; f < 5; f++) { const an = -0.9 + f * 0.45; for (let s = 0; s < 5; s++) k.FX.emit(P.clone().add(V(Math.sin(an) * (0.05 + s * 0.02), -0.04 + s * 0.025 + Math.cos(an) * 0.02, Math.cos(an) * 0.03)), 0.025, [0.8, 0.9, 1], 0.5); } k.FX.emit(P, 0.18, [0.75, 0.85, 1], 0.3); } });
}
// bàn tay vô hình khổng lồ (dẫn lực thuật dồn hết sức): luồng khí trong suốt từ tay người thi triển (o.nv) phóng tới, thành bàn tay chộp lấy o.dich;
//   o {nv, dich, tu (phóng), chop (chộp), chap (bắt đầu chập chờn), tan (vỡ vụn), den}; o.troi = độ cao (m): bàn tay chụp thẳng từ trời xuống (không cần o.nv); o.lon = hệ số to (3 = nắm trọn cả người)
export function banTayKhi(k, ctx, o) { // bàn tay khổng lồ trong suốt bằng linh khí: lòng bàn tay + 5 ngón 3 đốt khép lại quanh người, cổ tay mờ dần về phía người ra chiêu (hoặc từ trên trời với o.troi)
  const S = o.lon ?? 1, uni = { a: { value: 0 }, t: { value: 0 } };
  const truoc = new THREE.MeshBasicMaterial({ colorWrite: false, transparent: true }); // ghi độ sâu trước → không lộ các khớp chồng nhau
  const khi = new THREE.ShaderMaterial({ uniforms: uni, transparent: true, depthWrite: false, depthFunc: THREE.LessEqualDepth,
    vertexShader: 'varying vec3 n; varying vec3 v; varying vec3 w; varying float m; uniform float t; attribute float mo; void main(){ vec4 q = modelMatrix * vec4(position, 1.0); w = q.xyz; vec4 e = viewMatrix * q; v = normalize(-e.xyz); n = normalize(normalMatrix * normal); m = mo; gl_Position = projectionMatrix * e; }',
    fragmentShader: 'varying vec3 n; varying vec3 v; varying vec3 w; varying float m; uniform float a; uniform float t; void main(){ float f = pow(1.0 - abs(dot(normalize(n), normalize(v))), 1.9); float s = 0.5 + 0.5 * sin(w.y * 9.0 + sin(w.x * 6.0 + t * 2.0) * 1.6 + w.z * 5.0 - t * 5.0); float g = 0.13 + f * 0.8 + s * s * s * 0.16; gl_FragColor = vec4(mix(vec3(0.42, 0.62, 0.95), vec3(0.93, 0.97, 1.0), clamp(f * 1.3 + s * 0.2, 0.0, 1.0)), clamp(g, 0.0, 0.92) * a * m); }' });
  const g = new THREE.Group(); g.userData.khongTinh = 1; k.scene.add(g); const LUOI = [];
  const mot = (geo, cha, mo = null, sau = true) => { const n = geo.attributes.position.count, A = new Float32Array(n); for (let i = 0; i < n; i++) A[i] = mo ? mo(geo.attributes.position.getX(i), geo.attributes.position.getY(i), geo.attributes.position.getZ(i)) : 1; geo.setAttribute('mo', new THREE.BufferAttribute(A, 1)); if (sau) { const d = new THREE.Mesh(geo, truoc); d.renderOrder = 20; d.frustumCulled = false; cha.add(d); } const m = new THREE.Mesh(geo, khi); m.renderOrder = 21; m.frustumCulled = false; cha.add(m); LUOI.push(m); return m; };
  const long = new THREE.SphereGeometry(1, 28, 20); { const P = long.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), e = v => Math.sign(v) * Math.pow(Math.abs(v), 0.62); P.setXYZ(i, e(x) * 0.36 * (1 + y * 0.08), e(y) * 0.36, e(z) * 0.1 - 0.03 * (1 - x * x)); } long.computeVertexNormals(); } mot(long, g);
  const tayG = new THREE.CylinderGeometry(0.21, o.troi ? 0.5 : 0.12, 1, 24, 10, true); tayG.translate(0, -0.5, 0); tayG.rotateX(Math.PI / 2); const canh = mot(tayG, g, (x, y, z) => Math.pow(Math.max(0, 1 + z), 1.6) * 0.75, false); // cổ tay kéo dài theo −z
  const NGON = []; for (const [x, y, dai, r, xoe, cai] of [[-0.29, 0.28, 0.5, 0.072, 0.14, 0], [-0.1, 0.33, 0.6, 0.078, 0.04, 0], [0.1, 0.33, 0.57, 0.076, -0.04, 0], [0.28, 0.27, 0.44, 0.066, -0.15, 0], [-0.2, -0.28, 0.5, 0.086, 0.25, 1]]) {
    const goc = new THREE.Group(); goc.position.set(x, y, 0); goc.rotation.z = cai ? Math.PI - xoe : xoe; g.add(goc); const KH = []; let cha = goc; for (let s = 0; s < 3; s++) { const kh = new THREE.Group(); if (s) kh.position.y = dai * [0, 0.44, 0.32][s]; cha.add(kh); const l = dai * [0.44, 0.32, 0.25][s], rr = r * [1, 0.92, 0.82][s]; const c = new THREE.CapsuleGeometry(rr, l, 8, 16); c.translate(0, l / 2, 0); mot(c, kh); KH.push(kh); cha = kh; } NGON.push([KH, cai]); }
  const M4 = new THREE.Matrix4();
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); g.visible = false; if (d < 0 || t > (o.den ?? 1e9)) return; const A = ctx.nv[o.nv], B = ctx.nv[o.dich]; if ((!A && !o.troi) || !B) return;
    const nguc = B.diem('nguc'), dau = B.diem('dau'); const phong = clamp(d / 0.5, 0, 1), ph = phong * phong * (3 - 2 * phong), chop = o.chop != null ? clamp((t - o.chop) / 0.35, 0, 1) : 0, tan = o.tan != null ? clamp((t - o.tan) / 0.6, 0, 1) : 0; if (tan >= 1) return; g.visible = true;
    let dir, up, tam, L; if (o.troi) { dir = V(0, -1, 0); const h = B.root.getWorldQuaternion(new THREE.Quaternion()); up = V(-1, 0, 0).applyQuaternion(h); up.y = 0; up.normalize(); if (up.z < 0) up.negate(); tam = dau.clone().add(V(0, 0.3 + 0.1 * S + (1 - ph) * 5, 0)); L = o.troi; }
    else { const tay = A.diem('tayP'); dir = nguc.clone().sub(tay); L = dir.length(); dir.normalize(); up = V(0, 1, 0).cross(dir).normalize(); tam = tay.clone().lerp(nguc.clone().addScaledVector(dir, -0.2 * S - 0.08), ph); }
    const side = up.clone().cross(dir).normalize(); up = dir.clone().cross(side).normalize(); M4.makeBasis(side, up, dir); g.quaternion.setFromRotationMatrix(M4); g.position.copy(tam).add(V(Math.sin(t * 2.1) * 0.012, Math.sin(t * 2.7) * 0.015, 0)); const co = S * (1 - chop * 0.16) * (1 + tan * 0.35) * (o.troi ? 1 : 0.35 + 0.65 * ph); g.scale.setScalar(co);
    for (const [KH, cai] of NGON) { const c = lerp(0.35, cai ? 1.15 : 1.25, chop), e = lerp(0.3, cai ? 0.5 : 0.62, chop) + Math.sin(t * 3 + KH[0].id) * 0.02; KH[0].rotation.x = cai ? c : c; KH[1].rotation.x = e; KH[2].rotation.x = e * 0.75; }
    const dc = Math.min(o.troi ? 3.2 * S : Math.max(0.2, L - 0.3 * S), 3.2 * S) / co; canh.scale.set(1, 1, Math.max(0.05, dc * (o.troi ? 1 : ph)));
    let sang = 0.95 * (1 - tan) * Math.min(1, d / 0.25); if (o.chap != null && t > o.chap) sang *= 0.72 + 0.28 * Math.abs(Math.sin(t * 9 + Math.sin(t * 5) * 2)); uni.a.value = sang; uni.t.value = t;
    for (let i = 0; i < 26; i++) { const ph2 = (t * 0.5 + hash(i, 3)) % 1, an = hash(i, 4) * 6.283; k.FX.emit(tam.clone().addScaledVector(dir, (ph2 - 0.1) * 0.9 * S).addScaledVector(side, Math.cos(an) * 0.45 * S).addScaledVector(up, Math.sin(an) * 0.45 * S), 0.018 * Math.sqrt(S), [0.8, 0.9, 1], sang * Math.sin(ph2 * 3.14) * 0.8); }
    if (tan > 0) for (let i = 0; i < 60; i++) k.FX.emit(tam.clone().add(V((hash(i, 1) - 0.5), (hash(i, 2) - 0.5), (hash(i, 3) - 0.5)).multiplyScalar(S * (0.8 + tan * 1.6))), 0.04 * (1 - tan), [0.85, 0.93, 1], 1 - tan); });
}
// nước đen loang trôi xuôi khi giặt áo tạp chất: o {vi, huong [dx, dz], tu, den, dai}
export function nuocDen(k, o) {
  const C = V3(o.vi), dv = V(o.huong?.[0] ?? 1, 0, o.huong?.[1] ?? 0).normalize(), sd = V(-dv.z, 0, dv.x); const L = o.dai ?? 3;
  k.capNhat.push(t => { if (!trong(t, o)) return; const a = Math.min(1, (t - (o.tu ?? 0)) / 0.8);
    for (let i = 0; i < 70; i++) { const ph = (t * 0.35 + hash(i, 1)) % 1; const p = C.clone().addScaledVector(dv, ph * L).addScaledVector(sd, (hash(i, 2) - 0.5) * (0.15 + ph * 0.7) + Math.sin(ph * 6 + i) * 0.05); p.y = C.y + 0.01; k.DUST.emit(p, 0.08 + ph * 0.18, [0.08, 0.08, 0.07], 0.55 * a * (1 - ph)); } });
}
// ===== chương 27–28 =====
// niệm khẩu quyết tầng hai: linh khí trong người gợn → chạy nhanh → sôi sùng sục, đổi xanh → cam đỏ; tới o.tat đứt đoạn, tắt lụi từng đốm: o {nv, tu, soi, tat, den}
export function soiKhi(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const d = t - (o.tu ?? 0); const soi = clamp((t - (o.soi ?? (o.tu ?? 0) + 1)) / 1.2, 0, 1); const tat = o.tat != null ? clamp((t - o.tat) / 1.0, 0, 1) : 0;
    const pha = o.pha != null ? clamp((t - o.pha) / 0.8, 0, 1) : 0; const mau = [lerp(lerp(0.4, 1, soi), 0.75, pha), lerp(lerp(1, 0.45, soi), 0.88, pha), lerp(lerp(0.6, 0.15, soi), 1, pha)]; const toc = 0.3 + soi * 1.6 - pha * 1.2;
    if (o.pha != null && t >= o.pha && t < o.pha + 1.2) { const C = nv.diem('hong'); const u = (t - o.pha) / 1.2; for (let i = 0; i < 60; i++) { const a = hash(i, 91) * 6.283, e = (hash(i, 92) - 0.5) * 2; const r = 0.08 + u * 0.5; k.FX.emit(C.clone().add(V(Math.cos(a) * r, e * r * 0.6, Math.sin(a) * r)), 0.03, [1, 1, 1], 0.9 * (1 - u)); } k.FX.emit(C, 0.6 * (1 - u) + 0.1, [0.85, 0.92, 1], 0.9 * (1 - u)); }
    for (let j = 0; j < BO_THAN.length - 1; j++) { const A = xuong(nv, BO_THAN[j]), B = xuong(nv, BO_THAN[j + 1]); if (!A || !B) continue;
      for (let i = 0; i < 14; i++) { if (hash(i, j + 30) < tat) continue; const ph = (t * toc * (0.6 + hash(i, j) * 0.6) + hash(i, j + 7)) % 1; const p = A.clone().lerp(B, ph).add(V(Math.sin(i * 5.1 + t * (2 + soi * 9)) * 0.03 * (1 + soi), Math.cos(i * 3.7 + t * (3 + soi * 11)) * 0.03 * (1 + soi), Math.cos(i * 4.3 + j) * 0.03));
        k.FX.emit(p, 0.02 + soi * 0.025, mau, 0.75 * (1 - tat)); if (soi > 0.4 && i % 4 === 0) k.FX.emit(p.clone().add(V(0, ((t * 2 + hash(i, j + 40)) % 1) * 0.08, 0)), 0.035 * soi, [1, 0.85, 0.6], 0.5 * (1 - tat)); } } });
}
// vật bay (ném/ dẫn lực): o {ten, duong: [[t, x, y, z], ...], xoay, co} — nội suy tuyến tính, có vòng cung y tự nhiên do điểm giữa
export function vatBay(k, o, doVat) {
  const obj = doVat(o.ten); if (o.co) obj.scale.setScalar(o.co); k.scene.add(obj); const D = o.duong;
  k.capNhat.push(t => { let i = 0; while (i < D.length - 2 && t > D[i + 1][0]) i++; const a = D[i], b = D[i + 1] || a; const u = clamp((t - a[0]) / ((b[0] - a[0]) || 1), 0, 1);
    obj.position.set(lerp(a[1], b[1], u), lerp(a[2], b[2], u) + (o.cung ?? 0.6) * Math.sin(Math.PI * u) * (i < (o.cung_doan ?? 1) ? 1 : 0), lerp(a[3], b[3], u)); const bay = t >= D[0][0] && t <= D[D.length - 1][0];
    if (bay) obj.rotation.set(t * (o.xoay ?? 5), t * (o.xoay ?? 5) * 0.7, 0); obj.visible = t >= (o.hien ?? -1) && t < (o.den ?? 1e9); });
}
// túi trữ vật hút đồ: luồng sáng xám xoáy từ vùng o.tu_vi (tâm, bán kính o.r) vào miệng túi (o.nv tay trái, hoặc o.vao): o {nv, tay, tu_vi, r, tu, den}
export function hutTui(k, ctx, o) {
  const A = V3(o.tu_vi); k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; const B = nv ? nv.diem(o.tay || 'tayT') : V3(o.vao); const d = t - (o.tu ?? 0);
    for (let i = 0; i < 80; i++) { const ph = (t * 1.1 + hash(i, 1)) % 1; const a = hash(i, 2) * 6.283 + ph * 5; const r = (o.r ?? 0.6) * (1 - ph); const p = A.clone().add(V(Math.cos(a) * r, (hash(i, 3) - 0.3) * 0.5 * (1 - ph), Math.sin(a) * r)).lerp(B, ph * ph);
      k.FX.emit(p, 0.03 + (1 - ph) * 0.04, [0.78, 0.78, 0.8], 0.55 * Math.min(1, d * 3) * Math.sin(Math.PI * ph)); } k.FX.emit(B, 0.15, [0.85, 0.85, 0.9], 0.5); });
}
// ===== chương 29–30 =====
// tuyết rơi lông ngỗng (vùng quanh máy); o.dat nv: bông tuyết tới cách người o.r thì dạt ra hai bên (dẫn lực tuỳ tâm), tuyết dưới chân cuộn thành vòng: o {tu, den, manh, dat, r}
export function tuyet(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const c = k.camera.position; const nv = o.dat && ctx.nv[o.dat]; const C = nv ? nv.root.getWorldPosition(V()) : null; const R = o.r ?? 1.3; const n = Math.floor(500 * (o.manh ?? 1));
    for (let i = 0; i < n; i++) { const x0 = c.x + (hash(i, 1) - 0.5) * 24, z0 = c.z + (hash(i, 2) - 0.5) * 24; const ph = (t * (0.08 + hash(i, 3) * 0.05) + hash(i, 4)) % 1; const p = V(x0 + Math.sin(t * 0.7 + i) * 0.4, 9 - ph * 9.2, z0 + Math.cos(t * 0.5 + i * 1.3) * 0.4);
      if (C) { const dx = p.x - C.x, dz = p.z - C.z, dd = Math.hypot(dx, dz); if (dd < R * 1.4 && p.y < 3.2) { const day = Math.max(0, 1 - dd / (R * 1.4)); const s = (R - dd * 0.6) * day; p.x += dx / (dd || 1) * s; p.z += dz / (dd || 1) * s; } }
      if (p.y < 0.02) continue; k.DUST.emit(p, 0.035 + hash(i, 5) * 0.03, [0.97, 0.98, 1], 0.9); }
    if (C) for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283 + t * 0.4; k.DUST.emit(V(C.x + Math.cos(a) * R, 0.06 + Math.sin(t * 3 + i) * 0.03, C.z + Math.sin(a) * R), 0.12, [0.95, 0.96, 1], 0.5); } });
}
// ===== chương 31–32 =====
// rồng tuyết: tuyết bốc lên từ mặt sân (vùng o.tu_vung [x0,x1,z0,z1]) cuộn thành dải rồng uốn lượn trên không rồi chui vào miệng chum o.vao: o {tu, den, tu_vung, vao, cao}
export function rongTuyet(k, o) {
  const vg = o.tu_vung || [-3, 3, -3, 3], B = V3(o.vao || [0, 1, 0]), H = o.cao ?? 3.2;
  const duong = u => { const a = u * 7.5; const c = V((vg[0] + vg[1]) / 2, 0, (vg[2] + vg[3]) / 2); const p = V(c.x + Math.cos(a) * 2.6 * (1 - u * 0.6), 0.3 + Math.sin(u * Math.PI) * H, c.z + Math.sin(a) * 1.8 * (1 - u * 0.6)); return p.lerp(B, Math.pow(Math.max(0, u - 0.7) / 0.3, 2)); };
  k.capNhat.push(t => { if (!trong(t, o)) return; const d = t - (o.tu ?? 0), dai = (o.den ?? (o.tu ?? 0) + 5) - (o.tu ?? 0); const dau = clamp(d / (dai * 0.85), 0, 1);
    for (let i = 0; i < 260; i++) { const u = dau - (i / 260) * 0.45; if (u < 0) continue; const p = duong(u); const r = 0.35 * Math.sin(Math.PI * clamp(i / 260 + 0.05, 0, 1)) + 0.08; const a = i * 2.4 + t * 3;
      p.add(V(Math.cos(a) * r, Math.sin(a * 1.3) * r, Math.sin(a) * r)); k.DUST.emit(p, 0.09 + r * 0.25, [0.95, 0.97, 1], 0.85); if (i % 5 === 0) k.FX.emit(p, 0.03, [0.9, 0.95, 1], 0.7); }
    if (dau > 0.02) { const h = duong(dau); for (let i = 0; i < 20; i++) k.DUST.emit(h.clone().add(V((hash(i, 1) - 0.5) * 0.5, (hash(i, 2) - 0.5) * 0.35, (hash(i, 3) - 0.5) * 0.5)), 0.16, [0.98, 0.99, 1], 0.9); for (const s of [-1, 1]) k.FX.emit(h.clone().add(V(s * 0.15, 0.12, 0)), 0.05, [0.7, 0.85, 1], 0.9); }
    for (let i = 0; i < 40; i++) { const ph = (t * 0.7 + hash(i, 4)) % 1; const x = lerp(vg[0], vg[1], hash(i, 5)), z = lerp(vg[2], vg[3], hash(i, 6)); k.DUST.emit(V(x, 0.05 + ph * 0.8, z), 0.12 + ph * 0.2, [0.95, 0.96, 1], 0.5 * (1 - ph)); } });
}
// quả cầu lửa cỡ nắm tay trên lòng bàn tay (o.nv, o.tay) từ o.tu; o.nem [t, x,y,z]: bay tới điểm rồi tắt: o {nv, tay, tu, den, nem}; o.vi [x,y,z]: lơ lửng tự do (không cần người); o.quanh [nv, r, tốc, pha]: xoay quanh người; o.co: cỡ
export function hoaCau(k, ctx, o) { // o {vi | nv+tay | quanh, tu, den, nem:[t,x,y,z], co, to}
  const uni = { t: { value: 0 }, s: { value: (o.tu ?? 0) * 3.1 + (o.quanh?.[3] ?? 0) } }; const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: uni, vertexShader: 'varying vec2 u; void main(){ u = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `varying vec2 u; uniform float t, s; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 4375.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      void main(){ float r = length(u), g = n(u * 3.2 + vec2(s, -t * 3.2)) * 0.6 + n(u * 7.0 + vec2(-s, -t * 5.0)) * 0.4; float d = 0.5 + (g - 0.4) * 0.55 + max(0.0, u.y) * 0.18 * g - r; if (d < 0.0) discard; vec3 c = d > 0.36 ? vec3(1.0, 0.96, 0.72) : d > 0.2 ? vec3(1.0, 0.74, 0.22) : d > 0.07 ? vec3(1.0, 0.44, 0.08) : vec3(0.82, 0.16, 0.04); gl_FragColor = vec4(c, 0.96); }` })); m.renderOrder = 6; m.userData.khongTinh = 1; k.scene.add(m); let anh = false, truocP = null; const huongBay = V(0, 0, 0);
  k.capNhat.push(() => { m.visible = anh; anh = false; });
  k.capNhat.unshift(t => { if (!trong(t, o)) return; const nv = o.nv && ctx.nv[o.nv]; let P; if (o.quanh) { const Q = ctx.nv[o.quanh[0]]; if (!Q) return; const an = t * (o.quanh[2] ?? 2) + (o.quanh[3] ?? 0); P = Q.root.position.clone().add(V(Math.cos(an) * o.quanh[1], 1.5 + Math.sin(an * 2) * 0.1, Math.sin(an) * o.quanh[1])); } else if (o.vi) P = V3(o.vi); else if (nv) P = nv.diem(o.tay || 'tayP').add(V(0, 0.08, 0)); else return; const a = Math.min(1, (t - (o.tu ?? 0)) / 0.3) * (o.co ?? 1);
    if (o.nem && t >= o.nem[0]) { const u = clamp((t - o.nem[0]) / 0.5, 0, 1); P = P.lerp(V(o.nem[1], o.nem[2], o.nem[3]), u); P.y += Math.sin(Math.PI * u) * 0.3; if (u >= 1) return; }
    anh = true; m.position.copy(P); m.scale.setScalar(0.34 * a * (o.to ?? 1)); m.quaternion.copy(k.camera.quaternion); uni.t.value = t; // thân cầu lửa: mặt phẳng hướng máy, lõi vàng + lưỡi lửa cuộn
    if (truocP) { const v = P.clone().sub(truocP); if (v.length() > 0.02) huongBay.copy(v.normalize()); else huongBay.multiplyScalar(0.9); } truocP = P.clone(); const nhanh = huongBay.length() > 0.5;
    for (let i = 0; i < 26; i++) { const ph = (t * 1.6 + hash(i, 1)) % 1; const q = P.clone().add(V((hash(i, 2) - 0.5) * 0.16 * a, 0, (hash(i, 3) - 0.5) * 0.16 * a)); if (nhanh) q.addScaledVector(huongBay, -ph * 1.3 * a); q.y += ph * (nhanh ? 0.15 : 0.45) * a; k.FX.emit(q, (0.07 * (1 - ph) + 0.01) * a, [1, 0.35 + 0.4 * (1 - ph), 0.1], 0.55 * (1 - ph)); }
    k.FX.emit(P, 0.55 * a, [1, 0.42, 0.1], 0.22); });
}
// hơi nước bốc mù mịt (chum tuyết tan): o {vi, tu, den, r}
export function hoiNuoc(k, o) {
  const C = V3(o.vi); k.capNhat.push(t => { if (!trong(t, o)) return; const d = t - (o.tu ?? 0); const a = Math.min(1, d / 0.4) * (o.den ? Math.min(1, (o.den - t) / 0.8) : 1);
    for (let i = 0; i < 50; i++) { const ph = (t * 0.45 + hash(i, 1)) % 1; k.DUST.emit(C.clone().add(V((hash(i, 2) - 0.5) * (o.r ?? 0.6) + Math.sin(t + i) * ph * 0.3, ph * 2.2, (hash(i, 3) - 0.5) * (o.r ?? 0.6))), 0.25 + ph * 0.8, [0.92, 0.94, 0.96], 0.42 * (1 - ph) * a); } });
}
// hoá hình hoá thanh đan: sương đen đặc bùng từ người (o.tu), nuốt trọn thành khối bóng đen hình người (ẩn mesh nhân vật sau khi sương dày): o {nv, tu, an (giây ẩn người, mặc định tu+0.9), tay (tay lộ ra khỏi sương từ giây này)}
export function suongDen(k, ctx, o) {
  k.capNhat.push(t => { const nv = ctx.nv[o.nv]; if (!nv) return; const d = t - (o.tu ?? 0); if (d < 0) return; const day = clamp(d / 0.9, 0, 1); const an = t >= (o.an ?? (o.tu ?? 0) + 0.9);
    nv.vrm.scene.visible = !an; if (an && !nv._anTay && o.tay != null && t >= o.tay) { nv.vrm.scene.visible = true; nv.vrm.scene.traverse(m => { if (m.isMesh) m.visible = false; }); nv._anTay = true; }
    if (an && o.tay == null) { const q = nv.root.position; veBong(k, { x: q.x, y0: q.y, z: q.z, s: Math.max(0.8, (nv.diem('dau').y - q.y + 0.1) / 1.66), j: 40 + (o.nv.charCodeAt(1) || 0), dam: 1 }, t); return; }
    { const R = V().setFromMatrixColumn(k.camera.matrixWorld, 0), U = V().setFromMatrixColumn(k.camera.matrixWorld, 1); for (let j = 0; j < BO_THAN.length; j++) { const A = xuong(nv, BO_THAN[j]); if (!A) continue; for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; const r = (j < 5 ? 0.2 : 0.13) * (0.6 + 0.4 * day); k.DUST.emit(A.clone().addScaledVector(R, Math.cos(a) * r).addScaledVector(U, Math.sin(a) * r), 0.17, Math.cos(a) > 0 ? [0.42, 0.5, 0.72] : [0.24, 0.29, 0.46], 0.4 * day); } } } // viền trăng (vẽ trước, thân đen đè lên)
    for (let j = 0; j < BO_THAN.length; j++) { const A = xuong(nv, BO_THAN[j]); if (!A) continue; const n = j < 5 ? 16 : 9;
      for (let i = 0; i < n; i++) { const ph = (t * 0.35 + hash(i, j)) % 1; const r = (0.06 + hash(i, j + 1) * 0.16) * (0.4 + day * 0.8) + (d < 1 ? (1 - day) * ph * 0.6 : 0); const a = hash(i, j + 2) * 6.283 + t * 0.6;
        k.DUST.emit(A.clone().add(V(Math.cos(a) * r, (hash(i, j + 3) - 0.5) * 0.18 + ph * 0.08, Math.sin(a) * r)), 0.12 + day * 0.1, [0.03 + hash(i, j + 7) * 0.05, 0.035 + hash(i, j + 7) * 0.055, 0.05 + hash(i, j + 7) * 0.09], 0.65 + day * 0.3); } }
    if (day >= 1) { const H = nv.diem('dau'); const ve = k.camera.position.clone().sub(H); const L = ve.length(); if (L < 1.6) { ve.multiplyScalar(0.17 / L); const R = V().setFromMatrixColumn(k.camera.matrixWorld, 0); // cận mặt: che kín mũi miệng (mũi chọc ra khỏi lớp sương), chỉ hở đôi mắt
      for (let i = 0; i < 45; i++) { const u = (i % 9 - 4) * 0.03 + Math.sin(t * 0.7 + i) * 0.004, y = -0.043 - Math.floor(i / 9) * 0.034 + Math.sin(t * 0.8 + i * 1.7) * 0.005; k.DUST.emit(H.clone().add(ve).addScaledVector(R, u).add(V(0, y, 0)), 0.1, [0.03, 0.034, 0.05], 0.85); } } } // lưới đều, không để hở mũi
    for (const f of ['leftFoot', 'rightFoot']) { const F = xuong(nv, f); if (F) for (let i = 0; i < 5; i++) k.DUST.emit(F.clone().add(V((hash(i, 60) - 0.5) * 0.3, 0.05, (hash(i, 61) - 0.5) * 0.3)), 0.2, [0.04, 0.04, 0.05], 0.5 * day); } });
}
// ma trơi: đốm lửa xanh nhạt lơ lửng trôi chậm: o {vi: [[x,y,z],...]}
export function maTroi(k, o) {
  const P = (o.vi || []).map(V3); k.capNhat.push(t => { P.forEach((p, i) => { const q = p.clone().add(V(Math.sin(t * 0.5 + i) * 0.3, Math.sin(t * 0.8 + i * 2) * 0.2, Math.cos(t * 0.4 + i) * 0.3)); k.FX.emit(q, 0.12, [0.5, 0.9, 1], 0.8); k.FX.emit(q, 0.5, [0.3, 0.7, 1], 0.2);
    for (let j = 0; j < 5; j++) { const ph = (t * 1.2 + hash(i, j)) % 1; k.FX.emit(q.clone().add(V(0, ph * 0.2, 0)), 0.06 * (1 - ph), [0.6, 0.95, 1], 0.6 * (1 - ph)); } }); });
}
// ngọc giản áp trán: chuỗi chữ sáng tràn vào đầu: o {nv, tu, den}
export function ngocGian(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const H = nv.diem('dau'); const f = V(0, 0, 1).applyQuaternion(nv.root.getWorldQuaternion(new THREE.Quaternion())); const T = H.clone().addScaledVector(f, 0.12);
    for (let i = 0; i < 60; i++) { const ph = (t * 0.9 + hash(i, 1)) % 1; const a = hash(i, 2) * 6.283; const r = 0.5 * (1 - ph); k.FX.emit(T.clone().add(V(Math.cos(a) * r, Math.sin(a) * r * 0.7 + 0.05, Math.sin(a * 2) * r * 0.3)), 0.025, [0.75, 1, 0.85], 0.8 * Math.sin(Math.PI * ph)); }
    k.FX.emit(T, 0.2, [0.6, 1, 0.75], 0.6); });
}
// đám bóng đen (người đã uống hoá hình hoá thanh đan, không cần mô hình): khối sương đen hình người đứng yên, thở nhẹ; o.rung [t0,t1]: rung lên (cười khẩy); o.chom [t0,t1]: chồm tới + giơ tay
// nửa bề rộng bóng theo độ cao (1.7 m): áo choàng loe dưới, thắt eo, vai rộng, cổ thắt, đầu trùm mũ
const MOC_BONG = [[0.05, 0.31], [0.5, 0.25], [0.95, 0.2], [1.2, 0.235], [1.36, 0.19], [1.43, 0.1], [1.52, 0.125], [1.62, 0.125], [1.72, 0.07]];
const rongBong = y => { for (let q = 1; q < MOC_BONG.length; q++) if (y <= MOC_BONG[q][0]) { const [a, wa] = MOC_BONG[q - 1], [b, wb] = MOC_BONG[q]; return wa + (wb - wa) * clamp((y - a) / (b - a), 0, 1); } return 0.06; };
const _pb = V(), _rb = V();
// một bóng người: b {x, y0, z, s (cỡ), j (hạt giống), beo, dx, lean, gio, dam (0–1)}
function veBong(k, b, t) {
  const R = _rb.setFromMatrixColumn(k.camera.matrixWorld, 0); const { s, j, dx = 0, lean = 0, dam = 1 } = b; const bw = b.beo ?? 1, tho = Math.sin(t * 1.3 + j) * 0.008, ng = (hash(j, 21) - 0.5) * 0.05; // ng: nghiêng riêng từng người
  const dat = (y, w, r, m, a) => { const u = w * s + ng * y; _pb.set(b.x + dx + lean * y + R.x * u, (b.y0 || 0) + (y + tho) * s, b.z + R.z * u); k.DUST.emit(_pb, r * s, m, a * dam); };
  for (let i = 0; i < 34; i++) { const y = 0.08 + (i / 33) * 1.64; const w = rongBong(y) * (y < 1.4 ? bw : 1) + 0.03; for (const c of [-1, 1]) dat(y, c * w + (hash(i, j + 30) - 0.5) * 0.03, 0.15, c > 0 ? [0.42, 0.5, 0.72] : [0.22, 0.27, 0.44], 0.22 + 0.3 * hash(i, j + 31)); } // viền trăng đứt đoạn
  for (let i = 0; i < 30; i++) { const y = 0.06 + (i / 29) * 1.62; const w = rongBong(y) * (y < 1.4 ? bw : 1); const n = w > 0.15 ? 4 : 3; for (let q = 0; q < n; q++) { const u = (q / (n - 1) - 0.5) * (w > 0.15 ? 1.35 : 0.9); const la = 0.03 + 0.05 * (0.5 + 0.5 * Math.sin(y * 9 + u * 5 + j + t * 0.7)); dat(y, u * w + Math.sin(t * 0.9 + i + j) * 0.01, 0.13 + w * 0.55, [la, la * 1.1, la * 1.7], 0.85); } }
  for (let i = 0; i < 9; i++) { const ph = (t * 0.35 + hash(i, j + 9)) % 1; dat(0.1 + ph * 1.8, (hash(i, j + 3) - 0.5) * 0.8, 0.34 * (1 - ph * 0.6), [0.09, 0.1, 0.16], 0.4 * Math.sin(Math.PI * ph)); } // khói vờn
  if (b.gio) for (let q = 0; q < 6; q++) dat(1.2 + q * 0.1, 0.24 + q * 0.03, 0.13, [0.06, 0.07, 0.11], 0.85);
}
export function damBong(k, o) {
  const dong = (o.vi || []).length > 4; // đám đông: lệch chỗ, cao thấp, béo gầy khác nhau
  const L = (o.vi || []).map((q, j) => ({ x: q[0] + (dong ? (hash(j, 11) - 0.5) * 0.35 : 0), z: q[1] + (dong ? (hash(j, 12) - 0.6) * 0.9 : 0), s: (q[2] ?? 1.7) / 1.7 * (dong ? 0.88 + hash(j, 13) * 0.2 : 1), beo: dong ? 0.85 + hash(j, 14) * 0.45 : 1, j }));
  k.capNhat.push(t => { const rung = o.rung && t >= o.rung[0] && t <= o.rung[1]; const chom = o.chom && t >= o.chom[0] && t <= o.chom[1]; const C = k.camera.position;
    L.sort((a, b) => Math.hypot(b.x - C.x, b.z - C.z) - Math.hypot(a.x - C.x, a.z - C.z)); // vẽ xa trước, gần sau → viền sáng người gần tách khỏi người xa
    for (const b of L) { b.dx = rung ? Math.sin(t * 22 + b.j) * 0.02 : 0; b.lean = chom ? 0.12 * Math.sin(Math.PI * clamp((t - o.chom[0]) / 0.6, 0, 1)) : 0; b.gio = chom && b.j % 2 === 0; veBong(k, b, t); } });
}
// ===== chương 35–36 =====
// màn sáng trắng khổng lồ (chưởng môn "Khai!"; o.bay_sac [[t0,t1]...] chớp bảy sắc khi bị nện; o.nut t: nứt mạng nhện từ đỉnh; o.vo t: vỡ như gương, mảnh rơi lấp lánh): vòm trắng úp xuống trùm vùng o.vi bán kính o.r từ o.tu (bung trong 0.6s); o.khu: gợn sóng lấp loá rồi biến mất
export function manSang(k, o) {
  const C = V3(o.vi), R = o.r ?? 5; const mat = { color: new THREE.Color(o.mau ?? 0xfff8ec), opacity: 0 }, um = { c: { value: mat.color }, a: { value: 0 }, t: { value: 0 }, bs: { value: 0 } };
  const vl = new THREE.ShaderMaterial({ uniforms: um, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: 'varying vec3 q; varying vec3 n; varying vec3 e; void main(){ q = position; vec4 m = modelViewMatrix * vec4(position, 1.0); e = -m.xyz; n = normalMatrix * normal; gl_Position = projectionMatrix * m; }',
    fragmentShader: NHIEU_GLSL + 'varying vec3 q; varying vec3 n; varying vec3 e; uniform vec3 c; uniform float a; uniform float t; uniform float bs; float luc(vec2 p){ p = abs(p); return max(dot(p, vec2(0.5, 0.8660254)), p.x); } void main(){ vec3 d = normalize(q); float f = pow(1.0 - abs(dot(normalize(n), normalize(e))), 2.4); vec2 uv = d.xz / (1.0 + d.y) * 11.0; vec2 r = vec2(1.0, 1.7320508), h = r * 0.5; vec2 A = mod(uv, r) - h, B = mod(uv - h, r) - h; vec2 g = dot(A, A) < dot(B, B) ? A : B; vec2 o = uv - g; float vien = smoothstep(0.42, 0.495, luc(g)); float nhay = 0.5 + 0.5 * sin(t * 1.6 + fract(sin(dot(o, vec2(12.9, 78.2))) * 43758.5) * 6.28); float may = fb(d * 3.0 + vec3(0.0, -t * 0.25, t * 0.1)); float chay = smoothstep(0.9, 1.0, sin(d.y * 9.0 - t * 2.2)); float s = f * 1.15 + vien * (0.1 + 0.3 * nhay * may) + may * may * 0.22 + chay * 0.1 + smoothstep(0.05, 0.0, d.y) * 0.5; vec3 cv = 0.5 + 0.5 * cos(6.283 * (d.y * 1.3 + may * 0.9 - t * 1.1 + vec3(0.0, 0.33, 0.67))); vec3 k = mix(c * vec3(0.72, 0.88, 1.0), cv * 1.3, bs); gl_FragColor = vec4(k, clamp(s * a * 2.1, 0.0, 1.0)); }' });
  const vom = new THREE.Mesh(new THREE.SphereGeometry(1, 72, 36, 0, Math.PI * 2, 0, Math.PI / 2), vl); vom.position.copy(C); vom.visible = false; k.scene.add(vom);
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0) { vom.visible = false; return; } const u = clamp(d / 0.6, 0, 1); const khu = o.khu != null ? clamp((t - o.khu) / 0.8, 0, 1) : 0; vom.visible = khu < 1;
    vom.scale.setScalar(R * (0.2 + 0.8 * u) * (1 + khu * 0.15)); mat.opacity = (0.35 + 0.1 * Math.sin(t * 9)) * (1 - khu) * u; let bs = 0; for (const [b0, b1] of (o.bay_sac || [])) if (t >= b0 && t <= b1) bs = Math.max(bs, Math.sin(Math.PI * (t - b0) / (b1 - b0))); if (bs > 0) { mat.color.setHSL((t * 3.7) % 1, 0.9, 0.6); mat.opacity = Math.min(0.9, mat.opacity + 0.35 * bs * (0.6 + 0.4 * Math.sin(t * 41))); for (let i = 0; i < 60; i++) { const a2 = hash(i, 7) * 6.283, e2 = hash(i, 8) * 1.4; const q = C.clone().add(V(Math.cos(a2) * Math.cos(e2) * R, Math.sin(e2) * R, Math.sin(a2) * Math.cos(e2) * R)); const hh = (i / 7 + t * 2) % 1; const cc = new THREE.Color().setHSL(hh, 1, 0.6); k.FX.emit(q, 0.5 * R / 10, [cc.r, cc.g, cc.b], bs); } } else if (o.mau == null) mat.color.setHex(0xfff8ec); um.a.value = mat.opacity; um.t.value = t; um.bs.value = Math.min(1, bs);
    if (o.nut != null && t >= o.nut) { const dn = Math.min(1, (t - o.nut) / 1.2) * (o.vo != null && t >= o.vo ? 0 : 1); for (let n = 0; n < 14; n++) { const a0 = n / 14 * 6.283 + hash(n, 51) * 0.3; for (let st = 0; st < 26; st++) { const u = st / 25; if (u > dn) break; const e = Math.PI / 2 - u * 1.45, a1 = a0 + Math.sin(u * 9 + n) * 0.08; k.FX.emit(C.clone().add(V(Math.cos(a1) * Math.cos(e) * R, Math.sin(e) * R, Math.sin(a1) * Math.cos(e) * R)), 0.3 * R / 10, [1, 1, 1], 1); } } for (let v = 1; v < 5; v++) { const e = Math.PI / 2 - v * 0.3; if (v * 0.25 > dn) break; for (let n = 0; n < 40; n++) { const a1 = n / 40 * 6.283; if (hash(n, v) < 0.35) continue; k.FX.emit(C.clone().add(V(Math.cos(a1) * Math.cos(e) * R, Math.sin(e) * R, Math.sin(a1) * Math.cos(e) * R)), 0.12 * R / 10, [1, 1, 1], 0.7); } } }
    if (o.vo != null && t >= o.vo) { const dv = t - o.vo; vom.visible = false; if (dv < 3.5) for (let i = 0; i < 160; i++) { const a2 = hash(i, 61) * 6.283, e2 = hash(i, 62) * 1.5; const q = C.clone().add(V(Math.cos(a2) * Math.cos(e2) * R * (1 + dv * 0.05), Math.sin(e2) * R - 4.9 * dv * dv * (0.3 + hash(i, 63)), Math.sin(a2) * Math.cos(e2) * R * (1 + dv * 0.05))); const lap = 0.5 + 0.5 * Math.sin(t * 20 + i); k.FX.emit(q, 0.8 * R / 10 * (0.5 + hash(i, 64)), [0.85 + 0.15 * lap, 0.95, 1], Math.min(1, 1.4 * (1 - dv / 3.5) * (0.4 + lap))); } }
    for (let i = 0; i < 80; i++) { const a = hash(i, 1) * 6.283, e = hash(i, 2) * 1.5; const p = C.clone().add(V(Math.cos(a) * Math.cos(e) * R * u, Math.sin(e) * R * u, Math.sin(a) * Math.cos(e) * R * u)); k.FX.emit(p, 0.12 * Math.max(1, R / 6), [1, 0.97, 0.9], 0.6 * (1 - khu)); }
    if (o.xoay) for (let i = 0; i < 120; i++) { const vong = i % 4, a = i / 30 * 6.283 + t * (0.8 + vong * 0.3) * (vong % 2 ? -1 : 1), r = R * (0.25 + vong * 0.18) * u; k.FX.emit(C.clone().add(V(Math.cos(a) * r, R * 0.75 * u - vong * 0.15, Math.sin(a) * r)), 0.09, [1, 0.82, 0.3], 0.85 * (1 - khu)); } }); // o.xoay: ký hiệu vàng ghép thành vòng xoáy
}
// lực cản vô hình (bình cảnh): tấm màn sương xám gợn như mặt nước hiện trước ngực người niệm quyết, đẩy linh khí dội lại: o {nv, tu, den}
export function manChan(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const C = nv.diem('hong').add(V(0, 0.1, 0)); const d = t - (o.tu ?? 0); const a = Math.min(1, d / 0.5);
    for (let i = 0; i < 70; i++) { const an = hash(i, 1) * 6.283, r = 0.1 + hash(i, 2) * 0.35; const gon = Math.sin(r * 30 - t * 8) * 0.02; k.FX.emit(C.clone().add(V(Math.cos(an) * r, Math.sin(an) * r * 0.8 + gon, 0.06 + gon)), 0.035, [0.75, 0.75, 0.78], 0.5 * a); }
    for (let i = 0; i < 20; i++) { const ph = (t * 1.5 + hash(i, 3)) % 1; const an = hash(i, 4) * 6.283; k.FX.emit(C.clone().add(V(Math.cos(an) * 0.08 * (1 + ph * 3), Math.sin(an) * 0.08 * (1 + ph * 3), 0)), 0.03, [0.5, 0.75, 1], 0.6 * (1 - ph)); } });
}

// ===== chương 39–40 =====
// rết nghìn chân trăm trượng đạp mây đen: thân nhiều đốt giáp đen bóng, chân lặp gợn sóng; o {duong: [[t, x,y,z], ...], co, dot, tu, den, nam (đáp xuống nằm im từ giây này)}
// ống thuôn qua các điểm (râu, kìm, chân gập): r0 gốc → r1 ngọn
function ongThuon(diem, r0, r1, doan = 10, canh = 7, tron = true) { const c = tron ? new THREE.CatmullRomCurve3(diem) : (() => { const q = new THREE.CurvePath(); for (let i = 1; i < diem.length; i++) q.add(new THREE.LineCurve3(diem[i - 1], diem[i])); return q; })();
  const g = new THREE.TubeGeometry(c, doan, 1, canh, false), P = g.attributes.position, tam = V(), q = V(); for (let i = 0; i <= doan; i++) { c.getPointAt(i / doan, tam); const r = lerp(r0, r1, i / doan); for (let j = 0; j <= canh; j++) { const n = i * (canh + 1) + j; q.fromBufferAttribute(P, n).sub(tam).multiplyScalar(r).add(tam); P.setXYZ(n, q.x, q.y, q.z); } } g.computeVertexNormals(); return g; }
function gop(ds) { const p = [], n = []; for (const g0 of ds) { const g = g0.index ? g0.toNonIndexed() : g0; p.push(...g.attributes.position.array); n.push(...g.attributes.normal.array); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); return g; }
const bau = (sx, sy, sz, x = 0, y = 0, z = 0, rx = 0) => { const g = new THREE.SphereGeometry(1, 20, 12); g.scale(sx, sy, sz); if (rx) g.rotateX(rx); g.translate(x, y, z); return g; };
export function retKhong(k, o) {
  const N = o.dot ?? 48, co = o.co ?? 1, g = new THREE.Group(); k.scene.add(g); // mô hình (Mac dựng lại 02/01): vỏ giáp xếp lớp viền đỏ, chân gập khớp cam, đầu dẹt có hàm kìm + râu cong
  const den = toon(0x191920), doS = toon(0x521410), cam = toon(0x6e3212), dauM = toon(0x3e1112), vien = new THREE.MeshBasicMaterial({ color: 0x050508, side: THREE.BackSide });
  const gai = s => { const c = new THREE.ConeGeometry(0.12, 0.55, 7); c.rotateZ(-s * 1.9); c.translate(s * 1.0, 0.0, -0.22); return c; };
  const VO = gop([bau(0.95, 0.44, 0.74, 0, 0.06, 0, -0.13), bau(0.3, 0.12, 0.62, 0, 0.42, -0.04, -0.13), gai(1), gai(-1)]), BUNG = gop([bau(0.99, 0.36, 0.3, 0, 0.03, -0.5), bau(0.72, 0.34, 0.7, 0, -0.16, 0)]), VIEN = bau(1.0, 0.49, 0.79, 0, 0.06, 0, -0.13);
  const CHAN = {}; for (const s of [-1, 1]) CHAN[s] = ongThuon([V(0, 0, 0), V(s * 0.72, 0.34, 0.04), V(s * 1.12, -0.5, -0.04)], 0.12, 0.025, 12, 6, false);
  const DAU = gop([bau(0.98, 0.42, 0.95, 0, 0.08, 0.1), bau(0.3, 0.14, 0.5, 0.45, 0.4, 0.35, 0.25), bau(0.3, 0.14, 0.5, -0.45, 0.4, 0.35, 0.25), bau(0.55, 0.2, 0.4, 0, -0.18, 0.75)]), DAUV = bau(1.03, 0.47, 1.0, 0, 0.08, 0.1);
  const KIM = []; const DOT = []; for (let i = 0; i < N; i++) { const d = new THREE.Group(), them = (geo, mat, cha = d, bong = false) => { const m = new THREE.Mesh(geo, mat); m.castShadow = bong; cha.add(m); return m; }; const L = [];
    if (i === 0) { them(DAU, dauM, d, true); them(DAUV, vien); const mat = new THREE.MeshBasicMaterial({ color: 0xff5a18 }), ngu = new THREE.MeshBasicMaterial({ color: 0x1a0500 }); for (const s of [-1, 1]) { them(bau(0.15, 0.13, 0.15, s * 0.55, 0.3, 0.76), mat); them(bau(0.035, 0.1, 0.05, s * 0.57, 0.3, 0.895), ngu); them(ongThuon([V(s * 0.3, 0.3, 0.85), V(s * 0.6, 0.95, 1.5), V(s * 1.15, 1.0, 2.3), V(s * 1.7, 0.55, 3.0)], 0.045, 0.01, 20), dauM);
        const h = new THREE.Group(); h.position.set(s * 0.55, -0.12, 0.7); d.add(h); const kg = ongThuon([V(0, 0, 0), V(s * 0.42, -0.04, 0.45), V(s * 0.2, -0.08, 0.95), V(-s * 0.35, -0.1, 1.15)], 0.19, 0.02, 16, 9); them(kg, cam, h, true); KIM.push([h, s]); them(ongThuon([V(s * 0.2, -0.25, 0.95), V(s * 0.2, -0.42, 1.08), V(s * 0.1, -0.55, 1.05)], 0.06, 0.01, 6), new THREE.MeshBasicMaterial({ color: 0xe8dcc0 })); } }
    else { const cs = i < 2 ? 0.9 : i > N - 7 ? 1 - (i - (N - 7)) * 0.07 : 1; const th = new THREE.Group(); th.scale.set(cs, cs, 1); d.add(th); them(VO, den, th, true); them(BUNG, doS, th); them(VIEN, vien, th);
      for (const s of [-1, 1]) for (const z of (i > 24 ? [0] : [-0.28, 0.28])) { const c = them(CHAN[s], cam, d, true); c.position.set(0.72 * s * cs, -0.08, z); L.push([c, s, z]); }
      if (i === N - 1) for (const s of [-1, 1]) them(ongThuon([V(s * 0.3, 0, -0.5), V(s * 0.7, 0.35, -1.4), V(s * 1.1, 0.1, -2.6)], 0.11, 0.015, 14), cam); }
    d.scale.setScalar(co); g.add(d); DOT.push([d, L]); }
  const D = o.duong; const viTri = t => { let i = 0; while (i < D.length - 2 && t > D[i + 1][0]) i++; const a = D[i], b = D[i + 1] || a; const u = clamp((t - a[0]) / ((b[0] - a[0]) || 1), 0, 1); return V(lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)); };
  // thân trải theo QUÃNG ĐƯỜNG (không theo giây): bay chậm/ lượn tại chỗ thân vẫn dài, không dồn cục; đường ngắn thì thân vắt ngang theo o.than
  const Q = D.map(d => V(d[1], d[2], d[3])), LD = [0]; for (let i = 1; i < Q.length; i++) LD.push(LD[i - 1] + Q[i].distanceTo(Q[i - 1])); const tong = LD[LD.length - 1], CACH = 1.15 * co;
  const sau = o.than ? V(...o.than).normalize() : tong < 10 * co ? V(1, 0.1, -0.3).normalize() : Q[0].clone().sub(Q[1]).normalize(); const ngang = V(-sau.z, 0, sau.x).normalize();
  const quang = t => { let i = 0; while (i < D.length - 2 && t > D[i + 1][0]) i++; const a = D[i], b = D[i + 1] || a; return lerp(LD[i], LD[i + 1] ?? LD[i], clamp((t - a[0]) / ((b[0] - a[0]) || 1), 0, 1)); };
  const taiQ = s => { if (s <= 0 || Q.length < 2) return Q[0].clone().addScaledVector(sau, -s); let i = 0; while (i < Q.length - 2 && s > LD[i + 1]) i++; return Q[i].clone().lerp(Q[i + 1], clamp((s - LD[i]) / ((LD[i + 1] - LD[i]) || 1), 0, 1)); };
  k.capNhat.push(t => { const on = t >= (o.tu ?? -1) && t <= (o.den ?? 1e9); g.visible = on; if (!on) return; const nam = o.nam != null && t >= o.nam; const un = nam ? (o.nam <= 0 ? 1 : clamp((t - o.nam) / 0.5, 0, 1)) : 0; /* nam ≤ 0: đã nằm sẵn từ khung đầu */ const sh = quang(t);
    const P = []; for (let i = 0; i < N; i++) { const bien = Math.min(1, i / 8); const p = taiQ(sh - i * CACH).addScaledVector(ngang, Math.sin(t * 1.3 - i * 0.22) * 3.2 * co * bien).add(V(0, Math.sin(t * 1.6 - i * 0.3) * 1.5 * co * bien, 0));
      if (un) { const P0 = viTri(o.nam); const dir = o.than ? V(o.than[0], 0, o.than[2] ?? o.than[1]) : viTri(o.nam - 0.3).sub(P0); dir.y = 0; if (dir.lengthSq() < 1e-6) dir.set(1, 0, 0); dir.normalize(); const nx = V(-dir.z, 0, dir.x); const L0 = i * CACH, TH = 2.6 * co, RC = 2.1 * co, gc = (L0 - TH) / RC, cuon = o.than && o.cuon !== false && gc > 0; // có o.than: thân cuộn khoanh chồng lên nhau trong sân (o.cuon:false = duỗi thẳng)
        p.lerp(P0.clone().addScaledVector(dir, cuon ? TH + Math.sin(gc) * RC : L0).addScaledVector(nx, cuon ? -(1 - Math.cos(gc)) * RC * (o.cuon ?? 1) : Math.sin(i * 0.3) * 1.3 * co * Math.min(1, i / 6) * (o.than ? 0 : 1)).add(V(0, cuon ? Math.max(0, gc - 0.6) / 6.283 * 0.95 * co : 0, 0)).add(V(0, i === 0 ? 0.28 * co + Math.sin(t * 1.3) * 0.03 * co : i === 1 ? 0.14 * co : 0, 0)), un); } P.push(p); }
    for (let i = 0; i < N; i++) { const [d, L] = DOT[i]; d.position.copy(P[i]); d.lookAt(i ? P[i - 1] : P[0].clone().multiplyScalar(2).sub(P[1])); const nhip = nam ? 1.5 : 12, bd = nam ? 0.12 : 0.42; for (const [c, sd, z] of L) { const ph = t * nhip + i * 0.7 + z * 2 + (sd > 0 ? 1.6 : 0); c.rotation.y = sd * bd * Math.sin(ph); c.rotation.z = sd * (nam ? 0 : -0.25) + sd * bd * 0.5 * Math.cos(ph); } }
    for (const [h, s] of KIM) h.rotation.y = s * (0.12 + 0.16 * Math.sin(t * 2.2) + 0.08 * Math.sin(t * 7));
    if (!nam) for (let i = 0; i < 90; i++) { const c0 = P[Math.floor(hash(i, 1) * N)]; k.DUST.emit(c0.clone().add(V((hash(i, 4) - 0.5) * 6 * co, -2.2 * co - hash(i, 2) * 1.8 * co, (hash(i, 3) - 0.5) * 6 * co)), 4.2 * co, [0.13, 0.13, 0.17], 0.22); } });
}
// rồng tím hoá từ kiếm quang: dải hạt tím cuộn quanh bầu trời, đầu có sừng, gầm (sóng tím): o {tam:[x,y,z], r, tu, den, gam, thu (giây thu về thành kiếm tới o.ve)}
export function rongTim(k, o) { // rồng có hình khối: thân ống vảy chuốt đuôi, gờ lưng, bốn chân vuốt, đầu có mõm/ sừng nai/ râu/ bờm; tím sáng viền, hạt khí bám thưa
  const C = V3(o.tam || [0, 30, -20]), R = o.r ?? 25, TO = R * 0.092 * (o.co ?? 1), M1 = new THREE.Color(...(o.mau || [0.6, 0.3, 1])), M2 = new THREE.Color(...(o.mau2 || [0.9, 0.7, 1]));
  const un = { t: { value: 0 }, mo: { value: 1 }, m1: { value: M1 }, m2: { value: M2 }, than: { value: 1 } };
  const vat = than => new THREE.ShaderMaterial({ uniforms: { ...un, than: { value: than } }, transparent: true, side: THREE.DoubleSide, vertexShader: 'varying vec3 n; varying vec3 v; varying vec2 w; varying float nc; void main(){ w = uv; vec4 m = modelViewMatrix * vec4(position, 1.0); v = -m.xyz; n = normalize(normalMatrix * normal); nc = normalize(mat3(modelMatrix) * normal).y; gl_Position = projectionMatrix * m; }',
    fragmentShader: 'varying vec3 n; varying vec3 v; varying vec2 w; varying float nc; uniform float t, mo, than; uniform vec3 m1, m2; void main(){ vec3 N = normalize(n); if (!gl_FrontFacing) N = -N; float f = pow(1.0 - abs(dot(N, normalize(v))), 2.2); float s = smoothstep(-0.5, 0.9, nc); vec3 c = mix(m1 * 0.16, m1 * 0.62, s); if (than > 0.5) { vec2 g = vec2(w.x * 110.0, w.y * 12.0); g.x += 0.5 * mod(floor(g.y), 2.0); vec2 q = fract(g) - vec2(0.15, 0.5); float d = length(q * vec2(0.9, 1.1)); float vay = smoothstep(0.62, 0.3, d); c *= 0.45 + 0.75 * vay; c += m2 * 0.3 * smoothstep(0.1, 0.0, abs(d - 0.56)); float bung = smoothstep(0.34, 0.42, abs(fract(w.y) - 0.5)); c += m2 * 0.1 * pow(0.5 + 0.5 * sin(w.x * 40.0 - t * 5.0), 6.0); } c += m2 * f * 0.75; gl_FragColor = vec4(c, mo); }' });
  const G = new THREE.Group(); G.visible = false; k.scene.add(G); const mT = vat(1), mD = vat(0); const sang = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.0, 0.5) });
  const N = 150, K = 14, pos = new Float32Array((N + 1) * (K + 1) * 3), uv = new Float32Array((N + 1) * (K + 1) * 2), ix = []; for (let i = 0; i <= N; i++) for (let j = 0; j <= K; j++) { const q = i * (K + 1) + j; uv[q * 2] = i / N; uv[q * 2 + 1] = j / K; if (i < N && j < K) ix.push(q, q + 1, q + K + 1, q + 1, q + K + 2, q + K + 1); }
  const gT = new THREE.BufferGeometry(); gT.setAttribute('position', new THREE.BufferAttribute(pos, 3)); gT.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); gT.setIndex(ix); const than = new THREE.Mesh(gT, mT); than.frustumCulled = false; G.add(than);
  // gờ lưng: dải tam giác răng cưa
  const pG = new Float32Array(N * 9), gG = new THREE.BufferGeometry(); gG.setAttribute('position', new THREE.BufferAttribute(pG, 3)); gG.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(N * 6), 2)); const go = new THREE.Mesh(gG, mD); go.frustumCulled = false; G.add(go);
  const H = new THREE.Group(); G.add(H); // đầu nhìn về +z, cỡ 1 = bán kính thân
  const mk = (g, p, s = [1, 1, 1], r = [0, 0, 0], m = mD, cha = H) => { const x = new THREE.Mesh(g, m); x.position.set(...p); x.scale.set(...s); x.rotation.set(...r); x.frustumCulled = false; cha.add(x); return x; };
  const cau = new THREE.SphereGeometry(1, 20, 14), non = new THREE.ConeGeometry(1, 1, 8); const ong = (L, r0) => { const c = new THREE.CatmullRomCurve3(L.map(V3)); const g = new THREE.TubeGeometry(c, 20, 1, 6); const P = g.attributes.position; for (let i = 0; i <= 20; i++) { const q = c.getPointAt(i / 20), r = r0 * (1 - i / 20 * 0.92); for (let j = 0; j <= 6; j++) { const a = i * 7 + j; P.setXYZ(a, q.x + (P.getX(a) - q.x) * r, q.y + (P.getY(a) - q.y) * r, q.z + (P.getZ(a) - q.z) * r); } } g.computeVertexNormals(); return g; };
  mk(cau, [0, 0.1, 0.2], [1.25, 1.1, 1.5]); mk(cau, [0, 0.05, 1.7], [0.82, 0.55, 1.5]); mk(cau, [0, 0.38, 2.75], [0.62, 0.42, 0.5]); // sọ, mõm, mũi
  const ham = new THREE.Group(); ham.position.set(0, -0.35, 0.5); ham.rotation.x = 0.35; H.add(ham); mk(cau, [0, -0.1, 1.15], [0.66, 0.28, 1.4], [0, 0, 0], mD, ham); for (let q = 0; q < 5; q++) for (const s of [-1, 1]) { mk(non, [s * 0.52, 0.28, 0.9 + q * 0.35], [0.09, 0.34, 0.09], [0, 0, 0], sang2(), ham); mk(non, [s * 0.58, -0.45, 1.5 + q * 0.33], [0.1, 0.4, 0.1], [Math.PI, 0, 0], sang2()); }
  function sang2() { return rongTim._r || (rongTim._r = new THREE.MeshBasicMaterial({ color: 0xf2e8ff })); }
  for (const s of [-1, 1]) { mk(cau, [s * 0.86, 0.55, 1.0], [0.24, 0.2, 0.34], [0, s * 0.3, 0], sang); mk(cau, [s * 0.8, 0.86, 0.95], [0.34, 0.16, 0.62], [0.2, 0, -s * 0.35]); // mắt + gờ mày
    mk(ong([[s * 0.55, 0.95, -0.1], [s * 0.95, 1.9, -0.9], [s * 1.05, 2.7, -2.1], [s * 1.5, 3.5, -2.9]], 0.26), [0, 0, 0]); mk(ong([[s * 0.98, 2.1, -1.2], [s * 1.5, 2.7, -1.0], [s * 1.8, 3.3, -1.2]], 0.16), [0, 0, 0]); // sừng nai
    mk(ong([[s * 0.55, 0.3, 2.9], [s * 1.5, 0.5, 3.3], [s * 2.5, -0.2, 2.2], [s * 3.1, 0.3, 0.6], [s * 3.9, 0.0, -0.8]], 0.1), [0, 0, 0]); // râu dài
    for (let q = 0; q < 9; q++) { const a = s * (0.25 + q * 0.3); mk(non, [Math.sin(a) * 1.25, Math.cos(a) * 1.15, -0.9], [0.34, 2.6 - q * 0.1, 0.14], [-1.25 * Math.cos(a) - 0.25, 0, -a * 0.75]); } } // bờm
  const CHAN = [0.13, 0.13, 0.55, 0.55].map((u, i) => { const g = new THREE.Group(); G.add(g); const s = i % 2 ? 1 : -1; mk(ong([[0, 0, 0], [s * 1.2, -0.9, -0.5], [s * 1.5, -2.1, 0.5]], 0.55), [0, 0, 0], [1, 1, 1], [0, 0, 0], mD, g); for (let q = 0; q < 4; q++) mk(ong([[0, 0, 0], [(q - 1.5) * 0.35, -0.1, 0.55], [(q - 1.5) * 0.5, -0.65, 0.95]], 0.2), [s * 1.5, -2.0, 0.5], [1, 1, 1], [0, 0, 0], mD, g); return [u, g]; });
  const V1 = V(), T1 = V(), N1 = V(), B1 = V(), Y = V(0, 1, 0), mt = new THREE.Matrix4();
  k.capNhat.push(t => { G.visible = trong(t, o); if (!G.visible) return; const d = t - (o.tu ?? 0); const lon = clamp(d / 1.5, 0, 1); const thu = o.thu != null ? clamp((t - o.thu) / 1.2, 0, 1) : 0; if (thu >= 1) { G.visible = false; return; } const dau = t * 0.5; un.t.value = t; un.mo.value = Math.min(1, lon * 2); const vE = V3(o.ve || [0, 2, 0]);
    const duong = u => { const a = dau - u * 4.9 * lon, r = R * (0.3 + 0.7 * lon); V1.set(C.x + Math.cos(a) * r, C.y + Math.sin(a * 2 + 0.6) * R * 0.13 + Math.sin(u * 13 - t * 2.2) * R * 0.05, C.z + Math.sin(a) * r * 0.5); return thu ? V1.lerp(vE, THREE.MathUtils.smootherstep(thu * 1.7 - u * 0.7, 0, 1)) : V1; };
    const khung = u => { const p = duong(u).clone(), q = duong(u + 0.004).clone(); T1.subVectors(p, q).normalize(); B1.crossVectors(Y, T1).normalize(); N1.crossVectors(T1, B1).normalize(); return p; };
    const beo = u => TO * (1 - thu * 0.75) * (u < 0.3 ? 0.75 + 0.25 * Math.sin(u / 0.3 * 1.57) : Math.pow(1 - (u - 0.3) / 0.7, 0.75) + 0.02);
    for (let i = 0; i <= N; i++) { const u = i / N, p = khung(u), r = beo(u); for (let j = 0; j <= K; j++) { const a = j / K * 6.2832, c = Math.cos(a) * r, s = Math.sin(a) * r, q = (i * (K + 1) + j) * 3; pos[q] = p.x + N1.x * c + B1.x * s; pos[q + 1] = p.y + N1.y * c + B1.y * s; pos[q + 2] = p.z + N1.z * c + B1.z * s; }
      if (i < N) { const q = i * 9, l = R * 4.9 / N * 0.5; for (let e = 0; e < 3; e++) { const dz = e === 0 ? l : e === 1 ? -l : -l * 2.2, h = e === 2 ? r * 1.75 : r * 0.9; pG[q + e * 3] = p.x + T1.x * dz + N1.x * h; pG[q + e * 3 + 1] = p.y + T1.y * dz + N1.y * h; pG[q + e * 3 + 2] = p.z + T1.z * dz + N1.z * h; } }
      if (i % 3 === 0) k.FX.emit(p.clone().add(V((hash(i, 1) - 0.5) * r * 4, (hash(i, 2) - 0.5) * r * 4, (hash(i, 3) - 0.5) * r * 4)), r * 0.5, [M1.r, M1.g, M1.b], 0.28 * lon); }
    gT.attributes.position.needsUpdate = true; gT.computeVertexNormals(); gG.attributes.position.needsUpdate = true; gG.computeVertexNormals();
    const dat = (g, u, s) => { const p = khung(u); mt.makeBasis(B1, N1, T1); g.quaternion.setFromRotationMatrix(mt); g.position.copy(p); g.scale.setScalar(s); }; dat(H, 0, TO * 1.15 * (1 - thu * 0.75)); ham.rotation.x = 0.35 + 0.12 * Math.sin(t * 3) + (o.gam != null && t >= o.gam && t < o.gam + 1.5 ? 0.35 : 0);
    for (const [u, g] of CHAN) dat(g, u, beo(u) * 1.05);
    if (o.gam != null && t >= o.gam && t < o.gam + 1.5) { const g = (t - o.gam) / 1.5; for (let i = 0; i < 120; i++) { const a = i / 120 * 6.283; k.FX.emit(H.position.clone().add(V(Math.cos(a) * g * 40, Math.sin(a) * g * 20, -g * 20)), 1.5, [0.7, 0.4, 1], 0.5 * (1 - g)); } } });
}
// sóng cấm chế đập vào người đi qua: gợn lam từ o.tam về phía o.nv, dày dần theo khoảng cách; bụi nổ vòng chân: o {nv, tam, tu, den}
export function songCamChe(k, ctx, o) {
  const T = V3(o.tam); k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const P = nv.diem('nguc'); const d = Math.hypot(P.x - T.x, P.z - T.z); const manh = clamp(1 - d / 17, 0, 1); const huong = Math.atan2(P.x - T.x, P.z - T.z);
    for (let w = 0; w < 4; w++) { const ph = (t * 1.2 + w / 4) % 1; const R = d * (1 - ph) + 0.2; for (let i = 0; i < 50; i++) { const a = (i / 50 - 0.5) * 1.2 + huong; k.FX.emit(V(T.x + Math.sin(a) * R, 0.3 + (i % 5) * 0.45, T.z + Math.cos(a) * R), 0.12 + manh * 0.1, [0.4, 0.7, 1], (0.2 + manh * 0.5) * Math.sin(Math.PI * ph)); } }
    const F = nv.root.getWorldPosition(V()); for (let i = 0; i < 16 * manh; i++) { const ph = (t * 2 + hash(i, 1)) % 1; const a = hash(i, 2) * 6.283; k.DUST.emit(F.clone().add(V(Math.cos(a) * ph * 1.2, 0.05, Math.sin(a) * ph * 1.2)), 0.2 + ph * 0.3, [0.7, 0.62, 0.5], 0.5 * (1 - ph)); } });
}

// sợi khí độc đen phun từ o.a tới o.b (rết ăn mồi), tới nơi bốc khói đen che mồi tan chảy; o.hut: cột đỏ sẫm bị hút ngược về miệng: o {a, b, tu, den, hut}
export function khiDen(k, o) {
  const A = V3(o.a), B = V3(o.b); k.capNhat.push(t => { if (!trong(t, o)) return; const d = t - (o.tu ?? 0); const u = clamp(d / 0.5, 0, 1);
    for (let i = 0; i < 60; i++) { const ph = (t * 1.6 + hash(i, 1)) % 1; if (ph > u) continue; const p = A.clone().lerp(B, ph); p.y += Math.sin(ph * Math.PI) * 0.4 + Math.sin(t * 9 + i) * 0.03; k.DUST.emit(p, 0.08 + ph * 0.05, [0.06, 0.05, 0.06], 0.8); }
    if (u >= 1) for (let i = 0; i < 30; i++) { const ph = (t * 0.6 + hash(i, 2)) % 1; k.DUST.emit(B.clone().add(V((hash(i, 3) - 0.5) * 0.6, ph * 0.7, (hash(i, 4) - 0.5) * 0.6)), 0.25 + ph * 0.4, [0.08, 0.06, 0.07], 0.6 * (1 - ph)); }
    if (o.hut != null && t >= o.hut) for (let i = 0; i < 40; i++) { const ph = (t * 1.3 + hash(i, 5)) % 1; const p = B.clone().lerp(A, ph); k.DUST.emit(p, 0.06, [0.35, 0.03, 0.04], 0.75); } });
}

// ===== chương 46–47a: Tư Đồ Nam trong Thiên Nghịch châu =====
// quầng đỏ thẫm trong bóng tối (Tư Đồ Nam nói): khối sáng đỏ mờ lớn, thở theo lời, o.noi [[t0,t1],...] bùng lên khi nói; o.ha: hạ thấp tới o.ha_vi: o {vi, r, tu, den, noi, ha, ha_vi}
export function quangDo(k, o) {
  const uq = { a: { value: 0 }, t: { value: 0 } }; // mây lửa đỏ xoáy quanh lõi sáng, viền tơi như khói
  const qm = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ uniforms: uq, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 u; void main(){ u = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: NHIEU_GLSL + 'varying vec2 u; uniform float a; uniform float t; void main(){ float r = length(u), g = atan(u.y, u.x); float x = g + 2.6 * (1.0 - r) + t * 0.22; vec3 p = vec3(cos(x) * r * 3.0, sin(x) * r * 3.0, t * 0.16); float n = fb(p + 1.6 * fb(p * 1.7 + t * 0.1)); float vien = smoothstep(1.0, 0.25, r + (n - 0.5) * 0.9); float soi = smoothstep(0.42, 0.72, n); float loi = exp(-r * r * 22.0); vec3 c = mix(vec3(0.28, 0.006, 0.008), vec3(0.62, 0.07, 0.02), soi) * vien + vec3(0.6, 0.2, 0.06) * pow(soi, 3.0) * vien * vien * 0.5 + vec3(0.75, 0.3, 0.14) * loi; gl_FragColor = vec4(c * (0.55 + 0.6 * a), 1.0) * smoothstep(1.0, 0.8, r); }' })); qm.renderOrder = 5; qm.onBeforeRender = (_r, _s, c) => { c.getWorldQuaternion(qm.quaternion); qm.updateMatrixWorld(true); }; qm.visible = false; k.scene.add(qm);
  const C0 = V3(o.vi || [0, 6, -6]), R = (o.r ?? 3) * 1.6; k.capNhat.push(t => { qm.visible = trong(t, o); if (!qm.visible) return; const noi = (o.noi || []).some(q => t >= q[0] && t <= q[1]); const a = 0.6 + (noi ? 0.35 + 0.25 * Math.sin(t * 17) : 0.1 * Math.sin(t * 2));
    const C = o.ha != null && t >= o.ha ? C0.clone().lerp(V3(o.ha_vi || [0, 1.6, -2.5]), clamp((t - o.ha) / 1.2, 0, 1)) : C0;
    qm.position.copy(C); qm.scale.setScalar(R * 2.6 * (0.75 + 0.35 * a)); uq.a.value = a; uq.t.value = t; k.FX.emit(C, R * 2.6 * a, [0.7, 0.07, 0.03], 0.08);
    for (let i = 0; i < 60; i++) { const an = hash(i, 1) * 6.283 + t * 0.3, r = R * (0.5 + hash(i, 2) * 0.8); k.FX.emit(C.clone().add(V(Math.cos(an) * r, Math.sin(an * 1.7) * r * 0.5, Math.sin(an) * r * 0.4)), 0.15, [1, 0.3, 0.12], 0.5 * a); } });
}
// năm vầng ngũ hành xoay quanh một điểm (kim, mộc, thuỷ, hoả, thổ): o {vi, r, tu, den}; o.sang [5 hệ số sáng theo thứ tự kim mộc thuỷ hoả thổ]; o.cho = chỉ số vầng đang chờ (nhấp nháy sáng dần)
export function nguHanh(k, o) {
  const C = V3(o.vi), R = o.r ?? 1.2, M = [[1, 0.85, 0.3], [0.35, 1, 0.4], [0.3, 0.6, 1], [1, 0.3, 0.15], [0.8, 0.6, 0.3]];
  k.capNhat.push(t => { if (!trong(t, o)) return; M.forEach((m, j) => { const a0 = j / 5 * 6.283 + t * 0.5; const P = C.clone().add(V(Math.cos(a0) * R, Math.sin(a0 * 2) * 0.15, Math.sin(a0) * R)); let g = o.sang?.[j] ?? 1; if (o.cho === j) g *= 0.35 + 0.65 * Math.min(1, (t - (o.tu ?? 0)) / 1.5) * (0.75 + 0.25 * Math.sin(t * 6)); k.FX.emit(P, 0.35 * (0.6 + 0.4 * g), m, 0.7 * g);
    for (let i = 0; i < 30; i++) { const a = i / 30 * 6.283; k.FX.emit(P.clone().add(V(Math.cos(a) * 0.25, Math.sin(a) * 0.25, 0)), 0.05, m, 0.6 * g); } }); k.FX.emit(C, 0.4, [0.7, 0.7, 0.72], 0.5); });
}
// đảo lơ lửng xếp bậc thang (tu chân quốc cấp 1…6) — ảo ảnh vàng nhạt trong bóng tối; o.nang [t, cap]: đảo cấp đó bay lên một bậc
export function daoTang(k, o) {
  const g = new THREE.Group(); k.scene.add(g); const mat = new THREE.MeshBasicMaterial({ color: 0xf0d890, transparent: true, opacity: 0.45, depthWrite: false, blending: THREE.AdditiveBlending }); const C = V3(o.vi || [0, 0, -8]); const D = [];
  for (let i = 0; i < 6; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(0.9 + (5 - i) * 0.25, 1.2, 7), mat); m.rotation.x = Math.PI; m.position.copy(C).add(V((i % 2 ? 1 : -1) * (1.4 + i * 0.2), 0.6 + i * 1.6, -i * 0.8)); g.add(m); D.push(m); }
  k.capNhat.push(t => { g.visible = trong(t, o); D.forEach((m, i) => { m.position.y = C.y + 0.6 + i * 1.6 + Math.sin(t * 0.6 + i) * 0.12; if (o.nang && i === o.nang[1] && t >= o.nang[0]) m.position.y += 1.6 * clamp((t - o.nang[0]) / 1.2, 0, 1); k.FX.emit(m.position.clone().add(V(0, 0.6, 0)), 1.4 + (5 - i) * 0.3, [1, 0.9, 0.6], 0.25); }); });
}

// ===== chương 47b–48: giao lưu Thương Tùng phong =====
// sen kiếm: từ chân o.nv nở ra n đoá sen trắng sữa bay lên phình to quanh người; o.ban [t0,t1]: sen xoay tít bắn mưa kiếm khí xanh về o.dich (điểm/ nv); o {nv, tu, n, ban, dich}
export function senKiem(k, ctx, o) {
  const N = o.n ?? 9; k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const C = nv.root.getWorldPosition(V()); const d = t - (o.tu ?? 0); const ban = o.ban && t >= o.ban[0] && t <= o.ban[1]; const xoay = ban ? t * 6 : t * 0.8;
    const D = typeof o.dich === 'string' ? ctx.nv[o.dich]?.diem('nguc') : o.dich && V3(o.dich);
    for (let j = 0; j < N; j++) { const mo = clamp((d - j * 0.12) / 0.6, 0, 1); if (mo <= 0) continue; const a = j / N * 6.283 + xoay; const P = C.clone().add(V(Math.cos(a) * (0.6 + mo * 1.2), 0.2 + mo * (1.0 + (j % 3) * 0.5), Math.sin(a) * (0.6 + mo * 1.2))); const R = 0.15 + mo * 0.45;
      for (let q = 0; q < 8; q++) { const b = q / 8 * 6.283 + t; k.FX.emit(P.clone().add(V(Math.cos(b) * R, 0.05 * Math.sin(b * 2), Math.sin(b) * R)), 0.25 + R * 0.5, [1, 0.97, 0.92], 0.8); } k.FX.emit(P, R * 2.0, [0.95, 1, 0.95], 0.5);
      if (ban && D) for (let q = 0; q < 4; q++) { const ph = (t * 2.4 + hash(q, j)) % 1; const p = P.clone().lerp(D.clone().add(V((hash(q, j + 3) - 0.5) * 1.6, (hash(q, j + 4) - 0.5) * 1.2, (hash(q, j + 5) - 0.5) * 1.6)), ph); k.FX.emit(p, 0.2, [0.4, 1, 0.6], 0.95); k.FX.emit(p.clone().lerp(P, 0.05), 0.12, [0.6, 1, 0.75], 0.7); } } });
}
// thuỷ mạc: giọt nước từ bốn phương tụ về thành màn nước cầu vồng trước o.nv (hướng về o.huong [dx,dz]); o.hut [t0,t1]: kiếm khí chìm vào như mưa rơi hồ; o.phan [t0,t1]: bắn ngược mưa kiếm khí về o.dich
export function thuyMac(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const C = nv.diem('nguc'); const h = V(o.huong?.[0] ?? -1, 0, o.huong?.[1] ?? 0).normalize(); const ng = V(-h.z, 0, h.x); const M = C.clone().addScaledVector(h, 1.2); const d = t - (o.tu ?? 0); const tu = clamp((d - 0.6) / 1.0, 0, 1);
    if (d < 1.8) for (let i = 0; i < 80; i++) { const ph = clamp((d - hash(i, 1) * 0.6) / 1.0, 0, 1); const A = M.clone().add(V((hash(i, 2) - 0.5) * 30, 2 + hash(i, 3) * 12, (hash(i, 4) - 0.5) * 30)); k.FX.emit(A.lerp(M, ph * ph), 0.18, [0.7, 0.9, 1], 0.9 * (1 - ph * 0.5)); }
    if (tu > 0) { for (let i = 0; i < 260; i++) { const x = (hash(i, 5) - 0.5) * 3.2, y = (hash(i, 6) - 0.5) * 2.6; const gon = Math.sin(Math.hypot(x, y) * 6 - t * 5) * 0.05; const p = M.clone().addScaledVector(ng, x).add(V(0, y + 0.2, 0)).addScaledVector(h, gon); const hue = (x + 1.6) / 3.2; k.FX.emit(p, 0.22, [0.5 + 0.5 * Math.sin(hue * 6), 0.7 + 0.3 * Math.sin(hue * 6 + 2), 1], 0.5 * tu); } k.FX.emit(M, 2.4, [0.55, 0.8, 1], 0.25 * tu);
      if (o.hut && t >= o.hut[0] && t <= o.hut[1]) for (let i = 0; i < 20; i++) { const ph = (t * 1.5 + hash(i, 7)) % 1; const p = M.clone().addScaledVector(ng, (hash(i, 8) - 0.5) * 3).add(V(0, (hash(i, 9) - 0.5) * 2.4, 0)); for (let q = 0; q < 12; q++) { const a = q / 12 * 6.283; k.FX.emit(p.clone().addScaledVector(ng, Math.cos(a) * ph * 0.4).add(V(0, Math.sin(a) * ph * 0.4, 0)), 0.04, [0.6, 0.9, 1], 0.6 * (1 - ph)); } }
      const D = typeof o.dich === 'string' ? ctx.nv[o.dich]?.diem('nguc') : o.dich && V3(o.dich);
      if (o.phan && D && t >= o.phan[0] && t <= o.phan[1]) for (let i = 0; i < 40; i++) { const ph = (t * 2.2 + hash(i, 10)) % 1; const A = M.clone().addScaledVector(ng, (hash(i, 11) - 0.5) * 3).add(V(0, (hash(i, 12) - 0.5) * 2.4, 0)); const p = A.lerp(D.clone().add(V((hash(i, 13) - 0.5) * 1.4, (hash(i, 14) - 0.5) * 1.2, (hash(i, 15) - 0.5) * 1.4)), ph); k.FX.emit(p, 0.2, [0.4, 1, 0.6], 0.95); } } });
}

// ===== chương 51: mãng xà đen của Chu Bằng =====
// rắn đen vọt ra từ tay áo o.nv (o.tu), gặp gió lớn dần (o.lon: giây phình to), cuộn quanh tâm o.tam bán kính o.r, đầu khổng lồ cúi xuống nhìn o.dich; o.hut [t0,t1]: hít — dòng xoáy chỉ quanh o.dich
export function mangXa(k, ctx, o) { // mãng xà đen: thân ống liền có vảy, bụng xám, đầu dẹt + hàm + mắt sáng khe dọc + lưỡi chẻ
  const N = 96, VG = 14, g = new THREE.Group(); k.scene.add(g);
  const vay = canvasTex(256, 256, (c, w, h) => { c.fillStyle = '#15151b'; c.fillRect(0, 0, w, h); for (let y = 0; y < 9; y++) for (let x = -1; x < 9; x++) { const X = x * 32 + (y % 2) * 16, Y = y * 32; c.beginPath(); c.moveTo(X + 16, Y - 2); c.quadraticCurveTo(X + 33, Y + 14, X + 16, Y + 34); c.quadraticCurveTo(X - 1, Y + 14, X + 16, Y - 2); c.fillStyle = (x * 7 + y * 3) % 5 ? '#262833' : '#33303f'; c.fill(); c.strokeStyle = '#08080b'; c.lineWidth = 3; c.stroke(); c.beginPath(); c.moveTo(X + 11, Y + 8); c.quadraticCurveTo(X + 7, Y + 14, X + 12, Y + 22); c.strokeStyle = 'rgba(150,160,200,0.45)'; c.lineWidth = 2; c.stroke(); } }, [3, 46]);
  const mv = new THREE.MeshStandardMaterial({ map: vay, metalness: 0.25, roughness: 0.42 }), md = new THREE.MeshStandardMaterial({ color: 0x1b1c24, metalness: 0.25, roughness: 0.4 }), mb = new THREE.MeshStandardMaterial({ color: 0x5a5560, roughness: 0.7 }), mm = new THREE.MeshBasicMaterial({ color: 0xe8d23a }), ml = new THREE.MeshBasicMaterial({ color: 0x050505 }), mo = new THREE.MeshBasicMaterial({ color: 0xa01c24 }), mr = new THREE.MeshStandardMaterial({ color: 0xe9e2cf, roughness: 0.5 });
  const geo = new THREE.BufferGeometry(), pos = new Float32Array(N * (VG + 1) * 3), uv = [], id = []; for (let i = 0; i < N; i++) for (let q = 0; q <= VG; q++) { uv.push(q / VG, i / (N - 1)); if (i < N - 1 && q < VG) { const a = i * (VG + 1) + q; id.push(a, a + 1, a + VG + 1, a + 1, a + VG + 2, a + VG + 1); } }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); geo.setIndex(id); mv.side = THREE.DoubleSide; const than = new THREE.Mesh(geo, mv); than.frustumCulled = false; than.castShadow = true; g.add(than);
  const dauR = new THREE.Group(); g.add(dauR); const bo = (ge, mt, p, s, r, cha = dauR) => { const m = new THREE.Mesh(ge, mt); m.position.set(...p); m.scale.set(...s); if (r) m.rotation.set(...r); m.castShadow = true; cha.add(m); return m; }; const cau = new THREE.SphereGeometry(1, 22, 16); // đầu nhìn về +z, đơn vị = bán kính thân
  bo(cau, md, [0, 0.18, 0.35], [1.25, 0.72, 1.35]); bo(cau, md, [0, 0.1, 1.45], [0.85, 0.5, 1.15]); const ham = new THREE.Group(); ham.position.set(0, -0.15, 0.1); dauR.add(ham); bo(cau, mb, [0, -0.16, 1.05], [0.82, 0.24, 1.35], null, ham); bo(cau, mo, [0, 0.0, 1.1], [0.66, 0.14, 1.15], null, ham);
  for (const sd of [-1, 1]) { bo(cau, mm, [sd * 0.82, 0.48, 1.02], [0.16, 0.23, 0.27], [0, sd * 0.5, 0]); bo(cau, ml, [sd * 0.93, 0.49, 1.1], [0.07, 0.2, 0.06], [0, sd * 0.5, 0]); bo(cau, md, [sd * 0.78, 0.72, 0.95], [0.26, 0.13, 0.5], [0.25, 0, -sd * 0.35]); bo(new THREE.ConeGeometry(0.09, 0.62, 8), mr, [sd * 0.42, -0.3, 2.05], [1, 1, 1], [Math.PI, 0, 0]); bo(cau, ml, [sd * 0.24, 0.32, 2.5], [0.07, 0.05, 0.07]); }
  const luoi = new THREE.Group(); ham.add(luoi); bo(new THREE.BoxGeometry(0.09, 0.03, 1.3), mo, [0, 0.12, 2.6], [1, 1, 1], null, luoi); for (const sd of [-1, 1]) bo(new THREE.BoxGeometry(0.05, 0.03, 0.5), mo, [sd * 0.1, 0.12, 3.42], [1, 1, 1], [0, sd * 0.4, 0], luoi);
  const C = V3(o.tam || [0, 0, 0]), R = o.r ?? 7, H = o.cao ?? 14, TR = V(0, 1, 0);
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); g.visible = d >= 0 && t <= (o.den ?? 1e9); if (!g.visible) return; const nv = ctx.nv[o.nv]; const goc = nv ? nv.diem('tayP') : C.clone().add(V(0, 1.2, 0));
    const lon = ((x) => x * x * (3 - 2 * x))(clamp((d - 0.4) / (o.lon ?? 2.4), 0, 1)), moc = clamp(d / 0.8, 0, 1), day = 0.045 + lon * 0.85; const D = typeof o.dich === 'string' ? ctx.nv[o.dich]?.diem('dau') : o.dich && V3(o.dich);
    const hn = nv ? V(Math.sin(nv.goc ?? 0), 0, Math.cos(nv.goc ?? 0)) : V(1, 0, 0); // hướng trườn ra khi còn nhỏ
    const P = []; for (let i = 0; i < N; i++) { const u = i / (N - 1); const a = u * 9 + t * 0.15, r = R * (0.35 + 0.65 * u);
      const xa = C.clone().add(V(Math.cos(a) * r, H * (1 - u) * 0.9 + 0.5 + Math.sin(t * 1.3 + u * 7) * 0.25, Math.sin(a) * r)); const s = (1 - u) * 1.5 * moc; // trườn từ tay áo: u=1 ở tay, u=0 là đầu
      const gan = goc.clone().addScaledVector(hn, s * 0.75).add(V(0, Math.sin(s * 2.2) * 0.22 + s * 0.12, 0)).add(V(hn.z, 0, -hn.x).multiplyScalar(Math.sin(s * 5 - t * 5) * 0.13 * s));
      const p = gan.lerp(xa, lon); if (D && lon > 0.5 && u < 0.3) { const w = (1 - u / 0.3); p.lerp(D.clone().add(V(-0.6 * (1 - w), 2.3 + 3 * (1 - w), -2.0 - 4 * (1 - w))), w * w * (3 - 2 * w) * (lon - 0.5) * 2); } P.push(p); }
    const T = V(), A = V(), B = V(); for (let i = 0; i < N; i++) { const u = i / (N - 1); T.copy(P[Math.max(0, i - 1)]).sub(P[Math.min(N - 1, i + 1)]).normalize(); A.crossVectors(TR, T); if (A.lengthSq() < 1e-4) A.set(1, 0, 0); A.normalize(); B.crossVectors(T, A); const rr = day * (u < 0.06 ? 0.72 + u * 3 : u < 0.35 ? 0.9 + (u - 0.06) * 0.6 : Math.max(0.03, 1.08 * (1 - Math.pow((u - 0.35) / 0.65, 2))));
      for (let q = 0; q <= VG; q++) { const f = q / VG * 6.28318, ca = Math.cos(f) * rr, sa = Math.sin(f) * rr * 0.88, n = (i * (VG + 1) + q) * 3; pos[n] = P[i].x + A.x * ca + B.x * sa; pos[n + 1] = P[i].y + A.y * ca + B.y * sa; pos[n + 2] = P[i].z + A.z * ca + B.z * sa; } }
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
    const dau = P[0], huong = P[0].clone().sub(P[2]).normalize(); if (D && lon > 0.5) huong.lerp(D.clone().sub(dau).normalize(), 0.85).normalize(); dauR.position.copy(dau); dauR.scale.setScalar(day); dauR.lookAt(dau.clone().add(huong));
    const ha = o.hut && t >= o.hut[0] && t <= o.hut[1] ? 0.75 : 0.22 + 0.12 * Math.sin(t * 2.3); ham.rotation.x = ha; luoi.visible = (t * 1.1) % 1 < 0.45; luoi.rotation.x = Math.sin(t * 30) * 0.06 - ha * 0.4;
    if (o.hut && D && t >= o.hut[0] && t <= o.hut[1]) for (let i = 0; i < 80; i++) { const ph = (t * 1.6 + hash(i, 1)) % 1; const a = hash(i, 2) * 6.283 + ph * 8; const r = 1.2 * (1 - ph); const p = D.clone().add(V(Math.cos(a) * r, (hash(i, 3) - 0.5) * 1.6 * (1 - ph), Math.sin(a) * r)).lerp(dau, ph * ph); k.DUST.emit(p, 0.15, [0.15, 0.15, 0.2], 0.55 * (1 - ph)); } });
}

// ===== chương 62 =====
// núi nhỏ đen hoá núi ngút trời (Phác Nam Tử): o.duong [[t, x, y, z, co]...] (nội suy), o.xoay [[t0, t1, vòng/giây]], o.phinh [t0, t1, hệ số] (nguyên anh chi khí thổi phình); o.lua t: lửa đỏ sẫm bọc núi (hồ lô đỏ tía); hắc khí lượn quanh: o {duong, xoay, phinh, lua, tu, den}
export function nuiDen(k, o, ctx) { // o.tay <mã nv>: núi nhỏ nằm trên lòng bàn tay phải người đó
  const g = new THREE.Group(); k.scene.add(g); // vách đá đen gân guốc: dịch đỉnh theo nhiễu gờ, viền sáng lạnh; không ăn sương xa (núi đen phải đen)
  const ul = { t: { value: 0 }, l: { value: 0 } }; const da = new THREE.ShaderMaterial({ uniforms: ul, side: THREE.DoubleSide, vertexShader: 'varying vec3 q; varying vec3 w; void main(){ q = position; vec4 m = modelMatrix * vec4(position, 1.0); w = m.xyz; gl_Position = projectionMatrix * viewMatrix * m; }',
    fragmentShader: NHIEU_GLSL + 'varying vec3 q; varying vec3 w; uniform float t; uniform float l; void main(){ vec3 n = normalize(cross(dFdx(w), dFdy(w))); vec3 v = normalize(cameraPosition - w); if (dot(n, v) < 0.0) n = -n; float vt = fb(q * vec3(9.0, 4.0, 9.0)), tang = smoothstep(0.35, 0.75, fb(vec3(q.x * 3.0, q.y * 16.0, q.z * 3.0))); float s = max(0.0, dot(n, normalize(vec3(-0.5, 0.75, 0.45)))); float duoi = max(0.0, -n.y); float r = pow(1.0 - max(0.0, dot(n, v)), 3.0); vec3 c = mix(vec3(0.006, 0.006, 0.01), vec3(0.05, 0.047, 0.066), vt * 0.7 + tang * 0.3); c *= 0.3 + 3.4 * s * s; c += vec3(0.16, 0.19, 0.28) * r * 0.35 + vec3(0.05, 0.02, 0.06) * duoi * 0.35; c *= 1.2 + 1.6 * smoothstep(0.38, 0.6, vt); if (l > 0.0) { vec3 p = vec3(q.x * 3.2, q.y * 2.4 - t * 0.55, q.z * 3.2); float f1 = fb(p + 1.5 * fb(p * 1.6 + t * 0.15)); float phu = smoothstep(0.0, 0.25, l * 2.3 - (0.72 - q.y)); float nong = smoothstep(0.4, 0.72, f1); c = mix(c, vec3(0.05, 0.006, 0.003) + vec3(0.62, 0.05, 0.012) * nong + vec3(0.9, 0.34, 0.06) * pow(nong, 4.0), phu); } gl_FragColor = vec4(c, 0.0); }' });
  const vo = new THREE.Group(); vo.visible = false; g.add(vo); const den = new THREE.DirectionalLight(0xff3a14, 0); k.scene.add(den, den.target);
  const lu = new THREE.ShaderMaterial({ uniforms: ul, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: NHIEU_GLSL + 'varying vec3 q; varying float d; uniform float t; void main(){ q = position; float n = fb(vec3(position.x * 3.5, position.y * 2.0 - t * 0.9, position.z * 3.5)); d = n; float r = length(position.xz) + 0.001; vec3 p = position + vec3(position.x / r, 0.9, position.z / r) * (0.03 + 0.2 * smoothstep(0.35, 0.75, n)); gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0); }',
    fragmentShader: NHIEU_GLSL + 'varying vec3 q; varying float d; uniform float t; uniform float l; void main(){ vec3 p = vec3(q.x * 5.0, q.y * 3.0 - t * 1.5, q.z * 5.0); float f = fb(p + fb(p * 1.9) * 1.2); float s = smoothstep(0.46, 0.8, f) * smoothstep(0.0, 0.3, l * 2.3 - (0.72 - q.y)); gl_FragColor = vec4(mix(vec3(0.5, 0.03, 0.01), vec3(1.0, 0.36, 0.07), s), s * 0.75); }' });
  const go = (x, y, z) => { let s = 0, a = 0.55, f = 2.6; for (let i = 0; i < 4; i++) { const v = Math.sin(x * f + 1.7 * i) * Math.cos(z * f * 1.1 - 2.1 * i) * Math.cos(y * f * 0.45 + i); s += a * (1 - Math.abs(v) * 2); a *= 0.5; f *= 2.1; } return s; };
  const dinh = (hs, cao, x0, y0, z0, sd) => { const P = [[0.001, -1.15], [0.14, -1.05], [0.3, -0.9], [0.46, -0.76], [0.6, -0.64], [0.6, -0.52], [0.52, -0.34], [0.42, -0.12], [0.32, 0.1], [0.21, 0.32], [0.11, 0.52], [0.001, 0.72]].map(([r, y]) => new THREE.Vector2(r * hs, y > -0.52 ? -0.52 + (y + 0.52) * cao : -0.52 + (y + 0.52) * hs)); const l = new THREE.LatheGeometry(new THREE.SplineCurve(P).getPoints(56), 84), A = l.attributes.position, m = A.count - 57;
    for (let i = 0; i < A.count; i++) { const x = A.getX(i), y = A.getY(i), z = A.getZ(i), r = Math.hypot(x, z); const g1 = go(x + sd, y, z + sd * 0.7), f = Math.max(0.15, 1 + g1 * 0.3); A.setXYZ(i, x * f, y + g1 * 0.09 * Math.min(1, r * 5), z * f); } for (let i = 0; i < 57; i++) A.setXYZ(m + i, A.getX(i), A.getY(i), A.getZ(i)); l.translate(x0, y0, z0); const M = new THREE.Mesh(l, da); M.castShadow = true; M.frustumCulled = false; g.add(M); const F = new THREE.Mesh(l, lu); F.frustumCulled = false; F.renderOrder = 7; vo.add(F); };
  dinh(1, 1, 0, 0, 0, 0.3); for (let i = 0; i < 5; i++) { const a = i * 1.26 + 0.4, hs = 0.42 + hash(i, 1) * 0.2; dinh(hs, 0.5 + hash(i, 2) * 0.3, Math.cos(a) * 0.36, -0.02, Math.sin(a) * 0.36, i * 1.9 + 1); }
  const D = o.duong || [[0, 0, 5, 0, 1]]; let goc = 0, tp = null;
  k.capNhat.push(t => { const an = t < (o.tu ?? 0) || t > (o.den ?? 1e9); g.visible = !an; if (an) return;
    let j = 0; while (j < D.length - 1 && t > D[j + 1][0]) j++; const A = D[j], B = D[Math.min(j + 1, D.length - 1)]; const u = B[0] > A[0] ? sm(clamp((t - A[0]) / (B[0] - A[0]), 0, 1)) : 0;
    let co = A[4] + (B[4] - A[4]) * u; if (o.phinh) co *= 1 + (o.phinh[2] - 1) * sm(clamp((t - o.phinh[0]) / (o.phinh[1] - o.phinh[0]), 0, 1));
    g.position.set(A[1] + (B[1] - A[1]) * u, A[2] + (B[2] - A[2]) * u, A[3] + (B[3] - A[3]) * u); g.scale.setScalar(co); if (o.tay && ctx?.nv[o.tay]) g.position.copy(ctx.nv[o.tay].diem('tayP')).add(V(0, co * 1.35, 0));
    let w = 0.05; for (const [x0, x1, v] of (o.xoay || [])) if (t >= x0 && t <= x1) w = v; if (tp != null) goc += w * 6.283 * (t - tp); tp = t; g.rotation.y = goc;
    for (let i = 0; i < 50; i++) { const a = hash(i, 11) * 6.283 + t * (0.6 + w), r = co * (0.55 + hash(i, 12) * 0.35), y = co * ((hash(i, 13) - 0.5) * 1.4); k.DUST.emit(g.position.clone().add(V(Math.cos(a) * r, y, Math.sin(a) * r)), co * 0.12, [0.08, 0.06, 0.1], 0.3); }
    ul.t.value = t; const dl = o.lua != null && t >= o.lua ? Math.min(1, (t - o.lua) / 1.5) : 0; ul.l.value = dl; den.intensity = dl * 2.6 * (0.85 + 0.15 * Math.sin(t * 11) * Math.sin(t * 7.3)); vo.visible = dl > 0; if (dl > 0) { den.position.copy(g.position); den.target.position.set(0, 0, 0); } // dung nham tưới từ đỉnh xuống rồi lửa bọc kín, hắt đỏ cả vùng dưới
    if (dl > 0) for (let i = 0; i < 70; i++) { const a = hash(i, 71) * 6.283 + t * 0.15, ph = (t * 0.35 + hash(i, 73)) % 1, r = co * (0.62 + hash(i, 74) * 0.25); k.FX.emit(g.position.clone().add(V(Math.cos(a) * r, co * (-0.7 - ph * 0.5 + hash(i, 72) * 0.9), Math.sin(a) * r)), co * 0.006 * (1.3 - ph) + 0.05, [1, 0.4, 0.1], dl * (1 - ph)); }
    if (w > 0.5) for (let i = 0; i < 16; i++) { const a = hash(i, 21) * 6.283 + t * 3, r = co * (0.7 + ((t * 2 + hash(i, 22)) % 1) * 0.8); k.DUST.emit(g.position.clone().add(V(Math.cos(a) * r, co * (hash(i, 23) - 0.6), Math.sin(a) * r)), co * 0.05, [0.25, 0.22, 0.2], 0.8); } });
  return g;
}
// luồng khí phun từ miệng (đan khí vàng / nguyên anh chi khí tím trắng cuộn như rồng): o {nv (phun từ miệng) | tu_vi, den_vi | den_nv, mau, mau2, tu, den, day (độ dày), xoan (xoắn)}
export function phunKhi(k, ctx, o) {
  const c1 = o.mau || [1, 0.85, 0.35], c2 = o.mau2 || [1, 1, 0.85];
  // thân luồng khí: ống cuộn như rồng, mây khí chảy dọc thân (hạt sáng bay quanh)
  const ND = 72, NC = 14, uk = { t: { value: 0 }, a: { value: 0 }, c1: { value: new THREE.Color(...c1) }, c2: { value: new THREE.Color(...c2) } }, og = new THREE.PlaneGeometry(1, 1, NC, ND), OP = og.attributes.position;
  const om = new THREE.Mesh(og, new THREE.ShaderMaterial({ uniforms: uk, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 u; varying vec3 q; void main(){ u = uv; q = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: NHIEU_GLSL + 'varying vec2 u; varying vec3 q; uniform float t; uniform float a; uniform vec3 c1; uniform vec3 c2; void main(){ float g = u.x * 6.283; vec3 p = vec3(cos(g) * 1.3, sin(g) * 1.3, u.y * 9.0 - t * 4.0); float n = fb(p + 1.3 * fb(p * 1.5)); float s = smoothstep(0.38, 0.78, n); gl_FragColor = vec4(mix(c1 * 0.75, c2, s * s), a * s * (1.0 - smoothstep(0.75, 1.0, u.y)) * 0.85); }' })); om.frustumCulled = false; om.visible = false; om.renderOrder = 6; k.scene.add(om);
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); om.visible = d >= 0 && t <= (o.den ?? 1e9); });
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0 || t > (o.den ?? 1e9)) return; const nv = o.nv && ctx.nv[o.nv]; let A = o.tu_vi ? V3(o.tu_vi) : nv ? nv.diem('dau') : null; if (!A) return; if (nv && !o.tu_vi) { A.y -= 0.08 * nv.root.scale.x; A.add(V(Math.sin(nv.root.rotation.y), 0, Math.cos(nv.root.rotation.y)).multiplyScalar(0.12 * nv.root.scale.x)); }
    const B = o.den_nv && ctx.nv[o.den_nv] ? ctx.nv[o.den_nv].diem('nguc') : V3(o.den_vi); const dir = B.clone().sub(A); const L = dir.length(); dir.normalize(); const side = V(0, 1, 0).cross(dir); if (side.lengthSq() < 1e-4) side.set(1, 0, 0); side.normalize(); const up = dir.clone().cross(side).normalize();
    const phong = clamp(d / 0.7, 0, 1), day = o.day ?? 0.15, xo = o.xoan ?? 3;
    for (let iy = 0; iy <= ND; iy++) { const u = (1 - iy / ND) * phong, aw = u * xo * 4.2 - t * 2.4, lech = day * (0.12 + Math.min(1, u * 3) * 2.2), R = day * (0.25 + u * 1.05) * (1 + 0.18 * Math.sin(u * 22 - t * 7)); const tam = A.clone().addScaledVector(dir, u * L).addScaledVector(side, Math.cos(aw) * lech).addScaledVector(up, Math.sin(aw) * lech); for (let ix = 0; ix <= NC; ix++) { const g = ix / NC * 6.283; OP.setXYZ(iy * (NC + 1) + ix, tam.x + (side.x * Math.cos(g) + up.x * Math.sin(g)) * R, tam.y + (side.y * Math.cos(g) + up.y * Math.sin(g)) * R, tam.z + (side.z * Math.cos(g) + up.z * Math.sin(g)) * R); } } OP.needsUpdate = true; uk.t.value = t; uk.a.value = Math.min(1, d / 0.2) * Math.min(1, ((o.den ?? 1e9) - t) / 0.3);
    for (let i = 0; i < 140; i++) { const u = ((t * 0.9 + i / 140) % 1) * phong; const r = day * (0.3 + u * 1.4), a = u * xo * 6.283 - t * 5 + (i % 3) * 2.09; const p = A.clone().addScaledVector(dir, u * L).addScaledVector(side, Math.cos(a) * r).addScaledVector(up, Math.sin(a) * r); const m = i % 4 ? c1 : c2; k.FX.emit(p, day * (0.5 + u * 1.5), m, 0.75 * (1 - u * 0.4)); }
    k.FX.emit(A, Math.min(0.35, day * 0.6), c2, 0.5); });
}

// ===== chương 76 =====
// người nổ thành sương máu → sương cựa quậy tụ thành huyết châu loé vàng → bay vào miệng kẻ hút (Bạch Triển): o {diem: [[t, x, y, z]...] (mỗi điểm một lần nổ), chau [x,y,z], tu_chau, nuot: [t, nv], den}
export function suongMau(k, ctx, o) {
  const C = V3(o.chau || [0, 2, 0]);
  k.capNhat.push(t => { if (t > (o.den ?? 1e9)) return; const tc = o.tu_chau ?? 1e9; const nu = o.nuot && ctx.nv[o.nuot[1]];
    for (const [t0, x, y, z] of (o.diem || [])) { const d = t - t0; if (d < 0) continue; const tu = clamp((t - tc) / 1.2, 0, 1); if (tu >= 1) continue;
      for (let i = 0; i < 26; i++) { const a = hash(i, 21) * 6.283, r = Math.min(1, d / 0.45) * (0.25 + hash(i, 22) * 0.75); k.DUST.emit(V(x + Math.cos(a) * r, y + (hash(i, 23) - 0.4) * 1.3 * Math.min(1, d / 0.45), z + Math.sin(a) * r).lerp(C, tu * tu), (0.5 + hash(i, 24) * 0.4) * (1 - tu * 0.8), [0.42, 0.02, 0.035], 0.3 * (1 - tu * 0.6)); } // màn sương đỏ
      for (let i = 0; i < 150; i++) { const a = hash(i, t0 * 10) * 6.283, e = (hash(i, 7) - 0.3) * 1.6, r = Math.min(1, d / 0.35) * (0.6 + hash(i, 8) * 0.9); const P = V(x + Math.cos(a) * Math.cos(e) * r, y + Math.sin(e) * r * 0.8 + Math.sin(t * 3 + i) * 0.08, z + Math.sin(a) * Math.cos(e) * r).lerp(C, tu * tu); k.DUST.emit(P, (0.05 + hash(i, 9) * 0.1) * (1 - tu * 0.5), [0.55, 0.03, 0.04], 0.55 * (1 - tu * 0.5)); } }
    if (t >= tc) { let P = C.clone(); const a = Math.min(1, (t - tc) / 1.0); if (nu && t >= o.nuot[0]) { const u = clamp((t - o.nuot[0]) / 0.5, 0, 1); P = P.lerp(nu.diem('dau').add(V(0, -0.08, 0.05)), u * u); if (u >= 1) return; } k.FX.emit(P, 0.09 * a, [1, 0.85, 0.3], 1); k.FX.emit(P, 0.35 * a, [0.9, 0.2, 0.1], 0.5); for (let i = 0; i < 12; i++) { const an = t * 4 + i * 0.52; k.FX.emit(P.clone().add(V(Math.cos(an) * 0.14, Math.sin(an * 1.3) * 0.1, Math.sin(an) * 0.14)), 0.025, [1, 0.8, 0.3], 0.8 * a); } } });
}
// lửa trại / lò lửa: ngọn lửa toon nhiều lớp (cam → vàng → lõi sáng) uốn theo nhiễu, tàn lửa bay, đèn hắt cam bập bùng. goc = vật chứa (lò), o {to: cao ngọn lửa (m), sang: độ hắt sáng}
export function luaChay(k, goc, o = {}) {
  const H = o.to ?? 0.6, W = H * 0.62, g = new THREE.Group(); g.position.y = 0.2; goc.add(g); const uni = { t: { value: 0 } };
  const LOP = []; for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(W * (1.5 - i * 0.16), H * (1.35 - (i % 2) * 0.3)).translate(0, H * (0.675 - (i % 2) * 0.15), 0), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { t: uni.t, s: { value: i * 3.7 } },
    vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `varying vec2 u; uniform float t, s; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 4375.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      void main(){ float y = u.y, x = (u.x - 0.5) * 2.0; float a = n(vec2(u.x * 3.0 + s, y * 2.6 - t * 2.6)), b = n(vec2(u.x * 7.0 - s, y * 5.0 - t * 4.2)); x += (a - 0.5) * 0.9 * y + sin(t * 3.0 + s) * 0.12 * y; float r = (1.0 - pow(y, 0.85)) * (0.62 + 0.5 * a) * smoothstep(0.0, 0.14, y + 0.05); float d = r - abs(x) - (b - 0.35) * 0.4 * y; if (d < 0.0) discard;
      vec3 c = d > 0.34 ? vec3(1.0, 0.95, 0.68) : d > 0.17 ? vec3(1.0, 0.72, 0.2) : d > 0.05 ? vec3(1.0, 0.42, 0.08) : vec3(0.85, 0.18, 0.04); gl_FragColor = vec4(c, 0.93); }` })); m.position.set((i - 1.5) * W * 0.16, 0, (i % 2 - 0.5) * W * 0.18); m.renderOrder = 5 + i; g.add(m); LOP.push(m); }
  const den = []; goc.traverse(m => { if (m.isPointLight) den.push(m); }); const sang = o.sang; if (sang) for (const d of den) { d.distance = 15; d.position.y = Math.max(d.position.y, 0.9); }
  const q = new THREE.Quaternion(), D = new THREE.Vector3(), C = new THREE.Vector3(), cam = k.camera || k.cam;
  k.capNhat.push(t => { uni.t.value = t; goc.getWorldPosition(C); if (cam) { cam.getWorldPosition(D).sub(C); const ry = Math.atan2(D.x, D.z); goc.getWorldQuaternion(q).invert(); for (const m of LOP) m.quaternion.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), ry)); }
    const ba = 1 + 0.12 * Math.sin(t * 9.1) + 0.09 * Math.sin(t * 14.7 + 1) + 0.06 * Math.sin(t * 23); if (sang) for (const d of den) d.intensity = sang * ba;
    const P = C.clone().add(V(0, 0.3, 0)); k.FX.emit(P.clone().add(V(0, H * 0.35, 0)), H * 1.5 * ba, [1, 0.45, 0.12], 0.16);
    for (let i = 0; i < 14; i++) { const ph = (t * (0.35 + hash(i, 1) * 0.3) + hash(i, 2)) % 1; k.FX.emit(P.clone().add(V(Math.sin(i * 2.3 + ph * 5) * 0.16 * (1 + ph), H * 0.5 + ph * H * 2.4, Math.cos(i * 1.7 + ph * 4) * 0.16 * (1 + ph))), 0.018, [1, 0.6, 0.2], 0.95 * (1 - ph)); }
    for (let i = 0; i < 10; i++) { const ph = (t * 0.28 + i / 10) % 1; k.DUST.emit(P.clone().add(V(Math.sin(i + ph * 3) * 0.15 + ph * 0.4, H + ph * H * 3, 0)), H * (0.25 + ph * 0.7), [0.3, 0.28, 0.3], 0.1 * Math.sin(Math.PI * ph)); } });
}
// mây đen cuồn cuộn kéo tới che trời, chớp tím lập loè bên trong: o {vi: tâm, r: bán kính, tu, tu_vi: nơi kéo tới từ đó, lau}
export function mayDen(k, o) {
  const B = V3(o.vi), A = V3(o.tu_vi || [B.x + 14, B.y + 6, B.z + 12]), R = o.r ?? 9;
  k.capNhat.push(t => { if (!trong(t, o)) return; const u = clamp((t - (o.tu ?? 0)) / (o.lau ?? 2), 0, 1), e = u * u * (3 - 2 * u), C = A.clone().lerp(B, e); const nhay = Math.max(0, Math.sin(t * 5.3) * Math.sin(t * 13.1 + 1) - 0.45) * 1.6;
    for (let i = 0; i < 190; i++) { const a = hash(i, 1) * 6.283 + t * (0.25 + 0.5 * (1 - hash(i, 2))), r = R * Math.sqrt(hash(i, 2)), day = 1 - r / R; const P = C.clone().add(V(Math.cos(a) * r, (hash(i, 3) - 0.5) * R * 0.3 * (0.4 + day) - day * R * 0.12, Math.sin(a) * r * 0.55)); const s = R * (0.13 + hash(i, 4) * 0.13), g = 0.1 + hash(i, 5) * 0.15 + (hash(i, 3) < 0.35 ? 0.1 : 0) + nhay * day * 0.5; k.DUST.emit(P, s, [g * 0.95, g * 0.88, g * 1.25], 0.55 * (0.3 + 0.7 * e)); } });
}
// ===== chương 76–77: trận pháp bảo đầu tiên =====
const MAU_KIEM = { luc: [0.35, 1, 0.45], lam: [0.35, 0.6, 1], den: [0.35, 0.1, 0.5], do: [1, 0.2, 0.15], vang: [1, 0.85, 0.3] };
const noiDuong = (D, t) => { let j = 0; while (j < D.length - 1 && t >= D[j + 1][0]) j++; const A = D[j], B = D[Math.min(j + 1, D.length - 1)]; if (t <= D[0][0]) return V(D[0][1], D[0][2], D[0][3]); if (B[0] <= A[0] || t >= B[0]) return V(B[1], B[2], B[3]); const u = (t - A[0]) / (B[0] - A[0]); return V(A[1] + (B[1] - A[1]) * u, A[2] + (B[2] - A[2]) * u, A[3] + (B[3] - A[3]) * u); };
// phi kiếm kỳ quái: o.duong [[t,x,y,z]...] (hai mốc cùng t = thuấn di: tan điểm sáng chỗ cũ, hiện chỗ mới), o.mau [[t,'luc'|'lam'|'den']], o.hu_anh [[t0,t1]] hư ảnh đỏ phóng trước mũi kiếm, o.run [[t0,t1]] run bần bật, o.diem_vang t: chấm vàng + xoáy đen; o {tu, den, co}
export function phiKiemLa(k, o) {
  const g = new THREE.Group(); k.scene.add(g); const co = o.co ?? 1; const mat = new THREE.MeshBasicMaterial({ color: 0x66ff77 }); const luoi = new THREE.Mesh(new THREE.BoxGeometry(0.035 * co, 0.012 * co, 0.55 * co), mat); luoi.position.z = 0.2 * co; g.add(luoi);
  const chuoi = new THREE.Mesh(new THREE.BoxGeometry(0.03 * co, 0.03 * co, 0.16 * co), new THREE.MeshToonMaterial({ color: 0x2a2a30 })); chuoi.position.z = -0.14 * co; g.add(chuoi); const ho = new THREE.Mesh(new THREE.BoxGeometry(0.14 * co, 0.025 * co, 0.03 * co), new THREE.MeshToonMaterial({ color: 0x3a3a44 })); ho.position.z = -0.05 * co; g.add(ho);
  const D = o.duong || [[0, 0, 1.5, 0]]; let truoc = null, tTruoc = null;
  k.capNhat.push(t => { const an = t < (o.tu ?? 0) || t > (o.den ?? 1e9); g.visible = !an; if (an) return;
    let m = 'luc'; for (const [tt, v] of (o.mau || [])) if (t >= tt) m = v; const c = MAU_KIEM[m] || MAU_KIEM.luc; mat.color.setRGB(c[0], c[1], c[2]);
    let P = noiDuong(D, t); for (const [r0, r1] of (o.run || [])) if (t >= r0 && t <= r1) P.add(V(Math.sin(t * 71) * 0.03, Math.sin(t * 53) * 0.03, Math.sin(t * 61) * 0.03));
    const nhay = truoc && truoc.distanceTo(P) > 1.2 && t - tTruoc < 0.1; if (nhay) { for (let i = 0; i < 30; i++) { k.FX.emit(truoc.clone().add(V((hash(i, 1) - 0.5) * 0.5, (hash(i, 2) - 0.5) * 0.5, (hash(i, 3) - 0.5) * 0.5)), 0.05, c, 1); k.FX.emit(P.clone().add(V((hash(i, 4) - 0.5) * 0.3, (hash(i, 5) - 0.5) * 0.3, (hash(i, 6) - 0.5) * 0.3)), 0.05, c, 1); } }
    const sau = noiDuong(D, t + 0.04); if (sau.distanceTo(P) > 0.005) g.lookAt(sau); g.position.copy(P); truoc = P.clone(); tTruoc = t;
    k.FX.emit(P, 0.25 * co, c, 0.45); for (let i = 0; i < 10; i++) { const q = V(0, 0, (i / 10) * 0.55 * co).applyQuaternion(g.quaternion).add(P); k.FX.emit(q, 0.05 * co, c, 0.6); }
    if (o.diem_vang != null && t >= o.diem_vang) for (let i = 0; i < 24; i++) { const a = i / 24 * 6.283 + t * 6, r = 0.18 + (i % 3) * 0.12; const q = V(Math.cos(a) * r, Math.sin(a) * r, (i % 5) * 0.1).applyQuaternion(g.quaternion).add(P); k.DUST.emit(q, 0.06, [0.05, 0.02, 0.08], 0.7); if (i % 4 === 0) k.FX.emit(q, 0.03, MAU_KIEM.vang, 1); }
    for (const [h0, h1] of (o.hu_anh || [])) if (t >= h0 && t <= h1) { const u = (t - h0) / Math.max(0.01, h1 - h0); const ra = V(0, 0, 0.6 + u * 2.4).applyQuaternion(g.quaternion).add(P); for (let i = 0; i < 16; i++) { const q = V(0, 0, (i / 16) * 0.8 * co).applyQuaternion(g.quaternion).add(ra); k.FX.emit(q, 0.08 * co, MAU_KIEM.do, 0.85 * (1 - u * 0.5)); } k.FX.emit(ra, 0.35, MAU_KIEM.do, 0.5); } });
  return g;
}
// tiên xà (roi rắn que gỗ đen): đầu rắn theo o.duong, thân là chuỗi đốt nối từ tay o.nv; o.ghep [t0,t1]: que gỗ bay tới nối thành thân; o.dut t: đứt đôi, các đốt rơi xuống đất; o {nv, duong, tu, den, n}
export function tienXa(k, ctx, o) {
  const N = o.n ?? 14; const go = new THREE.MeshToonMaterial({ color: 0x1e1812 }); const DOT = []; for (let i = 0; i < N; i++) { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.2, 6), go); m.visible = false; k.scene.add(m); DOT.push({ m, roi: null }); }
  const dau = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.14, 6), go); dau.visible = false; k.scene.add(dau);
  k.capNhat.push(t => { const an = t < (o.tu ?? 0) || t > (o.den ?? 1e9); if (an) { for (const d of DOT) d.m.visible = false; dau.visible = false; return; } const nv = ctx.nv[o.nv]; const A = nv ? nv.diem('tayP') : V(0, 1, 0); const B = noiDuong(o.duong || [[0, A.x, A.y, A.z]], t);
    const gh = o.ghep ? clamp((t - o.ghep[0]) / (o.ghep[1] - o.ghep[0]), 0, 1) : 1; const dut = o.dut != null && t >= o.dut;
    for (let i = 0; i < N; i++) { const d = DOT[i]; const u = (i + 0.5) / N; let P = A.clone().lerp(B, u); P.y += Math.sin(u * Math.PI) * 0.2 + Math.sin(u * 9 + t * 8) * 0.06;
      if (gh < 1) { const bay = clamp(gh * 1.6 - u * 0.6, 0, 1); P = P.clone().lerp(V(A.x + (hash(i, 1) - 0.5) * 1.2, A.y + hash(i, 2) * 0.6, A.z + (hash(i, 3) - 0.5) * 1.2), 1 - bay); }
      if (dut) { if (!d.roi) d.roi = { p: P.clone(), t: t }; const dd = t - d.roi.t; P = d.roi.p.clone().add(V((hash(i, 4) - 0.5) * dd, 0, (hash(i, 5) - 0.5) * dd)); P.y = Math.max(0.03, d.roi.p.y - 4.9 * dd * dd); }
      const Q = A.clone().lerp(B, Math.min(1, u + 0.05)); d.m.position.copy(P); d.m.lookAt(Q); d.m.rotateX(Math.PI / 2); d.m.visible = true; if (dut && P.y <= 0.04) d.m.rotation.set(Math.PI / 2, 0, hash(i, 6) * 3); }
    dau.visible = !dut; dau.position.copy(B); dau.lookAt(B.clone().add(B.clone().sub(A))); dau.rotateX(Math.PI / 2); if (!dut) k.FX.emit(B, 0.12, [0.5, 0.35, 0.2], 0.25); });
}
// màn sáng ngọc giản (khiên tròn đứng trước người): o {vi, huong (độ), r, tu, den, nut t (nứt mạng nhện), va t (phun linh khí: lam→xanh đục, vết nứt liền)}
export function khienSang(k, o) {
  const R = o.r ?? 0.9; const mat = new THREE.MeshBasicMaterial({ color: 0x5aa0ff, transparent: true, opacity: 0.3, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending }); const m = new THREE.Mesh(new THREE.CircleGeometry(R, 40), mat); m.position.set(...o.vi); m.rotation.y = (o.huong ?? 0) * Math.PI / 180; m.visible = false; k.scene.add(m);
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); m.visible = d >= 0 && t <= (o.den ?? 1e9); if (!m.visible) return; const u = Math.min(1, d / 0.3); m.scale.setScalar(0.2 + 0.8 * u);
    const va = o.va != null && t >= o.va ? Math.min(1, (t - o.va) / 0.8) : 0; mat.color.setRGB(0.35 - 0.1 * va, 0.62 + 0.3 * va, 1 - 0.55 * va); mat.opacity = (0.28 + 0.35 * va) * (0.9 + 0.1 * Math.sin(t * 20));
    const C = m.position, X = V(1, 0, 0).applyQuaternion(m.quaternion), Y = V(0, 1, 0);
    for (let i = 0; i < 36; i++) { const a = i / 36 * 6.283; k.FX.emit(C.clone().addScaledVector(X, Math.cos(a) * R * u).addScaledVector(Y, Math.sin(a) * R * u), 0.04, [0.6, 0.85, 1], 0.6); }
    if (o.nut != null && t >= o.nut) { const dn = Math.min(1, (t - o.nut) / 0.4) * (1 - va); for (let n = 0; n < 9; n++) { const a = n / 9 * 6.283 + hash(n, 9); for (let st = 1; st < 12; st++) { const r = st / 12 * R * dn; const P = C.clone().addScaledVector(X, Math.cos(a + Math.sin(st + n) * 0.15) * r).addScaledVector(Y, Math.sin(a + Math.sin(st + n) * 0.15) * r); k.FX.emit(P, 0.025, [1, 1, 1], 0.9 * dn); } } } });
}
// ngọc phù đan bảo — chín ký hiệu vàng: o.vi (ngọc phù lơ lửng), o.tu (ký hiệu nổi), o.hang t (tách ra xếp hàng chín), o.long [t, x,y,z] (ba ký hiệu thành chữ phẩm, điện vàng nối thành lồng quanh điểm), o.ban [t, nv] (sáu ký hiệu lao tới nv; in lên người ở o.cham_t [t1,t2,t3] — mặc định t+0.6, +1.0, +1.5; cái thứ ba: thân nổ tan tro, ẩn người), o.ve t (ba ký hiệu còn lại về), o.thu t (ba ký hiệu ở lồng: hai tan, một về)
export function ngocPhu9(k, ctx, o) {
  const C = V3(o.vi); const glyph = canvasTex2(); const mats = []; const G = [];
  for (let i = 0; i < 9; i++) { const mat = new THREE.SpriteMaterial({ map: glyph, color: 0xffd860, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }); const sp = new THREE.Sprite(mat); sp.scale.setScalar(0.28); sp.visible = false; k.scene.add(sp); G.push(sp); mats.push(mat); }
  const nen = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.24, 0.03), new THREE.MeshToonMaterial({ color: 0xa89a6a })); nen.position.copy(C); k.scene.add(nen);
  let noTro = null;
  k.capNhat.push(t => { if (t < (o.tu ?? 0) - 0.5) { nen.visible = false; G.forEach(g => g.visible = false); return; } nen.visible = true; nen.rotation.y = t * 0.6; k.FX.emit(C, 0.5, [1, 0.85, 0.4], 0.25 + 0.1 * Math.sin(t * 4));
    const nv = o.ban && ctx.nv[o.ban[1]]; const LC = o.long ? V(o.long[1], o.long[2], o.long[3]) : null;
    for (let i = 0; i < 9; i++) { const g = G[i]; let P = C.clone().add(V(Math.cos(i * 0.7 + t) * 0.1, Math.sin(i * 1.3) * 0.1, 0.02)); let hien = t >= (o.tu ?? 0) + i * 0.05;
      if (o.hang != null && t >= o.hang) { const u = clamp((t - o.hang) / 0.5, 0, 1); P = P.lerp(C.clone().add(V((i - 4) * 0.36, 0.45, 0)), u); }
      if (i < 3 && LC && t >= o.long[0]) { const u = clamp((t - o.long[0]) / 0.3, 0, 1); const a = i / 3 * 6.283 + 1.57; P = P.lerp(LC.clone().add(V(Math.cos(a) * 0.7, Math.sin(a) * 0.7, 0)), u); if (o.thu != null && t >= o.thu) { const v = clamp((t - o.thu) / 0.8, 0, 1); if (i < 2) { hien = v < 0.6; g.scale.setScalar(0.28 * (1 - v)); } else P = P.lerp(C, v); } }
      if (i >= 3 && nv && t >= o.ban[0]) { const j = i - 3; const HT = o.cham_t || [o.ban[0] + 0.6, o.ban[0] + 1.0, o.ban[0] + 1.5]; const tc = j < 3 ? HT[j] : 1e9; const u = clamp((t - o.ban[0]) / (tc - o.ban[0]), 0, 1); const dich = nv.diem('nguc'); if (j < 3) { P = P.lerp(dich, u); if (t >= tc) hien = false; } else { P = P.lerp(dich.clone().add(V(0, 0.6 + j * 0.2, -0.6)), Math.min(1, (t - o.ban[0]) / 0.8)); if (o.ve != null && t >= o.ve) P = P.lerp(C, clamp((t - o.ve) / 0.6, 0, 1)); } }
      g.position.copy(P); g.visible = hien; }
    if (LC && t >= o.long[0] && !(o.thu != null && t > o.thu + 0.6)) { const D = [0, 1, 2].map(i => G[i].position); for (let a = 0; a < 3; a++) { const A = D[a], B = D[(a + 1) % 3]; for (let s = 0; s < 14; s++) { const u = s / 13; const P = A.clone().lerp(B, u).add(V((hash(s, a + t * 30 | 0) - 0.5) * 0.08, (hash(s + 7, a + t * 30 | 0) - 0.5) * 0.08, 0)); k.FX.emit(P, 0.04, [1, 0.9, 0.4], 1); } } }
    if (nv && t >= o.ban[0]) { const HT = o.cham_t || [o.ban[0] + 0.6, o.ban[0] + 1.0, o.ban[0] + 1.5]; const d3 = HT[2]; for (const tc of [HT[0], HT[1]]) if (t >= tc && t < tc + 0.3) { const P = nv.diem('nguc'); k.FX.emit(P, 0.6, [1, 0.85, 0.3], 1 - (t - tc) / 0.3); }
      if (t >= d3) { if (!noTro) { noTro = nv.diem('nguc'); nv.root.visible = false; } const dd = t - d3; if (dd < 0.4) k.FX.emit(noTro, 1.4 * (1 - dd / 0.4), [1, 0.9, 0.5], 1); if (dd < 3) for (let i = 0; i < 60; i++) { const ph = (dd * 0.5 + hash(i, 11) * 0.5); k.DUST.emit(noTro.clone().add(V((hash(i, 12) - 0.5) * 1.2 + ph * 1.5, (hash(i, 13) - 0.6) * 1.4 + ph * 0.6, (hash(i, 14) - 0.5) * 1.2)), 0.06 + ph * 0.1, [0.35, 0.33, 0.3], 0.7 * (1 - dd / 3)); } } } });
}
function canvasTex2() { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); g.strokeStyle = '#fff'; g.lineWidth = 5; g.beginPath(); g.moveTo(14, 14); g.lineTo(50, 14); g.moveTo(32, 14); g.lineTo(32, 52); g.moveTo(16, 34); g.lineTo(48, 34); g.moveTo(18, 52); g.lineTo(46, 52); g.stroke(); g.beginPath(); g.arc(32, 32, 27, 0, 6.283); g.lineWidth = 3; g.stroke(); const t = new THREE.CanvasTexture(c); return t; }

// kim quang lượn như giao long (ch.79): dải sáng vàng đầu to đuôi nhỏ bay vòng quanh o.nv (ngực) hoặc o.tam [x,y,z]; o.r, o.toc (vòng/giây), o.pha; o.doi [[t, x,y,z]...]: rời vòng lao tới điểm; o {nv|tam, r, toc, pha, tu, den, doi}
export function kimGiao(k, ctx, o) {
  k.capNhat.push(t => { if (!trong(t, o)) return; const nv = o.nv && ctx.nv[o.nv]; const C = nv ? nv.diem('nguc') : V3(o.tam || [0, 1.5, 0]); const R = o.r ?? 0.9, w = (o.toc ?? 0.6) * 6.283, ph = o.pha ?? 0;
    const viTri = tt => { let P = C.clone().add(V(Math.cos(tt * w + ph) * R, Math.sin(tt * w * 1.7 + ph) * 0.25, Math.sin(tt * w + ph) * R)); if (o.doi) { let j = -1; for (let i = 0; i < o.doi.length; i++) if (tt >= o.doi[i][0]) j = i; if (j >= 0) { const D = o.doi[j]; const u = clamp((tt - D[0]) / 0.35, 0, 1); P = P.lerp(V(D[1], D[2], D[3]).add(V(Math.cos(tt * 9 + ph) * 0.25, Math.sin(tt * 7) * 0.15, Math.sin(tt * 9 + ph) * 0.25)), u); } } return P; };
    for (let i = 0; i < 40; i++) { const tt = t - i * 0.012; const P = viTri(tt); k.FX.emit(P, 0.07 * (1 - i / 40) + 0.015, [1, 0.82 + 0.1 * (1 - i / 40), 0.35], 0.95 * (1 - i / 44)); }
    k.FX.emit(viTri(t), 0.22, [1, 0.8, 0.3], 0.5); });
}
