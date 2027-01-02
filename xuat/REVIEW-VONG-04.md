# Review toàn diện — Vòng 04 (phim-review, 02/01/2027 ~12:10 giờ máy chủ)

**Mốc Releases đã xem:** tệp mới nhất `tap-27.mp4` 2027-01-02T04:48:35Z. Vòng sau chỉ review video nếu có tệp sau **04:48:35Z**.
**Video:** 10 tệp up lại 11:41–11:48 +07 (tập 02–08, 10, 23, 27). Tập 02–04 dung lượng y hệt bản cũ; các tập còn lại **chỉ trộn lại âm** — đã kiểm T27 (0:50, 1:40, 3:40: hình y v1, hộp vàng vẫn che) và T05. → **Không chấm lại hình**; giữ điểm v03, chỉ xác nhận thêm âm: T27 −14,0 LUFS, T05 −14,2 LUFS, 2 kênh.
**Mới vòng này:** review **tầng nguồn** (A–G) theo yêu cầu chủ dự án.

## 14 mặt video (giữ từ v03 — chưa có hình v2/v3)

| # | Mặt | V01 | V02 | V03 | **V04** |
|---|---|---|---|---|---|
| 1 | Nguyên tác & dễ hiểu | 4 | 4 | 4 | 4 |
| 2 | Nhân vật | 3 | 3 | 3 | 3 |
| 3 | Cầm nắm & tay | 2 | 2 | 2 | 2 (chờ v3) |
| 4 | Tư thế/ diễn | 2 | 2 | 2 | 2 (chờ v3) |
| 5 | Vải áo/ tóc | 3 | 3 | 3 | 3 |
| 6 | Bối cảnh | 2 | 3 | 2 | 2 (chờ v3) |
| 7 | Ánh sáng | 3 | 3 | 3 | 3 |
| 8 | Màu & tương phản | 2 | 3 | 2 | 2 (chờ v3) |
| 9 | Máy quay & bố cục | 3 | 2 | 3 | 3 |
| 10 | Nhịp dựng | 3 | 2 | 3 | 3 |
| 11 | FX & đánh | 2 | 2 | 3 | 3 |
| 12 | Âm | 2 | 2 | 3 | 3 (B1 đạt trên 4 tập) |
| 13 | Phụ đề & chữ | 4 | 4 | 4 | 4 |
| 14 | Lỗi kỹ thuật | 3 | 2 | 3 | 3 |

Mặt < 3 (3, 4, 6, 8): **không tăng vì chưa có hình render bằng engine mới**, không phải vì chưa sửa — B2, B3, B6, cầm nắm đều đã xong engine. → Chốt **RENDER LẠI TOÀN BỘ (phiên bản v3)**, nháp 480p tập 30 + 28 trước.

## Tầng nguồn (A–G)

