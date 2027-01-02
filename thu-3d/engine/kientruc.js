// KienTruc: thư viện kiến trúc tông môn/ cung điện Trung Hoa thủ tục (tái dùng cho mọi bối cảnh). Quy tắc tỉ lệ + màu: .claude/skills/phim-3d/kien-truc.md
// Đơn vị mét, trục: mặt tiền nhìn +z (xoay bằng `huong` độ). Mọi hàm nhận parent (Group/Scene) + o {...}, trả về Group.
// Tham số chung: ngoi ('luc' lưu ly xanh lục tông môn | 'vang' hoàng gia/ điện chính | 'lam' | 'xam' nhà phụ | 'do' | 'den'), cu 0..1 (độ cũ: xỉn màu), reu 0..1 (rêu nền/ mái), xa true (bản nhẹ cho hậu cảnh: không viền, ít chi tiết).
import { THREE, V, clamp, lerp, rnd, hash, toon, addOutline, mesh, box, canvasTex, deg } from './core.js';

// ---------- bảng màu theo cấp bậc ----------
export const NGOI = { luc: ['#2f7a5c', '#5fb08a', '#173d2e'], vang: ['#d09a28', '#f4d070', '#6a4410'], lam: ['#2c5a8c', '#6a9ad0', '#142a48'], xam: ['#4a4a4e', '#7a7a80', '#222226'], do: ['#8a3424', '#c86a4a', '#401410'], den: ['#2a2a30', '#505060', '#0c0c10'] };
const C = { cot: 0xa32a1e, tuong: 0x9c3226, trang: 0xe9e5da, da: 0xd6d0c2, daToi: 0xa8a294, go: 0x6a2e1e, vang: 0xd8a838, xanh: 0x2a6a6a, lam: 0x24507a };
const _cache = {};
const giaM = (key, f) => _cache[key] || (_cache[key] = f());
const xin = (hex, cu) => { const c = new THREE.Color(hex); if (cu) c.lerp(new THREE.Color(0x6a645a), cu * 0.35); return c; };

// ---------- TEXTURE CC0 (ambientCG, thu-3d/tai-ve/tex/, giấy phép GIAY-PHEP.md) — V11 bước 4 ----------
// Nạp bất đồng bộ; shot.html chờ `choTex()` trước window.ready nên khung 0 đã đủ texture (tất định). Tắt: window.KT_TEX = false trước khi dựng.
const KT_CHO = []; const _tl = new THREE.TextureLoader();
export const choTex = () => Promise.all(KT_CHO);
const dungTex = () => typeof window === 'undefined' || (window.KT_TEX !== false && !/kt_tex=0/.test(location.search)); // ?kt_tex=0 trên URL: tắt (chụp so sánh trước/ sau)
function anh(ten, rep = [1, 1], mau = true) { return giaM('anh' + ten + rep, () => { let t; KT_CHO.push(new Promise(r => { t = _tl.load('/tai-ve/tex/' + ten + '.jpg', r, undefined, r); })); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); if (mau) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }); }
const BO = { // kiểu bề mặt → [ảnh màu | null, ảnh normal, lặp, độ nổi]
  go: [null, 'wood098_normalgl', [1, 3], 0.35], // gỗ sơn son: chỉ thớ nổi, giữ màu son
  da: ['plaster001_color', 'plaster001_normalgl', [1.5, 1.5], 0.6], // đá trắng/ bạch ngọc (nền, bậc, lan can)
  vo: ['plaster001_color', 'plaster001_normalgl', [1, 1], 0.8], // tường vôi/ tường son
  gach: ['bricks105_color', 'bricks105_normalgl', [3, 0.6], 0.9], // chân tường gạch
  nui: [null, 'rock063_normalgl', [3, 4], 1.0], // núi đá (màu đỉnh/ khe từ vertex color)
};
// vật liệu toon có texture CC0 (màu của texture nhân với `mau`, tông sẫm/ sáng vẫn theo bảng cấp bậc)
// bán tả thực (V11): MeshStandard nhám (không bóng) để vân + normal map lộ khối; ?kt_toon=1 giữ toon 3 bậc
const banTaThuc = () => typeof window === 'undefined' || !/kt_toon=1/.test(location.search);
function vl(mau, map, o = {}) { if (!banTaThuc()) return toon(mau, map, o); const c = new THREE.Color(mau).multiplyScalar(1.3); const m = new THREE.MeshStandardMaterial({ color: c, map: map || null, roughness: o.roughness ?? 0.82, metalness: 0, emissive: c.clone().multiplyScalar(0.06), ...o }); if (map) m.emissiveMap = map; return m; } // bù sáng ~ toon (toon bậc giữa 0,69)
function mT(mau, kieu, o = {}) { if (!dungTex()) return toon(mau, null, o); const [c, n, r, k] = BO[kieu]; return vl(mau, c ? anh(c, r) : null, { normalMap: anh(n, r, false), normalScale: new THREE.Vector2(k, k), ...o }); }
export { mT };
// đá dùng chung (chatlieu.daMat): giữ ảnh màu vân canvas của cảnh, thêm normal đá thật CC0 + đổ bóng bán tả thực; rep = lặp của ảnh màu
export function matDaThat(map, rep = 2, o = {}) { if (!dungTex()) return toon(0xffffff, map, o); const n = anh('rock063_normalgl', [1, 1], false).clone(); n.needsUpdate = true; n.repeat.set(rep * 1.5, rep * 1.5); return vl(0xffffff, map, { normalMap: n, normalScale: new THREE.Vector2(1.1, 1.1), roughness: 0.9, ...o }); }

// ngói: ống ngói dọc theo dốc (u ngang, v dọc dốc), có hàng mép; màu bóng lưu ly = vệt sáng giữa ống
function texNgoi(mau, cu = 0, reu = 0) {
  return giaM(`ngoi-${mau}-${cu}-${reu}`, () => { const [a, b, d] = NGOI[mau] || NGOI.luc; const t = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = d; g.fillRect(0, 0, w, h); const r = rnd(7);
    for (let i = 0; i < 8; i++) { const x = i * 32; const gr = g.createLinearGradient(x, 0, x + 32, 0); gr.addColorStop(0, d); gr.addColorStop(0.2, a); gr.addColorStop(0.5, b); gr.addColorStop(0.8, a); gr.addColorStop(1, d); g.fillStyle = gr; g.fillRect(x + 3, 0, 26, h); }
    for (let j = 0; j < 4; j++) { g.fillStyle = 'rgba(0,0,0,0.28)'; g.fillRect(0, j * 64 + 60, w, 4); g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(0, j * 64 + 64, w, 3); }
    if (cu) for (let i = 0; i < 300 * cu; i++) { g.fillStyle = `rgba(60,55,45,${0.1 + r() * 0.2})`; g.fillRect(r() * w, r() * h, 3 + r() * 14, 2 + r() * 6); }
    if (reu) for (let i = 0; i < 260 * reu; i++) { g.fillStyle = `rgba(${70 + r() * 30 | 0},${100 + r() * 40 | 0},40,${0.2 + r() * 0.3})`; g.beginPath(); g.arc(r() * w, r() * h, 2 + r() * 7, 0, 7); g.fill(); }
  }); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; });
}
const matNgoi = (mau, cu, reu) => giaM(`mN-${mau}-${cu}-${reu}`, () => { if (!dungTex()) return toon(0xffffff, texNgoi(mau, cu, reu), { side: THREE.DoubleSide });
  return vl(0xffffff, texNgoi(mau, cu, reu), { roughness: mau === 'xam' || mau === 'den' ? 0.75 : 0.42, side: THREE.DoubleSide, normalMap: anh('roofingtiles013a_normalgl', [0.8, 0.8], false), normalScale: new THREE.Vector2(0.9, 0.9) }); }); // màu men lưu ly vẽ tay + gờ ngói thật (normal CC0), đổ bóng bán tả thực
// thái hoạ (xà vẽ màu): dải xanh lục-lam, mép vàng, hoa văn tròn xoáy ở hai đầu mỗi gian
const texXa = () => giaM('xa', () => { const t = canvasTex(512, 64, (g, w, h) => { g.fillStyle = '#1f5a5a'; g.fillRect(0, 0, w, h); g.fillStyle = '#2d4f86'; g.fillRect(0, 14, w, 36); g.fillStyle = '#e0b040'; g.fillRect(0, 0, w, 5); g.fillRect(0, h - 5, w, 5);
  for (const cx of [48, w - 48]) { for (let k = 0; k < 3; k++) { g.strokeStyle = k % 2 ? '#e8e0c8' : '#e0b040'; g.lineWidth = 4; g.beginPath(); g.arc(cx, h / 2, 22 - k * 7, 0, 7); g.stroke(); } }
  g.fillStyle = '#c23a2a'; g.fillRect(110, 18, w - 220, 28); g.strokeStyle = '#e0b040'; g.lineWidth = 3; g.strokeRect(110, 18, w - 220, 28); }); t.wrapS = THREE.RepeatWrapping; return t; });
// cửa chấn song (lưới ô vuông chéo + bụng cửa gỗ)
const texCua = (sang) => giaM('cua' + (sang ? 's' : ''), () => canvasTex(128, 256, (g, w, h) => { g.fillStyle = '#5a1e14'; g.fillRect(0, 0, w, h); g.fillStyle = sang ? '#f0c878' : '#d8c8a0'; g.fillRect(10, 10, w - 20, h * 0.6 - 10); g.strokeStyle = '#6a2418'; g.lineWidth = 4;
  for (let i = -8; i < 16; i++) { g.beginPath(); g.moveTo(10 + i * 16, 10); g.lineTo(10 + i * 16 + 150, 160); g.stroke(); g.beginPath(); g.moveTo(w - 10 - i * 16, 10); g.lineTo(w - 10 - i * 16 - 150, 160); g.stroke(); }
  g.fillStyle = '#5a1e14'; g.fillRect(0, h * 0.6, w, 10); g.strokeStyle = '#d8a838'; g.lineWidth = 3; g.strokeRect(18, h * 0.66, w - 36, h * 0.28); g.strokeRect(0, 0, w, h); }));
