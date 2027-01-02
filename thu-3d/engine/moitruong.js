// MoiTruong (phim-my-thuat): chi tiết mặt đất tự rải cho cảnh ngoài trời — hết nền đất phẳng trơn.
// Cỏ lún phún (cụm lá mảnh), sỏi, lá khô, mảng đất loang sẫm; chỉ rải trên mặt đất trống (dò tia từ trên xuống: trúng lối đá/ đồ vật thì bỏ), tránh chân nhân vật.
// shot: "rai_dat": false (tắt) | {"tam": [x, z], "r": 14, "co": 1, "soi": 1, "la": 1, "loang": 1, "mau_co": [r,g,b]}
import { THREE, V, hash, toon } from './core.js';

export function raiDat(k, o = {}, tranh = []) {
  const s = k.scene, R = o.r ?? 14, C = o.tam ?? [0, 0];
  // mặt đất: vật phẳng lớn nằm thấp (y ≈ 0); mọi vật khác là chướng ngại
  const vat = []; s.traverse(m => { if (m.isMesh && !m.isSkinnedMesh && m.visible && (!m.material?.transparent || m.userData.matDuong)) vat.push(m); });
  const ray = new THREE.Raycaster(); const xuong = V(0, -1, 0);
  const diem = (x, z) => { ray.set(V(x, 6, z), xuong); ray.far = 7; const h = ray.intersectObjects(vat, false)[0]; if (!h) return null; if (h.point.y > 0.004 || h.point.y < -0.05) return null; const n = h.face?.normal; if (n && Math.abs(n.y) < 0.9 && Math.abs(n.z) < 0.9) return null; return h.point; };
  const xa = (x, z) => tranh.every(([a, b]) => Math.hypot(x - a, z - b) > 0.55);
  const dem = { co: 0, soi: 0, la: 0, loang: 0 }; const d0 = new THREE.Object3D();
  // cỏ: 5 lá mảnh chụm (hình nón dẹt), instanced
  const nCo = Math.round(2600 * (o.co ?? 1));
  if (nCo) { const g = new THREE.BufferGeometry(); const P = [], Cl = []; const mau = new THREE.Color(...(o.mau_co || [0.3, 0.44, 0.16])), dinh = mau.clone().offsetHSL(0.02, 0, 0.12);
    for (let b = 0; b < 5; b++) { const a = b / 5 * 6.28 + 0.3, l = 0.12 + 0.08 * hash(b, 3), w = 0.012, nx = Math.cos(a), nz = Math.sin(a), px = -nz * w, pz = nx * w, tx = nx * 0.05, tz = nz * 0.05;
      P.push(px, 0, pz, -px, 0, -pz, tx, l, tz); Cl.push(mau.r, mau.g, mau.b, mau.r, mau.g, mau.b, dinh.r, dinh.g, dinh.b); }
    g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(Cl, 3)); g.computeVertexNormals();
    const im = new THREE.InstancedMesh(g, toon(0xffffff, null, { vertexColors: true, side: THREE.DoubleSide }), nCo); im.castShadow = false; im.receiveShadow = true;
    let j = 0; for (let i = 0; i < nCo * 3 && j < nCo; i++) { // rải thành đám (tự nhiên hơn rải đều)
      const cum = Math.floor(i / 12), ca = hash(cum, 11) * 6.283, cr = Math.sqrt(hash(cum, 12)) * R; const x = C[0] + Math.cos(ca) * cr + (hash(i, 13) - 0.5) * 0.7, z = C[1] + Math.sin(ca) * cr + (hash(i, 14) - 0.5) * 0.7;
      if (!xa(x, z) || !diem(x, z)) continue; d0.position.set(x, 0, z); d0.rotation.set((hash(i, 15) - 0.5) * 0.3, hash(i, 16) * 6.28, (hash(i, 17) - 0.5) * 0.3); d0.scale.setScalar(1.1 + hash(i, 18) * 1.4); d0.updateMatrix(); im.setMatrixAt(j++, d0.matrix); }
    im.count = j; dem.co = j; s.add(im); }
  // sỏi
  const nSoi = Math.round(500 * (o.soi ?? 1));
  if (nSoi) { const im = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(0.035, 0), toon(0x8a8276), nSoi); im.castShadow = true; im.receiveShadow = true; let j = 0; const c = new THREE.Color();
    for (let i = 0; i < nSoi * 2 && j < nSoi; i++) { const a = hash(i, 21) * 6.283, r = Math.sqrt(hash(i, 22)) * R; const x = C[0] + Math.cos(a) * r, z = C[1] + Math.sin(a) * r; if (!xa(x, z) || !diem(x, z)) continue;
      d0.position.set(x, 0.01, z); d0.rotation.set(hash(i, 23) * 3, hash(i, 24) * 3, 0); const sc = 0.7 + hash(i, 25) * 2.2; d0.scale.set(sc * 1.3, sc * 0.6, sc); d0.updateMatrix(); im.setMatrixAt(j, d0.matrix); im.setColorAt(j, c.setHSL(0.08, 0.08, 0.38 + hash(i, 26) * 0.25)); j++; }
    im.count = j; dem.soi = j; s.add(im); }
  // lá khô
  const nLa = Math.round(200 * (o.la ?? 1));
  if (nLa) { const im = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.06, 0.035), toon(0xffffff, null, { side: THREE.DoubleSide }), nLa); let j = 0; const c = new THREE.Color();
    for (let i = 0; i < nLa * 2 && j < nLa; i++) { const a = hash(i, 31) * 6.283, r = Math.sqrt(hash(i, 32)) * R; const x = C[0] + Math.cos(a) * r, z = C[1] + Math.sin(a) * r; if (!xa(x, z) || !diem(x, z)) continue;
      d0.position.set(x, 0.006, z); d0.rotation.set(-Math.PI / 2 + (hash(i, 33) - 0.5) * 0.4, 0, hash(i, 34) * 6.28); d0.scale.setScalar(0.8 + hash(i, 35)); d0.updateMatrix(); im.setMatrixAt(j, d0.matrix); im.setColorAt(j, c.setHSL(0.06 + hash(i, 36) * 0.06, 0.55, 0.3 + hash(i, 37) * 0.2)); j++; }
    im.count = j; dem.la = j; s.add(im); }
  // mảng đất loang sẫm (vệt ẩm, đất mòn) — tấm tròn mờ mép, nằm sát đất
  const nL = Math.round(45 * (o.loang ?? 1));
  if (nL) { const tx = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 8, 64, 64, 64); gr.addColorStop(0, 'rgba(40,28,16,0.6)'); gr.addColorStop(0.6, 'rgba(40,28,16,0.3)'); gr.addColorStop(1, 'rgba(40,28,16,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
    const mt = new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
    for (let i = 0; i < nL; i++) { const a = hash(i, 41) * 6.283, r = Math.sqrt(hash(i, 42)) * R; const x = C[0] + Math.cos(a) * r, z = C[1] + Math.sin(a) * r; if (!diem(x, z)) continue;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mt); m.rotation.set(-Math.PI / 2, 0, hash(i, 43) * 6.28); const sc = 1.2 + hash(i, 44) * 3; m.scale.set(sc * (1 + hash(i, 45)), sc, 1); m.position.set(x, 0.003, z); m.renderOrder = -1; s.add(m); dem.loang++; } }
  return dem;
}
// cảnh nào tự rải: ngoài trời, không phải tuyết/ nước/ trong nhà/ mây
export function nenRai(boicanh = '', gio = '') {
  if (/trong-|dai-dien|hang|lo-ren|phong|kho-|tuyet|bien-may|tren-may|dem-trang|mong|rung|day-vuc|dinh-nui/.test(boicanh)) return false;
  return /hnp-khu|chinh-vien|vuon-thuoc|nha-vuong|duong-lang|quang-truong|dau-lang|bai-khao-hach|cho-|san-|lang|duong-nui|dong-mon|thong-thien|quan-dao/.test(boicanh);
}
