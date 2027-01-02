# Chẩn đoán nhịp dựng & chuyển cảnh (phim-dung-phim, 03/01/2027) — mặt 10

Đo bằng `node thu-3d/dungphim.mjs tap-NN --truoc` (đọc shot + giong.json, mô phỏng đúng đường ống máy của shot.html: phuMay → chenMayDanh → phuThoai; **không render**). Cú cắt = mốc `may` thấy được (mốc lướt nối tiếp không tính). CV = độ lệch chuẩn / trung bình độ dài cú (càng cao càng có biên độ nhịp).

## Trước (dựng hiện tại)
| Tập | Cú | TB s/cú | CV | Cú 3–5 s | > 8 s | "3 cú liền cùng độ dài" | Cắt nhảy | Lỗi nhịp |
|---|---|---|---|---|---|---|---|---|
| 23 | 78 | 4.3 | 0.37 | 69% | 2 | 10 | 0 | 25 |
| 27 | 84 | 3.6 | 0.38 | 63% | 1 | 7 | 4 | 27 |
| 41 | 102 | 4.4 | 0.23 | 63% | 0 | 10 | 5 | 32 |
| 42 | 115 | 4.1 | 0.30 | 74% | 2 | 23 | 4 | 44 |
| 43 | 93 | 4.3 | 0.24 | 63% | 0 | 21 | 3 | 48 |
| 44 | 152 | 3.0 | 0.32 | 51% | 0 | 37 | 3 | 50 |
| 45 | 121 | 2.6 | 0.37 | 32% | 0 | 20 | 9 | 38 |
| 46 | 178 | 3.3 | 0.40 | 40% | 0 | 31 | 2 | 57 |
| 47 | 155 | 3.0 | 0.33 | 45% | 0 | 26 | 1 | 30 |
| 48 | 195 | 3.3 | 0.28 | 63% | 0 | 41 | 4 | 49 |
| 49 | 155 | 3.2 | 0.31 | 56% | 0 | 20 | 1 | 28 |
| 50 | 185 | 3.0 | 0.36 | 41% | 1 | 47 | 8 | 64 |

## Kết luận
1. **Lỗi không còn là "shot dài"** (review v02: T23 13,5 s/cú). Tập 44–50 đã 3,0–3,3 s/cú, gần như không cú nào > 8 s. Lỗi bây giờ là **ĐỀU**: 40–74% số cú nằm trong 3–5 s, CV chỉ 0,23–0,40, mỗi tập có 20–47 chỗ "3 cú liền dài bằng nhau". Tập 48: 3,34/3,29/3,30/3,40/3,00/3,56 s… suốt hai phút. Vì thế chủ dự án thấy "nhịp độ đều, chán".
2. **Nguyên nhân gốc**: bộ sinh shot (`_mac.py`/ `_viet.py` các tập) chia đều mỗi câu thoại một cú, một cú dài ≈ một câu (3–4 s). 70% shot T44–50 ghi `"phu_thoai": false`. Không có tầng nào đổi nhịp theo cảm xúc hay vị trí trong tập.
3. **Đường cong cả tập phẳng**: s/cú theo phút ở T48 là 2,7 → 3,3 → 3,0 → 2,9 → 3,8 → 3,2 → 3,8 → 4,0 → 3,5 → 3,3 → 4,6. Không có đoạn dồn/ lắng rõ; cao trào không nhanh hơn đoạn kể.
4. **Cắt nhảy**: 1–9 chỗ/ tập có 2 cú liền cùng cỡ, cùng người, thường ở biên hai shot (cận VL cuối shot trước → cận VL đầu shot sau).
5. **Thiếu thiết lập không gian**: cảnh mới mở bằng cận/ đặc tả (T46 trong tượng 312 s, T48/T50 hang Thi Âm). Tập 44: **7 chỗ đổi giờ mà cắt thẳng**.
6. **Chuyển cảnh**: 5–14 shot/tập có mờ vào/ ra. Phần còn lại cắt thẳng hết, kể cả lúc đổi nơi, đổi giờ hay vào hồi tưởng. Chưa có cắt đen sau cú sốc, chưa có lia nhanh khi bay.
7. **Mở/ kết**: mở bằng "Tập trước" sepia. Tiêu đề tập chỉ hiện ở thẻ ghi công cuối. "Tập sau: …" là chữ `giua` trong shot cuối, đè mặt và phụ đề (B13). 15 s đầu của T44, T50 không có móc câu.
8. **J/L-cut**: cú luôn cắt đúng lúc câu bắt đầu (phuMay cắt ở `at − 0,12`). Chưa cú nào để tiếng đi trước hình hay kéo tiếng sang người nghe.

