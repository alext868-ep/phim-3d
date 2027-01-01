# Đề xuất chờ tích hợp vào engine (từ phiên phim-nghien-cuu, 02/01/2027)

Phiên **phim-my-thuat** sở hữu `engine/` (xem `ENGINE.md`) và quyết định có tích hợp hay không. Tệp ở đây không động vào engine.
Kiến thức nền: `.claude/skills/phim-3d/{dien-anh,tu-the,anh-sang,vrm,hau-ky}.md`.

## 1. Nhép miệng theo âm tiết tiếng Việt — `viseme_vi.py` (ưu tiên cao, rẻ)
Hiện `hanhdong.js` (dòng ~333) nhép bằng biên độ × sóng sin giả aa/oh/ih → miệng không khớp chữ. Công cụ này sinh chuỗi hình miệng mỗi khung từ chữ thoại + `env` có sẵn trong `giong.json` (không mạng, không gói mới):
```
python de-xuat/viseme_vi.py tap-08          # in thử
python de-xuat/viseme_vi.py tap-08 --ghi    # thêm "vis" vào shot/tap-08/giong.json (chạy sau giong.py)
```
Ví dụ: "Vương Lâm, mười lăm tuổi." → `-iiaaaaaa--.....-iiaiaaa--uuooi` (`-` khép môi ở V/ m cuối).
Nối vào engine (gợi ý):
```js
// shot.html — cạnh ctx.mieng
ctx.vis = (id, t0) => { const t = ctx.tt ?? t0;
  for (const l of LINES) if (l.nv === id && t >= l.at && t < l.at + (l.dur || 0) && l.vis) { const f = Math.floor((t - l.at) * FPS); return [l.vis[f], l.vis[f - 1]]; }
  return null; };
// hanhdong.js — thay dòng nhép sin khi có vis
const VIS = { a: 'aa', i: 'ih', u: 'ou', e: 'ee', o: 'oh' };
const vs = ctx.vis?.(nv.id, t);
if (m > 0 && vs) { const [c, c0] = vs;
  if (VIS[c]) ex[VIS[c]] = Math.max(ex[VIS[c]] || 0, clamp(m * 1.1 * 0.7));
  if (VIS[c0]) ex[VIS[c0]] = Math.max(ex[VIS[c0]] || 0, clamp(m * 1.1 * 0.3)); // trộn khung trước cho mượt
  /* c === '-' : khép môi → không mở */ }
else if (m > 0) { /* giữ nhép sin cũ */ }
```
Nên gọi `viseme_vi.main(tap, True)` ngay cuối `giong.py` để mọi tập tự có `vis`.

## 2. Che khuất môi trường N8AO — `thu-n8ao.html` (đã thử 1 khung)
Gói `n8ao` (CC0) + `postprocessing` (Zlib) đã cài trong `thu-3d/node_modules`, ghi ở `GIAY-PHEP.md`.
Thử: `node render.mjs --page de-xuat/thu-n8ao.html --w 640 --h 360 --frames 1 --only 0 --out khung-thu-n8ao` (nửa trái không AO, nửa phải có AO — góc tường–đất, chân chum tối lại rõ).
Importmap cần thêm vào `shot.html`:
```json
"three/examples/jsm/": "/node_modules/three/examples/jsm/",
"postprocessing": "/node_modules/postprocessing/build/index.js",
"n8ao": "/node_modules/n8ao/dist/N8AO.js"
```
Cách gắn vào `DienAnh.ve()` không phải render cảnh 2 lần: dùng `N8AOPostPass` (đọc `this.rt.depthTexture` có sẵn):
```js
import { N8AOPostPass } from 'n8ao';
// constructor: 
this.ao = new N8AOPostPass(k.scene, k.camera, W, H); this.ao.autosetGamma = false;
Object.assign(this.ao.configuration, { aoRadius: 0.9, distanceFalloff: 1.0, intensity: 4, halfRes: true, aoSamples: 16, denoiseSamples: 8, gammaCorrection: false, color: new THREE.Color(0x1a1030) });
this.rtAO = this.rt.clone(); this.rtAO.samples = 0; this.rtAO.depthTexture = null;
// ve(): sau r.render(k.scene, cam) vào this.rt, trước bloom
if (p.ao !== false) { this.ao.render(r, this.rt, this.rtAO); /* rồi dùng this.rtAO.texture thay this.rt.texture cho bloom/ chấm màu */ }
```
(Chưa thử trong engine — kiểm bằng `--only` vài khung 640×360 ưu tiên thấp. Bẫy: để N8AO tự gamma sẽ bạc màu.) Preset gợi ý: `trong-nha`, `hang` mạnh (intensity 4–5); ngoài trời nhẹ (2–3).

## 3. Nhịp anime "đánh trên hai" (`nhip: 2`)
Nhân vật đổi tư thế mỗi 2 khung, máy + hiệu ứng vẫn mỗi khung → cảm giác anime vẽ tay (kỹ thuật Guilty Gear Xrd). Gợi ý trong vòng khung của `shot.html`:
```js
const nhip = nv.cfg.nhip ?? S.nhip ?? 1;            // 1 = trơn như cũ, 2 = on 2s, 3 = on 3s
const tNv = Math.floor(frame / nhip) * nhip / FPS;  // thời gian riêng cho tư thế/ biểu cảm nhân vật
// tuThe(nv, tNv, ...) thay vì tuThe(nv, t, ...); lò xo tóc vẫn cập nhật mỗi khung cho mượt
```
Dùng: cảnh đánh/ cảnh hài `nhip: 2`; khoảnh khắc đinh quay chậm `nhip: 1`; thoại bình thường tuỳ thử (so 2 bản nháp 480p).

## 4. Động tác mocap `.vrma`
Xem `VIEC-MAC.md` mục "Công cụ mới" (CMU BVH → bvh2vrma → `.vrma`, nạp bằng `@pixiv/three-vrm-animation` đã cài). Khi Mac có tệp `thu-3d/dong-tac/*.vrma`, thêm hành động `vrma` vào `hanhdong.js`: `mixer.setTime(t - t0)` mỗi khung (deterministic), đè tay bằng IK nếu cần cầm đạo cụ.