// đá lát quảng trường: phiến chữ nhật so le + mạch, vân loang
export const texLat = (mau = '#cfc8b8', rep = 10) => (dungTex() && new THREE.Color(mau).getHSL({}).l > 0.5) ? giaM('latCC' + rep, () => { const t = anh('pavingstones128_color', [rep, rep]).clone(); t.needsUpdate = true; t.repeat.set(rep, rep); return t; }) : giaM('lat' + mau + rep, () => { const t = canvasTex(512, 512, (g, w, h) => { const r = rnd(11); g.fillStyle = '#8a8478'; g.fillRect(0, 0, w, h); const c = new THREE.Color(mau);
  for (let j = 0; j < 8; j++) for (let i = -1; i < 5; i++) { const x = i * 128 + (j % 2) * 64, y = j * 64; const v = 0.9 + r() * 0.16; g.fillStyle = `rgb(${c.r * 255 * v | 0},${c.g * 255 * v | 0},${c.b * 255 * v | 0})`; g.fillRect(x + 2, y + 2, 124, 60); for (let k = 0; k < 10; k++) { g.fillStyle = `rgba(${r() < .5 ? '90,84,74' : '255,250,235'},${0.04 + r() * 0.06})`; g.beginPath(); g.arc(x + r() * 128, y + r() * 64, 3 + r() * 12, 0, 7); g.fill(); } } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; });
// biển hiệu: nền lam thẫm, viền vàng chạm mây, chữ Hán vàng (dọc nếu `doc`)
export function bienHieu(parent, chu, pos, o = {}) {
  const doc = o.doc ?? false, w = o.w || (doc ? 0.9 : 0.75 * chu.length + 0.6), h = o.h || (doc ? 0.6 * chu.length + 0.6 : 1.1);
  const t = canvasTex(doc ? 192 : 128 * chu.length + 128, doc ? 128 * chu.length + 128 : 224, (g, W, H) => { g.fillStyle = o.nen || '#1a2a4a'; g.fillRect(0, 0, W, H); g.strokeStyle = '#e0b040'; g.lineWidth = 14; g.strokeRect(7, 7, W - 14, H - 14); g.lineWidth = 3; g.strokeRect(24, 24, W - 48, H - 48);
    g.fillStyle = '#f0c850'; g.font = `bold ${doc ? 104 : 118}px "Noto Serif CJK SC","STSong","SimSun",serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
    [...chu].forEach((ch, i) => doc ? g.fillText(ch, W / 2, 64 + 52 + i * 128) : g.fillText(ch, 64 + 64 + i * 128, H / 2 + 6)); });
  const g = new THREE.Group(); g.position.set(...pos); if (o.rot) g.rotation.y = o.rot; parent.add(g);
  box(g, w + 0.16, h + 0.16, 0.12, toon(0x8a5a1a), [0, 0, -0.02], { outline: o.xa ? false : 0.01, cast: false });
  mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, toneMapped: true }), g, [0, 0, 0.05], { cast: false });
  return g;
}

// ---------- MÁI CONG (đuôi yến) ----------
// Mái 4 dốc lõm, đầu đao vểnh + bẻ ra ở góc (hoa mái). kieu 'vu' (庑殿: 4 dốc, nóc ngắn), 'hiet' (歇山: dốc dưới + đầu hồi tam giác), 'vanh' (chỉ vành mái dưới của mái kép, cắt ở d=dv).
// o: w, d (kích thước sàn dưới mái), h (cao nóc), over (vươn hiên), lift (vểnh góc), sweep (bẻ góc trên mặt bằng), ngoi, cu, reu, xa, dv (vanh), nocThu (tượng thú trên bờ), viTri.
export function maiCong(parent, o) {
  const g = new THREE.Group(); if (o.vi) g.position.set(...o.vi); if (o.rot) g.rotation.y = o.rot; parent.add(g);
  const W = o.w, D = o.d, H = o.h ?? D * 0.42, over = o.over ?? Math.min(2.2, 0.28 * D + 0.5), lift = o.lift ?? 0.45 + 0.07 * D, sw = o.sweep ?? 0.25 + 0.05 * D, xa = o.xa;
  const A = W / 2 + over, B = D / 2 + over, kieu = o.kieu || 'hiet';
  const Rg = kieu === 'vu' ? Math.max(0.2, (W - D) / 2) : kieu === 'hiet' ? Math.max(0.3, W / 2 - D * 0.18) : A * 0.6; // nửa dài nóc
  const dg = kieu === 'hiet' ? 0.42 : 1, dMax = kieu === 'vanh' ? (o.dv ?? 0.4) : 1;
  const y = d => H * Math.pow(d, 1.55); // lõm: thoải ở mép, dốc ở nóc
  const e = u => Math.pow(Math.abs(2 * u - 1), 3); // 0 giữa → 1 góc
  const nu = xa ? 10 : 22, nv = xa ? 5 : 10, mat = matNgoi(o.ngoi || 'luc', o.cu || 0, o.reu || 0), duoi = giaM('duoi' + (o.duoi || 0), () => toon(o.duoi || 0x4e2216, null, { side: THREE.DoubleSide }));
  // điểm trên mặt trước (sg=+1 trước, −1 sau) hoặc mặt hồi (trục x): tham số (u dọc mép, d từ mép lên nóc)
  const P = (mat_, u, d) => { // mat_: 0 trước, 1 sau, 2 hồi +x, 3 hồi −x
    const hip = Math.min(d, dg) / dg, lu = lift * e(u) * Math.pow(1 - d, 2), sp = sw * e(u) * (1 - d);
    if (mat_ < 2) { const xe = A - (A - Rg) * hip, sg = mat_ ? -1 : 1, x = (2 * u - 1) * xe, sx = Math.sign(2 * u - 1) * sp; return [x + sx, y(d) + lu, sg * (B * (1 - d) + sp)]; }
    const ze = B * (1 - d), sg = mat_ === 2 ? 1 : -1, xe = A - (A - Rg) * hip; return [sg * (xe + sp), y(d) + lu, (2 * u - 1) * ze + Math.sign(2 * u - 1) * sp];
  };
  const mat4 = kieu === 'hiet' ? [[0, 1], [1, 1], [2, dg], [3, dg]] : [[0, dMax], [1, dMax], [2, dMax], [3, dMax]];
  for (const [f, dm] of mat4) {
    const geo = new THREE.PlaneGeometry(1, 1, nu, nv), Q = geo.attributes.position, U = geo.attributes.uv, L = f < 2 ? 2 * A : 2 * B;
    for (let i = 0; i < Q.count; i++) { const u = U.getX(i), d = (1 - U.getY(i)) * dm; const p = P(f, f === 1 || f === 3 ? 1 - u : u, d); Q.setXYZ(i, ...p); U.setXY(i, u * L / 1.1, d * (B + H) / 1.6); }
    geo.computeVertexNormals(); const m = new THREE.Mesh(geo, mat); m.castShadow = !xa; m.receiveShadow = true; g.add(m);
    const un = new THREE.Mesh(geo, duoi); un.position.y = -0.09; g.add(un);
    // mép hiên dày (đầu ngói) + viền
    const pts = []; for (let i = 0; i <= nu; i++) pts.push(V(...P(f, i / nu, 0)));
    const tb = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), nu * 2, xa ? 0.08 : 0.07 + 0.006 * D, 5), giaM('mep' + o.ngoi, () => toon(new THREE.Color((NGOI[o.ngoi || 'luc'] || NGOI.luc)[2])))); tb.castShadow = !xa; g.add(tb);
    if (kieu === 'vanh') { const p2 = []; for (let i = 0; i <= nu; i++) p2.push(V(...P(f, i / nu, dm))); g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p2), nu, 0.09, 5), giaM('mep' + o.ngoi, () => toon(0x222)))); }
  }
  const bo = giaM('bo' + o.ngoi, () => toon(new THREE.Color((NGOI[o.ngoi || 'luc'] || NGOI.luc)[2]).lerp(new THREE.Color(0x888070), 0.25)));
  if (kieu !== 'vanh') {
    // nóc chính + xi vẫn (cá hoá rồng cuộn hai đầu)
    const yN = H + 0.05; const rp = [V(-Rg - 0.05, yN, 0), V(Rg + 0.05, yN, 0)]; const nr = mesh(new THREE.CylinderGeometry(0.1 + 0.012 * D, 0.1 + 0.012 * D, 2 * Rg + 0.1, 8), bo, g, [0, yN + 0.08, 0], { rot: [0, 0, Math.PI / 2], outline: xa ? false : 0.015 });
    box(g, 2 * Rg, 0.22 + 0.02 * D, 0.2 + 0.02 * D, bo, [0, yN, 0], { outline: false });
    if (!o.khongXiVan) for (const sx of [-1, 1]) { const c = 0.5 + 0.08 * D; const xv = new THREE.Group(); xv.position.set(sx * Rg, yN, 0); g.add(xv); box(xv, 0.22 * c, 0.9 * c, 0.3 * c, bo, [0, 0.45 * c, 0], { outline: xa ? false : 0.01 }); mesh(new THREE.TorusGeometry(0.3 * c, 0.09 * c, 6, 10, Math.PI * 1.3), bo, xv, [-sx * 0.2 * c, 0.9 * c, 0], { rot: [0, sx > 0 ? 0 : Math.PI, 0.3], outline: false }); }
    // đầu hồi tam giác (hiet): mặt phẳng đứng đỏ + khung vàng
    if (kieu === 'hiet') for (const sx of [-1, 1]) { const sh = new THREE.Shape(); const x0 = B * (1 - dg); sh.moveTo(-x0, y(dg)); for (let i = 0; i <= 10; i++) { const d = dg + (1 - dg) * i / 10; sh.lineTo(-B * (1 - d), y(d)); } for (let i = 10; i >= 0; i--) { const d = dg + (1 - dg) * i / 10; sh.lineTo(B * (1 - d), y(d)); } const gm = mesh(new THREE.ShapeGeometry(sh), giaM('hoi', () => toon(0x8a2a1e, null, { side: THREE.DoubleSide })), g, [sx * (Rg - 0.05), 0, 0], { rot: [0, Math.PI / 2, 0], cast: false }); if (!xa) { const c = new THREE.Mesh(new THREE.CircleGeometry(0.18 + 0.03 * D, 12), giaM('vangT', () => toon(C.vang))); c.position.set(sx * (Rg + 0.01), y(dg) + (H - y(dg)) * 0.45, 0); c.rotation.y = sx * Math.PI / 2; g.add(c); } }
    // bờ góc (hip ridge) cong theo góc, mũi vểnh + hàng tượng thú nhỏ
    for (const [f, u] of [[0, 0], [0, 1], [1, 0], [1, 1]]) { const pts = []; const d1 = kieu === 'hiet' ? dg : 1; for (let i = 0; i <= 10; i++) pts.push(V(...P(f, u, d1 * i / 10)).add(V(0, 0.08, 0))); const tip = pts[0].clone(); pts.unshift(tip.clone().add(V(Math.sign(tip.x) * 0.25, 0.35 + 0.04 * D, Math.sign(tip.z) * 0.25)));
      g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, 0.07 + 0.008 * D, 6), bo));
      if (!xa && o.nocThu !== false) { const n = Math.min(7, 2 + Math.round(D / 3)); for (let q = 0; q < n; q++) { const p = new THREE.CatmullRomCurve3(pts).getPoint(0.12 + q * 0.06); mesh(new THREE.BoxGeometry(0.13, 0.2, 0.13), bo, g, [p.x, p.y + 0.12, p.z], { outline: false, cast: false }); } } }
  }
  g.userData.dinh = H; return g;
}

// mái chóp n cạnh (đình bát giác, tháp, lầu vuông): o { r bán kính mép, h, n, lift, ngoi, xa, hoLo (bảo đỉnh hồ lô) }
export function maiChop(parent, o) {
  const g = new THREE.Group(); if (o.vi) g.position.set(...o.vi); parent.add(g);
  const n = o.n || 8, R = o.r, H = o.h ?? R * 0.7, lift = o.lift ?? 0.3 + 0.12 * R, xa = o.xa, nu = xa ? 6 : 12, nv = xa ? 5 : 9, mat = matNgoi(o.ngoi || 'luc', o.cu || 0, o.reu || 0);
  const goc = i => { const a = (i / n) * Math.PI * 2 + Math.PI / n; return [Math.cos(a), Math.sin(a)]; };
  const P = (i, u, d) => { const [c0, s0] = goc(i), [c1, s1] = goc(i + 1); const e = Math.pow(Math.abs(2 * u - 1), 3); let x = lerp(c0, c1, u) * R, z = lerp(s0, s1, u) * R; const k = 1 + 0.08 * e; x *= k * (1 - d); z *= k * (1 - d); return [x, H * Math.pow(d, 1.55) + lift * e * Math.pow(1 - d, 2), z]; };
  const bo = giaM('bo' + o.ngoi, () => toon(new THREE.Color((NGOI[o.ngoi || 'luc'] || NGOI.luc)[2]).lerp(new THREE.Color(0x888070), 0.25)));
  for (let i = 0; i < n; i++) { const geo = new THREE.PlaneGeometry(1, 1, nu, nv), Q = geo.attributes.position, U = geo.attributes.uv; const L = 2 * R * Math.sin(Math.PI / n);
    for (let j = 0; j < Q.count; j++) { const u = U.getX(j), d = (1 - U.getY(j)) * 0.985; Q.setXYZ(j, ...P(i, u, d)); U.setXY(j, u * L / 1.1, d * (R + H) / 1.6); } geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, mat); m.castShadow = !xa; g.add(m); const un = new THREE.Mesh(geo, giaM('duoi0', () => toon(0x6a2e1c, null, { side: THREE.DoubleSide })) /* mặt dưới mái: rui son sẫm (nhìn ngược lên không đen kịt) */); un.position.y = -0.07; g.add(un);
    const pts = []; for (let q = 0; q <= nu; q++) pts.push(V(...P(i, q / nu, 0))); g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), nu, 0.06 + 0.01 * R, 5), bo));
    const rp = []; for (let q = 0; q <= 8; q++) rp.push(V(...P(i, 0, q / 8 * 0.985)).add(V(0, 0.06, 0))); const t0 = rp[0].clone(); rp.unshift(t0.clone().add(V(t0.x * 0.08, 0.3 + 0.05 * R, t0.z * 0.08))); g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rp), 12, 0.06 + 0.008 * R, 5), bo)); }
  if (o.hoLo !== false) { const vg = giaM('vangT', () => toon(C.vang)); const c = 0.35 + 0.1 * R; mesh(new THREE.CylinderGeometry(0.08 * c, 0.2 * c, 0.5 * c, 8), vg, g, [0, H + 0.2 * c, 0], { outline: false }); mesh(new THREE.SphereGeometry(0.28 * c, 10, 8), vg, g, [0, H + 0.6 * c, 0], { outline: xa ? false : 0.01 }); mesh(new THREE.SphereGeometry(0.18 * c, 10, 8), vg, g, [0, H + 0.98 * c, 0], { outline: false }); mesh(new THREE.ConeGeometry(0.06 * c, 0.4 * c, 6), vg, g, [0, H + 1.3 * c, 0], { outline: false }); }
  return g;
}

// ---------- NỀN ĐÀI (tu di toạ) + LAN CAN BẠCH NGỌC + BẬC ----------
// nền chữ nhật có gờ: chân – eo thắt – mặt; o { w, d, h, mau, lanCan true, reu }
export function nenDai(parent, o) {
  const g = new THREE.Group(); if (o.vi) g.position.set(...o.vi); if (o.rot) g.rotation.y = o.rot; parent.add(g);
  const w = o.w, d = o.d, h = o.h, xa = o.xa, dm = giaM('nen' + (o.mau || C.da) + (o.reu || 0), () => mT(xin(o.mau || C.da, o.reu), 'da'));
  const ol = xa ? false : 0.015;
  box(g, w + 0.3, h * 0.25, d + 0.3, dm, [0, h * 0.125, 0], { outline: ol, cast: !xa });
  box(g, w, h * 0.55, d, giaM('eo' + (o.mau || C.da), () => mT(xin(o.mau || C.da, 0.4 + (o.reu || 0)), 'da')), [0, h * 0.25 + h * 0.275, 0], { outline: false, cast: !xa });
  box(g, w + 0.24, h * 0.2, d + 0.24, dm, [0, h * 0.9, 0], { outline: ol, cast: !xa });
  if (o.lanCan !== false) { const e = 0.12; const L = [[-w / 2 + e, d / 2 - e], [w / 2 - e, d / 2 - e], [w / 2 - e, -d / 2 + e], [-w / 2 + e, -d / 2 + e], [-w / 2 + e, d / 2 - e]]; const chua = o.chua || 0; // chừa lối bậc giữa mặt trước (rộng chua)
    for (let i = 0; i < 4; i++) { const a = L[i], b = L[i + 1]; if (i === 0 && chua) { lanCan(g, [[a[0], h, a[1]], [-chua / 2, h, a[1]]], { xa }); lanCan(g, [[chua / 2, h, a[1]], [b[0], h, b[1]]], { xa }); } else lanCan(g, [[a[0], h, a[1]], [b[0], h, b[1]]], { xa }); } }
  g.userData.mat = h; return g;
}
// lan can bạch ngọc theo đường gấp khúc pts [[x,y,z],…]: trụ vọng trụ đầu sen mỗi ~1,3 m, tay vịn, tấm hoa (bản xa: chỉ tay vịn + trụ thưa)
export function lanCan(parent, pts, o = {}) {
  const tr = giaM('lc' + (o.mau || C.trang), () => mT(o.mau || C.trang, 'da')), xa = o.xa, cao = o.cao || 0.95;
  const tru = [], ray = [];
  for (let i = 0; i < pts.length - 1; i++) { const a = V(...pts[i]), b = V(...pts[i + 1]); const L = a.distanceTo(b); const n = Math.max(1, Math.round(L / (xa ? 2.6 : 1.3)));
    for (let q = 0; q <= n; q++) { if (q === 0 && i > 0) continue; tru.push(a.clone().lerp(b, q / n)); }
    ray.push([a, b, L]); }
  const geoT = new THREE.BoxGeometry(0.16, cao + 0.15, 0.16), im = new THREE.InstancedMesh(geoT, tr, tru.length); const M4 = new THREE.Matrix4();
  tru.forEach((p, i) => { M4.makeTranslation(p.x, p.y + (cao + 0.15) / 2, p.z); im.setMatrixAt(i, M4); }); im.castShadow = !xa; parent.add(im);
  if (!xa) { const geoS = new THREE.SphereGeometry(0.1, 8, 6), is = new THREE.InstancedMesh(geoS, tr, tru.length); tru.forEach((p, i) => { M4.makeTranslation(p.x, p.y + cao + 0.2, p.z); is.setMatrixAt(i, M4); }); parent.add(is); }
  for (const [a, b, L] of ray) { const m = a.clone().add(b).multiplyScalar(0.5), r = Math.atan2(b.x - a.x, b.z - a.z) + Math.PI / 2, dy = Math.atan2(b.y - a.y, Math.hypot(b.x - a.x, b.z - a.z));
    const gr = new THREE.Group(); gr.position.copy(m); gr.rotation.order = 'YZX'; gr.rotation.set(0, r, dy); parent.add(gr);
    box(gr, L, 0.09, 0.12, tr, [0, cao, 0], { outline: xa ? false : 0.006, cast: false }); box(gr, L, 0.08, 0.1, tr, [0, 0.12, 0], { outline: false, cast: false });
    if (!xa) box(gr, L, cao * 0.45, 0.05, giaM('lcTam', () => toon(0xd8d2c4)), [0, cao * 0.5, 0], { outline: false, cast: false }); }
}
// bậc đá từ điểm a (chân) tới b (đỉnh) — o { rong, lanCan, nguDao (dải chạm rồng giữa), mau }
export function bacDa(parent, a, b, o = {}) {
  const A = V(...a), Bv = V(...b), dx = Bv.x - A.x, dz = Bv.z - A.z, Lh = Math.hypot(dx, dz), H = Bv.y - A.y, n = o.n || Math.max(2, Math.round(H / 0.17)), rong = o.rong || 3, xa = o.xa;
  const g = new THREE.Group(); g.position.copy(A); g.rotation.y = Math.atan2(dx, dz); parent.add(g);
  const dm = giaM('bac' + (o.mau || C.da), () => mT(xin(o.mau || C.da, 0.1), 'da')), sl = Lh / n, sh = H / n;
  // khối dưới bậc (đặc) + bậc (gộp InstancedMesh cho nhẹ)
  const geo = new THREE.BoxGeometry(rong, sh, sl * 1.02), im = new THREE.InstancedMesh(geo, dm, n), M4 = new THREE.Matrix4();
  for (let i = 0; i < n; i++) { M4.makeTranslation(0, sh * (i + 0.5), sl * (i + 0.5)); im.setMatrixAt(i, M4); } im.castShadow = !xa; im.receiveShadow = true; g.add(im);
  const can = new THREE.Shape(); can.moveTo(0, 0); can.lineTo(Lh, 0); can.lineTo(Lh, H); can.lineTo(0, 0); // má bậc hai bên
  for (const sx of [-1, 1]) { const m = mesh(new THREE.ExtrudeGeometry(can, { depth: 0.4, bevelEnabled: false }), giaM('ma', () => toon(0xc8c2b4)), g, [sx * (rong / 2 + 0.2) - 0.2, 0, 0], { rot: [0, -Math.PI / 2, 0], outline: xa ? false : 0.01, cast: !xa }); m.rotation.set(0, -Math.PI / 2, 0); m.position.set(sx * (rong / 2) + (sx > 0 ? 0.4 : 0), 0, 0); }
  if (o.nguDao) { const w = rong * 0.3; const gm = mesh(new THREE.PlaneGeometry(w, Math.hypot(Lh, H)), giaM('ngd', () => toon(0xffffff, canvasTex(128, 512, (c, W, Hh) => { c.fillStyle = '#e2dccc'; c.fillRect(0, 0, W, Hh); c.strokeStyle = '#a8a08c'; c.lineWidth = 5; c.strokeRect(6, 6, W - 12, Hh - 12); c.lineWidth = 6; c.beginPath(); for (let y = 20; y < Hh - 20; y += 4) c.lineTo(W / 2 + Math.sin(y * 0.03) * 34, y); c.stroke(); for (let y = 40; y < Hh; y += 70) { c.beginPath(); c.arc(W / 2 + Math.sin(y * 0.03) * 34, y, 16, 0, 7); c.stroke(); } }))), g, [0, H / 2 + 0.04, Lh / 2], { rot: [-Math.PI / 2 + Math.atan2(H, Lh), 0, 0], cast: false }); }
  if (o.lanCan !== false) for (const sx of [-1, 1]) lanCan(g, [[sx * (rong / 2 + 0.2), 0.2, 0], [sx * (rong / 2 + 0.2), H + 0.2, Lh]], { xa });
  return g;
}

// ---------- CỘT, XÀ, ĐẤU CỦNG, CỬA ----------
function hangDauCung(parent, xs, y, z, s, xa) { // mỗi cụm đấu củng: 3 lớp khối xoè dần lên, sơn lục-lam viền vàng
  if (xa) { box(parent, (xs[xs.length - 1] - xs[0]) + s, 0.35 * s, 0.5 * s, giaM('dcx', () => toon(0x2a5a5a)), [(xs[0] + xs[xs.length - 1]) / 2, y + 0.17 * s, z], { outline: false, cast: false }); return; }
  const lop = [[0.28, 0.16, 0.28, 0x2a6a60], [0.62, 0.12, 0.32, 0x2a4a7a], [0.95, 0.12, 0.36, 0x2a6a60], [1.2, 0.1, 0.5, 0xc8a040]];
  let yy = y; for (const [w, h, d, c] of lop) { const geo = new THREE.BoxGeometry(w * s, h * s, d * s), im = new THREE.InstancedMesh(geo, giaM('dc' + c, () => toon(c)), xs.length), M4 = new THREE.Matrix4(); xs.forEach((x, i) => { M4.makeTranslation(x, yy + h * s / 2, z + d * s * 0.3); im.setMatrixAt(i, M4); }); im.castShadow = true; parent.add(im); yy += h * s; }
  return yy;
}

// ---------- ĐIỆN ----------
// o { vi, huong (độ), gian 3|5|7|9|11, rg (rộng gian m, 4), sau (số gian sâu, 3), cot (cao cột), nen (cao nền), bac (true: bậc trước giữa), kep (mái hiên kép), kieu 'hiet'|'vu', ngoi, bien 'chữ', cu, reu, xa, mo (cửa giữa mở: lòng điện tối ánh vàng), den (đèn lồng hiên) }
export function dien(parent, o) {
  const g = new THREE.Group(); g.position.set(...(o.vi || [0, 0, 0])); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const ng = o.gian || 5, rg = o.rg || 4, W = ng * rg, D = (o.sau || 3) * rg, Hc = o.cot || rg * 1.05, hn = o.nen ?? 1.2, xa = o.xa, cu = o.cu || 0;
  const ol = xa ? false : 0.012, cotM = giaM('cot' + cu, () => mT(xin(C.cot, cu), 'go')), tuongM = giaM('tuong' + cu, () => mT(xin(C.tuong, cu), 'vo'));
  if (hn > 0) { nenDai(g, { w: W + 3.2, d: D + 3.2, h: hn, xa, reu: o.reu, chua: o.bac !== false ? Math.min(W * 0.5, rg * 1.6) : 0, lanCan: o.lanCan }); if (o.bac !== false) bacDa(g, [0, 0, (D + 3.2) / 2 + hn * 1.9 + 0.1], [0, hn, (D + 3.2) / 2 - 0.02], { rong: Math.min(W * 0.5, rg * 1.6) - 0.5, nguDao: W > 20, xa }); }
  const y0 = hn; const xs = []; for (let i = 0; i <= ng; i++) xs.push(-W / 2 + i * rg);
  // tường lùi sau hàng hiên 1/ gian (hiên trước sâu ~0,35 rg), cửa chấn song từng gian
  const zT = D / 2 - rg * 0.35; box(g, W, Hc, D - rg * 0.35, tuongM, [0, y0 + Hc / 2, -rg * 0.175], { outline: false, cast: !xa });
  if (!xa) { for (let i = 0; i < ng; i++) { const cx = -W / 2 + (i + 0.5) * rg, mo = o.mo && i === (ng - 1) / 2;
      if (mo) { box(g, rg * 0.86, Hc * 0.86, 0.05, giaM('longDien', () => new THREE.MeshBasicMaterial({ color: 0x2a1408 })), [cx, y0 + Hc * 0.43, zT + 0.02], { outline: false, cast: false }); const pl = new THREE.PointLight(0xffb060, 3, rg * 2.5, 1.5); pl.position.set(cx, y0 + 1.6, zT - 0.8); g.add(pl); }
      else mesh(new THREE.PlaneGeometry(rg * 0.86, Hc * 0.86), giaM('cuaM' + (o.sang ? 1 : 0), () => toon(0xffffff, texCua(o.sang))), g, [cx, y0 + Hc * 0.43, zT + 0.03], { cast: false }); } }
  // cột: hàng trước (hiên) + góc sau
  const geoC = new THREE.CylinderGeometry(rg * 0.075, rg * 0.085, Hc, xa ? 6 : 12), pos = [];
  for (const x of xs) { pos.push([x, D / 2]); if (x === xs[0] || x === xs[ng]) pos.push([x, -D / 2], [x, 0]); }
  for (const [x, z] of pos) { mesh(geoC, cotM, g, [x, y0 + Hc / 2, z], { outline: ol, cast: !xa }); if (!xa) mesh(new THREE.CylinderGeometry(rg * 0.11, rg * 0.12, 0.25, 12), giaM('chanCot', () => toon(0xd8d2c4)), g, [x, y0 + 0.12, z], { outline: false }); }
  // xà ngang thái hoạ + đấu củng dưới hiên
  const xaM = giaM('xaM', () => { const t = texXa().clone(); t.needsUpdate = true; t.repeat.set(ng, 1); return toon(0xffffff, t); });
  for (const z of [D / 2, -D / 2]) box(g, W + 0.3, rg * 0.14, rg * 0.12, xaM, [0, y0 + Hc - rg * 0.07, z], { outline: ol, cast: !xa });
  for (const x of [-W / 2, W / 2]) box(g, rg * 0.12, rg * 0.14, D + 0.3, xaM, [x, y0 + Hc - rg * 0.07, 0], { outline: false, cast: false });
  const dcX = []; for (let i = 0; i < ng; i++) for (const f of [0, 0.5]) dcX.push(-W / 2 + (i + f) * rg); dcX.push(W / 2);
  const s = rg * 0.32; hangDauCung(g, dcX, y0 + Hc, D / 2, s, xa); hangDauCung(g, dcX, y0 + Hc, -D / 2 - 0.2 * s, s, xa);
  const yM = y0 + Hc + (xa ? 0.35 : 0.5) * s; box(g, W + 0.2, 0.2, D + 0.2, giaM('tran', () => toon(0x2a3a3a)), [0, yM, 0], { outline: false, cast: false });
  // mái (kép: vành dưới + thân trên lùi + mái trên)
  const mo_ = { ngoi: o.ngoi || 'luc', cu, reu: o.reu, xa };
  if (o.kep) { maiCong(g, { ...mo_, w: W + 0.2, d: D + 0.2, h: D * 0.42, kieu: 'vanh', dv: 0.38, vi: [0, yM, 0] }); const W2 = W - rg * 1.2, D2 = D - rg * 1.0, h2 = rg * 0.9, yb = yM + D * 0.42 * Math.pow(0.38, 1.55) - 0.1;
    box(g, W2, h2, D2, tuongM, [0, yb + h2 / 2, 0], { outline: false, cast: !xa }); box(g, W2 + 0.2, rg * 0.12, D2 + 0.2, xaM, [0, yb + h2 - rg * 0.06, 0], { outline: false, cast: false }); hangDauCung(g, dcX.filter(x => Math.abs(x) <= W2 / 2 + 0.01), yb + h2, D2 / 2, s * 0.85, xa);
    maiCong(g, { ...mo_, w: W2, d: D2, h: D2 * 0.5, kieu: o.kieu || 'hiet', vi: [0, yb + h2 + 0.45 * s, 0] }); if (o.bien) bienHieu(g, o.bien, [0, yb + h2 * 0.5, D2 / 2 + 0.2], { xa, h: Math.min(h2 * 0.85, 1.6), w: Math.min(W2 * 0.35, 0.8 * o.bien.length + 0.6) }); }
  else { maiCong(g, { ...mo_, w: W + 0.2, d: D + 0.2, h: D * 0.48, kieu: o.kieu || 'hiet', vi: [0, yM, 0] }); if (o.bien) bienHieu(g, o.bien, [0, y0 + Hc - rg * 0.32, D / 2 + 0.12], { xa, h: rg * 0.3, w: Math.min(rg * 1.1, 0.5 * o.bien.length + 0.4) }); }
  if (o.den && !xa) for (const x of ng % 2 ? [-rg, rg] : [-rg / 2, rg / 2]) { const dl = new THREE.Group(); dl.position.set(x, y0 + Hc - rg * 0.35, D / 2 + 0.05); g.add(dl); mesh(new THREE.SphereGeometry(0.32, 12, 10), giaM('dlg', () => toon(0xd83a22, null, { emissive: 0x7a1a08 })), dl, [0, -0.45, 0], { scale: [1, 1.2, 1], outline: 0.01 }); box(dl, 0.02, 0.35, 0.02, toon(0x222), [0, -0.1, 0], { outline: false }); }
  g.userData = { W, D, matNen: hn, cuaTruoc: g.localToWorld(V(0, hn, D / 2 + 1.6)) };
  return g;
}

// nhà phụ tông môn (xá/ dãy phòng đệ tử): nền đá thấp, khung gỗ nâu đỏ, tường vôi trắng khung gỗ, cửa sổ song, mái ngói cong (xám/ lục) — thay nhà vách đất
// o { vi, huong, w, d, h, ngoi, cuaSo [x…], cua x, mo, sangDen, cu, reu, xa, hien (hiên cột trước) }
export function phong(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const w = o.w || 7, d = o.d || 4, h = o.h || 2.8, hn = o.nen ?? 0.45, xa = o.xa, cu = o.cu || 0, ol = xa ? false : 0.01;
  const trang = giaM('vo' + cu, () => mT(xin(0xe6dfcf, cu), 'vo')), go = giaM('goP' + cu, () => toon(xin(0x6a2e1e, cu))), da = giaM('daP' + (o.reu || 0), () => mT(xin(0xb8b2a4, o.reu), 'da'));
  box(g, w + 0.5, hn, d + (o.hien ? 2.0 : 0.9), da, [0, hn / 2, o.hien ? 0.6 : 0], { outline: ol }); // nền đá (không hiên: lấn 0,45 m như nhà cũ)
  box(g, w, h, d, trang, [0, hn + h / 2, 0], { outline: false, cast: !xa });
  box(g, w + 0.02, 0.5, d + 0.02, giaM('chanT', () => mT(0x9a948a, 'gach')), [0, hn + 0.25, 0], { outline: false, cast: false }); // chân tường gạch xám
  const nc = Math.max(2, Math.round(w / 2.4)); for (let i = 0; i <= nc; i++) { const x = -w / 2 + i * w / nc; box(g, 0.2, h, 0.2, go, [x, hn + h / 2, d / 2 + 0.02], { outline: ol }); box(g, 0.2, h, 0.2, go, [x, hn + h / 2, -d / 2 - 0.02], { outline: false }); }
  for (const y of [hn + h - 0.12, hn + h * 0.36]) box(g, w + 0.1, 0.14, 0.12, go, [0, y, d / 2 + 0.05], { outline: false });
  for (const sx of [-1, 1]) box(g, 0.12, 0.14, d + 0.1, go, [sx * (w / 2 + 0.02), hn + h - 0.12, 0], { outline: false });
  if (o.hien && !xa) { for (let i = 0; i <= nc; i++) { const x = -w / 2 + i * w / nc; mesh(new THREE.CylinderGeometry(0.11, 0.12, h + 0.15, 10), giaM('cotP' + cu, () => mT(xin(C.cot, cu + 0.25), 'go')), g, [x, hn + (h + 0.15) / 2, d / 2 + 0.75], { outline: ol }); } box(g, w + 0.3, 0.16, 0.16, go, [0, hn + h + 0.05, d / 2 + 0.75], { outline: false }); }
  if (!xa) { const cua = o.cua ?? 0; mesh(new THREE.PlaneGeometry(1.2, 2.1), giaM('cuaP' + (o.sangDen ? 1 : 0), () => toon(0xffffff, texCua(o.sangDen))), g, [cua, hn + 1.05, d / 2 + 0.06], { cast: false }); if (o.mo) box(g, 0.56, 2.0, 0.05, go, [cua - 0.35, hn + 1.05, d / 2 + 0.35], { rot: [0, -1.2, 0] });
    for (const x of o.cuaSo || [-w / 3, w / 3]) { if (Math.abs(x - cua) < 1.0) continue; mesh(new THREE.PlaneGeometry(1.2, 0.95), giaM('soP' + (o.sangDen ? 1 : 0), () => toon(0xffffff, texCua(o.sangDen), o.sangDen ? { emissive: 0x3a2006 } : {})), g, [x, hn + 1.65, d / 2 + 0.06], { cast: false }); box(g, 1.35, 0.1, 0.14, go, [x, hn + 1.12, d / 2 + 0.1], { outline: false }); } }
  maiCong(g, { w: w + 0.2, d: d + (o.hien && !xa ? 1.6 : 0.2), h: o.mai || Math.max(1.2, d * 0.38), kieu: o.kieu || 'hiet', ngoi: o.ngoi || 'xam', cu, reu: o.reu, xa, over: 0.6, lift: o.lift ?? 0.32, sweep: 0.2, nocThu: false, vi: [0, hn + h + 0.12, o.hien && !xa ? 0.7 : 0] });
  if (o.khoi) { g.updateMatrixWorld(true); g.userData.khoi = g.localToWorld(V(w / 2 - 0.8, h + 1.8, -0.6)); }
  return g;
}

// ---------- LẦU CÁC nhiều tầng ----------
// o { vi, huong, w, d, tang (số tầng), hT (cao tầng), ngoi, bien, xa } — mỗi tầng: thân lùi dần + hành lang lan can + vành mái; tầng trên cùng mái hiet
export function lauCac(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const n = o.tang || 3, hT = o.hT || 3.6, xa = o.xa; let w = o.w || 10, d = o.d || 8, y = 0;
  if (o.nen !== 0) { nenDai(g, { w: w + 2, d: d + 2, h: o.nen ?? 1.2, xa, lanCan: !xa }); y = o.nen ?? 1.2; }
  for (let i = 0; i < n; i++) { const cuoi = i === n - 1; const sub = dien(g, { vi: [0, y, 0], gian: 3, rg: w / 3, sau: d / (w / 3), cot: hT, nen: 0, bac: false, ngoi: o.ngoi, xa, kep: false, bien: cuoi ? null : null, _lau: true });
    // thay mái tầng giữa bằng vành mái: dien() luôn lợp đủ mái → với tầng dưới dùng kiểu 'vanh' bằng cách ẩn mái đầy và lợp vành
    if (!cuoi) { sub.children.filter(c => c.isGroup && c.userData.dinh).forEach(c => c.removeFromParent()); maiCong(sub, { w: w + 0.2, d: d + 0.2, h: d * 0.42, kieu: 'vanh', dv: 0.36, ngoi: o.ngoi, xa, vi: [0, hT + w / 3 * 0.32 * (xa ? 0.35 : 0.5), 0] }); }
    const yb = y + hT + w / 3 * 0.32 * 0.5 + d * 0.42 * Math.pow(0.36, 1.55);
    if (!cuoi) { const w2 = w * 0.82, d2 = d * 0.82; box(g, w2 + 0.6, 0.25, d2 + 0.6, giaM('sanLau', () => toon(0x5a2a1a)), [0, yb, 0], { outline: xa ? false : 0.01 }); if (!xa) lanCan(g, [[-w2 / 2 - 0.2, yb + 0.12, d2 / 2 + 0.2], [w2 / 2 + 0.2, yb + 0.12, d2 / 2 + 0.2], [w2 / 2 + 0.2, yb + 0.12, -d2 / 2 - 0.2], [-w2 / 2 - 0.2, yb + 0.12, -d2 / 2 - 0.2], [-w2 / 2 - 0.2, yb + 0.12, d2 / 2 + 0.2]], { mau: 0x8a2a1e, cao: 0.8 }); if (o.bien && i === 0) bienHieu(g, o.bien, [0, yb - 0.55, d / 2 + 0.25], { xa, h: 0.9, w: 0.55 * o.bien.length + 0.5 }); w = w2; d = d2; y = yb + 0.12; }
  }
  return g;
}

// ---------- THÁP nhiều tầng (bát giác) ----------
export function thap(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); parent.add(g);
  const n = o.tang || 7, xa = o.xa; let r = o.r || 4, y = 0; const hT = o.hT || r * 0.9; const tuong = giaM('thapT' + (o.mau || ''), () => mT(o.mau || 0xe6dfcf, 'da')), cot = giaM('cot0', () => mT(C.cot, 'go'));
  nenDai(g, { w: r * 2.4, d: r * 2.4, h: 1.0, xa, lanCan: !xa }); y = 1.0;
  for (let i = 0; i < n; i++) { const h = hT * (i === 0 ? 1.3 : 1) * (1 - i * 0.03); mesh(new THREE.CylinderGeometry(r * 0.78, r * 0.8, h, 8), tuong, g, [0, y + h / 2, 0], { rot: [0, Math.PI / 8, 0], outline: xa ? false : 0.01, cast: !xa });
    if (!xa) for (let q = 0; q < 8; q++) { const a = q / 8 * Math.PI * 2 + Math.PI / 8; mesh(new THREE.BoxGeometry(0.2, h, 0.2), cot, g, [Math.cos(a) * r * 0.8, y + h / 2, Math.sin(a) * r * 0.8], { outline: false }); if (q % 2 === 0) { const b = q / 8 * Math.PI * 2; const cm = mesh(new THREE.PlaneGeometry(r * 0.35, h * 0.45), giaM('lothap', () => new THREE.MeshBasicMaterial({ color: 0x2a1a10 })), g, [Math.cos(b) * r * 0.735, y + h * 0.45, Math.sin(b) * r * 0.735], { cast: false }); cm.rotation.y = -b + Math.PI / 2; } }
    if (!(o.gay && i === n - 1)) maiChop(g, { vi: [0, y + h, 0], r: r * 1.35, h: i === n - 1 ? r * 0.9 : r * 0.28, n: 8, ngoi: o.ngoi || 'luc', xa, hoLo: i === n - 1, lift: 0.25 + 0.08 * r });
    y += h + r * 0.15; r *= 0.9; }
  return g;
}

// ---------- ĐÌNH (bát giác/ lục giác/ vuông) ----------
export function dinh(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); parent.add(g); const n = o.n || 8, r = o.r || 2.4, h = o.cot || 3, xa = o.xa;
  mesh(new THREE.CylinderGeometry(r + 0.5, r + 0.6, 0.5, n), giaM('nenD', () => toon(C.da)), g, [0, 0.25, 0], { rot: [0, Math.PI / n, 0], outline: xa ? false : 0.01 });
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + Math.PI / n; mesh(new THREE.CylinderGeometry(0.12, 0.13, h, 10), giaM('cot0', () => mT(C.cot, 'go')), g, [Math.cos(a) * r, 0.5 + h / 2, Math.sin(a) * r], { outline: xa ? false : 0.008 }); }
  mesh(new THREE.CylinderGeometry(r + 0.15, r + 0.15, 0.3, n, 1, true), giaM('xaD', () => { const t = texXa().clone(); t.needsUpdate = true; t.repeat.set(n / 2, 1); return toon(0xffffff, t, { side: THREE.DoubleSide }); }), g, [0, 0.5 + h - 0.15, 0], { rot: [0, Math.PI / n, 0], cast: false });
  maiChop(g, { vi: [0, 0.5 + h, 0], r: r + 1.1, h: r * 0.95, n, ngoi: o.ngoi || 'luc', xa });
  if (!xa && o.ghe !== false) for (let i = 0; i < n; i++) if (i % n !== (o.loVao ?? Math.floor(n / 4))) { const a = (i + 0.5) / n * Math.PI * 2 + Math.PI / n, a0 = i / n * Math.PI * 2 + Math.PI / n; const L = 2 * r * Math.sin(Math.PI / n); const b = mesh(new THREE.BoxGeometry(L * 0.9, 0.08, 0.35), giaM('gheD', () => toon(0x7a3a22)), g, [Math.cos(a) * r * 0.9, 0.95, Math.sin(a) * r * 0.9], { outline: 0.005 }); b.rotation.y = -a + Math.PI / 2; }
  return g;
}

// ---------- SƠN MÔN BÀI LÂU (cổng chào 3 gian 4 trụ / 1 gian 2 trụ) ----------
// o { vi, huong, rong (tổng), cao, gian 1|3, chu (biển giữa), ngoi, da (trụ đá thay gỗ đỏ), xa }
export function baiLau(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const ng = o.gian || 3, R = o.rong || 12, H = o.cao || 8, xa = o.xa, cotM = o.da ? giaM('truDa', () => toon(0xd8d2c2)) : giaM('cot0', () => mT(C.cot, 'go'));
  const xs = ng === 3 ? [-R / 2, -R / 6, R / 6, R / 2] : [-R / 2, R / 2];
  xs.forEach((x, i) => { const giua = ng === 1 || i === 1 || i === 2, h = giua ? H : H * 0.78; box(g, 0.6, h, 0.6, cotM, [x, h / 2, 0], { outline: xa ? false : 0.015, cast: !xa }); box(g, 1.1, 0.9, 1.6, giaM('chanBL', () => toon(0xc8c2b2)), [x, 0.45, 0], { outline: xa ? false : 0.01 }); if (!xa) { mesh(new THREE.BoxGeometry(0.25, 1.6, 1.2), giaM('chanBL', () => toon(0xc8c2b2)), g, [x, 0.8, 0], { rot: [0, 0, 0], outline: 0.008 }); } });
  const nh = ng === 3 ? [[0, R / 3, H], [-R / 3, R / 3, H * 0.78], [R / 3, R / 3, H * 0.78]] : [[0, R, H]];
  const xaM = giaM('xaBL', () => { const t = texXa().clone(); t.needsUpdate = true; return toon(0xffffff, t); });
  for (const [cx, w, h] of nh) { box(g, w + 0.5, 0.5, 0.5, xaM, [cx, h - 1.0, 0], { outline: xa ? false : 0.01, cast: false }); box(g, w + 0.5, 0.4, 0.45, xaM, [cx, h - 2.3, 0], { outline: false, cast: false }); hangDauCung(g, [cx - w / 2, cx - w / 4, cx, cx + w / 4, cx + w / 2], h - 0.75, 0, 0.5, xa); maiCong(g, { w: w + 0.2, d: 1.4, h: 1.0, kieu: 'vu', ngoi: o.ngoi || 'luc', xa, over: 0.8, lift: 0.5, sweep: 0.3, nocThu: false, vi: [cx, h - 0.2, 0] }); }
  const wb = Math.min((ng === 3 ? R / 3 : R) - 0.5, 0.75 * (o.chu || '').length + 0.5), hb = Math.min(1.0, H * 0.14);
  if (o.chu) bienHieu(g, o.chu, [0, H - 1.65 * hb, 0.3], { xa, w: wb, h: hb });
  if (o.chu && o.haiMat !== false) bienHieu(g, o.chu, [0, H - 1.65 * hb, -0.3], { xa, rot: Math.PI, w: wb, h: hb });
  return g;
}

// ---------- HÀNH LANG có mái theo đường pts [[x,z],…] (y = 0) ----------
export function hanhLang(parent, pts, o = {}) {
  const g = new THREE.Group(); parent.add(g); const rong = o.rong || 2.6, h = o.cao || 2.8, xa = o.xa;
  for (let i = 0; i < pts.length - 1; i++) { const a = V(pts[i][0], o.y || 0, pts[i][1]), b = V(pts[i + 1][0], o.y || 0, pts[i + 1][1]); const L = a.distanceTo(b), m = a.clone().add(b).multiplyScalar(0.5);
    const s = new THREE.Group(); s.position.copy(m); s.rotation.y = Math.atan2(b.x - a.x, b.z - a.z) + Math.PI / 2; g.add(s);
    box(s, L + 0.2, 0.3, rong + 0.4, giaM('nenHL', () => toon(C.da)), [0, 0.15, 0], { outline: xa ? false : 0.008 }); const n = Math.max(1, Math.round(L / 3));
    for (let q = 0; q <= n; q++) for (const z of [-rong / 2, rong / 2]) mesh(new THREE.CylinderGeometry(0.11, 0.12, h, 8), giaM('cot0', () => mT(C.cot, 'go')), s, [-L / 2 + q * L / n, 0.3 + h / 2, z], { outline: xa ? false : 0.006, cast: !xa });
    for (const z of [-rong / 2, rong / 2]) box(s, L, 0.22, 0.14, giaM('xaHL', () => { const t = texXa().clone(); t.needsUpdate = true; t.repeat.set(3, 1); return toon(0xffffff, t); }), [0, 0.3 + h - 0.1, z], { outline: false, cast: false });
    maiCong(s, { w: L, d: rong, h: 1.0, kieu: 'hiet', ngoi: o.ngoi || 'luc', xa, over: 0.5, lift: 0.05, sweep: 0, nocThu: false, khongXiVan: true, vi: [0, 0.3 + h, 0] });
    if (!xa && o.lanCan !== false) for (const z of [-rong / 2, rong / 2]) lanCan(s, [[-L / 2, 0.3, z], [L / 2, 0.3, z]], { mau: 0x8a2a1e, cao: 0.5 }); }
  return g;
}

// ---------- CẦU VÒM ĐÁ ----------
export function cauVom(parent, a, b, o = {}) {
  const A = V(...a), Bv = V(...b), L = A.distanceTo(Bv), cao = o.cao ?? L * 0.18, rong = o.rong || 3, xa = o.xa, n = xa ? 16 : 30;
  const g = new THREE.Group(); g.position.copy(A); g.rotation.y = Math.atan2(Bv.x - A.x, Bv.z - A.z); parent.add(g); const dm = giaM('cau', () => toon(0xcfc8b8));
  const sh = new THREE.Shape(); sh.moveTo(0, -0.6); for (let i = 0; i <= n; i++) { const u = i / n; sh.lineTo(u * L, Math.sin(u * Math.PI) * cao + (Bv.y - A.y) * u); } for (let i = n; i >= 0; i--) { const u = i / n; sh.lineTo(u * L, Math.sin(u * Math.PI) * cao * 0.75 - 0.9 - (1 - Math.sin(u * Math.PI)) * 0 + (Bv.y - A.y) * u - Math.sin(u * Math.PI) * cao * 0.5); }
  const m = mesh(new THREE.ExtrudeGeometry(sh, { depth: rong, bevelEnabled: false, curveSegments: 4 }), dm, g, [rong / 2, 0, 0], { rot: [0, -Math.PI / 2, 0], outline: xa ? false : 0.02, cast: !xa });
  if (o.lanCan !== false) for (const sx of [-1, 1]) { const pts = []; for (let i = 0; i <= (xa ? 6 : 12); i++) { const u = i / (xa ? 6 : 12); pts.push([sx * (rong / 2 - 0.1), Math.sin(u * Math.PI) * cao + (Bv.y - A.y) * u, u * L]); } lanCan(g, pts, { xa }); }
  g.userData.diem = u => g.localToWorld(V(0, Math.sin(u * Math.PI) * cao + (Bv.y - A.y) * u, u * L)); return g;
}

// ---------- ĐỒ VẬT sân ----------
export function luHuong(parent, pos, s = 1, o = {}) { // lư hương đồng ba chân, tai, nắp chóp lầu
  const g = new THREE.Group(); g.position.set(...pos); g.scale.setScalar(s); parent.add(g); const d = giaM('dong', () => toon(0x7a5a2a)), d2 = giaM('dong2', () => toon(0xb08a3a));
  for (let i = 0; i < 3; i++) { const a = i * 2.094; mesh(new THREE.CylinderGeometry(0.07, 0.05, 0.5, 6), d, g, [Math.cos(a) * 0.38, 0.25, Math.sin(a) * 0.38], { outline: 0.005 }); }
  mesh(new THREE.SphereGeometry(0.55, 14, 10, 0, 6.283, Math.PI * 0.35, Math.PI * 0.65), d, g, [0, 0.95, 0], { outline: 0.01 }); mesh(new THREE.TorusGeometry(0.5, 0.05, 6, 20), d2, g, [0, 1.1, 0], { rot: [Math.PI / 2, 0, 0] });
  for (const sx of [-1, 1]) mesh(new THREE.TorusGeometry(0.14, 0.04, 6, 10), d2, g, [sx * 0.55, 1.25, 0], { rot: [0, Math.PI / 2, 0] });
  mesh(new THREE.CylinderGeometry(0.2, 0.45, 0.35, 8), d, g, [0, 1.35, 0], { outline: 0.008 }); maiChop(g, { vi: [0, 1.5, 0], r: 0.38, h: 0.3, n: 6, ngoi: 'vang', lift: 0.08, xa: true });
  g.userData.khoi = g.localToWorld(V(0, 1.9, 0)); return g;
}
export function denDa(parent, pos, s = 1, o = {}) { // đèn đá: đế – thân – buồng đèn sáng – mái chóp
  const g = new THREE.Group(); g.position.set(...pos); g.scale.setScalar(s); parent.add(g); const dm = giaM('denDa', () => toon(0xbab4a6));
  mesh(new THREE.CylinderGeometry(0.4, 0.45, 0.25, 6), dm, g, [0, 0.12, 0], { outline: 0.008 }); mesh(new THREE.CylinderGeometry(0.12, 0.16, 1.0, 8), dm, g, [0, 0.75, 0], { outline: 0.006 });
  mesh(new THREE.CylinderGeometry(0.36, 0.3, 0.12, 6), dm, g, [0, 1.3, 0], { outline: 0.006 }); mesh(new THREE.BoxGeometry(0.42, 0.42, 0.42), giaM('buongDen' + (o.sang ? 1 : 0), () => new THREE.MeshBasicMaterial({ color: o.sang ? 0xffc870 : 0x5a5448 })), g, [0, 1.58, 0]);
  for (let q = 0; q < 4; q++) box(g, 0.08, 0.46, 0.08, dm, [Math.cos(q * 1.571 + 0.785) * 0.27, 1.58, Math.sin(q * 1.571 + 0.785) * 0.27], { outline: false });
  maiChop(g, { vi: [0, 1.82, 0], r: 0.5, h: 0.35, n: 6, ngoi: 'xam', lift: 0.1, xa: true, hoLo: false }); mesh(new THREE.SphereGeometry(0.08, 8, 6), dm, g, [0, 2.22, 0]);
  if (o.sang) { const pl = new THREE.PointLight(0xffb060, 1.2, 5, 1.6); pl.position.set(0, 1.58, 0); g.add(pl); } return g;
}
export function coPhuon(parent, pos, o = {}) { // cờ phướn dài dọc, cột đỏ đầu đồng (vải gợn sóng)
  const g = new THREE.Group(); g.position.set(...pos); if (o.rot) g.rotation.y = o.rot; parent.add(g); const H = o.cao || 7;
  mesh(new THREE.CylinderGeometry(0.06, 0.08, H, 8), giaM('cot0', () => mT(C.cot, 'go')), g, [0, H / 2, 0], { outline: 0.005 }); mesh(new THREE.SphereGeometry(0.12, 8, 6), giaM('vangT', () => toon(C.vang)), g, [0, H + 0.08, 0]);
  box(g, 1.1, 0.06, 0.06, giaM('vangT', () => toon(C.vang)), [0.5, H - 0.25, 0], { outline: false });
  const geo = new THREE.PlaneGeometry(0.9, H * 0.55, 4, 12), P = geo.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, Math.sin(P.getY(i) * 1.3 + P.getX(i) * 2) * 0.12); geo.computeVertexNormals();
  const t = canvasTex(64, 256, (c, w, h) => { c.fillStyle = o.mau || '#2a6a5a'; c.fillRect(0, 0, w, h); c.fillStyle = '#e8c860'; c.fillRect(0, 0, w, 10); c.fillRect(0, 0, 5, h); c.fillRect(w - 5, 0, 5, h); c.font = 'bold 40px serif'; c.textAlign = 'center'; [...(o.chu || '恒岳')].forEach((ch, i) => c.fillText(ch, w / 2, 60 + i * 56)); for (let x = 0; x < w; x += 16) { c.beginPath(); c.moveTo(x, h); c.lineTo(x + 8, h - 18); c.lineTo(x + 16, h); c.fill(); } });
  mesh(geo, toon(0xffffff, t, { side: THREE.DoubleSide }), g, [0.5, H - 0.3 - H * 0.275, 0], { cast: false }); return g;
}

// ---------- QUẦN THỂ TÔNG MÔN TRÊN NÚI (hậu cảnh hùng vĩ) ----------
// Núi chính + các tầng đài (sân) dọc trục lên đỉnh, mỗi tầng một điện/ lầu; tháp + đình ở sườn; bậc đá trục giữa; mây quấn.
// o { vi [x,y,z] chân núi, huong (độ, hướng mặt tiền quần thể nhìn về máy), cao (núi), r (bán kính chân), tang (số tầng đài), ngoi, ten (biển điện đỉnh), mauNui, xa (mặc định true) }
export function quanTheNui(k, o) {
  const s = k.scene, g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); s.add(g); const xa = o.xa ?? true;
  const H = o.cao || 60, n = o.tang || 5, ng = o.ngoi || 'luc';
  // núi: khối xoay tiện, sườn trước dốc đều theo trục (mỗi tầng đài lùi dz, cao dy) — bán kính tại độ cao y
  const dy = H * 0.86 / n, dz = o.dz || 17, R = dz / dy * H, rAt = y => R * (1 - y / H) + 4;
  const pts = []; for (let i = 0; i <= 16; i++) { const y = i / 16 * H; pts.push(new THREE.Vector2(rAt(y) * (0.94 + 0.06 * Math.sin(i * 2.1)), y)); } pts.push(new THREE.Vector2(0.1, H + 2));
  const geo = new THREE.LatheGeometry(pts, 24), P = geo.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), y = P.getY(i); const nn = 1 + 0.16 * Math.sin(x * 0.11 + y * 0.13) * Math.cos(z * 0.09 - y * 0.07); P.setX(i, x * nn); P.setZ(i, z * nn); } geo.computeVertexNormals();
  const mauN = new THREE.Color(o.mauNui || 0x5d7466); mesh(geo, toon(mauN), g, [0, 0, 0], { cast: false });
  // mỏm đá phụ hai bên (núi non trùng điệp)
  for (const [x, z, r, h] of [[-R * 0.75, -R * 0.2, R * 0.35, H * 0.7], [R * 0.8, -R * 0.1, R * 0.3, H * 0.62], [-R * 0.35, -R * 0.6, R * 0.4, H * 1.1]]) { const q = []; for (let i = 0; i <= 8; i++) { const y = i / 8; q.push(new THREE.Vector2(r * Math.pow(1 - y, 0.8) + 0.5, y * h)); } mesh(new THREE.LatheGeometry(q, 14), toon(mauN.clone().lerp(new THREE.Color(0x9aa8b8), 0.25)), g, [x, 0, z], { cast: false }); }
  // các tầng đài dọc trục +z
  const tang = []; for (let i = 0; i < n; i++) { const yi = (i + 0.6) * dy; tang.push([yi, rAt(yi) - 5]); }
  const WT = 36, DT = 13;
  tang.forEach(([yi, zi], i) => { const last = i === n - 1;
    mesh(new THREE.BoxGeometry(WT - 2, yi, DT - 1), toon(0x7e786c), g, [0, yi / 2, zi], { cast: false }); // tường chắn đá dưới đài
    nenDai(g, { vi: [0, yi, zi], w: WT, d: DT, h: 1.0, xa: true });
    const y1 = yi + 1.0; if (last) dien(g, { vi: [0, y1, zi - 1], gian: 7, rg: 3.2, sau: 3, cot: 3.8, nen: 1.2, kep: true, kieu: 'vu', ngoi: o.ngoiDinh || 'vang', bien: o.ten, xa: true });
    else if (i % 2) lauCac(g, { vi: [0, y1, zi - 1], w: 12, d: 8.4, tang: 2, hT: 3.4, ngoi: ng, xa: true, nen: 0 });
    else dien(g, { vi: [0, y1, zi - 1], gian: 5, rg: 3.4, sau: 3, cot: 3.6, nen: 0.8, kep: i === 0, ngoi: ng, xa: true });
    for (const sx of [-1, 1]) phong(g, { vi: [sx * 14.5, y1, zi - 1.5], huong: -sx * 90, w: 8, d: 4, h: 2.8, ngoi: ng, xa: true, hien: false });
    if (i < n - 1) { const [y2, z2] = tang[i + 1]; for (const sx of [-1, 1]) bacDa(g, [sx * 10, y1, zi - 1], [sx * 10, y2 + 1.0, z2 + DT / 2], { rong: 2.6, xa: true, n: Math.round((y2 - y1) / 0.5) }); }
  });
  // tháp + đình sườn núi, sơn môn bài lâu dưới chân trục
  const [yT, zT] = tang[Math.min(1, n - 1)]; thap(g, { vi: [-24, yT + 1, zT - 2], r: 2.6, tang: 7, ngoi: ng, xa: true });
  mesh(new THREE.CylinderGeometry(5, 7, yT + 1, 8), toon(mauN.clone().multiplyScalar(0.85)), g, [-24, (yT + 1) / 2, zT - 2], { cast: false });
  const [yD, zD] = tang[Math.min(2, n - 1)]; dinh(g, { vi: [24, yD, zD - 2], r: 2.4, cot: 3, ngoi: ng, xa: true });
  mesh(new THREE.CylinderGeometry(4, 6, yD, 8), toon(mauN.clone().multiplyScalar(0.85)), g, [24, yD / 2, zD - 2], { cast: false });
  const z0 = tang[0][1] + DT / 2; baiLau(g, { vi: [0, 0, z0 + 22], rong: 14, cao: 9, chu: o.sonMon || '恒岳派', ngoi: ng, xa: true });
  mesh(new THREE.BoxGeometry(12, 0.3, 24), toon(0xc8c2b2), g, [0, 0.15, z0 + 12], { cast: false });
  bacDa(g, [0, 0, z0 + tang[0][0] * 1.9], [0, tang[0][0] + 1.0, z0], { rong: 6, xa: true, lanCan: true });
  // thác từ sườn + mây quấn ngang sườn
  if (o.thac !== false) { mesh(new THREE.PlaneGeometry(3, H * 0.5), new THREE.MeshBasicMaterial({ color: 0xe8f2f8, transparent: true, opacity: 0.85 }), g, [R * 0.42, H * 0.3, rAt(H * 0.3) * 0.72], { rot: [-Math.atan(dy / dz) * 0.6, 0.55, 0], cast: false }); }
  if (o.may !== false && k.DUST) { const W0 = new THREE.Vector3(); g.updateMatrixWorld(true); const C0 = []; for (let i = 0; i < 26; i++) { const y = H * (0.2 + hash(i, 5) * 0.6), a = hash(i, 6) * 6.283, r = rAt(y) + 4; C0.push(g.localToWorld(V(Math.cos(a) * r, y, Math.sin(a) * r)).toArray().concat([10 + hash(i, 7) * 10])); }
    const mau = /dem/.test(k.gio || '') ? [0.3, 0.35, 0.5] : k.gio === 'hoang-hon' ? [0.92, 0.72, 0.68] : [0.93, 0.95, 0.98]; k.capNhat.push(t => { for (const [x, y, z, c] of C0) k.DUST.emit(V(x + Math.sin(t * 0.08 + c) * 3, y, z), c, mau, 0.3); }); }
  phoiCanhXa(k, g, o.suong ?? 0.45, o.mauSuong);
  g.userData.dinh = g.localToWorld(V(0, tang[n - 1][0] + 12, tang[n - 1][1])); return g;
}
// phối cảnh khí quyển cho khối hậu cảnh: tắt sương của cảnh (để đặt xa hơn tầm sương) và tự pha màu về màu trời theo `f` (0 rõ … 1 mất hẳn)
export function phoiCanhXa(k, g, f = 0.45, mau) {
  const c = mau ? new THREE.Color(...[].concat(mau)) : (k.scene.fog ? k.scene.fog.color.clone() : new THREE.Color(0xc8d4e0)); const map = new Map();
  g.traverse(m => { if (!m.isMesh || !m.material) return; const a = m.material; if (a.side === THREE.BackSide) return; let b = map.get(a); if (!b) { b = a.clone(); b.fog = false; if (b.color) b.color.lerp(c, f); if (b.emissive && !a.isMeshBasicMaterial) b.emissive.copy(c).multiplyScalar(f * 0.35); map.set(a, b); } m.material = b; });
}

// ---------- NỘI THẤT ĐIỆN ----------
// trần tảo tỉnh: ô vuông lục-lam viền vàng, giữa hoa tròn
export const texTaoTinh = (rep = [6, 4]) => giaM('tt' + rep, () => { const t = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#3a2a1a'; g.fillRect(0, 0, w, h); g.fillStyle = '#1f4a52'; g.fillRect(10, 10, w - 20, h - 20); g.strokeStyle = '#d8a838'; g.lineWidth = 6; g.strokeRect(14, 14, w - 28, h - 28); g.fillStyle = '#24406e'; g.beginPath(); g.arc(w / 2, h / 2, 74, 0, 7); g.fill(); g.lineWidth = 5; g.stroke();
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; g.fillStyle = i % 2 ? '#c23a2a' : '#e0b040'; g.beginPath(); g.ellipse(w / 2 + Math.cos(a) * 44, h / 2 + Math.sin(a) * 44, 20, 10, a, 0, 7); g.fill(); } g.fillStyle = '#f0c850'; g.beginPath(); g.arc(w / 2, h / 2, 18, 0, 7); g.fill(); for (const [x, y] of [[30, 30], [w - 30, 30], [30, h - 30], [w - 30, h - 30]]) { g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); return t; });
// bích hoạ sơn thuỷ (núi tiên, mây, hạc) viền vàng
export const texBichHoa = (seed = 3) => giaM('bh' + seed, () => canvasTex(1024, 512, (g, w, h) => { const r = rnd(seed); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#e8dcc0'); gr.addColorStop(1, '#cdbb94'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let l = 0; l < 3; l++) { g.fillStyle = ['rgba(120,140,130,0.45)', 'rgba(70,100,90,0.6)', 'rgba(40,60,55,0.75)'][l]; for (let i = 0; i < 6; i++) { const x0 = r() * w, hh = h * (0.35 + 0.2 * l + r() * 0.25), ww = 90 + r() * 160; g.beginPath(); g.moveTo(x0 - ww, h); for (let q = 0; q <= 24; q++) { const u = q / 24 * 2 - 1, y = h - hh * Math.pow(Math.cos(u * Math.PI / 2), 1.6) * (0.82 + 0.18 * Math.sin(q * 2.7 + i)) - (q % 3 === 1 ? 8 * r() : 0); g.lineTo(x0 + u * ww, y); } g.lineTo(x0 + ww, h); g.fill(); } g.fillStyle = 'rgba(245,240,225,0.7)'; for (let i = 0; i < 8; i++) { g.beginPath(); g.ellipse(r() * w, h * (0.45 + 0.15 * l), 60 + r() * 90, 10 + r() * 8, 0, 0, 7); g.fill(); } }
  g.strokeStyle = '#2a2a2a'; g.lineWidth = 2; for (let i = 0; i < 5; i++) { const x = 200 + r() * 600, y = 60 + r() * 120; g.beginPath(); g.moveTo(x - 14, y); g.quadraticCurveTo(x, y - 8, x + 14, y); g.stroke(); }
  g.fillStyle = '#b02a1a'; g.fillRect(w - 80, 40, 26, 26); g.strokeStyle = '#c89a30'; g.lineWidth = 16; g.strokeRect(8, 8, w - 16, h - 16); }));
// tượng tiên hiền ngồi (đồng thếp vàng): bệ đá – đài sen – thân áo – đầu búi tóc – hào quang – tay cầm kiếm/ phất trần
export function tuongTienHien(parent, pos, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = o.rot || 0; g.scale.setScalar(o.co || 1); parent.add(g); const sd = o.seed || 1;
  const dong = giaM('tuongD' + (o.mau || 0), () => toon(o.mau || 0xb08a40)), toi = giaM('tuongT' + (o.mau || 0), () => toon(new THREE.Color(o.mau || 0xb08a40).multiplyScalar(0.62))), da = giaM('bePho', () => toon(0x8a8478)), ol = 0.012;
  box(g, 1.7, 1.0, 1.5, da, [0, 0.5, 0], { outline: ol }); box(g, 1.9, 0.14, 1.7, da, [0, 1.05, 0], { outline: false });
  for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; mesh(new THREE.SphereGeometry(0.28, 8, 6), toi, g, [Math.cos(a) * 0.62, 1.2, Math.sin(a) * 0.5], { scale: [1, 0.45, 1.2], outline: false }); } // đài sen
  mesh(new THREE.CylinderGeometry(0.75, 0.8, 0.45, 14), dong, g, [0, 1.42, 0.05], { scale: [1, 1, 0.75], outline: ol }); // chân xếp bằng
  mesh(new THREE.CylinderGeometry(0.34, 0.62, 1.3, 14), dong, g, [0, 2.2, 0], { outline: ol }); // thân áo
  mesh(new THREE.SphereGeometry(0.36, 12, 8), dong, g, [0, 2.85, 0], { scale: [1.35, 0.5, 0.9], outline: false }); // vai
  mesh(new THREE.SphereGeometry(0.24, 14, 10), dong, g, [0, 3.22, 0.02], { scale: [0.92, 1.1, 0.95], outline: ol }); // đầu
  mesh(new THREE.CylinderGeometry(0.07, 0.1, 0.2, 8), toi, g, [0, 3.5, -0.02], { outline: false }); mesh(new THREE.BoxGeometry(0.05, 0.05, 0.3), toi, g, [0, 3.56, -0.02], { outline: false }); // búi tóc + trâm
  mesh(new THREE.ConeGeometry(0.06, 0.22, 6), toi, g, [0, 3.0, 0.2], { rot: [Math.PI + 0.2, 0, 0], outline: false }); // râu
  const tay = hash(sd, 3) > 0.5; for (const sx of [-1, 1]) mesh(new THREE.CylinderGeometry(0.11, 0.16, 0.8, 8), dong, g, [sx * 0.45, 2.35, 0.22], { rot: [0.9, 0, sx * 0.35], outline: false });
  if (tay) box(g, 0.05, 1.3, 0.04, toi, [0.15, 2.5, 0.5], { rot: [0.15, 0, -0.15], outline: false });
  else { mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.5, 5), toi, g, [0.1, 2.4, 0.45], { rot: [0.5, 0, 0.3], outline: false }); mesh(new THREE.ConeGeometry(0.08, 0.5, 6), giaM('phat', () => toon(0xe8e4da)), g, [0.2, 2.15, 0.6], { rot: [2.4, 0, 0.3], outline: false }); }
  if (o.haoQuang !== false) { mesh(new THREE.TorusGeometry(0.55, 0.05, 6, 28), giaM('vangT', () => toon(C.vang)), g, [0, 3.25, -0.35], { outline: false, cast: false }); mesh(new THREE.CircleGeometry(0.52, 24), giaM('hq', () => new THREE.MeshBasicMaterial({ color: 0xf0c060, transparent: true, opacity: 0.25 })), g, [0, 3.25, -0.37], { cast: false }); }
  return g;
}
// cột điện: tròn son, đai vàng, chân đá tảng; o.rong = rồng vàng quấn (cột cạnh ngai)
export function cotDien(parent, pos, h, r = 0.3, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const vg = giaM('vangT', () => toon(C.vang));
  mesh(new THREE.CylinderGeometry(r, r * 1.05, h, 16), giaM('cot0', () => mT(C.cot, 'go')), g, [0, h / 2, 0], { outline: 0.012 });
  mesh(new THREE.CylinderGeometry(r * 1.5, r * 1.6, 0.35, 16), giaM('chanCot', () => toon(0xd8d2c4)), g, [0, 0.17, 0], { outline: 0.01 });
  for (const y of [h - 0.5, h - 0.9, 0.55]) mesh(new THREE.CylinderGeometry(r * 1.04, r * 1.04, 0.12, 16), vg, g, [0, y, 0], { outline: false, cast: false });
  if (o.rong) { const pts = []; for (let i = 0; i <= 60; i++) { const u = i / 60, a = u * Math.PI * 5; pts.push(V(Math.cos(a) * r * 1.15, 0.8 + u * (h - 2), Math.sin(a) * r * 1.15)); } mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, r * 0.22, 8), vg, g, [0, 0, 0], { outline: 0.006 }); mesh(new THREE.SphereGeometry(r * 0.45, 10, 8), vg, g, [pts[60].x, pts[60].y + 0.1, pts[60].z], { scale: [1, 0.8, 1.5], outline: 0.006 }); }
  return g;
}
// ghế trưởng lão (gỗ hồng sắc, lưng chạm, tay vịn) + bàn trà; o.vua = ghế chưởng môn lưng cao thếp vàng, đệm đỏ
export function gheTL(parent, pos, rot = 0, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = rot; parent.add(g); const go = giaM('gheTL', () => toon(0x5a1e12)), vg = giaM('vangT', () => toon(C.vang)), c = o.vua ? 1.25 : 1;
  box(g, 0.75 * c, 0.1, 0.62 * c, go, [0, 0.5, 0], { outline: 0.008 }); for (const [a, b] of [[-0.33, -0.27], [0.33, -0.27], [-0.33, 0.27], [0.33, 0.27]]) box(g, 0.07, 0.5, 0.07, go, [a * c, 0.25, b * c], { outline: false });
  box(g, 0.75 * c, (o.vua ? 1.5 : 0.9), 0.08, go, [0, 0.55 + (o.vua ? 0.75 : 0.45), -0.3 * c], { outline: 0.008 });
  if (o.vua) { const t = giaM('lungNgai', () => canvasTex(128, 256, (q, W, H) => { q.fillStyle = '#4a140c'; q.fillRect(0, 0, W, H); q.fillStyle = '#c8962e'; q.fillRect(10, 10, W - 20, H - 20); q.strokeStyle = '#6a3a10'; q.lineWidth = 5; q.strokeRect(18, 18, W - 36, H - 36); q.beginPath(); q.arc(W / 2, H * 0.42, 34, 0, 7); q.stroke(); q.lineWidth = 7; q.beginPath(); for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 3.6; q.lineTo(W / 2 + Math.cos(a) * (10 + i * 0.4), H * 0.42 + Math.sin(a) * (10 + i * 0.4)); } q.stroke(); for (let y = H * 0.7; y < H - 24; y += 14) { q.beginPath(); q.moveTo(24, y); q.bezierCurveTo(W * 0.3, y - 10, W * 0.7, y + 10, W - 24, y); q.stroke(); } }));
    mesh(new THREE.PlaneGeometry(0.75 * c - 0.08, 1.42), giaM('lungNgaiM', () => toon(0xffffff, t)), g, [0, 1.3, -0.3 * c + 0.045], { cast: false }); for (const sx of [-1, 1]) mesh(new THREE.SphereGeometry(0.08, 8, 6), vg, g, [sx * 0.47 * c, 2.08, -0.3 * c], { outline: false }); } if (!o.vua) box(g, 0.4, 0.5, 0.02, giaM('gheTam', () => toon(0x8a3a22)), [0, 1.05, -0.25], { outline: false });
  for (const sx of [-1, 1]) box(g, 0.07, 0.3, 0.6 * c, go, [sx * 0.37 * c, 0.7, 0], { outline: false });
  if (o.vua) { mesh(new THREE.TorusGeometry(0.3, 0.05, 6, 16, Math.PI), vg, g, [0, 2.0, -0.3 * c], { outline: false }); box(g, 0.85, 0.06, 0.7, giaM('dem', () => toon(0xa8201a)), [0, 0.58, 0], { outline: false }); }
  if (o.ban) { const b = new THREE.Group(); b.position.set(0.75, 0, 0); g.add(b); box(b, 0.45, 0.05, 0.45, go, [0, 0.6, 0], { outline: 0.006 }); for (const [a, q] of [[-0.18, -0.18], [0.18, -0.18], [-0.18, 0.18], [0.18, 0.18]]) box(b, 0.04, 0.6, 0.04, go, [a, 0.3, q], { outline: false }); mesh(new THREE.CylinderGeometry(0.05, 0.04, 0.07, 10), giaM('chen', () => toon(0xf0ece2)), b, [0.05, 0.66, 0], { outline: false }); }
  return g;
}
// đèn đồng cao: đế – thân – đĩa dầu; trả về vị trí ngọn lửa
export function denDong(parent, pos, cao = 1.4) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const d = giaM('dong', () => toon(0x7a5a2a)), d2 = giaM('dong2', () => toon(0xb08a3a));
  mesh(new THREE.CylinderGeometry(0.1, 0.3, 0.2, 8), d, g, [0, 0.1, 0], { outline: 0.005 }); mesh(new THREE.CylinderGeometry(0.035, 0.05, cao, 8), d, g, [0, 0.2 + cao / 2, 0], { outline: 0.004 });
  mesh(new THREE.SphereGeometry(0.08, 8, 6), d2, g, [0, 0.2 + cao * 0.55, 0], { outline: false }); mesh(new THREE.CylinderGeometry(0.2, 0.08, 0.1, 12), d2, g, [0, 0.25 + cao, 0], { outline: 0.004 });
  return V(pos[0], pos[1] + 0.34 + cao, pos[2]);
}

// ---------- PHẾ TÍCH ----------
// nhà đổ nát: nền đá nứt, cột gãy (có cột đổ nằm), tường gạch đầu răng cưa, mảng mái sập nghiêng, ngói vỡ rải, dây leo
// o { vi, huong (độ), w, d, h (cao cột), seed, reu 0..1, mai (xác suất còn mảng mái), xa }
export function nhaDo(parent, o) {
  const g = new THREE.Group(); g.position.set(...o.vi); g.rotation.y = deg(o.huong || 0); parent.add(g);
  const w = o.w || 6, d = o.d || 4, h = o.h || 3, sd = o.seed || 1, xa = o.xa, r = rnd(sd * 7 + 3), reu = o.reu ?? 0.6, ol = xa ? false : 0.006;
  const daN = giaM('daNen', () => toon(0x6e6a60)), cot = giaM('cotDo', () => toon(0x6a3a2c)), gach = giaM('gachDo' + reu, () => mT(new THREE.Color(0x9a8e82).lerp(new THREE.Color(0x4e6a3a), reu * 0.35), 'gach')), laM = giaM('laDo', () => toon(0x3e6a2c));
  box(g, w + 1, 0.35, d + 1, daN, [0, 0.17, 0], { outline: ol, rot: [(r() - 0.5) * 0.04, 0, (r() - 0.5) * 0.04] });
  // cột quanh chu vi
  const nc = Math.max(2, Math.round(w / 2.4)); const cots = [];
  for (let i = 0; i <= nc; i++) for (const z of [-d / 2, d / 2]) cots.push([-w / 2 + i * w / nc, z]);
  for (const [x, z] of cots) { const u = r(); if (u < 0.22) { const L = h * (0.5 + r() * 0.5); mesh(new THREE.CylinderGeometry(0.17, 0.19, L, 8), cot, g, [x + (r() - 0.5) * 1.2, 0.5, z + (z > 0 ? 1 : -1) * (0.6 + r())], { rot: [0, 0, Math.PI / 2], outline: ol }).rotation.y = r() * 3; continue; }
    const L = u > 0.7 ? h : h * (0.15 + r() * 0.6); mesh(new THREE.CylinderGeometry(0.17, 0.19, L, 8), cot, g, [x, 0.35 + L / 2, z], { rot: [(r() - 0.5) * 0.08, 0, (r() - 0.5) * 0.08], outline: ol, cast: !xa });
    mesh(new THREE.CylinderGeometry(0.28, 0.3, 0.22, 8), daN, g, [x, 0.46, z], { outline: false, cast: false }); }
  // tường gạch đầu răng cưa (mặt sau + một hồi)
  const tuong = (L, H, pos, rot) => { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(L, 0); let x = L; sh.lineTo(L, H * (0.3 + r() * 0.7)); while (x > 0) { x -= 0.4 + r() * 0.9; sh.lineTo(Math.max(0, x), H * (0.25 + r() * 0.75)); } sh.lineTo(0, 0);
    const m = mesh(new THREE.ExtrudeGeometry(sh, { depth: 0.38, bevelEnabled: false }), gach, g, pos, { rot: [0, rot, 0], outline: ol, cast: !xa }); return m; };
  tuong(w, h * 1.05, [-w / 2, 0.35, -d / 2 - 0.19], 0); if (r() < 0.7) tuong(d * (0.5 + r() * 0.5), h * 0.9, [w / 2 + 0.19 * 0, 0.35, d / 2], Math.PI / 2);
  // mảng mái sập: một nửa mái nghiêng tựa lên tường, góc chạm đất
  if (r() < (o.mai ?? 0.55)) { const p = maiCong(g, { w: w * (0.5 + r() * 0.4), d: d * 0.9, h: d * 0.35, kieu: 'hiet', ngoi: 'den', cu: 0.9, reu, xa: true, nocThu: false, khongXiVan: true, vi: [(r() - 0.5) * w * 0.3, 0.2 + h * (0.35 + r() * 0.4), (r() - 0.5) * 0.6] }); p.rotation.set((r() - 0.5) * 0.5, (r() - 0.5) * 0.4, (r() < 0.5 ? 1 : -1) * (0.25 + r() * 0.3)); }
  // ngói vỡ + gạch rải quanh
  if (!xa) { const n = 26, im = new THREE.InstancedMesh(new THREE.BoxGeometry(0.28, 0.06, 0.2), giaM('ngoiVo', () => toon(0x3a3a3e)), n), im2 = new THREE.InstancedMesh(new THREE.BoxGeometry(0.3, 0.14, 0.16), gach, n), O = new THREE.Object3D();
    for (let i = 0; i < n; i++) { for (const [m, y] of [[im, 0.03], [im2, 0.07]]) { const a = r() * 6.283, R = 0.4 + r() * (Math.max(w, d) * 0.7); O.position.set(Math.cos(a) * R, y + (R < w / 2 ? 0.35 : 0), Math.sin(a) * R * 0.8); O.rotation.set((r() - 0.5) * 0.6, r() * 3, (r() - 0.5) * 0.6); O.updateMatrix(); m.setMatrixAt(i, O.matrix); } }
    g.add(im, im2);
    // dây leo rủ trên tường + đám cỏ trên nền
    for (let i = 0; i < 4; i++) { const x0 = -w / 2 + r() * w, pts = []; for (let q = 0; q <= 8; q++) pts.push(V(x0 + Math.sin(q * 1.3 + i) * 0.15, 0.35 + h * (1 - q / 8) * (0.6 + 0.3 * r()), -d / 2 + 0.02 + 0.03 * q / 8)); mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, 0.025, 4), laM, g, [0, 0, 0], { outline: false, cast: false });
      for (let q = 0; q < 5; q++) { const p = pts[1 + q]; mesh(new THREE.SphereGeometry(0.1 + r() * 0.08, 5, 4), laM, g, [p.x + (r() - 0.5) * 0.2, p.y, p.z + 0.05], { scale: [1.4, 0.8, 0.5], outline: false, cast: false }); } }
    for (let i = 0; i < 6; i++) mesh(new THREE.ConeGeometry(0.2 + r() * 0.2, 0.35, 5), laM, g, [(r() - 0.5) * w, 0.45, (r() - 0.5) * d], { outline: false, cast: false }); }
  return g;
}
// tường thành đổ: đoạn tường gạch dài đầu răng cưa + lỗ châu mai còn sót, xa = bản nhẹ
export function tuongThanhDo(parent, a, b, o = {}) {
  const A = V(a[0], 0, a[1]), B = V(b[0], 0, b[1]), L = A.distanceTo(B), H = o.cao || 7, r = rnd(o.seed || 5);
  const g = new THREE.Group(); g.position.copy(A); g.rotation.y = -Math.atan2(B.z - A.z, B.x - A.x); parent.add(g);
  const sh = new THREE.Shape(); sh.moveTo(0, 0); let x = 0; while (x < L) { const y = r() < 0.25 ? H * (0.1 + r() * 0.3) : H * (0.75 + r() * 0.25); sh.lineTo(x, y); x += 1 + r() * 3; if (y > H * 0.7) { sh.lineTo(x, y); sh.lineTo(x, y + 0.9); x += 1.2; sh.lineTo(x, y + 0.9); sh.lineTo(x, y); } } sh.lineTo(L, H * 0.5); sh.lineTo(L, 0); sh.lineTo(0, 0);
  mesh(new THREE.ExtrudeGeometry(sh, { depth: o.day || 3, bevelEnabled: false }), giaM('thanhDo', () => toon(0x6e665a)), g, [0, 0, 0], { outline: o.xa ? false : 0.02, cast: !o.xa });
  return g;
}

// sư tử đá canh cổng: bệ tu di – thân ngồi chồm – bờm xoăn (cụm cầu) – đầu to mắt lồi – miệng há – chân trước đè tú cầu (đực) / sư tử con (cái)
// o { rot, co, cai (cái: đè sư tử con), mau }
export function suTuDa(parent, pos, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); g.rotation.y = o.rot || 0; g.scale.setScalar(o.co || 1); parent.add(g);
  const da = giaM('stDa' + (o.mau || 0), () => toon(o.mau || 0x9a968c)), toi = giaM('stToi' + (o.mau || 0), () => toon(new THREE.Color(o.mau || 0x9a968c).multiplyScalar(0.7))), ol = 0.012, sx = o.cai ? -1 : 1;
  box(g, 1.1, 0.25, 1.3, toi, [0, 0.12, 0], { outline: ol }); box(g, 0.9, 0.45, 1.1, da, [0, 0.47, 0], { outline: ol }); box(g, 1.05, 0.14, 1.25, toi, [0, 0.76, 0], { outline: false }); // bệ
  mesh(new THREE.SphereGeometry(0.38, 12, 10), da, g, [0, 1.12, -0.18], { scale: [1.0, 0.85, 1.25], outline: ol }); // mông + chân sau
  mesh(new THREE.CylinderGeometry(0.26, 0.34, 0.75, 10), da, g, [0, 1.42, 0.02], { rot: [0.25, 0, 0], outline: ol }); // ngực
  for (const s of [-1, 1]) mesh(new THREE.CylinderGeometry(0.09, 0.11, 0.6, 8), da, g, [s * 0.2, 1.1, 0.3], { outline: false }); // chân trước
  const dau = new THREE.Group(); dau.position.set(0, 1.95, 0.18); g.add(dau);
  mesh(new THREE.SphereGeometry(0.3, 12, 10), da, dau, [0, 0, 0], { scale: [1.1, 1.0, 0.95], outline: ol });
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; mesh(new THREE.SphereGeometry(0.1, 7, 5), toi, dau, [Math.cos(a) * 0.3, Math.sin(a) * 0.3 + 0.02, -0.08], { outline: false }); } // bờm xoăn
  for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.06, 8, 6), toi, dau, [s * 0.11, 0.08, 0.27], { outline: false }); // mắt lồi
  mesh(new THREE.SphereGeometry(0.13, 10, 8), da, dau, [0, -0.08, 0.27], { scale: [1.3, 0.8, 0.9], outline: false }); mesh(new THREE.BoxGeometry(0.2, 0.05, 0.06), giaM('mieng', () => toon(0x4a3a30)), dau, [0, -0.16, 0.32], { outline: false }); // mõm + miệng há
  if (o.cai) { mesh(new THREE.SphereGeometry(0.13, 10, 8), da, g, [sx * 0.2, 0.95, 0.45], { outline: false }); mesh(new THREE.SphereGeometry(0.09, 10, 8), da, g, [sx * 0.2, 1.1, 0.52], { outline: false }); }
  else mesh(new THREE.SphereGeometry(0.16, 12, 10), toi, g, [sx * 0.24, 0.98, 0.45], { outline: 0.006 }); // tú cầu
  return g;
}

// vách khung gỗ tường vôi (nội thất phòng tông môn/ khách điếm): cột + xà gỗ thẫm chia ô vôi ngà, chân ván gỗ cao ~0,8 m. dai = chiều dài vách (m), cao = chiều cao vách
const _texVach = () => giaM('vachGo', () => canvasTex(512, 280, (g, w, h) => { const r = rnd(17);
  g.fillStyle = '#cdbf9f'; g.fillRect(0, 0, w, h); for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${r() < 0.55 ? '150,130,98' : '236,226,200'},${0.06 + r() * 0.12})`; g.fillRect(r() * w, r() * h, 3 + r() * 18, 2 + r() * 7); } const gr = g.createLinearGradient(0, 0, 0, h * 0.71); gr.addColorStop(0, 'rgba(90,70,45,0.18)'); gr.addColorStop(1, 'rgba(90,70,45,0.02)'); g.fillStyle = gr; g.fillRect(0, 0, w, h * 0.71);
  const go = '#4a2a18', go2 = '#6a3e24', yV = h * 0.71; g.fillStyle = go2; g.fillRect(0, yV, w, h - yV); for (let x = 0; x < w; x += 64) { g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(x, yV, 3, h - yV); g.strokeStyle = 'rgba(30,15,8,0.45)'; g.lineWidth = 2; g.strokeRect(x + 10, yV + 12, 44, h - yV - 24); }
  g.fillStyle = go; g.fillRect(0, yV - 8, w, 12); g.fillRect(0, 0, w, 14); g.fillRect(0, h * 0.36, w, 8); g.fillRect(0, 0, 16, h); g.fillRect(w / 2 - 8, 0, 16, h); })); // mỗi ô lặp = 2,5 m
export function matVach(dai = 5, cao = 2.8) { const t = _texVach().clone(); t.needsUpdate = true; t.wrapS = THREE.RepeatWrapping; t.repeat.set(Math.max(1, dai / 2.5), 1); return toon(0xffffff, t); }
// cột gỗ góc phòng/ giữa vách (khối thật có bóng, khớp kẻ dọc của vách)
export function cotPhong(parent, pos, cao = 2.8) { return box(parent, 0.16, cao, 0.16, giaM('cotPhong', () => toon(0x4a2a18)), [pos[0], cao / 2, pos[2]], { outline: 0.006 }); }

// ---------- NÚI ĐÁ TIÊN SƠN (thay núi chóp hình nón) ----------
// khối núi kiểu Hoàng Sơn/ Trương Gia Giới: 3–7 cột đá dựng đứng sát nhau, khe nứt dọc, vân tầng ngang, chân loe, đỉnh bằng phủ cỏ (+ tùng nếu gần)
// o { r (bán kính khối), h (cao), seed, mau (đá), co (màu cỏ đỉnh), n (số cột), tung (số tùng trên đỉnh, mặc định 0), xa, suong 0..1 (pha màu trời) }
export function nuiDa(parent, pos, o = {}) {
  const g = new THREE.Group(); g.position.set(...pos); parent.add(g); const r0 = o.r || 10, H = o.h || 30, sd = o.seed || 1, R = rnd(sd * 31 + 7), xa = o.xa;
  const daC = new THREE.Color(o.mau || 0x7a786e), coC = new THREE.Color(o.co || 0x5a7a44), toiC = daC.clone().multiplyScalar(0.55), sangC = daC.clone().lerp(new THREE.Color(0xd8d2c4), 0.25);
  const mat = giaM('nuiDa' + (o.mau || 0) + (o.co || 0), () => mT(0xffffff, 'nui', { vertexColors: true }));
  const n = o.n || 3 + Math.floor(R() * 4);
  for (let c = 0; c < n; c++) {
    const a = R() * 6.283, d = c ? r0 * (0.35 + R() * 0.45) : 0, rr = r0 * (c ? 0.32 + R() * 0.25 : 0.5), hh = H * (c ? 0.45 + R() * 0.5 : 1);
    const seg = xa ? 10 : 16, hs = xa ? 10 : 18, geo = new THREE.CylinderGeometry(rr * 0.78, rr * 1.25, hh, seg, hs, false), P = geo.attributes.position, col = new Float32Array(P.count * 3), k0 = R() * 50;
    for (let i = 0; i < P.count; i++) { let x = P.getX(i), y = P.getY(i), z = P.getZ(i); const v = (y + hh / 2) / hh, ang = Math.atan2(z, x), rad = Math.hypot(x, z);
      if (rad < 1e-3) { // nắp: vòm thấp lồi lõm
        P.setY(i, y + rr * 0.18 * (1 + Math.sin(k0 + x))); col.set([coC.r, coC.g, coC.b], i * 3); continue; }
      const khe = Math.pow(Math.abs(Math.sin(ang * (3 + (c % 3)) + k0 + v * 0.8)), 0.35); // khe nứt dọc
      const tang = 0.06 * Math.sin(v * 22 + k0) + 0.04 * Math.sin(v * 57 + ang * 2); // vân tầng
      const loe = 1 + 0.35 * Math.pow(1 - v, 3); // chân loe
      const f = loe * (0.82 + 0.18 * khe + tang + 0.1 * Math.sin(ang * 7 + v * 5 + k0));
      P.setX(i, x * f); P.setZ(i, z * f);
      const t = clamp(0.35 + 0.65 * khe + tang * 3, 0, 1); const cc = toiC.clone().lerp(sangC, t); if (v > 0.93) cc.lerp(coC, (v - 0.93) / 0.07 * 0.8); else if (v < 0.12) cc.lerp(coC.clone().multiplyScalar(0.8), (0.12 - v) / 0.12 * 0.5);
      col.set([cc.r, cc.g, cc.b], i * 3); }
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); geo.computeVertexNormals();
    const m = mesh(geo, mat, g, [Math.cos(a) * d, hh / 2, Math.sin(a) * d], { cast: !xa, outline: false }); m.rotation.y = R() * 6;
    if (!xa && (o.tung || 0) > 0 && c < 3) for (let q = 0; q < o.tung; q++) { const b = R() * 6.283, e = R() * rr * 0.6; if (g.userData.tung === undefined) g.userData.tung = []; g.userData.tung.push([pos[0] + Math.cos(a) * d + Math.cos(b) * e, pos[1] + hh + rr * 0.15, pos[2] + Math.sin(a) * d + Math.sin(b) * e, 0.6 + R() * 0.5 + hh / 60]); }
  }
  return g;
}

