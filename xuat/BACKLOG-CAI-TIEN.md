# Backlog cải tiến chung (phim-review giữ, cập nhật mỗi vòng)

Luật: mỗi phiên đầu lượt đọc tệp này, nhận mục của mình bằng cách ghi **ĐANG LÀM (tên phiên, ngày)** rồi **XONG (ngày, commit)**. Ưu tiên sửa TẦNG CHUNG (engine/ mẫu/ công thức), không vá lẻ shot.
Xếp theo: tác động × số tập ảnh hưởng. Mặt theo bảng 14 mặt (`REVIEW-VONG-NN.md`).
Chủ: **phim-my-thuat** = đồ hoạ engine/ cầm nắm/ tư thế/ FX · **phim-3d** = shot/ giọng/ nhịp · **phim-kb** = kịch bản/ nguyên tác · **Mac** = nhân vật/ render/ vải VRoid.

## Phiên bản render: v1 (hiện tại). Khi mục B1–B5 XONG → **RENDER LẠI TOÀN BỘ (phiên bản v2)**, nháp 480p trước, theo thứ tự tập 01→mới nhất.

| # | Mặt | Mô tả | Chủ | Tiêu chí "xong" | Tập ảnh hưởng | Trạng thái |
|---|---|---|---|---|---|---|
| B1 | 12 | Chuẩn âm: `am_tap.py` xuất **stereo** (nhạc/ nền rộng, thoại giữa), cuối chuỗi loudnorm 2 lượt **−14 LUFS, TP −1.5 dBTP**, LRA ≤ 11. Vòng 01 đo: −17.4…−18.9 LUFS, đỉnh −0.3, mono. | phim-3d | ebur128 mọi tập mới: I = −14 ± 1, Peak ≤ −1.0, 2 kênh | mọi tập | **XONG (phim-3d, 02/01/2027)** — `am_tap.py`: stereo (thoại/tiếng động giữa, nhạc/nền mở rộng Haas), loudnorm 2 lượt −14 LUFS/TP −1.5/LRA 11 + alimiter; thử tập 43: I −14,0 LUFS, đỉnh thật −1,5 dBTP, LRA 11,4, 2 kênh. `dung_tap.mjs`: AAC 192k 2 kênh. Mac: chỉ cần chạy lại am_tap/dung_tap khi dựng. |
| B2 | 3, 14 | Đạo cụ **hộp vàng đeo lưng Vương Lâm** (T24 0:36/2:00/2:06/4:54, T26 2:00/3:10/3:15) quá to, thò ngang khung, xuyên đầu. Tìm nguồn (thuvat/camnam hay VRM), thu nhỏ ~50%, bám xương lưng, nghiêng sát lưng; ẩn ở cận mặt nếu vẫn lấn khung. | phim-my-thuat | Khung thử cận + OTS + toàn: đạo cụ không xuyên đầu/ không chiếm > 10% khung cận | T2x trở đi (mọi tập có VL đeo) | MỚI (v01) |
| B3 | 6, 7, 8 | **Ngoài trời ban ngày** (Hằng Nhạc, Thương Tùng, vườn thuốc): trời có mây + hướng nắng (bóng đổ rõ), núi xa 3 lớp có sương phối cảnh, cây đa dạng (thông + tán tròn + bụi, không chỉ nón), nền quảng trường có vân lát/ bậc/ lư hương/ cờ; cây thuốc vườn T9 thành lá thật. **Bảng màu nóng–lạnh mặc định** (nắng ấm / bóng lạnh xanh), bão hoà tối thiểu. | phim-my-thuat | Khung toàn cảnh quảng trường: trời không trống, histogram không dồn xám; so trước/sau gửi review | T2, T17–T30+ (Hằng Nhạc), T9–T12 (vườn) | MỚI (v01) |
| B4 | 9, 10, 4 | **Phủ thoại tự động**: khối thoại > 8 s cùng khung → engine/`dung_tap` tự chèn luân phiên (toàn → trung hai người → OTS A/B → cận → phản ứng người nghe). Cận mặt lệch 1/3, có khoảng nhìn. Sửa ngay các khối: T26 3:30–4:15 (45 s toàn cảnh mộng), T26 1:15–1:45 (30 s một cận). | phim-3d (shot) + phim-my-thuat (mayquay.js) | Không shot thoại nào > 8 s một góc; tờ khung 5 s không có 3 khung liền giống nhau | mọi tập | MỚI (v01) |
| B5 | 11 | **Công thức cảnh đấu pháp thuật 4 nhịp** làm mặc định (`hanhdong`/`hieuung`): cận tay kết ấn → ra chiêu (vệt sáng có màu linh lực) → va chạm (hit-stop, chớp, sóng khí, áo tóc bay) → dư âm (bụi, người lùi). Máy không đứng toàn cảnh 2 người nhỏ; xen cận/ góc thấp. Mẫu: T24 đấu Liễu Phong–Triệu Long. | phim-my-thuat | T24 s(đấu) render nháp có đủ 4 nhịp, ≥ 4 góc máy/ 10 s | mọi tập có đánh | MỚI (v01) |
| B6 | 4, 3 | **Bộ tư thế đứng nói**: giảm chống nạnh (≤ 1 người/ khung), thêm chắp tay sau lưng, buông tay tự nhiên, vuốt râu, khoanh trong tay áo, chuyển trọng tâm; quần chúng xen kẽ tư thế + quay đầu về người nói. | phim-my-thuat | Tờ khung 1 tập: chống nạnh < 20% người đứng | mọi tập | MỚI (v01) |
| B7 | 2, 7 | **Mặt cháy trắng** trong nội thất tối (T9 6:20–7:20): giới hạn phơi sáng mặt (`mat_max`) theo cảnh tối, fill lạnh thay vì trắng. | phim-my-thuat | Cận mặt trong nhà tối: mặt có vùng bóng, không vùng trắng phẳng | mọi tập có cảnh đêm/ trong nhà | MỚI (v01) |
| B8 | 2 | **Quần chúng cùng mặt**: mỗi đám đông trộn ≥ 3 mẫu mặt/ kiểu tóc, đổi màu tóc/ chiều cao nhẹ. | phim-my-thuat (+ Mac nếu cần mẫu VRoid mới) | Khung đám đông không có 2 mặt giống nhau đứng cạnh | T2x (đệ tử Hằng Nhạc, Huyền Đạo) | MỚI (v01) |
| B9 | 13, 10 | Phụ đề có viền/ nền mờ khi nền sáng (T24 2:48, 4:48); dòng ghi công cuối lớn hơn, màn đen cuối ≤ 5 s. | phim-3d | Phụ đề đọc được trên trời trắng | mọi tập | **XONG (phim-3d, 02/01/2027)** — `core.js sub()`: nền mờ bo góc sau từng dòng + viền dày hơn; dòng ghi công cuối 0,042·H (cũ 0,03); màn đen cuối = them_cuoi 3 s. |
| B10 | 14, 4 | T26 1:10: hai người quấn nhau dưới đất — kiểm `kiemtra.js` thêm luật va chạm giữa nhân vật ngã/ nằm. | phim-my-thuat | Không còn xuyên thân giữa 2 nhân vật | cảnh ngã/ vật nhau | MỚI (v01) |

## Lịch sử
- Vòng 01 (02/01/2027): tạo backlog. Mặt < 3: 3, 4, 6, 8, 11, 12 → vòng 02 phải tăng.
