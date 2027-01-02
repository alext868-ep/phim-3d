# Bảng vai → giọng (GIONG-VAI) — đạo diễn âm thanh, cập nhật 02/01/2027 (giọng mới VieNeu + Piper)

Nguồn máy đọc: `thu-3d/am/giong_vai.py` (bảng `NGOAI` = giọng mới, `GV` = edge-tts dự phòng + tốc độ/ màu EQ). Giấy phép: `thu-3d/GIAY-PHEP.md` mục "Giọng đọc mới".
Bật cho một tập: `"am_v2": true` trong `shot/tap-NN/tap.json` → `python giong.py tap-NN` (máy có venv bộ đọc — xem VIEC-MAC "Giọng mới"). Máy chưa cài bộ đọc thì tự lùi về edge-tts cột dự phòng.

**Chọn giọng:** mỗi vai chính một giọng THẬT khác người (VieNeu SDK 3.9.2 có 25 giọng có sẵn: 14 nam, 11 nữ, Bắc/Trung/Nam — `Vieneu().list_preset_voices()`). Vai phụ dùng chung giọng thì tách bằng cao độ + formant + màu EQ. Dẫn truyện dùng giọng kể chuyện, khô, đứng giữa.

| Vai | Nhân vật — chất giọng | Giọng mới | Δ cao độ | Formant | Màu EQ | Dự phòng edge-tts |
|---|---|---|---|---|---|---|
| `dan` | Dẫn truyện: trầm ấm, chậm, kể chuyện cổ — đứng ngoài, không cảm xúc gắt | `vieneu:Thiện Minh` | +0 Hz | 1.00 | am | NamMinh +2% -10 Hz, formant 0.93 |
| `vl` | Vương Lâm 15 tuổi: thiếu niên, trong, nói ít, nội tâm; giận thì nén | `vieneu:Xuân Vĩnh` | +6 Hz | 1.04 | trong | NamMinh +14% +16 Hz, formant 1.08 |
| `vl4` | Vương Lâm trưởng thành: trầm lạnh, chậm, dứt khoát | `vieneu:Hải Đăng` | +0 Hz | 1.00 | lanh | NamMinh +2% +2 Hz, formant 1.02 |
| `cha` | Cha (Vương Thiên Thuỷ): nông dân, dày, thật, hơi khàn | `vieneu:Quốc Tuấn` | -6 Hz | 0.95 | day | NamMinh +6% -16 Hz, formant 0.90 |
| `me` | Mẹ: hiền, ấm, hơi run khi lo | `vieneu:Ngọc Huyền` | +0 Hz | 1.00 | am | HoaiMy +4% -6 Hz, formant 0.97 |
| `ct` | Chú Tư: sang sảng, nhanh, cởi mở | `vieneu:Quang Sơn` | +0 Hz | 1.00 | sang | NamMinh +18% -2 Hz, formant 0.96 |
| `bc` | Bác Cả: kẻ cả, chậm, giọng mũi | `vieneu:Thanh Bình` | -4 Hz | 0.95 | mui | NamMinh +2% -12 Hz, formant 0.92 |
| `vt` | Vương Trác: thiếu niên kiêu, mỏng, hơi mũi | `vieneu:Adam` | +4 Hz | 1.02 | mong | NamMinh +12% +8 Hz, formant 1.05 |
| `vh` | Vương Hạo: trẻ, nhanh, lanh lảnh | `vieneu:Minh Triết` | +10 Hz | 1.06 | mong | NamMinh +22% +22 Hz, formant 1.12 |
| `tsh` | Trương sư huynh: lạnh, ngắn | `vieneu:Minh Đức` | -2 Hz | 0.98 | lanh | NamMinh +10% -4 Hz, formant 0.98 |
| `tam` | Tam sư huynh áo đen: vô cảm, đều | `vieneu:Minh Đức` | -10 Hz | 0.94 | lanh | NamMinh +0% -10 Hz, formant 0.95 |
| `nu` | Nữ đệ tử: lạnh | `piper:vi_VN-vais1000-medium` | +0 Hz | 1.00 | lanh | HoaiMy +8% +2 Hz, formant 1.02 |
| `gia` | Trưởng lão già: khàn, chậm | `vieneu:Thiền Tâm Đức` | -8 Hz | 0.92 | khan | NamMinh -4% -20 Hz, formant 0.88 |
| `ton` | Tôn trưởng lão: già, gắt | `vieneu:Thái Sơn` | -10 Hz | 0.90 | khan | NamMinh +0% -18 Hz, formant 0.89 |
| `tdn` | Trưởng lão/ nhân vật uy: trầm, uy | `vieneu:Đức Trí` | -16 Hz | 0.88 | day | NamMinh -6% -28 Hz, formant 0.86 |
| `th` | Trương Hổ: thật thà, nhanh | `vieneu:Adam` | +2 Hz | 1.00 | trong | NamMinh +16% +10 Hz, formant 1.06 |
| `tgh` | Tống Hành: the thé, khinh người (tập 34 đang ghi nhầm vai "th" — đổi sang "tgh") | `vieneu:Minh Triết` | +6 Hz | 1.04 | mui | NamMinh +4% +12 Hz, formant 1.07 |
| `th28` | Trương Hổ 28 tuổi: trầm hơn, từng trải | `vieneu:Thái Sơn` | +0 Hz | 0.97 | am | NamMinh +0% -16 Hz, formant 0.94 |
| `luu` | Lưu sư huynh "Hoàng Thử Lang": âm dương quái khí | `vieneu:Quang Sơn` | +6 Hz | 1.02 | mui | NamMinh +8% +6 Hz, formant 1.03 |
| `by` | Đệ tử áo trắng: lười, kiêu | — |  |  | mui | NamMinh +6% +0 Hz, formant 1.00 |
| `tl` | Tiểu Lục: trai làng vui vẻ | `vieneu:Xuân Vĩnh` | +10 Hz | 1.06 | sang | NamMinh +14% +10 Hz, formant 1.06 |
| `tp` | Từ Phi | `vieneu:Đoan Trang` | +0 Hz | 1.00 | trong | HoaiMy +4% +6 Hz, formant 1.00 |
| `tsd` | Tiểu sư đệ: trẻ con | `vieneu:Ngọc Linh` | +30 Hz | 1.10 | trong | HoaiMy +10% +28 Hz, formant 1.12 |
| `lpn` | Nữ uy nghiêm | `vieneu:Mai Anh` | -10 Hz | 0.95 | lanh | HoaiMy -6% -20 Hz, formant 0.92 |
| `nkd` | Nữ (kẻ địch) | `vieneu:Quỳnh Anh` | +0 Hz | 1.00 | trong | HoaiMy +2% +12 Hz, formant 1.04 |
| `dl1` | Dân làng nữ | `vieneu:Thùy Dung` | +0 Hz | 1.00 | am | HoaiMy +18% +6 Hz, formant 1.00 |
| `tm` | Thi mị: mờ đục | — |  |  | ma | NamMinh -25% -44 Hz, formant 0.82 |
| `qn` | Quái nhân da lam: tiếng lạ, ngập ngừng | — |  |  | ma | NamMinh -28% -28 Hz, formant 0.88 |
| `alg` | Ảo ảnh lão giả: trầm, uy, vang | `vieneu:Phạm Tuyên` | -20 Hz | 0.86 | huyen | NamMinh -14% -34 Hz, formant 0.86 |
| `qt` | Giọng trong quan tài: khàn đục, lạnh | — |  |  | ma | NamMinh -22% -56 Hz, formant 0.80 |
| `bd` | Giọng khàn méo sau hoá hình | — |  |  | khan | NamMinh -6% -36 Hz, formant 0.84 |
| `tc` | (bảng cũ) | `vieneu:Đức Trí` | -6 Hz | 0.94 | | bảng VAI cũ |

