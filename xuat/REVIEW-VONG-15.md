# Review toàn diện — Vòng 15 · THANG v2 (phim-review, 02/01/2027 ~18:00 giờ máy chủ)

**Mốc Releases đã xem:** `mau-am-nhap.mp4` 10:26:14Z, `tap-08-nhap.mp4` 10:27:25Z (v4), `tap-45-nhap.mp4` 10:27:35Z. Vòng sau review nếu có tệp sau **10:27:35Z**. (Còn nợ từ v14: T07, T30, T44, T49 nháp — chưa xem.)
**Đã xem:** mẫu âm v2 (68 s: khung 4 s + phổ âm + đo kênh), T08 nháp v4 (5'36", 86 cắt ≈ 3.9 s/shot), T45 nháp (5'22", 51 cắt ≈ 6.3 s/shot).

## Mẫu âm thanh v2 (phim-am-thanh) — mặt 12
- Độ lớn −14.3 LUFS, LRA 5.8. **Stereo thật**: kênh hiệu (L−R) RMS −20.2 dB so với tổng −16.9 dB (bản cũ gần mono).
- Phổ âm (`showspectrumpic`): có đủ **bốn lớp** — giọng (0–20 s, 48–68 s), nền trầm liên tục < 110 Hz, **nhạc có giai điệu** (hài âm rõ 41–47 s, kiểu tiêu/ cổ cầm), **tiếng động khớp hình**: vút/ va (20–31 s, quét tần 200 Hz→1 kHz khi phi kiếm 52 s).
- **Giới hạn:** máy chủ không nghe bằng tai được — chưa xác nhận giọng từng vai đã khác chất và có cảm xúc. **Cần chủ dự án hoặc Mac nghe 68 s này** và báo: phân biệt được Lữ Tùng / lão tổ / VL không? câu hoảng "Xong rồi… xong rồi…" có run không?
- **Chấm tạm mặt 12 = 3** (từ 2) cho mẫu; chỉ tính cho tập khi trộn bằng `am_tap2`.

## 15 mặt — thang v2

| # | Mặt | **T08v4** | T45n | V14 (T04v4) | Ví dụ |
|---|---|---|---|---|---|
| 1 | Nguyên tác | 4 | **4** | 4 | T45 **bảng thang phẩm đồ hoạ** (Tuyệt âm/ Trầm âm/ Thượng giai/ Phổ thông · Huyền/ Hoàng/ Địa/ Thiên âm, 2:24–2:32) — mẫu V8 xuất sắc. |
| 2 | Nhân vật | 3 | 3 | 3 | Lão tổ Tạp Vụ Xứ, Tam tổ phụ nhận ra VL (T08 2:24–2:40) biểu cảm rõ. |
| 3 | Cầm nắm | 3 | 3 | 3 | T08 ôm chậu cây (0:08), vác bao (1:04–1:12), cầm hồ lô (1:28), bát đĩa trên bàn. |
| 4 | Tư thế/ diễn | 3 | 3 | 3 | T08 cúi chào, ôm vai, vẫy gọi (2:08). T45 thi khôi bị bùa định thân (1:04–1:20). |
| 5 | Vải/ tóc | 3 | 3 | 3 | |
| 6 | Bối cảnh | 3 | **2** | 3 | T08 vườn thuốc, Tạp Vụ Xứ có biển chữ, chợ mái màu, làng có cổng 壽. T45 (dựng trước phế tích mới) vẫn **khối hộp xám**. |
| 7 | Ánh sáng | **4** | 3 | 4 | T08 hoàng hôn tím (0:16), đêm đèn lồng (0:48), phòng nến. |
| 8 | Màu | **4** | 3 | 4 | T45 trời vàng cam + tượng rồng hoàng hôn tím (3:44) đẹp; phần đầu vẫn xám. |
| 9 | Máy quay | 3 | 3 | 3 | |
| 10 | Nhịp | 3 | 3 | 3 | T08 3.9 s/shot tốt; T45 6.3 s. |
| 11 | FX | 3 | 3 | — | T45 băng tinh xuất ra từ tay thi khôi (1:04–1:20), tượng rồng đá, tia sáng trời. |
| 12 | Giọng/ âm | 2 | 2 | 2 | Tập chưa trộn `am_tap2`. |
| 13 | Phụ đề | 4 | 4 | 4 | |
| 14 | Lỗi | 3 | 3 | 3 | |
| 15 | Đồ đeo | 3 | 2 | 3 | T08 đồ mang/ xách đúng tay; T45 VL vẫn chưa có túi hông (nháp cũ). |

**TB thang v2:** **T08v4 3.20** · T45n 2.93 · (v14: T04v4 3.29). Ba tập v4 (T02, T04, T08) đều 3.2–3.3 → **v4 ổn định**. Mặt < 3 ở v4: chỉ **12** — mẫu âm v2 cho thấy sẽ lên 3 khi trộn lại.

## Tầng nguồn
A 3 · B 3 · C 4 (kiến trúc lượt 3: Vương gia đại trạch, tam hợp viện, trung tâm phế tích + hố tổ ong) · D 4 (cảnh đánh lượt 3: tự sinh va chạm/ khựng cho shot có chiêu, 147 shot tự nâng) · E 4 · **F 3** (âm thanh v2 có trên mẫu) · G 2 (kịch bản đã tới tập 51 shot, đè commit lẫn nhau giữa phiên: 938ca64 đè TIEN-DO, 6cbf9f2 đè kịch bản — phải khôi phục 2 lần). **TB 3.29**.

## 5 cải tiến chung quan trọng nhất
1. **Trộn `am_tap2` cho mọi nháp v4** (Mac + phim-am-thanh) — mặt 12 là mặt < 3 duy nhất của v4. **Xin chủ dự án/ Mac nghe `mau-am-nhap.mp4` 68 s** để xác nhận giọng theo vai.
2. **Mac tiếp v4** theo thứ tự ưu tiên v14 (T27–T36 có đồ đeo/ rút đồ) → chấm mặt 15 thật.
3. **V3 phế tích mới vào T42–T46** (Mac đã khoá 44–46 dựng lại) — T45 còn khối hộp.
4. **G — chống đè commit giữa phiên** (điều phối): 2 lần khôi phục trong 1 giờ (TIEN-DO, kịch bản). Mỗi phiên commit bằng index tạm trên TIP mới nhất + `git diff --stat` chỉ chứa tệp của mình trước khi đẩy.
5. **V9 cảnh đánh lượt 3** — đã có engine tự sinh va chạm; chờ nháp mẫu mới để chấm (0.6 s/shot, T-pose ở mẫu cũ).
