# Dựng phim — công thức nhịp & chuyển cảnh (phim-dung-phim, 03/01/2027)

Phân vai: **phim-canh-danh** lo nhịp TRẬN ĐẤU (`trandau.js`, `canh-danh.md`). **phim-dung-phim** lo nhịp mọi cảnh còn lại và nhịp TOÀN TẬP. Chẩn đoán: `xuat/CHAN-DOAN-DUNG.md`.
Lỗi chính của phim hiện nay không phải shot dài mà là **ĐỀU**: cú nào cũng 3–4 s, câu nào cũng một cú.

## 1. Độ dài cú theo loại cảnh
| Loại (engine tự nhận) | Khoảng | Mục tiêu | Nhận bằng |
|---|---|---|---|
| thoại thường | 2–5 s | 3,4 | có thoại |
| thoại căng | 1,5–3,5 | 2,3 | `!` ≥ 2, từ căng (giết, chết, cút, dừng tay…), nhạc `cang/chien`, có rung |
| thoại lắng | 3–6,5 | 4,6 | từ lắng (cha, mẹ, nhớ, năm xưa…), `…`, nhạc `buon/lang/em` |
| toàn cảnh thiết lập | 3–6 | 4,2 | cú đầu cảnh mới |
| cảm xúc lắng (không thoại) | 4–8 | 5,5 | `cham`, đêm tĩnh |
| căng thẳng (không thoại) | 1–2,5 | 1,8 | |
| hành động (đi, bay, ngự kiếm) | 1,5–4 | 2,6 | |
| đánh | — | — | phim-canh-danh |
Ép loại một shot: `"loai_canh": "thoai-lang"`. Cố ý giữ lâu: ghi `"ly_do": "…"` trong mốc (hoặc `"giu": true`).

## 2. Luật cắt
- **Không đều**: không 3 cú liền dài bằng nhau ±0,3 s. Thoại thường thì xen kẽ hai cách: GỘP (một cú giữ 5–6,5 s) và TÁCH (dài + ngắn 1,1–1,6 s). Cảnh căng luôn TÁCH. Cảnh lắng luôn GỘP; nếu hai người thay nhau nói thì giữ cả hai trong một cú `hai-nguoi`.
- **Không cắt nhảy**: 2 cú liền không được cùng cỡ cảnh + cùng người + lệch góc < 30°, kể cả qua biên hai shot và kể cả cú người viết (trừ cú có `giu`/ `ly_do`). Khi gộp cú giữa, không được để hai cú còn lại thành cắt nhảy.
- **Cú ngắn = phản ứng người nghe** (L-cut: cắt sang người nghe 0,4 s trước khi câu dứt, tiếng người nói kéo sang). Người nghe là người có thoại trong shot, không phải xác hay tượng.
- **J-cut**: cứ cú thứ hai vào người nói thì cắt trễ 0,45–0,6 s sau khi câu bắt đầu (nghe tiếng trước rồi mới thấy mặt).
- **J/L-cut QUA BIÊN SHOT** (lượt 14). Âm đã trộn theo từng shot nên không dời tiếng; dời hình bằng khung đứng yên, tổng khung giữ nguyên.
  - J: shot sau mở bằng câu của người khác (at ≤ 0,8 s). k = at + 0,35 s (≤ 0,75 s) khung đầu shot sau được thay bằng khung cuối shot trước đứng yên → nghe người mới trước khi thấy mặt.
  - L: câu cuối shot trước kéo sát biên và shot sau im ≥ 1,2 s. 8 khung cuối shot trước được thay bằng khung đầu shot sau.
  - Không áp khi: biên có chuyển cảnh, kề shot tiêu đề, máy đang chạy ở biên, va chạm sát biên, trận đấu. Xen kẽ, không phải biên nào cũng áp.
  - Kế hoạch ghi ở `dung.json` mục `jl`; `ghep_dung` thực hiện.