## Cảm xúc câu thoại (`cam` trong từng câu của shot; không ghi thì tự đoán từ chữ)

| cam | Δ tốc độ | Δ cao độ | Δ âm lượng | nghỉ sau dấu phẩy / dấu câu |
|---|---|---|---|---|
| `thuong` | +0% | +0 Hz | +0% | 0.00 s / 0.00 s |
| `gian` | +8% | +6 Hz | +15% | 0.00 s / 0.05 s |
| `het` | +4% | +14 Hz | +30% | 0.00 s / 0.05 s |
| `buon` | -12% | -6 Hz | -10% | 0.18 s / 0.35 s |
| `nghen` | -16% | -4 Hz | -15% | 0.25 s / 0.45 s |
| `thi-tham` | -6% | -2 Hz | -25% | 0.08 s / 0.20 s |
| `so` | +6% | +8 Hz | -5% | 0.05 s / 0.12 s |
| `tho-doc` | -4% | +2 Hz | +0% | 0.22 s / 0.30 s |
| `lanh` | -6% | -6 Hz | -5% | 0.05 s / 0.15 s |
| `kieu` | -2% | +4 Hz | +5% | 0.05 s / 0.15 s |
| `vui` | +6% | +8 Hz | +5% | 0.00 s / 0.08 s |
| `ngac` | +4% | +12 Hz | +10% | 0.00 s / 0.10 s |
| `tram-tu` | -10% | -4 Hz | -8% | 0.15 s / 0.30 s |
| `uy` | -8% | -8 Hz | +10% | 0.10 s / 0.25 s |