## Sau (công thức mới, cùng shot, chỉ thêm tầng dựng `engine/dungphim.js`)
| Tập | Cú | TB | CV | 3–5 s | Đều | Nhảy | Lỗi nhịp |
|---|---|---|---|---|---|---|---|
| 42 | 150 | 3.1 | 0.41 | 49% | 4 | 2 | 19 |
| 43 | 118 | 3.4 | 0.37 | 42% | 2 | 0 | 12 |
| 46 | 223 | 2.6 | 0.41 | 24% | 12 | 0 | 15 |
| 48 | 217 | 3.0 | 0.37 | 45% | 6 | 0 | 10 |
| 49 | 171 | 2.9 | 0.37 | 40% | 3 | 0 | 9 |
| 50 | 184 | 3.0 | 0.42 | 34% | 21 | 2 | 28 |

Lỗi nhịp giảm 55–80%. Cú đều giảm mạnh, cắt nhảy gần hết. T50 có đường cong 2,9 → 4,3 (lắng) → 2,5 (cao trào) → 7,5 (kết). Còn lại: CV mới ~0,4, chưa tới 0,5+ như phim thật. Lý do là tầng dựng không được đổi độ dài shot (độ dài theo giọng đọc). Muốn nữa thì bộ sinh shot của phim-3d phải viết theo `dung-phim.md` ngay từ đầu.
Luật + công thức: `.claude/skills/phim-3d/dung-phim.md`. Đoạn mẫu: `thu-3d/shot/mau-dung` (T46 s29–s35, 59 s).

## Lượt 2 (03/01/2027, sau khi Mac soát `mau-dung-nhap`)
Mac soát bản nháp, các phần sau ĐÚNG: móc câu → thẻ tiêu đề, mờ chéo s29→s30, phản ứng của VL, cú qua vai Ngô Vũ, thẻ "Tập sau" và ghi công.
**Lỗi**: khoảng 9,6 s có một cú trống, chỉ thấy vách. Đó là cú cận tự chèn nhắm vào "tuong", tức pho tượng khổng lồ (`co: 24`).
Sửa ở tầng chung:
- Chỉ chèn cú vào người cỡ thường.
- Engine tự bỏ cú chèn nào bị trống hoặc bị vật chắn.
- Cảnh dài được chia thành đoạn. Ví dụ T51 có cảnh hang dài 7 phút, nay trong cảnh đó có chỗ dồn, chỗ lắng.
- Bảng kiểm tính cả chuyển cảnh và thẻ do kế hoạch dựng tạo ra.
- Toàn cảnh không có người được giữ lâu hơn, tới 10–15 s.

| Tập | Trước | Sau lượt 2 |
|---|---|---|
| 51 (review v20: 7,3 s/shot đo trên video, mặt 10 = 2) | 163 cú · TB 3,9 · CV 0,32 · 3–5 s 66% · đều 40 · lỗi 69 | 208 cú · TB 3,0 · CV 0,40 · đều 19 · lỗi 25 |
| 52 (đang dựng) | 140 cú · TB 4,2 · CV 0,35 · đều 12 · lỗi 42 | 172 cú · TB 3,4 · CV 0,44 · **đều 0** · lỗi 4 |
| 48 | đều 41 · lỗi 49 | đều 8 · lỗi 12 |
| 50 | đều 47 · lỗi 64 | đều 18 · lỗi 23 |