- **Chèn chi tiết (insert)**: đặc tả tay cầm đồ (`dac-ta bo: tayP`), đặc tả mắt ở câu `!`/`?` trong cảnh căng hoặc lắng.
- **Độc thoại dài** (> 5 s một góc): A (người nói) → phản ứng B → A góc khác → B…, không đứng một cận.
- **Chỉ chèn cú vào người cỡ thường, đứng trên đất.** Bỏ quần chúng, pho tượng hay người khổng lồ (`co` ≠ 1, có `gan`), người đặt cao trên 2,5 m. Lỗi mẫu lượt 1: cận "pho tượng" có `co: 24` thành cú trống, chỉ thấy vách. Engine còn tự soát lại: cú tự chèn nào có chủ thể ngoài khung hoặc bị vật đặc chắn thì bỏ đi và in `KIEM … dựng — bỏ cú tự chèn`.
- **Nhịp lại chuỗi cú tự chèn** (lượt 5): phủ thoại tự động (`phuThoai`) cắt đều 3,5 s, cận và trung luân phiên, như máy (T53 s14/ s54/ s72). Chuỗi ≥ 3 cú tự chèn liền nhau được đặt lại theo mẫu độ dài lệch nhau của loại cảnh: thoại 3,8/2,2/4,6/2,8/5,2/1,8; thoại căng 2,2/1,4/3,0/1,8/2,6/1,2; thoại lắng 5,4/2,6/4,4/6,2/3,2. Cứ cú thứ 3 là một cú khác cỡ: toàn thân, đặc tả, theo lưng hoặc góc thấp.
- **Cảnh không người dẫn truyện** (núi, trời, thành): cú tĩnh > 8 s được tách bằng biến thể của chính cú đó — tele vào giữa khung, rồi trôi máy chậm về điểm nhìn. Không đổi hướng máy nên không chui vào địa hình.
- **Cú do dựng tự chèn không đặt độ nhoè riêng** (lượt 9). Cận tối đa 70 mm, đặc tả tối đa 100 mm. Độ nhoè theo mặc định kiểu máy của phim-my-thuat: sau khi hạ xoá phông (0f26d40), cận 0,35, trung/ toàn 0, trần 0,45. Lượt 8 từng ghi độ nhoè riêng, nay bỏ, vì số đó còn cao hơn mặc định mới.
- **Cú toàn cảnh thay cú đầu của người viết** mang theo `_thay`. Nếu lớp soát bỏ nó thì trả lại đúng cú người viết (T54 s40 từng hết máy, shot không render được).
- **Không gian hẹp** (hang, nội thất, hốc cây, thạch phủ, phòng, kho…; lượt 7). Người viết đặt máy sát 0,4–0,8 m. Cú cận 85 mm mặc định thì lùi khoảng 2,6 m nên đâm vách (T54 hang đá: 16/20 cú chèn bị bỏ). Nay cận dùng 45 mm đứng cách 1 m, đặc tả 60 mm cách 0,6 m, toàn thân cách 2,2 m; không chèn góc cao/ toàn cảnh.
- **Cú chèn bị chắn/ trống**: engine thử góc ngược, phía trục kia, lùi/ gần lại, hoặc toàn thân 24 mm cho cú thiết lập. Hết cách mới bỏ cú đó và in KIEM.
- **Thiết lập không gian**: cảnh mới (đổi bối cảnh hoặc giờ) mở bằng toàn cảnh. Nội thất dùng toàn thân 24 mm, không lùi máy ra ngoài tường.
- **Nhịp thở sau câu nặng** (lượt 15). Câu có ! ? … hoặc từ căng/ lắng vừa dứt mà cú tự chèn cắt ngay (< 0,6 s) thì dời điểm cắt ra 0,9 s sau khi dứt câu, để giữ phản ứng. Không áp khi câu kế đến ngay (đối đáp dồn). Cú người viết giữ nguyên.
- **Nhịp thở cuối cảnh**: cú cuối cảnh giữ ≥ 3,5 s (dư âm) trước khi chuyển cảnh, trừ cảnh căng.
- Máy đứng yên là mặc định. Cú có `den` (máy chạy) được dài gấp 1,5.

