# Ánh sáng, bóng, hậu kỳ three.js cho phim toon

Tài liệu phụ của skill `phim-3d`. Engine sở hữu: `thu-3d/engine/dienanh.js` (phiên phim-my-thuat). Tệp này là kiến thức nền + mẹo kỹ thuật đã kiểm.

## 1. Ánh sáng kể chuyện (toon)
- **Key** (nắng/ đèn chính) từ một bên 30–60° → mặt có sáng/ tối rõ (short lighting: phía mặt xa máy được sáng → gầy, kịch tính).
- **Fill** yếu, màu ngược key (key ấm → fill lạnh). Toon cần fill đủ để vùng tối không đen chết.
- **Rim/ viền** từ sau lưng, mạnh → tách nhân vật khỏi nền tối. Đây là thứ làm 3D toon "đắt" nhất.
- Bảng màu theo cảm xúc: ấm vàng = gia đình/ bình yên; xanh lạnh = cô độc/ đêm/ nguy hiểm; đỏ tím = tà khí/ máu; trắng xanh = tiên khí. Chuyển màu theo nhịp truyện (tập, cảnh), không đồng điệu cả tập.
- Tương phản giá trị: chủ thể sáng nhất/ tương phản nhất khung; hậu cảnh tối hơn, nhạt hơn, lạnh hơn (sương chiều sâu).

## 2. Bóng đổ (three.js, đã kiểm theo r188)
- Bóng cần 3 công tắc: `renderer.shadowMap.enabled`, `light.castShadow`, `mesh.castShadow/receiveShadow`.
- Bóng đèn hướng chỉ phủ hộp ±5 đơn vị quanh target mặc định → vật ngoài hộp **mất bóng âm thầm**: nới `shadow.camera.left/right/top/bottom` rồi `updateProjectionMatrix()`; hoặc ôm theo chủ thể (engine đã có).
- Vân sọc bóng (acne): `shadow.normalBias ≈ 0.02` trước, rồi `shadow.bias ≈ -0.0001`.
- `PCFSoftShadowMap` đã bị bỏ (tự về PCF); làm mềm bằng `shadow.radius`.
- Cảnh tĩnh: tắt cập nhật bóng mỗi khung (`light.shadow.autoUpdate = false; needsUpdate = true` khi đổi) → render nhanh hơn đáng kể trên CPU/ SwiftShader.
- Bóng tiếp xúc giả (không có ContactShadows trong three): mặt phẳng gradient tròn dưới chân.

## 3. Che khuất môi trường (AO) — ĐỀ XUẤT N8AO
- three.js (WebGL) không có pass AO dùng được cho EffectComposer. Gói **`n8ao`** (N8python, **CC0**, ~550 sao, cập nhật 12/2026) có `N8AOPass` tự render cảnh → thay `RenderPass` làm pass đầu.
- Tác dụng: tối góc tường–đất, chân chum, khe mái, nếp áo → cảnh có khối, đạt tiêu chí #1 "chiều sâu" và #3 "đạo cụ có hình khối".
- Đã thử (1 khung 640×360, `thu-3d/de-xuat/thu-n8ao.html`): thông số cảnh cỡ người `aoRadius 0.9, distanceFalloff 1.0, intensity 4, halfRes true, aoSamples 16, denoiseSamples 8`, màu AO tím tối `0x1a1030` (bóng lạnh hợp toon).
- **Bẫy đã gặp**: dùng chung với `OutputPass` mà để N8AO tự gamma → ảnh bạc màu. Phải `ao.autosetGamma = false; configuration.gammaCorrection = false`.
- Cần gói ngang hàng `postprocessing` (pmndrs, Zlib) — đã cài cùng vào `thu-3d/node_modules`, importmap xem `de-xuat/README.md`.

## 4. Chuỗi hậu kỳ đúng thứ tự
`RenderPass`/`N8AOPass` → hiệu ứng tuyến tính (bloom, DOF, viền, tia sáng) → `SMAAPass` → `OutputPass` (tone mapping + sRGB **một lần**) → `FXAAPass` chỉ khi dùng FXAA (cần sRGB vào).
- Bộ đệm composer không có MSAA dù renderer `antialias: true` → tự tạo render target `HalfFloatType, samples: 4` (engine đã làm).
- Đừng tone-map hai lần (renderer + shader chấm màu) → màu bạc/ gắt.
- `LUTPass` + `LUTCubeLoader` (có sẵn trong three addons, MIT) cho chấm màu theo tệp `.cube` — chỉ dùng LUT CC0/ tự tạo.

## 5. Hiệu năng khi render bằng CPU
Gộp hình học tĩnh (`mergeGeometries`), `InstancedMesh` cho cây/ đá/ quần chúng, tắt cập nhật bóng cảnh tĩnh, AO nửa độ phân giải, hạt dùng `Points` một draw call.

## Nguồn
- CloudAI-X/threejs-skills (MIT, ~6k sao, đối chiếu tài liệu three r188): skill `threejs-postprocessing`, `threejs-lighting`, `threejs-performance` — đọc, chắt lọc, viết lại; không cài nguyên văn.
- N8python/n8ao (CC0-1.0): https://github.com/N8python/n8ao ; pmndrs/postprocessing (Zlib): https://github.com/pmndrs/postprocessing
