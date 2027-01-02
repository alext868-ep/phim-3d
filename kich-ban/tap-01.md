# Tập 1 — "Ly hương" (Chương 1) · bản 3D

~2'10" · 48 shot (bản ngắn; bản dài có thêm các shot chữ thường, 02/01/2027 thêm 11 shot S05d, S08d, S14c, S16c, S17c–e, S18b, S19e, S22e, S23c) · 16:9. Mạch + thoại đã duyệt: `02-tap01-kich-ban.md` (bản 3). Vị trí đứng, hướng nhìn, diễn theo giây từng shot: **`DAN-CANH-TAP01.md` mục 2 (giữ nguyên, là chuẩn)**. Tệp này chỉ ghi **cái đổi khi chuyển sang 3D** + bảng shot gọn để phim-3d dựng.
Quy ước chung: `kich-ban/QUY-UOC.md`. Nhân vật: `kich-ban/nhan-vat-c1-10.md`. Bối cảnh: `kich-ban/boi-canh-c1-10.md` (B01–B09).

## Đổi khi chuyển 2D → 3D (áp cho cả tập)
1. **Bỏ mọi mẹo giấu chân/giấu thân** của bản 2D (bàn che chân, "thân đứng cắt ngang hông", "tư thế chốt + chuyển nhanh", "giới hạn phóng ảnh 2×"): VRM có khung xương → **ngồi ghế thật, quỳ thật, đi chân chạm đất thật, cận mặt bao nhiêu cũng được**. Vẫn giữ luật máy (SO-TAY mục 1): mặc định yên, ≤1 chuyển động/shot, đẩy ≤8% trừ điểm nhấn đã duyệt.
2. **Mặt/đầu**: thay "đổi ảnh đầu" bằng blendshape VRM (vui, ngạc nhiên, buồn, giận, nhắm) + nhìn (lookAt) vào **đầu người đang nói**. Nhép miệng theo biên độ tiếng (aa/ih/ou/ee/oh).
3. **Ánh sáng có nguồn thật** trong three.js: đèn dầu = PointLight cam có nhấp nháy nhẹ; trăng/mặt trời = DirectionalLight + bóng đổ; ngược sáng = đèn viền (rim) phía sau. Bóng hai người in lên giấy cửa sổ ở S12 là **bóng đổ thật** từ đèn dầu đặt ngoài hiên.
4. **Bóng tiên nhân** (S01, S10B, S24C): dùng `truong-su-huynh.vrm` tô đen, viền sáng lam, đứng trên phi kiếm — gợi ý đây chính là người đến đón ở Tập 2 (chưa có .vrm thì Seed-san tô đen).
5. **Nhân vật quần chúng**: `dan-lang` nhân bản đổi màu áo; xa máy thì giảm chi tiết. **Tam tổ thúc** (`tam-to`) xuất hiện S14 chống gậy đi chậm.
6. S18 (VL nhìn thẳng ống kính) giữ **phá lệ duy nhất** của tập; S03A/S05B/S10A dùng lookAt đúng hướng (cấm nhìn máy).
7. Giờ/ánh sáng theo `02-tap01-kich-ban-ky-thuat.md` mục 1.1 (chiều ấm → tối ấm → đêm lạnh → lễ hội đỏ → đối đầu lạnh → sương xám).

