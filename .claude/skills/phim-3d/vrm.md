# VRM trong three.js — MToon, lò xo tóc, biểu cảm, nhép miệng, động tác

Tài liệu phụ của skill `phim-3d`. Engine: `thu-3d/engine/nhanvat.js` (nạp, tô màu), `hanhdong.js` (biểu cảm, nhép miệng).

## 1. MToon 1.0 — đặt tham số TƯỜNG MINH
three-vrm có vài giá trị mặc định khác spec MToon 1.0 (issue pixiv/three-vrm #1404: `shadeColorFactor`, `parametricRimFresnelPowerFactor`, `matcapFactor`, `rimLightingMixFactor`, `outlineWidthFactor`). Vì thế khi chỉnh nhân vật, **gán hết các tham số dưới đây**, đừng dựa mặc định.
| Thuộc tính (three-vrm) | Ý nghĩa | Khởi điểm đẹp cho anime |
|---|---|---|
| `shadeColorFactor` | màu vùng tối | màu gốc × 0.55–0.7, pha lạnh (xanh tím) → tách nóng-lạnh |
| `shadingToonyFactor` (0–1) | 0 = mềm kiểu Lambert, 1 = cắt sắc | 0.85–0.95 (mặt 0.8 cho mềm hơn) |
| `shadingShiftFactor` (-1..1) | dời ranh giới sáng/tối | -0.05 … 0.1 |
| `giEqualizationFactor` | làm phẳng ánh sáng môi trường | 0.9 |
| `parametricRimColorFactor` | màu viền fresnel | màu đèn ngược của preset (engine `dienanh.js` đã gán `vien`) |
| `parametricRimFresnelPowerFactor` | lớn = viền mảnh sắc | 3–5 |
| `parametricRimLiftFactor` | độ rộng viền | 0–0.1 |
| `rimLightingMixFactor` | viền ăn theo ánh sáng cảnh | 0.3–0.6 |
| `outlineWidthMode` | `worldCoordinates` (mét, dày lên khi máy gần) / `screenCoordinates` (dày đều theo khung) | cận mặt: screen; toàn cảnh: world |
| `outlineWidthFactor` | độ dày viền | world: 0.002–0.004 m; screen: 0.003–0.006 |
| `outlineLightingMixFactor` | viền ăn ánh sáng (1) hay màu cố định (0) | 0.6–1 (viền tối mượt theo cảnh) |
| `outlineColorFactor` | màu viền | màu tối của chính vật liệu, không đen tuyền |
Luật: viền quá dày khi toàn cảnh → giảm theo khoảng cách máy (hoặc dùng world mode). Tóc và da dùng màu viền riêng (tóc: nâu tối; da: đỏ nâu tối).

## 2. Lò xo tóc/ áo (spring bone)
- Mô phỏng phụ thuộc bước thời gian → engine tiến theo khung cố định `1/FPS` (đúng). Sau mỗi **cắt cảnh**/ dịch chuyển tức thời: reset lò xo rồi chạy "ấm" ~30 bước để tóc rơi về chỗ (đã làm trong `scene.html`; giữ cho mọi shot).
- Linh áp/ gió: tăng `gravityPower`/ hướng gió lên các joint (engine `datTuThe` có gió). Tóc bay mạnh = khoảnh khắc đinh, không bật cả cảnh.
- Lò xo quá nảy → tăng `dragForce` (0.4–0.6), giảm `stiffness` khi tóc dài.

## 3. Biểu cảm và nhép miệng
- VRM 1.0 có sẵn: `happy angry sad relaxed surprised`, nguyên âm `aa ih ou ee oh`, `blink blinkLeft blinkRight`, `lookUp/Down/Left/Right`, `neutral`.
- Nhép miệng hiện tại = biên độ giọng + sóng sin giả nguyên âm. **Đề xuất thay bằng viseme theo âm tiết tiếng Việt**: `thu-3d/de-xuat/viseme_vi.py` đọc chữ thoại + đường biên độ `env` trong `giong.json`, rải âm tiết lên đoạn có tiếng, chọn hình miệng theo nguyên âm chính (a/ă/â/ơ→aa, i/y/ư→ih, u→ou, e/ê→ee, o/ô→oh), phụ âm đầu b/m/p/ph/v và cuối m/p → khép môi. Không cần mạng, không thư viện mới. Cách nối vào engine: `thu-3d/de-xuat/README.md`.
- Trộn nguyên âm 2 khung (70% khung hiện tại + 30% khung trước) cho mượt; tổng nguyên âm ≤ 1.
- Chớp mắt: 3–5 s một lần, ngẫu nhiên có hạt giống cố định (deterministic); chớp khi quay đầu.

## 4. Động tác có sẵn (VRMA)
- Định dạng `.vrma` (VRM Animation, glTF) nạp bằng `@pixiv/three-vrm-animation` (MIT, đã cài): `loader.register(p => new VRMAnimationLoaderPlugin(p))` → `createVRMAnimationClip(gltf.userData.vrmAnimations[0], vrm)` → `AnimationMixer`. Tiến mixer theo khung cố định (`mixer.setTime(t)`) để giữ deterministic.
- Nguồn: CMU mocap (BVH, cho thương mại, cấm bán lại dữ liệu) → `vrm-c/bvh2vrma` (MIT) → `.vrma`. Xem `tu-the.md` §6 và `VIEC-MAC.md` "Công cụ mới".
- Trộn VRMA với IK của engine: dùng VRMA cho thân/ chân (đi, chạy, ngã), đè tay bằng IK khi cần cầm đạo cụ/ kết ấn.

## 5. Kiểm giấy phép mỗi tệp .vrm
Đọc meta (`vrm.meta`): `commercialUsage` phải ≠ `personalNonProfit` trước khi đăng kiếm tiền; `creditNotation: required` → thêm vào thẻ ghi công; `modification` cho phép sửa. Ghi vào `thu-3d/GIAY-PHEP.md`.

## Nguồn
- pixiv/three-vrm (MIT, ~2.5k sao) — mã nguồn + issue #1404: https://github.com/pixiv/three-vrm
- Spec MToon 1.0 (VRMC_materials_mtoon) và tài liệu MToon của VirtualCast: https://github.com/vrm-c/vrm-specification , https://wiki.virtualcast.jp/wiki/en/unity/shader/mtoonreference — đọc, viết lại.
- Ý tưởng nhép miệng theo chữ từng ngôn ngữ: met4citizen/TalkingHead (MIT) — không chép mã.
