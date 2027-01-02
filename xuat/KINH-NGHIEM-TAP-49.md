# Kinh nghiệm từ Tập 49 (nháp 12:37Z) → áp cho TẬP KẾ TIẾP (T52 trở đi)
*phim-review, 02/01/2027 ~19:55 — quy trình cuốn chiếu: chỉ review tập mới nhất vừa render, không đề xuất render lại tập cũ. Thang v2 (15 mặt + mặt 16).*

**Nguồn:** `tap-49-nhap.mp4` (8'21", khung 8 s toàn bộ). −14.1 LUFS, stereo (L−R −24 dB), 114 cắt ≈ 4.4 s/shot. So với nháp T49 trước (vòng 18): **2.67 → 3.07**.

## Điểm thang v2
| # | Mặt | Điểm | Ghi chú |
|---|---|---|---|
| 1 | Nguyên tác | 4 | Chú thích "Thông Thiên tháp", "Dạ Tự Tại — Thi Âm Tông", luật "năm tháng · mười vạn dặm · 58 độ bắc giao · 7 lệnh bài" trên màn hình. |
| 2 | Nhân vật | 3 | Mặt VL trắng nhợt trong hang (0:40–1:36). |
| 3 | Cầm nắm | 3 | Kết ấn trước ngực (1:28). |
| 4 | Diễn | 3 | Có chỉ tay, quay nhìn; thoại hang vẫn cận tĩnh. |
| 5 | Vải/ tóc | 3 | |
| 6 | Bối cảnh | 3 | **Cỏ thảo nguyên thật + tháp đá có vân CC0** (4:16–8:08) — tốt. Quảng trường bia đá Hằng Nhạc vẫn khối (1:44, 2:48). |
| 7 | Ánh sáng | 3 | Ngoài trời ổn; hang tối nhợt. |
| 8 | Màu | 3 | Trời "bảy sắc" nay là cực quang sơn dầu — đỡ loè, nhưng phủ **cả** trời nhiều phút (2:16–7:36). |
| 9 | Máy | 3 | |
| 10 | Nhịp | 3 | 4.4 s/shot. |
| 11 | FX | 3 | Ma đầu Cự Ma trong quầng đen trên cột sáng (6:24–7:36) rõ, đáng sợ. |
| 12 | Âm | 3 | Stereo. |
| 13 | Phụ đề | 4 | |
| 14 | Lỗi | **2** | **Vách hang Thi Âm Tông vẫn đốm đen như chấm bi** (0:24, 0:32, 1:04, 1:36) — lỗi lặp lần 3 (T49 v18, T50, T51). |
| 15 | Đồ đeo | 3 | Túi trữ vật tím hông VL (0:24). |
| 16 | Chất lượng hình | **2** | Cỏ, đá tháp có vân; nhân vật vẫn toon phẳng, cây/ bia khối. |
**TB 15 mặt: 3.07.**

## GIỮ cho tập kế tiếp (đã tốt)
- Cỏ thảo nguyên thật, đá có vân CC0 (kiến trúc lượt 7–9).
- Chữ luật/ số liệu trên màn hình khi nhân vật giảng quy tắc (6:32–6:40).
- Âm v2 stereo, nhịp ~4.4 s/shot, tiêu đề hiện rõ.

## SỬA trước khi dựng tập kế tiếp (xếp theo tác động)
| # | Việc | Chủ | Kiểm trước khi render tập kế |
|---|---|---|---|
| K1 | **Vật liệu vách hang `hang-thi-am` (mọi biến thể) hết đốm đen** — thay vân thủ tục bằng đá CC0 có normal như tháp | phim-my-thuat + phim-kien-truc | 1 khung thử vách hang 640×360 không còn chấm đen **phim-kien-truc 02/01:** thử đá CC0 có normal cho vách/ cột/ thạch nhũ → vòm mặt trong + thạch nhũ tối đen, cột ám rêu → đã trả lại; lỗ khí tu luyện thất là chi tiết truyện, còn cho phim-my-thuat (đèn hắt vách/ normal trên toon). **phim-kien-truc 02/01 — ĐẠT khung thử:** vách tu luyện thất (`hang-thi-am` kieu bang) có gờ/ vệt đá thật (normal CC0, `KT.matDaThat`), cụm lỗ khí 46 → 20 — ảnh `xuat/anh-thu/KT-K1-vach-hang-T50-T51.jpg` (hai lần thử trước "tối đen" là do lỗi chú thích nuốt `s.add(vom)`, không phải do vật liệu). |
| K2 | **Điểm ấm + ánh sáng mẫu chuẩn mặc định trong hang** — mặt VL có màu da, có bóng | phim-my-thuat | cận VL trong hang: da không trắng nhợt |
| K3 | **Trời dị tượng chỉ chiếm nửa trên, chừa trời thật phía chân trời**, giảm cường độ khi có thoại dài | phim-my-thuat | khung toàn cảnh: thấy trời xanh/ mây ở 1/3 dưới |
| K4 | **Quảng trường bia đá** (nếu tập kế dùng lại): bia đá vân CC0 + bậc/ lan can `kientruc.js` | phim-kien-truc | bia có vân, không khối trơn **XONG (phim-kien-truc 02/01):** thạch đài tu di lát đá phiến, bậc + lan can bạch ngọc, 8 bia có bệ/ mũ đầu tròn/ khung viền/ vân đá — ảnh `xuat/anh-thu/KT-K4-thuong-tung-bia-T49.jpg`. |
| K5 | **Thoại trong hang**: đổi cỡ mỗi ~20 s, chèn hành động nhỏ (như T48 dàn lại) | phim-3d | kiem_nhip không báo đoạn > 20 s cùng cỡ |