## Bảng shot (3D)
VL = vuong-lam-15t · CHA · ME · CT = chu-tu · BC = bac-ca · VT = vuong-trac · DL = dan-lang · TT = tam-to.
| Shot | s | Cỡ · MÁY | Bối cảnh · giờ | Ai · hành động 3D (chi tiết giây: DAN-CANH) | Thoại / âm |
|---|---|---|---|---|---|
| S01A | 2.2 | TOÀN thấp · ngẩng 6% | B01 đêm trăng | chưa có người; trăng, núi, mây trôi | chuông ngân |
| S01B | 1.6 | TOÀN · YÊN + rung 0.25s | B01 | bóng tiên nhân **ngự kiếm** trái→phải cắt ngang trăng, áo tóc bay ngược, mây xé đôi | DẪN: "Người ta nói… trên trời có những người biết bay." · kiếm "vút" |
| S01C | 0.8 | ĐT vệt sáng · lia phải 12% | B01 | vệt lam → khớp hình vệt mây cam | |
| S02A | 2.6 | TOÀN thung lũng · hạ 4% | B02 chiều | làng, 3 cột khói nghiêng phải, chim bay trái→phải | chữ: "Triệu quốc — một ngôi làng nhỏ" · sáo trúc |
| S02B | 3.2 | TOÀN · YÊN | B02 | VL **ngồi bờ cỏ** (34%, 80%), sách mở trên đùi, ngẩng nhìn phải-trên; gió lật trang | DẪN: "Vương Lâm, mười lăm tuổi. Cả làng gọi cậu là Thiết Trụ." |
| S03A | 3.2 | CẬN 3/4 · YÊN | B02 | VL cúi sách → ngước nhìn xa phải, chớp khi ngước | NGHĨ VL: "Bên kia núi… là thế giới thế nào?" |
| S03B | 1.6 | TOÀN POV · đẩy 8% | B02 | đường mòn vào khe núi, một cánh chim bay vào | |
| S04A | 1.4 | TOÀN sân · YÊN | B03 chạng vạng | CHA đục gỗ ở bàn bào (25%); VL vào từ cổng PHẢI ôm sách, **đi thật** | gõ đục "cốc" ×2 |
| S04B | 4.6 | TRUNG CHA · YÊN | B03 | CHA đứng sau bàn bào, thổi bụi tượng → gõ **tẩu tre dài** vào mép bàn → chỉ cán tẩu về VL; vai VL tiền cảnh gật | CHA: "Thiết Trụ, sang năm thi huyện, con phải đỗ cho cha." |
| S05A | 4.2 | TRUNG bàn ăn · YÊN | B03 tối đèn dầu | CHA (đầu trái), ME, VL **ngồi ghế thật**; **ghế trống + bát úp đầu phải** (chờ CT); ME gắp thịt vào bát VL, liếc ghế trống | ME: "Ăn đi con. Tứ thúc sắp tới rồi." · bát đũa, dế |
| S05B | 1.2 | CẬN VL · YÊN | B03 | VL cười với mẹ (nhìn trái) → nghe vó ngựa → quay đầu phải | vó ngựa xa (đi trước hình) |
| S06 | 3.4 | TOÀN cổng · YÊN + rung 0.15s | B05 tối tím | xe ngựa vào từ PHẢI, khựng; CT nhún → **nhảy xuống** → tiếp đất nén → vẫy vào nhà | CT: "Nhị ca, mở cửa đi!" *(sửa 02/01/2027 theo nguyên tác)* · ngựa hí |
| S07A | 2.6 | TCN VL+CT · YÊN | B03 | CT vào từ phải, **xoa đầu** VL 3 lần, tay kia đưa 2 cuốn sách; VL nheo mắt cười, đưa 2 tay nhận | CT: "Thiết Trụ, mới nửa năm không gặp mà đã cao thế này! Tứ thúc không quên thứ đã hứa với cháu đâu." *(sửa 02/01/2027)* |
| S07B | 1.2 | ĐT sách→CẬN · nâng theo sách | B03 | VL ôm sách lên ngực, cằm tựa mép sách | |
| S08A | 2.2 | TRUNG qua vai CHA · YÊN | B03 | CT ngồi vào ghế trống, đặt chén, **hai tay đặt bàn**, nụ cười tắt; ME khựng đũa, VL ngừng nhai, CHA đặt tẩu | CT: "Hằng Nhạc Phái thu đệ tử." · nhạc lặng |
| S08B | 3.2 | TCN CT · đẩy 6% từ "nhường" | B03 | CT liếc xuống bàn (ngập ngừng) → ngẩng nhìn CHA, gật ở "Thiết Trụ" | CT: "Suất tiến cử của em… nhường cho Thiết Trụ." |
| S09 | 3.0 | CẬN CHA · zoom giật 8% — ĐIỂM NHẤN | B03 | tẩu khựng gần môi, **khói tẩu đứng lại**, mắt mở to, môi run | CHA: "Môn phái… của tiên nhân?!" · lửa đèn "tách" |
| S10A | 2.2 | CẬN VL · YÊN | B03 | VL nghiêng đầu 4° ngây thơ, mắt to | VL: "Tiên nhân là gì ạ?" |
| S10B | 3.5 | TOÀN tưởng tượng · ngẩng theo | biển mây vàng kim | bóng tiên nhân bay trái-dưới → phải-trên, viền khung sáng mờ | CT (ngoài khung): "Là người bay lượn trên trời, thần thông quảng đại." |
| S10C | 1.0 | ĐT mắt VL · YÊN | — | vệt sáng nhỏ lướt trong con ngươi, đồng tử nở | âm vang huyền ảo |
| S11 | 4.2 | TRUNG ngang thấp · YÊN | B03 khoảng sân | VL **quỳ thật** (34%) quay phải; CT đứng (78%) đưa tay định đỡ rồi khựng; tay áo CHA mép trái; VL **dập đầu** | CHA (ngoài khung): "Thiết Trụ, đời này không được quên ơn tứ thúc!" · trán chạm đất "cộp" |
| S12 | 3.6 | TCN ngang gối · YÊN | B04 đêm | VL **nằm nghiêng** nhìn cửa sổ giấy; bóng CHA + CT in giấy cụng chén, CT ngửa đầu cười | NGHĨ VL: "Thế giới bên ngoài… mình sắp được thấy rồi." · dế, cười xa |
| S13A | 2.6 | TOÀN cổng sáng · YÊN | B05 sáng | 8–10 DL đi từ PHẢI vào cổng xách gà/trứng/rượu; ME cúi chào nhận quà | DL: "Nhà họ Vương có phúc rồi!" |
| S13B | 2.4 | TRUNG 2 DL · YÊN | B05 vùng râm | người gầy ghé tai người béo, cả hai liếc trái | DL: "Hừ, gặp may thôi." |
| S14 | 5.4 | TOÀN quảng trường · cẩu hạ 22% — ĐIỂM NHẤN | B06 chiều | trăm mâm, đèn lồng đỏ; khách mới vào từ phải; **TT chống gậy** đi chậm, người cúi chào | DẪN: "Họ hàng từng khinh rẻ, đuổi cha cậu khỏi gia tộc… nay cũng kéo đến." · nhạc lễ hội |
| S15A | 2.8 | TRUNG thấp · lia trái 3% theo BC | B07 chiều, ngược sáng | BC bước xuống xe, đứng trên bậc đá cổng làng, **chắp tay vái qua loa** cằm vẫn ngẩng | BC: "Nhị đệ, chúc mừng." |
| S15B | 2.4 | TCN CHA · YÊN | B07 | CHA cười gượng, nuốt khan, tay mời; VL mờ sau vai | CHA: "Đại ca… mời vào." |
| S16A | 0.8 | ĐT chân · YÊN + rung 0.15s | B07 | giày đen đế trắng VT đặt lên bậc xe "cộp" | |
| S16B | 3.4 | TRUNG rất thấp · đẩy 6% từ "Thằng ngốc" | B07 ngược sáng | VT đứng trên bậc xe, vịn khung cửa, mắt lướt đám đông → dừng ở VL, nhếch mép | VT: "Thằng ngốc này đi cũng chỉ phí công." · nhạc căng |
| S17 | 4.0 | TRUNG hai người · YÊN | B07 | VT bước vào cạnh BC; BC **đặt tay lên vai** VT vỗ 2 cái; VT **hất cằm**; cả hai 3/4 nhìn trái-xuống | BC: "Con ta đã được Đạo Hư thượng tiên để mắt tới." |
| S18 | 3.4 | CẬN→ĐT mắt · đẩy cực chậm ≤12% — ĐIỂM NHẤN | B07 đèn lồng đỏ mờ | VL **nhìn thẳng ống kính** (phá lệ duy nhất), không chớp; khử màu 40% | im, tim đập |
| S19A | 1.0 | ĐT nắm tay · YÊN | B06b | tay VL siết lại, run | |
| S19B | 4.2 | TCN VL qua vai CHA · đẩy 6% từ "Con nhất định" | B06b đèn lồng | VL cúi → ngẩng nhìn cha, gật mạnh ở "nhất định"; vai CHA run | VL: "Cha yên tâm. Con nhất định sẽ được chọn!" · nhạc dâng |
| S19C | 1.4 | CẬN CHA · YÊN | B06b | CHA gật chậm, mắt long lanh, mím môi, siết tẩu | |
| S20A | 3.4 | TRUNG · YÊN | B06 đêm tàn | đèn lồng tắt lần lượt; VT vào từ PHẢI ghé tai VL; VL không quay đầu, chớp chậm | VT: "Mày không có cái số đó đâu." |
| S20B | 2.0 | TOÀN sau lưng VL · YÊN | B06 | VT đi xa về phải-sâu; đèn cuối tắt | nhạc trầm |
| S21A | 1.2 | đen→cổng sương | B05 sương | chữ "Nửa tháng sau" | gà gáy |
| S21B | 4.4 | TRUNG cổng · YÊN | B05 sáng sương | xe vào từ PHẢI (vần hình S06), CT **ghìm cương không nhảy xuống**, vẫy giục | CT: "Sáng mai Hằng Nhạc Phái tới nhận người. Đi ngay thôi!" · vó ngựa gấp |
| S22A | 2.0 | ĐT tay · YÊN | B05 | tay ME (từ TRÁI) trao tay nải vào tay VL (từ PHẢI), nắm không buông, nước mắt rơi thấm vải | |
| S22B | 1.8 | CẬN ME nhìn phải · YÊN | B05 | cố cười mà khóc, lau nước mắt | ME: "Áo mới, khoai nướng… con nhớ ăn." · sáo buồn |
| S22C | 2.8 | TRUNG CHA qua vai VL · YÊN | B05 | CHA rít tẩu → nói cộc → quay mặt sang trái | CHA: "Không được chọn thì cứ về." |
| S23A | 4.4 | TOÀN sau lưng cha mẹ · kéo lùi 112→100% — ĐIỂM NHẤN | B07 sương | CHA (34%) ME (60%) dưới cổng làng; xe nhỏ dần lên núi lệch phải; ME bước nửa bước rồi dừng | sáo buồn |
| S23B | 2.6 | CẬN nghiêng CHA · YÊN tuyệt đối | B07 | rít tẩu (đốm lửa đỏ duy nhất), khói che khoảng trống phía con đi | |
| S24A | 2.6 | TCN VL trên xe · nảy theo xe | B08 sáng | VL **ngồi xe** ngoái trái nhìn làng, tay siết quai tay nải | VT (vọng): "…không có cái số đó đâu." |
| S24B | 2.4 | CẬN→ĐT mắt · đẩy 12% — ĐIỂM NHẤN | B08 | quay đầu trái→phải, mắt vào nắng | |
| S24C | 3.6 | TOÀN đường núi · YÊN | B08 | xe nhỏ trái→phải; vệt sáng lam vút qua đỉnh núi phải-trên | chữ **TIÊN NGHỊCH** — "Tập 1: Ly hương" · trống dồn |
| S25A | 4.4 | TOÀN thấp · đẩy 12% chéo lên — ĐIỂM NHẤN | B09 sương | cổng núi, bậc đá vào mây | DẪN: "Thiết Trụ… liệu có được chọn?" · chữ "Tập sau: Tiên nhân" |
| S25B | 0.8 | đen | | | ngân |