## 3. Chuyển cảnh (vào shot đầu cảnh mới, không đổi tổng thời lượng)
| Khi | Kiểu | Dài |
|---|---|---|
| đổi giờ (thời gian trôi) | mờ chéo `mo-cheo` | 0,8 s |
| đổi nơi, cùng giờ | mờ chéo ngắn | 0,5 s |
| shot trước kết bằng cú sốc (va chạm/ loé/ câu thét ≤ 1,2 s cuối) rồi đổi nơi | cắt đen `den` | 0,6 s |
| vào/ ra hồi tưởng (sepia/ xám) | loé trắng `trang` | 0,5 s |
| bay/ ngự kiếm sang nơi khác | lia nhanh `lia` | 0,35 s |
| cùng cảnh | cắt thẳng | — |
Ghi tay trong shot: `"chuyen": "den"` hoặc `{"kieu": "khop", "dai": 0.6}` (khớp hình). Shot đã có `hk.fade_vao/fade_ra` thì giữ nguyên, không thêm.

## 3a. Chuỗi cận dài (K14, lượt 11 — review T54 3:00–5:10: toàn cận/ đặc tả VL ngồi thiền cùng cỡ)
- Cộng dồn thời lượng các cú cận/ đặc tả liền nhau, kể cả qua nhiều shot. Quá 14 s thì chèn vào giữa cú đang xét một **cú giãn**, luân phiên:
  - toàn thân (hang: 24 mm cách 2,2 m) hoặc góc cao ngoài trời;
  - đặc tả tay (ấn/ hạt);
  - toàn thân góc bên kia;
  - đặc tả đan điền.
- Các bước gộp phía sau không được xoá cú giãn. Bảng kiểm báo `can-lien` khi > 20 s liền toàn cận.
- phim-3d viết cảnh tu luyện một người thì nên tự xen cận tay/ hạt/ đan điền, toàn hang, đổi giờ.

## 3b. Đoạn DẪN TRUYỆN (K13, lượt 10 — review T53: khoảng không đen + bokeh 0:20–2:10, 7:30–10:30, "đoạn dẫn dài vẫn nặng vì hình giống nhau")
- Đoạn dẫn là chuỗi shot chỉ có lời dẫn (vai `dan`, không ai nói trên hình). Đoạn dài > 60 s phải có ≥ 3 kiểu hình (bối cảnh/ giờ). Không kiểu nào chiếm > 60% thời lượng, không quá 30% khung tối. Mỗi ≤ 20 s đổi kiểu: tranh cuộn/ bản đồ (`ban-do`), cảnh thật có ánh sáng, chữ số liệu, xen cận VL nghe/ nghĩ.
- Bảng kiểm báo `dan-dai` kèm số đo. **phim-3d chạy `node thu-3d/dungphim.mjs tap-NN` trước khi giao Mac; còn `dan-dai` thì viết lại phần minh hoạ.**
- Dựng tự làm: giữa hai shot minh hoạ (đều chỉ có lời dẫn, ≥ 3 s) dùng mờ chéo 0,7 s kiểu tranh kể chuyện, không cắt cứng.

