// BoiCanh: dựng bối cảnh theo tên + giờ trong ngày. Mỗi hàm dựng trả về { capNhat(t), diem: {...} }
import { THREE, V, V3, clamp, lerp, sm, rnd, hash, toon, addOutline, mesh, box, canvasTex, woodTex, noiseTex, deg } from './core.js';
import { nhieu, vanDa, daMat, daKhoi, nhuDa, baiXuong, tiaSang } from './chatlieu.js';
import * as KT from './kientruc.js'; // kiến trúc tông môn (điện, lầu, tháp, bài lâu, quần thể núi)
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';

// ---------- ánh sáng theo giờ ----------
const GIO = {
  'chieu': { sun: [0xffc890, 2.5], sunPos: [-6, 4, 5], hemi: [0xffe0bc, 0x7a5a40, 1.0], fog: [0xe8b888, 22, 140], sky: [[0.36, 0.52, 0.78], [0.98, 0.72, 0.45], [1.0, 0.82, 0.55]], sunDir: [-0.7, 0.12, 0.7] },
  'chang-vang': { sun: [0xff9a6a, 1.6], sunPos: [-6, 3, 5], hemi: [0x9a90c0, 0x3a2a2a, 0.95], fog: [0x5a3a50, 18, 120], sky: [[0.12, 0.1, 0.27], [0.5, 0.28, 0.42], [0.98, 0.55, 0.32]], sunDir: [-0.75, 0.05, 0.66] },
  'dem': { sun: [0x8fb0ff, 0.9], sunPos: [5, 8, -4], hemi: [0x4a5a90, 0x1a1420, 0.75], fog: [0x141a30, 18, 110], sky: [[0.02, 0.03, 0.09], [0.06, 0.08, 0.18], [0.14, 0.15, 0.28]], sunDir: [0.4, 0.5, -0.75], moon: true },
  'sang-suong': { sun: [0xfff0dc, 1.5], sunPos: [5, 6, 4], hemi: [0xdfe6f0, 0x80786a, 1.25], fog: [0xd8dde2, 6, 60], sky: [[0.62, 0.7, 0.8], [0.85, 0.87, 0.88], [0.93, 0.92, 0.9]], sunDir: [0.6, 0.25, 0.7] },
  'rang-dong': { sun: [0xffd2b0, 2.0], sunPos: [5, 4, 4], hemi: [0xc8b8dc, 0x6a5a62, 1.1], fog: [0xc8a0b0, 30, 190], sky: [[0.2, 0.2, 0.44], [0.66, 0.44, 0.62], [1.0, 0.66, 0.56]], sunDir: [-0.9, 0.06, -0.3] },
  'sang': { sun: [0xfff4e0, 2.6], sunPos: [5, 7, 4], hemi: [0xe0ecff, 0x80704a, 1.1], fog: [0xc8d8e8, 30, 160], sky: [[0.35, 0.58, 0.9], [0.65, 0.8, 0.95], [0.9, 0.92, 0.9]], sunDir: [0.6, 0.35, 0.7] },
  'trua': { sun: [0xfffbf0, 3.0], sunPos: [3, 9, 3], hemi: [0xe8f0ff, 0x80704a, 1.1], fog: [0xd0e0f0, 40, 220], sky: [[0.3, 0.55, 0.92], [0.6, 0.78, 0.96], [0.88, 0.92, 0.95]], sunDir: [0.3, 0.9, 0.3] },
  'hoang-hon': { sun: [0xffb184, 1.9], sunPos: [-8, 2.5, 3], hemi: [0xb4aed0, 0x4a4258, 1.1], fog: [0x9a6a62, 25, 160], sky: [[0.25, 0.12, 0.25], [0.85, 0.32, 0.22], [1.0, 0.55, 0.25]], sunDir: [-0.9, 0.08, 0.35] },
  'may-xam': { sun: [0xffe4bc, 2.1], sunPos: [5, 6, 4], hemi: [0xa4bce0, 0x5c5646, 1.05], fog: [0x8fa9c6, 40, 230], sky: [[0.2, 0.33, 0.52], [0.47, 0.6, 0.74], [0.95, 0.84, 0.68]], sunDir: [0.6, 0.22, 0.6] }, // trời giông có nắng xiên: nắng ấm, bóng lạnh, chân trời vàng nhạt (B3, Mac 02/01/2027; cũ: xám trung tính nên mọi thứ chìm)
  'trang-dem': { sun: [0xb8ccff, 1.2], sunPos: [-4, 6, -6], hemi: [0x5060a0, 0x101018, 0.6], fog: [0x0c1224, 30, 220], sky: [[0.01, 0.015, 0.05], [0.05, 0.07, 0.16], [0.16, 0.17, 0.3]], sunDir: [-0.3, 0.32, -0.9], moon: true, bigMoon: true },
};
export function anhSang(k, gio) {
  const g = GIO[gio] || GIO.chieu; const { scene } = k;
  const sun = new THREE.DirectionalLight(g.sun[0], g.sun[1]); sun.position.set(...g.sunPos); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 0.5, far: 40 });
  sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.02; scene.add(sun); scene.add(sun.target);
  scene.add(new THREE.HemisphereLight(g.hemi[0], g.hemi[1], g.hemi[2]));
  scene.fog = new THREE.Fog(g.fog[0], g.fog[1], g.fog[2]);
  troi(k, g); return { sun, g };
}
function troi(k, g) {
  const [top, mid, hor] = g.sky.map(c => new THREE.Vector3(...c));
  const m = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: top }, mid: { value: mid }, hor: { value: hor }, sd: { value: new THREE.Vector3(...g.sunDir).normalize() }, moon: { value: g.moon ? 1 : 0 } },
    vertexShader: `varying vec3 vpTho; void main(){ vpTho = position; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `varying vec3 vpTho; uniform vec3 top, mid, hor, sd; uniform float moon;
      float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h2(i), h2(i+vec2(1.,0.)), f.x), mix(h2(i+vec2(0.,1.)), h2(i+vec2(1.,1.)), f.x), f.y); }
      void main(){ vec3 vp = normalize(vpTho); /* chuẩn hoá từng điểm ảnh: quầng trăng/nắng không gãy thành ô vuông theo lưới vòm */ float h = vp.y; vec3 hor2 = moon > .5 ? hor : mix(hor, mid, .32); /* dải chân trời bớt trắng bệch: nền cận mặt máy ngang mắt không còn là tường trắng */ vec3 c = mix(hor2, mid, smoothstep(-0.02, .18, h)); c = mix(c, top, smoothstep(.15, .65, h));
        float s = max(0., dot(vp, sd)); c += (moon > .5 ? vec3(.5,.6,.9)*pow(s, 60.)*.6 : vec3(1.,.65,.35)*pow(s, 18.)*.7);
        if (moon > .5) { vec2 q = floor(vp.xz/(vp.y+1.2)*380.); float st = step(.9965, h2(q)); c += vec3(st)*smoothstep(.1,.4,h)*.9; }
        // mây tích (fbm) trên vòm: mặt trên sáng theo nắng, đáy xám xanh; gần chân trời mỏng dần (phim-my-thuat)
        vec2 q = vp.xz/(vp.y + .18)*1.6; float f = 0., a = .5; for (int i = 0; i < 5; i++) { f += a*n2(q); q = q*2.03 + vec2(1.7, 9.2); a *= .5; }
        float cl = smoothstep(.5, .78, f)*mix(.55, 1., smoothstep(.0, .2, h))*smoothstep(-.005, .03, h)*(1. - smoothstep(.55, .9, h)); /* mây xuống tận chân trời (lớp xa dày dần theo phối cảnh) — trước tắt dưới 0,2 rad */
        float sang = smoothstep(.5, .95, f + .15*dot(normalize(vec3(vp.x, 0., vp.z)), normalize(vec3(sd.x, 0., sd.z))));
        vec3 mayC = mix(mix(mid, vec3(.55,.6,.72), .5)*.9, mix(vec3(1.), hor*1.1, .35), sang); if (moon > .5) mayC = mix(vec3(.05,.06,.12), vec3(.35,.4,.55), sang);
        c = mix(c, mayC, cl*(moon>.5?.55:.85));
        if (h < 0.) c = hor*.6; gl_FragColor = vec4(c,1.); }`
  });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(300, 32, 16), m); k.scene.add(sky);
  if (g.moon) {
    const tex = canvasTex(256, 256, (c) => { const gr = c.createRadialGradient(128, 128, 40, 128, 128, 128); gr.addColorStop(0, 'rgba(255,250,235,1)'); gr.addColorStop(0.48, 'rgba(255,248,225,1)'); gr.addColorStop(0.52, 'rgba(200,215,255,0.35)'); gr.addColorStop(1, 'rgba(150,170,255,0)'); c.fillStyle = gr; c.fillRect(0, 0, 256, 256); c.fillStyle = 'rgba(200,190,170,0.35)'; for (const [x, y, r] of [[105, 110, 14], [150, 135, 10], [120, 155, 8], [140, 100, 6]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } });
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, fog: false, depthWrite: false, transparent: true }));
    const d = new THREE.Vector3(...g.sunDir).normalize(); sp.position.copy(d.multiplyScalar(250)); sp.scale.setScalar(g.bigMoon ? 110 : 26); sp.renderOrder = -1; k.scene.add(sp); k.moon = sp;
  }
}

// ---------- núi xa nhiều lớp (vòng trụ dán hình) ----------
export function nuiXa(k, o = {}) {
  let lop = o.lop || [[70, 14, '#6a6f8a', 3], [110, 24, '#8a8aa8', 5], [170, 40, '#a9a6bd', 7]];
  if (lop.length < 3 && o.them_gan !== false) { const [R0, H0, c0] = lop[0]; lop = [[R0 * 0.62, H0 * 0.75, '#' + new THREE.Color(c0).multiplyScalar(0.62).offsetHSL(0.02, 0.05, 0).getHexString(), 11], ...lop]; } // B3: luôn đủ 3 tầng núi — tầng gần sẫm, xa nhạt dần (phối cảnh khí quyển)
  const g = GIO[k.gio] || GIO.chieu; const fogC = new THREE.Color(g.fog[0]);
  lop.forEach(([R, Hh, col, seed], i) => {
    const c0 = new THREE.Color(col).lerp(fogC, Math.min(0.75, 0.1 + i * 0.22)); // tầng gần rõ khối, xa hoà sương
    const DEMN = /dem/.test(k.gio) && o.dem !== false; if (DEMN) c0.multiplyScalar(0.34 + i * 0.1); // N13: đêm núi là bóng sẫm (trước: màu ngày pha sương → dải xám nhạt che trời), tầng xa nhạt dần
    const tex = canvasTex(2048, 256, (c, w, h) => {
      const r = rnd(seed * 13); c.clearRect(0, 0, w, h); const pts = []; let y = h * 0.5;
      for (let x = 0; x <= w; x += 8) { y += (r() - 0.5) * 22; y = Math.max(h * 0.08, Math.min(h * 0.85, y)); pts.push([x, y + Math.sin(x / w * Math.PI * (6 + seed)) * h * 0.18]); }
      const y0 = pts[0][1]; for (const q of pts) { const u = Math.max(0, (q[0] / w - 0.82) / 0.18); q[1] += (y0 - q[1]) * u * u * (3 - 2 * u); } // khép đầu-cuối để không lộ đường nối dựng đứng
      const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#' + c0.clone().offsetHSL(0, 0, 0.06).getHexString()); gr.addColorStop(1, '#' + c0.clone().lerp(fogC, 0.5).getHexString());
      c.fillStyle = gr; c.beginPath(); c.moveTo(0, h); for (const [x, yy] of pts) c.lineTo(x, yy); c.lineTo(w, h); c.closePath(); c.fill();
      if (DEMN) { c.strokeStyle = `rgba(150,170,225,${0.2 - i * 0.05})`; c.lineWidth = 2; c.beginPath(); pts.forEach(([x, yy], j) => j ? c.lineTo(x, yy + 1.5) : c.moveTo(x, yy + 1.5)); c.stroke(); } // viền trăng lạnh trên sống núi
      // vệt sườn núi
      c.globalCompositeOperation = 'source-atop'; /* chỉ vẽ trong thân núi, không quệt vệt chéo lên trời */ c.strokeStyle = 'rgba(255,255,255,0.022)'; c.lineWidth = 7; for (let q = 0; q < (DEMN ? 0 : 60); q++) { const x = r() * w; c.beginPath(); c.moveTo(x, h * 0.4 + r() * h * 0.3); c.lineTo(x + (q % 2 ? 1 : -1) * (30 + r() * 60), h); c.stroke(); }
    });
    tex.wrapS = THREE.RepeatWrapping; tex.repeat.set(1, 1);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(R, R, Hh, 64, 1, true), new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.BackSide, fog: false, depthWrite: false }));
    m.position.set(o.tam?.[0] || 0, Hh / 2 - 1.5 - i * 0.5, o.tam?.[1] || 0); m.rotation.y = seed; m.renderOrder = -2 + i * 0; k.scene.add(m);
  });
}

// ---------- vật liệu dùng chung ----------
let _M;
function M() {
  if (_M) return _M;
  const dat = noiseTex('#a8835a', [['90,62,38', 0.12], ['220,190,140', 0.1], ['70,50,30', 0.2]], 2600, [14, 14], 3);
  const tuong = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#c4a57a'; g.fillRect(0, 0, w, h); const r = rnd(9); for (let i = 0; i < 1800; i++) { g.fillStyle = `rgba(${r() < 0.5 ? '120,90,55' : '235,215,170'},${0.05 + r() * 0.12})`; g.fillRect(r() * w, r() * h, 2 + r() * 8, 1 + r() * 3); } for (let i = 0; i < 14; i++) { g.strokeStyle = 'rgba(90,65,40,0.45)'; g.lineWidth = 1.5; g.beginPath(); let x = r() * w, y = r() * h; g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += r() * 30 - 15; y += r() * 30; g.lineTo(x, y); } g.stroke(); } g.fillStyle = 'rgba(80,60,40,0.25)'; g.fillRect(0, h * 0.9, w, h * 0.1); }, [2, 1]);
  const ngoi = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#4a4440'; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { const x = i * 32; const gr = g.createLinearGradient(x, 0, x + 32, 0); gr.addColorStop(0, '#2e2a28'); gr.addColorStop(0.45, '#6a625a'); gr.addColorStop(1, '#2a2624'); g.fillStyle = gr; g.fillRect(x, 0, 32, h); } for (let j = 0; j < 8; j++) { g.fillStyle = 'rgba(20,16,14,0.5)'; g.fillRect(0, j * 32, w, 3); } });
  ngoi.wrapS = ngoi.wrapT = THREE.RepeatWrapping;
  const da = canvasTex(1024, 1024, (g) => { const r = rnd(5); g.fillStyle = '#3a3534'; g.fillRect(0, 0, 1024, 1024); const n = 8, s = 128; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const off = (j % 2) * s / 2; const v = 120 + r() * 40 | 0; g.fillStyle = `rgb(${v},${v - 6},${v - 14})`; g.fillRect(i * s + off + 3, j * s + 3, s - 6, s - 6); for (let k = 0; k < 24; k++) { g.fillStyle = `rgba(${r() < .5 ? '40,35,30' : '220,210,190'},${0.05 + r() * 0.08})`; g.beginPath(); g.arc(i * s + off + r() * s, j * s + r() * s, 2 + r() * 8, 0, 7); g.fill(); } } }, [10, 10]);
  const giay = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#efe4c8'; g.fillRect(0, 0, w, h); g.strokeStyle = '#4a3222'; g.lineWidth = 7; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * w / 4, 0); g.lineTo(i * w / 4, h); g.stroke(); g.beginPath(); g.moveTo(0, i * h / 4); g.lineTo(w, i * h / 4); g.stroke(); } });
  const co = noiseTex('#6f8a3a', [['90,120,40', 0.3], ['150,160,70', 0.2], ['60,80,30', 0.3]], 3000, [20, 20], 8);
  _M = {
    dat: toon(0xffffff, dat), tuong: toon(0xffffff, tuong), go: toon(0xffffff, woodTex('#8a5e3c', 3)), goSang: toon(0xffffff, woodTex('#b08458', 5)), goToi: toon(0xffffff, woodTex('#5a3a24', 9)),
    ngoi: toon(0xffffff, ngoi, { side: THREE.DoubleSide }), ngoiDuoi: toon(0x3a2818, null, { side: THREE.DoubleSide }), da: toon(0xffffff, da), giay: toon(0xffffff, giay), co: toon(0xffffff, co),
    la: toon(0x5f7f34), laToi: toon(0x44602a), vai: toon(0x8a3a2a), do: toon(0xb02a1a), gom: toon(0x8a6a52), gomSang: toon(0xd8ccb4), nuoc: new THREE.MeshBasicMaterial({ color: 0x9ab8d8 }), rom: toon(0xc8a25a),
  };
  return _M;
}

// mái ngói cong: 2 mái dốc, đầu đao cong vểnh
function maiCong(parent, w, d, h, pos, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); if (o.rot) g.rotation.y = o.rot; parent.add(g);
  const nx = 24, ny = 8, lift = o.lift ?? 0.35, over = o.over ?? 0.5;
  for (const side of [1, -1]) {
    const geo = new THREE.PlaneGeometry(1, 1, nx, ny); const P = geo.attributes.position; const uv = geo.attributes.uv;
    for (let i = 0; i < P.count; i++) {
      const u = uv.getX(i), v = 1 - uv.getY(i); // v: 0 = nóc, 1 = mép mái
      const x = (u - 0.5) * (w + 2 * over); const z = side * v * (d / 2 + over);
      const e = Math.pow(Math.abs(u - 0.5) * 2, 4);
      const y = h * (1 - Math.pow(v, 0.8)) - 0.12 * h * Math.sin(Math.PI * v) + lift * e * v * v + 0.06 * v;
      P.setXYZ(i, x, y, z); uv.setXY(i, u * (w + 2 * over) / 0.9, v * (d / 2 + over) / 0.6);
    }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, M().ngoi); m.castShadow = m.receiveShadow = true; g.add(m);
    const un = new THREE.Mesh(geo, M().ngoiDuoi); un.position.y = -0.07; g.add(un);
    // viền mép mái
    const pts = []; for (let i = 0; i <= nx; i++) { const u = i / nx, e = Math.pow(Math.abs(u - 0.5) * 2, 4); pts.push(V((u - 0.5) * (w + 2 * over), lift * e + 0.06 - 0.02, side * (d / 2 + over))); }
    const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.06, 6), toon(0x2a2220)); tube.castShadow = true; g.add(tube);
  }
  // bờ nóc vểnh hai đầu
  const rp = []; for (let i = 0; i <= 20; i++) { const u = i / 20; const e = Math.pow(Math.abs(u - 0.5) * 2, 5); rp.push(V((u - 0.5) * (w + 2 * over) * 1.02, h + 0.06 + 0.5 * lift * e, 0)); }
  const ridge = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rp), 40, 0.11, 8), toon(0x3a3230)); ridge.castShadow = true; g.add(ridge); addOutline(ridge, 0.02);
  return g;
}
// nhà tường đất + cột gỗ + mái ngói cong
function nha(parent, o) {
  const m = M(); const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const w = o.w || 7, d = o.d || 4, h = o.h || 2.7;
  box(g, w, 0.25, d + 0.6, m.da, [0, 0.12, 0.15], { outline: 0.01 }); // nền
  box(g, w, h, d, m.tuong, [0, h / 2 + 0.25, 0]);
  for (const x of [-w / 2, -w / 6, w / 6, w / 2]) box(g, 0.2, h, 0.2, m.goToi, [x, h / 2 + 0.25, d / 2 + 0.02], { outline: 0.01 });
  box(g, w + 0.2, 0.18, 0.22, m.goToi, [0, h + 0.2, d / 2 + 0.02], { outline: 0.01 });
  // cửa + cửa sổ giấy
  // nhà hẹp: cửa sổ chồng lên cửa cùng mặt phẳng → ô giấy nhấp nháy; dịch cửa sang bên kia
  if (o.cua == null && o.cuaSo) { const x = o.cuaSo.find(x => Math.abs(x) < 1.15); if (x != null) o = { ...o, cua: x - 1.25 * Math.sign(x || 1) }; }
  box(g, 1.1, 2.0, 0.08, m.goToi, [o.cua ?? 0, 1.25, d / 2 + 0.03]);
  if (o.mo) box(g, 0.5, 1.9, 0.05, m.go, [(o.cua ?? 0) - 0.3, 1.25, d / 2 + 0.3], { rot: [0, -1.2, 0] });
  for (const x of o.cuaSo || [-w / 3, w / 3]) { box(g, 1.1, 0.8, 0.06, m.giay, [x, 1.6, d / 2 + 0.04], { outline: 0.015 }); if (o.sangDen) { const l = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.7), new THREE.MeshBasicMaterial({ color: 0xffc070, transparent: true, opacity: 0.55 })); l.position.set(x, 1.6, d / 2 + 0.08); g.add(l); } }
  maiCong(g, w, d, o.mai || 1.4, [0, h + 0.25, 0], { lift: o.lift ?? 0.35, over: 0.6 });
  // ống khói bếp
  if (o.khoi) { box(g, 0.4, 1.0, 0.4, m.tuong, [w / 2 - 0.8, h + 1.2, -0.6]); g.userData.khoi = g.localToWorld(V(w / 2 - 0.8, h + 1.8, -0.6)); }
  return g;
}
function hangRao(parent, a, b, o = {}) {
  const m = M(); const A = V3([a[0], 0, a[1]]), Bv = V3([b[0], 0, b[1]]); const L = A.distanceTo(Bv); const n = Math.max(2, Math.round(L / 0.7));
  const dir = Bv.clone().sub(A).normalize(); const rot = Math.atan2(dir.x, dir.z);
  for (let i = 0; i <= n; i++) { const p = A.clone().lerp(Bv, i / n); box(parent, 0.09, (o.h || 1.0) + (i % 3) * 0.05, 0.09, m.goToi, [p.x, ((o.h || 1.0) + (i % 3) * 0.05) / 2, p.z], { outline: 0.008 }); }
  for (const y of [0.35, 0.8].map(y => y * (o.h || 1))) { const c = A.clone().lerp(Bv, 0.5); box(parent, 0.05, 0.07, L, m.go, [c.x, y, c.z], { rot: [0, rot, 0], outline: 0.006 }); }
}
function chongGo(parent, pos, n = 9, rot = 0) {
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g);
  let k = 0; for (let row = 0; row < 3; row++) for (let i = 0; i < 4 - row; i++) { if (k++ >= n) break; const r = 0.09 + hash(k, 2) * 0.03; mesh(new THREE.CylinderGeometry(r, r, 1.4 + hash(k, 3) * 0.4, 10), m.goSang, g, [(i - (3 - row) / 2) * 0.2, r + row * 0.17, 0], { rot: [Math.PI / 2, 0, 0], outline: 0.008 }); }
  return g;
}
function tuongGo(parent, pos, rot = 0) { // tượng gỗ khắc dở: nửa trên thành hình người, nửa dưới còn khối gỗ
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g);
  box(g, 0.34, 0.45, 0.3, m.goSang, [0, 0.22, 0], { outline: 0.008 });
  mesh(new THREE.CylinderGeometry(0.1, 0.14, 0.36, 10), m.goSang, g, [0, 0.62, 0], { outline: 0.008 });
  mesh(new THREE.SphereGeometry(0.085, 12, 10), m.goSang, g, [0, 0.88, 0], { outline: 0.008 });
  mesh(new THREE.CylinderGeometry(0.03, 0.04, 0.26, 6), m.goSang, g, [0.13, 0.62, 0.02], { rot: [0, 0, 0.25] });
  mesh(new THREE.ConeGeometry(0.12, 0.1, 10), m.goSang, g, [0, 0.98, 0]);
  for (let i = 0; i < 18; i++) mesh(new THREE.BoxGeometry(0.05, 0.005, 0.02), m.goSang, parent, [pos[0] + (hash(i, 5) - 0.5) * 0.9, 0.005, pos[2] + (hash(i, 6) - 0.5) * 0.9], { rot: [0, hash(i, 7) * 6, 0], cast: false });
  return g;
}
export function banGhe(parent, pos, rot = 0, o = {}) {
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g);
  const W = o.w || 1.2, D = o.d || 0.7, Hh = o.h || 0.72;
  box(g, W, 0.06, D, m.go, [0, Hh, 0]);
  for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) box(g, 0.06, Hh - 0.03, 0.06, m.goToi, [x * (W / 2 - 0.06), (Hh - 0.03) / 2, z * (D / 2 - 0.06)]);
  return g;
}
export function ghe(parent, pos, cao = 0.42, rot = 0) {
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g);
  box(g, 0.38, 0.05, 0.3, m.go, [0, cao - 0.025, 0]);
  for (const [a, b] of [[-0.15, -0.11], [0.15, -0.11], [-0.15, 0.11], [0.15, 0.11]]) box(g, 0.045, cao - 0.05, 0.045, m.goToi, [a, (cao - 0.05) / 2, b]);
  return g;
}
export function denDau(k, parent, pos) { // đèn dầu: đế + bấc + lửa + đèn điểm
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); parent.add(g);
  mesh(new THREE.CylinderGeometry(0.05, 0.07, 0.05, 14), m.gom, g, [0, 0.025, 0], { outline: 0.004 });
  mesh(new THREE.CylinderGeometry(0.015, 0.02, 0.1, 8), m.gom, g, [0, 0.1, 0]);
  const pl = new THREE.PointLight(0xffa050, 2.2, 6, 1.6); pl.position.set(0, 0.22, 0); g.add(pl);
  const fl = g.localToWorld(V(0, 0.19, 0));
  k.capNhat.push(t => { pl.intensity = 2.0 + 0.3 * Math.sin(t * 17) + 0.2 * Math.sin(t * 31); const f = fl.clone(); f.y += 0.005 * Math.sin(t * 20); k.FX.emit(f, 0.06, [1, 0.7, 0.3], 0.9); k.FX.emit(f, 0.4, [1, 0.55, 0.2], 0.25); });
  return g;
}
export function khoi(k, pos, o = {}) { // cột khói bếp/ khói tẩu
  const P = V3(pos); const n = o.n || 40, cao = o.cao || 3, mau = Array.isArray(o.mau) ? o.mau : ({ trang: [0.92, 0.94, 0.97], den: [0.12, 0.12, 0.13], xam: [0.55, 0.56, 0.6], tim: [0.55, 0.45, 0.75], luc: [0.5, 0.8, 0.6], lam: [0.6, 0.75, 0.95], do: [0.75, 0.3, 0.22], vang: [0.9, 0.78, 0.5] }[o.mau] || [0.85, 0.82, 0.8]), co = o.co || 0.35, toc = o.toc || 0.35;
  k.capNhat.push(t => {
    const tu = o.tu || 0, d = t - tu; if (d < 0) return; // o.tu: lúc bắt đầu bốc khói; o.den: lúc thôi toả (khói cũ tan dần)
    for (let i = 0; i < n; i++) {
      const ph = ((t * toc + i / n) % 1), sinh = t - ph / toc; if ((tu > 0 && sinh < tu) || (o.den != null && sinh > o.den)) continue; const y = ph * cao; const dx = Math.sin(ph * 5 + i) * 0.15 * (1 + ph * 2) + (o.gio || 0.6) * ph * ph * cao * 0.5;
      k.DUST.emit(P.clone().add(V(dx, y, Math.cos(ph * 4 + i) * 0.1 * ph)), co * (0.4 + ph * 1.6), mau, (o.a || 0.35) * Math.sin(Math.PI * ph) * (1 - ph * 0.5));
    }
  });
}
// cây tán (phim-my-thuat): thân cong + 3 cành, tán gồm nhiều cụm lá gồ ghề (nhiễu), màu loang tối dưới/ sáng trên theo đỉnh, viền lá răng cưa → bóng dáng tự nhiên, không còn khối tròn
const _laCay = toon(0xffffff, null, { vertexColors: true });
// V3 (phim-my-thuat 03/01/2027): chùm lá thật phủ mép tán — tấm lá cắt hình (canvas, alphaTest) mọc ra từ bề mặt khối tán theo pháp tuyến → viền tán lởm chởm lá, hết dáng "súp lơ" trơn
let _laTam = null; const laTam = () => _laTam ||= (() => { const t = canvasTex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 9; i++) { const x = 40 + r() * 176, y = 40 + r() * 176, L = 34 + r() * 26, a = r() * 6.283; g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = `rgb(${210 + r() * 45 | 0},${210 + r() * 45 | 0},${200 + r() * 40 | 0})`; g.beginPath(); g.moveTo(0, -L); g.quadraticCurveTo(L * 0.5, -L * 0.2, 0, L * 0.55); g.quadraticCurveTo(-L * 0.5, -L * 0.2, 0, -L); g.fill(); g.strokeStyle = 'rgba(120,120,110,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, -L * 0.9); g.lineTo(0, L * 0.5); g.stroke(); g.restore(); } });
  const m = toon(0xffffff, t, { side: THREE.DoubleSide, alphaTest: 0.5, transparent: false }); return m; })();
function phuLa(g, khoi, s, seed) { // khoi: [{geo, pos}] → một InstancedMesh tấm lá bám quanh bề mặt
  const L = []; for (const { geo, pos } of khoi) { const P = geo.attributes.position, N = geo.attributes.normal, C = geo.attributes.color, n = Math.min(P.count, 70); for (let j = 0; j < n; j++) { const i = Math.floor(hash(j, seed + L.length) * P.count); L.push([P.getX(i) + pos[0], P.getY(i) + pos[1], P.getZ(i) + pos[2], N.getX(i), N.getY(i), N.getZ(i), C.getX(i), C.getY(i), C.getZ(i)]); } }
  const quad = new THREE.PlaneGeometry(1, 1); const im = new THREE.InstancedMesh(quad, laTam(), L.length); const o = new THREE.Object3D(), c = new THREE.Color(), n = new THREE.Vector3();
  L.forEach((q, i) => { n.set(q[3], q[4], q[5]).normalize(); o.position.set(q[0], q[1], q[2]).addScaledVector(n, 0.12 * s); o.lookAt(o.position.clone().add(n)); o.rotateZ(hash(i, seed + 3) * 6.283); o.rotateX((hash(i, seed + 4) - 0.5) * 1.2); o.scale.setScalar((0.55 + hash(i, seed + 5) * 0.45) * s); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, c.setRGB(q[6], q[7], q[8]).multiplyScalar(0.85 + hash(i, seed + 6) * 0.3)); });
  im.castShadow = true; im.receiveShadow = false; g.add(im); return im; // lá không nhận bóng của chính tán (tán thành khối đen khi nhìn từ dưới)
}
function cumLa(r, seed, c0, c1) {
  // lưới icosa của three không chia sẻ đỉnh: nhiễu theo chỉ số đỉnh làm từng tam giác lệch riêng → tán vỡ thành mảnh vụn. Gộp đỉnh trước + nhiễu theo vị trí → khối lá liền, mượt
  let g = new THREE.IcosahedronGeometry(r, 2); g.deleteAttribute('normal'); g.deleteAttribute('uv'); g = mergeVertices(g, 1e-4); const P = g.attributes.position; const col = []; const A = new THREE.Color(c0), B = new THREE.Color(c1);
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); const n = 0.78 + 0.22 * Math.sin(x * 7.3 / r + seed) * Math.sin(z * 6.1 / r + seed * 2) + 0.12 * Math.sin(y * 11 / r + x * 5 / r + seed * 3) + 0.1 * (hash(Math.round(x * 9 / r) + Math.round(y * 9 / r) * 31 + Math.round(z * 9 / r) * 977, seed) - 0.5);
    P.setXYZ(i, x * n, y * n * 0.8, z * n); const h = THREE.MathUtils.clamp((y / r + 1) / 2, 0, 1); const c = A.clone().lerp(B, h * h * (0.85 + 0.3 * hash(i, seed + 5))); col.push(c.r, c.g, c.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
}
let _phuLaBat = true; export const batPhuLa = v => { _phuLaBat = v !== false; }; // shot "phu_la": false → tán khối như cũ (nhẹ máy)
function cay(parent, pos, s = 1, seed = 1) {
  const m = M(); const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = hash(seed, 9) * 6.28; parent.add(g);
  const nghieng = (hash(seed, 11) - 0.5) * 0.18;
  const than = mesh(new THREE.CylinderGeometry(0.1 * s, 0.22 * s, 2.3 * s, 9, 4), m.goToi, g, [0, 1.15 * s, 0], { outline: 0.012, rot: [0, 0, nghieng] });
  { const P = than.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i) / s; P.setX(i, P.getX(i) + Math.sin(y * 1.6 + seed) * 0.06 * s); if (y < -0.9) { const k = 1 + (-0.9 - y) * 1.8; P.setX(i, P.getX(i) * k); P.setZ(i, P.getZ(i) * k); } } than.geometry.computeVertexNormals(); }
  for (let b = 0; b < 3; b++) { const a = b * 2.1 + hash(seed, b) ; const L = (0.7 + hash(seed, b + 3) * 0.5) * s; const c = mesh(new THREE.CylinderGeometry(0.03 * s, 0.07 * s, L, 6), m.goToi, g, [Math.cos(a) * L * 0.35, (1.9 + b * 0.25) * s, Math.sin(a) * L * 0.35], { outline: 0.008 }); c.rotation.set(Math.sin(a) * 0.9, 0, -Math.cos(a) * 0.9); }
  const bo = ((Math.round(seed) % 3) + 3) % 3; // seed âm/lẻ từng làm tán trắng bệch
  const c0 = [0x2c4a1e, 0x34502a, 0x3a4a1c][bo], c1 = [0x7fa04a, 0x8aa85a, 0x9aa848][bo];
  const N = 7 + bo;
  for (let i = 0; i < N; i++) { const a = i / N * 6.28 + hash(i, seed) * 0.8, rr = i === 0 ? 0 : (0.45 + hash(i, seed + 1) * 0.55) * s; const r = (i === 0 ? 1.05 : 0.55 + hash(i, seed + 4) * 0.45) * s;
    const y = (i === 0 ? 3.0 : 2.3 + hash(i, seed + 2) * 1.3) * s; const ps = [Math.cos(a) * rr + nghieng * -1.2 * s, y, Math.sin(a) * rr]; const geo = cumLa(r, seed * 7 + i, c0, c1); mesh(geo, _laCay, g, ps, { outline: 0.018 }); (g.userData.khoiLa ||= []).push({ geo, pos: ps }); }
  if (_phuLaBat) phuLa(g, g.userData.khoiLa, s, seed); // V3: chùm lá mép tán
  return g;
}
const NUI_XA_DINH = [[0, 100, 17, 62, -14], [22, 118, 20, 70, -18], [48, 95, 14, 50, -14], [72, 112, 20, 66, -18], [95, 98, 15, 52, -14], [120, 116, 19, 64, -16], [-24, 110, 16, 58, -14]]; // góc (độ), xa, bán kính, cao, đáy
export function manSuong(k, s, mau, y) { // màn sương tròn bán kính 140 m, mờ dần ở ngang tầm mắt → che dải chân trời phẳng khi đứng trên cao (y ≈ độ cao máy − 20)
  const hx = '#' + new THREE.Color(...mau).multiplyScalar(k.gio === 'dem' ? 1 : 0.93).getHexString(); const tx = canvasTex(8, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, hx + '00'); g.addColorStop(0.16, hx + '00'); g.addColorStop(0.2, hx + '48'); g.addColorStop(0.3, hx + 'd8'); g.addColorStop(0.5, hx); g.addColorStop(1, hx); /* dải mờ hẹp quanh chân trời: ngang tầm mắt còn ~28% (trước ~55% → tường trắng sau lưng cận mặt trên cao), trên chân trời ~1° trong hẳn */ c.clearRect(0, 0, w, h); c.fillStyle = g; c.fillRect(0, 0, w, h); });
  const sm = mesh(new THREE.CylinderGeometry(140, 140, 64, 48, 1, true), new THREE.MeshBasicMaterial({ map: tx, transparent: true, side: THREE.BackSide, fog: false, depthWrite: false }), s, [0, y, 0], { cast: false }); sm.renderOrder = -1;
}
// cây tùng (phim-my-thuat): 5–6 tầng tán rủ, mép răng cưa lởm chởm, tầng dưới rộng sẫm → ngọn nhọn sáng; thân lộ dưới tán
function tangTung(r, h, seed, c0, c1) { // V3 (phim-my-thuat): 40 cạnh × 5 tầng; mép xẻ 9–12 chùm kim rủ nhọn, gân kim dọc tầng (khe sẫm, gờ sáng), lốm đốm — cận không còn là tấm nhựa
  const n = 40; const g = new THREE.ConeGeometry(r, h, n, 5, true); const P = g.attributes.position; const col = []; const A = new THREE.Color(c0), B = new THREE.Color(c1); const L = 9 + (seed % 4);
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); const a = Math.atan2(z, x), u = Math.max(0, y / h + 0.5) /* âm li ti → pow ra NaN = mép đen */; const f = ((a / 6.2832 * L + seed * 0.37) % 1 + 1) % 1, nhon = Math.pow(1 - Math.abs(f - 0.5) * 2, 2.2);
    const mep = Math.max(0, 1 - u / 0.38), gan = Math.sin(a * 31 + u * 9 + seed); let k = (1 + 0.26 * nhon * mep) * (1 + 0.045 * gan * (1 - u * 0.6));
    P.setXYZ(i, x * k, y - 0.16 * h * nhon * mep - 0.05 * h * mep, z * k);
    const c = A.clone().lerp(B, Math.pow(u, 0.9) * 0.85 + 0.15 * nhon * mep); c.multiplyScalar((0.84 + 0.14 * gan) * (0.86 + 0.28 * hash(Math.round(a * 11) * 37 + Math.round(u * 9), seed))); col.push(c.r, c.g, c.b); }
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g;
}
const _laTung = toon(0xffffff, null, { vertexColors: true, side: THREE.DoubleSide });
export function tungDep(parent, x, z, sc, seed = 1) { seed = Math.abs(seed | 0) + 1;
  const m = M(); const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(sc); g.rotation.y = hash(seed, 3) * 6.28; parent.add(g);
  mesh(new THREE.CylinderGeometry(0.08, 0.2, 3.2, 7), m.goToi, g, [0, 1.6, 0], { outline: 0.01 });
  const N = 5 + (seed % 2); const c0 = [0x1e3324, 0x243a26][seed % 2], c1 = [0x4a6e42, 0x567a48][seed % 2];
  for (let q = 0; q < N; q++) { const u = q / (N - 1); const r = 1.35 * (1 - u * 0.8), h = 1.25 - u * 0.35; mesh(tangTung(r, h, seed * 5 + q, c0, c1), _laTung, g, [0, 1.3 + q * 0.62, 0], { outline: 0.015 }); }
  return g;
}
function biaRung(s, g0, g1, n, r, seed = 1, tam = [0, 0]) { // vòng cung cây tùng + cây tán tròn ở rìa bãi (góc độ: 0 = +x, 90 = +z) → không lộ chân trời trống
  const m = M(); for (let i = 0; i < n; i++) { const a = deg(g0 + (g1 - g0) * (i + hash(i, seed) * 0.8) / n), d = r + hash(i, seed + 1) * r * 0.45, x = tam[0] + Math.cos(a) * d, z = tam[1] + Math.sin(a) * d; const c = 1.1 + hash(i, seed + 2) * 0.8;
    if (i % 3) tungDep(s, x, z, c * 0.95, i + seed); else cay(s, [x, 0, z], c, i + seed); }
}
function ruongBacThang(parent, tam, o = {}) { // bậc thang vòng cung trên sườn đồi
  const m = M(); const g = new THREE.Group(); g.position.set(...tam); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const n = o.n || 7; const mauTren = o.chin ? [0xc8b050, 0xb8a848] : [0x7ea044, 0x94b050];
  for (let i = 0; i < n; i++) {
    const r0 = (o.r || 6) + i * 1.6, hgt = 0.45;
    const sh = new THREE.Shape(); sh.absarc(0, 0, r0 + 1.6, 0, Math.PI, false); sh.absarc(0, 0, r0, Math.PI, 0, true);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: hgt, bevelEnabled: false, curveSegments: 32 }); geo.rotateX(-Math.PI / 2);
    const top = i % 3 === 1 ? new THREE.MeshBasicMaterial({ color: 0xbcd0e0 }) : toon(mauTren[i % 2]);
    const me = new THREE.Mesh(geo, [top, toon(0x7a5a3a)]); me.position.y = (n - i) * hgt; me.receiveShadow = true; g.add(me);
  }
  return g;
}
// Quần chúng: KHÔNG vẽ hình nộm nữa — chỉ ghi chỗ đứng; shot.html chọn vài chỗ trong khung hình rồi nạp mẫu VRM quần chúng (nhuộm màu khác nhau)
export const CHO_NGUOI = [];
function nguoiDon(parent, pos, c, s = 1, rot = 0, o = {}) { CHO_NGUOI.push({ vi: [pos[0], pos[1] || 0, pos[2]], mau: c, co: s, huong: rot, ...o }); return null; }
let _denK = 0;
let _giayDen = null;
function denLong(k, parent, pos, s = 1, glow = 1) {
  const id = _denK++;
  _giayDen = _giayDen || canvasTex(64, 64, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#5a2a18'); gr.addColorStop(0.18, '#ffffff'); gr.addColorStop(0.82, '#ffffff'); gr.addColorStop(1, '#5a2a18'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(90,40,20,0.55)'; for (let x = 0; x < w; x += 8) g.fillRect(x, 0, 2, h); }); // giấy đèn: gân tre dọc, hai đầu sẫm
  const l = mesh(new THREE.SphereGeometry(0.2 * s, 14, 10), new THREE.MeshBasicMaterial({ color: 0xff4a28, map: _giayDen }), parent, pos, { scale: [1, 1.25, 1], cast: false });
  box(parent, 0.18 * s, 0.05 * s, 0.18 * s, toon(0x2a1a10), [pos[0], pos[1] + 0.26 * s, pos[2]], { outline: false, cast: false });
  const w = l.getWorldPosition(V()); k.capNhat.push(t => { let on = 1; if (k.tatDen) { const [a, b] = k.tatDen; const tt = a + (b - a) * hash(id, 77); on = 1 - clamp((t - tt) / 0.25); } l.material.color.setRGB(0.15 + 1.65 * on, 0.05 + 0.4 * on, 0.03 + 0.07 * on); /* HDR → bloom toả quầng */ if (on <= 0) return; k.FX.emit(w, 1.1 * s * glow, [1, 0.32, 0.12], (0.3 + 0.04 * Math.sin(t * 7 + pos[0])) * on); k.FX.emit(w, 0.35 * s, [1, 0.8, 0.5], 0.45 * glow * on); });
  return l;
}
function dayDenLong(k, parent, a, b, n = 8, sag = 0.6) {
  const A = V3(a), Bv = V3(b); const pts = [];
  for (let i = 0; i <= 20; i++) { const u = i / 20; const p = A.clone().lerp(Bv, u); p.y -= sag * 4 * u * (1 - u); pts.push(p); }
  mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 30, 0.012, 4), toon(0x1a1210), parent, null, { cast: false });
  for (let i = 1; i < n; i++) { const u = i / n; const p = A.clone().lerp(Bv, u); p.y -= sag * 4 * u * (1 - u) + 0.3; denLong(k, parent, [p.x, p.y, p.z], 0.8); }
}
export function xeNgua(k, parent, o = {}) { // xe ngựa: thùng + mui + bánh + ngựa đơn giản; o.duong(t) -> {pos, huong}
  const m = M(); const g = new THREE.Group(); parent.add(g);
  const sang = o.sang; const thung = sang ? toon(0x6a2a1a) : m.go;
  box(g, 1.2, 0.5, 2.0, thung, [0, 0.85, 0]); box(g, 1.3, 0.06, 2.1, m.goToi, [0, 0.6, 0]);
  const mui = mesh(new THREE.CylinderGeometry(0.68, 0.68, 1.9, 16, 1, true, -Math.PI / 2, Math.PI), sang ? toon(0x8a1a12, null, { side: THREE.DoubleSide }) : toon(0x6a5a40, null, { side: THREE.DoubleSide }), g, [0, 1.1, 0], { rot: [Math.PI / 2, 0, 0] });
  if (sang) box(g, 1.24, 0.06, 2.04, toon(0xd8b040), [0, 1.12, 0], { outline: false });
  const banh = []; for (const [x, z] of [[-0.72, 0.5], [0.72, 0.5], [-0.72, -0.55], [0.72, -0.55]]) {
    const w = new THREE.Group(); w.position.set(x, 0.42, z); g.add(w); banh.push(w);
    mesh(new THREE.TorusGeometry(0.38, 0.04, 6, 20), m.goToi, w, [0, 0, 0], { rot: [0, Math.PI / 2, 0] });
    for (let i = 0; i < 6; i++) mesh(new THREE.BoxGeometry(0.03, 0.74, 0.03), m.goToi, w, [0, 0, 0], { rot: [i * Math.PI / 6, 0, 0] });
  }
  box(g, 0.08, 0.08, 1.6, m.goToi, [-0.35, 0.75, 1.75]); box(g, 0.08, 0.08, 1.6, m.goToi, [0.35, 0.75, 1.75]);
  // ngựa
  const ng = new THREE.Group(); ng.position.set(0, 0, 2.6); g.add(ng); const mauNgua = toon(o.mauNgua || 0x6a4a32), bom = toon(0x2a1c14);
  mesh(new THREE.CapsuleGeometry(0.28, 0.9, 6, 12), mauNgua, ng, [0, 1.2, 0], { rot: [Math.PI / 2, 0, 0], outline: 0.012 });
  const co = new THREE.Group(); co.position.set(0, 1.35, 0.5); ng.add(co);
  mesh(new THREE.CapsuleGeometry(0.15, 0.5, 6, 10), mauNgua, co, [0, 0.3, 0.12], { rot: [0.6, 0, 0], outline: 0.012 });
  mesh(new THREE.CapsuleGeometry(0.11, 0.35, 6, 10), mauNgua, co, [0, 0.55, 0.38], { rot: [1.9, 0, 0], outline: 0.012 });
  box(co, 0.06, 0.45, 0.2, bom, [0, 0.42, -0.02], { rot: [0.5, 0, 0], outline: false });
  for (const sx of [-1, 1]) mesh(new THREE.ConeGeometry(0.04, 0.12, 6), mauNgua, co, [sx * 0.07, 0.78, 0.22]);
  const chan = []; for (const [x, z] of [[-0.15, 0.42], [0.15, 0.42], [-0.15, -0.42], [0.15, -0.42]]) { const c = new THREE.Group(); c.position.set(x, 1.0, z); ng.add(c); chan.push(c); mesh(new THREE.CylinderGeometry(0.06, 0.045, 0.95, 8), mauNgua, c, [0, -0.48, 0], { outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.06, 0.07, 0.08, 8), bom, c, [0, -0.95, 0]); }
  mesh(new THREE.ConeGeometry(0.08, 0.6, 6), bom, ng, [0, 1.15, -0.75], { rot: [-2.5, 0, 0] });
  g.userData.ng = ng; // ngựa khối (ẩn khi đã nạp ngựa có xương — thucanh.nguaXe)
  let last = null;
  k.capNhat.push(t => {
    const st = o.duong ? o.duong(t) : { pos: V3(o.vi || [0, 0, 0]), huong: deg(o.huong || 0) };
    g.position.copy(st.pos); g.rotation.y = st.huong;
    const sp = last ? st.pos.distanceTo(last) * (k.fps || 24) : 0; last = st.pos.clone(); g.userData.chay = sp > 0.1; g.userData.sp = sp;
    const ph = t * (sp > 0.05 ? 2.2 + sp * 0.6 : 0);
    banh.forEach(w => w.rotation.x = -t * sp / 0.38);
    chan.forEach((c, i) => c.rotation.x = sp > 0.05 ? 0.45 * Math.sin(ph * 2 * Math.PI + (i % 2 ? Math.PI : 0) + (i > 1 ? 0.6 : 0)) : 0);
    co.rotation.x = 0.06 * Math.sin(t * (sp > 0.05 ? 9 : 1.5)) + (o.hi && t > o.hi[0] && t < o.hi[1] ? -0.5 * Math.sin(Math.PI * (t - o.hi[0]) / (o.hi[1] - o.hi[0])) : 0);
    ng.position.y = sp > 0.05 ? 0.04 * Math.abs(Math.sin(ph * 2 * Math.PI)) : 0;
    if (sp > 0.3) for (let i = 0; i < 6; i++) k.DUST.emit(st.pos.clone().add(V((hash(i, t * 24 | 0) - 0.5) * 1.5, 0.1 + hash(i, 3) * 0.3, -1.3 - hash(i, 4))), 0.4, [0.6, 0.52, 0.42], 0.15);
  });
  g.userData.cao = 0.85; return g;
}

// ---------- các bối cảnh ----------

// ---------- đồ vật đời sống cho bối cảnh bớt trống ----------
function chum(parent, pos, s = 1, c = 0x6a4a34) { const g = new THREE.Group(); g.position.set(...pos); g.scale.setScalar(s); parent.add(g);
  mesh(new THREE.SphereGeometry(0.32, 14, 10), toon(c), g, [0, 0.36, 0], { scale: [1, 1.15, 1], outline: 0.01 }); mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.12, 14), toon(c), g, [0, 0.74, 0], { outline: 0.008 });
  mesh(new THREE.CylinderGeometry(0.21, 0.21, 0.03, 14), toon(0x5a3a24), g, [0, 0.81, 0], { outline: false }); return g; }
function coPhuon(k, parent, pos, c = 0xb02a1a, cao = 4, rot = 0) { const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g);
  mesh(new THREE.CylinderGeometry(0.04, 0.05, cao, 6), toon(0x4a3020), g, [0, cao / 2, 0], { outline: 0.006 }); mesh(new THREE.BoxGeometry(0.12, 0.2, 0.12), toon(0x2a1a10), g, [0, 0.1, 0], { outline: false });
  const geo = new THREE.PlaneGeometry(0.7, 1.6, 8, 1); const P = geo.attributes.position; const x0 = P.array.slice(); const co = new THREE.Mesh(geo, toon(c, null, { side: THREE.DoubleSide })); co.position.set(0.37, cao - 0.9, 0); g.add(co);
  const ph = hash(pos[0] * 7 | 0, pos[2] * 3 | 0) * 6; k.capNhat.push(t => { for (let i = 0; i < P.count; i++) { const x = x0[i * 3] + 0.35; P.setZ(i, Math.sin(t * 3.2 + x * 4 + ph) * 0.12 * x); } P.needsUpdate = true; }); return g; }
function gio(parent, pos, s = 1) { const g = new THREE.Group(); g.position.set(...pos); g.scale.setScalar(s); parent.add(g); mesh(new THREE.CylinderGeometry(0.26, 0.18, 0.3, 12, 1, true), toon(0xb89058, null, { side: THREE.DoubleSide }), g, [0, 0.15, 0], { outline: 0.006 }); return g; }
function dongCui(parent, pos, rot = 0) { const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g); const m = M();
  for (let i = 0; i < 12; i++) { const r = i < 5 ? 0 : i < 9 ? 1 : 2; mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.9, 7), m.goSang, g, [(i - [0, 5, 9][r] - [2, 1.5, 1][r]) * 0.15, 0.08 + r * 0.13, 0], { rot: [0, 0, Math.PI / 2], outline: 0.004 }); } return g; }
function chauCay(parent, pos, s = 1) { const g = new THREE.Group(); g.position.set(...pos); g.scale.setScalar(s); parent.add(g); const m = M();
  mesh(new THREE.CylinderGeometry(0.28, 0.2, 0.36, 12), toon(0x7a5a44), g, [0, 0.18, 0], { outline: 0.008 }); for (let i = 0; i < 4; i++) mesh(new THREE.IcosahedronGeometry(0.22 + hash(i, pos[0] | 0) * 0.1, 1), i % 2 ? m.la : m.laToi, g, [(hash(i, 3) - 0.5) * 0.3, 0.55 + i * 0.1, (hash(i, 4) - 0.5) * 0.3], { outline: 0.01 }); return g; }
function denCot(k, parent, pos, cao = 2.2) { box(parent, 0.1, cao, 0.1, M().goToi, [pos[0], cao / 2, pos[2]]); box(parent, 0.5, 0.06, 0.06, M().goToi, [pos[0] + 0.2, cao - 0.05, pos[2]]); denLong(k, parent, [pos[0] + 0.4, cao - 0.35, pos[2]], 0.9, 1.2);
  const pl = new THREE.PointLight(0xff9a5a, /dem|chang-vang/.test(k.gio) ? 3.2 : 1.6, 9, 1.5); pl.position.set(pos[0] + 0.4, cao - 0.4, pos[2]); pl.userData.khongTinh = 1; parent.add(pl); }
// mặt đất bớt phẳng: mảng màu loang + bụi cỏ/ sỏi quanh chỗ diễn (bán kính r)
function matDat(k, parent, loai = 'co', r = 14, seed = 1) { const m = M(); const c = loai === 'co' ? [0x5f7a30, 0x7a8e3c, 0x4f6a2a] : loai === 'dat' ? [0x9a7650, 0x8a6a48, 0xb08a60] : [0x6a6660, 0x7a756e, 0x58544e];
  for (let i = 0; i < 14; i++) { const a = hash(i, seed) * 6.283, d = Math.sqrt(hash(i, seed + 1)) * r; const me = mesh(new THREE.CircleGeometry(1 + hash(i, seed + 2) * 2.5, 10), toon(c[i % 3], null, { transparent: true, opacity: 0.45, depthWrite: false }), parent, [Math.cos(a) * d, 0.006 + i * 0.0004, Math.sin(a) * d], { rot: [-Math.PI / 2, 0, 0], scale: [1, 0.6 + hash(i, 9), 1], cast: false, outline: false }); me.receiveShadow = true; }
  if (loai === 'co') for (let i = 0; i < 90; i++) { const a = hash(i, seed + 5) * 6.283, d = 2 + Math.sqrt(hash(i, seed + 6)) * r; const g = new THREE.Group(); g.position.set(Math.cos(a) * d, 0, Math.sin(a) * d); parent.add(g); for (let q = 0; q < 3; q++) mesh(new THREE.ConeGeometry(0.03, 0.25 + hash(i, q) * 0.2, 3), q % 2 ? m.la : m.laToi, g, [(q - 1) * 0.05, 0.12, 0], { rot: [0, 0, (q - 1) * 0.35], cast: false, outline: false }); }
  else for (let i = 0; i < 40; i++) { const a = hash(i, seed + 5) * 6.283, d = 2 + Math.sqrt(hash(i, seed + 6)) * r; mesh(new THREE.DodecahedronGeometry(0.05 + hash(i, 8) * 0.1, 0), toon(0x77706a), parent, [Math.cos(a) * d, 0.02, Math.sin(a) * d], { scale: [1, 0.5, 1], cast: false, outline: 0.004 }); } }
// mây bông trôi chậm trên nền trời ban ngày
function mayTroi(k, n = 10, seed = 3) { if (/dem/.test(k.gio)) return; const c = []; for (let i = 0; i < n; i++) c.push([(hash(i, seed) - 0.5) * 360, 40 + hash(i, seed + 1) * 30, -120 - hash(i, seed + 2) * 100, 18 + hash(i, seed + 3) * 20]);
  const col = k.gio === 'hoang-hon' || k.gio === 'chieu' ? [1, 0.85, 0.72] : [1, 1, 1];
  k.capNhat.push(t => { for (const [x, y, z, s] of c) for (let q = 0; q < 4; q++) k.DUST.emit(V(x + t * 0.6 + q * s * 0.35, y + (q % 2) * s * 0.12, z), s * (0.7 + 0.3 * (q % 2)), col, 0.35); }); }
export { chum, coPhuon, gio, dongCui, chauCay, denCot };

export const BOICANH = {
  // sân nhà thợ mộc họ Vương: nhà chính, xưởng, bàn ăn, cổng + đường trước cổng
  'nha-vuong'(k, o) { // B03 sân thợ mộc: nhà chính (bắc), bếp + ống khói (trái/tây), bàn ăn giữa, bàn bào + chồng gỗ + tượng dở (phải/đông), cổng (đông) ra đường làng
    const m = M(); const s = k.scene; const g = k.gio;
    const toi = g === 'dem' || g === 'chang-vang';
    mesh(new THREE.PlaneGeometry(120, 120), m.dat, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const nhaM = o.tam_hop ? (s, q) => KT.phong(s, { ...q, ngoi: 'xam', nen: 0.25 }) : nha; // tam hợp viện (sau 5 năm): nhà ngói mới tường vôi khung gỗ
    nhaM(s, { vi: [0, 0, -4.6], w: 8, d: 4, h: 2.7, sangDen: toi, mo: true });
    const bep = nhaM(s, { vi: [-6.0, 0, -1.4], huong: 90, w: 4.0, d: 3, h: 2.3, cuaSo: [1.0], khoi: true, sangDen: toi });
    if (bep.userData.khoi) khoi(k, bep.userData.khoi, { cao: 4, n: 36, co: 0.5, a: toi ? 0.16 : 0.3, mau: toi ? [0.5, 0.5, 0.55] : [0.9, 0.86, 0.82] });
    // góc thợ mộc bên phải
    const bb = new THREE.Group(); bb.position.set(3.6, 0, -0.9); bb.rotation.y = -0.15; s.add(bb);
    box(bb, 1.8, 0.1, 0.45, m.goSang, [0, 0.78, 0]); for (const [x, z] of [[-0.8, -0.18], [0.8, -0.18], [-0.8, 0.18], [0.8, 0.18]]) box(bb, 0.08, 0.76, 0.08, m.goToi, [x, 0.38, z]);
    box(bb, 0.6, 0.12, 0.12, m.goSang, [0.2, 0.89, 0.02], { outline: 0.006 });
    tuongGo(s, [3.1, 0.83, -0.9], 0.5);
    tuongGo(s, [4.9, 0, 0.2], -0.6); chongGo(s, [5.5, 0, -2.0], 9, 1.2); chongGo(s, [4.6, 0, -3.0], 6, 0.2);
    box(s, 0.5, 0.5, 0.5, m.goSang, [2.6, 0.25, 0.4], { rot: [0, 0.4, 0] });
    maiCong(s, 3.6, 2.2, 0.5, [4.4, 2.5, -1.6], { lift: 0.2, over: 0.2 }); for (const [x, z] of [[2.8, -0.6], [6.0, -0.6], [2.8, -2.6], [6.0, -2.6]]) box(s, 0.12, 2.5, 0.12, m.goToi, [x, 1.25, z]);
    mesh(new THREE.CylinderGeometry(0.3, 0.27, 0.6, 16), m.goToi, s, [-3.3, 0.3, -2.2], { outline: true });
    mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.02, 16), m.nuoc, s, [-3.3, 0.6, -2.2]);
    // bàn ăn giữa sân + 4 ghế + bát + đèn dầu + cột tre đèn lồng
    banGhe(s, [0, 0, 0.6], 0); for (const [x, z, r] of (o.ghe || [[-0.32, -0.05, 0], [0.32, -0.05, 0], [0, 1.25, 180], [-0.95, 0.6, 90], [0.95, 0.6, -90]])) ghe(s, [x, 0, z], 0.42, deg(r));
    if (o.bat !== false) { const bat = toon(0xd8ccb4); for (const [x, z] of [[-0.25, 0.5], [0.2, 0.75], [0, 0.35], [0.3, 0.45], [-0.3, 0.8]]) mesh(new THREE.SphereGeometry(0.065, 14, 8, 0, 6.3, Math.PI / 2, Math.PI / 2), bat, s, [x, 0.82, z], { outline: 0.004 }); }
    if (o.denBan !== false) denDau(k, s, [-0.35, 0.75, 0.8]);
    box(s, 0.07, 2.6, 0.07, m.goSang, [-2.9, 1.3, 2.2]); box(s, 0.6, 0.05, 0.05, m.goSang, [-2.65, 2.55, 2.2], { outline: false }); if (toi || o.denLong) denLong(k, s, [-2.4, 2.25, 2.2], 0.8);
    // hàng rào + cổng phía đông
    hangRao(s, [-8, 5], [8, 5]); hangRao(s, [-8, 5], [-8, -6]); hangRao(s, [8, 5], [8, 2.9]); hangRao(s, [8, 0.1], [8, -6]);
    const cg = new THREE.Group(); cg.position.set(8, 0, 1.5); cg.rotation.y = Math.PI / 2; s.add(cg);
    for (const x of [-1.3, 1.3]) box(cg, 0.22, 2.6, 0.22, m.goToi, [x, 1.3, 0]);
    box(cg, 3.1, 0.2, 0.3, m.goToi, [0, 2.55, 0]); maiCong(cg, 3.0, 1.0, 0.45, [0, 2.65, 0], { lift: 0.2, over: 0.3 });
    if (o.cuaCong !== false) { box(cg, 1.2, 1.8, 0.06, m.go, [-1.0, 0.95, 0.5], { rot: [0, -1.3, 0] }); box(cg, 1.2, 1.8, 0.06, m.go, [1.0, 0.95, 0.5], { rot: [0, 1.3, 0] }); }
    if (toi || o.denLong) for (const x of [-1.3, 1.3]) denLong(k, cg, [x, 2.2, 0.35], 0.9);
    mesh(new THREE.PlaneGeometry(3.4, 80), toon(0xb8956a), s, [10.6, 0.012, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    mesh(new THREE.PlaneGeometry(2.6, 2.2), toon(0xb8956a), s, [9.0, 0.013, 1.5], { rot: [-Math.PI / 2, 0, 0], cast: false });
    hangRao(s, [12.6, -20], [12.6, 20], { h: 0.8 });
    ruongBacThang(s, [24, -1.6, 4], { huong: -90, n: 6, r: 5, chin: true }); ruongBacThang(s, [-14, -1.2, -22], { n: 6, r: 6, chin: true });
    cay(s, [6.4, 0, -4.6], 1.2, 2); cay(s, [-9.5, 0, 7.5], 1.4, 5); cay(s, [14, 0, 7], 1.1, 8); cay(s, [14.5, 0, -6], 1.3, 9);
    nha(s, { vi: [-14, 0, -10], huong: 20, w: 6, d: 3.5 }); nha(s, { vi: [13, 0, -12], huong: -30, w: 5, d: 3 }); nha(s, { vi: [17, 0, 13], huong: 240, w: 6, d: 3 }); nha(s, { vi: [-3, 0, 12], huong: 180, w: 6, d: 3 });
    mayTroi(k); chum(s, [-5.4, 0, -1.2], 1); gio(s, [-4.8, 0, -0.6]); nuiXa(k);
    return { ban: [0, 0.78, 0.6], cong: [8, 0, 1.5] };
  },
  'trong-nha'(k, o) { // phòng ngủ: giường gỗ, cửa sổ giấy có trăng + bóng người ngoài sân
    const m = M(); const s = k.scene;
    const tm = o.vach ? o.vach !== 'dat' : !!o.cuaSang; // phòng tông môn/ khách điếm (T6+, có cuaSang): vách khung gỗ tường vôi; nhà làng: vách đất. Ép: bc.vach 'go' | 'dat'
    const VA = (dai) => tm ? KT.matVach(dai) : m.tuong;
    mesh(new THREE.PlaneGeometry(6, 6), m.goToi, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    box(s, 5, 2.8, 0.1, VA(5), [0, 1.4, -2.5], { outline: false }); box(s, 0.1, 2.8, 5, VA(5), [-2.5, 1.4, 0], { outline: false }); box(s, 0.1, 2.8, 5, VA(5), [2.5, 1.4, 0], { outline: false });
    if (tm) for (const [x, z] of [[-2.38, -2.38], [2.38, -2.38], [0, -2.4], [-2.4, 1.25], [2.4, 1.25]].concat(o.tuongTruoc ? [[-2.38, 2.38], [2.38, 2.38]] : [])) KT.cotPhong(s, [x, 0, z]); // cột gỗ thật ở góc/ giữa vách
    mesh(new THREE.PlaneGeometry(5, 5), m.goToi, s, [0, 2.8, 0], { rot: [Math.PI / 2, 0, 0], cast: false });
    for (const z of [-1.2, 0.2, 1.6]) box(s, 5, 0.14, 0.16, m.goToi, [0, 2.72, z], { outline: false });
    if (o.tuongTruoc) { for (const [x, w] of [[-1.2, 2.6], [2.0, 1.0]]) { box(s, w, 2.8, 0.1, VA(w), [x, 1.4, 2.5], { outline: false }); box(s, w, 0.85, 0.05, m.go, [x, 0.42, 2.43], { outline: false }); } box(s, 1.4, 0.6, 0.1, VA(1.4), [0.8, 2.5, 2.5], { outline: false }); for (const x of [0.1, 1.5]) box(s, 0.1, 2.25, 0.16, m.goToi, [x, 1.12, 2.48]); box(s, 1.5, 0.12, 0.16, m.goToi, [0.8, 2.24, 2.48]); box(s, 0.62, 2.1, 0.05, m.go, [1.78, 1.05, 2.2], { rot: [0, 0.5, 0] }); // tường trước + cửa mở ra sân nắng (bật khi máy quay về phía cửa)
      mesh(new THREE.PlaneGeometry(30, 30), m.dat, s, [0, -0.02, 17.5], { rot: [-Math.PI / 2, 0, 0], cast: false }); biaRung(s, 50, 130, 9, 12, 61); }
    if (o.hien) { // mặt ngoài khách điếm: dãy phòng liền nhau dưới hiên ngói, cột đỏ, đèn lồng, sàn hiên gỗ, sân lát đá có tường rào
      const ngoi = toon(0x4a4a52), cot = toon(0x7a3226), giay = new THREE.MeshBasicMaterial({ color: /dem|chang-vang/.test(k.gio) ? 0xf0b860 : 0xe6dcc0 });
      for (const d of [-1, 1]) { box(s, 7.4, 2.8, 0.1, VA(7.4), [d * 6.2, 1.4, 2.5], { outline: false }); box(s, 7.4, 0.85, 0.05, m.go, [d * 6.2, 0.42, 2.57], { outline: false });
        for (const x of [4.2, 7.6]) { const g = new THREE.Group(); g.position.set(d * x, 0, 2.56); s.add(g); mesh(new THREE.PlaneGeometry(1.3, 1.1), giay, g, [0, 1.62, 0.01], { cast: false }); for (let i = -2; i <= 2; i++) box(g, 0.04, 1.16, 0.04, m.goToi, [i * 0.32, 1.62, 0.03], { outline: false }); for (let i = -1; i <= 1; i++) box(g, 1.36, 0.04, 0.04, m.goToi, [0, 1.62 + i * 0.56, 0.03], { outline: false }); } }
      box(s, 2.5, 0.85, 0.05, m.go, [-1.2, 0.42, 2.57], { outline: false });
      if (!/dem|chang-vang/.test(k.gio)) { const hl = new THREE.DirectionalLight(0xffe2b8, 1.5); hl.position.set(5, 7, 14); hl.target.position.set(0, 1, 2.5); s.add(hl); s.add(hl.target); } // nắng sớm rọi xiên vào mặt hiên
      box(s, 20, 0.12, 1.5, m.go, [0, 0.0, 3.3], { outline: 0.006 });
      const mai = box(s, 20, 0.12, 2.3, ngoi, [0, 3.02, 3.25], { outline: 0.008 }); mai.rotation.x = 0.2; box(s, 20, 0.16, 0.12, cot, [0, 2.62, 4.0], { outline: false });
      for (let x = -9; x <= 9; x += 3) { if (x === 0) continue; mesh(new THREE.CylinderGeometry(0.09, 0.1, 2.7, 10), cot, s, [x, 1.35, 4.0], { outline: 0.006 }); } for (const x of [-4.5, 4.5]) denLong(k, s, [x, 2.35, 3.95], 0.9, 1);
      const sd = mesh(new THREE.PlaneGeometry(22, 9), toon(0x9a9488), s, [0, 0.001, 8.5], { rot: [-Math.PI / 2, 0, 0], cast: false }); sd.receiveShadow = true;
      for (let i = 0; i < 90; i++) mesh(new THREE.PlaneGeometry(1.05 - hash(i, 51) * 0.1, 0.66), toon([0x928c80, 0xa29c90, 0x8a847a][i % 3]), s, [-10 + (i % 15) * 1.4 + (Math.floor(i / 15) % 2) * 0.6, 0.004, 4.9 + Math.floor(i / 15) * 1.0], { rot: [-Math.PI / 2, 0, 0], cast: false });
      const vo = toon(0xe6dfcf), chan = toon(0x8a8478); for (const d of [-1, 1]) { box(s, 0.3, 2.3, 10.5, vo, [d * 10.2, 1.15, 7.8], { outline: 0.006 }); box(s, 0.32, 0.5, 10.5, chan, [d * 10.2, 0.25, 7.8], { outline: false }); const g = new THREE.Group(); g.position.set(d * 10.2, 2.3, 7.8); g.rotation.y = Math.PI / 2; s.add(g); KT.maiCong(g, { w: 10.5, d: 0.6, h: 0.32, kieu: 'hiet', ngoi: 'xam', over: 0.25, lift: 0.04, sweep: 0, nocThu: false, khongXiVan: true }); }
      box(s, 20.4, 2.3, 0.3, vo, [0, 1.15, 13], { outline: 0.006 }); box(s, 20.4, 0.5, 0.32, chan, [0, 0.25, 13], { outline: false }); KT.maiCong(s, { w: 20.4, d: 0.6, h: 0.32, kieu: 'hiet', ngoi: 'xam', over: 0.25, lift: 0.04, sweep: 0, nocThu: false, khongXiVan: true, vi: [0, 2.3, 13] }); // tường sân vôi trắng chân gạch, mũ ngói
      for (const [x, z] of [[-7, 9], [7.4, 10]]) tungDep(s, x, z, 1.0, Math.round(x + z)); }
    // giường
    box(s, 1.0, 0.42, 2.1, m.go, [-0.9, 0.21, -1.2]); box(s, 0.95, 0.06, 2.0, toon(0xcfc0a0), [-0.9, 0.45, -1.2], { outline: false });
    box(s, 0.5, 0.12, 0.3, toon(0x8a6a4a), [-0.9, 0.52, -2.05], { outline: 0.004 });
    // cửa sổ giấy trên tường phải (nhìn ra sân), vẽ bóng hai người cụng chén
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = 384; const cg = cv.getContext('2d'); const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const win = mesh(new THREE.PlaneGeometry(1.6, 1.2), new THREE.MeshBasicMaterial({ map: tex }), s, [2.42, 1.55, -0.9], { rot: [0, -Math.PI / 2, 0], cast: false });
    if (!/dem|chang-vang/.test(k.gio) && o.nang_cua !== false) { // ban ngày: nắng lọt ô cửa sổ → cột sáng có bụi + vệt nắng ô lưới trên sàn + đèn rọi ấm (phim-my-thuat)
      tiaSang(k, [2.36, 1.55, -0.9], [0.55, 0.02, -0.7], 0.55, 0.95, { manh: 0.12, bui: 55, mau: 0xffe6c0 });
      const sp = new THREE.SpotLight(0xffd9a8, 9, 9, 0.42, 0.6, 1.6); sp.position.set(4.6, 3.1, -0.9); sp.target.position.set(0.5, 0, -0.7); sp.userData.khongTinh = 1; s.add(sp); s.add(sp.target);
      const lt = canvasTex(256, 192, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = 'rgba(255,225,170,0.4)'; for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) g.fillRect(8 + i * 61, 8 + j * 61, 54, 54); });
      const vet = mesh(new THREE.PlaneGeometry(1.9, 1.3), new THREE.MeshBasicMaterial({ map: lt, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -2 }), s, [0.75, 0.006, -0.75], { rot: [-Math.PI / 2, 0, Math.PI / 2], cast: false, receive: false });
      vet.scale.set(1.25, 1, 1); }
    for (const [dy, dz, h, w] of [[0.63, 0, 0.06, 1.72], [-0.63, 0, 0.06, 1.72], [0, 0.83, 1.32, 0.06], [0, -0.83, 1.32, 0.06]]) box(s, 0.06, h, w, m.goToi, [2.43, 1.55 + dy, -0.9 + dz], { outline: false });
    const ngayN = /sang|trua|chieu|may-xam|rang-dong|hoang-hon/.test(k.gio || ''); const moonL = new THREE.SpotLight(ngayN ? 0xffdcae : 0x9ab8ff, ngayN ? 8 : 14, 8, /* ban ngày: nắng ấm qua cửa; đêm: trăng xanh */ 0.6, 0.6, 1.2); moonL.position.set(2.6, 1.9, -0.9); moonL.target.position.set(-0.9, 0.4, -1.2); moonL.castShadow = true; moonL.shadow.mapSize.set(1024, 1024); moonL.shadow.bias = -0.002; moonL.shadow.normalBias = 0.04; s.add(moonL); s.add(moonL.target);
    if (!o.bong) { cg.fillStyle = o.cuaSang || '#e8d8b0'; cg.fillRect(0, 0, 512, 384); cg.strokeStyle = '#3a2a1c'; cg.lineWidth = 8; for (let i = 0; i <= 4; i++) { cg.beginPath(); cg.moveTo(i * 128, 0); cg.lineTo(i * 128, 384); cg.stroke(); cg.beginPath(); cg.moveTo(0, i * 96); cg.lineTo(512, i * 96); cg.stroke(); } tex.needsUpdate = true; }
    if (o.bong) k.capNhat.push(t => {
      cg.fillStyle = '#c9d6f0'; cg.fillRect(0, 0, 512, 384); const gr = cg.createRadialGradient(360, 120, 10, 360, 120, 300); gr.addColorStop(0, 'rgba(255,255,255,0.8)'); gr.addColorStop(1, 'rgba(160,180,230,0)'); cg.fillStyle = gr; cg.fillRect(0, 0, 512, 384);
      cg.fillStyle = 'rgba(40,40,70,0.55)'; const lift = Math.max(0, Math.sin(t * 1.6)) * 18;
      for (const [x, d] of [[170, 1], [330, -1]]) { cg.beginPath(); cg.ellipse(x, 190, 28, 32, 0, 0, 7); cg.fill(); cg.fillRect(x - 45, 220, 90, 170); cg.save(); cg.translate(x + d * 35, 250); cg.rotate(-d * (0.9 + lift / 60)); cg.fillRect(0, -8, 75 * d, 16); cg.restore(); cg.fillRect(x + d * 80 - 8, 200 - lift, 16, 20); }
      cg.strokeStyle = '#3a2a1c'; cg.lineWidth = 8; for (let i = 0; i <= 4; i++) { cg.beginPath(); cg.moveTo(i * 128, 0); cg.lineTo(i * 128, 384); cg.stroke(); cg.beginPath(); cg.moveTo(0, i * 96); cg.lineTo(512, i * 96); cg.stroke(); }
      tex.needsUpdate = true;
    });
    if (o.hai_giuong) { box(s, 1.0, 0.42, 2.1, m.go, [1.4, 0.21, -1.2]); box(s, 0.95, 0.06, 2.0, toon(0xcfc0a0), [1.4, 0.45, -1.2], { outline: false }); banGhe(s, [0.25, 0, -2.0], 0, { w: 0.8, d: 0.5, h: 0.62 }); }
    if (o.den !== false) denDau(k, s, o.hai_giuong ? [0.25, 0.65, -2.0] : [1.6, 0.0, -2.2]);
    // chi tiết đời sống (review thẩm mỹ: tường trơn) — sát tường, không vào lối đi
    for (const [w, d, x, z] of [[5, 0.04, 0, -2.44], [0.04, 5, -2.44, 0], [0.04, 5, 2.44, 0]]) box(s, w, 0.7, d, m.goToi, [x, 0.35, z], { outline: false, cast: false });
    const tranh = canvasTex(128, 320, (g, w, h) => { g.fillStyle = '#e8dcbc'; g.fillRect(0, 0, w, h); g.fillStyle = '#6a2a1a'; g.fillRect(0, 0, w, 14); g.fillRect(0, h - 14, w, 14); g.fillStyle = 'rgba(30,20,15,0.85)'; g.font = 'bold 54px serif'; g.textAlign = 'center'; ['道', '心', '恒'].forEach((c, i) => g.fillText(c, w / 2, 90 + i * 84)); });
    mesh(new THREE.PlaneGeometry(0.42, 1.05), toon(0xffffff, tranh), s, [1.15, 1.6, -2.42], { cast: false, outline: false });
    const ke = new THREE.Group(); ke.position.set(-2.3, 0, 1.1); s.add(ke); for (const y of [0.45, 0.95, 1.45]) box(ke, 0.3, 0.04, 0.9, m.go, [0, y, 0], { outline: 0.004 }); for (const z of [-0.43, 0.43]) box(ke, 0.3, 1.5, 0.04, m.goToi, [0, 0.75, z], { outline: 0.004 });
    for (let i = 0; i < 5; i++) mesh(new THREE.CylinderGeometry(0.07, 0.06, 0.16 + (i % 2) * 0.08, 10), toon([0x8a5a3a, 0x5a6a7a, 0xa08a6a][i % 3]), ke, [0, i < 3 ? 0.55 + (i % 2) * 0.04 : 1.05, -0.3 + (i % 3) * 0.3], { outline: 0.003 });
    const gia = new THREE.Group(); gia.position.set(2.05, 0, 1.55); s.add(gia); for (const x of [-0.35, 0.35]) box(gia, 0.05, 1.6, 0.05, m.goToi, [x, 0.8, 0]); box(gia, 0.85, 0.05, 0.05, m.goToi, [0, 1.55, 0]);
    const ao = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.9, 6, 6), toon(o.mauAo ?? 0x6a7a8a, null, { side: THREE.DoubleSide })); const AP = ao.geometry.attributes.position; for (let i = 0; i < AP.count; i++) AP.setZ(i, 0.03 * Math.sin(AP.getX(i) * 14)); ao.geometry.computeVertexNormals(); ao.position.set(0, 1.08, 0.02); gia.add(ao);
    box(s, 0.7, 0.42, 0.42, m.go, [-2.1, 0.21, 2.05], { outline: 0.006 }); box(s, 0.72, 0.05, 0.44, m.goToi, [-2.1, 0.44, 2.05], { outline: false });
    const chieu = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#c8b07a'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(120,90,50,0.5)'; g.lineWidth = 2; for (let i = 0; i < w; i += 6) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, h); g.stroke(); } g.strokeStyle = '#7a3a2a'; g.lineWidth = 10; g.strokeRect(6, 6, w - 12, h - 12); });
    mesh(new THREE.PlaneGeometry(1.6, 1.1), toon(0xffffff, chieu), s, [0.4, 0.008, 0.6], { rot: [-Math.PI / 2, 0, 0], cast: false, outline: false });
    if (o.khue) KT.khuePhong(k, { ban: [1.0, -2.15], cuaSo: [2.42, 1.55, -0.9], mauLua: o.khue === true ? 0xc8a8c8 : o.khue }); // bc.khue: khuê phòng nữ tu (màn lụa giường, bàn trang điểm gương đồng, đàn tranh, bình hoa, rèm cửa, đèn lồng giấy) — T60 phòng Liễu Mi
    return { giuong: [-0.9, 0.48, -1.2] };
  },
  'duong-lang'(k, o) { // đường đất ven ruộng bậc thang, có bờ đá để ngồi, đường mòn khuất vào núi
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(200, 200), m.co, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const pts = []; for (let i = 0; i <= 30; i++) { const u = i / 30; pts.push(V(-6 + u * 40, 0.02, Math.sin(u * 3) * 3 - u * 30)); }
    const path = new THREE.CatmullRomCurve3(pts); const geo = new THREE.TubeGeometry(path, 80, 1.4, 4); geo.scale(1, 0.01, 1);
    mesh(geo, toon(0xb8956a), s, [0, 0.02, 0], { cast: false });
    for (const [x, z, sc] of [[0, 1.2, 1], [1.2, 1.5, 0.7], [-1.3, 1.3, 0.8], [2.4, 0.9, 0.5]]) mesh(new THREE.DodecahedronGeometry(0.35 * sc), toon(0x8a8276), s, [x, 0.18 * sc, z], { scale: [1.4, 0.7, 1], outline: 0.012 });
    box(s, 0.9, 0.42, 0.6, toon(0x8a8276), [0, 0.21, 1.5], { rot: [0, 0.1, 0] }); // tảng đá VL ngồi
    if (o.ruong !== false) ruongBacThang(s, [-4, -3.4, -14], { n: 8, r: 6, chin: true }); if (o.ruong !== false) ruongBacThang(s, [12, -2.8, -8], { huong: -40, n: 6, r: 4, chin: true });
    for (const [x, z] of [[-22, -30], [-18, -34], [24, -28]]) nha(s, { vi: [x, 0, z], huong: 20, w: 5, d: 3 });
    khoi(k, [-18, 4.5, -33], { cao: 6, co: 0.9, n: 30 }); khoi(k, [24, 4.2, -27], { cao: 5, co: 0.8, n: 26 });
    // xóm nhỏ quanh hai nhà cũ + vườn rau luống, đống rơm, rặng cây che chân trời (trước: bãi cỏ trơ)
    for (const [x, z, r, w] of [[-27, -24, 60, 4.2], [-30, -32, 75, 4.6], [-12, -38, -10, 4.4], [-25, -40, 15, 5], [19, -33, 5, 4.2], [31, -26, -30, 4.6], [-34, -18, 80, 4]]) nha(s, { vi: [x, 0, z], huong: r, w, d: 2.8, h: 2.3 });
    for (const [x, z, n] of [[-21, -23.5, 5], [-14, -31.5, 4], [25, -22, 4]]) for (let i = 0; i < n; i++) { box(s, 4.2, 0.16, 0.5, toon(0x7a5a3c), [x, 0.06, z + i * 0.85], { outline: false }); for (let q = 0; q < 9; q++) mesh(new THREE.IcosahedronGeometry(0.17, 0), (i + q) % 4 ? m.laSang || m.laToi : m.laToi, s, [x - 1.9 + q * 0.47, 0.24, z + i * 0.85], { outline: false }); }
    for (const [x, z, c] of [[-16, -27, 1], [-23.5, -29, 1.25], [21, -28.5, 1]]) { mesh(new THREE.CylinderGeometry(0.85 * c, 1.0 * c, 1.3 * c, 12), toon(0xcfa95a), s, [x, 0.65 * c, z], { outline: 0.02 }); mesh(new THREE.ConeGeometry(1.15 * c, 1.1 * c, 12), toon(0xdcb968), s, [x, 1.8 * c, z], { outline: 0.02 }); }
    hangRao(s, [-24, -21.5], [-13, -25]); hangRao(s, [22.5, -20], [29, -19.5]);
    for (const [x, z, c] of [[-20, -27.5, 1], [-28, -28, 1.2], [-15, -35, 1.1], [27.5, -31, 1.1], [16, -30, 0.9], [-9, -24, 1], [7, -27, 1.15], [-31, -12, 1.2], [33, -14, 1.2]]) cay(s, [x, 0, z], c, x + 40);
    biaRung(s, 0, 360, 100, 50, 71, [0, 0]);
    cay(s, [3.5, 0, 2.6], 1.3, 3); cay(s, [-5, 0, -4], 1.1, 6);
    mayTroi(k); nuiXa(k); return { da: [0, 0.42, 1.5] };
  },
  'quang-truong'(k, o) { // quảng trường làng: mâm cỗ, đèn lồng đỏ giăng, đám đông
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(120, 120), m.da, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const gomC = [0xd8ccb4, 0xc09060, 0x8a3a2a];
    for (let i = -3; i <= 3; i++) for (let j = -2; j <= 3; j++) {
      if (Math.abs(i) < 1 && j > 1) continue; const x = i * 2.6 + (j % 2) * 0.6, z = j * 2.4 - 2;
      banGhe(s, [x, 0, z], 0, { w: 1.4, d: 0.8, h: 0.7 });
      for (let q = 0; q < 4; q++) mesh(new THREE.CylinderGeometry(0.13, 0.09, 0.06, 12), toon(gomC[(i + j + q + 9) % 3]), s, [x - 0.45 + q * 0.3, 0.76, z + (q % 2 ? 0.15 : -0.15)], { outline: 0.004 });
      if (!o.vang) for (let q = 0; q < 4; q++) nguoiDon(s, [x + (q < 2 ? -0.5 + q : -0.5 + q - 2), 0, z + (q < 2 ? -0.62 : 0.62)], [0x6a5a48, 0x4a5a6a, 0x7a4a3a, 0x5a6a4a, 0x8a7a5a][(i * 7 + j * 3 + q) % 5], 0.92 + hash(i + 9, j + q) * 0.12, q < 2 ? 0 : Math.PI);
    }
    for (let i = -2; i <= 2; i++) { dayDenLong(k, s, [i * 3.2, 4.2, -9], [i * 3.2 + 0.8, 4.2, 9], 9, 0.7); }
    dayDenLong(k, s, [-12, 4, -1], [12, 4, -1.5], 12, 0.9);
    for (const [x, z, r] of [[-12, -12, 0.3], [0, -13, 0], [12, -11, -0.3], [-15, 2, 1.5], [15, 3, -1.5], [-13, 13, 2.6], [13, 13, -2.6]]) nha(s, { vi: [x, 0, z], huong: r * 57.3, w: 6, d: 3.6, sangDen: true });
    for (const [x, z] of [[-9, -9], [9, -9], [-9, 9], [9, 9]]) { box(s, 0.14, 4.4, 0.14, m.goToi, [x, 2.2, z]); denLong(k, s, [x, 3.6, z + 0.2], 1.2, 1.3); }
    // góc vắng sau quảng trường (z âm, sau nhà): đèn lồng đơn + tường
    box(s, 6, 2.4, 0.3, m.tuong, [0, 1.2, -16.5]); denLong(k, s, [1.2, 2.2, -16.1], 1, 1.4);
    mayTroi(k); nuiXa(k); return {};
  },
  'dau-lang'(k, o) { // đầu làng: cổng làng, cây đa, đường đất dẫn ra núi
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(240, 240), m.co, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push(V(Math.sin(u * 4) * 6 * u, 0.02, 4 - u * 120)); }
    const geo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 120, 2.0, 4); geo.scale(1, 0.01, 1); mesh(geo, toon(0xb8956a), s, [0, 0.02, 0], { cast: false });
    mesh(new THREE.PlaneGeometry(6, 14), toon(0xb8956a), s, [0, 0.025, 8], { rot: [-Math.PI / 2, 0, 0], cast: false });
    // cổng làng (mái cong trên hai trụ đá)
    const cg = new THREE.Group(); cg.position.set(0, 0, 2); s.add(cg);
    for (const x of [-2.2, 2.2]) { box(cg, 0.5, 3.6, 0.5, m.da, [x, 1.8, 0]); box(cg, 0.7, 0.3, 0.7, m.da, [x, 0.15, 0]); }
    box(cg, 5.2, 0.3, 0.5, m.goToi, [0, 3.5, 0]); box(cg, 2.2, 0.55, 0.08, toon(0x2a3a4a), [0, 3.05, 0.26]);
    maiCong(cg, 5.0, 1.4, 0.6, [0, 3.65, 0], { lift: 0.35, over: 0.4 });
    cay(s, [-6, 0, 4], 2.2, 11); cay(s, [7, 0, -3], 1.6, 13);
    for (const [x, z, r] of [[-8, 12, 160], [9, 13, 200], [-14, 7, 100]]) nha(s, { vi: [x, 0, z], huong: r, w: 6, d: 3.5 });
    ruongBacThang(s, [-16, -2.6, -26], { n: 7, r: 6, chin: true, huong: 20 }); ruongBacThang(s, [18, -2.6, -30], { n: 7, r: 5, chin: true, huong: -20 });
    matDat(k, s, 'co', 14, 7); mayTroi(k); coPhuon(k, s, [3.2, 0, 2.6], 0xb02a1a, 3.6); nuiXa(k); return { cong: [0, 0, 2] };
  },
  'dem-trang'(k, o) { // móc câu: trăng tròn khổng lồ trên dãy núi đen
    nuiXa(k, { lop: [[60, 16, '#0c0e18', 3], [100, 28, '#151a2a', 5], [160, 44, '#20283e', 7]] });
    const s = k.scene; const cl = canvasTex(512, 256, (g) => { const r = rnd(4); for (let i = 0; i < 40; i++) { const gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); g.save(); const rw = 50 + r() * 70; g.translate(rw + r() * (512 - 2 * rw), 100 + r() * 80); g.scale(rw, 14 + r() * 14); gr.addColorStop(0, 'rgba(200,210,240,0.5)'); gr.addColorStop(1, 'rgba(200,210,240,0)'); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 1, 0, 7); g.fill(); g.restore(); } });
    const clouds = []; for (let i = 0; i < 6; i++) { const p = mesh(new THREE.PlaneGeometry(80, 40), new THREE.MeshBasicMaterial({ map: cl, transparent: true, depthWrite: false, fog: false, opacity: 0.6 }), s, [-60 + i * 25, 30 + (i % 3) * 8, -150], { cast: false }); clouds.push(p); }
    k.capNhat.push(t => clouds.forEach((c, i) => { c.position.x = -60 + i * 25 + t * (2 + i); }));
    return {};
  },
  'bien-may'(k, o) { // cảnh tưởng tượng: biển mây vàng kim, đỉnh núi nhô lên
    const s = k.scene; const r = rnd(3);
    for (let i = 0; i < 14; i++) mesh(new THREE.ConeGeometry(3 + r() * 5, 8 + r() * 14, 5), toon(0x6a5a70), s, [(r() - 0.5) * 120, -2, -20 - r() * 90], { outline: 0.05 });
    const cl = []; for (let i = 0; i < 260; i++) cl.push([(r() - 0.5) * 160, r() * 2.5, 10 - r() * 130, 6 + r() * 10]);
    k.capNhat.push(t => { for (const [x, y, z, c] of cl) k.DUST.emit(V(x + t * 0.8, y, z), c, [1.0, 0.9, 0.7], 0.5); });
    nuiXa(k, { lop: [[120, 30, '#c8a070', 3], [170, 50, '#e0c090', 5]] });
    return {};
  },
  'dai-trach'(k, o) { // B11 cổng son + sư tử đá, hành lang cột đỏ; B12 sân giữa lát đá, nhà chính bậc cao, cây hoè lớn bên phải
    const m = M(); const s = k.scene; const son = toon(0x9a2a1e), sonToi = toon(0x6a1a14), vang = toon(0xc8a040);
    mesh(new THREE.PlaneGeometry(160, 160), m.da, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    // nhà chính phía bắc (z -9), 3 bậc
    for (let i = 0; i < 3; i++) box(s, 14 - i * 0.6, 0.18, 6 - i * 0.4, m.da, [0, 0.09 + i * 0.18, -9 + i * 0.2], { outline: 0.01 });
    const nc = new THREE.Group(); nc.position.set(0, 0.54, -9.6); s.add(nc);
    KT.dien(nc, { vi: [0, 0, -0.05], gian: 5, rg: 2.4, sau: 2, cot: 3.3, nen: 0, bac: false, ngoi: 'xam', bien: '王府', sang: k.gio === 'dem', den: k.gio === 'dem' }); // nhà chính Vương gia: 5 gian, đấu củng, xà vẽ, cửa chấn song (trước: tường đất)
    if (k.gio === 'dem') { // đêm tiệc: cửa sổ giấy sáng đèn, đèn lồng treo mái hiên + dọc hành lang → nền không còn đen kịt
      for (const x of [-4, 0, 4]) { denLong(k, s, [x, 3.15, -6.7], 1.0, 1.2); const pl = new THREE.PointLight(0xff9a50, 3.2, 9, 1.5); pl.position.set(x, 2.9, -6.0); s.add(pl); }
      for (const sx of [-1, 1]) { for (const z of [-5, -1.3, 2.4]) denLong(k, s, [sx * 7.7, 2.45, z], 0.8, 1.0); const pl = new THREE.PointLight(0xff9050, 2.6, 9, 1.5); pl.position.set(sx * 7.3, 2.2, -2.5); s.add(pl); } }
    // hành lang cột đỏ hai bên (tây: lối vào từ trái)
    for (const sx of [-1, 1]) { const hl = new THREE.Group(); hl.position.set(sx * 9, 0, -1); s.add(hl);
      box(hl, 3, 0.2, 14, m.da, [0, 0.1, 0]); for (let i = 0; i < 8; i++) { box(hl, 0.24, 2.8, 0.24, son, [sx * -1.2, 1.5, -6.5 + i * 1.85]); box(hl, 0.24, 2.8, 0.24, son, [sx * 1.2, 1.5, -6.5 + i * 1.85]); }
      box(hl, 3.2, 0.2, 14.4, sonToi, [0, 2.95, 0]); KT.maiCong(hl, { w: 14, d: 3.2, h: 1.0, kieu: 'hiet', ngoi: 'xam', over: 0.5, lift: 0.18, sweep: 0.1, nocThu: false, rot: Math.PI / 2, vi: [0, 3.05, 0] }); box(hl, 0.2, 2.8, 14, toon(0xe6dfcf), [sx * 1.6, 1.5, 0]); box(hl, 0.22, 0.5, 14, toon(0x8a8478), [sx * 1.6, 0.35, 0], { outline: false }); } // hành lang: tường vôi chân gạch, mái ngói cong
    // cây hoè lớn bên phải sân
    cay(s, [5.2, 0, -2.0], 2.0, 21); mesh(new THREE.CylinderGeometry(0.9, 1.0, 0.4, 16), m.da, s, [5.2, 0.2, -2.0], { outline: 0.01 });
    // cổng son phía nam + sư tử đá (B11)
    const cg = new THREE.Group(); cg.position.set(0, 0, 7.5); s.add(cg);
    for (const sx of [-1, 1]) { box(cg, 7.2, 3.2, 0.5, toon(0xe6dfcf), [sx * 5.4, 1.6, 0]); box(cg, 7.22, 0.6, 0.52, toon(0x8a8478), [sx * 5.4, 0.3, 0], { outline: false }); KT.maiCong(cg, { w: 7.2, d: 0.7, h: 0.4, kieu: 'hiet', ngoi: 'xam', over: 0.3, lift: 0.05, sweep: 0, nocThu: false, khongXiVan: true, vi: [sx * 5.4, 3.2, 0] }); } /* chừa lối đi 3,6 m giữa hai trụ: trước là tường đặc, người ra cổng xuyên tường */ box(cg, 4.6, 0.06, 1.6, m.da, [0, 0.03, 0.4]);
    for (const x of [-1.8, 1.8]) box(cg, 0.5, 4.2, 0.5, son, [x, 2.1, 0.3]); box(cg, 4.6, 0.5, 0.7, sonToi, [0, 4.3, 0.3]); KT.maiCong(cg, { w: 5.0, d: 2.2, h: 1.1, kieu: 'hiet', ngoi: 'xam', over: 0.7, lift: 0.5, vi: [0, 4.55, 0.3] });
    for (const x of [-1.05, 1.05]) box(cg, 1.6, 3.6, 0.12, son, [x * 0.82, 1.9, 0.18], { rot: [0, x * 1.1, 0] });
    KT.bienHieu(cg, '王府', [0, 3.75, 0.62], { w: 1.9, h: 0.6 });
    for (const x of [-3.0, 3.0]) KT.suTuDa(s, [x, 0, 8.8], { cai: x < 0 }); // sư tử đá đực (phải, tú cầu)/ cái (trái, sư tử con)
    for (const x of [-12, -8, 8, 12]) cay(s, [x, 0, 12], 1.2, x + 30);
    for (const [x, z] of [[-6.6, -5.6], [-6.6, -4.8], [6.6, -5.4], [-6.8, 4.6], [-6.2, 4.9]]) chum(s, [x, 0, z], 0.9 + hash(x | 0, z | 0) * 0.3); for (const x of [-4.5, 4.5]) chauCay(s, [x, 0.54, -6.4], 1.1); for (const x of [-6.9, 6.9]) coPhuon(k, s, [x, 0, 5.5], 0xb02a1a, 4.2); denCot(k, s, [-6.6, 0, 2.2]); denCot(k, s, [6.6, 0, 2.6]); gio(s, [6.4, 0, 4.4]); dongCui(s, [-7, 0, 0.5], Math.PI / 2); matDat(k, s, 'da', 8, 4); mayTroi(k);
    KT.phoXa(k, { r0: 20, r1: 60, n: 56, seed: 11, cay: (g, x, z, c, sd) => sd % 2 ? tungDep(g, x, z, c, sd) : cay(g, [x, 0, z], c, sd) }); // K11: phố huyện thành quanh đại trạch (trước: đồng trống tới chân trời)
    nuiXa(k); return {};
  },
  'tren-may'(k, o) { // B13 trên mây, nắng chói: biển mây trắng trôi nhanh về sau
    const s = k.scene; const r = rnd(5); const cl = []; for (let i = 0; i < 320; i++) cl.push([(r() - 0.5) * 200, -6 - r() * 5, (r() - 0.5) * 200, 8 + r() * 14]);
    const sp = o.toc || 14;
    k.capNhat.push(t => { for (const [x, y, z, c] of cl) { const xx = ((x - t * sp + 100) % 200 + 200) % 200 - 100; k.DUST.emit(V(xx, y, z), c, [1, 1, 1], 0.55); } });
    nuiXa(k, { lop: [[150, 18, '#8aa0c0', 3], [190, 28, '#a8b8d0', 5]] }); return {};
  },
  'bai-khao-hach'(k, o) { // B14: bãi cỏ; PHẢI-sau: núi chính cao vút, bậc đá ngoằn ngoèo, đại điện đỉnh núi ánh bảy màu, cầu đá trăng khuyết
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(300, 300), m.co, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const nui = (x, z, r, h, c, seed) => { const pts = []; for (let i = 0; i <= 12; i++) { const y = i / 12; pts.push(new THREE.Vector2(r * Math.pow(1 - y, 1.3) * (0.85 + 0.15 * Math.sin(i * 2.3 + seed)) + 0.6, y * h)); } const g = new THREE.LatheGeometry(pts, 14); const me = mesh(g, toon(c), s, [x, 0, z], { outline: 0.2, cast: false }); return me; };
    const NX = 38, NZ = -70, NH = 70; nui(NX, NZ, 26, NH, 0x5a7a5a, 1).material = KT.mT(0x5a7a5a, 'nui'); for (const [x, z, r, h, c] of [[-35, -95, 26, 48, 0x6a7a8a], [80, -60, 19, 55, 0x6a8070], [10, -120, 34, 40, 0x7a8898]]) KT.phoiCanhXa(k, KT.nuiDa(s, [x, 0, z], { r, h, seed: x + z, mau: c, co: 0x5a7a4c, n: 6, xa: true }), 0.2); // núi chính giữ dáng (bậc xoắn bám theo), có vân đá; núi phụ thành cột đá tiên sơn
    // bậc đá xoắn từ chân núi lên đỉnh
    const bac = []; const N = 160; for (let i = 0; i < N; i++) { const u = i / N; const ang = -2.2 + u * 7.5; const y = u * (NH - 2); const r = 26 * Math.pow(1 - y / NH, 1.3) * 0.92 + 1.2; bac.push(V(NX + Math.cos(ang) * r, y, NZ + Math.sin(ang) * r)); }
    const lead = []; for (let i = 0; i < 30; i++) { const u = i / 30; lead.push(V(lerp(14, bac[0].x, u), 0.02, lerp(-14, bac[0].z, u))); }
    for (const p of lead) box(s, 2.2, 0.08, 1.0, m.da, [p.x, 0.04, p.z], { outline: false, rot: [0, Math.atan2(bac[0].x - 14, bac[0].z + 14), 0] });
    bac.forEach((p, i) => { const q = bac[Math.min(N - 1, i + 1)]; box(s, 2.0, 0.35, 1.0, m.da, [p.x, p.y + 0.15, p.z], { outline: 0.02, rot: [0, Math.atan2(q.x - p.x, q.z - p.z), 0], cast: false }); });
    // đại điện đỉnh núi + ánh bảy màu
    const top = new THREE.Group(); top.position.set(NX, NH - 1, NZ); s.add(top); mesh(new THREE.CylinderGeometry(7, 11, 8, 12), toon(0x5a7a5a), top, [0, -4, 0], { cast: false }); KT.dien(top, { vi: [0, 0, 0], huong: 30, gian: 7, rg: 1.6, sau: 3, cot: 2.0, nen: 1.0, kep: true, kieu: 'vu', ngoi: 'vang', bien: '恒岳', xa: true }); for (const sx of [-1, 1]) KT.thap(top, { vi: [sx * 8, -1.5, -2], r: 1.1, tang: 7, ngoi: 'luc', xa: true });
    bac.forEach((p, i) => { if (i % 32 !== 20) return; const q = V(p.x - NX, 0, p.z - NZ).normalize(); const ve = [p.x + q.x * 3.5, p.y, p.z + q.z * 3.5]; if (i % 64 === 20) KT.dinh(s, { vi: ve, r: 1.6, cot: 2.4, ngoi: 'luc', xa: true }); else KT.lauCac(s, { vi: ve, huong: Math.atan2(q.x, q.z) * 180 / Math.PI, w: 5, d: 4, tang: 2, hT: 2.6, ngoi: 'luc', xa: true, nen: 0.6 }); }); // lầu/ đình dọc bậc xoắn
    { const a = Math.atan2(bac[0].x - 14, bac[0].z + 14); KT.baiLau(s, { vi: [14 + Math.sin(a) * 3, 0, -14 + Math.cos(a) * 3], huong: a * 180 / Math.PI, rong: 11, cao: 8, chu: '恒岳派', ngoi: 'luc' }); for (const sx of [-1, 1]) KT.luHuong(s, [14 + Math.sin(a) * 1 + Math.cos(a) * sx * 4, 0, -14 + Math.cos(a) * 1 - Math.sin(a) * sx * 4], 1.0); } // sơn môn chân bậc
    k.capNhat.push(() => {}); k._dinh = V(NX, NH + 5, NZ);
    // cầu đá trăng khuyết nối sang núi khác
    { const A = V(NX + 4, NH - 0.9, NZ), B = V(80, 54.4, -60), C = V(61, 79, -64), q = new THREE.QuadraticBezierCurve3(A, C, B), n = 44; // cầu vòm nối sân đại điện sang đỉnh núi bên, có lan can
      for (let i = 0; i < n; i++) { const a = q.getPoint(i / n), b = q.getPoint((i + 1) / n), d = b.clone().sub(a), g = new THREE.Group(); g.position.copy(a).add(b).multiplyScalar(0.5); g.rotation.order = 'YXZ'; g.rotation.set(-Math.atan2(d.y, Math.hypot(d.x, d.z)), Math.atan2(d.x, d.z), 0); s.add(g); const l = d.length(); box(g, 2.6, 0.55, l * 1.06, m.da, [0, 0, 0], { outline: 0.05, cast: false }); for (const x of [-1.2, 1.2]) { box(g, 0.18, 0.16, l * 1.06, m.da, [x, 1.1, 0], { outline: false, cast: false }); if (i % 2 === 0) box(g, 0.28, 1.3, 0.28, m.da, [x, 0.7, 0], { outline: false, cast: false }); } }
      box(s, 6, 1.2, 6, m.da, [81.5, 54, -60], { outline: 0.05, cast: false }); for (const x of [-1.7, 1.7]) box(s, 0.5, 4.4, 0.5, toon(0x9a2a1e), [80.5, 56.6, -60 + x], { outline: 0.03, cast: false }); maiCong(s, 2.2, 4.6, 1.2, [80.5, 58.9, -60], { lift: 0.5, over: 0.8 }); }
    // suối + tùng + hoa
    { /* suối uốn sau dãy lều, có bờ sỏi; trước đây là dải phẳng cắt ngang bãi, thí sinh đứng lên mặt nước */
      const cs = new THREE.CatmullRomCurve3([[-46, 14], [-30, 2], [-21, -9], [-24, -22], [-17, -36], [-22, -62]].map(([x, z]) => V(x, 0, z))), N = 70;
      const dai = (r, y, c, lech = 0) => { const p = [], id = []; for (let i = 0; i <= N; i++) { const q = cs.getPoint(i / N), d = cs.getTangent(i / N), w = r * (1 + 0.22 * Math.sin(i * 0.9) + 0.12 * Math.sin(i * 2.3)); for (const e of [-1, 1]) p.push(q.x - d.z * (e * w + lech), y, q.z + d.x * (e * w + lech)); if (i < N) { const j = i * 2; id.push(j, j + 1, j + 2, j + 1, j + 3, j + 2); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(id); g.computeVertexNormals(); const me = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); s.add(me); };
      dai(2.5, 0.02, 0xa09878); dai(1.9, 0.03, 0x6f9fb0); dai(1.0, 0.04, 0x8fbccb, 0.2); dai(0.12, 0.05, 0xd4e8ee, -0.6);
      for (let i = 0; i < 46; i++) { const u = hash(i, 301), q = cs.getPoint(u), d = cs.getTangent(u), e = (i % 2 ? 1 : -1) * (2.1 + hash(i, 302) * 0.9), r = 0.16 + hash(i, 303) * 0.34; mesh(new THREE.DodecahedronGeometry(r, 0), m.da, s, [q.x - d.z * e, r * 0.35, q.z + d.x * e], { outline: 0.012, rot: [i, i * 2, 0] }); } }
    const tung = (x, z, sc) => tungDep(s, x, z, sc * 1.05, Math.round(x * 7 + z * 3));
    for (let i = 0; i < 26; i++) { const x = (hash(i, 1) - 0.5) * 70, z = -12 - hash(i, 2) * 50; if (Math.abs(x) < 9 && z > -25) continue; tung(x, z, 1 + hash(i, 3)); }
    for (let i = 0; i < 80; i++) mesh(new THREE.SphereGeometry(0.06, 6, 4), toon([0xf0d060, 0xf08080, 0xffffff][i % 3]), s, [(hash(i, 5) - 0.5) * 30, 0.08, (hash(i, 6) - 0.5) * 20], { cast: false });
    banGhe(s, [-3.6, 0, -4.2], 0, { w: 1.6, d: 0.8, h: 0.75 }); for (const x of [-4.0, -3.2]) ghe(s, [x, 0, -4.9], 0.42, 0); for (const [x, z, c] of [[-6, -6, 0xb02a1a], [-1, -7, 0x2a5aa0], [4, -6.5, 0xb02a1a], [8, -5, 0xd0a030]]) coPhuon(k, s, [x, 0, z], c, 4.5); for (const [x, z] of [[-5.2, -4.6], [-5.6, -4.1]]) chum(s, [x, 0, z], 0.8); gio(s, [-2.6, 0, -4.6]); const leu = (x, z, r, c) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); mesh(new THREE.ConeGeometry(2.0, 1.2, 4, 1, true), toon(c, null, { side: THREE.DoubleSide }), g, [0, 2.6, 0], { rot: [0, Math.PI / 4, 0], outline: 0.01 }); for (const [a, b] of [[-1.3, -1.3], [1.3, -1.3], [-1.3, 1.3], [1.3, 1.3]]) box(g, 0.08, 2.0, 0.08, m.goToi, [a, 1.0, b]); mesh(new THREE.PlaneGeometry(2.6, 1.9), toon(c, null, { side: THREE.DoubleSide }), g, [0, 1.05, -1.3], { cast: false, outline: false }); banGhe(g, [0, 0, -0.4], 0, { w: 1.4, d: 0.6, h: 0.72 }); };
    biaRung(s, -12, 192, 34, 22, 31);
    leu(-9, -8, 0.3, 0xe8e0d0); leu(7, -8.5, -0.3, 0xd8d0e0);
    const giaBK = (x, z, r) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); for (const a of [-0.6, 0.6]) box(g, 0.08, 1.5, 0.08, m.goToi, [a, 0.75, 0]); box(g, 1.4, 0.06, 0.08, m.goToi, [0, 1.3, 0]); box(g, 1.4, 0.06, 0.08, m.goToi, [0, 0.35, 0.12]); for (let i = 0; i < 5; i++) { box(g, 0.025, 1.6, 0.025, m.go, [-0.5 + i * 0.25, 0.85, 0.06], { rot: [0.15, 0, 0], outline: 0.002 }); mesh(new THREE.ConeGeometry(0.035, 0.18, 4), toon(0xb8bcc4), g, [-0.5 + i * 0.25, 1.72, 0.18], { outline: 0.002 }); } };
    giaBK(9.5, -3.5, -1.2); giaBK(-11, -2.5, 1.3);
    for (const [x, z, r] of [[-9.5, -4.2, 0.2], [8.5, -5.5, -0.2]]) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r; s.add(g); box(g, 2.0, 0.06, 0.34, m.go, [0, 0.45, 0], { outline: 0.004 }); for (const a of [-0.85, 0.85]) box(g, 0.08, 0.45, 0.3, m.goToi, [a, 0.22, 0]); }
    for (let i = 0; i < 8; i++) { const x = (hash(i, 91) - 0.5) * 60, z = -14 - hash(i, 92) * 20; if (Math.abs(x) < 10) continue; cay(s, [x, 0, z], 1.6 + hash(i, 93), i + 120); }
    matDat(k, s, 'co', 14, 2); mayTroi(k); nuiXa(k, { lop: [[160, 40, '#7a90a8', 3], [220, 60, '#98a8c0', 5]] });
    return { chanBac: [14, 0, -14], dinh: [NX, NH + 5, NZ] };
  },
  'bac-da'(k, o) { // B15 bậc đá dốc men vách núi, một bên vực mây (bậc i: x = i*0.5, y = i*0.2; rộng z -1..1); cuối bậc x=44 y=17.6 là B16 sân đỉnh
    const m = M(); const s = k.scene; const N = 88;
    for (let i = 0; i < N; i++) { const x = i * 0.5, y = i * 0.2; const c = Math.min(0.9, 0.22 + y); box(s, 0.52, c, 2.2, m.da, [x, y + 0.21 - c / 2, 0], { outline: 0.01, cast: false }); }
    { // mặt vách dưới bậc (phía vực): đá lồi lõm men theo dốc, thay mảng gạch phẳng
      const nx = 150, ny = 44, g = new THREE.PlaneGeometry(1, 1, nx, ny), Q = g.attributes.position, U = g.attributes.uv;
      for (let i = 0; i < Q.count; i++) { const x = -1 + U.getX(i) * 46, v = (1 - U.getY(i)) * 34; const n = nhieu(x * 0.55, v * 0.5, 1.3) + 0.45 * nhieu(x * 1.6, v * 1.5, 4.1); Q.setXYZ(i, x, x * 0.4 - 0.3 - v, 1.0 + Math.min(1, v * 1.2) * (0.06 + 0.1 * v + 0.34 * Math.min(1, v * 0.5) * n)); U.setXY(i, x / 7, -v / 7); }
      g.computeVertexNormals(); const vm = new THREE.Mesh(g, daMat('#7d7568', 0.5, 1)); vm.receiveShadow = true; s.add(vm); const g2 = new THREE.PlaneGeometry(15, 30, 24, 40), W = g2.attributes.position; for (let i = 0; i < W.count; i++) W.setZ(i, 0.5 * nhieu(W.getX(i) * 0.5, W.getY(i) * 0.5, 7) * Math.min(1, (15 - W.getY(i)) * 0.6)); g2.computeVertexNormals(); const vc = new THREE.Mesh(g2, daMat('#7d7568', 0.5, 3)); vc.position.set(0.2, -15.02, 8); vc.rotation.y = Math.PI / 2; s.add(vc); }
    const vach = new THREE.Mesh(new THREE.PlaneGeometry(90, 40, 90, 40), daMat('#6a6458', 0.45, 10)); const P = vach.geometry.attributes.position;
    for (let i = 0; i < P.count; i++) P.setZ(i, (hash(i, 1) - 0.5) * 0.25 + 0.9 * nhieu(P.getX(i) * 0.25, P.getY(i) * 0.3, 0) - 0.3); vach.geometry.computeVertexNormals(); vach.position.set(22, 12, -5.2); vach.rotation.x = -0.04; s.add(vach);
    const suon = new THREE.Mesh(new THREE.BoxGeometry(50, 3, 4.6).toNonIndexed(), toon(0x5c6a3e)); suon.position.set(20.4, 6.4, -3.35); suon.rotation.z = Math.atan(0.4); suon.receiveShadow = true; s.add(suon); // sườn đất cỏ cạnh bậc
    for (let i = 0; i < 14; i++) { const x = hash(i, 4) * 44; const g = new THREE.Group(); g.position.set(x, x * 0.4, -2.7 - hash(i, 6) * 0.9); g.scale.setScalar(0.75 + hash(i, 5) * 0.6); s.add(g); mesh(new THREE.CylinderGeometry(0.1, 0.18, 1.8, 7), m.goToi, g, [0, 0.9, 0]); for (let q = 0; q < 3; q++) mesh(new THREE.ConeGeometry(1.0 - q * 0.25, 1.2, 8), m.laToi, g, [0, 1.6 + q * 0.7, 0], { outline: 0.02 }); } // cây mọc trên sườn đất, cách bậc 1.6 m (không lơ lửng, không che máy)
    mesh(new THREE.PlaneGeometry(30, 30), toon(0x5c6a3e), s, [-14.75, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }); // bãi cỏ chân bậc đá
    const r = rnd(8); const cl = []; for (let i = 0; i < 220; i++) { const x = r() * 90 - 20; cl.push([x, x * 0.4 - 7 - r() * 6, 9 + r() * 40, 6 + r() * 10]); } for (let i = 0; i < 160; i++) { const x = r() * 70 - 12; cl.push([x, x * 0.4 - 15 - r() * 7, 3 + r() * 16, 5 + r() * 8, 0.4]); } // biển mây sâu dưới vực // mây dưới chân bậc, cách máy ≥ 9 m
    k.capNhat.push(t => { for (const [x, y, z, c, d] of cl) k.DUST.emit(V(x + Math.sin(t * 0.1 + z) * 2 + t * 0.3, y, z), c, k.gio === 'hoang-hon' ? [0.86, 0.68, 0.68] : k.gio === 'dem' ? [0.3, 0.35, 0.5] : [0.88, 0.91, 0.95], d || 0.24); });
    const top = new THREE.Group(); top.position.set(N * 0.5 + 6, N * 0.2, 0); s.add(top);
    box(top, 14, 0.4, 16, m.da, [0, -0.2, 0], { outline: 0.02 });
    { const g = new THREE.CylinderGeometry(1, 1.35, 34, 40, 30, true), Q = g.attributes.position; for (let i = 0; i < Q.count; i++) { const a = Math.atan2(Q.getZ(i), Q.getX(i)), y = Q.getY(i), q = Math.hypot(Q.getX(i), Q.getZ(i)), h = Math.pow(Math.pow(Math.abs(Math.cos(a)), 8) + Math.pow(Math.abs(Math.sin(a)), 8), -1 / 8), n = 0.9 * nhieu(Math.cos(a) * 3, y * 0.3, Math.sin(a) * 3) * Math.min(1, (17 - y) * 0.5); Q.setXYZ(i, Math.cos(a) * h * q * 6.9 + Math.cos(a) * n, y, Math.sin(a) * h * q * 7.9 + Math.sin(a) * n); }
      g.computeVertexNormals(); const nn = mesh(g, daMat('#7d7568', 0.4, 5), top, [0, -17.3, 0], { cast: false }); nn.material.side = THREE.DoubleSide; } // núi đá đỡ sân đỉnh (trước là tấm đá lơ lửng) for (const z of [-7.8, 7.8]) box(top, 14, 0.8, 0.2, m.da, [0, 0.4, z]);
    KT.baiLau(top, { vi: [-6.5, 0, 0], huong: 90, gian: 1, rong: 2.8, cao: 4.4, da: true, chu: '恒岳', ngoi: 'luc' }); // cổng đá nhỏ đầu bậc
    KT.dien(top, { vi: [4.2, 0, 0], huong: -90, gian: 5, rg: 1.9, sau: 2, cot: 3.0, nen: 0.35, kep: true, ngoi: 'luc', bien: '恒岳', mo: true, cu: 0.15 }); // điện sân đỉnh (mặt tiền nhìn về đầu bậc −x)
    for (const z of [-7.6, 7.6]) KT.lanCan(top, [[-6.8, 0, z], [6.8, 0, z]]);
    KT.quanTheNui(k, { vi: [150, -10, -120], huong: -50, cao: 110, tang: 5, ten: '恒岳', suong: 0.5 });
    nuiXa(k, { lop: [[120, 30, '#7a8aa0', 3], [170, 50, '#98a8bc', 5]] });
    manSuong(k, s, k.gio === 'hoang-hon' ? [0.86, 0.68, 0.68] : k.gio === 'chieu' ? [0.95, 0.8, 0.66] : k.gio === 'dem' ? [0.3, 0.35, 0.5] : [0.88, 0.91, 0.95], -2);
    for (const [a, d, r, h, y0] of NUI_XA_DINH) KT.phoiCanhXa(k, KT.nuiDa(s, [Math.cos(deg(a)) * d, y0, Math.sin(deg(a)) * d], { r: r * 0.85, h, seed: a + 3, mau: k.gio === 'hoang-hon' ? 0x8c6470 : k.gio === 'chieu' ? 0x93786a : k.gio === 'dem' ? 0x2c3550 : 0x7d8ea0, co: 0x5a7456, n: 5, xa: true }), 0.25); // núi nhô khỏi mây phía vực
    return { dinh: [N * 0.5, N * 0.2, 0] };
  },
  'kiem-linh-cac'(k, o) { // B17 căn nhà thường (PHẢI, cửa mở, giá kiếm trong tối), sân đất, vạch đá 10/5/3 trượng (thu gọn 9 / 4.5 / 2.7 m tới cửa x=5.9)
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(120, 120), m.dat, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    KT.phong(s, { vi: [8, 0, 0], huong: -90, w: 6, d: 4, h: 2.6, cua: 0, cuaSo: [-2, 2], ngoi: 'xam', cu: 0.4, reu: 0.3, nen: 0.25 }); KT.bienHieu(s, '劍靈閣', [5.94, 2.62, 0], { w: 1.5, h: 0.45, rot: -Math.PI / 2 });
    KT.quanTheNui(k, { vi: [160, 0, 70], huong: -111, cao: 95, tang: 5, ten: '恒岳', suong: 0.45 });
    box(s, 1.0, 1.9, 0.1, new THREE.MeshBasicMaterial({ color: 0x0a0806 }), [5.96, 1.25, 0], { rot: [0, Math.PI / 2, 0], outline: false });
    for (let i = 0; i < 9; i++) { const sw = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.9 + hash(i, 1) * 0.4, 0.06), new THREE.MeshBasicMaterial({ color: 0x3a4048 })); sw.position.set(6.6, 1.0 + hash(i, 2) * 0.2, -0.45 + i * 0.11); s.add(sw); }
    k.kiemTrong = V(6.6, 1.2, 0);
    for (const d of [9, 4.5, 2.7]) box(s, 0.12, 0.03, 3.2, toon(0xd8d2c4), [5.9 - d, 0.015, 0], { outline: false, cast: false });
    for (const [x, z] of [[-6, -5], [-8, 4], [12, -6], [12, 6]]) cay(s, [x, 0, z], 1.2, x + z);
    for (let i = 0; i < 26; i++) { const x = -26 + i * 1.9 + hash(i, 61) * 1.2, z = -9.5 - hash(i, 62) * 6; if (i % 3) cay(s, [x, 0, z], 1.1 + hash(i, 63) * 0.7, i + 40); else { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(1.1 + hash(i, 64) * 0.7); s.add(g); mesh(new THREE.CylinderGeometry(0.1, 0.18, 1.8, 7), m.goToi, g, [0, 0.9, 0]); for (let q = 0; q < 3; q++) mesh(new THREE.ConeGeometry(1.0 - q * 0.25, 1.2, 8), m.laToi, g, [0, 1.6 + q * 0.7, 0], { outline: 0.02 }); } } // bìa rừng sau hàng rào: có lớp giữa sân và núi xa
    for (let i = 0; i < 16; i++) { const a = 2.0 + i * 0.16, r = 15 + hash(i, 65) * 5; cay(s, [Math.cos(a) * r - 2, 0, Math.sin(a) * r], 1.1 + hash(i, 66) * 0.6, i + 70); }
    for (const [x, z] of [[9.6, 2.6], [10.2, 2.2], [9.8, -2.6]]) chum(s, [x, 0, z], 0.9); dongCui(s, [9.5, 0, -3.2], 0); coPhuon(k, s, [4.6, 0, 3.4], 0x3a4a6a, 4.0); matDat(k, s, 'dat', 12, 5); mayTroi(k); for (let i = 0; i < 9; i++) { const a = hash(i, 81) * 6.283, r = 7 + hash(i, 82) * 4; daKhoi(s, [Math.cos(a) * r, 0, Math.sin(a) * r * 0.8], 0.25 + hash(i, 83) * 0.5, i + 60, { reu: 0.4 }); } for (let i = 0; i < 12; i++) box(s, 0.9, 0.04, 0.7, daMat('#8a8478', 0.1, 1), [-7 + i * 1.05, 0.02, 0.2 + (i % 2) * 0.05], { outline: false, cast: false }); hangRao(s, [-12, -6.5], [4, -6.5]); hangRao(s, [-12, -6.5], [-12, 4]); nuiXa(k); return { cua: [5.9, 0, 0] };
  },
  'dinh-nui'(k, o) { // B20 đỉnh núi lẻ: đá trọc, tảng đá ngồi (0,0), bụi cây sau lưng (trái-sau), mép vực (x>3 dốc xuống), xa bên PHẢI núi Hằng Nhạc mây phủ
    const m = M(); const s = k.scene;
    const R = o.r || 4.5; const dat = new THREE.Mesh(new THREE.CircleGeometry(R, 24), toon(0x8a8276)); dat.rotation.x = -Math.PI / 2; dat.receiveShadow = true; s.add(dat);
    const vach = new THREE.Mesh(new THREE.CylinderGeometry(R, R + 6, 30, 24, 1, true), toon(0x6a645a)); vach.position.y = -15; s.add(vach);
    mesh(new THREE.DodecahedronGeometry(0.55), toon(0x8a8276), s, [0, 0.2, 0], { scale: [1.2, 0.55, 0.9], outline: 0.02 });
    for (let i = 0; i < 6; i++) mesh(new THREE.DodecahedronGeometry(0.2 + hash(i, 1) * 0.3), toon(0x7a7268), s, [(hash(i, 2) - 0.5) * R * 1.3, 0.1, (hash(i, 3) - 0.5) * R * 1.3], { scale: [1, 0.6, 1], outline: 0.02 });
    for (let i = 0; i < 5; i++) mesh(new THREE.IcosahedronGeometry(0.6 + hash(i, 4) * 0.3, 1), m.laToi, s, [-2.6 + i * 0.45, 0.45, -2.4 - hash(i, 5) * 0.6], { scale: [1, 0.8, 1], outline: 0.02 });
    const nui = (x, z, r, h, c) => KT.phoiCanhXa(k, KT.nuiDa(s, [x, -30, z], { r, h, seed: Math.round(x + z), mau: 0x7c8a8c, co: 0x5e7e5a, n: 6, xa: true }), 0.35); // núi đá tiên sơn nhiều cột (trước: nón)
    nui(80, -40, 30, 110, 0x7a90a0); nui(110, -10, 24, 70, 0x8aa0b0);
    k.capNhat.push(t => { for (let i = 0; i < 80; i++) k.DUST.emit(V(70 + (hash(i, 1) - 0.5) * 60 + t * 0.5, 20 + hash(i, 2) * 40, -40 + (hash(i, 3) - 0.5) * 40), 14, (/dem/.test(k.gio || '') ? [0.35, 0.42, 0.6] : [1, 1, 1]), 0.45); for (let i = 0; i < 90; i++) k.DUST.emit(V((hash(i, 6) - 0.5) * 120, -25 + hash(i, 7) * 12, (hash(i, 8) - 0.5) * 120), 12, (/dem/.test(k.gio || '') ? [0.35, 0.42, 0.6] : [1, 1, 1]), 0.5); });
    { const q = rnd(21), cl = []; for (let i = 0; i < 170; i++) { const g = q() * 6.283, d = 15 + Math.pow(q(), 1.4) * 60; cl.push([Math.cos(g) * d, -3.6 - q() * 4 - d * 0.03, Math.sin(g) * d, 6 + q() * 9 + d * 0.06]); } // biển mây bao quanh đỉnh (trước chỉ là dải xám phẳng)
      const mau = k.gio === 'hoang-hon' ? [0.9, 0.72, 0.68] : k.gio === 'rang-dong' ? [0.88, 0.72, 0.8] : k.gio === 'dem' ? [0.3, 0.35, 0.5] : k.gio === 'trang-dem' ? [0.3, 0.37, 0.55] : [0.93, 0.95, 0.98];
      k.capNhat.push(t => { for (const [x, y, z, c] of cl) k.DUST.emit(V(x + Math.sin(t * 0.08 + z) * 2 + t * 0.25, y, z), c, mau, 0.3); });
      manSuong(k, s, mau, -18);
      const dinh = (x, z, r, h, c) => { const g = KT.nuiDa(s, [x, -16, z], { r: r * 0.8, h, seed: Math.round(x * 3 + z), mau: 0x7e8482, co: 0x5a7c4e, tung: 2 }); for (const [tx, ty, tz, tc] of g.userData.tung || []) tungDep(s, tx, tz, tc, Math.round(tx * 5 + tz)).position.y = ty; }; // cột núi đá có cỏ + tùng trên đỉnh (trước: nón)
      for (const [x, z, r, h] of [[-26, -34, 9, 19], [-9, -46, 12, 23], [12, -52, 10, 20], [-44, -20, 11, 21], [-38, 12, 9, 18], [-20, 38, 10, 20], [14, 40, 12, 22], [32, -42, 9, 20]]) dinh(x, z, r, h, 0x62788a); } // các đỉnh núi nhô khỏi mây, cách 35–55 m
    if (o.dep) { // đỉnh có tùng cổ ở mép, tảng đá ngồi thứ hai (0.25, 1.25), cỏ dại, nền đá loang
      for (const [x, z, c] of [[-3.5, 1.6, 0.95], [-3.9, 3.1, 0.7], [-1.9, -3.9, 1.05], [1.6, -3.9, 0.75]]) tungDep(s, x, z, c, Math.round(x * 7 + z * 13));
      mesh(new THREE.DodecahedronGeometry(0.5), toon(0x8a8276), s, [0.25, 0.16, 1.3], { scale: [1.15, 0.52, 0.95], outline: 0.02 });
      const loang = toon(0x776f64), co = toon(0x5f7a46, null, { side: THREE.DoubleSide }); for (let i = 0; i < 16; i++) mesh(new THREE.CircleGeometry(0.25 + hash(i, 31) * 0.5, 9), loang, s, [(hash(i, 32) - 0.5) * R * 1.6, 0.006 + i * 0.0004, (hash(i, 33) - 0.5) * R * 1.6], { rot: [-Math.PI / 2, 0, hash(i, 34) * 6], scale: [1, 0.55, 1], cast: false });
      for (let i = 0; i < 34; i++) { const a = hash(i, 35) * 6.283, r = 1.5 + hash(i, 36) * (R - 1.8), cx = Math.cos(a) * r, cz = Math.sin(a) * r; for (let j = 0; j < 5; j++) mesh(new THREE.ConeGeometry(0.018, 0.16 + hash(i * 5 + j, 37) * 0.16, 3), co, s, [cx + (hash(i * 5 + j, 38) - 0.5) * 0.18, 0.1, cz + (hash(i * 5 + j, 39) - 0.5) * 0.18], { rot: [(hash(i * 5 + j, 40) - 0.5) * 0.7, 0, (hash(i * 5 + j, 41) - 0.5) * 0.7], cast: false }); }
    }
    mayTroi(k); nuiXa(k, { lop: k.gio === 'rang-dong' ? [[150, 25, '#8a7a9c', 3], [200, 40, '#b898ac', 5]] : [[150, 25, '#7a90a8', 3], [200, 40, '#98a8c0', 5]] }); return {};
  },
  'trong-xe'(k, o) { // B18 trong xe mui vải đêm: ghế gỗ sau, mui vải, đèn lồng nhỏ lắc đầu xe; ngoài tối
    const m = M(); const s = k.scene; const g = new THREE.Group(); s.add(g); k.xeTrong = g;
    box(g, 1.5, 0.08, 2.4, m.goToi, [0, 0.5, 0], { outline: false });
    box(g, 1.4, 0.42, 0.4, m.go, [0, 0.71, -0.9]); box(g, 0.06, 0.5, 2.4, m.go, [0.72, 0.8, 0]); box(g, 0.06, 0.5, 2.4, m.go, [-0.72, 0.8, 0]);
    mesh(new THREE.CylinderGeometry(0.78, 0.78, 2.4, 20, 1, true, -Math.PI / 2, Math.PI), toon(0x6a5a40, null, { side: THREE.DoubleSide }), g, [0, 1.05, 0], { rot: [Math.PI / 2, 0, 0], cast: false });
    const den = new THREE.Group(); den.position.set(0, 1.62, 1.15); g.add(den); mesh(new THREE.SphereGeometry(0.09, 12, 8), new THREE.MeshBasicMaterial({ color: 0xff7a40 }), den, [0, -0.15, 0], { scale: [1, 1.3, 1], cast: false });
    const pl = new THREE.PointLight(0xffa060, 2.5, 5, 1.5); pl.position.set(0, 1.45, 1.1); g.add(pl);
    const vai = toon(0x57482f, null, { side: THREE.DoubleSide }); for (const d of [-1, 1]) { const ge = new THREE.PlaneGeometry(0.34, 1.25, 10, 6), P = ge.attributes.position; for (let i = 0; i < P.count; i++) { const v = (0.625 - P.getY(i)) / 1.25; P.setZ(i, 0.035 * Math.sin(P.getX(i) * 42)); P.setX(i, P.getX(i) * (1 - 0.55 * Math.sin(Math.min(1, v * 1.25) * Math.PI) * 0.8) + d * 0.05 * Math.sin(v * 3)); } ge.computeVertexNormals(); mesh(ge, vai, g, [d * 0.62, 1.32, -1.17], { outline: 0.006, cast: false }); } // rèm vén hai bên cuối xe
    for (const x of [-0.74, 0.74]) box(g, 0.06, 1.3, 0.06, m.go, [x, 1.15, -1.18], { outline: 0.008 }); mesh(new THREE.TorusGeometry(0.77, 0.03, 6, 20, Math.PI), m.go, g, [0, 1.1, -1.18], { cast: false });
    { const dat = mesh(new THREE.PlaneGeometry(160, 160), toon(0x2c3a2e), s, [0, -0.35, -60], { rot: [-Math.PI / 2, 0, 0], cast: false }); dat.receiveShadow = false; mesh(new THREE.PlaneGeometry(2.6, 90), toon(0x54493c), s, [0, -0.33, -46], { rot: [-Math.PI / 2, 0, 0], cast: false });
      const C = []; for (let i = 0; i < 26; i++) { const c = cay(s, [(i % 2 ? 1 : -1) * (3.2 + hash(i, 71) * 9), -0.35, 0], 1 + hash(i, 72) * 0.8, i + 5); C.push([c, hash(i, 73) * 46]); } k.capNhat.push(t => { for (const [c, z0] of C) c.position.z = -3.5 - ((z0 + t * 2.2) % 46); }); nuiXa(k, { lop: [[75, 15, '#3a4468', 3], [115, 26, '#56608a', 6]] }); } // đường làng ban đêm lùi dần sau xe
    k.capNhat.push(t => { den.rotation.z = 0.25 * Math.sin(t * 2.6); den.rotation.x = 0.1 * Math.sin(t * 1.9); g.position.y = 0.012 * Math.abs(Math.sin(t * 5)); const w = den.localToWorld(V(0, -0.15, 0)); k.FX.emit(w, 0.5, [1, 0.5, 0.2], 0.35); });
    return {};
  },
  'rung'(k, o) { // B19 rừng núi hoang: cỏ dại cao, cây rậm, suối, đá
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(200, 200), m.co, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    for (let i = 0; i < 60; i++) { const x = (hash(i, 1) - 0.5) * 40, z = -4 - hash(i, 2) * 30; cay(s, [x, 0, z], 1.2 + hash(i, 3) * 0.9, i); }
    for (let i = 0; i < 18; i++) { const x = (hash(i, 7) - 0.5) * 30, z = 3 + hash(i, 8) * 6; cay(s, [x, 0, z], 1.0 + hash(i, 9) * 0.6, i + 90); }
    { // cỏ dại: lá thon nhọn, cong theo bụi (trước là tấm ván dẹt). o.quang: [[x0,x1,z0,z1],…] khoảng trống cho máy quay/ nhân vật
      const la = new THREE.PlaneGeometry(0.05, 1, 1, 5); la.translate(0, 0.5, 0); const P = la.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i); P.setX(i, P.getX(i) * (1 - y * y * 0.96)); P.setZ(i, 0.38 * y * y); } la.computeVertexNormals();
      const N = 3200, kin = (x, z) => (o.quang || []).some(q => x > q[0] && x < q[1] && z > q[2] && z < q[3]); const t = new THREE.Object3D(), mau = new THREE.Color(); const im = new THREE.InstancedMesh(la, toon(0xffffff, null, { side: THREE.DoubleSide }), N); let n = 0;
      for (let b = 0; b < 400; b++) { const bx = (hash(b, 11) - 0.5) * 26, bz = (hash(b, 12) - 0.5) * 13, cao = (0.45 + hash(b, 13) * 0.75); for (let j = 0; j < 8; j++) { const q = b * 8 + j, x = bx + (hash(q, 21) - 0.5) * 0.5, z = bz + (hash(q, 22) - 0.5) * 0.5; if (kin(x, z)) continue;
        t.position.set(x, 0, z); t.rotation.set(0, hash(q, 23) * 6.283, 0); const h = cao * (0.6 + hash(q, 24) * 0.5); t.scale.set(0.8 + hash(q, 25) * 0.6, h, h); t.updateMatrix(); im.setMatrixAt(n, t.matrix); im.setColorAt(n, mau.setHSL(0.23 + hash(b, 26) * 0.05, 0.38, 0.27 + hash(q, 27) * 0.12)); n++; } }
      im.count = n; im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; s.add(im); }
    if (o.suoi) mesh(new THREE.PlaneGeometry(50, 3), new THREE.MeshBasicMaterial({ color: 0x8ab8d0 }), s, [0, 0.03, 0], { rot: [-Math.PI / 2, 0, 0.1], cast: false });
    nuiXa(k); return {};
  },
  'vach-vuc'(k, o) { // B21 vách đá dựng (mặt phẳng z = 0, nhìn từ z dương), cành cây chĩa ngang, khe hang ở (0, 0, 0), đáy rừng + đá nhọn ở y = -40
    const m = M(); const s = k.scene;
    const vach = new THREE.Mesh(new THREE.PlaneGeometry(60, 90, 100, 150), daMat('#85796a', 0.5, 1)); const P = vach.geometry.attributes.position;
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); const d = Math.hypot(x, y); P.setZ(i, Math.sin(x * 0.3) * 0.6 + Math.min(1, Math.max(0.15, (d - 1) * 0.4)) * (0.75 * nhieu(x * 0.35, y * 0.5, 2.2) + 0.4 * nhieu(x * 1.1, y * 1.4, 5.5)) - (d < 1.2 ? 0.9 * (1 - d / 1.2) : 0)); }  { const U = vach.geometry.attributes.uv; for (let i = 0; i < U.count; i++) U.setXY(i, P.getX(i) / 6, P.getY(i) / 6); }
    vach.geometry.computeVertexNormals(); vach.position.set(0, 0, -0.2); s.add(vach);
    mesh(new THREE.CircleGeometry(0.9, 16), new THREE.MeshBasicMaterial({ color: 0x050403 }), s, [0, 0, -0.35], { scale: [1.2, 0.8, 1], cast: false });
    for (const [x, y, l] of (o.canh || [[1.2, 12, 2.5], [-0.8, 7, 2.2], [0.6, 3, 2.0], [-2.5, 18, 3]])) { const c = mesh(new THREE.CylinderGeometry(0.05, 0.11, l, 6), m.goToi, s, [x, y, l / 2], { rot: [Math.PI / 2, 0, 0], outline: 0.01 }); k.canh = (k.canh || []).concat([[x, y, l]]); mesh(new THREE.IcosahedronGeometry(0.5, 1), m.la, s, [x, y + 0.2, l], { scale: [1, 0.6, 1], outline: 0.01 }); }
    for (let i = 0; i < 46; i++) { const sx = i % 2 ? 1 : -1, x = sx * (3.5 + hash(i, 21) * 15), y = -36 + hash(i, 22) * 72; mesh(new THREE.IcosahedronGeometry(0.35 + hash(i, 23) * 0.5, 1), i % 3 ? m.la : m.laToi, s, [x, y, Math.sin(x * 0.3) * 0.6 + 0.2], { scale: [1.5, 0.55, 0.8], outline: 0.01 }); } // bụi cây bám vách hai bên, chừa lối rơi
    mesh(new THREE.PlaneGeometry(80, 80), daMat('#4c5a34', 1, 10), s, [0, -40, 20], { rot: [-Math.PI / 2, 0, 0], cast: false });
    for (let i = 0; i < 30; i++) daKhoi(s, [(hash(i, 3) - 0.5) * 30, -40, 2 + hash(i, 4) * 20], 0.9 + hash(i, 1) * 1.6, i + 5, { cao: 1.1, reu: 0.6 });
    { const mau = k.gio === 'chieu' ? [0.95, 0.8, 0.66] : k.gio === 'dem' ? [0.3, 0.35, 0.5] : [0.9, 0.93, 0.96]; manSuong(k, s, mau, -26); // nhìn ra ngoài vực: núi đối diện nhô khỏi mây (trước là nền phẳng)
      const q = rnd(33), cl = []; for (let i = 0; i < 90; i++) cl.push([(q() - 0.5) * 110, -22 - q() * 12, 24 + q() * 60, 8 + q() * 12]); k.capNhat.push(t => { for (const [x, y, z, c] of cl) k.DUST.emit(V(x + Math.sin(t * 0.1 + z) * 2, y, z), c, mau, 0.28); });
      for (const [x, z, r, h] of [[-34, 52, 13, 40], [-12, 66, 16, 50], [14, 58, 12, 36], [38, 50, 14, 44], [-58, 34, 12, 38], [60, 30, 12, 40]]) KT.nuiDa(s, [x, -42, z], { r: r * 0.85, h, seed: x * 3 + z, mau: k.gio === 'chieu' ? 0x8a7468 : 0x6c7d8a, co: 0x5a7450, n: 5, xa: true }); } // cột đá tiên sơn (trước: nón)
    nuiXa(k); return {};
  },
  'hang'(k, o) { // B22 hang ~4x3 m cao 2.5: miệng hang TRÁI (x=-2), phong nhãn ở vách PHẢI-sau (1.8, 1.2, -1.3), đầy xương, góc an toàn trái-trước
    const s = k.scene; const SX = 1.25, SY = 0.75, C0 = V(0.3, 1.1, 0), R0 = 2.8;
    // vách: cầu úp ngược, đẩy lồi lõm theo nhiễu 2 tầng; hốc sâu tối màu (màu đỉnh), miệng hang giữ thoáng
    const geo = new THREE.SphereGeometry(R0, 72, 44); const P = geo.attributes.position; const col = [];
    for (let i = 0; i < P.count; i++) { const d = V(P.getX(i), P.getY(i), P.getZ(i)).normalize(); let n = 0.6 * nhieu(d.x * 2, d.y * 2, d.z * 2, 1.4) + 0.4 * nhieu(d.x * 5 + 3, d.y * 5, d.z * 5, 1.3);
      let f = 1 + 0.15 * n; if (d.x < -0.72 && Math.abs(d.y) < 0.45) f = Math.max(f, 1.06); if (d.y < -0.2) f = 1 + 0.05 * n;
      P.setXYZ(i, d.x * R0 * f, d.y * R0 * f, d.z * R0 * f); const c = 0.62 + 0.38 * clamp(0.5 + n * 0.9, 0, 1) - (d.y > 0.5 ? 0.1 : 0); col.push(c, c * 0.97, c * 0.92); }
    geo.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); geo.computeVertexNormals();
    const vach = new THREE.Mesh(geo, daMat('#6a6256', 0.35, 4, { side: THREE.BackSide, vertexColors: true })); vach.scale.set(SX, SY, 1.0); vach.position.copy(C0); vach.receiveShadow = true; s.add(vach);
    // sàn: đất đá gồ ghề, dâng lên sát chân vách
    const sg = new THREE.PlaneGeometry(8, 7, 64, 56); sg.rotateX(-Math.PI / 2); const SP = sg.attributes.position;
    for (let i = 0; i < SP.count; i++) { const x = SP.getX(i), z = SP.getZ(i); const e = Math.pow((x - 0.3) / 3.3, 2) + Math.pow(z / 2.6, 2); SP.setY(i, 0.025 * nhieu(x * 3, 0, z * 3) + Math.max(0, e - 0.72) * 1.4); }
    sg.computeVertexNormals(); const san = new THREE.Mesh(sg, daMat('#6b6152', 0.15, 5)); san.receiveShadow = true; s.add(san);
    for (let i = 0; i < 14; i++) { const a = hash(i, 21) * 6.283, r = 2.0 + hash(i, 22) * 0.8; const x = 0.3 + Math.cos(a) * r * 1.2, z = Math.sin(a) * r * 0.9; if (x < -1.9 && Math.abs(z - 0.3) < 1.0) continue; daKhoi(s, [x, 0, z], 0.18 + hash(i, 23) * 0.35, i + 5, { reu: 0.2 }); }
    for (let i = 0; i < 22; i++) daKhoi(s, [(hash(i, 31) - 0.4) * 4, 0, (hash(i, 32) - 0.5) * 3], 0.03 + hash(i, 33) * 0.05, i + 40, { reu: 0 });
    // nhũ đá trên trần, măng đá sát vách
    const mn = daMat('#8c8272', 0, 1);
    for (let i = 0; i < 26; i++) { const x = -1.6 + hash(i, 41) * 4.2, z = (hash(i, 42) - 0.5) * 3.4; const e = Math.pow((x - 0.3) / (R0 * SX), 2) + Math.pow(z / R0, 2); if (e > 0.8) continue; const y = C0.y + R0 * SY * Math.sqrt(1 - e) - 0.12; const dai = 0.15 + hash(i, 43) * 0.55 * (e < 0.25 ? 0.6 : 1); nhuDa(s, [x, y, z], dai, 0.04 + hash(i, 44) * 0.06, true, mn); }
    for (let i = 0; i < 10; i++) { const a = hash(i, 51) * 6.283; const x = 0.3 + Math.cos(a) * 2.9, z = Math.sin(a) * 2.1; if (x < -1.8) continue; nhuDa(s, [x, 0.1, z], 0.25 + hash(i, 52) * 0.5, 0.06 + hash(i, 53) * 0.06, false, mn); }
    // miệng hang: hang nằm giữa vách dựng → nhìn ra trời, các lớp núi xa mờ dần trong sương, biển mây phía dưới (không có mặt đất)
    const mieng = canvasTex(256, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, o.dem ? '#1a2440' : '#8fb4d6'); gr.addColorStop(0.6, o.dem ? '#24304c' : '#dbe5ea'); gr.addColorStop(1, o.dem ? '#1c2740' : '#cfdbe2'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      const lop = o.dem ? ['#202c48', '#1a243c', '#141c30'] : ['#a9bfd0', '#86a3b6', '#62838f'];
      lop.forEach((m, j) => { g.fillStyle = m; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += 4) g.lineTo(x, h * (0.56 + j * 0.1) - Math.abs(Math.sin(x * (0.021 + j * 0.006) + j * 2.1)) * h * (0.16 - j * 0.03) - Math.sin(x * 0.11 + j) * 2.5); g.lineTo(w, h); g.fill(); });
      const may = g.createLinearGradient(0, h * 0.7, 0, h); may.addColorStop(0, o.dem ? 'rgba(40,52,80,0)' : 'rgba(225,233,238,0)'); may.addColorStop(0.7, o.dem ? 'rgba(40,52,80,0.9)' : 'rgba(225,233,238,0.92)'); g.fillStyle = may; g.fillRect(0, h * 0.7, w, h * 0.3); });
    mesh(new THREE.CircleGeometry(1.0, 24), new THREE.MeshBasicMaterial({ map: mieng, fog: false }), s, [-3.15, 1.1, 0.3], { rot: [0, Math.PI / 2, 0], scale: [1, 0.85, 1], cast: false, outline: false });
    const sun = new THREE.SpotLight(o.dem ? 0x7a90c0 : 0xfff0d0, o.dem ? 3 : 14, 9, 0.5, 0.6, 1.2); sun.position.set(-2.9, 1.9, 0.4); sun.target.position.set(o.nang ?? 0.4, 0, 0.3); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -0.002; sun.shadow.normalBias = 0.04; s.add(sun); s.add(sun.target); k.nangHang = sun;
    if (!o.dem) tiaSang(k, [-2.95, 1.55, 0.3], [o.nang ?? 0.4, 0.02, 0.3], 0.45, 1.1, { manh: 0.16, bui: 70 });
    const doi = new THREE.PointLight(0x9ab0d0, o.dem ? 0.4 : 0.9, 7, 1.6); doi.position.set(1.8, 1.6, 1.2); s.add(doi); // ánh dội lạnh phía trong → có chiều sâu
    // phong nhãn: lỗ đen + viền đá xoáy
    mesh(new THREE.CircleGeometry(0.12, 16), new THREE.MeshBasicMaterial({ color: 0x000000 }), s, [3.05, 1.2, -1.5], { rot: [0, -1.0, 0], cast: false, outline: false });
    mesh(new THREE.TorusGeometry(0.16, 0.05, 8, 20), daMat('#4a443c', 0, 1), s, [3.04, 1.2, -1.49], { rot: [0, -1.0, 0], outline: 0.004 });
    k.phongNhan = V(3.05, 1.2, -1.5);
    k.xuong = baiXuong(s, 46, [[-1.2, 2.6], [-1.3, 1.2]], 3);
    k.capNhat.push(t => { for (let i = 0; i < 40; i++) { const p = V(-1.5 + hash(i, 61) * 4, 0.3 + ((t * 0.05 + hash(i, 62)) % 1) * 2, (hash(i, 63) - 0.5) * 3); k.DUST.emit(p, 0.02, [0.9, 0.85, 0.75], 0.25); } });
    return {};
  },
  // 'dai-dien' (B25/ B47 đại điện): chuyển sang engine/boicanh3.js (kiến trúc tông môn)
  'hnp-khu'(k, o) { // B26–B28 khu nhà Hằng Nhạc: lối đá giữa các nhà ngói (dọc trục x, "bắc" = +x = PHẢI), Tạp Vụ Xứ (-6, -4), dãy chum (-6..-2, -1.8), dãy nhà ký danh thấp (6..16, -4)
    const m = M(); const s = k.scene;
    biaRung(s, 0, 360, 46, 30, 51, [0, 0]);
    mesh(new THREE.PlaneGeometry(160, 160), m.dat, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    { const t = KT.texLat('#c4bcaa', 1).clone(); t.needsUpdate = true; t.repeat.set(20, 0.8); mesh(new THREE.PlaneGeometry(60, 2.4), new THREE.MeshStandardMaterial({ color: 0xa8a090, map: t, roughness: 0.95 }), s, [4, 0.01, 0], { rot: [-Math.PI / 2, 0, 0], cast: false }).receiveShadow = true; for (const z of [-1.27, 1.27]) box(s, 60, 0.08, 0.16, KT.mT(0x8a8478, 'da'), [4, 0.04, z], { outline: false, cast: false }); } // lối đá phiến lát thật + viền đá bó vỉa (trước: dải vân canvas)
    KT.phong(s, { vi: [-6, 0, -4.2], w: 6, d: 4, h: 2.8, mo: true, cuaSo: [-2, 2], ngoi: 'xam', cu: 0.25, nen: 0.2 }); KT.bienHieu(s, '雜務處', [-6, 2.75, -2.1], { w: 1.7, h: 0.55 });
    if (o.chum !== false) for (let i = 0; i < 10; i++) { const x = -8.2 + i * 0.75; mesh(new THREE.CylinderGeometry(0.32, 0.26, 0.75, 14), toon(0x6a4a34), s, [x, 0.375, -1.7], { outline: true }); } // o.chum=false: dọn dãy chum trước hiên Tạp Vụ Xứ (cảnh VL ngồi ghế trên hiên)
    if (o.don_ganh) { box(s, 1.6, 0.05, 0.05, m.goSang, [-0.2, 0.75, -1.6], { rot: [0, 0, -0.45] }); for (const x of [-0.7, 0.3]) mesh(new THREE.CylinderGeometry(0.16, 0.14, 0.3, 12), m.go, s, [x, 0.15, -1.5], { outline: 0.008 }); }
    for (let i = 0; i < 5; i++) KT.phong(s, { vi: [6 + i * 3.4, 0, -4.0], w: 3.2, d: 3, h: 2.1, cuaSo: [0.8], lift: 0.15, mai: 0.9, ngoi: 'xam', cu: 0.35, nen: 0.2 });
    for (const [x, z, r] of [[-14, 5, 180], [-4, 6, 180], [8, 6, 180], [18, 5, 180]]) { if (o.nhaNam === false && x === -4) continue; KT.phong(s, { vi: [x, 0, z], huong: r, w: 6, d: 3.5, ngoi: 'luc', cu: 0.15, nen: 0.25 }); }
    KT.quanTheNui(k, { vi: [175, 0, -50], huong: -74, cao: 95, tang: 5, ten: '恒岳', suong: 0.42 }); // núi chính Hằng Nhạc phía bắc (+x): quần thể điện nhiều tầng trong mây // o.nhaNam=false: bỏ dãy nhà phía nam sân Tạp Vụ Xứ để đặt máy trong sân
    for (const [x, z] of [[2, -6], [-10, -7], [22, -7]]) cay(s, [x, 0, z], 1.3, x);
    for (const [x, z, c] of [[-2.5, -3, 0x2a5aa0], [5, 2.2, 0x2a5aa0], [14, 2.2, 0xd0a030]]) coPhuon(k, s, [x, 0, z], c, 4.2); denCot(k, s, [1.5, 0, 1.6]); denCot(k, s, [11, 0, -2.2]); for (const x of [-3.4, -2.8]) gio(s, [x, 0, -2.2]); dongCui(s, [-9.6, 0, -2.4], 0); chauCay(s, [4.6, 0, -2.6]); matDat(k, s, 'dat', 14, 6); mayTroi(k); nuiXa(k, { lop: [[120, 40, '#7a8aa0', 3], [170, 60, '#98a8bc', 5]] }); return {};
  },
  'lo-ren'(k, o) { // hồi tưởng: lò rèn nhỏ huyện thành
    const m = M(); const s = k.scene; mesh(new THREE.PlaneGeometry(30, 30), m.dat, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    nha(s, { vi: [0, 0, -3], w: 6, d: 3, h: 2.6 }); box(s, 1.2, 1.0, 1.0, toon(0x5a4a40), [-1.6, 0.5, -0.6]); box(s, 0.6, 0.5, 0.35, toon(0x3a3a3a), [0.8, 0.55, -0.4]); box(s, 0.3, 0.6, 0.3, m.goToi, [0.8, 0.15, -0.4]);
    const pl = new THREE.PointLight(0xff6a20, 4, 6, 1.5); pl.position.set(-1.6, 1.2, -0.3); s.add(pl); k.capNhat.push(t => { pl.intensity = 3.5 + Math.sin(t * 11) * 0.6; for (let i = 0; i < 20; i++) k.FX.emit(V(-1.6 + (hash(i, 1) - 0.5) * 0.6, 1.05 + ((t * 0.8 + hash(i, 2)) % 1) * 0.6, -0.6 + (hash(i, 3) - 0.5) * 0.5), 0.12, [1, 0.5, 0.15], 0.7); });
    return {};
  },
  'day-vuc'(k, o) { // B23 đáy vực: rừng tối, đá lởm chởm phủ rêu, cành gãy, khoảng trống giữa (0,0); vách vực phía z âm
    const m = M(); const s = k.scene;
    const dat = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#4a4634'; g.fillRect(0, 0, w, h); const r = rnd(12); for (let i = 0; i < 1400; i++) { const c = [[92, 70, 40], [70, 85, 40], [110, 90, 55], [40, 36, 28]][i % 4]; g.fillStyle = `rgba(${c},${0.25 + r() * 0.4})`; g.save(); g.translate(r() * w, r() * h); g.rotate(r() * 6); g.beginPath(); g.ellipse(0, 0, 3 + r() * 7, 1.5 + r() * 3, 0, 0, 6.3); g.fill(); g.restore(); } });
    dat.wrapS = dat.wrapT = THREE.RepeatWrapping; dat.repeat.set(30, 30); mesh(new THREE.PlaneGeometry(120, 120), toon(0xffffff, dat), s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    const vach = new THREE.Mesh(new THREE.PlaneGeometry(60, 60, 60, 60), daMat('#5a5448', 0.5, 8)); const P = vach.geometry.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, 1.6 * nhieu(P.getX(i) * 0.3, P.getY(i) * 0.3, 0) + (hash(i, 1) - 0.5) * 0.3); vach.geometry.computeVertexNormals(); vach.position.set(0, 30, -4); s.add(vach);
    biaRung(s, 15, 165, 20, 13, 91); biaRung(s, 5, 175, 26, 21, 92); // rừng phía đối diện vách, che chân trời trống
    for (let i = 0; i < 40; i++) { const x = (hash(i, 2) - 0.5) * 16, z = -3 + hash(i, 3) * 10; if (Math.hypot(x, z - 0.5) < 1.6) continue; daKhoi(s, [x, 0, z], 0.2 + hash(i, 4) * 0.55, i + 9, { reu: 0.8, cao: 0.9 + hash(i, 5) * 0.6 }); }
    const vo = toon(0x3e2e20); for (let i = 0; i < 6; i++) { const x = (hash(i, 9) - 0.5) * 8, z = (hash(i, 10) - 0.5) * 6; if (Math.hypot(x, z - 0.5) < 1.8) continue; const g = new THREE.Group(); g.position.set(x, 0.1, z); g.rotation.y = hash(i, 11) * 6; s.add(g);
      mesh(new THREE.CylinderGeometry(0.09, 0.12, 1.4 + hash(i, 8), 8), vo, g, [0, 0, 0], { rot: [0, 0, Math.PI / 2], outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.03, 0.05, 0.5, 5), vo, g, [0.3, 0.15, 0.05], { rot: [0.3, 0, 0.9], outline: 0.004 }); }
    const la = toon(0x3f6a2c, null, { side: THREE.DoubleSide }), la2 = toon(0x557a34, null, { side: THREE.DoubleSide });
    for (let i = 0; i < 60; i++) { const x = (hash(i, 71) - 0.5) * 14, z = -2.5 + hash(i, 72) * 9; if (Math.hypot(x, z - 0.5) < 1.5) continue; const g = new THREE.Group(); g.position.set(x, 0, z); s.add(g);
      for (let q = 0; q < 6; q++) { const f = mesh(new THREE.PlaneGeometry(0.12, 0.55), q % 2 ? la : la2, g, [0, 0.22, 0], { cast: false, outline: false }); f.rotation.set(-0.9 + hash(i, q) * 0.3, q * 1.05, 0); f.translateY(0.15); } }
    for (let i = 0; i < 30; i++) cay(s, [(hash(i, 12) - 0.5) * 40, 0, -2 + hash(i, 13) * 24 * (hash(i, 14) > 0.5 ? 1 : -0.3)], 1.3 + hash(i, 15), i + 40);
    return {};
  },
  'cong-nui'(k, o) { // màn nhá tập sau: bậc đá dẫn lên mây, cổng núi mờ sương
    const m = M(); const s = k.scene;
    mesh(new THREE.PlaneGeometry(200, 200), m.co, s, [0, 0, 0], { rot: [-Math.PI / 2, 0, 0], cast: false });
    for (let i = 0; i < 60; i++) box(s, 3.2, 0.2, 0.6, m.da, [Math.sin(i * 0.08) * 1.5, 0.1 + i * 0.2, -i * 0.55], { outline: 0.01 });
    const cg = new THREE.Group(); cg.position.set(Math.sin(60 * 0.08) * 1.5, 12, -33); s.add(cg);
    KT.baiLau(cg, { vi: [0, 0, 0], rong: 9.6, cao: 7.5, chu: '恒岳派', ngoi: 'luc' }); KT.quanTheNui(k, { vi: [0, 0, -160], cao: 110, tang: 5, ten: '恒岳', suong: 0.55 });
    for (let i = 0; i < 10; i++) cay(s, [(i % 2 ? 5 : -5) + (hash(i, 1) - 0.5) * 3, i * 1.1, -i * 3.2], 1.2 + hash(i, 2) * 0.5, i);
    nuiXa(k, { lop: [[60, 40, '#7a8a9a', 3], [100, 60, '#9aa8b5', 5], [160, 80, '#b8c2cc', 7]] });
    k.capNhat.push(t => { for (let i = 0; i < 70; i++) { const x = (hash(i, 1) - 0.5) * 30, z = -hash(i, 2) * 40, y = 2 + hash(i, 3) * 14; k.DUST.emit(V(x + Math.sin(t * 0.2 + i) * 2, y, z), 5 + hash(i, 4) * 6, [0.92, 0.94, 0.96], 0.22); } });
    return {};
  },
};
export { nguoiDon, denLong, cay, nha, maiCong, hangRao };

// bạch hổ tự dựng (khối + khớp), trạng thái theo thời gian: o.rinh [t0,t1], o.gam t, o.vo [t0,t1, tu, den]
export function bachHo(k, o) {
  const g = new THREE.Group(); k.scene.add(g); const trang = toon(0xf0ece4), soc = toon(0x2a2624), hong = toon(0xd08080);
  const than = mesh(new THREE.CapsuleGeometry(0.42, 1.1, 8, 16), trang, g, [0, 0.95, 0], { rot: [Math.PI / 2, 0, 0], outline: 0.02 });
  for (let i = 0; i < 6; i++) mesh(new THREE.TorusGeometry(0.43, 0.035, 6, 20, Math.PI), soc, g, [0, 0.98, -0.55 + i * 0.22], { rot: [0, Math.PI / 2, 0] });
  const dau = new THREE.Group(); dau.position.set(0, 1.15, 0.85); g.add(dau);
  mesh(new THREE.SphereGeometry(0.36, 16, 12), trang, dau, [0, 0, 0.1], { scale: [1, 0.9, 1.05], outline: 0.02 }); mesh(new THREE.SphereGeometry(0.22, 12, 10), trang, dau, [0, -0.1, 0.38], { scale: [1.1, 0.75, 0.9], outline: 0.015 });
  const ham = new THREE.Group(); ham.position.set(0, -0.18, 0.3); dau.add(ham); mesh(new THREE.SphereGeometry(0.18, 10, 8), trang, ham, [0, -0.02, 0.12], { scale: [1.0, 0.5, 1.1] }); mesh(new THREE.BoxGeometry(0.22, 0.02, 0.2), hong, ham, [0, 0.04, 0.1]);
  for (const sx of [-1, 1]) { mesh(new THREE.ConeGeometry(0.02, 0.09, 5), trang, ham, [sx * 0.07, 0.07, 0.2], { rot: [Math.PI, 0, 0] }); mesh(new THREE.ConeGeometry(0.1, 0.16, 6), trang, dau, [sx * 0.2, 0.3, 0.02], { outline: 0.01 });
    const mat = mesh(new THREE.SphereGeometry(0.055, 8, 6), new THREE.MeshBasicMaterial({ color: 0xff2010 }), dau, [sx * 0.13, 0.08, 0.38]); (g.userData.mat = g.userData.mat || []).push(mat);
    for (let q = 0; q < 3; q++) mesh(new THREE.BoxGeometry(0.03, 0.012, 0.16), soc, dau, [sx * (0.05 + q * 0.07), 0.2 - q * 0.03, 0.28 - q * 0.04], { rot: [0.5, sx * 0.5, 0], cast: false }); }
  const chan = []; for (const [x, z] of [[-0.25, 0.55], [0.25, 0.55], [-0.25, -0.55], [0.25, -0.55]]) { const c = new THREE.Group(); c.position.set(x, 0.85, z); g.add(c); chan.push(c); mesh(new THREE.CylinderGeometry(0.13, 0.1, 0.85, 8), trang, c, [0, -0.42, 0], { outline: 0.015 }); mesh(new THREE.SphereGeometry(0.13, 8, 6), trang, c, [0, -0.85, 0.05], { scale: [1, 0.6, 1.3] }); }
  const duoi = mesh(new THREE.CylinderGeometry(0.05, 0.08, 1.0, 6), trang, g, [0, 1.2, -1.2], { rot: [-0.9, 0, 0], outline: 0.01 });
  k.capNhat.push(t => {
    const P = V3(o.vi || [0, 0, 0]); let h = deg(o.huong || 0); let y = 0, crouch = 0, open = 0;
    const [r0, r1] = o.rinh || [-1, -1]; if (t >= r0 && t <= r1) { const u = (t - r0) / (r1 - r0); P.add(V(Math.sin(h), 0, Math.cos(h)).multiplyScalar(u * (o.buoc || 1.2))); chan.forEach((c, i) => c.rotation.x = 0.3 * Math.sin(t * 4 + (i % 2 ? Math.PI : 0) + (i > 1 ? 0.5 : 0))); crouch = 0.15; }
    if (o.gam != null && t >= o.gam && t < o.gam + 0.8) { open = Math.sin(Math.PI * (t - o.gam) / 0.8); crouch = 0.25; }
    if (o.vo && t >= o.vo[0]) { const u = Math.min(1, (t - o.vo[0]) / (o.vo[1] - o.vo[0])); P.copy(V3(o.vo[2]).lerp(V3(o.vo[3]), u)); y = 1.0 * Math.sin(Math.PI * u); chan.forEach((c, i) => c.rotation.x = (i < 2 ? -1 : 1) * 0.8 * Math.sin(Math.PI * u)); open = 0.8; }
    g.position.copy(P); g.position.y += y - crouch; g.rotation.y = h; ham.rotation.x = 0.7 * open; dau.rotation.x = -0.2 * open + 0.15 * crouch; duoi.rotation.z = 0.3 * Math.sin(t * 2);
    for (const e of g.userData.mat || []) { const w = e.getWorldPosition(V()); k.FX.emit(w, 0.14, [1, 0.12, 0.05], 0.9); }
    if (o.dai && open < 0.1) k.FX.emit(dau.localToWorld(V(0, -0.35, 0.45)), 0.02, [0.9, 0.9, 1], 0.4);
  });
  return g;
}