| Tầng | Điểm | Đo được (bằng chứng) | Việc (backlog) |
|---|---|---|---|
| **A** Thiết kế nhân vật | **2** | 97 mẫu `.vrm` (VRM 1.0), 51–54 xương người. **Biểu cảm: 14 chuẩn, 0 riêng** ở cả 97 mẫu. Lò xo: tóc + tà áo (28–124 khớp), **tay áo 0/97**, **twist 1/97**. **Vương Lâm 20 tuổi không có mẫu** — dùng mẫu 15t phóng ×1,06 (`nhanvat.js` MUON) → nhân vật chính sai giai đoạn ở mọi tập T2x. 33 vai mượn mẫu người khác, 45 mục gốc `seed` tạm. Dung lượng 4,4–11,6 MB/mẫu. | N1, N2, N3, N4 |
| **B** Đạo cụ & thú | **3** | `camnam.js` có điểm cầm/ kiểu ngón cho ~40 đạo cụ (mới, tốt); đồ đeo lưng tự đặt (B2). Thú/ yêu thú (rết, giao long, rắn, hổ) rõ hình nhưng rig đơn giản (uốn thân), chưa có bộ hành động (vồ, quẫy, gầm). | (sau N5) |
| **C** Bối cảnh | **3** | 44 bối cảnh cho 2.680 shot; 2 bối cảnh chiếm 21% (`trong-nha` 284, `thuong-tung` 282). Công thức tái dùng tốt, B3 thêm núi 3 tầng. Nhưng code dồn trong 2 tệp 110 KB. | N11 |
| **D** Engine | **3** | Hướng đối tượng rõ (nhanvat/ hanhdong/ mayquay/ hieuung/ boicanh/ kiemtra/ congthuc); 49 hành động, 9+ kiểu máy, công thức đấu 4 nhịp, phủ thoại tự động. **Lỗi lặp** trong `kiem/` (43 tập): đèn mặt quá mạnh tự hạ **1.340 lần**, người nói mất đầu khỏi khung **≥ 830**, máy trong khối **280**, khung trống **2.873** → đang vá lúc render, chưa sửa gốc. `hieuung2.js` 162 KB. | N5, N11 |
| **E** Kịch bản & công thức shot | **4** | 52 tập kịch bản có QUY-UOC, tóm tắt chương, danh sách nhân vật/ bối cảnh theo lô; thoại bám truyện; chú thích tên/ "Tập trước/ sau". Công thức shot đang chuyển sang mẫu (`dau`, phủ thoại). Thiếu mẫu dùng chung cho mộng cảnh Tư Đồ Nam (B4 phần phim-3d). | B4 |
| **F** Âm thanh | **2** | Chuẩn âm đạt (B1). Nhưng **53 vai chỉ 2 giọng** edge-tts (NamMinh, HoaiMy), khác nhau bằng tốc độ/ cao độ; tiếng động + nhạc **tổng hợp bằng code**, không có thư viện thật. | N6, N7 |
| **G** Quy trình | **2** | **Nghẽn ở Mac**: kịch bản tới tập 51, shot ~44, bản nét tới 30, hàng đợi render lại (cầm nắm + v3) cho 1–30. **Git**: gói 1,17 GiB, nhiều `.idx` mồ côi; 548 MB `.vrm`; mp4/ wav ≈ 38 MB vẫn trong git (trái luật 5b); nhiều phiên chung một thư mục làm việc → pull hỏng liên tục (đã gặp 4/4 lượt review). SKILL.md lỗi thời (ghi "Nhân vật hiện có: Seed-san"). | N8, N9, N10 |

**TB tầng nguồn: 2.7.** Yếu nhất: A (nhân vật), F (giọng/ tiếng), G (quy trình).

## 5 cải tiến chung quan trọng nhất (đã giao trong `BACKLOG-CAI-TIEN.md`)
1. **RENDER LẠI TOÀN BỘ v3** (Mac) — engine đã gom B1–B13 + cầm nắm; nháp 480p tập 30 + 28 trước để xác nhận mặt 3, 4, 6, 8.
2. **N1** mẫu thật **Vương Lâm 20 tuổi** (Mac) — nhân vật chính đang dùng mẫu 15 tuổi phóng to ở mọi tập T2x.
3. **N5** sửa gốc 4 lỗi lặp của `kiem/` (đèn mặt, mất đầu, máy trong khối, khung trống) — phim-my-thuat.
4. **N6 + N7** giọng theo nhóm vai + thư viện tiếng động/ nhạc có giấy phép (nghiên cứu TTS mới: hỏi chủ dự án trước khi cài) — phim-3d.
5. **N8 + N9** mỗi phiên một `git worktree`, gỡ mp4/wav khỏi git; tạm dừng viết tập mới tới khi Mac ra v3 tập 01–30 — điều phối.
Kèm: N3 biểu cảm riêng, N4 xương tay áo/ twist (Mac + phim-my-thuat) → vào v4.
