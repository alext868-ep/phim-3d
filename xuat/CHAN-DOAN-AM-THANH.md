# Chẩn đoán âm thanh — phim-am-thanh, 02/01/2027

**Kết luận:** âm thanh đang ở mức "có cho đủ". Giọng là một giọng máy nam đổi cao độ cho gần như mọi vai. Hai phần ba số shot không có tiếng động hay nền nào, nên giữa các câu thoại là khoảng chết. Nhạc tự sinh ngẫu nhiên, không có chủ đề, chỉ 10 kiểu. Các tập cũ còn mono và nhỏ hơn chuẩn 4 dB. Cần sửa ở **tầng chung** (engine âm thanh), không vá từng tập.

## 1. Số đo (ffmpeg ebur128 + astats, chạy ưu tiên Idle)

| Tập (Releases) | Độ to tích hợp | LRA | Đỉnh | Stereo (RMS kênh L−R) | Lặng > 1 s (−45 dB) |
|---|---|---|---|---|---|
| tap-01-nhap | **−18,2 LUFS** | 6,4 LU | −3,5 dBFS | **mono** (L−R = −∞) | 1 |
| tap-20 (bản nét) | **−18,8 LUFS** | 7,9 LU | −3,4 dBFS | **mono** | 9 |
| tap-28-nhap | −14,2 LUFS | 9,6 LU | −2,1 dBFS | stereo hẹp (−26,7 dB) | 13 |
| tap-30-nhap | −14,0 LUFS | 10,5 LU | −2,5 dBFS | gần mono (−45,9 dB) | **27** |

- Tập trộn trước lượt B1 (01–27) nhỏ hơn chuẩn YouTube khoảng 4–5 dB và là mono. Từ tập 28 đã đạt −14 LUFS, nhưng stereo chỉ là nhạc/ nền trễ Haas. Thoại và tiếng động vẫn nằm chết ở giữa.
- Tập 30 có 27 đoạn lặng trên 1 giây. Đó là khoảng chết: không có nền môi trường, không có tiếng phòng (room tone).

## 2. Thống kê kho shot (2 680 shot, 1 779 câu thoại, tập 01–57)

**Giọng**
- `giong.py` có 48 vai, nhưng chỉ dùng **2 giọng gốc**: NamMinh cho khoảng 44 vai nam, HoaiMy cho nữ. Các vai chỉ khác nhau ở cao độ ±Hz và tốc độ. Vì dời cao độ kéo cả formant theo, mọi vai nam nghe như **cùng một người** nói cao hay thấp hơn. Vai già thì giống băng chạy chậm, không phải người già.
- Cả 1 779 câu không có trường cảm xúc nào. Chỉ có 327 câu `nghi` (nội tâm, thêm tiếng vọng) và 14 câu `vong`. Câu giận, câu buồn, câu hét đọc cùng một nhịp đều đều. Mọi vai cũng đã bị tăng tốc thêm khoảng 20% "cho nhịp anime", nên câu buồn cũng đọc vội.
- Lỗi khoá trùng: trong bảng `VAI`, `th` khai báo hai lần, một là Trương Hổ (tập 07/13), một là Tống Hành (tập 34). Python giữ khai báo sau, nên **Trương Hổ đang nói bằng giọng Tống Hành**.
- Dẫn truyện (422 câu, vai nói nhiều nhất) dùng chung giọng gốc với Vương Lâm (397 câu). Người xem khó phân biệt lời kể với lời nhân vật.

**Tiếng động**
- **1 801 / 2 680 shot (67%) không có khối `am`**. 2 018 shot (75%) không có tiếng động nào.
- Không có bước chân: 480 hành động `di` mà không có tiếng. Không có tiếng vải áo khi cử động. Không có tiếng đồ vật như bát, chén, giấy, cửa.
- Tiếng động chỉ có khi người viết shot ghi tay, và chỉ có 29 loại, lại là tiếng tổng hợp thô (`no`, `cop`, `trong`, `vut`…). 1 838 hiệu ứng hình (`hu`), gồm phi kiếm, kiếm quang, pháp trận, quả cầu linh khí, đều **không tự có tiếng**.
- Nền môi trường chỉ ở 239 shot (gió 93, dế 46, đám đông 41…). 40 bối cảnh không có nền mặc định. Hang, đại điện, chợ đều nghe như phòng thu trống.

