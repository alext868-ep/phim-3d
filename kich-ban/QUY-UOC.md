# Quy ước kịch bản 3D — Tiên Nghịch chương 1–10

Đọc kèm: `.claude/skills/phim-3d/SKILL.md` (hướng duy nhất: 3D toon three.js + VRM), `SO-TAY-DAO-DIEN.md` (luật máy/dàn cảnh/diễn — áp cho 3D, bỏ phần "con rối 2D/phóng ảnh"), `truyen/tom-tat-chuong-01-10.md`, `kich-ban/nhan-vat-c1-10.md`, `kich-ban/boi-canh-c1-10.md`.

## Chia tập (chốt 01/01/2027)
| Tập | Tên | Chương | Thời lượng | Móc câu | Cao trào | Kết / nhá tập sau |
|---|---|---|---|---|---|---|
| 1 | Ly hương | 1 | ~2'10" | bóng tiên nhân bay ngang trăng | Vương Trác sỉ nhục → VL thề với cha | xe đi, nhá "Ngày tuyển chọn" |
| 2 | Tiên nhân | 2–3 | ~2'50" | "Không hợp lệ" ×3 (cảnh thử linh căn nhảy trước) | tay áo đen đặt lên đầu VL: "Không hợp lệ!" | VL bước lên bậc đá; nhá "Bậc thang vô tình" |
| 3 | Vô tình | 4 | ~2'30" | thí sinh trượt chân rơi, ô quang chộp giữa không | VL bò máu tới cách đỉnh 10 trượng — "Hết giờ!"; Kiếm Linh Các hất văng | "Không hợp lệ. Kế tiếp."; nhá tiệc mừng ở nhà |
| 4 | Thế lợi | 5–6–7 (đầu) | ~3'05" | trường hồng rơi giữa tiệc, cả sân im phắc | họ hàng trở mặt → Cha vớ ghế, Tứ thúc doạ → **lời thề của VL** | cả nhà rời đại trạch; nhá "đêm để thư" |
| 5 | Hạt châu đá | 7 (cuối) – 8 | ~2'40" | bạch hổ vồ — VL nhảy vực (nhảy trước), rồi quay lại đêm để thư | phong nhãn hút vào hang; ăn chim sống; hạt châu | sương chữa tay: "Hạt châu này nhất định là bảo bối!" |
| 6 | Nhập môn | 9–10 | ~3'20" (rút được 3'00") | dây áo đứt, VL rơi xuống đá (nhảy trước) | "Thiết Trụ, con ở đâu?" — cha tìm thấy; trưởng lão phá lệ (khối tinh thiết) | Trương Hổ: "con chồn… mai huynh sẽ biết"; nhá gánh nước |

Tổng ~16,5 phút (Tập 1: 48 shot · 2: 57 · 3: 42 · 4: 55 · 5: 48 · 6: 57 = **307 shot**). Xuất `xuat/tap-NN.mp4`, ghép `xuat/tien-nghich-chuong-1-10.mp4` (phim-3d lo).

## Trục hành trình (giữ cả 6 tập)
- **PHẢI = thế giới tiên / Hằng Nhạc Phái / tương lai.** **TRÁI = nhà, làng, gia tộc, quá khứ.**
- Người từ ngoài đến (tiên nhân, khách) vào từ **PHẢI**. Đi về Hằng Nhạc: **trái → phải**. Về nhà: **phải → trái**. Ngoái nhìn quá khứ = nhìn trái.
- Khảo hạch: **"đứng sang trái" = trượt** (đúng truyện, trùng trục: trái = bị đẩy về quê), **phải = được chọn**.
- Bậc đá Hằng Nhạc leo **từ trái-dưới lên phải-trên**. Đỉnh núi / đại điện luôn ở phải-trên.
- Đối đầu trong sân đại trạch: nhà VL bên **TRÁI**, Bác Cả – Vương Trác – họ hàng trở mặt bên **PHẢI**; máy luôn ở một phía trục đó (trục 180°).

## Mẫu một shot
```
#### Sxx-NN · 3.0s · CỠ · MÁY: YÊN | <một chuyển động + lý do>
- Bối cảnh/giờ: mã bối cảnh (boi-canh-c1-10.md), giờ, nguồn sáng chính + hướng
- Dàn cảnh: MÃ-NV (x%, y% trong khung; đứng/ngồi; nhìn →/←), vào/ra từ đâu
- Diễn: 0.0s … 1.2s … (theo giây, có chuẩn bị → thực hiện → dư âm; người nghe phản ứng)
- Thoại: MÃ: "…"  (NGHĨ = lời trong đầu, không nhép miệng; DẪN = dẫn truyện)
- HU: hiệu ứng (≤3, có nguồn)   · ÂT: tiếng động / nhạc
- Nhấn: shot nói điều gì
```
Toạ độ `(x%, y%)` từ góc trên-trái khung; người toàn thân neo ở chân, bán thân neo ở cổ áo. Cỡ: **TOÀN** (cả người + bối cảnh) · **TRUNG** (gối/hông trở lên) · **TCN** (trung cận, ngực) · **CẬN** (mặt) · **ĐT** (đặc tả: mắt, tay, đồ vật).

