# Lỗi cầm nắm — soát bản nét tập 1–10 (phim-my-thuat, 02/01/2027)

## Nguyên nhân gốc (engine cũ)
- Đạo cụ gắn vào xương bàn tay bằng **offset đoán** (`[±0.06, −0.01, 0.02]`) rồi mỗi shot tự vặn `pos/rot` → mỗi cảnh một kiểu, lệch khỏi lòng bàn tay, sai hướng khi tay xoay.
- Ngón tay uốn theo **một mẫu chung** (`cam`/`om`) không theo đồ vật → ngón duỗi/ hở, không ôm quanh đồ.
- Đồ đỡ (bát, chén, hộp) xoay theo cổ tay → bát nghiêng/ úp; que dài (tẩu, gậy) theo trục tay → cầm ngang như que.
- Không có IK tay tới vật → "gắp cho con" chỉ là tay giơ về phía con; hai tay cầm một vật (thư, hộp, sách) tay kia không chạm vật.

## Lỗi thấy trong khung (bản nét)
| Tập | Shot | Đạo cụ | Lỗi |
|---|---|---|---|
| 1 | s04b, s04c, s19b, s22c, s23a | tẩu (cha) | cầm ngang trước ngực như cái que / chĩa chéo lơ lửng cạnh hông, không lên miệng khi hút |
| 1 | s05a, s05b, s05c, s08a | bát + đũa (mẹ, Vương Lâm) | bát không thấy trong tay (nằm nghiêng lẫn vào tay áo), đũa không kẹp giữa ngón, "gắp" chỉ là giơ tay |
| 1 | s07a, s07b, s10a | hai quyển sách (chú Tư, Vương Lâm) | dính phẳng cạnh hông như tấm ván, ngón không đỡ |
| 1 | s07c, s08a, s12b, s12c, s19d | chén rượu | tay giơ nhưng không thấy chén (lệch/ nghiêng trong nắm tay) |
| 1 | s13a, s13d | hộp quà | lơ lửng trước tay, hai tay không đỡ hai bên |
| 1 | s14, s14b | gậy (Tam tổ) | gậy chéo ra sau, không thẳng đứng |
| 1 | s21c, s22a–s24d | tay nải | lơ lửng trước đùi/ cạnh tay, không có tay xách quai |
| 10 | s18, s21 | hồ lô | tay với vào giàn, hồ lô không nằm trong nắm tay |
| 10 | s28–s31 | bát thuốc | tay đưa ra, bát không thấy/ lệch khỏi tay |
| 10 | s48 | hạt châu chín đám mây | hạt châu nằm cạnh nắm tay, ngón duỗi |
| 10 | s03 | thùng nước | thùng lệch khỏi tay |
(Các tập 2–9 dùng cùng cơ chế nên cùng loại lỗi ở mọi cảnh cầm đồ: sách, thư, bùa, thẻ bài, hồ lô, bát, chén, túi, linh thạch, hạt châu.)

## Đã sửa (engine `thu-3d/engine/camnam.js`, tự áp cho MỌI shot)
- Mỗi đạo cụ có **điểm cầm + hướng cầm** chuẩn trong hệ bàn tay; `pos/rot` cũ trong shot bị bỏ qua (giữ cách cũ: `{"cu": true}`).
- **Ngón tay theo kiểu cầm**: nắm, kẹp (đũa, bút), đỡ (bát, hộp), sách, ôm (vật tròn), kẹp mép (thư, bùa, thẻ), xách (quai).
- **Đồ đỡ luôn thẳng đứng** (bát ngửa miệng, chén, bình, hộp, gậy thẳng); lòng tay úp thì cầm vành, đồ treo dưới tay.
- **Tẩu tự vào miệng** khi tay gần mặt (đầu ngậm đúng miệng, thân tẩu qua nắm tay, chúc xuống).
- **Hai tay**: thư, hộp quà, hai sách, hộp ngọc → tay kia tự IK tới điểm cầm thứ hai.
- **IK tay tới vật/ người** `tay_toi` (gắp vào bát người khác, đưa/ nhận đồ).
- **Kiểm tra tự động**: đạo cụ chưa có điểm cầm → `KIEM cầm nắm: ... chưa có điểm cầm`; đạo cụ lẫn vào thân → `KIEM ... cầm nắm: đạo cụ lẫn vào thân`.

## Mốc: shot mẫu cầm nắm `thu-3d/shot/mau-chuan/m05` (bữa cơm tập 1)
Mẹ cầm bát + đũa gắp thức ăn bỏ vào bát Vương Lâm (con chìa bát ra), cha cầm tẩu đưa lên miệng hút. Mac render nháp m05 trước, soát theo bảng trên.

## Cách soát (Mac, nháp 480p)
Mỗi cảnh cầm đồ: (1) đồ nằm trong lòng/ kẽ ngón, không lơ lửng; (2) ngón ôm quanh đồ, không duỗi thẳng; (3) hướng đúng (bát ngửa, đũa chĩa ra trước, tẩu từ miệng chúc xuống, gậy thẳng đứng, sách nằm trên tay); (4) không xuyên tay/ người; (5) hai tay cầm thì tay kia chạm vật. Ghi lỗi còn lại vào bảng này (tập, shot, giây).

## Mac soát nháp m05 (02/01/2027, commit a869872) — CHƯA ĐẠT, chưa render lại tập nào vì cầm nắm
| Giây | Ai | Lỗi |
|---|---|---|
| 1,2–3,2 | Vương Lâm chìa bát | bàn tay úp, bốn ngón duỗi thẳng cắm vào lòng bát (như múc cơm bằng tay) — cần đỡ dưới đáy/ ôm vành ngoài, ngón cong |
| 1,2–3,2 | mẹ gắp | đầu đũa chĩa ngược lên phía Vương Lâm, không tới bát; bàn tay mẹ chạm tay con; thân mẹ gập về trước, mặt cúi khuất — cần đũa chúc xuống miệng bát, tay cách bát ~15 cm |
| 1,2–3,2 | Vương Lâm tay trái | đôi đũa nằm ngang trôi cạnh cổ tay, không kẹp giữa ngón |
| 3,8–4,4 | Vương Lâm ăn | được: bát + đũa đúng chỗ; nhưng tóc che hết mắt, mặt quay nghiêng |
| 5–7,5 | cha hút tẩu | tẩu lên miệng đúng, hướng đúng; nhưng mẹ đứng che nửa mặt cha → dời máy (`vi`) sang phải ~0,5 m |
| 0–1,2 | cha | tẩu dựng đứng cạnh tay trên mặt bàn, không ở trong nắm tay |
Đã đạt khi thử ở cảnh khác: sách mở trên tay (41 s49, s51), hồ lô đưa lên miệng lúc ngồi (40 s22).
Mac sửa kèm: `toa-thien` nay nhận `p.handR/handL/...` (trước bị bỏ qua, tay luôn nằm trên gối); độ cao > 0,88 hiểu là số đo người đứng, tự hạ 0,58.