**Nhạc**
- 10 kiểu (`em`, `lang`, `buon`, `cang`…). Giai điệu là bước ngẫu nhiên trong ngũ cung, cùng một tiếng sáo/ đàn tranh tổng hợp. Không có chủ đề (leitmotif) cho Vương Lâm hay cho gia đình, tu luyện, chiến đấu. Không có nhị, tiêu, cổ cầm, tỳ bà hay trống trận đúng nghĩa.
- 2 435 shot kế thừa nhạc từ shot trước. **Cảnh đánh không tự đổi sang nhạc chiến đấu**: chỉ 33 shot `cang` và 12 shot `dang`.
- Vào/ ra nhạc là fade 0,4 s cứng, không có khoảng lặng có chủ đích.

**Trộn**
- Nhạc hạ 45% theo biên độ thoại (ducking thô, không có attack/release). Tiếng động và thoại nằm giữa, không pan theo vị trí nhân vật.
- Không có vang theo không gian. Thoại trong hang giống thoại ngoài đồng. Không EQ, không nén: câu to nhỏ thất thường theo edge-tts.
- Tốt: đã có loudnorm 2 lượt và limiter từ tập 28.

## 3. Điểm mặt 12 (giọng, tiếng động, nhạc, độ lớn) hiện tại: **2/5**
Giọng nghe rõ chữ, không méo (đạt mức tối thiểu). Thiếu phân vai, thiếu cảm xúc, thiếu tiếng động, thiếu nền, nhạc không kể chuyện.

## 4. Đã làm ở tầng chung (v2): xem `.claude/skills/phim-3d/am-thanh.md`
| Vấn đề | Cách sửa (chung cho mọi tập) |
|---|---|
| Một giọng cho mọi vai | `am/giong_vai.py` + `kich-ban/GIONG-VAI.md`: mỗi vai chính có âm sắc riêng (dời **formant** bằng LPC, giữ cao độ), nhịp và màu EQ riêng. Dẫn truyện trầm ấm, khô, đứng giữa. Dài hạn: VieNeu-TTS v3 (Apache-2.0) trên Mac, xem VIEC-MAC "Giọng mới" |
| Đọc đều đều | `am/cam_xuc.py`: 14 cảm xúc (giận, hét, buồn, nghẹn, thì thầm, sợ, thở dốc, lạnh, uy…), tự đoán từ chữ hoặc ghi `cam` trong câu. Mỗi cảm xúc có tốc độ, cao độ, âm lượng và ngắt nghỉ riêng. Hậu kỳ: thì thầm thật (LPC, kích bằng tiếng hơi), hét (bão hoà nhẹ), thở trước câu |
| 67% shot câm | `am/tu_dong.py`: mọi hành động và hiệu ứng tự có tiếng. Bước chân theo nền (đất, đá, gỗ, cỏ, tuyết, cát, lá). Vải khi đổi tư thế. Ngồi, quỳ, ngã, ngự kiếm. Phi kiếm rít có doppler, kiếm quang vút và ngân, va chạm nổ, pháp trận ù, linh khí ngân, bùa cháy |
| Khoảng chết | Nền môi trường theo 45 bối cảnh + giờ (chim ban ngày, côn trùng đêm, gió núi, hang nhỏ giọt, đại điện ù, chợ). Nền chạy liên tục, nối mượt qua cắt cảnh |
| Nhạc ngẫu nhiên | `am/nhac.py`: 10 nhạc cụ cổ phong, 5 chủ đề, 13 cảm xúc. Cảnh đánh tự chuyển sang `chien`. Chuyển nhạc chồng 1,5 s, có khoảng lặng giữa các lần chủ đề |
| Trộn phẳng | Pan thoại và tiếng động theo vị trí nhân vật trên khung. Vang theo không gian (hang 3,2 s, đại điện 2,6 s, núi, rừng, trong nhà, ngoài trời khô). Nội tâm nghe "trong đầu". Nhạc nhường thoại −9 dB, nền −4 dB. Chuẩn −14 LUFS / −1,5 dBTP, 48 kHz stereo |
