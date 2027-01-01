// Hiệu ứng tiên thuật chương 11–20: thổ nạp (hai làn khí trắng cuộn như rồng), mây lành bảy màu dưới chân, phù dán chân loé trắng,
// cấm chế (vòm tím loé, đá nát thành bụi), châu hút nước (giọt nước bay lơ lửng rồi hoá đốm sáng lao vào châu), sương giá phủ người, thần thức quét.
import { THREE, V, V3, clamp, lerp, hash } from './core.js';
const trong = (t, o) => t >= (o.tu ?? 0) && t <= (o.den ?? 1e9);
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
// thần thức quét: vòng sóng trong suốt lan ra từ người/ điểm: o {vi, tu, r}
export function thanThuc(k, o) {
  const C = V3(o.vi), R = o.r ?? 6; k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0 || d > 1.6) return; const r = R * d / 1.6; for (let i = 0; i < 90; i++) { const a = i / 90 * 6.283; for (const y of [0.3, 1.2, 2.1]) k.FX.emit(C.clone().add(V(Math.cos(a) * r, y, Math.sin(a) * r)), 0.05, [0.7, 0.85, 1], 0.35 * (1 - d / 1.6)); } });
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
// gân xanh nổi (ch.22): đốm sáng xanh giật theo nhịp tim dọc tay/ cổ/ thái dương: o {nv, tu, den}
export function ganXanh(k, ctx, o) {
  const BO = [['leftUpperArm', 'leftLowerArm'], ['leftLowerArm', 'leftHand'], ['rightUpperArm', 'rightLowerArm'], ['rightLowerArm', 'rightHand'], ['neck', 'head']];
  k.capNhat.push(t => { if (t < (o.tu ?? 0) || t > (o.den ?? 1e9)) return; const nv = ctx.nv[o.nv]; if (!nv) return; const nhip = 0.55 + 0.45 * Math.pow(Math.max(0, Math.sin(t * 2 * Math.PI * 2.2)), 3);
    for (const [a, b] of BO) { const A = nv.vrm.humanoid.getNormalizedBoneNode(a), Bn = nv.vrm.humanoid.getNormalizedBoneNode(b); if (!A || !Bn) continue; const pa = A.getWorldPosition(V()), pb = Bn.getWorldPosition(V());
      for (let i = 0; i < 12; i++) { const u = i / 11; const p = pa.clone().lerp(pb, u).add(V(Math.sin(u * 17 + a.length) * 0.02, Math.cos(u * 13) * 0.015, Math.sin(u * 11 + 1) * 0.02)); k.FX.emit(p, 0.016 * nhip + 0.006, [0.3, 0.75, 0.45], 0.8 * nhip); } } });
}
// không gian rạn như kính (mộng cảnh bị "xé"): vết nứt trắng lan từ giữa khung ra, chớp trắng: o {tu, den}
export function ranKinh(k, o) {
  const N = 14, VET = []; for (let i = 0; i < N; i++) { let a = hash(i, 1) * 6.283, x = 0, y = 0; const p = [[0, 0]]; for (let j = 0; j < 8; j++) { a += (hash(i, j + 2) - 0.5) * 0.9; x += Math.cos(a) * 0.18; y += Math.sin(a) * 0.12; p.push([x, y]); } VET.push(p); }
  k.capNhat.push(t => { const d = t - (o.tu ?? 0); if (d < 0 || t > (o.den ?? (o.tu ?? 0) + 1.2)) return; const c = k.camera; const f = V(0, 0, -1).applyQuaternion(c.quaternion), r = V(1, 0, 0).applyQuaternion(c.quaternion), u = V(0, 1, 0).applyQuaternion(c.quaternion);
    const C = c.position.clone().addScaledVector(f, 1.2); const len = Math.min(1, d / 0.5);
    for (const p of VET) { const n = Math.floor(len * (p.length - 1)); for (let j = 0; j < n; j++) for (let q = 0; q < 4; q++) { const a = p[j], b = p[j + 1], w = q / 4; k.FX.emit(C.clone().addScaledVector(r, a[0] + (b[0] - a[0]) * w).addScaledVector(u, a[1] + (b[1] - a[1]) * w), 0.012, [0.95, 0.97, 1], 0.9); } } });
}
