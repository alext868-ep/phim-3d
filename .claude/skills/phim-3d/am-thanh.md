# Âm thanh — luật của đạo diễn âm thanh (phim-am-thanh, 02/01/2027)

Tài liệu phụ của skill `phim-3d`. Chẩn đoán gốc: `xuat/CHAN-DOAN-AM-THANH.md`. Bảng vai: `kich-ban/GIONG-VAI.md`.

## Hệ thống (v2) — bật từng tập bằng `"am_v2": true` trong `shot/tap-NN/tap.json`
| Tệp | Việc |
|---|---|
| `thu-3d/giong.py` | edge-tts (máy chủ). v2: bảng vai `am/giong_vai.py`, cảm xúc `am/cam_xuc.py`, ngắt nghỉ theo mệnh, dời formant (âm sắc) → `giong/tap-NN/*-v2-*.mp3` |
| `thu-3d/am_tap.py` | Mac gọi như cũ. Tập có `am_v2` thì tự chuyển sang `am_tap2.py` |
| `thu-3d/am_tap2.py` | trộn: thoại + foley/FX tự động + nền liên tục + nhạc theo cảm xúc → `khung-tap-NN/am.wav` (48 kHz stereo, −14 LUFS, ≤ −1,5 dBTP) |
| `thu-3d/am/xu_ly.py` | DSP chỉ dùng numpy: EQ, nén, cổng nhiễu, vang theo không gian, pan, thì thầm LPC, dời formant, hơi thở |
| `thu-3d/am/tieng.py` | tiếng động tự tổng hợp: bước chân 8 nền, vải, ngồi/quỳ/ngã, đồ vật (sứ, gỗ, kim loại, giấy, rót nước), kiếm (ra vỏ, chạm, chém), tiên hiệp (phi kiếm rít, linh khí, pháp trận, bùa cháy, loé, tụ khí, nổ, va đập, sấm), môi trường (gió, chim, côn trùng, lửa, suối, mưa, đám đông, room tone, hang) |
| `thu-3d/am/nhac.py` | nhạc cổ phong tự tổng hợp: tranh (gảy/vê), cổ cầm (phiếm âm), nhị (vuốt nốt), sáo, tiêu, tỳ bà, đại cổ, chiêng, chuông, dây nền. Chủ đề + cảm xúc |
| `thu-3d/am/tu_dong.py` | tự gắn âm theo bối cảnh/ hành động/ hiệu ứng, tính pan từ máy quay |
| `thu-3d/am/tai_am.py` | (tuỳ chọn, Mac) tải thư viện CC0 vào `am/kho/` (bị .gitignore). Có `am/kho/<tên>.wav` thì bộ trộn dùng tệp đó thay tiếng tổng hợp |

**Hai chế độ:**
- `"am_v2": "tron"` — CHỈ TRỘN v2, giữ giọng cũ. Lúc trộn thì đổi âm sắc (formant theo `GV`), đoán cảm xúc (thì thầm, hét, thở), thêm foley, nền, nhạc tự chọn. Độ dài không đổi, nên **không phải render lại hình**: Mac chạy `node dung_tap.mjs tap-NN --w 854 --h 480 --chi-ghep`.
- `"am_v2": true` — v2 đầy đủ: `giong.py` tạo lại giọng v2 (nhịp/ ngắt nghỉ theo cảm xúc). Độ dài đổi, nên phải render lại hình. Dùng cho đợt render lại toàn bộ.
- Tập chưa đặt `am.nhac` ở đâu thì tự chọn nhạc theo bối cảnh + giờ (`tu_dong.NHAC_BC`). Tiếng va (`va_shot`) và `am.lang` do phim-canh-danh giữ, dùng chung với `am_tap.py`.

