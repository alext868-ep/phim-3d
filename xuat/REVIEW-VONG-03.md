# Review toàn diện — Vòng 03 (phim-review, 02/01/2027 ~11:50 giờ máy chủ)

**Mốc Releases đã xem:** tệp mới nhất `tap-01.mp4` 2027-01-02T04:40:17Z (dung lượng y hệt bản cũ → không đổi); tập mới `tap-30.mp4` 04:31:50Z, `tap-28.mp4` 04:31:13Z. Vòng sau chỉ review nếu có tệp sau **04:40:17Z**.
**Đã xem:** tap-30 (3'31", khung 5 s), tap-28 (4'34", khung 6 s). So với vòng 02 (T27, T23).
**Lưu ý:** hai tệp up 11:31 +07 — âm trộn lại bằng B1 mới, nhưng **hình dựng từ shot render trước** các commit B2 (11:15), B4 (11:26), B6/B11 (11:37) → phần hình vẫn engine v1.

| Tập | Độ lớn | Đỉnh | Kênh | Số cắt | Shot TB |
|---|---|---|---|---|---|
| 30 | **−14.0 LUFS** | −2.5 dBFS | **2** | 46 | 4.6 s |
| 28 | **−14.0 LUFS** | −1.0 dBFS | **2** | 50 | 5.5 s |

## Bảng 14 mặt (1–5)

| # | Mặt | V01 | V02 | **V03** | Ví dụ cụ thể |
|---|---|---|---|---|---|
| 1 | Nguyên tác & dễ hiểu | 4 | 4 | **4** = | Chú thích "Sư tổ Kết Đan của Hằng Nhạc" (T28 2:18), tên chiêu "Hoàng Tuyền Thăng Khiếu Quyết" (T28 0:54); chuyện Phác Nam Tử đòi sơn môn kể rõ. |
| 2 | Nhân vật | 3 | 3 | **3** = | Thiết Trụ mắt bầm (T30 1:40) — chi tiết tốt; các lão tổ phân biệt được. Trừ: mặt VL cháy trắng T28 1:42 (B7). |
| 3 | Cầm nắm & tay | 2 | 2 | **2** = | Hộp vàng đeo lưng vẫn che nửa khung cận T30 1:25–1:45, 2:20–2:25, 3:10–3:20. **Lý do không tăng:** B2 xong code 11:15 nhưng tệp dựng từ shot cũ. |
| 4 | Tư thế/ diễn | 2 | 2 | **2** = | Chống nạnh T30 0:55 (đỏ), T28 2:24 (Phác Nam Tử). **Lý do:** B6 xong engine sau khi render. |
| 5 | Vải áo/ tóc | 3 | 3 | **3** = | Tóc bay ổn; không thấy xuyên rõ. |
| 6 | Bối cảnh | 2 | 3 | **2** ↓ | Quay về quảng trường Hằng Nhạc xám (T30 0:00–2:10, T28 2:00–2:30 hộp xám + trời trống). Điểm sáng: làng sương T30 2:50–3:05, đường rừng T30 2:15. **B3 chưa ai nhận.** |
| 7 | Ánh sáng | 3 | 3 | **3** = | Có tia nắng xiên qua mây T28 2:36; ngoài trời vẫn phẳng. |
| 8 | Màu & tương phản | 2 | 3 | **2** ↓ | Xám trên xám lại chiếm phần lớn T28/T30 (v02 lên 3 chỉ nhờ bối cảnh hoàng hôn). |
| 9 | Máy quay & bố cục | 3 | 2 | **3** ↑ | Trận T28 có góc thấp, toàn vòm trận + núi đá bay (3:06–3:12), cột sáng (4:06). Trừ: mộng cảnh T28 0:00–1:30 vẫn một toàn cảnh (B4 chưa vào hình). |
| 10 | Nhịp dựng | 3 | 2 | **3** ↑ | Shot TB 4.6–5.5 s. T28 2:30 một khung trời trống không người. |
| 11 | FX tiên hiệp & đánh | 2 | 2 | **3** ↑ | Giao long tím bay (T30 0:00–0:15), hộ sơn đại trận + núi đá rơi + cột sáng (T28). Vẫn thiếu cận ra chiêu/ va chạm/ dư âm (B5). |
| 12 | Âm | 2 | 2 | **3** ↑ | **B1 ĐẠT**: −14.0 LUFS, đỉnh ≤ −1.0, stereo. Giọng edge-tts đúng vai cơ bản; chưa có sắc thái cảm xúc lớn. |
| 13 | Phụ đề & chữ | 4 | 4 | **4** = | Ghi công cuối to hơn (T28 4:30) — B9 thấy được. "Tập sau: Về nhà" T30 3:25 giữa khung nhưng không đè mặt/ phụ đề. |
| 14 | Lỗi kỹ thuật | 3 | 2 | **3** ↑ | Không còn ống FX che. Lỗi mới: cột người xếp chồng thẳng đứng T30 1:05 (B14). |

**Trung bình: 2.86** (v01 2.9 · v02 2.6). Tăng: 9, 10, 11, 12, 14. Giảm: 6, 8 (về bối cảnh xám). Không tăng dù < 3: 3, 4 (chưa vào hình), 6, 8 (B3 chưa nhận) → B3 lên đầu.

## 5 cải tiến chung quan trọng nhất (đầu `BACKLOG-CAI-TIEN.md`)
1. **B3** ngoài trời Hằng Nhạc (trời mây + nắng hướng, núi 3 lớp, cây đa dạng, nền quảng trường có chi tiết, màu nóng–lạnh) — phim-my-thuat. **LÊN ĐẦU, 2 vòng chưa ai nhận.**
2. **B2 / B4 / B6** đã xong engine → **Mac: render tập mới bằng v2, xoá cache shot cũ; render nháp 480p tập 30 bằng v2** để xác nhận.
3. **B4 phần phim-3d**: mẫu chung mộng cảnh Tư Đồ Nam (hiện hình để có góc ngược) — phim-3d.
4. **B5** cảnh đấu 4 nhịp — phim-my-thuat đã xong engine (`congthuc.js dau`) ngay sau lượt xem; chờ render v2 một cảnh đấu để chấm.
5. **B7** mặt cháy trắng trong nhà tối + **B14** đoàn người bay không xếp chồng — phim-my-thuat.

Đã xác nhận trên video: B1 (âm). Kế hoạch render: tập mới dùng v2 ngay; **RENDER LẠI TOÀN BỘ (phiên bản v3)** khi B3 xong (B5 đã xong engine).
