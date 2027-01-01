# Tiến độ dựng phim Tiên Nghịch chương 1–10 (phiên phim-3d)

Cập nhật: 01/01/2027 (đang chạy).

## Đã xong
- Engine 3D hướng đối tượng `thu-3d/engine/` + `shot.html` + `render.mjs --shot` + `giong.py` + `am_tap.py` + `dung_tap.mjs` (xem `thu-3d/ENGINE.md`).
- Tập 1: 48 shot (`thu-3d/shot/tap-01/`, sinh từ `_viet.py`), giọng xong (144 s). Đang render 1080p → `xuat/tap-01.mp4`.
- Tập 2: 57 shot viết xong (`thu-3d/shot/tap-02/`), đang tạo giọng.

## Làm tiếp (lượt sau)
1. `cd thu-3d && node dung_tap.mjs tap-01 --song 3` (chỉ render shot đã đổi/chưa có) → gửi `xuat/tap-01.mp4`.
2. Nhân vật Mac mới push → render lại các shot có nhân vật tạm: xem `xuat/CHO-NHAN-VAT.md`, chạy `node dung_tap.mjs tap-01 --chi sXX,sYY --lai --ghep`.
3. Tập 2: `python giong.py tap-02` (nếu giong.json chưa có) → xem thử vài khung → `node dung_tap.mjs tap-02`.
4. Tập 3–6: viết `shot/tap-0N/_viet.py` theo `kich-ban/tap-0N.md`, thêm bối cảnh B15–B29 + hành động còn thiếu vào engine.
5. Ghép `xuat/tien-nghich-chuong-1-10.mp4` (ffmpeg concat các tập).