## Bộ hành động (HanhDong) cần có trong engine 3D
Nhịp sống mặc định mọi nhân vật: **thở, chớp mắt 3–5s, đổi trọng tâm, nhìn người đang nói**.
| Nhóm | Hành động | Dùng ở tập |
|---|---|---|
| Thường | đứng · đi (chân chạm đất, không trượt) · chạy lon ton · ngồi ghế/đất · ngồi xe ngựa (nảy theo xe) · nằm · ngủ gật · đứng dậy · quay người · quay đầu · cúi đầu · ngẩng | 1–6 |
| Lễ | chắp tay vái · cúi chào · quỳ · dập đầu · khúm núm (lưng gập, hai tay xoa) · chắp tay sau lưng (kẻ cả) | 1–6 |
| Nói/nghe | nhép miệng theo tiếng · gật · lắc · nhíu mày · nhếch mép · bĩu môi · hừ mũi (hất cằm) · ngáp · cười lớn (ngửa người) · khóc (vai run, lau nước mắt) · nghiến răng · cắn môi | 1–6 |
| Tay/đồ | cầm–trao–nhận (sách, tay nải, hộp ngọc, chén rượu, khoai lang, áo, thẻ bài, hạt châu) · xoa đầu · đặt tay lên vai · vỗ vai · ôm · kéo tay áo · chỉ tay · nắm chặt tay · vớ ghế giơ lên · cản người (ôm ngang) · kéo ra sau lưng | 1–6 |
| Thể lực | leo bậc (mệt dần: 3 mức) · bò bằng tay · trượt chân rơi · ngã nghiêng · ngất · bị hất lùi (trượt gót, tay che mặt) · nhảy xuống vực · rơi (xoay người, tay quơ) · bị hút dính vách · lăn tránh · tụt dây · đu cành · tiếp đất cuộn lăn · gượng ngồi · đi khập khiễng · gánh nước (đòn gánh) | 3, 5, 6 |
| Tiên pháp | **kiếm quang giáng** (vệt sáng xé mây → tan → người đứng, áo tóc còn bay) · **ngự kiếm / trường hồng** (cả người thành vệt cầu vồng) · **phất tay áo cuốn người** · **kẹp nách bay** · **đặt tay đỉnh đầu thử linh căn** (lòng bàn tay loé sáng: trắng xám = trượt, vàng kim = đạt) · **ô quang chộp người rơi** · **bay thả người xuống bậc đá / lướt bậc** · **lực vô hình đẩy lùi** (sóng khí gợn + bụi tròn) · **truyền âm từ xa** (chữ vang, không thấy người) | 2, 3, 4, 6 |
| Thú/vật | bạch hổ: rình – thở – gầm – vồ · chim bay bị hút đập vách · xương trôi theo lực hút · sương rỉ từ hạt châu | 5 |

Nếu hành động chưa có: phim-3d dựng; tạm thời khung hông trở lên / cắt cận để giấu (SO-TAY 3.3).

## Ánh sáng theo cảm xúc (chuỗi màu từng tập)
- Tập 2: xe đêm lam → rạng sáng hồng xám (đại trạch) → nắng trưa xanh trong (sơn môn) → chiều nghiêng lạnh dần khi trượt.
- Tập 3: nắng gắt → hoàng hôn đỏ → đêm lam (vệt máu) → rạng sáng trắng lạnh → Kiếm Linh Các xám mây.
- Tập 4: chiều vàng đỏ tiệc tùng (ấm giả) → sau khi lộ tin: đèn lồng đỏ + bóng đổ gắt, khử màu dần → xe đêm.
- Tập 5: đêm trăng (để thư) → rừng xanh sẫm → sáng trên núi lẻ → vực xám → hang tối + 1 vệt nắng → sáng sớm vàng (sương châu lấp lánh).
- Tập 6: đáy vực chiều → trường hồng lam → đỉnh Hằng Nhạc chiều vàng → đại điện nến đỏ trầm → sân phòng tạp vụ trưa xám → dãy nhà ký danh chiều tối.

## Giọng (edge-tts, chỉnh pitch/rate)
DẪN nam trầm (NamMinh −8%) · VL thiếu niên (NamMinh +10% pitch) · CHA nam trung niên quê (NamMinh −4%) · MẸ (HoaiMy −2%) · CT sang sảng (NamMinh rate +8%) · BC kẻ cả chậm · VT kiêu, chậm lười · VH (Vương Hạo) nhanh, lanh lảnh · TSH (Trương sư huynh) lạnh, ngắn · TAM (áo đen) vô cảm, đều · nữ đệ tử (HoaiMy, lạnh) · trưởng lão: già, khàn, mỗi người khác pitch.

## Xưng hô
- Tiên nhân ↔ phàm nhân: phàm nhân gọi **"thượng tiên"**, tự xưng **"tiểu tử / tiểu nhân"**; tiên nhân gọi **"ngươi / bọn ngươi"**, tự xưng **"ta"**.
- Trong môn: **sư huynh / sư đệ / sư thúc**; trưởng lão gọi nhau "**Mã trưởng lão**, **Lý trưởng lão**".
- Vương Trác với VL: **"mày – tao"** (khinh), tự xưng **"bổn thiếu gia"** trước người ngoài. Vương Hạo: **"tiểu gia"**, gọi VL **"anh Thiết Trụ"**.
- Trong họ: Cha gọi Tứ thúc **"tứ thúc / lão Tứ"**, Tứ thúc gọi Cha **"nhị ca"**; Bác Cả gọi Cha **"nhị đệ / lão nhị"**; họ hàng gọi Cha **"nhị ca / lão nhị"**, gọi Mẹ **"nhị tẩu"**.