## Lượt 3 (03/01/2027, theo `KINH-NGHIEM-MAU-DANH-DUNG.md`)
phim-review chấm mẫu dựng v2. **Giữ**: móc câu rồi thẻ tiêu đề, lời nối qua cú cắt (J/L-cut), phản ứng người nghe chèn giữa câu. **Sửa K10**: thẻ tiêu đề chữ xám mờ trên nền gần đen. Đã làm lại: nền là khung phim nhoè tối, chữ đậm có viền.
Sửa thêm một lỗi tự phát hiện trong `ghep_dung.mjs`: đoạn móc câu trước đây tách ra từ thân tập bằng `split`. Cách đó bắt ffmpeg giữ trong RAM mọi khung từ đầu tập tới chỗ móc câu, tập 10 phút 1080p cần hàng chục GB. Mẫu 59 s không lộ lỗi này. Nay móc câu và nền thẻ đều lấy bằng đầu vào riêng (tua tới đúng chỗ).

## Lượt 4 (03/01/2027, theo `KINH-NGHIEM-TAP-52.md`: T52 mặt 10 = 3, 4,9 s/shot)
Tệp T52 review chấm được render lúc 13:07Z, **trước** khi dựng v2 mặc định. Mac đang giữ T52 để dựng lại.
- **Vì sao video đếm ít cú hơn?** Đã kiểm `datMay`: engine cắt thật ở mọi mốc, không có cú "vô hình". Máy dò cảnh bỏ sót cú trong cảnh tối (T51 53%, T52 86%). Vì vậy `dung_tap` nay ghi `kiem/dung-tap-NN.txt` với số cú thật.
- **Bảng kiểm xét theo loại cảnh đã nới theo nhịp đoạn** (giống engine), hết báo vượt chuẩn giả ở đoạn lắng.
- **Cắt nhảy tính theo góc máy:** cùng cỡ, cùng người mà đổi góc ≥ 30° thì không còn là cắt nhảy. Sửa được cả cú người viết. Bước gộp không được tạo ra cắt nhảy mới (T52 s40 do chính bước gộp gây ra).
- **Cú thiết lập cho shot mở cảnh ngắn** (≥ 2 s).
- **Toàn cảnh không người không báo vượt chuẩn.**
- **Kết quả:** T52 lỗi nhịp 41 → **0** (CV 0,44, không còn cú đều, không cắt nhảy); T48 47 → 9; T51 64 → 23.

