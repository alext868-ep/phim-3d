# Nguyên tác — đối chiếu nhiều nguồn (chủ dự án chốt 02/01/2027)

Mọi nguồn truyện trên mạng đều **không chính thức**, có thể **sai hoặc thiếu**. Viết/ rà kịch bản phải **so sánh nhiều bản**.

## NGUỒN CHUẨN = BẢN CŨ của tác giả (chủ dự án quyết 02/01/2027)
Phim theo **bản cũ** — bản mà các bản dịch Việt dựa theo, khán giả Việt quen — **không** theo bản tác giả đã sửa hiện có trên Khởi Điểm.
- Chuẩn tình tiết/ sự kiện/ con số: **bản gốc Trung bản cũ** nếu tìm được (trang truyện Trung lưu bản cũ/ bản in); không có thì **đa số các bản dịch Việt (≥ 2 trang)**.
- **Khởi Điểm hiện tại** (bản sửa) chỉ để **tham khảo**/ **điền chỗ bản Việt thiếu** (đoạn mất, câu cắt) **mà không mâu thuẫn bản cũ**.
- Cảnh **chỉ có ở bản hiện tại** (vd VL làm sập hàng trăm cửa đá ở Tập 19): **không mâu thuẫn bản cũ thì giữ**; mâu thuẫn thì theo bản cũ.
- Tên riêng/ xưng hô tiếng Việt: theo bản dịch Việt đa số + `kich-ban/TU-DIEN-TEN.md`. Bản Việt gõ sai rõ ràng (vd "Ti Đồ Nam", nhân vật đã chết lại xuất hiện) → sửa theo logic truyện, ghi vào bảng lệch.

## Luật đối chiếu
1. **Mỗi chương ≥ 3 nguồn:** bản Trung (bản cũ nếu có; bản Khởi Điểm để tham khảo) + **≥ 2 bản dịch Việt ở 2 trang khác nhau**.
   - Việt đang dùng được: **truyenhoan.com** (`/tien-nghich/chuong-N.html`, khung `#chapter-c`) và **metruyenchu.com.vn** (`/tien-nghich/chuong-N-<mã>`, khung `div.truyen`; danh sách chương 1–100 ở trang truyện, chương sau lấy link "chương sau"). Hai trang **cùng một bản dịch** (02/01/2027 so từng chữ: chỉ khác ngắt đoạn, chữ chèn dấu chấm kiểu "ch.ết"). wetruyen.com = bản sao y truyenhoan. metruyencv đã đóng (02/2026); truyenfull/ tangthuvien lỗi máy chủ; truyenchu tải bằng JS chưa lấy được chữ.
   - Trung: Khởi Điểm `m.qidian.com/book/1264634` (miễn phí tới chương 116; chương 117+ VIP — không mua). Danh mục có chèn chương ngoại truyện → lập bảng theo tiêu đề "第N章".
2. **Đoạn chỉ một nguồn có:** chỉ có ở bản Việt (đa số) → **theo bản Việt** (bản cũ). Chỉ có ở Khởi Điểm → giữ nếu không mâu thuẫn bản cũ. Chỉ có ở một trang Việt → đánh dấu, không tự thêm.
3. **Bảng lệch:** `kich-ban/DOI-CHIEU/chuong-NNN.md` (NNN = số chương Trung, 3 chữ số; ghi kèm số chương Việt) — ngắn: nguồn nào, lệch gì, chọn gì, lý do. **Không chép nguyên văn dài.** Bảng lập trước 02/01/2027 18:00 chọn theo bản Trung — khi rà lại phải **lật theo bản cũ**.
4. Sửa kịch bản theo bảng → ghi `xuat/TIEN-DO.md` các shot/ giọng cần cập nhật (phim-3d), tập cần render lại (Mac; tập đã có bản nét → đợt RENDER LẠI TOÀN BỘ).

## Cách lấy chữ an toàn
- Tải HTML trực tiếp (curl), bóc đúng **khung chữ chương** bằng `python -I`; bỏ script/ iframe/ link quảng cáo. Trang tự chuyển hướng/ popup cờ bạc **không có nghĩa là không có chữ**.
- Trang tải chữ bằng JS: Playwright với **Chrome có sẵn** (`executablePath: C:\Program Files\Google\Chrome\Application\chrome.exe` — bản headless-shell kèm Playwright lệch phiên bản), chặn ảnh/ media/ font và **mọi domain khác domain trang**, đóng popup, không bấm/ tải/ đăng nhập; lấy `innerText` khung chương; đóng trình duyệt sau mỗi chương.
- Thư mục tạm **ngoài repo**, tên riêng của phiên (vd `Documents/phimkb33-tam`) — nhiều phiên dùng chung máy; **xoá khi xong**. Không lưu nguyên văn truyện vào repo.

## Điều đã biết về các bản (02/01/2027)
- Khởi Điểm hiện là **bản tác giả đã sửa**: chương **52–61** và **64–70** bị **gộp, viết lại rút gọn** ("缩改"); chương **105** "đã sửa, thêm gần nghìn chữ".
- Bản dịch Việt dịch theo **bản cũ đầy đủ**: khớp Khởi Điểm ở phần lớn chương; **khác cốt truyện** ở khoảng Việt 43–44 (Vương Hạo bị Lữ Vân Kiệt luyện làm dược lô, VL ngộ đạo) và Việt 48–61 (VL thắng tỷ thí, cứu Vương Hạo, sư tổ, Tàng Kinh Các, giết Trương Cuồng, luyện Chu Bằng thành khôi lỗi, bế quan Tượng Xà sơn…).
- Số chương Việt ≠ số Trung từ khoảng chương 48: vd Việt 86 = Trung 101; Việt 87 = Trung 102–104; Việt 100 "Vương Lâm bỏ mạng" = Trung 117.