## Luật
1. **Thoại là vua.** RMS thoại ≈ −20 dBFS trước master. Nhạc thấp hơn 7 dB và nhường thêm 9 dB khi có lời. Nền thấp hơn khoảng 12–18 dB và nhường 4 dB. Không thứ gì được đè chữ.
2. **Mỗi vai một chất giọng** (GIONG-VAI). Hai vai hay nói với nhau phải khác nhau ít nhất hai trong bốn thứ: formant, cao độ, nhịp, màu. Dẫn truyện khô, ấm, đứng giữa. Nội tâm (`nghi`) nghe "trong đầu", không pan.
3. **Cảm xúc:** câu có cảm xúc rõ thì ghi `cam` (`gian` `het` `buon` `nghen` `thi-tham` `so` `tho-doc` `lanh` `kieu` `vui` `ngac` `tram-tu` `uy`). Buồn thì chậm, nhỏ, ngắt dài. Giận thì nhanh, gắt. Hét thì có hơi trước câu.
4. **Không có khoảng chết:** mọi shot có nền theo bối cảnh + giờ (bảng `BC` trong `tu_dong.py`). Bối cảnh mới phải thêm một dòng vào `BC`: không gian vang, nền chân, lớp nền.
5. **Hành động nào cũng có tiếng:** `di` → bước chân theo nền, nhịp theo tốc độ đi. Đổi tư thế → vải. `ngoi`/`quy`/`nga` → tiếng riêng. Hiệu ứng `hu` → tiếng tiên hiệp (bảng trong `su_kien`). Hành động hay hiệu ứng mới thì thêm một dòng vào `su_kien`, không ghi tay trong từng shot.
6. **Nhạc kể chuyện:** `am.nhac` đặt cảm xúc (`vuong-lam` `buon` `em` `lang` `le-hoi` `tu-luyen` `huyen` `cang` `tram` `dang` `hung-trang` `chien` `ket` `im`). Cảnh đánh (`hk.va`, máy `giao-dau`, ≥ 2 đòn) tự sang `chien` rồi trả về nhạc cũ. Dùng `im` trước khoảnh khắc lớn: im lặng cũng là nhạc.
7. **Không gian:** `hang` 3,2 s, `dai` (đại điện) 2,6 s, `nui` 1,6 s có vọng xa, `rung` 0,7 s, `phong` 0,45 s, `ngoai` khô. Thoại và foley cùng đi qua kênh vang của shot, nên nghe cùng một chỗ.
8. **Stereo:** thoại pan tối đa ±0,35 theo chỗ đứng trên khung. Bước chân và FX tối đa ±0,6. Nhạc và nền rộng (L/R khác hạt). Không có gì nằm hẳn một bên tai.
9. **Chuẩn ra:** −14 LUFS tích hợp, đỉnh thật ≤ −1,5 dBTP (loudnorm 2 lượt + limiter), 48 kHz stereo. Tập nào cũng đo lại: `ffmpeg -i tap.mp4 -af ebur128=peak=true -f null -`.
10. **Giấy phép:** mặc định mọi âm đều tự tổng hợp (không vướng quyền). Tệp tải về chỉ nhận CC0 hoặc CC-BY (ghi công vào `thu-3d/GIAY-PHEP.md` và thẻ cuối tập), để trong `am/kho/`, không commit. Không dùng Pixabay, Mixkit, Sonniss, BBC vào repo. Nhạc Kevin MacLeod (CC-BY) có thể bị Content ID claim, nên chỉ dùng khi đã ghi công và sẵn sàng khiếu nại.