**Sửa so với bản 2D:** chữ nhá tập sau đổi "Ngày tuyển chọn" → **"Tập sau: Tiên nhân"** (theo tên chương 2). Tổng ≈ 129 s (giữ thời lượng từng shot của kịch bản kỹ thuật; chỉnh theo độ dài giọng đọc).

## Nhân vật cần cho tập: VL, CHA, ME, CT, BC, VT, DL, TT, (bóng tiên nhân = truong-su-huynh tô đen). Bối cảnh: B01–B09.

## BẢN DÀI 5–6 PHÚT (chủ dự án chốt) — shot bổ sung (chèn sau shot ghi trong ngoặc)
Nguồn tình tiết: `00-tom-tat-chuong.md` mục Chương 1 (các ý bị lược ở bản ngắn). Mã shot trong `thu-3d/shot/tap-01/` (bộ sinh `_them.py`).
| Shot (sau) | s | Nội dung | Thoại |
|---|---|---|---|
| S02c (S02b) | 6 | VL lật sách bên bờ đá | DẪN: nhà thợ mộc khá giả, cha mẹ cho đi học thay vì ra đồng |
| S02d (S02c) | 6 | người làng vác cuốc đi qua gọi | DL: "Thiết Trụ! Lại ngồi mơ màng…" — VL: "Dạ, cháu về ngay!" |
| S03c (S03b) | 6 | VL ôm sách đi về, ngoái nhìn lối vào núi | DẪN: con đường mòn nhìn suốt mười lăm năm |
| S04c/d (S04b) | 6+5 | VL đáp cha; mẹ gọi vào ăn | VL: "Sách thầy đồ cho, con học gần thuộc hết rồi." — MẸ: "…hôm nay có thịt đấy." |
| S05c (S05b) | 4.5 | cha đứng dậy nghe vó ngựa | CHA: "Chắc lão Tứ tới rồi. Bà nó, thêm đôi đũa!" |
| S07c (S07b) | 6.5 | cha rót rượu mời tứ thúc | CHA: "…uống chén rượu cho ấm bụng." — CT: "…có chuyện lớn." |
| S08c (S08b) | 8 | tứ thúc giải thích Hằng Nhạc Phái, 3 suất tiến cử | CT: "Hằng Nhạc Phái là môn phái tiên nhân trên núi cao…" |
| S10d (S10c) | 7.5 | mẹ hỏi tiên nhân có thật | MẸ/CT: người áo trắng đạp kiếm bay qua núi |
| S10e (S10d) | 7 | **cha mẹ định quỳ lạy, tứ thúc đỡ dậy** (truyện) | CT: "Nhị ca, nhị tẩu, làm gì thế! Mẹ em mất sớm, không có nhị nương chăm em từ bé thì em đâu có ngày hôm nay. Thiết Trụ là cháu ruột em — em phải làm thế." *(sửa 02/01/2027: lý do theo nguyên tác)* |
| S12b/c (S12) | 8+5.5 | **cha và tứ thúc uống rượu đêm** (cha vốn ít uống, hôm nay nhất định đòi uống) | CT: "Nhị ca ít khi uống, hôm nay lại đòi uống với em mấy chén… thôi, em chiều anh!" *(sửa 02/01/2027: bỏ ý "trả món nợ bị đuổi khỏi đại trạch" — nguyên tác không có; lý do thật ở S10e)* — CHA: "Cạn chén này!" |
| S13c (S13b) | 6.5 | **dân mười dặm tám xã** kéo tới | DẪN |
| S13d (S13c) | 6 | **cha mẹ đáp lễ** | CHA: "Có chút quà mọn…" |
| S13e/f (S13d) | 7+5.5 | **thầy đồ tới nhận là thầy của VL** (cha trả tiền nhờ thầy viết thiệp mời gửi họ hàng; thầy không lấy tiền, chỉ đòi VL nhận là học trò thầy từ nhỏ — VL im, vì vốn là thật) | THẦY ĐỒ: (giữ) — MẸ: "Thầy viết thiệp mời không lấy một đồng, chỉ cần con nhận là học trò của thầy thôi." *(sửa 02/01/2027: bỏ câu "thầy chê con ngốc nhất lớp" — trái nguyên tác, VL là thần đồng cả làng công nhận)* |
| S14b (S14) | 7 | **Tam tổ phụ** tới, cha mời ghế trên | TT / CHA |
| S19d (S19c) | 8.5 | **cha nâng chén trước toàn tiệc** (tự xưng Vương Thiên Thuỷ) | CHA |
| S21c (S21a) | 6.5 | **đêm trước khi đi**: mẹ thức soạn tay nải | DẪN |
| S22d (S22c) | 7.5 | VL quỳ lạy cha mẹ trước cổng | VL: "…đợi con về." |
| S24d/e (S24b) | 9+6.5 | **trên xe ngựa với tứ thúc** | CT: "Thiết Trụ, sợ không?…" — DẪN |
| S17b (S17) | 5.5 | cận CHA lặng người nghe Bác Cả khoe con (phản ứng) | — |
| S20c (S20b) | 6.5 | VL một mình dưới chiếc đèn lồng cuối cùng (nguyên tác: về nhà nằm trên giường, âm thầm quyết) | VL (nghĩ): "Dù thế nào… mình cũng phải được chọn!" *(sửa 02/01/2027 theo nguyên tác)* |
| **Thêm 02/01/2027 (đối chiếu 3 nguồn, `DOI-CHIEU/chuong-001.md`)** | | | |
| S05d (S05A) | 6 | ME gắp thịt, nhìn VL, cảm động | ME: "Thiết Trụ à, tứ thúc con là người tốt. Mấy năm nay nhờ chú ấy giúp, đồ cha con khắc mới bán ra tiền. Sau này có tiền đồ, đừng quên báo đáp tứ thúc." |
| S08d (S08c) | 7.5 | CT sờ đầu VL, giải thích vì sao nhường | CT: "Thằng nhóc nhà em đọc sách chẳng xong, múa đao múa kiếm cũng không giỏi — tiên nhân chẳng nhận đâu. Thiết Trụ từ nhỏ thông minh, ham đọc sách, biết đâu lại được. Nếu được nhận, là phúc của em." |
| S14c (S14b) | 6 | ME dìu TT đi; CHA hừ khẽ, nói nhỏ với VL | CHA: "Họ hàng ấy mà… lúc trước coi thường cha, nay con có tiền đồ lại kéo nhau tới chúc mừng. Cái thân thích này, là thế đấy." |
| S16c (S16B) | 5 | BC quát VT (ngoài mặt), rồi quay sang CHA | BC: "Vương Trác, vô lễ! Đây là nhị thúc, đây là em con Vương Lâm — còn không chào?… Khuyển tử ăn nói khó nghe, lão nhị đừng để bụng. Có điều…" |
| S17c (S17b) | 6 | BC (tiếp S17), giọng đắc ý thoáng qua | BC: "…cũng nhờ thế mà Hằng Nhạc Phái mới để mắt tới họ Vương ta, cho ba suất — kể cả suất của nó. Tiên nhân thu đồ đệ, phải xem duyên phận." |
| S17d (S17c) | 3.5 | CHA hừ, ngẩng đầu | CHA: "Con nhà đại ca được, thì con nhà tôi nhất định cũng được!" |
| S17e (S17d) | 6.5 | VT nhạo, mặc cha quở | VT: "Nhị thúc đừng mong ông trời phù hộ. Tu tiên, vạn người mới có một. Bổn thiếu gia là đệ tử được tiên sư chỉ định — thằng ngốc này sánh sao nổi?" |
| S18b (S18) | 5 | CHA nén giận, thở ra, vỗ vai con | CHA: "Thiết Trụ, đừng nặng lòng. Không được chọn cũng chẳng sao — sang năm thi huyện cũng thế." (rồi S19A–B) |
| S19e (S19d) | 6 | BC nâng chén cười với khách, liếc VT rồi VL | DẪN: "Bác Cả ngoài mặt chúc mừng. Trong lòng nghĩ: lão Tứ nhường suất thì đã sao — tiên nhân không mù, chẳng đời nào chọn Thiết Trụ." |
| S22e (S22d) | 6.5 | CT cảm động, nói vội rồi kéo VL lên xe | CT: "Thiết Trụ, phải giành phần hơn cho cha mẹ! Nhị ca, nhị tẩu — vài ngày nữa gia tộc mở tiệc lớn, sáng mai em quay lại đón anh chị sang. Ba đứa được tiến cử, lúc ấy có kết quả." |
| S23c (S23B) | 6 | ME cắn môi nhìn theo; CHA rít tẩu, nếp nhăn như sâu thêm | ME: "Cha nó… thằng bé chưa từng xa mình, ra ngoài có bị bắt nạt không?" — CHA: "Con lớn rồi… tự có phúc của nó." |
Nhân vật thêm: thầy đồ (`thay-do`, mượn mẫu `ngu-thuc` đổi màu áo).

