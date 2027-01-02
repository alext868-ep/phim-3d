# Review toàn diện — Vòng 06 (phim-review, 02/01/2027 ~13:15 giờ máy chủ)

**Mốc Releases đã xem:** `tap-34.mp4` 2027-01-02T05:54:06Z (tệp mới duy nhất sau v05). Vòng sau chỉ review video nếu có tệp sau **05:54:06Z**.
**Đã xem:** tap-34 (5'45", khung 6 s, cả tập cảnh đêm ở bãi trại tiêu cục). −14.0 LUFS, đỉnh −2.4 dBFS, 2 kênh, 65 cắt (5.3 s/shot).
**Lưu ý:** vẫn là **bản nét engine v1** (tập nét v1 thứ 4 liền sau khi đã chốt v3). Chưa có nháp v3 nào trên Releases.

## 14 mặt video

| # | Mặt | V05 | **V06** | Ví dụ cụ thể (T34) |
|---|---|---|---|---|
| 1 | Nguyên tác & dễ hiểu | 4 | **4** = | Chú thích "Tống Hành — Kền kền", "Trương Hổ"; huyết quang, gặp lại cố nhân kể rõ. |
| 2 | Nhân vật | 3 | **3** = | Trương Hổ có sẹo mặt (3:24), lão nhân tóc bạc rõ vai. Bọn áo đen bịt mặt cùng một mẫu. |
| 3 | Cầm nắm & tay | 2 | **3** ↑ | Trao hộp xanh bằng hai tay (3:36–3:54), cầm Thiên Lý Phù (4:24) đúng. **Lưu ý:** tăng vì tập này VL không đeo Cự Phủ; B2 chưa thấy trên video. |
| 4 | Tư thế/ diễn | 3 | **3** = | Cúi đặt hộp (3:36), chỉ tay ra lệnh; nhiều người đứng đơ quanh lửa (1:00, 3:00). |
| 5 | Vải áo/ tóc | 3 | **3** = | Tóc dài VL ổn. |
| 6 | Bối cảnh | 3 | **3** = | Vòng xe quây + lửa trại + rừng. Trừ: **lều là chóp trắng trơn, xe là hộp đỏ** (1:36, 2:24) → N12. |
| 7 | Ánh sáng | 4 | **3** ↓ | Lửa trại ấm đẹp (0:00, 3:36). Trừ: **khung gần đen** 2:48, 3:06; trời đêm là dải xám phẳng, cây thành mảng đen → N13. |
| 8 | Màu & tương phản | 3 | **3** = | Cam lửa – xanh đêm có tách, nhưng nền xám tím đơn điệu cả tập. |
| 9 | Máy quay & bố cục | 3 | **3** = | Qua vai + cận luân phiên ổn. Trừ: **cận ngực không đầu khi đang thoại (0:18)** — lặp lại T33 0:30 → N5. |
| 10 | Nhịp dựng | 3 | **3** = | 5.3 s/shot. |
| 11 | FX & đánh | 3 | **3** = | Bàn tay khí xanh cỡ vừa (4:00), cầu lửa (4:36, 4:42), hồn ảnh đen (2:30). Giao đấu nhỏ, chưa có va chạm/ dư âm rõ. |
| 12 | Âm | 3 | **3** = | Chuẩn độ lớn. |
| 13 | Phụ đề & chữ | 4 | **4** = | Chú thích tên tốt. |
| 14 | Lỗi kỹ thuật | 3 | **3** = | Khung gần đen, cận không đầu. |

**Trung bình video: 3.14** (= v05). Không còn mặt < 3 ở tập này. Mặt 3 lên 3 nhưng chưa vững (chưa có cảnh đeo Cự Phủ bằng engine mới).

## Tầng nguồn (so với v05)
Không có thay đổi tầng nguồn mới vào git từ v05 ngoài: engine "góc phủ thoại không cắt cụt đầu, không chui vào vật" (commit 4e79046 — đúng hướng N5, chờ video). Giữ điểm: **A 3 · B 3 · C 3 · D 3 · E 4 · F 2 · G 2 (TB 2.86)**.
- G vẫn 2: kịch bản tới tập 53 + shot tập 46 vừa thêm; Mac vẫn ra bản nét v1 (31–34).
- Thêm **N13** (công thức cảnh đêm) vào tầng C; mở rộng **N12** sang đạo cụ trại (lều, xe).

## 5 cải tiến chung quan trọng nhất
1. **Mac: ngừng bản nét v1; ra nháp v3 tập 28 + 30** lên Releases (đã chốt từ v04, chưa có).
2. **N9 + N8** (điều phối): dừng viết tập mới tới khi v3 tập 01–30 xong; mỗi phiên một worktree; gỡ mp4/ wav khỏi git.
3. **N5** (phim-my-thuat): cỡ cận khi có thoại phải chứa mắt người nói — hết kiểu "cận ngực/ ngọc bội" lúc đang nói (T33 0:30, T34 0:18).
4. **N13** (phim-my-thuat): công thức cảnh đêm — sàn độ sáng, trời có trăng/ mây, cây có viền sáng.
5. **N12** (phim-my-thuat): ngựa/ thú 4 chân có xương + đạo cụ trại (lều vải, xe gỗ).
Kèm **N7** thư viện tiếng động/ nhạc (phim-3d) — vẫn chưa ai nhận.