## 4. Đường cong cả tập (engine tự gán nhịp cho từng CẢNH; cảnh dài > 100 s được chia thành ĐOẠN 50–70 s để có dồn/ lắng ngay trong cảnh thoại dài)
mở móc câu (15% đầu: dồn) → kể (thường) → lắng (các cảnh êm nhất, 1/3 dưới) → cao trào (cảnh căng nhất ở 50–92%: dồn) → dư âm (cảnh ngay sau cao trào: lắng) → kết treo.
- **Móc câu**: 3–5 s căng nhất ở 25–85% tập (đòn, câu hỏi, câu thét) chiếu lên trước, mờ ra. Lượt 7 (K6 — review T52 v2 chê mở tập khung gần đen): móc câu phải SÁNG và có người. Các cảnh sau bị trừ điểm nặng:
  - cảnh đêm/ hang;
  - `brightness` ≤ 0,7;
  - preset `may-xam`;
  - khói/ bụi ≥ 4 lớp;
  - shot có mờ vào/ ra.
  Hồi tưởng sepia bị trừ nhẹ. Cả tập đều tối thì vẫn lấy cảnh căng nhất.
  Lượt 11 (K6 tái phát ở T54): kế hoạch đưa ra tối đa 4 ứng viên (`moc`, `moc_ung`). `ghep_dung` dựng từng đoạn rồi **đo độ sáng thật** (signalstats YAVG). Đoạn nào YAVG < 45 (dưới khoảng 13%) thì thử ứng viên kế; hết ứng viên thì không có móc câu, mở thẳng vào tập. Tiếp theo → **thẻ tiêu đề** (TIÊN NGHỊCH · Tập N · tên tập, 3,2 s) → "Tập trước" → tập.
- **Thẻ tiêu đề thay đúng chỗ shot tiêu đề cũ** (lượt 6, Mac soát T52 thấy hai thẻ + chớp trắng thừa). Tập có shot tiêu đề trong 90 s đầu (vd s02 đen 2,6 s có chữ `tieu-de`) thì thẻ v2 thế vào đúng khung của shot đó, giữ nguyên thời lượng, âm không lệch. Không đặt chuyển cảnh kề shot này. Tập không có shot tiêu đề thì thẻ chen vào trước thân tập. Thứ tự đầu tập: móc câu → "Tập trước" → thẻ tiêu đề → tập.
- **Nền thẻ** (lượt 6): khung giữa shot sáng đầu tiên có người, sau shot tiêu đề (`nen_td`). Thẻ "Tập sau" dùng khung giữa shot sáng cuối tập (`nen_ts`). Không lấy khung đầu/ cuối tập vì hay đen do mờ vào/ ra. Phông đậm dự phòng cho Docker: DejaVuSans-Bold (đủ dấu tiếng Việt).
- **Thẻ chữ** (lượt 3, K10): nền là khung đầu tập (thẻ "Tập sau" thì khung cuối tập) đứng yên, nhoè và tối đi, có viền tối quanh mép. Chữ đậm màu trắng/ vàng nhạt, có viền + bóng, hiện trong 0,35 s rồi tắt trong 0,45 s. Không dùng chữ mảnh trên nền đen.
- **Ghi công cuối** (K16, lượt 12):
  - Dòng đầu chỉ ghi "Giọng: Microsoft Edge TTS" khi có câu thật sự đọc bằng Edge. VieNeu/ Piper có dòng riêng, dò theo `may` trong giong.json.
  - Ở dựng v2, thẻ dài 3 + 0,35 s mỗi dòng, trong khoảng 4–6 s. Thẻ 3 s từng lọt qua khi review lấy khung mỗi 10 s.
  - Lượt 13: T55 lượt 2 vẫn không thấy khung ghi công sau thẻ "Tập sau". Nay thẻ ghi công được dựng NGAY trong luồng ghép, không dùng `credit.mp4` dựng riêng nữa:
    - chữ lấy từ `credit.txt`, nền là khung cuối nhoè tối;
    - dòng đầu màu vàng nhạt, chữ tự co để dòng dài nhất vừa 92% bề ngang;
    - số khung được kiểm như các đoạn khác.
- **Kết**: cú cuối giữ lâu → **thẻ "Tập sau · <tên tập sau>"** riêng 3,2 s (chữ "Tập sau" trong shot cuối tự bỏ, hết đè mặt B13) → ghi công.