## Mặt 12 khi review (phim-review): giọng, tiếng động, nhạc, độ lớn
| Điểm | Mốc |
|---|---|
| 1–2 | một giọng cho nhiều vai, đọc đều đều, shot câm/ khoảng chết, nhạc lặp không theo cảnh, đè thoại, mono, lệch −14 LUFS quá 2 LU |
| 3 | nghe rõ thoại, vai chính phân biệt được, có nền ở mọi shot, nhạc đổi theo đoạn, −14 ± 1 LUFS |
| **4** | **giọng phân vai rõ và có cảm xúc (giận/ buồn/ thì thầm khác nhau), tiếng động đủ theo hành động (bước chân theo nền, vải, tiên hiệp), nhạc theo cảm xúc có chủ đề, trộn sạch (stereo, vang đúng không gian, nhạc nhường thoại)** |
| 5 | như 4 + nhịp âm thanh dẫn cảm xúc: khoảng lặng có chủ đích, J/L-cut, hit-stop có im lặng trước đòn, chủ đề Vương Lâm biến tấu theo giai đoạn |

Thang v2 trong SKILL.md (mặt 12) dùng chung mốc này; bảng trên là chi tiết để chấm.

Cách chấm nhanh: nghe 3 đoạn 20 s (đối thoại, di chuyển, đánh) bằng tai nghe. Đo `ebur128` và `astats` (kênh L−R phải khác −∞).

## NHẠC TỰ SÁNG TÁC + TIẾT CHẾ TIẾNG (chủ dự án 02/01/2027: "nhiều âm thanh rác, ting ting… tự sáng tác cho phù hợp, sống động")
**Dọn rác — luật:**
- Mỗi tiếng phải có lý do trên hình. Hạt linh khí, quả cầu trôi, loé nhỏ (`loe-diem` co < 1), kiếm quang lướt qua: **im lặng**. Tu luyện (`toa-thien`) không thêm tiếng ngân, để nhạc drone lo.
- Tiếng CHÍNH (va chạm, nổ, phi kiếm, chém, ngã: `tu_dong.CHINH`) đặt RMS −24 dB, tức dưới thoại 4 dB. Tiếng PHỤ (vải, bước chân, khí, loé…) đặt −32/−33 dB, tức **dưới thoại ≥ 12 dB**. Mọi tiếng động nhường thoại thêm 4 dB.
- Tiếng NGÂN (`tu_dong.NGAN`: loe, linh-khi, chuông, keng…) **tối đa 1 lần / 20 s**. Shot pháp thuật (`tu_dong.PHAP`) cho 1 lần / 4 s. Chạm kiếm thật (`keng-va` từ `va_shot`) không bị giới hạn.
- Cấm sóng sin chói ở dải cao: `linh_khi` là luồng khí (nhiễu dải trung + nền trầm); `loe` là phồng khí trầm; `keng` trầm, tắt nhanh, lọc dưới 6 kHz. am_tap.py (v1) cũng đã tiết chế `chuong/chuong-cao/keng/huyen-ao`. Nhạc cũ bỏ chuông.

**Nhạc tự soạn — `am/soan.py`** (bản quyền của dự án):
- Viết MIDI bằng code, không cần thư viện; 480 tick = 1 giây phim, nên nốt ăn đúng cắt cảnh và cú va. Thang ngũ cung cung–thương–giốc–chuỷ–vũ (điệu Cung/ Thương/ Chuỷ/ Vũ).
- Phối bằng **FluidSynth + GeneralUser GS** (giấy phép ở GIAY-PHEP.md). Nhạc cụ GM: Koto = cổ tranh, Harp trầm = cổ cầm, Fiddle = nhị, Shakuhachi = tiêu, Flute = sáo trúc, Shamisen = tỳ bà, Taiko = trống lớn, Timpani, chũm choẹ Trung Hoa = chiêng nhỏ, String Ens/ Tremolo/ Cello = dây nền, Choir Aahs = hợp xướng, French Horn = kèn đồng.
- Chủ đề (leitmotif, `CHU_DE`): `vuong-lam` (tiêu trầm, cô độc, kiên định) · `tu-do-nam` (kèn đồng + trống lớn, ngạo nghễ) · `gia-dinh` (cổ tranh ấm) · `tu-luyen` (drone dây trầm + cổ cầm thưa) · `chien` (trống dồn **tăng tốc dần**, nhị, tỳ bà, dây tremolo) · `bi` (nhị độc tấu) · `hung` (dàn dây + hợp xướng + định âm).
- Biến tấu mỗi lần nhắc lại: dịch bậc, nén nhịp, láy (hoa âm), chừa hơi thở, khoảng lặng giữa các câu. Seed theo tập và đoạn, nên **không lặp một vòng cả tập**.
- Cảm xúc từng đoạn (`am_tap2`): ưu tiên `am.nhac` của shot. Nếu không có: cảnh đánh → `chien`; có Tư Đồ Nam (`tdn`) nói → `tu-do-nam`; đa số câu buồn/ nghẹn → `buon`; Vương Lâm độc thoại nội tâm → `vuong-lam`; còn lại → theo bối cảnh (`tu_dong.NHAC_BC`).
- Đoạn vào sớm 0,3 s, đuôi 1,2 s chồng sang đoạn sau. Mỗi cú va: trống lớn + chũm choẹ đúng giây đó. `im` = tắt hẳn (khoảng lặng có chủ đích). `am.lang` = gần tắt trước đòn quyết định.
- Máy không có FluidSynth/ SoundFont thì lùi về nhạc tổng hợp cũ (`NHAC_CU=1` để ép dùng nhạc cũ).

