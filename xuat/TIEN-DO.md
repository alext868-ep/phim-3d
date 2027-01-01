# Tiến độ phim Tiên Nghịch chương 1–10

**Phân công (chủ dự án chốt):** máy chủ Windows = kịch bản, shot, engine, giọng edge-tts. **Mac = render + trộn âm + ghép từng tập + ghép tổng.** Máy chủ KHÔNG render nữa. Hướng dẫn cài/chạy: `VIEC-MAC.md` mục "RENDER TRÊN MAC".

Lệnh chung trên Mac (trong `thu-3d/`, sau `git pull`):
```bash
export FFMPEG=~/bin/ffmpeg
node dung_tap.mjs tap-NN --song 3     # render mọi shot + am_tap.py + ghép → xuat/tap-NN.mp4 (1080p)
node ghep_tong.mjs                     # khi đủ 6 tập → xuat/tien-nghich-chuong-1-10.mp4 (+ bản nén 720p)
```

## Trạng thái từng tập (máy chủ)
| Tập | Shot | Giọng | Dài (theo giọng) | Trạng thái |
|---|---|---|---|---|
| 01 Ly hương | 74 | xong (bản dài + rà soát) | 310 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-01 --song 3` (bản cũ 2'27" đã xoá khỏi xuat/) |
| 02 Tiên nhân | 68 | xong (bản dài + rà soát hành động) | 328 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-02 --song 3` |
| 03 Vô tình | 67 | xong (bản dài + rà soát hành động) | 316 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-03 --song 3` |
| 04 Thế lợi | 55 | xong | 361 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-04 --song 3` |
| 05 Hạt châu đá | 66 | xong (bản dài + rà soát hành động) | 309 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-05 --song 3` |
| 06 Nhập môn | 58 | xong (rà soát hành động) | 328 s | **SẴN ĐỂ MAC RENDER** → `node dung_tap.mjs tap-06 --song 3` |

Ghi chú:
- Mọi nhân vật đã có .vrm của Mac (quần chúng mượn mẫu `dan-lang-1/2`, `nu-quyen`, `truong-ho`, `de-tu-hnp`, engine tự nhuộm màu áo). Vương Lâm dùng bản `-rach` (Tập 3 bò bậc, Tập 5–6 sau khi rơi vực) và `-ao-xam` (Tập 6 cuối).
- Tập nào dài hơn kịch bản là do thoại dài; giọng từ Tập 2 đã tăng tốc ~20%.
- Shot cần render lại khi có .vrm mới: `xuat/CHO-NHAN-VAT.md`.

Tổng dự kiến ≈ 32 phút (6 tập × 5–6 phút). Thứ tự render: 04, 06 (đã sẵn từ trước) → 01 → 02 → 03 → 05 → `node ghep_tong.mjs`.

## Mac
(Mac ghi 1 dòng mỗi tập render xong ở đây.)