## Lượt 5 (03/01/2027) — kiểm nhật ký Mac T52/ mau-dung + tập mới T53
- `kiem/mau-dung.txt`: không còn dòng "dựng", tức lỗi cú trống s29 đã hết. `kiem/tap-52.txt`: lớp tự soát bỏ 4 cú bị chắn, trong đó có 2 cú toàn cảnh mở cảnh (s01, s03). Nay engine thử góc/ khoảng cách khác trước khi bỏ.
- Mac đã viết lại `ghep_dung.mjs` thành ghép theo đoạn nhỏ (1370eb1): bản chuỗi xfade cả tập làm ffmpeg 5.1 mất hình cuối tập và ăn > 11 GB RAM. Giữ nguyên bản của Mac.
- **T53** (75 shot, 13'07", sẵn để Mac render): 64 chỗ "3 cú liền dài bằng nhau", phần lớn do `phuThoai` cắt đều 3,5 s ở độc thoại/ dẫn truyện dài. Thêm 6 cú 13–25 s là cảnh dẫn truyện không người. Thêm bước nhịp lại chuỗi tự chèn và tách cảnh không người. **Lỗi nhịp T53: 80 → 8** (244 cú, TB 3,2 s, không còn cú > 8 s có thoại ngoài 1 cận 8,1 s).

## Lượt 6 (03/01/2027) — Mac render T52 dựng v2 (21:00)
- `kiem/dung-tap-52.txt`: 171 cú, TB 3,5 s, **0 lỗi nhịp**. Mac sửa tiếp phần ghép: chuỗi xfade làm sai hình từ phút 2. Nay ghép từng đoạn, tự đếm khung, SSIM ≥ 0,993.
- **Mac báo 3 lỗi dựng, đã sửa ở tầng chung:**
  1. Hai thẻ tiêu đề: thẻ v2 + shot tiêu đề cũ s02. Nay thẻ v2 thế vào đúng chỗ shot cũ.
  2. Chớp trắng thừa sau thẻ cũ: chuyển s02 (đen) → s03 (sepia) bị nhận là "vào hồi tưởng". Nay không đặt chuyển cảnh kề shot tiêu đề.
  3. Nền thẻ đầu đen kịt: nền lấy khung đầu tập, mà đó là lúc mờ vào. Nay lấy giữa shot sáng có người.
- **T53**: lỗi 79 → 7. **T54** (tập mới, 83 shot): 36 → 5, CV 0,41, không cắt nhảy, không cú > 8 s.

## Lượt 7 (03/01/2027) — review bổ sung T52 dựng v2 + nhật ký T53/T54
- **phim-review (KINH-NGHIEM-TAP-52, bổ sung 21:15):**
  - **Đạt:** nhịp dày hơn (video đo 4,35 s/shot, trước 4,9 s), có cú thiết lập đầu cảnh, có chèn phản ứng.
  - **Chưa:** mở tập bằng khung gần đen 0:00–0:05 (K6). Đó là móc câu tôi chọn: s62 phế tích, `brightness(0.7)` + preset `may-xam` + 10 lớp khói/ bụi. Nay chọn móc câu sáng và có người; T52 đổi sang s23.
- **Nhật ký kiểm Mac:**
  - T53: 1 cú tự chèn phải đổi góc, không cú nào bị bỏ.
  - T54: 16/20 cú chèn bị bỏ, gần hết ở `hang-da` (cận 85 mm đứng xa, đâm vách). Nay không gian hẹp dùng máy gần, ống ngắn; lớp soát thêm hai phương án "lại gần".
- Lỗi nhịp theo tệp shot: T52 1, T53 7, T54 5.

## Lượt 8 (03/01/2027)
- Chủ dự án xem T52 nháp: tiếng méo, nhiều tạp âm, **xoá phông quá đà**. Âm là việc của phim-am-thanh; xoá phông chung là việc của phim-my-thuat. Phần của dựng: các cú tự chèn trước đây dùng cận 85 mm, đặc tả 135 mm với độ nhoè mặc định cao, nên làm số cú mờ nền tăng lên. Nay giới hạn ống kính (70/100 mm) và hạ độ nhoè còn khoảng một nửa.
- **T55** (tập mới, 89 shot): lỗi nhịp 22 → 5, CV 0,34 → 0,42, không cắt nhảy. Thẻ tiêu đề thế chỗ s02, móc câu lấy s51.
- Chưa có review mới chấm mặt 10.

## Lượt 9 (03/01/2027)
- phim-my-thuat đã hạ xoá phông toàn phim (0f26d40). Độ nhoè tôi ghi cứng cho cú chèn ở lượt 8 (cận 0,45…) lại **cao hơn** mặc định mới. Đã bỏ, nay theo mặc định kiểu máy; chỉ giữ trần ống kính 70/100 mm.
- Mac phát hiện T54 s40 hết máy: cú toàn cảnh tự chèn đã thay cú đầu của người viết, rồi bị lớp soát bỏ. Mac vá tạm bằng cách dùng máy gốc của cả shot. Sửa gốc: cú thay mang `_thay`, bị bỏ thì trả lại đúng cú đó; các cú chèn khác vẫn giữ.
- Lỗi nhịp theo tệp shot: T54 5, T55 5. Chưa có review mới chấm mặt 10.

## Lượt 10 (03/01/2027) — review T53 (KINH-NGHIEM-TAP-53)
- **Mặt 10 = 3** (4,5 s/shot trên video). TB 15 mặt 2,87; tụt vì **đoạn minh hoạ lời dẫn**, không phải vì engine. K6 tiêu đề đạt.
- **K13 (phim-3d + phim-dung-phim):**
  - Bảng kiểm mới `dan-dai` bắt đúng hai đoạn review chê ở T53: s03–s16 dài 223 s, 65% mộng cảnh đêm, 76% tối; s51–s67 dài 296 s, 59% tối.
  - T54 có một đoạn 76 s (73% cùng một cảnh).
  - Dựng tự thêm mờ chéo giữa các shot minh hoạ: T53 2 chỗ, T55 3 chỗ; nhiều shot T53 đã có mờ sẵn.
  - Phần hình (thay khoảng không đen bằng tranh cuộn/ cảnh sáng/ cận VL) là việc viết shot của phim-3d.

## Lượt 11 (03/01/2027) — review T54 (KINH-NGHIEM-TAP-54)
- **Mặt 10 = 3** (5,0 s/shot trên video). TB 15 mặt 3,13, tăng so với T53.
- **K6 tái phát** (0:00 gần đen). Nay phần ghép đo độ sáng thật của móc câu và thử ứng viên kế. Đã thử trên đoạn giả: ứng viên đen YAVG 20 bị bỏ, lấy ứng viên sáng.
- **K14** (3:00–5:10 toàn cận VL ngồi thiền). Thêm bước phá chuỗi cận: T54 s40 và s44 nay có cú toàn thân chen vào. Thêm bảng kiểm `can-lien`.
- Theo tệp shot: T53 9 · T54 6 · T55 7.

## Lượt 12 (03/01/2027) — review T55 (KINH-NGHIEM-TAP-55)
- **Mặt 10 = 3** (3,6 s/shot, "nhanh, đổi cỡ đều"). **K6 đạt**: độ sáng trung bình 5 s đầu 118/255.
- **K16** (phim-dung-phim + Mac): review không thấy khung ghi công cuối, mà dòng đầu vẫn ghi cứng "Microsoft Edge TTS" dù T53–55 đọc bằng VieNeu/ Piper.
  - Nay chỉ ghi Edge khi có câu thật sự dùng Edge.
  - Thẻ ghi công ở dựng v2 dài 4–6 s theo số dòng.

## Lượt 13 (03/01/2027) — review T55 lượt 2
- K15, K18 đạt; K6 giữ đạt. **K16 vẫn mở**: 4 s cuối là thẻ "Tập sau: Tế kiếm", không thấy khung ghi công.
- Thẻ ghi công trước đây là `credit.mp4` dựng ngoài luồng ghép, khác phông/ định dạng, và Docker thiếu phông thường. Nay dựng ngay trong luồng ghép: chữ tự co, dài 4–6 s, kiểm số khung. Đã thử trên đoạn giả: 7 dòng hiện đủ, 473/473 khung.

## Lượt 14 (03/01/2027) — J/L-cut qua biên shot
- Chưa có review mới. Mốc 4 của mặt 10 đòi J/L-cut. Trước đây chỉ có J/L bên trong shot, vì âm trộn cố định theo shot.
- Nay `ghep_dung` mượn khung đứng yên ở biên (khung cuối shot trước hoặc khung đầu shot sau), tổng khung giữ nguyên nên tiếng vẫn khớp.
  - Số chỗ J-cut theo kế hoạch: T52 11, T53 2, T54 3, T55 5. L-cut hầu như không có, vì shot nào cũng mở bằng câu ở 0,3 s.
  - Đã thử trên đoạn giả: 551/551 khung, hình cũ đứng thêm 0,42 s trong lúc tiếng mới đã vào.

## Lỗi nặng XOAY VÒNG (02–03/01/2027)
- Chủ dự án thấy ở `mau-dung`: nhân vật và cảnh quay tít.
- **Gốc (không phải do dựng):**
  1. Người nghe xoay về người nói, mà người nói lại ngồi trên vai người nghe → vòng phản hồi 6 vòng/s (Mac a4069a4).
  2. `tron()`/ `tu_huong` nội suy hướng không theo đường ngắn nhất (phim-dien-xuat 65f237e).
- **Phần dựng:** soát tĩnh mọi cú máy T45–T55 + mau-dung, không có cú nào xoay > 90°/s; cảnh xoay là do máy bám nhân vật đang quay.
- **Lưới an toàn thêm vào `shot.html`:** giới hạn quay thân 240°/s; tự kiểm nhân vật > 360°/2 s và máy > 180°/1 s; `dung_tap` chặn đưa lên khi có lỗi. Bằng chứng: `xuat/anh-thu/xoay-vong-mau-dung-s30.jpg`.

## Lượt 15 (03/01/2027)
- Chưa có review mới. Lưới chống xoay đã được Mac chuyển lên trước khi tạo dáng (d0b9065, hết rung qua lại); phim-dien-xuat thêm kiểm máy xoay (64d7783). Không trùng, không lệch với phần dựng.
- Thêm **nhịp thở sau câu nặng** (dien-anh.md §7). Bảng kiểm không còn báo nhầm `chuyen` ở biên kề shot tiêu đề.
- Lỗi nhịp theo tệp shot: T52 2 → 1 · T53 9 · T54 6 → 4 · T55 7.

## Lượt 16 (03/01/2027)
- Báo cáo `kiem/dung-tap-NN.txt` nay có dòng **"Mốc mặt 10 (theo số đo tệp shot)"**: đối chiếu từng tiêu chí ở §6 (đều, cắt nhảy, CV, đường cong, thiết lập/ chuyển/ kết/ móc, cú > 8 s), kèm số chỗ J/L-cut. Phần phải xem video vẫn để phim-review.
- Sửa 2 lỗi tầng chung mà dòng này lộ ra:
  1. Shot thiền/ luyện công một người có hạt linh/ va chạm tự sinh bị nhận nhầm là trận đấu, nên công thức dựng bỏ qua (T55 s83 mất cú thiết lập). Nay trận cần ≥ 2 người.
  2. Các bước gộp/ nhịp lại/ nhịp thở đôi khi để lại cú > 7,5 s (T53 s71 8,1 s). Thêm lưới cuối tách đôi bằng cú phản ứng; bước nhịp thở không kéo cú trước quá 7,5 s.
- **Theo số đo tệp shot:** T52 4 · T53 4–5 (còn 2 `dan-dai` chờ phim-3d) · T54 4 · T55 4. Điểm thật chờ review trên bản dựng lại.

## Lượt 17 (03/01/2027) — đo trước T56–T58 (phim-3d vừa để sẵn)
- **Lỗi nhịp trước → sau công thức:** T56 44 → 8, T57 28 → 2, T58 48 → 4. Theo số đo tệp shot, cả ba đạt mốc 4.
- **Sửa tầng chung:**
  1. Bỏ điều kiện "đứng cao > 2,5 m" khỏi danh sách người được chèn cú. Đằng Hoá Nguyên đứng trên vách 6 m (T58 s48) bị loại nên mất cú thiết lập; lỗi gốc lượt 2 chỉ do pho tượng khổng lồ `co: 24`.
  2. Bộ chọn cú có thêm phương án dự phòng (toàn thân/ góc thấp/ đặc tả), vì cảnh một người từng hết phương án nên để lọt cắt nhảy qua biên shot (T56 s04, s41).
  3. Bảng kiểm không còn đòi cú thiết lập ở cảnh không người (phong cảnh/ mộng cảnh chính là cú thiết lập).
- **Còn cho phim-3d (K13):** T56 có 2 đoạn dẫn truyện toàn tối: s32–s37 (71 s, hang đêm) và s44–s58 (179 s, 91% mộng cảnh đêm, chỉ 2 kiểu hình).
- Sự cố ghi đè `dienxuat.js` (e40a3e9, phim-dien-xuat) làm mất bản vá xoay vòng. Đã kiểm: lưới chống xoay trong `shot.html` và chặn ở `dung_tap` vẫn còn nguyên.

## Lượt 18 (03/01/2027) — phép đo xoay vòng
- Mac commit `kiem/xoay-*` của 10 tập/ mẫu, nhiều giá trị chỉ 362–450°/2 s, ghi trước các bản sửa rung/ nội suy.
- Phép đo cũ cộng trị tuyệt đối góc từng khung, nên rung qua lại cũng bị tính là quay. Nay đo biên độ hướng đã trải góc (có dấu) trong cửa sổ 2 s/ 1 s.
- Chưa có review mới chấm mặt 10.

Lưu ý khi chấm: phim-review đếm T51 được 87 cắt trong 10'33" bằng máy dò cảnh trên video, còn số mốc máy trong shot là 163. Chênh nhau có thể vì máy dò không bắt được các cú OTS/ cận cùng tông màu. Vì vậy chấm mặt 10 phải xem cả video lẫn số đo của `dungphim.mjs`.
