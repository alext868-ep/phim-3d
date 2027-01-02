# Sinh vật / thú triệu hồi — THAM KHẢO TRƯỚC, MÔ HÌNH THẬT, tự nặn là phương án cuối

Chủ dự án 03/01/2027 (xem mau-trieu-hoi): "ĐẦU RỒNG NHƯ THỔI BÓNG BAY… Google ra lấy bừa một cái còn đẹp hơn."
→ Luật: không tự nặn sinh vật phức tạp (rồng, hổ, phượng, kỳ lân…) bằng khối cầu/ ống. Thứ tự:
1. **Tham khảo**: tranh cổ, tượng đá/ gốm, donghua tiên hiệp (Đấu Phá, Thôn Phệ, Tiên Nghịch donghua) — rút đặc điểm nhận dạng (bảng dưới) trước khi dựng.
2. **Mô hình thật có giấy phép** (CC0, hoặc CC-BY ghi công): Mint free library (mint.gg/free-3d-models, CC0, tải không cần tài khoản), Quaternius, Kenney, Poly Pizza, OpenGameArt, Smithsonian 3D (CC0). Sketchfab cần đăng nhập → hỏi chủ dự án trước khi lập tài khoản.
   Tải bằng `thu-3d/tai_sinh_vat.py` vào `thu-3d/tai-ve/sinh-vat/` (không commit nếu điều khoản mập mờ), ghi `GIAY-PHEP.md`.
3. Mô hình tĩnh/ tư thế cuộn → **cắt phần đọc ra loài** (đầu, móng…) + thân procedural (chuỗi xương/ ống) + râu/ bờm bằng dải. Mô hình có xương → dùng nguyên (engine/thuvat.js).
4. **Phủ shader năng lượng** (thú triệu hồi) lên HÌNH ĐÚNG: giữ vân/ màu mô hình pha màu công pháp + viền fresnel — không làm trong suốt tới mức mất hình.
5. Chưa có mô hình đạt → **không quay cận** sinh vật đó: góc xa, bóng đổ trong mây, mắt loé, một phần thân lướt qua.
6. Kiểm: render 1 khung cận đầu (Idle) — hỏi "người xem không biết gì có gọi ra tên con vật không?".

## Đặc điểm nhận dạng từng loài

**Rồng Trung Hoa (long)** — "cửu tự": đầu lạc đà/ cá sấu (mõm DÀI, mũi to), sừng hươu PHÂN NHÁNH ngả ra sau, mắt quỷ có gờ mày dày, tai bò, cổ rắn, bụng sò (vảy bụng to ngang màu vàng), vảy cá chép, móng ưng (4–5 ngón), chân hổ; râu dài mềm như xúc tu từ mép mõm trôi về sau, bờm/ lông gáy như lửa, vây lưng răng cưa; thân rắn rất dài uốn lượn chữ S (không bay bằng cánh); thường vờn ngọc. Cận đầu: mõm há, nanh, râu bay, mắt rực.
- **Cận đầu** (chủ dự án: "QUAN TRỌNG ĐẦU RỒNG"): vật liệu gốc mô hình (vân + normal map vảy, ánh sáng cảnh) nhuộm màu công pháp giữ sáng tối, sừng/ viền giữ vàng, bờm gần trắng, tự phát sáng nhẹ + viền fresnel — KHÔNG phủ shader năng lượng đặc (mất chi tiết → bóng bay). Góc đẹp: **3/4 và nghiêng**, há miệng gầm góc thấp 3/4; **tránh chính diện** (đầu tròn, mũi to). Mẫu: `shot/mau-dau-rong/` d1–d4, ảnh `xuat/anh-thu/dau-rong-can-4-goc.jpg`.
- Đang dùng: đầu từ `dau-rong.glb` (Mint CC0) + thân ống năng lượng + vây lưng + râu dải (engine/linhthu.js `linh-long`). Còn thiếu: bốn chân móng ưng, vảy bụng rõ trên thân → nâng dần (ưu tiên lấy chân từ mô hình).

**Giao long** — rồng chưa thành: như long nhưng KHÔNG sừng (hoặc sừng nhú), thân to nặng hơn, sống dưới nước, vảy tối (lục/ đen), đầu dẹt kiểu cá sấu/ mãng xà. Cách làm: `linh-long` + tắt sừng (chưa có cờ — cắt sừng bằng `Y_MIN` trong tai_sinh_vat.py cho tệp riêng `dau-giao.glb`).

**Hổ (bạch hổ/ hổ yêu)** — đầu to tròn, trán chữ "Vương" (王) sọc đen, má xù, thân cơ bắp thấp, đuôi dài sọc. Mô hình có xương sẵn: `tai-ve/thu/ho.glb` (Quaternius CC0) qua `"loai": "thu"/"bach-ho"` (engine/thuvat.js). Hổ triệu hồi: dùng mô hình này + phủ shader năng lượng (việc kế tiếp: thêm tuỳ chọn `linh: màu` cho thuvat).

**Phượng hoàng** — đầu gà cổ rắn, mỏ cong, mào, đuôi rất dài nhiều dải như công (5 màu), cánh rộng lông vũ tách ngón, thân lửa. Mô hình gần nhất có sẵn: `tai-ve/thu/chim.glb` (diều hâu có xương) → phóng to + đuôi dải dài + shader lửa. Tìm mô hình phượng/ công CC0 trước khi làm.

**Xà / mãng xà** — đầu tam giác dẹt, mắt dọc, lưỡi chẻ, thân thuôn không chân, vảy hoa văn. Thân = ống procedural (như linh-long, bỏ sừng/ vây/ râu); ĐẦU phải từ mô hình (rắn CC0: Quaternius/ Poly Pizza).

**Kỳ lân (qilin)** — đầu rồng (1–2 sừng), thân hươu/ ngựa phủ vảy, móng guốc, đuôi bò xù, lửa quanh chân. Cách làm: ngựa có xương `ngua.glb` + đầu rồng cắt (`dau-rong.glb`, thu nhỏ) + vảy/ lửa.

**Muỗi máu (T58 — búng máu hoá muỗi to lớn)** — thân dài, chân rất dài khúc vằn, vòi nhọn, cánh trong. Đang dùng: mô hình muỗi Mint CC0 nguyên con (`mosquito.glb`) + shader máu đỏ sẫm + cánh nhoè + máu phun rồi tụ hình (`muoi-mau`, engine/linhthu.js). Cỡ ≥ 5 m để đọc là "to lớn" cạnh rồng.

**Quy (huyền vũ)** — rùa mai lục giác dày, thường quấn rắn; đầu rùa. Tìm mô hình rùa CC0 (Quaternius có rùa); rắn quấn = ống procedural + đầu rắn mô hình.

## Công cụ
- `python thu-3d/tai_sinh_vat.py [--lai]`: tải bằng `curl` (urllib bị trang chặn 403) + cắt (hằng số vùng cắt N/U/Y_MIN/HAM ghi ở đầu tệp; đo bằng hình chiếu đỉnh trước khi đặt).
- Engine nạp bằng `napLinhThu(S)` (shot.html chờ nạp xong mới dựng); thiếu tệp → cảnh báo `KIEM` + đầu khối tạm.
