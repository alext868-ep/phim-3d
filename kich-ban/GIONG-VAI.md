# Bảng vai → giọng (GIONG-VAI) — đạo diễn âm thanh, 02/01/2027

Nguồn máy đọc: `thu-3d/am/giong_vai.py` (bảng `GV`). Sửa ở đó rồi chạy lại đoạn in bảng này. Vai không có trong bảng thì suy từ bảng cũ `VAI` trong `giong.py` (formant theo cao độ).
Bật cho một tập: `"am_v2": true` trong `shot/tap-NN/tap.json` → `python giong.py tap-NN` (máy chủ, edge-tts), sau đó Mac trộn bằng `am_tap.py` (tự chuyển sang `am_tap2.py`).

**Cách phân vai khi chỉ có 2 giọng Việt gốc:** formant (âm sắc, độ "to con": < 1 là dày, già; > 1 là mỏng, trẻ), cao độ, nhịp và màu EQ. Bốn thứ đổi cùng lúc thì hai vai cạnh nhau nghe ra hai người. Dẫn truyện khô, trầm ấm, luôn đứng giữa, không vang. Nhân vật có vang theo không gian và pan theo chỗ đứng.

| Vai | Giọng gốc | Tốc độ | Cao độ | Âm lượng | Formant | Màu | Nhân vật — chất giọng |
|---|---|---|---|---|---|---|---|
| `dan` | NamMinh | +2% | -10 Hz | +0% | 0.93 | am | Dẫn truyện: trầm ấm, chậm, kể chuyện cổ — đứng ngoài, không cảm xúc gắt |
| `vl` | NamMinh | +14% | +16 Hz | +0% | 1.08 | trong | Vương Lâm 15 tuổi: thiếu niên, trong, nói ít, nội tâm; giận thì nén |
| `vl4` | NamMinh | +2% | +2 Hz | +0% | 1.02 | lanh | Vương Lâm trưởng thành: trầm lạnh, chậm, dứt khoát |
| `cha` | NamMinh | +6% | -16 Hz | +0% | 0.90 | day | Cha (Vương Thiên Thuỷ): nông dân, dày, thật, hơi khàn |
| `me` | HoaiMy | +4% | -6 Hz | +0% | 0.97 | am | Mẹ: hiền, ấm, hơi run khi lo |
| `ct` | NamMinh | +18% | -2 Hz | +10% | 0.96 | sang | Chú Tư: sang sảng, nhanh, cởi mở |
| `bc` | NamMinh | +2% | -12 Hz | +0% | 0.92 | mui | Bác Cả: kẻ cả, chậm, giọng mũi |
| `vt` | NamMinh | +12% | +8 Hz | +0% | 1.05 | mong | Vương Trác: thiếu niên kiêu, mỏng, hơi mũi |
| `vh` | NamMinh | +22% | +22 Hz | +0% | 1.12 | mong | Vương Hạo: trẻ, nhanh, lanh lảnh |
| `tsh` | NamMinh | +10% | -4 Hz | +0% | 0.98 | lanh | Trương sư huynh: lạnh, ngắn |
| `tam` | NamMinh | +0% | -10 Hz | +0% | 0.95 | lanh | Tam sư huynh áo đen: vô cảm, đều |
| `nu` | HoaiMy | +8% | +2 Hz | +0% | 1.02 | lanh | Nữ đệ tử: lạnh |
| `gia` | NamMinh | -4% | -20 Hz | +0% | 0.88 | khan | Trưởng lão già: khàn, chậm |
| `ton` | NamMinh | +0% | -18 Hz | +5% | 0.89 | khan | Tôn trưởng lão: già, gắt |
| `tdn` | NamMinh | -6% | -28 Hz | +5% | 0.86 | day | Trưởng lão/ nhân vật uy: trầm, uy |
| `th` | NamMinh | +16% | +10 Hz | +0% | 1.06 | trong | Trương Hổ: thật thà, nhanh |
| `tgh` | NamMinh | +4% | +12 Hz | +0% | 1.07 | mui | Tống Hành: the thé, khinh người (tập 34 đang ghi nhầm vai "th" — đổi sang "tgh") |
| `th28` | NamMinh | +0% | -16 Hz | +0% | 0.94 | am | Trương Hổ 28 tuổi: trầm hơn, từng trải |
| `luu` | NamMinh | +8% | +6 Hz | +0% | 1.03 | mui | Lưu sư huynh "Hoàng Thử Lang": âm dương quái khí |
| `by` | NamMinh | +6% | +0 Hz | -5% | 1.00 | mui | Đệ tử áo trắng: lười, kiêu |
| `tl` | NamMinh | +14% | +10 Hz | +0% | 1.06 | sang | Tiểu Lục: trai làng vui vẻ |
| `tp` | HoaiMy | +4% | +6 Hz | +0% | 1.00 | trong | Từ Phi |
| `tsd` | HoaiMy | +10% | +28 Hz | +0% | 1.12 | trong | Tiểu sư đệ: trẻ con |
| `lpn` | HoaiMy | -6% | -20 Hz | +5% | 0.92 | lanh | Nữ uy nghiêm |
| `nkd` | HoaiMy | +2% | +12 Hz | +0% | 1.04 | trong | Nữ (kẻ địch) |
| `dl1` | HoaiMy | +18% | +6 Hz | +0% | 1.00 | am | Dân làng nữ |
| `tm` | NamMinh | -25% | -44 Hz | +0% | 0.82 | ma | Thi mị: mờ đục |
| `qn` | NamMinh | -28% | -28 Hz | +0% | 0.88 | ma | Quái nhân da lam: tiếng lạ, ngập ngừng |
| `alg` | NamMinh | -14% | -34 Hz | +5% | 0.86 | huyen | Ảo ảnh lão giả: trầm, uy, vang |
| `qt` | NamMinh | -22% | -56 Hz | +0% | 0.80 | ma | Giọng trong quan tài: khàn đục, lạnh |
| `bd` | NamMinh | -6% | -36 Hz | +0% | 0.84 | khan | Giọng khàn méo sau hoá hình |