// ---------- PHỐ XA (K11): chân trời sau tường trấn/ thành có lớp cảnh ----------
// vành nhà ngói (xa) nhiều lớp quanh tâm, xen lầu hai tầng, một tháp, cây (o.cay(parent, x, z, cỡ, seed) do bối cảnh truyền vào), khói bếp bốc từ vài mái.
// o { tam [x,z], r0 (bán kính trong, ngoài tường), r1 (ngoài), n (số nhà), ngoi, boQua [[gócTừ, gócĐến] độ] (chừa hướng có núi/ đường lớn), thap (true), khoi (số cột khói), seed }
export function phoXa(k, o = {}) {
  const s = k.scene, [cx, cz] = o.tam || [0, 0], r0 = o.r0 || 22, r1 = o.r1 || 60, n = o.n || 48, R = rnd(o.seed || 7), boQua = o.boQua || [];
  const g = new THREE.Group(); s.add(g); const khoi = [];
  const bo = a => boQua.some(([a0, a1]) => { const d = ((a * 180 / Math.PI) % 360 + 360) % 360; return a0 <= a1 ? d >= a0 && d <= a1 : d >= a0 || d <= a1; });
  for (let i = 0; i < n; i++) { const a = R() * Math.PI * 2; if (bo(a)) continue; const r = r0 + Math.pow(R(), 0.8) * (r1 - r0), x = cx + Math.cos(a) * r, z = cz + Math.sin(a) * r, huong = Math.atan2(cx - x, cz - z) * 180 / Math.PI + (R() - 0.5) * 30;
    const w = 6 + R() * 5, lau = R() < 0.22;
    (lau ? lauCac : phong)(g, { vi: [x, 0, z], huong, w, d: 4 + R() * 1.5, h: 2.8 + R() * 0.6, tang: 2, hT: 3, ngoi: o.ngoi || (R() < 0.85 ? 'xam' : 'den'), xa: true, nen: lau ? 0.3 : 0.3, hien: false });
    if (o.cay && R() < 0.55) { const b = a + (R() - 0.5) * 0.12, rr = r + (R() < 0.5 ? -1 : 1) * (3 + R() * 3); o.cay(g, cx + Math.cos(b) * rr, cz + Math.sin(b) * rr, 1.2 + R() * 0.9, i + 700); }
    if (khoi.length < (o.khoi ?? 6) && R() < 0.2) khoi.push(V(x, 4.6 + (lau ? 3 : 0), z)); }
  if (o.thap !== false) { let a = 0; for (let t = 0; t < 20; t++) { a = R() * Math.PI * 2; if (!bo(a)) break; } const r = (r0 + r1) * 0.55; thap(g, { vi: [cx + Math.cos(a) * r, 0, cz + Math.sin(a) * r], r: 2.4, tang: 7, ngoi: o.ngoiThap || 'xam', xa: true }); }
  if (khoi.length && k.DUST) { const mau = /dem/.test(k.gio || '') ? [0.35, 0.38, 0.46] : [0.82, 0.8, 0.78]; k.capNhat.push(t => { for (const [j, p] of khoi.entries()) for (let q = 0; q < 6; q++) { const ph = (t * 0.12 + q / 6 + hash(j, 3)) % 1; k.DUST.emit(V(p.x + Math.sin(t * 0.3 + q + j) * 0.6 * ph + ph * 1.5, p.y + ph * 7, p.z), 0.8 + ph * 2.4, mau, 0.35 * (1 - ph)); } }); }
  phoiCanhXa(k, g, o.suong ?? 0.22);
  return g;
}