**Nền sống động:** thêm lớp `la` (lá xào theo gió: rừng, vườn, đường làng) và `nguoi` (người qua lại xa: làng, Vương gia, khu Hằng Nhạc). Cùng với gió, chim ngày, côn trùng đêm, nước, lửa, hang, đám đông.

## RÕ TỪNG CHỮ (03/01/2027 — bài học tập 52 "méo, không rõ, nhiều tạp âm") — ƯU TIÊN TUYỆT ĐỐI
- Giọng: cắt dưới 80 Hz; nén ≤ 3:1 (đo 30 ms, attack ≥ 10 ms); giãn/ cổng ≤ 6 dB, chậm. KHÔNG bão hoà (tanh) giọng hay cả bản trộn. KHÔNG dời formant lúc trộn (chỉ ở khâu tạo giọng, khi thật cần).
- Mức (am_tap2 tự ép, ghi `khung-tap-NN/am-kiem.json`): lúc có lời, nền ≥ 18 dB, nhạc ≥ 10 dB (nhường 12 dB), tiếng động ≥ 12 dB, vang ≥ 20 dB dưới thoại. Nền lọc 100 Hz–9 kHz.
- Master: tổng đỉnh −6 dBFS trước limiter → loudnorm 2 lượt −14 LUFS → limiter trần −1,5 dB. AAC ≥ 192 kb/s stereo.
- **Kiểm trước khi upload**: `python3 thu-3d/am/kiem_am.py xuat/tap-NN-nhap.mp4` — `mac_tu_chay.sh` tự gọi, TRƯỢT thì không upload.

## TIẾNG THU THẬT CC0 (03/01/2027 — backlog N7 "tiếng động tổng hợp nghe điện tử")
- Thư viện: `thu-3d/am/kho/<tên>/` (KHÔNG commit, .gitignore). Tải bằng `python3 thu-3d/am/tai_am.py` theo `am/kho_nguon.json`: chỉ nhận nguồn **CC0** đã kiểm từng trang; giấy phép ghi ở GIAY-PHEP.md, danh sách tệp ở `kho/NGUON.txt`.
- Bộ trộn (`am/kho.py`): có `kho/<tên>/` thì dùng tiếng thật, mỗi lần một biến thể khác nhau (không lặp tệp liền nhau). Không có thì dùng tiếng tự tổng hợp như cũ. Tên thư mục:
  - `buoc-dat/da/go/co/la/tuyet/cat/nuoc`: bước chân theo nền
  - tên trong `tieng.tieu_vat`: `vai`, `nga`, `kiem-ra-vo`, `keng-va`, `chem`, `va-dap`, `no-lon`, `da-lan`, `cua`, `chen`, `giay`, `rot-nuoc`…
  - `nen-<loại>`: nền liên tục — `gio`, `chim`, `trung`, `suoi`, `lua`, `mua`, `dong`, `nguoi`…
