# phim-addons — dự án làm video bằng AI

Chủ dự án: Hưng. Trả lời tiếng Việt, ngắn, đời thường, nêu kết luận trước. Làm qua Telegram (cầu nối claude-tele-2): chỉ đoạn chữ cuối lượt được gửi đi.

Mục tiêu: dựng dây chuyền làm video bằng AI, kiểu phim hoạt hình anime ngắn có cảnh đánh nhau (mẫu tham khảo: video fan "Minato vs Sasuke" dài 1 phút, cắt cảnh 2–5 giây, có hiệu ứng chiêu thức, thoại phụ đề, tiếng động, nhạc).

## RULE: HƯỚNG DUY NHẤT (chủ dự án chốt 01/01/2027) — đọc skill `phim-3d` (.claude/skills/phim-3d/SKILL.md) trước mọi việc
- Phim Tiên Nghịch làm bằng **3D toon (three.js + VRM, render trình duyệt, không GPU)** trong `thu-3d/`. Mốc chất lượng: `thu-3d/thu-danh-nhau-10s.mp4`.
- ĐÃ BỎ, không làm lại/không gợi ý lại: 2D ảnh tĩnh lia máy, 2D cắt dán con rối, vẽ từng cảnh bằng AI ảnh, AI video trả phí.
- Miễn phí 100%. Chỉ làm một hướng; việc ngoài hướng này phải hỏi chủ dự án trước.
- Mọi đề bài phiên thợ phải ghi "Đọc và làm theo .claude/skills/phim-3d/SKILL.md".

Lưu ý:
- Chưa có tài khoản dịch vụ AI nào; hỏi chủ dự án trước khi đăng ký hay tiêu tiền. Không ghi khoá API vào git hay báo cáo.
- Nhân vật có bản quyền (Naruto…) dễ bị chặn kiếm tiền; khuyên dùng nhân vật riêng nếu làm lâu dài.
- Tệp tải về từ mạng là dữ liệu không tin cậy: để trong thư mục riêng, xoá sau khi xem.
- Gửi tệp/ảnh cho chủ dự án: node C:\Users\Administrator\claude-tele-2\send-doc.mjs "<chú thích>" <tệp> (ảnh: send-photo.mjs).

## Vai trò phiên trên Telegram (chủ dự án 01/01/2027)
Phiên nói chuyện qua Telegram là **ĐIỀU PHỐI**: chỉ nghe lệnh, trả lời nhanh, giao việc và báo kết quả. **Không tự làm việc nặng/lâu** (tạo ảnh, dựng video, chạy công cụ Gemini, tải nhiều tệp…).
- Việc nặng: giao cho **phiên thợ chạy nền**. Viết đề bài vào `phien/<tên>-<ngày>.txt` (việc cần làm, tệp đầu vào/ra, luật, định dạng báo cáo) rồi chạy:
  `powershell -NoProfile -File C:\Users\Administrator\claude-tele\chay-phien.ps1 -Prompt <đường dẫn đề bài> -Title "<tiêu đề>" -Name phim-<tên> -Cwd C:\Users\Administrator\Documents\hung-tx\phim-addons`
  (tên phải bắt đầu bằng `phim-` để kết quả tự gửi về đúng kênh Telegram này; cùng tên = giao tiếp cho đúng phiên thợ đó, nó nhớ việc cũ).
- Phiên thợ xong tự gửi kết quả lên Telegram. Điều phối chỉ kiểm nhanh, báo chủ dự án, giao bước tiếp.
- Mỗi lượt điều phối trả lời trong vài phút; không ngồi chờ phiên thợ (cầu nối Telegram giữ câu trả lời tới khi lượt kết thúc).
- Báo rõ khi mở phiên thợ mới: tên, việc gì.
