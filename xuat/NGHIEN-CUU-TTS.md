# N6(b) — TTS tiếng Việt miễn phí nhiều giọng (phim-3d, 02/01/2027)

Chỉ báo cáo, **chưa cài gì** — cần chủ dự án duyệt. Thông tin giấy phép viết theo hiểu biết hiện có, **phải kiểm lại trang gốc trước khi dùng cho kênh kiếm tiền**.

| Lựa chọn | Giọng Việt | Chạy không GPU | Giấy phép (cần xác minh) | Nhận xét |
|---|---|---|---|---|
| **edge-tts** (đang dùng) | 2 (NamMinh, HoaiMy) | có (dịch vụ mạng) | điều khoản Microsoft, không phải giấy phép mở | ổn định, tự nhiên; ít giọng — đã bù bằng hồ sơ nhóm giọng (N6a) |
| **Piper** (rhasspy) | vài giọng vi_VN | có, rất nhanh trên CPU | mã MIT; **mỗi giọng có giấy phép riêng** theo bộ dữ liệu | hợp nhất nếu tìm được giọng vi có giấy phép thương mại; chất lượng thấp hơn edge |
| **MMS-TTS (Meta, vie)** | 1 | có | CC-BY-NC (không thương mại) | không dùng được cho kênh kiếm tiền |
| **XTTS v2 (Coqui)** | nhân bản giọng từ mẫu | chậm trên CPU | CPML — không thương mại | loại |
| **F5-TTS / VietTTS (cộng đồng VN)** | nhân bản giọng | rất chậm trên CPU | tuỳ bản, nhiều bản CC-BY-NC | loại nếu cần thương mại |

**Đề xuất:** giữ edge-tts + hồ sơ nhóm giọng trong `am_tap.py` (đã làm). Nếu cần thêm giọng thật khác, thử **Piper** với giọng vi có giấy phép thương mại rõ ràng — hỏi chủ dự án trước khi cài.