- Mức và tiết chế không đổi: tiếng thật vẫn qua `chuan()` + gain staging (phụ ≥ 12 dB, nền ≥ 18 dB dưới thoại) + giới hạn tiếng ngân.
- (03/01) Lớp nền tổng hợp từ nhiễu dải rộng (`la`, `nguoi`, `dong`) nghe như tạp âm, nên CHỈ dùng khi có bản thu thật (`kho/nen-la|nguoi|dong`). Gió có bản thu thật (`nen-gio`, Park ambiences). Nền của cảnh sau vào sớm 0,5 s trước cú cắt (J-cut). `tai_am.py` chỉ tải gói mới (đánh dấu `kho/.<id>`); `mac_tu_chay.sh` tự chạy khi `kho_nguon.json` mới hơn `kho/NGUON.txt`.
- (03/01 chiều) Đổi âm sắc (formant) BẬT LẠI cho giọng edge lúc trộn, nhưng bằng **đường bao cepstrum** (lifter 1,2 ms, hệ số sửa kẹp 0,25–4, k kẹp ±6 %), thay LPC. Đo khứ hồi trên giọng tập 52: LPC 10–23 dB (gây rè/ méo), cepstrum 28–35 dB. Tắt bằng `AM_FORMANT=0`. Giọng VieNeu không cần (đã là người đọc khác nhau).
- (03/01) **Nhạc theo chữ của đoạn**: shot không ghi `am.nhac` thì `tu_dong.cam_chu` đọc cả dẫn truyện lẫn thoại (khóc/ tang/ cô độc → `buon`; sát khí/ máu/ truy sát → `cang`; tu luyện/ linh khí/ đột phá hoặc có người `toa-thien` → `tu-luyen`; hùng vĩ/ ngự kiếm → `hung-trang`; bí ẩn/ mộng/ phế tích → `huyen`; ấm áp/ bữa cơm → `em`). Nhạc người viết shot tự đặt chỉ bị đổi khi chữ rõ (≥ 2 từ khớp). Đoạn cảm xúc < 8 s nhập vào đoạn trước, để nhạc không nhảy theo từng shot.
- (03/01) Thêm tiếng cho sự kiện trước đây câm: cưỡi ngựa có di chuyển → vó ngựa; leo/ bò → vải; `rong-tim` → `gam-rong` (trừ khi shot đã ghi tay); `sen-kiem` → phi kiếm; `thuy-mac` → nước; `tay-bang` → nứt băng nhỏ; `hut` → hút khí; `vat-bay` → vút nhẹ; gà (`thu` ga) → gáy (≤ 1 lần/ 20 s); hiệu ứng `mua` → nền mưa. Vẫn IM có chủ đích: khói, sương, đèn lồng, hạt/ quả cầu linh khí, vật tĩnh, cờ phướn, lá bay.
- (03/01) **Gọn tiếng lặp trong một shot** (`tu_dong.gon`): hiệu ứng đặt nhiều bản (vd 8 `vet-sang`, 4 `vet-nut`, 5 `man-sang`) chỉ ra ≤ 2 tiếng/ loại/ shot, cách ≥ 0,4 s. Nhiều người cưỡi ngựa → 1 vòng vó dài nhất. Bước chân/ vải ≤ 3 người. Cú va thật (`va-dap`, `keng-va`, `no-lon` từ va_shot) giữ nguyên. Đã thử trên 4 đoạn thật (T33 cưỡi ngựa, T30 rồng, T45 băng, T55 tu luyện + vệt sáng): trộn không lỗi, kiểm ĐẠT; T55 từ 58 tiếng vút → 15.