## Cảm xúc câu thoại (`cam` trong từng câu của shot; không ghi thì tự đoán từ chữ)

| cam | Δ tốc độ | Δ cao độ | Δ âm lượng | nghỉ sau dấu phẩy / dấu câu | hậu kỳ |
|---|---|---|---|---|---|
| `thuong` | +0% | +0 Hz | +0% | 0.00 s / 0.00 s |  |
| `gian` | +8% | +6 Hz | +15% | 0.00 s / 0.05 s |  |
| `het` | +4% | +14 Hz | +30% | 0.00 s / 0.05 s | bão hoà nhẹ + nhấn 2,5 kHz, hơi thở trước câu |
| `buon` | -12% | -6 Hz | -10% | 0.18 s / 0.35 s |  |
| `nghen` | -16% | -4 Hz | -15% | 0.25 s / 0.45 s | run nhẹ, ngắt dài |
| `thi-tham` | -6% | -2 Hz | -25% | 0.08 s / 0.20 s | đổi sang tiếng hơi (LPC, kích nhiễu) |
| `so` | +6% | +8 Hz | -5% | 0.05 s / 0.12 s | run 6,5 Hz, hơi thở trước |
| `tho-doc` | -4% | +2 Hz | +0% | 0.22 s / 0.30 s | hơi thở vào trước, thở ra sau câu |
| `lanh` | -6% | -6 Hz | -5% | 0.05 s / 0.15 s |  |
| `kieu` | -2% | +4 Hz | +5% | 0.05 s / 0.15 s |  |
| `vui` | +6% | +8 Hz | +5% | 0.00 s / 0.08 s |  |
| `ngac` | +4% | +12 Hz | +10% | 0.00 s / 0.10 s |  |
| `tram-tu` | -10% | -4 Hz | -8% | 0.15 s / 0.30 s |  |
| `uy` | -8% | -8 Hz | +10% | 0.10 s / 0.25 s |  |

Ví dụ trong shot: `{"vai": "vl", "text": "Cha… con đi đây.", "cam": "nghen"}`. Câu nội tâm vẫn dùng `nghi: true` (tự là `tram-tu`, nghe "trong đầu").

## Việc cho phim-3d
- Tập 34: vai Tống Hành đang ghi `th`, trùng khoá với Trương Hổ. Đổi thành `tgh`.
- Shot mới: ghi `cam` cho câu có cảm xúc rõ (giận, khóc, hét, thì thầm). Cách tự đoán chỉ bắt được dấu `!` và một số từ khoá.

## Giọng mới (Mac, dài hạn)
VieNeu-TTS v3 Turbo (Apache-2.0 cả code lẫn trọng số, có sẵn khoảng 20 giọng Việt Bắc/Trung/Nam, nhân bản từ mẫu 3–8 s, chạy CPU/ONNX trên Mac). Khi Mac chạy xong bộ thử `VIEC-MAC.md` mục "Giọng mới", thêm cột giọng VieNeu cho từng vai ở bảng trên.