// ---------- KHUÊ PHÒNG (phòng nữ tu sĩ) — dùng trong trong-nha (bc.khue) ----------
// o { giuong [x,z] (tâm giường 1×2,1 m dọc z), ban [x,z] bàn trang điểm sát vách sau, dan [x,z] án thấp + đàn tranh trên chiếu, cuaSo [x,y,z] cửa sổ vách +x (rèm hai bên), den [x,z] đèn lồng treo, mauLua }
export function khuePhong(k, o = {}) {
  const s = k.scene, lua = giaM('lua' + (o.mauLua || 0), () => toon(o.mauLua || 0xc8a8c8, null, { side: THREE.DoubleSide, transparent: true, opacity: 0.78 })), goS = giaM('goKhue', () => toon(0x6a2a1e)), vg = giaM('vangT', () => toon(C.vang));
  // màn giường: 4 cột + khung nóc + rèm lụa rủ, vén hai bên trước
  { const [gx, gz] = o.giuong || [-0.9, -1.2], H = 2.05; for (const [a, b] of [[-0.55, -1.1], [0.55, -1.1], [-0.55, 1.1], [0.55, 1.1]]) box(s, 0.07, H, 0.07, goS, [gx + a, H / 2, gz + b], { outline: 0.004 });
    for (const b of [-1.1, 1.1]) box(s, 1.2, 0.08, 0.08, goS, [gx, H, gz + b], { outline: false }); for (const a of [-0.55, 0.55]) box(s, 0.08, 0.08, 2.3, goS, [gx + a, H, gz], { outline: false });
    const ren = (w, h, pos, rot, gon) => { const g = new THREE.PlaneGeometry(w, h, 10, 6), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, P.getZ(i) + Math.sin(P.getX(i) * 9) * 0.03 * gon); g.computeVertexNormals(); const m = mesh(g, lua, s, pos, { rot, cast: false }); m.receiveShadow = false; return m; };
    ren(2.3, 1.6, [gx - 0.56, H - 0.82, gz], [0, Math.PI / 2, 0], 1); ren(1.1, 1.6, [gx, H - 0.82, gz - 1.11], [0, 0, 0], 1); // vách rèm trong + đầu giường
    for (const sx of [-1, 1]) ren(0.32, 1.7, [gx + sx * 0.42, H - 0.86, gz + 1.11], [0, 0, 0], 2); // rèm trước vén gọn hai bên
    box(s, 1.24, 0.12, 2.34, lua, [gx, H + 0.05, gz], { outline: false, cast: false }); for (const sx of [-1, 1]) mesh(new THREE.SphereGeometry(0.05, 8, 6), vg, s, [gx + sx * 0.42, 1.2, gz + 1.14], { outline: false }); }
  // bàn trang điểm + gương đồng tròn + hộp phấn + lược
  if (o.ban !== false) { const [bx, bz] = o.ban || [1.6, -2.1], g = new THREE.Group(); g.position.set(bx, 0, bz); s.add(g); box(g, 0.9, 0.06, 0.42, goS, [0, 0.72, 0], { outline: 0.005 }); for (const [a, b] of [[-0.4, -0.17], [0.4, -0.17], [-0.4, 0.17], [0.4, 0.17]]) box(g, 0.05, 0.72, 0.05, goS, [a, 0.36, b], { outline: false });
    mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.03, 24), giaM('dongGuong', () => toon(0xd8b870, null, { emissive: 0x2a1c08 })), g, [0, 1.0, -0.12], { rot: [Math.PI / 2 - 0.15, 0, 0], outline: 0.006 }); box(g, 0.05, 0.28, 0.05, goS, [0, 0.86, -0.13], { outline: false });
    box(g, 0.16, 0.08, 0.12, giaM('hopPhan', () => toon(0xb02a2a)), [0.3, 0.79, 0.05], { outline: 0.003 }); box(g, 0.12, 0.015, 0.04, vg, [-0.28, 0.76, 0.08], { outline: false }); }
  // án thấp + đàn tranh trên chiếu
  if (o.dan !== false) { const [dx, dz] = o.dan || [0.5, 0.6], g = new THREE.Group(); g.position.set(dx, 0, dz); g.rotation.y = 0.2; s.add(g); box(g, 1.3, 0.05, 0.45, goS, [0, 0.32, 0], { outline: 0.005 }); for (const sx of [-1, 1]) box(g, 0.06, 0.3, 0.4, goS, [sx * 0.6, 0.15, 0], { outline: false });
    const than = mesh(new THREE.BoxGeometry(1.2, 0.07, 0.3), giaM('danGo', () => toon(0x8a5a30)), g, [0, 0.39, 0], { outline: 0.004 }); than.scale.y = 1; for (let i = 0; i < 9; i++) box(g, 1.1, 0.004, 0.006, giaM('day', () => toon(0xe8e0c8)), [0, 0.43, -0.11 + i * 0.028], { outline: false, cast: false }); for (let i = 0; i < 9; i++) box(g, 0.02, 0.03, 0.01, giaM('nhan', () => toon(0xe8e0c8)), [-0.2 + (i % 3) * 0.05 + i * 0.04, 0.44, -0.11 + i * 0.028], { outline: false, cast: false }); }
  // bình hoa mai trên kệ/ góc
  { const [hx, hz] = o.hoa || [2.15, -2.15]; mesh(new THREE.CylinderGeometry(0.08, 0.13, 0.36, 14), giaM('binhSu', () => toon(0xe8ecf0)), s, [hx, 0.18, hz], { outline: 0.004 }); for (let i = 0; i < 5; i++) { const a = i * 1.3; mesh(new THREE.CylinderGeometry(0.008, 0.01, 0.5, 4), goS, s, [hx + Math.cos(a) * 0.08, 0.6, hz + Math.sin(a) * 0.08], { rot: [Math.sin(a) * 0.4, 0, Math.cos(a) * 0.4], outline: false, cast: false }); for (let q = 0; q < 3; q++) mesh(new THREE.SphereGeometry(0.035, 6, 4), giaM('hoaMai', () => toon(0xf0a8c0)), s, [hx + Math.cos(a) * (0.12 + q * 0.04), 0.62 + q * 0.08, hz + Math.sin(a) * (0.12 + q * 0.04)], { outline: false, cast: false }); } }
  // rèm cửa sổ vách +x (vén hai bên)
  if (o.cuaSo) { const [wx, wy, wz] = o.cuaSo; for (const sz of [-1, 1]) { const g = new THREE.PlaneGeometry(0.35, 1.5, 6, 6), P = g.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, Math.sin(P.getX(i) * 18) * 0.025); g.computeVertexNormals(); mesh(g, lua, s, [wx - 0.05, wy + 0.05, wz + sz * 0.95], { rot: [0, -Math.PI / 2, 0], cast: false }); } box(s, 0.06, 0.06, 2.3, goS, [wx - 0.05, wy + 0.82, wz], { outline: false }); }
  // đèn lồng giấy treo trần
  { const [lx, lz] = o.den || [-1.9, 1.4]; box(s, 0.01, 0.35, 0.01, goS, [lx, 2.62, lz], { outline: false }); mesh(new THREE.SphereGeometry(0.2, 12, 10), giaM('denGiay', () => toon(0xd8b888)), s, [lx, 2.3, lz], { scale: [1, 1.25, 1], outline: 0.004 }); const pl = new THREE.PointLight(0xffc880, /dem|chang/.test(k.gio || '') ? 0.9 : 0.3, 4.5, 1.8); pl.position.set(lx, 2.0, lz); s.add(pl); }
}
