# Nguyên tác — đối chiếu nhiều nguồn (chủ dự án chốt 02/01/2027)

Mọi nguồn truyện trên mạng đều **không chính thức**, có thể **sai hoặc thiếu**. Viết/ rà kịch bản phải **so sánh nhiều bản**.

## Luật
1. **Mỗi chương đối chiếu ít nhất 3 nguồn:**
   - (1) **Bản gốc tiếng Trung** — Khởi Điểm `m.qidian.com/book/1264634` (chương đọc miễn phí; hiện miễn phí tới chương 116), hoặc sj.qq.com/ trang truyện Trung khác còn chương.
   - (2)(3) **≥ 2 bản dịch Việt ở 2 trang khác nhau** — đang dùng được: **truyenhoan.com** (`/tien-nghich/chuong-N.html`, khung `#chapter-c`) và **metruyenchu.com.vn** (`/tien-nghich/chuong-N-<mã>`, khung `div.truyen`; danh sách chương 1–100 ở trang truyện, chương sau lấy link "chương sau"). wetruyen.com = bản sao y truyenhoan (không tính là nguồn thứ hai). metruyencv đã đóng (02/2026); truyenfull/ tangthuvien lỗi máy chủ; truyenchu tải bằng JS, chưa lấy được chữ.
2. **Khi các nguồn lệch:**
   - **Tình tiết/ sự kiện/ tên** → ưu tiên **bản gốc Trung**.
   - **Câu chữ/ xưng hô tiếng Việt** → theo **bản dịch Việt phổ biến nhất** (đa số) + `kich-ban/TU-DIEN-TEN.md`.
   - **Đoạn chỉ một nguồn có** (nghi bịa/ thiếu) → **đánh dấu trong bảng**, **không tự thêm** nếu không có bản gốc xác nhận.
3. **Bảng lệch:** `kich-ban/DOI-CHIEU/chuong-NNN.md` (NNN = số chương **Trung**, 3 chữ số) — ngắn: nguồn nào (mã chương từng nguồn), lệch gì, chọn gì, lý do. **Không chép nguyên văn dài** (tối đa vài chữ để nhận ra chỗ).
4. Sửa kịch bản theo bảng → ghi `xuat/TIEN-DO.md` các shot/ giọng cần cập nhật (phim-3d), tập cần render lại (Mac).

## Cách lấy chữ an toàn
- Tải HTML trực tiếp (curl), bóc đúng **khung chữ chương** bằng `python -I`; bỏ script/ iframe/ link quảng cáo. Trang tự chuyển hướng/ popup cờ bạc **không có nghĩa là không có chữ**.
- Trang tải chữ bằng JS: Playwright với **Chrome có sẵn** (`executablePath: C:\Program Files\Google\Chrome\Application\chrome.exe` — bản headless-shell kèm Playwright lệch phiên bản), chặn ảnh/ media/ font và **mọi domain khác domain trang**, đóng popup, không bấm/ tải/ đăng nhập; lấy `innerText` khung chương; đóng trình duyệt sau mỗi chương.
- Thư mục tạm **ngoài repo**, tên riêng của phiên (vd `Documents/phimkb33-tam`) — nhiều phiên dùng chung máy; **xoá khi xong**. Không lưu nguyên văn truyện vào repo.

## Điều đã biết về các bản (02/01/2027)
- Khởi Điểm hiện là **bản tác giả đã sửa**: chương **52–61** và **64–70** bị **gộp, viết lại rút gọn** ("缩改"); chương **105** "đã sửa, thêm gần nghìn chữ". Từ chương 117 là chương VIP (trả phí — không mua).
- Bản dịch Việt (truyenhoan = metruyenchu, cùng một bản dịch) dịch theo **bản cũ đầy đủ**: khớp Khởi Điểm ở phần lớn các chương; **khác hẳn cốt truyện** ở khoảng Việt 43–44 và Việt 48–61 (≈ Trung 43–44, 50–70 bản cũ). Việc chọn bản cũ hay bản hiện tại cho tập 22–31: **chờ chủ dự án quyết — giữ nguyên, chưa chèn**.
- Số chương Việt ≠ số Trung từ khoảng chương 48 (bản Việt gộp/ tách khác): vd Việt 86 "Ngọc giản hồn phách" = Trung 101; Việt 87 "Điệu kiếp" = Trung 102–104; Việt 100 "Vương Lâm bỏ mạng" = Trung 117.