## Chia tập chương 11–50 (phiên kịch bản, 02/01/2027) — độ dài theo nội dung (~4'30"–5')
Tóm tắt: `truyen/tom-tat-chuong-11-20.md` (…21-30, 31-40, 41-50). Nhân vật/bối cảnh: `kich-ban/nhan-vat-c11-50.md`, `kich-ban/boi-canh-c11-50.md`. Mỗi tập mở bằng 2–3 shot "Tập trước" + tiêu đề; lần đầu xuất hiện có CHÚ THÍCH tên; mốc thời gian bằng chữ góc.
| Tập | Tên | Chương | Móc / cao trào / kết |
|---|---|---|---|
| 7 | Tiên phù | 11–12 | chum to bằng cả phòng · thổ nạp rồng khí trắng, châu ngâm nước · cỏ thuốc héo nơi VL đứng |
| 8 | Dị biến | 13–14 | Tôn trưởng lão đạp mây bảy màu tra · chạy bằng phù ánh trắng; về làng họ hàng tâng bốc; **nước bay lơ lửng lao vào châu** · châu 7 mây |
| 9 | Sư phụ | 15–17 | Lưu quay ngoắt nịnh · **đấu trí tra hỏi hồ lô**, nhận đệ tử; cấm chế tím nghiền đá · linh khí "kiến bò" lần đầu |
| 10 | Hồ lô | 18–20 | ký danh ghen · mèo vờn chuột, **trọc khí phá linh khí**, bị trục xuất · châu 9 mây; gặp Vương Trác ở đan phòng |
| 11 | Đoạt Linh | 21–22 | khẩu chiến đan phòng, Vương Hạo dúi đan · uống sương bừa — **mạch máu nổi như sâu, tán công** · mây thứ mười hiện lúc VL ngủ |
| 12 | Mười mây | 23–24 | đập bát vỡ · **mộng cảnh vô biên**, nhảy trong mộng → ngoài đời, **đèn dầu đo: gấp mười lần thời gian** · hồ lô mới lừa được mộng cảnh |
| 13 | Ngưng khí | 25–26 | một năm trong hai tháng · **đột phá tầng một**; ba pháp thuật · **án mạng: dẫn lực giữ Lưu, Trương Hổ bổ rìu**, trao phù lạ, bỏ trốn |
| 14 | phòng tạp vụ | 27–28 | xoá dấu, khẩu quyết tầng hai thất bại · Trương sư huynh áo đen giao quản phòng tạp vụ · **báo thù hài**, ký danh quỳ rạp |
| 15 | Hắc Tâm Vương | 29–30 | đấu tố, chia việc, công khai đòi hối lộ · **tầng hai**, nhấc tảng đá · **tuyết dạt quanh người**; Vương Hạo hỏi mượn tiên phù |
| 16 | Tuyết thuỷ | 31–32 | Vương Hạo mượn phù · **rồng tuyết chui vào chum**, tuyết thuỷ · đêm tuyết: hoá hình đan (sương đen), giao dịch hội, mua ẩn nặc thuật · Tạo Hoá Đan đấu giá |
| 17 | Khẩu quyết | 33–34 | "dưới 2000 không đổi" · **Trương Cuồng áo tím** đổi khẩu quyết 4–9, câu nói độc · **tẩu thoát bằng mấy chục tờ phù** · tập huấn 4 năm; Tôn ném VL vào đại điện |
| 18 | Hậu sơn | 35–36 | trưởng lão mỉa Tôn · **màn sáng "Khai — Khứ"**, vách đá tổ ong · 2 năm = 13 năm, tầng ba, **bình cảnh tầng bốn** · bay xuống bằng dẫn lực; Vương Trác, Tôn Hạo gây sự |
| 19 | Bốn năm | 37–38 | **"đại đạo vô tình"** · Trương Cuồng như bóng ma bên sông · VL lớn lên 15 → 20 · "hay ta đã vượt tầng ba?" · **hàng trăm cửa đá đồng loạt sập** · Tôn nhận đệ tử thật, bắt chọn phi kiếm cho oai |
| 20 | Cự Phú | 39–40 | **bước qua cấm chế Kiếm Linh Các** (phục hận), phi kiếm "ván cửa mạ vàng" · **rết nghìn chân trăm trượng vs rồng tím** · đơn thuỷ linh căn, Liễu Mi · người trung niên áo xám |
| 21 | Ngô công | 41–42 | chưởng môn thấy người trung niên, quyết gọi áo tím · **bậc thềm: Chu sư tỷ tâm sự**, gương mặt già của cha mẹ · Vương Trác đẩy việc cho rết ăn · **mắt rết — hàn ý**, khí đen làm thú tan |
| 22 | Độc rết | 43–45 | **hồi ức cha bệnh phong hàn** — ý lấy độc rết · **Vương Hạo tu công pháp tà** · **Lý Sơn bán bom thối** — VL nhìn ra bom do hắn điều khiển, mua ba quả |
| 23 | Thiên Nghịch | 46–47a | bọc thần thức quanh bom → soi châu · **mộng cảnh tắt dây chuyền → giọng Tư Đồ Nam** · tu chân quốc cấp 1–6, đốm sáng = nguyên anh tinh hoa, ngũ hành nhận chủ |
| 24 | Thương Tùng phong | 47b–48 | cầu đá trăng khuyết, **sát ý tám khối bạch ngọc** · **Liễu Phong vs Triệu Long: liên hoa kiếm khí vs thuỷ mạc phản xạ** · Tôn Hạo xin ra trận |
| 25 | Tự bạo | Việt 47 cuối–48 đầu (bản cũ) | tỷ thí Hằng Nhạc – Huyền Đạo · **"tự bạo đại pháp"** · VL lên đài: bom + dẫn lực **đánh bay Chu Bằng ba lần** |
| 25b | Cầm Long thủ | Việt 48 giữa (bản cũ) | phản ứng hai phe · Lữ Vân Kiệt quyết giết Vương Hạo · Trương Cuồng đoán bí mật linh tuyền · **trận Dương Nghị** · dẫn lực thuật thành **Cầm Long thủ** |
| 25c | Dược lô | Việt 48 cuối–50 (bản cũ) | VL một mình quét Huyền Đạo Tông · giằng co lấy **độc rết**, đổi bình nước sông · **cứu Vương Hạo khỏi lò đan** (lửa, khói, màn ngũ sắc) · Lữ Vân Kiệt diện bích 20 năm · VH thành nội môn · "chẳng phải nước sông sau núi sao?" |
| 26 | Chén trà | Việt 51 (bản cũ) | chưởng môn thu bình nước sông, hẹn Tàng Kinh Các · **trưởng lão Thượng Quan** (đoán tầng 14) · **chén trà** — VL bắt Tôn tự uống · tra hỏi · một chưởng |
| 27 | Sư tổ | Việt 52 (bản cũ) | châu hình lá · Tư Đồ Nam giảng · **cấm địa Thương Tùng** — ngọc bội "Khai!" · thần thức quét · **giọng sư tổ** cho chọn pháp thuật |
| 28 | Kiếp tới | Việt 53 (bản cũ) | **Tàng Kinh Các** — TDN chê năm tiên pháp · Phác Nam Tử tới · lão tóc hạc xé khe không gian · VL trên thạch đài · khối bạch ngọc đầu tiên vỡ |
| 29 | Cường thế | Việt 54 (bản cũ) | **"Phá! Phá! Phá!"** · Phác Nam Tử: "Kẻ nào là Vương Lâm?" · kế Chu Bằng bị phá · VL bái kiến |
| 30 | Rời phái | Việt 55–57 (bản cũ) | PNT giữ VL · VL theo Hằng Nhạc · núi lẻ · **đại sư huynh** · mây đen chở rết + Âu Dương chặn · **Tượng Xà sơn**, bế quan trăm năm |
| 30b | Khôi lỗi thuật | Việt 58–60 (bản cũ) | ngọc phù Lưu Văn Cử · ẩn trên đại thụ ngoài làng · âm mưu Chu Bằng – Trương Cuồng · **giết Trương Cuồng** · đóng băng Chu Bằng · **luyện khôi lỗi** (tiết chế) |
| 31 | Về nhà | Việt 61 (bản cũ) | khôi lỗi Chu Bằng · cha mẹ, họ hàng · kết nối Tập 32 |
| 32 | Bốn năm | 71–72, đầu 73 | đêm trăng ở nhà, tiễn biệt "hay cả một đời" · **dẫn lực bịt hang — bốn mùa — bốn năm** · ba người Huyền Đạo Tông (Lịch Hải, **Từ Phi = Từ sư muội**, tiểu sư đệ) săn tinh thú · **thần thức khổng lồ — "ngươi họ Từ?" — quạt bay** · **VL tóc dài tới eo bước ra** · Tư Đồ Nam: **đoạt cơ đại pháp** · Cự Phú lướt qua làng không ngoảnh lại, hướng Thiên Thuỷ thành |
| 33 | Thiên Thuỷ thành | cuối 73–74 | **lạc đường — Tư Đồ Nam chế giễu** · Uy Vũ tiêu cục: Liễu Tam, Dương Sâm, Lưu Lão Ngũ · **ngựa phóng ra oai lướt sát VL** · "thư sinh đi thi?" · xe rỗng, hai kẻ nấp trong rừng · trại vòng xe · **Vương tiên sinh xem tướng — ai cũng huyết quang — nhìn VL thì phun máu** |
| 34 | Gặp lại cố nhân | 75 – giữa 76 | **Tư Đồ Nam truyền ký ức núi thây biển máu — "nhìn không thấu"** · đầu người bay tới, **hắc y bò lên từ đất**, Ngốc Thứu Tống Hành đòi nhân sâm 500 năm · **cầu lửa hoá người thành than** · hộp gấm bay vào tay VL · **"gặp bạn cũ mà không ra gặp?" — Trương Hổ không nhận** · Bạch Triển: người nổ sương máu, huyết châu vàng; chú hành Trương Hổ |
| 35 | Tức Mặc lão nhân | giữa 76 – 77 | **trận chiến đầu tiên của VL** · dẫn lực tách đôi tóm phi kiếm — **thuấn di thoát: dẫn lực lần đầu thất bại** · roi rắn que gỗ bị hư ảnh đỏ chém đứt · màn sáng ngọc giản nứt, vá bằng linh khí · kiếm vào vỏ 1/5, 2/5 đổi lam, đen · **ngọc phù đan bảo — chín ký hiệu vàng — lồng điện** · "đệ tử Tức Mặc lão nhân" — ba ấn, Bạch Triển tan tro · **vỏ kiếm mới là bảo vật** |
| 36 | Khoai nướng | 78 – đầu 79 | "hắn chết thật rồi!" · **Trương Hổ cầu lửa quét sạch hắc y**, nuốt huyết châu · "đừng giết nữa!" · **hoá thần thuật — mắt lam xoá ký ức** · **đỉnh núi, củ khoai nướng — mười năm của Trương Hổ** · kiếm hai phần năm, vỏ quý hơn · Tức Mặc lão nhân · "danh tồn thực vong" · Đằng gia thành, "trông cả vào ngươi" |
| 37 | Huyết luyện | phần còn lại 79 – 80 | Đằng gia thành: lão tổ Đằng Hình Sâm, **lệnh cấm đấu** · **tu sĩ Trúc Cơ phất tay áo thổi dạt cả hàng** · **tế luyện phi kiếm: thuấn di đổi màu, hai kim quang như giao long** · Trương Hổ ngồi canh ngoài cửa · Tư Đồ Nam: đan bảo siêu thượng phẩm, **huyết luyện**, đòi "sướng một phen" · **sương máu — phù máu — kiếm nhả ra từ miệng, mùi máu** · vỏ kiếm sát ý (hết chương 80) |
| 38 | Đoạt cơ | 81–82 | vỏ kiếm — có sở ngộ · **sách trận mười trung phẩm** · **khách điếm im — bạo lui** · Đằng Lệ (thiếu chủ, Trúc Cơ hậu kỳ), Đằng Giáp–Ất · **uống linh dịch phá cổng, trăm đệ tử đuổi** · **cự kiếm Nguyên Anh + lôi cầu — Tư Đồ Nam thuấn di** · lai lịch: Trần Trung, bí thuật Tức Mặc · **kiếm thuấn di đâm lén — nội giáp vàng** · hoang mạc → Man Hoang tùng lâm · **bẫy dây mây xanh** |
| 39 | Thi mị | 83 – giữa 84 | **Đằng Lệ thảm hại**; hồi ức dây leo + nguyên bảo · **uống nước bị đánh lén — lời thề rút hồn** · **thi mị + lục đan: "cút… chết"** · dụ Đằng Lệ vào: bốn ký hiệu, chuông úp người, thuấn di sát kiếm · **lục đan tự bạo** · **cược: "chưa tới lúc — dừng!" — "Chết đi!"** · tượng băng lam · Tư Đồ Nam lần đầu kính phục — "đáng" |
| 40 | Lời nguyền | cuối 84 – 85 – đầu 86 | **đoạt cơ đại pháp: huyết, nhục, cốt, hồn, căn** (dựng bằng cầu sáng) · hồn Đằng Lệ: "thái gia gia cứu ta!" — hoá thân bên ngoài · **Đằng Hoá Nguyên: nguyên anh tím — Chú khởi/ thừa/ chuyển/ hợp** · **hình thoi tím trên trán VL** — Tư Đồ Nam che được, còn là cơ duyên · vòng sáng nhập ngực, dị thú tới muộn · **chôn mình ba năm — Trúc Cơ** · Tư Đồ Nam ngủ say · bạch quang tìm cực âm |
| 41 | Phế tích | cuối 86 – 87 | **phế tích thành chết vô biên** · **cột sáng chữa thương** (thú lành trong vài giây, rạch tay liền) · tháp gãy, hai tượng cầm kiếm, thạch châu 2 trượng · **đồ sứ còn nguyên — người chết bên mâm cơm** · hoàng âm chi địa; **cầu đỏ thử phẩm**: ngũ → bát → thượng giai nhất phẩm · Hoàng Tuyền Thăng Khiếu Quyết (9 tầng, 3 hàn đan, 3 khiếu) · tiểu mê tung trận · **đêm đầu thổ nạp hàn khí — sương giá trên tóc — khí đoàn lam** |
| 42 | Quái nhân da lam | 88 – giữa 89 | vì sao "Hoàng Tuyền" — quỷ công · **sương âm hàn trên châu**, tim gần ngừng · **vệt kéo xác thú — "còn người?"** · đêm rình: người da lam chín lá bùa vàng · **giao chiến: máu lam đông băng, kiếm dính chặt, bùa Trương Hổ, xé bùa lành lặn, kiếm 3/5 đỏ** · **vẽ sơ đồ chia đôi phế tích — đội cả trận pháp như núi** · **pháp bảo hù người: "Dưới Kết Đan không đủ tư cách — Cút!"** · phế tích là kho báu |
| 43 | Hàn đan | cuối 89 – 90 | tầng một: đau như dao vặn, **hố đen — linh lực biến dị** · **mất kiểm soát: hàn khí bị nuốt 10 → 1000 trượng như thuỷ triều** · quái nhân dừng ở 3000 trượng · **hàn đan đầu tiên** · liều tầng bốn — hơn trăm lần thất bại · đỉnh Trúc Cơ sơ kỳ · **Đằng Hoá Nguyên vào rừng** · **quan tài hé — bàn tay tím đen: "kỳ hạn trăm năm"** (hết chương 90) |
| 44 | Cực âm linh lực | 91 | **thi khôi Nguyên Anh trung kỳ đuổi Đằng Hoá Nguyên** (da thú hoàng quang, trúng chỉ phong) · **thi khôi xé đất bắt thi mị — "tìm nguyên anh chủ nhân"** · VL đi sâu: thượng giai → **hố tổ ong 300 trượng — trầm âm ngũ phẩm** · **phá khí hải: mười dặm hàn khí, tiềm lực phun như núi lửa** · **điểm đá thành băng thạch** · **ba cảnh linh lực cực/ đạo/ thuỷ** — linh lực VL hướng cực cảnh, mấu chốt ở Thiên Nghịch châu · quái nhân lao tới |
| 45 | Kình | 92 | **đấu tay với quái nhân: "Kình!" — nắm đấm lam khổng lồ — tay nó hoá tinh thể lam — "Cực?"** · đặt tên **cực âm linh lực**; "đất địa âm nhất định tìm ra" · theo quái nhân mở **tám thạch châu** · **tượng trăm trượng cầm thương rồng quấn trồi lên** · đầu rồng **tuyệt âm thập phẩm** — năm ngày — **tầng năm đại thành** · **sương đen thành quan tài khổng lồ — thi khôi tìm tới** |
| 46 | Ngô Vũ | 93 – đầu 94 | **A Ngốc xé cả chín lá bùa, kéo VL chui vào tượng** · trong tượng: thạch nhân đen, màn sáng · **kiếm đâm ra nguyên anh Ngô Vũ — tiểu nhân một thước — "A Ngốc"** · Ngô Vũ kể: Thi Âm Tông, thi khôi phản chủ, ràng buộc trăm dặm, thi mị là nhục thân · lấy nguyên anh thề, xin tìm Dạ Tự Tại, tặng A Ngốc, hứa địa âm · **tượng vỡ — trận năm góc bảy sắc — ống sao** |
| 47 | Thi Âm Tông | cuối 94 – 95 | **DẪN Thi Âm Tông**: bí ẩn nhất Triệu quốc, một đời một thi, bình nguyên cửu địa chi khí, mạng hang dưới đầm · **trận tám cây gỗ tím — vòng sáng 5 … 28 … 40 … 43 — tám người phủ phục** · VL áo đen + A Ngốc tới · thanh niên lắm lời, thi khôi trong quan tài · **Mộc Nhũng — "Ngô Vũ!" — "đệ tử"** · lam viêm ma hoả, ngưng khói thành thực · **bóng Dạ Tự Tại hiện** |
| 48 | Lô đỉnh | 96 – đầu 97 | **Dạ Tự Tại hiện người — VL kể thật** — lão đoán ý sư đệ · **"muốn làm đệ tử?" — đệ tử đời thứ hai**; bắt A Ngốc đi; ngọc giản lam thẫm không có công pháp · bốn màu ngọc giản, truyền tin bằng khói · **chế độ 10/30/100 năm — luyện thành thi khôi — rút tia hồn** · **La Sát tách khỏi thân Dạ Tự Tại: "ngươi chỉ là lô đỉnh"** · **bí mật: nuôi gia súc, chợ đoạt xá, Hoàng Tuyền Đạo** · "không cho phép ai hại A Ngốc" — Vương Lâm là lô đỉnh tuyệt hảo — ba hơi linh khí vực ngoại |
| 49 | Biến lớn | cuối 97 – 98 | tu luyện thất băng lam — "như bị rắn độc nhìn" — **cầu thử lam nhạt: địa âm** · **thất thải thiên uy — mây bảy sắc che trời Triệu quốc** · các Nguyên Anh tề tựu **Thông Thiên tháp** · **Phác Nam Tử: 23 người đi, một người về** — sứ giả béo Lâm Dịch · **bảy luồng màu — hố đen — đầu Cự Ma tộc** · **bảy lệnh bài** · **hình hạt châu khắc mây = Thiên Nghịch châu** · tay khổng lồ giật cột sáng · Trúc Cơ là chủ lực, ba ngày sau đại chiến |
| 50 | Thạch châu | 99–100 | **châu đọng dịch âm hàn — hồ lô lam thẫm — châu thêm lá** (1 → 3) · **thử lối: mười một lối đều có Trúc Cơ canh — có cánh khó bay** · **dò đất: quan tài rỗng — 400 trượng — xác nam khổng lồ mọc cây tím xanh (nguồn địa âm)** · tiếng lẩm bẩm, phun máu thành băng · **tế vỏ kiếm: hình năm cánh — nhả hàn đan tan thành dịch lam thấm vào vỏ** (hết chương 100) |
| 51 | Ngọc giản hồn phách | 101–102 | **hàn hoả** tế vỏ kiếm (4/5) · Dạ Tự Tại triệu Trúc Cơ tới **động 36** — **"chỉ thiếu ngươi"** — VL tự nộp tia hồn · **nhân khôi — máu thịt VL làm dẫn** · **Quyết Minh cốc: kiếm "cực" cướp lại ngọc giản hồn** · **khói hồng — thi khôi phá quan tài nuốt chủ** · giết đệ tử áo hoa Thiên Đạo Môn (độc phong) · **Đằng Hoá Nguyên nhờ Khải Minh tìm chí thân VL** |
| 52 | Điệu kiếp | 103–104 | **Khải Minh gương cổ hút khí nguyền rủa — tìm ra đại trạch Vương gia** · trưa nóng, Vương Đào và em gái · **Vương Trác: "y có dũng khí rời môn phái, ta không có"** · gương giáng — **Đằng Hoá Nguyên tàn sát Vương gia** (dựng tiết chế: tiếng, khói vàng vào hồn kỳ) — cha mẹ Vương Hạo, "Vì sao!!!!" · **Tứ thúc — cha Vương Trác khai tên Vương Lâm** · Khải Minh giữ Tứ thúc · **làng VL: cổng khép — "một khắc sau"** · **VL huyết lệ — cực cảnh leo thang** |
| 53 | Cực cảnh giáng thế | 105–106 | **DẪN truyền thuyết cực cảnh** (cùng cấp vô địch, cường giả 3000 năm, Cổ Niết quốc, Thanh Thuỷ quốc, bảo vật truyền thừa) · châu hắc quang, **lời nhắn DHN: huỷ hồn kỳ** · **ba người Thiên Đạo Môn nhận ra châu — đông băng** · kiếm thành cục băng · **bãi đấu: đóng băng tia sét, Chu Quyền, mắt tử tịch** · ba ngày giết không đếm xuể · **DẪN cấp bậc tu chân quốc, vực ngoại chiến trường, Quyết Minh cốc 50 năm** · **vách bắc: "Thiết Trụ bất hiếu" — TDN tỉnh: phục sinh, 3 lần thuấn di, vào vực ngoại** |
| 54 | Hạt gạo xanh | 107–108 | ba tháng — thấy VL là nhường đường · **nội thị: tơ lam thẫm = nguyên nhân biến dị** · **nén cầu băng thành hạt gạo xanh** · **thử: 300 trượng thành thế giới lam** — "pháp bảo tốt nhất" · ba hạt là cực hạn · **gộp hai hạt; hạt ba → thuấn di, nghìn trượng băng tuyết** · thạch phủ mới, ba hạt · kiếm mang thuộc tính cực · **Lý Sơn trộm lệnh bài bị hơn trăm Trúc Cơ vây — quỳ** · **năm bước** · "Ngươi… Vương Lâm!!" — **"Trúc Cơ."** |
| 55 | Liễu Mi | 109–110 | Phiêu Miểu Tông bỏ tư cách, các phái mở túi rời đi · **lão giả đan Vô Phong Cốc — Thiên Lôi Phong Hoả Tán** · **hạt gạo "Nổ!" — 300 trượng vùng cấm sự sống, lửa vàng đông trong băng** · **bảy lệnh bài — ba suất** · "Liễu Mi trưởng lão" — nhớ cha mẹ · **cột sáng — Liễu Mi, phất trần — Liễu Phong** · **Mã sư huynh một kiếm** · sát ý · **Liễu Mi ném lệnh bài không nói một câu** · **bóp nát bốn lệnh bài**, bế quan |
| 56 | Tế kiếm | 111–112 (+ câu đầu 113) | bảy lệnh bài — chiếm năm là đủ · ba hạt gạo · **viên châu của A Ngốc — nụ cười âm trầm** · **tế kiếm: hàn dịch, huyết vụ, phù máu, tâm huyết, "Hợp!" — kiếm nhỏ nửa, chuôi 1:15** · lột xác "cực" · kế hoạch đoạt hồn kỳ · **mộng cảnh, vật sáng** · **lịch sử châu — cường giả cấp bảy** · "thực lực, tất cả là thực lực" · **nguyên anh Tư Đồ Nam ba trượng** · xung kích trung kỳ |
| 57 | Cốc mở | 113–114 | phường thị trăm năm · chính ngọ, cốc hình hồ lô, trận bát giác · **Phiêu Miểu ra — DHN bóp hồn** · **Tân Hải 25 còn 8, Thượng Quan Vân châm chọc, màn sáng truyền âm** · **Hợp Hoan ra — "lên trời xuống đất" — Vương Dĩnh ngọc giản** · **Lâm Dịch tới — Nguyên Anh khom lưng, Hư Mi** · **nhân khôi, Thi Âm & Vô Phong huỷ tư cách** · **tia nguyền rủa tới gần** |
| 58 | Thiên Huyễn Biến | 115–116 | không phải VL — **bóp hơn mười hồn** — lão mặt đen giết đệ tử · **"Ngươi cuối cùng cũng ra!"** — thuấn di tránh — các phái tố · Lâm Dịch: "có dám giết hắn không" · **thăng cấp Trúc Cơ → Nguyên Anh trung kỳ — "Ngươi dám cùng ta một trận không?"** · Thiên Huyễn Biến · **VL thật nấp trong thông đạo, nhìn cờ đen** · **người khổng lồ mở thông đạo vực ngoại** · "Tấn công!" — rồng tím · **hồn phiên ba vạn hồn — xuyên qua rồng như khoảng không** |
| 59 | Thân vong | 117 (bản Việt Vn 100) | rồng ảo tan — "Huyễn thuật!" · kiếm thuấn di — nội giáp vàng — lồng tám cột đỏ · **người giả tan, gợn băng mấy nghìn thước** · Lâm Dịch: Thiên Huyễn + Lam Băng Thiểm · **VL thật thuấn di đoạt túi — "Bạo!" — tự chặt tay** · lưới máu · **hồn cha rơi lệ — "Thì ra đây chính là tu tiên!"** · hồn mẹ — đóng băng bảo vệ · túi, lệnh bài bị huỷ · **ba vạn hồn cắn nuốt** — "Lệ khí" · **"Thiết Trụ bất hiếu… con không xứng"** · tiếng thở dài — thân nổ thành ánh sáng mang hồn cha mẹ vào vực ngoại |
| 60 | Vực ngoại chiến trường | Việt 101 (≈ Trung 118) | người khổng lồ Cự Ma tham lam, doạ Lâm Dịch, thu nhỏ, đóng thông đạo · Lâm Dịch tức hộc máu · DHN sợ, bế quan · **Liễu Mi hảo cảm — PNT thu Vương Hạo làm đệ tử** · Vương Trác/ Vương Hạo thề giết DHN · **vực ngoại: ngọc phù, vết rách, 30%** · **Mã Lương** đuổi luồng sáng bằng con thoi đỏ — châu chui vào vết rách · **hán tử Cự Ma** vỗ vai, cướp con thoi |
| 61 | Thần thức tỉnh lại | Việt 102 (≈ Trung 119) | vết rách không gian (Liên minh gia cố, tinh hải) · **điểm sáng — linh hồn VL tỉnh** · xác tổ ma đầu búa đen · **cắn nuốt sinh vật khói** · nhớ lại — **TDN liều cứu, châu dung hợp vào linh hồn, TDN ngủ sâu bọc hồn cha mẹ** · soát ký ức, suy diễn sách trận pháp · **va khe nứt** · thần thức lạ "vượt ranh giới" · **kế hoạch điên cuồng — chặt một tia thần thức thả vào khe** |
| 62 | Vương Lâm trở về | Việt 103 (≈ Trung 120) | Hứa Hạo — thần thức vô chủ, bảng mười hạng · VL thả thần thức qua khe · **vực ngoại sắp sụp — gốc là VL; trăm năm trong = mười năm ngoài** · Mã Lương đuổi phi kiếm tím · **Hứa Hạo, Cát Dương — "Ta chưa nói tha ngươi"** · **thần thức VL nhập xác Mã Lương: "Đằng Hoá Nguyên, Vương Lâm ta đã trở về!"** · thần thức khắp vực ngoại bay về |
| 63 | Không biết sống chết | Việt 104 (≈ Trung 121) | **Liên minh tu chân — Chu Tước tinh, 18 nước cấp năm, 108 vực ngoại** · Cự Ma tộc → Thanh Long quốc → Triệu quốc · năm lão tổ Hằng Nhạc · lò luyện, thượng cổ đạo tâm tan vỡ · **vực ngoại sụp — ba thôn hồn** · "Không biết sống chết!" · thôn hồn đồng ý trì hoãn · thân Mã Lương ngượng, cần bế quan · **Chu Tử Hồng** chạy trốn |
| 64 | Đi giết hắn | Việt 105 (≈ Trung 122) | Chu Tử Hồng tuyệt vọng, nhớ Mã Lương · "Mã Lương, chạy mau!" — "Cút!" du hồn tán · Lâm Đào · hạt châu còn, phi kiếm hoà vào linh hồn · bốn truyền tống trận — ngọc phù Hoả Phần · Hứa Hạo, Cát Dương phải chết · du hồn né — mắt Lâm Đào lấp loé · **truyền tống trận quầng sáng trắng** · **du hồn biến dị mang ba túi — "Đi giết hắn!"** |
| 65 | Ma đầu | Việt 106 (≈ Trung 123) | **Lâm Đào, Dương Hùng, Chu Tử Hồng dâng bản mệnh tinh huyết làm nô tài** — "Mã Lương sống hay chết?" — "Chết." · **thôn hồn giảng: du hồn/ thôn hồn, ma đầu, sinh linh — tịch diệt — "ngươi không thể rời khỏi"** · tu sĩ bám theo bị du hồn vồ · vùng cấm quanh trận · ép một du hồn lao vào trận |
| 66 | Pháp tắc giới luật | Việt 107 (≈ Trung 124) | du hồn chạm quầng hoá khói — "pháp tắc giới luật" · **tơ đen** · nghìn rồi hai nghìn du hồn tự diệt · **du hồn biến dị lọt nửa thân, nuốt một tu sĩ, hoá tro** · thử tơ đen bằng thần thức · ba túi — ngọc phù Mã Lương, hai nghìn linh thạch · **Quy Giáp Huyền Diệt trận** (49 ký hiệu, trận nhãn) · trận mở |

