// Đạo cụ TRẠI (phim-my-thuat 02/01/2027, backlog N12 v06): lều vải mái chữ A có cột/ nếp võng/ cửa vén/ dây néo; xe tiêu gỗ 2 bánh nan có càng, thùng ván, hàng phủ bạt buộc dây, cờ tiêu.
// Dùng: leuVai(s, [x, 0, z], gocY, { mau, dai, rong, cao, hat }) · xeTieu(s, [x, 0, z], gocY, { bat, co, hat, cang })
import { THREE, V, hash, toon, mesh, box, canvasTex } from './core.js';

const _vai = {};
function vaiTex(mau = '#d9ceb2', hat = 1) {
  const k = mau + hat; if (_vai[k]) return _vai[k];
  return (_vai[k] = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = mau; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 1400; i++) { const r = hash(i, hat), q = hash(i, hat + 1); g.fillStyle = `rgba(${r > 0.5 ? '255,250,235' : '90,75,55'},${0.04 + q * 0.06})`; g.fillRect(hash(i, hat + 2) * w, hash(i, hat + 3) * h, 1 + q * 3, 1); } // thớ vải
    g.strokeStyle = 'rgba(80,65,45,0.35)'; g.lineWidth = 2; for (let x = 0; x <= w; x += w / 4) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } // đường may nối khổ
    const gr = g.createLinearGradient(0, h * 0.62, 0, h); gr.addColorStop(0, 'rgba(70,55,35,0)'); gr.addColorStop(1, 'rgba(70,55,35,0.3)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); // bẩn đất ở chân
    for (let i = 0; i < 3; i++) { g.fillStyle = 'rgba(120,100,70,0.35)'; g.fillRect(hash(i, hat + 9) * w * 0.8, h * (0.2 + hash(i, hat + 8) * 0.5), 18 + hash(i, 7) * 20, 14 + hash(i, 6) * 14); } // miếng vá
  }));
}
// mái nghiêng: lưới (dài × dốc), võng giữa hai cột, nếp gấp dọc dốc
function maiGeo(dai, doc, sag, hat, sd) {
  const g = new THREE.PlaneGeometry(dai, doc, 28, 8); const P = g.attributes.position;
  for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); const u = x / dai + 0.5, v = 0.5 - y / doc; // v: 0 nóc → 1 chân
    const vong = sag * Math.sin(Math.PI * u) * Math.sin(Math.PI * Math.min(1, v * 1.4)); const nep = 0; // nếp gấp làm dải tối toon loang → chỉ giữ võng; nếp thấy qua đường may trên vân vải
    P.setZ(i, -sd * (vong + nep)); } // võng vào trong lều
  g.computeVertexNormals(); return g;
}
export function leuVai(s, pos, gocY = 0, o = {}) {
  const dai = o.dai ?? 2.6, rong = o.rong ?? 2.3, cao = o.cao ?? 1.75, hat = o.hat ?? Math.round(pos[0] * 7 + pos[2] * 3);
  const g = new THREE.Group(); g.position.set(pos[0], pos[1] || 0, pos[2]); g.rotation.y = gocY; s.add(g);
  const tex = vaiTex(o.mau || ['#d9ceb2', '#cfc3a4', '#c9c0ae'][Math.abs(hat) % 3], Math.abs(hat) % 7 + 1);
  const mVai = toon(0xffffff, tex, { side: THREE.DoubleSide }), mVaiT = toon(0xb8ad92, tex, { side: THREE.DoubleSide });
  const nua = rong / 2, doc = Math.hypot(nua, cao), a = Math.atan2(cao, nua);
  for (const sd of [1, -1]) { // hai mái
    const m = mesh(maiGeo(dai, doc, 0.07, hat + sd, sd), mVai, g, [0, cao / 2, sd * nua / 2], { outline: false }); /* tấm mỏng 2 mặt: viền mực vỏ ngược dẫm độ sâu với mái → mảng đen loang */ m.rotation.x = -sd * (Math.PI / 2 - a); m.receiveShadow = false;
  }
  // vách sau kín, cửa trước hai vạt vén sang hai bên (lộ trong lều tối)
  const tam = (pts) => { const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(pts.flat(), 3)); ge.computeVertexNormals(); return ge; };
  mesh(tam([[-dai / 2, 0, -nua], [-dai / 2, 0, nua], [-dai / 2, cao, 0]]), mVaiT, g, [0, 0, 0], { outline: false });
  mesh(tam([[dai / 2 - 0.35, 0, -nua * 0.82], [dai / 2 - 0.35, 0, nua * 0.82], [dai / 2 - 0.35, cao * 0.95, 0]]), toon(0x1c1812, null, { side: THREE.DoubleSide }), g, [0, 0, 0], { outline: false }); // bóng trong lều
  for (const sd of [1, -1]) mesh(tam([[dai / 2, cao, 0], [dai / 2, 0, sd * nua], [dai / 2 + 0.28, 0.02, sd * nua * 0.35]]), mVaiT, g, [0, 0, 0], { outline: false }); // vạt cửa vén
  const go = toon(0x5a3e26);
  for (const x of [-dai / 2, dai / 2]) box(g, 0.06, cao + 0.18, 0.06, go, [x, (cao + 0.18) / 2, 0], { outline: 0.003 }); // cột
  const nc = mesh(new THREE.CylinderGeometry(0.03, 0.03, dai + 0.2, 6), go, g, [0, cao + 0.02, 0], { outline: 0.003 }); nc.rotation.z = Math.PI / 2; // xà nóc
  const day = toon(0x8a7a5a); // dây néo + cọc
  for (const x of [-dai / 2 - 0.05, dai / 2 + 0.05]) { const sx = Math.sign(x); const A = V(x, cao + 0.1, 0), B = V(x + sx * 1.0, 0.02, 0); const d = B.clone().sub(A), L = d.length();
    const m = mesh(new THREE.CylinderGeometry(0.008, 0.008, L, 4), day, g, [(A.x + B.x) / 2, (A.y + B.y) / 2, 0], { outline: false }); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize());
    box(g, 0.04, 0.18, 0.04, go, [B.x, 0.07, 0], { outline: false }); }
  for (const x of [-dai / 2 + 0.3, 0, dai / 2 - 0.3]) for (const sd of [1, -1]) box(g, 0.035, 0.12, 0.035, go, [x, 0.05, sd * (nua + 0.12)], { outline: false }); // cọc chân mái
  return g;
}