## 5. Công cụ
- Đo/ kiểm (máy chủ, không render): `node thu-3d/dungphim.mjs tap-NN` (áp công thức) · `--truoc` (dựng cũ) · `--ke-hoach` · `--ghi` (viết `shot/tap-NN/dung.json`). Báo lỗi: `tinh-dai` (> 8 s không lý do), `vuot-loai`, `deu`, `lap-co` (cắt nhảy), `thiet-lap`, `chuyen`, `toan-can` (hội thoại > 30 s chỉ có cận), `moc`, `ket`, `cong` (đường cong phẳng).
- **MẶC ĐỊNH BẬT cho mọi `tap-*` được dựng từ nay** (lượt 4; gồm cả tập 22–31 viết lại). Theo cuốn chiếu, tập cũ không dựng lại nên chỉ tập mới nhận. Mẫu `mau-*` bật bằng `"dung_v2": true`; tắt thì ghi `false`. Mỗi lần chạy `dung_tap`, báo cáo `kiem/dung-tap-NN.txt` được ghi lại (số cú cắt THẬT, TB, phân bố, lỗi nhịp). Từ đó `dung_tap.mjs` tự lập lại `dung.json` mỗi lần chạy nếu shot/ giọng/ công thức đã đổi. shot.html áp `dungPhim` sau `phuThoai`, rồi `ghep_dung.mjs` ghép (chuyển cảnh + móc câu + thẻ). Tập không bật thì chạy y như cũ. `"tap_sau": "…"` trong tap.json để ghi đè tên tập sau.
- Tắt một shot: `"dung": false`. Mã: `thu-3d/engine/dungphim.js` (luật), `thu-3d/dungphim.mjs` (đo + kế hoạch), `thu-3d/ghep_dung.mjs` (ghép).
- **Viết shot mới (phim-3d)**: đừng chia đều mỗi câu một cú. Để công thức lo, hoặc tự viết theo mục 1–2. Cảnh nào cố ý đứng lâu thì ghi `ly_do`.

## 6. Mốc chấm mặt 10 "Nhịp dựng & chuyển cảnh" (phim-review dùng, thang v2)
Đo trước bằng `node thu-3d/dungphim.mjs tap-NN` (hoặc đọc `kiem/dung-tap-NN.txt` do Mac ghi), rồi xem video. Báo cáo có dòng **"Mốc mặt 10 (theo số đo tệp shot)"**, tự đối chiếu các tiêu chí số bên dưới; phim-review chỉ cần xem thêm phần hình. **Đếm cú theo tệp này, đừng đếm bằng máy dò cảnh.** Máy dò cảnh trên video bỏ sót nhiều cú OTS/ cận trong cảnh tối: T51 hang đêm chỉ bắt được 87/163 cú (53%), T52 ban ngày bắt 120/139 (86%).
| Điểm | Số đo | Xem |
|---|---|---|
| 2 | có cú > 8 s không lý do; hoặc "đều" > 20/tập; hoặc CV < 0,3 | hội thoại dài một góc/ toàn cận, cắt giật |
| 3 | không cú > 8 s; đều ≤ 20; cắt nhảy ≤ 5; TB 2,5–4 s | cắt theo câu thoại, có toàn thiết lập |
| 4 (ĐÍCH) | đều ≤ 8, nhảy ≤ 1, CV ≥ 0,4, đường cong cao/thấp ≥ 1,5, không lỗi `thiet-lap`/`chuyen`/`ket`/`moc` | có phản ứng người nghe, J/L-cut, chuyển cảnh có ý (mờ khi thời gian trôi, đen sau sốc), mở móc câu + thẻ tiêu đề, kết treo + thẻ "Tập sau" |
| 5 | như 4 + CV ≥ 0,5 | nhịp tạo hồi hộp/ dư âm rõ; cảnh lắng giữ lâu có chủ đích, cao trào dồn |