## KHỐI ĐÁNH — viết theo NHỊP, không theo shot tĩnh (phim-canh-danh 03/01/2027)
Chủ dự án: "đánh nhau tệ, nhịp đều chối tỉ". Một nguồn gốc: kịch bản ghi mỗi shot đánh "MÁY: YÊN + CHẬM 0,6–4,6 s" → bản dựng thành chuỗi shot 4–5 s một góc tĩnh, quay chậm cả shot.
Từ nay khối đánh trong kịch bản viết là **danh sách nhịp** (đúng thứ tự biến cố nguyên tác), phim-3d dựng bằng `tran_kich_ban` (`.claude/skills/phim-3d/canh-danh.md` mục 10, mẫu `thu-3d/shot/tran-t24/`):
- `DẠO ĐẦU` (đối mặt, linh áp) · `TỤ LỰC <ai> <ấn>` · `BẮN <ai> <chiêu> → <trúng|đỡ|hút>` · `PHÒNG <ai> <pháp>` · `KHỰNG <ai đánh> → <ai bay tới đâu>` · `DƯ ÂM`; hiệu ứng riêng của truyện ghi ngay trong nhịp.
- Thoại bình luận của người xem ghi trong nhịp đang đánh (lồng tiếng đè lên hình), không tách thành shot cận tĩnh riêng. Lời nghĩ ghi `NGHĨ`.
- KHÔNG ghi `MÁY: YÊN`, `CHẬM a–b s` dài cho shot đánh: góc máy, cắt theo va chạm, khựng (hit-stop), quay chậm ngắn ở khoảnh khắc đinh do công thức tự đặt. Muốn nhấn thì ghi `ĐINH` ở nhịp đó.