## RÀ SOÁT (dễ hiểu + hành động) — 01/01/2027
- Chú thích tên/quan hệ góc trên lần đầu xuất hiện: Vương Lâm (Thiết Trụ) 15t, cha Vương Thiên Thuỷ, mẹ, Tứ thúc, thầy đồ, Tam tổ phụ, Bác Cả Vương Thiên Sơn, Vương Trác.
- Móc câu tiên nhân ngự kiếm thành khối 3 góc: S01b → S01b2 cận chân trên phi kiếm quay chậm + vệt tàn ảnh → S01b3 vệt sáng xé mây, mây nổ tung (khung va chạm + tiếng nổ).

## Rà soát trung thành nguyên tác
- Đối chiếu 3 nguồn (02/01/2027, kich-ban/DOI-CHIEU/chuong-001.md): truyenhoan + metruyenchu (cùng một bản dịch) + Khởi Điểm. Thêm 11 shot thoại/ tình tiết bị thiếu: mẹ kể ơn tứ thúc (S05d), lý do tứ thúc nhường suất (S08d), cha mỉa họ hàng (S14c), Bác Cả quở con + lộ **ba suất là nhờ Vương Trác** (S16c, S17c), cha cãi lại (S17d), Vương Trác "vạn người có một" (S17e), cha dặn "không được cũng chẳng sao" (S18b), nội tâm Bác Cả (S19e), tứ thúc báo tiệc gia tộc (S22e), cha mẹ sau khi xe đi (S23c). Sửa thoại: S06, S07A, S10e (lý do: nhị nương nuôi tứ thúc), S12b (bỏ "món nợ" bịa), S13f (bỏ "ngốc nhất lớp" trái truyện), S20c. **Giữ** S20A/S24A "không có cái số đó" — đúng bản Trung; bản Việt "không bằng thức ăn gia súc" là dịch sai chữ "liệu".
