# Ghép, âm thanh, xuất bản bằng ffmpeg (việc của Mac — luật 0)

Tài liệu phụ của skill `phim-3d`. Pipeline hiện có: `thu-3d/dung_tap.mjs`, `ghep_tong.mjs`, `am_tap.py`.

## 1. Ghép nhiều đoạn (concat)
- `-f concat -c copy` chỉ an toàn khi MỌI đoạn cùng codec, cỡ, **pix_fmt, color_range, fps**. Một đoạn lạc (vd `yuvj420p` full range) → giữa phim đổi độ sáng mà không báo lỗi. Kiểm **từng đoạn** (không kiểm tệp đã ghép — nó chỉ báo đoạn đầu):
  `ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt,color_range,r_frame_rate doan.mp4`
- Mọi đoạn render ra nên cố định: `-pix_fmt yuv420p -r 24 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709` (gắn nhãn bằng `setparams` trong `-vf` cho chắc).
- Cắt chính xác khung: đặt `-ss` SAU `-i` và mã hoá lại; `-c copy` chỉ cắt được ở keyframe.

## 2. Chất lượng mã hoá
| Dùng | CRF | preset |
|---|---|---|
| Bản nét lưu/ đăng | 18 | slow |
| Thường | 20–22 | medium |
| Nháp review (480p) | 26–28 | veryfast |
YouTube tự mã hoá lại → tải lên chất lượng cao: `-c:v libx264 -preset slow -crf 18 -profile:v high -bf 2 -g 48 -c:a aac -b:a 192k -ar 48000 -movflags +faststart`. (`-g` = 2×fps.)
Toon có mảng màu phẳng → dễ vệt dải màu (banding): thêm `-tune animation` và hạt phim nhẹ (engine có `gian`).

## 3. Âm thanh
- Chuẩn độ to YouTube ≈ **-14 LUFS**, đỉnh ≤ -1 dBTP: `-af loudnorm=I=-14:TP=-1:LRA=11` (chạy 2 lượt cho chính xác: lượt 1 `print_format=json` lấy số đo, lượt 2 truyền `measured_*`).
- Thoại ưu tiên: hạ nhạc khi có thoại (ducking) — `sidechaincompress` với thoại làm tín hiệu điều khiển, hoặc tự giảm 6–10 dB trong `am_tap.py` theo mốc thoại.
- Fade âm 10–30 ms ở mỗi điểm cắt để khỏi "tách".
- J/L-cut: cho tiếng shot sau vào trước 6–12 khung (xem `dien-anh.md` §7).

## 4. Xem tổng nhanh
- Tờ ảnh tổng để review thẩm mỹ: `ffmpeg -i tap.mp4 -vf "fps=1/10,scale=320:-2,tile=6x6" -frames:v 1 to.jpg`.
- Phát hiện khung đen/ trắng lạc: `-vf blackdetect=d=0.1:pix_th=0.05` ; đoạn im lặng lạc: `-af silencedetect=n=-45dB:d=1.5`.

## Nguồn
- digitalsamba/agent-video-toolkit (MIT, ~3.2k sao): skill `ffmpeg` (bẫy concat/ color range, bảng CRF, thông số YouTube) — đọc, chắt lọc, viết lại.
- Tài liệu ffmpeg chính thức (loudnorm, blackdetect, silencedetect) — kiến thức chung.
- ĐÃ LOẠI: kajisho5/ffmpeg-skill (giấy phép không rõ — NOASSERTION), các skill "AI video" trả phí (Higgsfield, ElevenLabs, LTX…) — ngoài hướng dự án.
