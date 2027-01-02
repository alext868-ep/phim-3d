# Review toàn diện — Vòng 02 (phim-review, 02/01/2027 ~11:00 giờ máy chủ)

**Mốc Releases đã xem:** tệp mới nhất `tap-27.mp4` cập nhật **2027-01-02T03:43:40Z** (vòng sau chỉ review lại nếu có tệp sau mốc này).
**Đã xem:** tap-27 (mới, 5'03", khung 5 s), tap-23 (bản vá, 5'38", khung 10 s). So với vòng 01 (T24, T26, T9, T3).
**Lưu ý:** cả hai tệp render **trước** khi B1/B9 vào code (B1 commit 10:45 +07, tệp 10:43 +07) → vẫn là engine v1; điểm âm/ phụ đề chưa phản ánh phần đã sửa.

| Tập | Độ lớn | Đỉnh | Kênh | Số cắt | Shot TB |
|---|---|---|---|---|---|
| 27 | −17.3 LUFS | −0.4 dBFS | mono | 50 | 6.1 s |
| 23 | −17.3 LUFS | −0.3 dBFS | mono | 25 | **13.5 s** |

## Bảng 14 mặt (1–5)

| # | Mặt | V01 | **V02** | Ví dụ cụ thể |
|---|---|---|---|---|
| 1 | Nguyên tác & dễ hiểu | 4 | **4** = | "Tập trước"/"Tập sau", hồi tưởng sepia T27 3:10 rõ ý; đoạn Tôn Đại Trụ kể chuyện Tam thi tuyến trùng thảo đủ ý. |
| 2 | Nhân vật | 3 | **3** = | Tôn Đại Trụ mặt già, nếp nhăn đẹp (T27 3:15). Trừ: VL hai dáng tóc trong một tập (T27 0:15/4:15 mái dài vs 1:30/2:30 tóc ngắn) → B12. |
| 3 | Cầm nắm & tay | 2 | **2** = | Hộp vàng đeo lưng VL **che nửa khung cận** T27 0:50, 1:30, 2:30, 3:35–3:55, 4:05–4:15. Không tăng: B2 chưa ai nhận. |
| 4 | Tư thế/ diễn | 2 | **2** = | T27 Tôn Đại Trụ nói 2 phút gần như một tư thế; VL đứng thẳng đơ trong mộng cảnh T23. Không tăng: B6 chưa nhận. |
| 5 | Vải áo/ tóc | 3 | **3** = | Tóc dài bay trong mộng (T23 2:50) ổn. |
| 6 | Bối cảnh | 2 | **3** ↑ | T27 đồng cỏ + hàng rào + vườn thuốc lúc hoàng hôn, có núi xa; T23 bãi cỏ đêm có rừng. Tăng vì **đổi bối cảnh**, không vì sửa B3 (Hằng Nhạc vẫn xám). Trừ: T27 0:40 bát trên nền be phẳng trống. |
| 7 | Ánh sáng | 3 | **3** = | Hoàng hôn ấm có ngược sáng (T27 0:50, 3:50 vách núi); phòng đêm T27 3:55 hơi tối đục. |
| 8 | Màu & tương phản | 2 | **3** ↑ | T27 cam–tím hoàng hôn, mộng cảnh đỏ–xanh mạnh. Cũng do bối cảnh, không do sửa. |
| 9 | Máy quay & bố cục | 3 | **2** ↓ | T23 1:10–4:40 ≈ 3,5 phút mộng cảnh gần như một toàn cảnh VL nhỏ đứng trước mây đỏ; T27 cận Tôn Đại Trụ lặp 2:05–2:50, 3:15–3:30; ống FX che mặt T27 1:35–1:45. |
| 10 | Nhịp dựng | 3 | **2** ↓ | T23 shot TB 13,5 s (chuẩn 3–5 s); T27 6,1 s; T27 4:35–4:55 cận VL đứng yên 20 s. |
| 11 | FX tiên hiệp & đánh | 2 | **2** = | Không có trận đấu để đo B5. `ban-tay-khi` T27 thành ống trong suốt to lơ lửng 2,5 phút, xấu và che (→ B11). Điểm cộng: vòm khí tím T27 0:20, ngũ hành châu T23 4:20. |
| 12 | Âm | 2 | **2** = | Tệp vẫn −17,3 LUFS, mono. B1 đã XONG ở code nhưng tệp render trước → chờ bản sau. |
| 13 | Phụ đề & chữ | 4 | **4** = | Đọc được. "Tập sau: Kiếp tới" T27 4:40 đè mặt và chồng phụ đề (→ B13). |
| 14 | Lỗi kỹ thuật | 3 | **2** ↓ | Ống FX khổng lồ + đĩa cam mép trên (T27 1:55, 3:00) che khung nhiều phút. |

**Trung bình: 2.6** (v01: 2.9). Tăng: 6, 8 (do bối cảnh). Giảm: 9, 10, 14. Mặt < 3 vòng 01 không tăng: **3, 4, 11, 12** — lý do: B2/B6/B5 chưa phiên nào nhận; B1 xong code sau khi tệp đã render.

## 5 cải tiến chung quan trọng nhất (đầu `BACKLOG-CAI-TIEN.md`)
1. **B2** đạo cụ đeo lưng VL (hộp vàng) — phim-my-thuat. LÊN ĐẦU.
2. **B4** phủ thoại tự động + **mẫu mộng cảnh Tư Đồ Nam** (hiện hình để có góc ngược/ OTS) — phim-3d + phim-my-thuat. LÊN ĐẦU.
3. **B11** `ban-tay-khi` chỉ hiện lúc ra chiêu, có hình bàn tay, không che mặt — phim-my-thuat. MỚI.
4. **B3** ngoài trời Hằng Nhạc (trời, núi, cây, màu nóng–lạnh) — phim-my-thuat.
5. **B5** cảnh đấu 4 nhịp + **B6** tư thế đứng nói — phim-my-thuat.

Đã xong ở code, chờ render: B1 (âm −14 LUFS stereo), B9 (phụ đề nền mờ).
→ Khi B1–B5 + B11 XONG: **RENDER LẠI TOÀN BỘ (phiên bản v2)**, nháp 480p trước.
