# Chẩn đoán DIỄN XUẤT (mặt 4 "tư thế/ diễn") — phim-dien-xuat 02/01/2027

Nguồn: (1) soát tĩnh 52 tập bằng `python thu-3d/shot/soat_dien_xuat.py 1-59` (bảng đầy đủ: `xuat/SOAT-DIEN-XUAT.md`);
(2) xem nháp Releases `tap-08-nhap.mp4` (168–204 s: Cha–VL–Mẹ) và `tap-50-nhap.mp4` (440–488 s: VL độc thoại), tờ 1 khung/ giây.

## Lỗi thấy được (đếm trên 52 tập)
| # | Lỗi | Số liệu | Ví dụ nháp | Gốc ở engine cũ |
|---|---|---|---|---|
| 1 | **Thoại dài một tư thế / đứng đơ** | 380 câu ≥ 4 s mà tay người nói bị khoá (chắp, khoanh, cầm, sau lưng, `tu-the` ghi tay) | T08: Cha 6 s hai tay đưa thẳng ra trước suốt câu; Mẹ 6 s y hệt; VL cận 7 s chỉ miệng động | cử chỉ cũ = 1 động tác sin tay phải, chỉ khi tay buông, lặp mọi câu; không theo nhịp câu |
| 2 | **Người nghe không phản ứng** | mọi cảnh thoại | T08: họ hàng + VL đứng im khi Cha/ Mẹ nói | người nghe chỉ gật sin³ 0,07 rad; không biểu cảm, không trễ, không đổi trọng tâm |
| 3 | **Mắt nhìn sai** | 279 lượt shot ghi `nhin` chỗ khác khi người khác nói (T47: 73, T46: 24, T52: 21); 180 lượt người nghe quay lưng > 105° với người nói (T52: 79, T34: 35, T32: 16) | — | đầu chỉ xoay ±69°, người quay lưng không nhìn tới; người nói nhìn "người gần nhất" chứ không phải người mình đáp; quay đầu tức thì đúng lúc câu bắt đầu (giật, không trễ) |
| 4 | **Biểu cảm không khớp lời** | 96 lượt mặt cười (`happy` ≥ 0,5) trong câu buồn/ giận/ sợ (T22: 10, T01: 9, T08: 9) | T08 s31 Cha `happy 0.9` cả câu lo lắng | `bieucam_co` giữ nguyên cả shot; không có biểu cảm theo cảm xúc câu |
| 5 | **Độc thoại nội tâm vẫn nhép miệng** | mọi câu `nghi` (T50 ≈ 230 s) | T08 s35 VL "Một tháng nay…" mở miệng; T50 VL ngồi một tư thế 25 s, mắt một chỗ | `ctx.mieng` không xét `nghi`; người khác còn gật như nghe thấy |
| 6 | **Động tác lặp** | tư thế nói phổ biến nhất chiếm 40–100 % câu của tập (T35 100 %, T41 85 %, T39 72 %, T26 70 %) | — | thư viện tay ít, mỗi shot một tư thế cố định |
| 7 | **Đi lại trượt/ lê** | 107 đoạn đi > 3 m/s hoặc < 0,3 m/s | — | bước dự phòng (khi không có clip) kẹp sải 1,2 → trượt khi đi nhanh |
| 8 | **Chớp mắt đều như máy** | mọi nhân vật | — | chu kỳ cố định, không theo chỗ ngắt hơi, không theo cảm xúc |

## Đã sửa ở tầng chung (áp mọi tập, không sửa shot)
- `engine/dienxuat.js` (mới): diễn xuất tự động theo thoại + cảm xúc câu (`cam` giọng v2, hoặc tự đoán như `am/cam_xuc.py`) + hồ sơ tính cách — sửa lỗi 1, 2, 3, 4, 5, 8. Chi tiết: `thu-3d/ENGINE.md` mục DIỄN XUẤT.
- `nghi`: miệng khép, người khác không phản ứng, độc thoại dài có "nhịp nghĩ" (đổi điểm nhìn 3–4,5 s, nghiêng đầu, thở ra) — lỗi 5.
- Bước dự phòng: nhịp bước tự nhanh theo tốc độ đỉnh (sải ≤ 1,1) — lỗi 7; kiểm trượt chân khi render.
- Thư viện hành động đời thường thêm: `thi-le`, `uong`, `rot-tra`, `doc-sach`, `day-cua`, `tay-vai` có `vo` (vỗ vai) — bớt lỗi 6 khi viết shot mới.
- Kiểm tự động khi render (`KIEM … diễn xuất`): đứng đơ > 3 s lúc có thoại, trượt chân, người nghe không nhìn người nói > 1,5 s.

## Còn phải sửa ở shot (phim-3d, theo `xuat/SOAT-DIEN-XUAT.md`)
- 180 chỗ quay lưng: đổi `huong` số sang `"huong": "nv:<người nói>"` (+ `lech_huong`).
- 279 chỗ `nhin` ghi tay chỗ khác lúc người khác nói: bỏ `nhin` để engine tự nhìn (giữ khi cố ý: nhìn đồ vật/ né ánh mắt).
- 96 chỗ `bieucam_co` cười trong câu buồn/ giận: bỏ hoặc đổi sang mốc `bieucam` theo câu (hệ tự động chỉ phụ hoạ khi shot đã ghi biểu cảm).
- Tay khoá lúc thoại dài: đổi `tay` sang `buong`/ `mot-tay-sau` (hoặc `tu-the` không ghi tay) để hệ cử chỉ diễn.