Hậu kỳ lúc trộn (`am_tap2.py`): thì thầm đổi sang tiếng hơi (LPC), hét thì bão hoà nhẹ và có hơi thở trước, sợ/ nghẹn thì run, nội tâm nghe "trong đầu". Vang theo không gian, EQ theo màu.
Tốc độ % chỉ áp cho edge-tts và Piper (length_scale). VieNeu đọc theo nhịp tự nhiên của giọng; cảm xúc vẫn có ngắt nghỉ theo mệnh.

## Việc cho phim-3d
- Tập 34: vai Tống Hành đang ghi `th`, trùng khoá với Trương Hổ. Đổi thành `tgh`.
- Shot mới: ghi `cam` cho câu có cảm xúc rõ.

## Vai tập 52–55 (03/01/2027) — mỗi cảnh hai người nói là hai người đọc khác nhau
| Vai | Giọng mới | Δ cao độ | Formant |
|---|---|---|---|
| `vt24` | `vieneu:Thanh Bình` | -4 Hz | 0.97 |
| `dhn` | `vieneu:Thiền Tâm Đức` | -14 Hz | 0.90 |
| `na` | `vieneu:Thiền Tâm Đức` | +10 Hz | 1.05 |
| `km` | `vieneu:Phạm Tuyên` | -4 Hz | 0.96 |
| `vd` | `vieneu:Minh Triết` | +6 Hz | 1.03 |
| `evd` | `vieneu:Kim Thanh` | +4 Hz | 1.02 |
| `vhtt` | `vieneu:Quang Sơn` | -6 Hz | 0.96 |
| `ttu` | `vieneu:Thái Sơn` | -4 Hz | 0.95 |
| `cvt` | `vieneu:Đức Trí` | -4 Hz | 0.95 |
| `tdtk` | `vieneu:Đức Trí` | -8 Hz | 0.94 |
| `tdna` | `vieneu:Adam` | +0 Hz | 1.00 |
| `tdnu` | `vieneu:Mai Anh` | +0 Hz | 1.00 |
| `tnk` | `vieneu:Minh Triết` | +4 Hz | 1.02 |
| `cq` | `vieneu:Quang Sơn` | +0 Hz | 1.00 |
| `dtmt` | `vieneu:Xuân Vĩnh` | +4 Hz | 1.03 |
| `tnvp` | `vieneu:Thanh Bình` | -8 Hz | 0.95 |
| `tvp` | `vieneu:Minh Đức` | +0 Hz | 1.00 |
| `ngu` | `vieneu:Quang Sơn` | +4 Hz | 1.00 |
| `lson` | `vieneu:Minh Triết` | +4 Hz | 1.02 |
| `tat` | `vieneu:Đức Trí` | +0 Hz | 1.00 |
| `lgd` | `vieneu:Thiền Tâm Đức` | -10 Hz | 0.92 |
| `hh` | `vieneu:Thục Đoan` | +0 Hz | 1.00 |
| `lp` | `vieneu:Thanh Bình` | +0 Hz | 1.00 |
| `msh` | `vieneu:Thái Sơn` | -8 Hz | 0.94 |
| `tdn` | `vieneu:Phạm Tuyên` | -12 Hz | 0.90 |
