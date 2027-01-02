# Review toàn diện — Vòng 18 · THANG v2 + mặt 16 (phim-review, 02/01/2027 ~18:45 giờ máy chủ)

**Mốc Releases đã xem:** `mau-chuan.mp4` 2027-01-02T11:18:06Z (bản nét 4 shot mẫu chuẩn m01–m04 — chủ dự án đã duyệt làm mốc). Vòng sau review nếu có tệp sau **11:18:06Z**.
**Đã xem:** mẫu chuẩn (39 s, khung 1.5 s; −14.0 LUFS, kênh hiệu L−R −18 dB = stereo tốt) và **T49 nháp** (8'21", khung 10 s; tập chủ dự án chấm 1/10; −14.0 LUFS, **kênh hiệu −74 dB = mono**, 102 cắt ≈ 4.9 s/shot) để hiểu vì sao 1/10.

## Vì sao T49 bị 1/10 — đối chiếu khung
| Lỗi thấy được | Ví dụ | Tầng chung phải sửa |
|---|---|---|
| **Vách hang đầy đốm đen như chấm bi** | 0:20–1:40 (cũng ở T50) | vân đá hang (texture thủ tục sai tỉ lệ) → texture CC0 đá hang có normal |
| **Trời "bảy sắc" = dải cầu vồng loè loẹt** phủ cả khung | 5:20–7:50 | trời dị tượng: cầu vồng mảnh nằm trên trời xanh/ hoàng hôn, không phải nền gradient 7 màu |
| Đồng cỏ phẳng trống, tháp là khối hộp có mái vàng | 5:30–6:50 | phim-kien-truc: tháp đá có tầng, mái cong; cỏ instancing |
| Mặt trắng nhợt dưới đèn lạnh, đứng im nói | 0:40–1:10 | ánh sáng chính + viền (BUOC-NHAY-LON bước 3) + bộ diễn |
| Âm mono | toàn tập | `am_tap2 --tron` (Mac đã bật mặc định lúc 18:2x — T49 up trước) |

## 15 + 1 mặt

| # | Mặt | **T49n** | **Mẫu chuẩn** | Ví dụ |
|---|---|---|---|---|
| 1 | Nguyên tác | 4 | — | T49 chú thích "Cự Ma tộc", "Giám sát sứ tu chân quốc cấp ba — Lâm Dịch", luật "năm tháng · mười vạn dặm · 7 lệnh bài". |
| 2 | Nhân vật | 3 | 3 | Mẫu chuẩn da mềm hơn, mắt có ánh; T49 mặt nhợt. |
| 3 | Cầm nắm | 3 | 3 | |
| 4 | Diễn | **2** | 3 | T49 đứng im nói nhiều; mẫu chuẩn chỉ tay ra chiêu (33 s), khoanh tay (18 s). |
| 5 | Vải/ tóc | 3 | 3 | Mẫu chuẩn tóc đuôi ngựa bay đẹp (6–7.5 s). |
| 6 | Bối cảnh | **2** | 3 | Mẫu: núi trong biển mây, sân nhà cửa song, rừng thông đêm — núi vẫn chóp. |
| 7 | Ánh sáng | **2** | **4** | Mẫu: ngược sáng hoàng hôn trên mặt (13.5 s), đêm trăng viền mặt (22.5 s), hoàng hôn đỏ rực (28.5 s). |
| 8 | Màu | **2** | 4 | T49 cầu vồng loè loẹt; mẫu tách nóng–lạnh tốt. |
| 9 | Máy | 3 | 4 | Mẫu: OTS giữ trục + xoá phông (9–13.5 s), toàn cảnh núi mây, thấp nhìn lên (3 s). |
| 10 | Nhịp | 3 | 3 | |
| 11 | FX | 3 | 3 | Mẫu: vòng sáng chân + bùng sáng (30–31.5 s) — bùng trắng hơi cháy khung. |
| 12 | Âm | **2** | 3 | T49 mono; mẫu stereo. |
| 13 | Phụ đề | 4 | 4 | |
| 14 | Lỗi | **2** | 3 | T49 đốm đen vách hang. |
| 15 | Đồ đeo | 2 | 3 | |
| **16** | **Chất lượng hình (so gốc)** | **1** | **2** | Mẫu: da bóng mềm, xoá phông, tia sáng — vẫn toon, núi chóp, vật liệu trơn. |

**TB 15 mặt:** T49n **2.67** (mặt < 3: 4, 6, 7, 8, 12, 14, 15) · mẫu chuẩn ≈ **3.3** (13 mặt chấm được). Khoảng cách T49 ↔ mẫu chuẩn chủ yếu ở **ánh sáng, màu, bối cảnh** — đúng phần tầng chung.

## Tầng nguồn
A 3 · B 3 · C 4 · D 4 · E 4 · F 3 (âm v2 mặc định mọi tập từ 18:2x) · G 2 · H (đổ bóng/ vật liệu) **1→2** (da mờ lại, mẫu chuẩn đạt ánh sáng 4; nút thắt: pháp tuyến mặt VRoid — `BUOC-NHAY-LON.md`). **TB 3.1**.

## 5 cải tiến chung quan trọng nhất
1. **Đưa "công thức ánh sáng mẫu chuẩn" thành mặc định mọi shot** (phim-my-thuat): ngược sáng/ viền + nguồn chính có hướng như m02–m04 — mặt 7/8 T49 lên được 3–4 mà không cần vẽ thêm gì.
2. **Texture CC0 cho đá hang/ vách/ đất** (phim-my-thuat + phim-kien-truc, V11): xoá đốm chấm bi (T49, T50) — lỗi khán giả thấy ngay.
3. **Trời dị tượng có chừng mực** (phim-my-thuat): "trời bảy sắc" = cầu vồng/ cực quang mảnh trên nền trời thật, giới hạn bão hoà; áp mọi bối cảnh dị tượng.
4. **Âm v2 mặc định** (Mac đã bật) — kiểm T49 ghép lại có stereo.
5. **Nợ review**: T07, T30, T44 nháp (T49 đã xem).
