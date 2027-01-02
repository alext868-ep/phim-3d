# Review toàn diện — Vòng 16 · THANG v2 (phim-review, 02/01/2027 ~18:10 giờ máy chủ)

**Mốc Releases đã xem:** `tap-36-nhap.mp4` 2027-01-02T10:40:58Z (tệp mới duy nhất sau v15). Vòng sau review nếu có tệp sau **10:40:58Z**. (Còn nợ: T07, T30, T44, T49 nháp.)
**Đã xem:** T36 nháp (5'15", khung 5 s toàn bộ). −14.0 LUFS, LRA 5.2; **kênh hiệu L−R −50 dB = gần mono** → chưa trộn `am_tap2`. 68 cắt ≈ 4.6 s/shot.

## 15 mặt — thang v2 (T36 nháp so với T36 bản nét v1 chấm lại ở v10)

| # | Mặt | **T36n** | T36 (v10) | Ví dụ |
|---|---|---|---|---|
| 1 | Nguyên tác | 4 | 4 | "Tập trước" tóm trận đan bảo; hồi tưởng sepia hai thiếu niên trong gian phòng (2:20). |
| 2 | Nhân vật | 3 | 3 | Trương Hổ sẹo, cười nhiều kiểu hơn. |
| 3 | Cầm nắm | 3 | 3 | Ngọc giản (1:30–1:40), khoai nướng đưa/ cầm (2:10, 4:35). |
| 4 | Tư thế/ diễn | **3** | 2 | Ngồi nướng khoai có cử chỉ tay, quay sang; chỉ tay ra lệnh đêm trại. |
| 5 | Vải/ tóc | 3 | 3 | |
| 6 | Bối cảnh | 2 | 2 | Trại đêm tốt (xe gỗ, lều, cờ); **đồi 2:05–5:05 vẫn trời phông hồng/ trắng, núi chóp, bụi khối to**. |
| 7 | Ánh sáng | 3 | 3 | 0:40 khung trắng–đen đảo (hiệu ứng "sức mạnh tuyệt đối") — có chủ ý nhưng chói. |
| 8 | Màu | 3 | 3 | |
| 9 | Máy quay | **3** | 3 | Đoạn đồi > 60 s **đã chèn toàn/ hai người đều** (3:20, 4:00, 4:10, 4:40, 4:50, 5:05) — luật B4 đạt. |
| 10 | Nhịp | 3 | 3 | |
| 11 | FX | 3 | 3 | Cầu lửa, vòng phù chữ (0:00). |
| 12 | Giọng/ âm | 2 | 2 | Gần mono, chưa `am_tap2`. |
| 13 | Phụ đề | 4 | 4 | |
| 14 | Lỗi | 3 | 3 | |
| 15 | Đồ đeo | **2** | 2 | VL đứng/ cận trung (1:30–1:35, 2:10) **không thấy túi trữ vật/ hồ lô ở hông** — hệ `deo.js` chưa vào tập này (hoặc danh mục VL chưa bật). |

**TB thang v2: 2.93** (T36 v10: 2.87, +0.06). Dựng lại T36 gần như không lên điểm vì **3 việc tầng chung chưa vào**: đồ đeo, âm thanh v2, bối cảnh đồi/ rừng dã ngoại.

## Tầng nguồn
A 3 · B 3 · C 4 (kiến trúc lượt 4: `trong-nha` 284 shot có vách khung gỗ tường vôi) · D 4 (cảnh đánh lượt 4: cắt TB ≥ 1 s, khựng 6 khung, hết dang tay; vải theo loại thô/ đay/ lụa) · E 4 · F 3 (âm v2 chế độ "tron" trộn lại không render hình) · G 2. **TB 3.29** (=).

## 5 cải tiến chung quan trọng nhất
1. **Mac: mỗi nháp mới phải chạy đủ 3 lớp tầng chung** — `deo.js` (đồ đeo), `am_tap2 --tron` (âm v2, chỉ ghép lại), kiến trúc mới. T36 thiếu cả 3 nên không lên điểm. Đề xuất `dung_tap.mjs` in "phiên bản engine" (hash/ mốc) lên khung cuối để review biết nháp dựng bằng gì.
2. **Bối cảnh đồi/ rừng dã ngoại** (phim-my-thuat, V3): trời phông + núi chóp + bụi khối lặp ở T36, T37, T43 — làm công thức "đồi đá có cây" như đã làm cho tông môn.
3. **Âm v2 cho mọi nháp** (Mac `--chi-ghep` + phim-am-thanh) — rẻ nhất (không render hình), nâng mặt 12 cho cả loạt.
4. **Xin chủ dự án/ Mac nghe `mau-am-nhap.mp4`** (68 s) — xác nhận giọng theo vai trước khi trộn lại hàng loạt.
5. **V9 cảnh đánh lượt 4** đã xong engine — Mac ra lại `mau-canh-danh-nhap` để chấm.
