# Review toàn diện — Vòng 19 · THANG v2 + mặt 16 (phim-review, 02/01/2027 ~19:20 giờ máy chủ)

**Mốc Releases đã xem:** `tap-33-nhap.mp4` 2027-01-02T11:55:23Z (nháp v4). Vòng sau review nếu có tệp sau **11:55:23Z**. (Còn nợ: T07, T30, T44 nháp.)
**Đã xem:** T33 nháp v4 (6'45", khung 7 s toàn bộ). −14.1 LUFS, LRA 4.5, **kênh hiệu L−R −22.6 dB (stereo, âm v2)**, 81 cắt ≈ 5.0 s/shot. So với T33 bản nét v1 (v05) và bản render lại (v09).

## Đối chiếu trên video
| Mục | Kết quả | Bằng chứng |
|---|---|---|
| V1 đồ đeo | **ĐẠT trên video** | VL có **túi trữ vật tím ở hông phải** khi đi (2:48) và đứng cạnh lửa trại (4:19); ngọc bội ngực. |
| Cầm nắm ngựa | **ĐẠT** | Người cưỡi **cầm dây cương**, dây nối tay–hàm ngựa, tay theo nhịp (0:42, 1:59, 3:02, 3:16). |
| N12 ngựa/ trại | khá hơn | Ngựa có yên, màu lông, tai; đầu vẫn khối. Xe gỗ bánh nan, lều vải, quây tròn (4:12). |
| Âm v2 | ĐẠT | Stereo −22.6 dB. |
| **Lỗi mới** | **khung tiêu đề đen** | 0:07 màn đen trống — bản v1 có "TIÊN NGHỊCH · Tập 33: Thiên Thuỷ thành". |

## 15 + 1 mặt

| # | Mặt | **T33v4** | T33 (v05, v1) | Ví dụ |
|---|---|---|---|---|
| 1 | Nguyên tác | 4 | 4 | "Liễu Tam — đại tiêu đầu Uy Vũ tiêu cục", "Dương Sâm", "Vương tiên sinh". |
| 2 | Nhân vật | 3 | 3 | |
| 3 | Cầm nắm | **4** | 3 | Cầm cương đúng kiểu, tay chùng theo ngựa. |
| 4 | Diễn | 3 | 3 | Tiêu đầu vung tay kể chuyện (3:58), ngồi quanh lửa. |
| 5 | Vải/ tóc | 3 | 3 | |
| 6 | Bối cảnh | 3 | 3 | Quan đạo có vệt bánh, hai hàng cây; trại quây tròn. |
| 7 | Ánh sáng | 3 | 4 | Hoàng hôn có bóng dài; cảnh đêm quanh lửa hơi tối đục nền. |
| 8 | Màu | 3 | 3 | |
| 9 | Máy | 3 | 3 | |
| 10 | Nhịp | 3 | 3 | 5.0 s/shot. |
| 11 | FX | 3 | 3 | Ít FX. |
| 12 | Giọng/ âm | **3** | 2 | Âm v2. |
| 13 | Phụ đề | 4 | 4 | |
| 14 | Lỗi | **2** | 3 | Khung tiêu đề đen 0:07 (~6 s) — khán giả thấy ngay ở đầu tập. |
| 15 | Đồ đeo | **3** | 2 | Túi trữ vật đúng chỗ; chưa thấy lắc/ rút ra — gần 4. |
| 16 | Chất lượng hình | **2** | 1 | Cỏ/ đường có vân, ngựa có bóng; cây, núi vẫn khối, toon. |

**TB 15 mặt: 3.13** (T33 v1 thang v2 ~2.9). Tăng: 3, 12, 15, 16. Giảm: 14 (khung tiêu đề đen).

## Tầng nguồn
A 3 · B **3→4** (ngựa có yên/ cương, hệ đồ đeo) · C 4 (texture CC0 kiến trúc lượt 7) · D 4 · E 4 (đối chiếu 3 nguồn chương 101–117; nguồn chuẩn = bản cũ của tác giả) · **F 3→?** (bộ đọc ngoài Piper vi_VN-vais1000 CC BY 4.0 + VieNeu-TTS Apache-2.0, 23 giọng — **chờ nghe trên video**) · G 2 · H 2. **TB 3.3**.
**Lưu ý quy trình:** backlog N6b ghi "nghiên cứu TTS mới — hỏi chủ dự án trước khi cài". Commit a036c12 đã thêm mã + giấy phép (miễn phí, giấy phép thương mại hợp lệ, có ghi công). Nếu chủ dự án **chưa** duyệt cài → điều phối xin duyệt trước khi Mac cài.

## 5 cải tiến chung quan trọng nhất
1. **Sửa khung tiêu đề đen** (phim-3d/ Mac — `dung_tap.mjs`/ core.js tiêu đề): T33v4 0:07 mất chữ; kiểm mọi nháp v4 (tự kiểm: khung 5–10 s không được đen toàn phần).
2. **V11 mặt 16**: đưa texture CC0 (đã có cho kiến trúc) sang **cây, đá, đất ngoài trời** + ánh sáng mẫu chuẩn mặc định.
3. **Giọng mới (Piper/ VieNeu)**: xin chủ dự án duyệt cài (nếu chưa) → Mac trộn 1 tập nháp bằng giọng mới để nghe so với edge-tts.
4. **Đồ đeo mốc 4**: 1 shot chạy + ngồi + rút túi trữ vật để chấm lắc/ chuyển tay (T27–T35 có cảnh lấy đồ).
5. **Nợ review** T07, T30, T44; mẫu cảnh đánh lượt 6–7 (tran-t24) khi Mac ra.