// bánh xe nan: vành + moay-ơ + nan
function banhXe(g, r, pos, mat, matT) {
  const w = new THREE.Group(); w.position.set(...pos); g.add(w);
  const vanh = mesh(new THREE.TorusGeometry(r - 0.035, 0.04, 6, 24), matT, w, [0, 0, 0], { outline: 0.003 }); vanh.rotation.y = Math.PI / 2;
  const mo = mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.16, 10), matT, w, [0, 0, 0], { outline: 0.003 }); mo.rotation.z = Math.PI / 2;
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const n = mesh(new THREE.BoxGeometry(0.03, r - 0.1, 0.03), mat, w, [0, Math.cos(a) * (r - 0.05) / 2, Math.sin(a) * (r - 0.05) / 2], { outline: false }); n.rotation.x = -a; }
  return w;
}
const _van = {};
function vanTex(mau, hat) { const k = mau + hat; if (_van[k]) return _van[k];
  return (_van[k] = canvasTex(256, 128, (g, w, h) => { g.fillStyle = mau; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += h / 5) { g.fillStyle = 'rgba(30,18,8,0.55)'; g.fillRect(0, y, w, 2); }
    for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(${hash(i, hat) > 0.5 ? '40,25,12' : '150,110,70'},0.25)`; g.beginPath(); const y = hash(i, hat + 1) * h; g.moveTo(hash(i, hat + 2) * w, y); g.lineTo(hash(i, hat + 2) * w + 20 + hash(i, 4) * 50, y + (hash(i, 5) - 0.5) * 2); g.stroke(); } })); }
export function xeTieu(s, pos, gocY = 0, o = {}) {
  const hat = o.hat ?? Math.round(pos[0] * 5 + pos[2] * 11);
  const g = new THREE.Group(); g.position.set(pos[0], pos[1] || 0, pos[2]); g.rotation.y = gocY; s.add(g);
  const mGo = toon(0xffffff, vanTex('#7a5534', Math.abs(hat) % 5 + 1)), mGoT = toon(0x3e2a18), mGoS = toon(0x5c3e24);
  const R = 0.52, san = R + 0.06;
  box(g, 1.2, 0.08, 2.0, mGo, [0, san, 0]); // sàn xe
  for (const sd of [1, -1]) { box(g, 0.06, 0.34, 2.0, mGo, [sd * 0.58, san + 0.2, 0]); box(g, 1.16, 0.34, 0.06, mGo, [0, san + 0.2, sd * 0.98]); } // thành ván
  for (const [x, z] of [[0.58, 1], [-0.58, 1], [0.58, -1], [-0.58, -1], [0.58, 0], [-0.58, 0]]) box(g, 0.08, 0.46, 0.08, mGoT, [x, san + 0.22, z], { outline: 0.003 }); // cọc thành
  banhXe(g, R, [0.7, R, 0.1], mGoS, mGoT); banhXe(g, R, [-0.7, R, 0.1], mGoS, mGoT);
  const truc = mesh(new THREE.CylinderGeometry(0.045, 0.045, 1.5, 8), mGoT, g, [0, R, 0.1], { outline: false }); truc.rotation.z = Math.PI / 2;
  if (o.cang !== false) for (const sd of [1, -1]) { const Lc = o.cang_dai ?? 2.0; const c = mesh(new THREE.BoxGeometry(0.07, 0.07, Lc), mGoS, g, [sd * 0.42, san * 0.55, 0.9 + Lc / 2], { outline: 0.003 }); c.rotation.x = Math.atan2(san * 0.5, Lc) * 1.6; } // càng chống đất (đã tháo ngựa)
  if (o.cang !== false) box(g, 0.9, 0.06, 0.06, mGoT, [0, 0.14, 0.9 + (o.cang_dai ?? 2.0) - 0.08], { outline: false }); // đòn ngang đầu càng
  // hàng: rương gỗ + bao, phủ bạt dầu buộc dây chéo
  const bat = o.bat ?? ['#5a5a3c', '#6b4a32', '#3c4a52'][Math.abs(hat) % 3];
  const hang = new THREE.Group(); hang.position.set(0, san + 0.04, 0); g.add(hang);
  box(hang, 1.0, 0.45, 1.6, mGoS, [0, 0.22, 0]);
  const bg = new THREE.BoxGeometry(1.12, 0.62, 1.78, 6, 3, 8); const P = bg.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); const top = y > 0.2 ? 1 : 0;
    P.setY(i, y + top * (0.07 * Math.cos(x * 2.6) * Math.cos(z * 1.6) - 0.04) + 0.02 * Math.sin(z * 9 + x * 5)); P.setX(i, x * (1 - 0.06 * top)); } bg.computeVertexNormals();
  mesh(bg, toon(0xffffff, vaiTex(bat, Math.abs(hat) % 7 + 2)), hang, [0, 0.33, 0], { outline: 0.004 });
  const mDay = toon(0x9a8660); for (const z of [-0.55, 0, 0.55]) box(hang, 1.16, 0.03, 0.035, mDay, [0, 0.66, z], { outline: false }); for (const z of [-0.55, 0, 0.55]) for (const sd of [1, -1]) box(hang, 0.035, 0.6, 0.035, mDay, [sd * 0.575, 0.36, z], { outline: false });
  if (o.co !== false && (o.co || Math.abs(hat) % 3 === 0)) { // cờ tiêu tam giác đỏ viền vàng
    box(g, 0.035, 1.6, 0.035, mGoT, [0.55, san + 0.8, -0.95], { outline: 0.002 });
    const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0, 0, -0.42, 0, 0, -0.2, -0.62], 3)); ge.computeVertexNormals();
    mesh(ge, toon(0xa8221a, null, { side: THREE.DoubleSide }), g, [0.55, san + 1.58, -0.95], { outline: 0.003 });
  }
  return g;
}
