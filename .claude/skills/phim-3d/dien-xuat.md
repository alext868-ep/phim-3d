# Diễn xuất nhân vật ngoài cảnh đánh (phim-dien-xuat) — luật + mốc chấm mặt 4

Engine: `thu-3d/engine/dienxuat.js` (tự chạy mọi shot có thoại). Cảnh đánh: `canh-danh.md`. Cầm nắm/ đồ đeo/ clip: phim-my-thuat (`camnam.js`, `deo.js`, `dongtac.js`).

## Viết shot để hệ diễn xuất làm việc (phim-3d)
1. **Đừng ghi `nhin`** cho người nghe/ người nói bình thường — engine tự nhìn đúng người (người nói nhìn người mình đáp lời, người nghe quay về người nói trễ 0,3–0,8 s). Chỉ ghi `nhin` khi cố ý: nhìn đồ vật (`"vat:id:ten"`), né ánh mắt, nhìn trời.
2. **Đứng theo người**: `"huong": "nv:<người đối diện>"` (+ `lech_huong` 10–30 cho đứng chéo). Không để người nghe quay lưng người nói (đầu chỉ xoay được ~70°).
3. **Tay để trống khi thoại dài**: `tay` `buong`/ `mot-tay-sau`/ không ghi (đứng), `dui` (ngồi) → cử chỉ tự theo nhịp câu. Tay `chap`, `khoanh`, `cam`, `tu-the` ghi tay = khoá cử chỉ (chỉ còn đầu + mặt).
4. **Cảm xúc ghi vào câu**: `"cam": "gian|het|buon|nghen|thi-tham|so|tho-doc|lanh|kieu|vui|ngac|tram-tu|uy"` trong `thoai` (giọng v2 dùng chung). Không ghi thì đoán từ chữ như `am/cam_xuc.py`.
5. **`bieucam_co` cả shot chỉ dùng cho trạng thái kéo dài** (bị thương, say). Cảm xúc theo câu để engine lo; cần mạnh hơn thì ghi mốc `bieucam` theo giây (engine tự giảm phần tự động xuống 35 % cho khỏi chồng).
6. **Độc thoại nội tâm** ghi `"nghi": true` → miệng khép, người khác không phản ứng, độc thoại dài tự có nhịp nghĩ.
7. **Tiếng động làm người quay đầu**: shot `"tieng": [[giây, [x,y,z] | "nv:id"]]`.
8. **Phản ứng đặc biệt** (cú đinh): nv `"phan_ung": [[giây, "giat"|"gat"|"nhiu"|"cui"|"mim"|"ngac"|"khinh"|"lanh"|"quay"]]`. Tắt phản ứng một người: `"phan_ung": false`.
9. **Hành động đời thường** có sẵn (ENGINE.md): `thi-le`, `uong`, `rot-tra`, `doc-sach`, `day-cua`, `tay-vai` + `vo`, `ngoi` (`tu_dung`/ `dung_day`), `quy`, `nam`, `toa-thien`, `leo`, `om`, `trao`, `xoa-dau`; đi/ chạy: đặt `t0/t1` cho đúng quãng (đi 1,2–1,5 m/s, chạy 2–3,5 m/s; > 3 m/s hoặc < 0,3 m/s là trượt/ lê).
10. Soát trước khi giao Mac: `python thu-3d/shot/soat_dien_xuat.py NN` — thoại dài tay khoá, nhìn sai, quay lưng, mặt ngược lời, đi lê/ quá nhanh.

## Hồ sơ tính cách (`HOSO` trong dienxuat.js; chỉnh một người: nv `"dien": {...}`)
| loại | ai | cử động |
|---|---|---|
| `tram` | Vương Lâm | ít cử chỉ, nhỏ, thấp; phản ứng trễ, nhẹ; mắt vững, ít chớp; giận thì nắm tay chứ không chỉ trỏ |
| `lanh` | Trương Cuồng, Triệu Long, người áo xám Huyền Đạo… | gần như bất động, mặt lạnh, không gật |
| `kieu` | Vương Trác, Tôn Hạo, mặt ngựa, Tư Đồ Nam, áo trắng gác viện… | ngẩng cằm, nghe thì chắp tay sau lưng, khinh/ quay đi khi bị nói, chỉ/ xua tay |
| `lao` | trưởng lão, chưởng môn, Tôn Đại Trụ, tổ thúc, lão giả | chậm (0,7×), khom, một tay sau lưng, gật chậm |
| `nu` | Mẹ, sư tỷ/ muội, Liễu Mi… | cử chỉ nhỏ mềm, phản ứng rõ trên mặt |
| `nhat` | đệ tử nhỏ, đồng tử, ký danh, dân làng, Vương Hạo, Trương Hổ | nhanh (1,35×), gật nhiều, giật mình khi bị quát, lóng ngóng (nhích chân, tay táy máy) |

## MỐC CHẤM MẶT 4 "Tư thế, diễn, đi lại" (cho phim-review; bổ sung bảng thang v2 ở SKILL.md)
Chấm trên nháp, mỗi tập lấy ≥ 3 cảnh thoại (một cảnh 2 người, một cảnh ≥ 3 người, một độc thoại) + 1 đoạn đi/ chạy.
| kiểm | 4 đạt khi | 3 nếu | 2 nếu |
|---|---|---|---|
| a. Không ai đứng đơ | mọi người trong khung có nhịp sống (thở, đầu trôi, đổi trọng tâm); không ai bất động > 3 s lúc có thoại; log render không có `KIEM … đứng đơ` | 1–2 chỗ đơ ngắn | đơ > 5 s nhiều lần |
| b. Người nghe phản ứng | người nghe quay về người nói trễ nửa nhịp, có ≥ 1 phản ứng hợp câu (gật/ nhíu/ giật mình/ cúi mặt/ mỉm/ quay đi) mỗi câu ≥ 3 s | có gật nhưng đều, không theo nội dung | đứng như tượng |
| c. Mắt đúng hướng | người nói nhìn người mình đáp; người nghe nhìn người nói; liếc/ cụp mắt có lý do (buồn, nghĩ); log không có `KIEM … không nhìn người nói` | lệch ở người phụ | nhìn vô định/ quay lưng người nói |
| d. Cử chỉ khớp lời | tay theo cụm câu, nhấn đúng âm nhấn, lắc đầu ở "không", tay lên ngực ở "ta", nghiêng đầu cuối câu hỏi; biểu cảm theo cảm xúc câu, đổi khi cảm xúc đổi; độc thoại không nhép miệng | cử chỉ có nhưng lặp một kiểu | một tư thế suốt câu dài, mặt ngược lời |
| e. Tính cách nhìn ra được | tắt tiếng vẫn đoán được ai là VL (gọn, trầm), ai kiêu (ngẩng, tay sau), ai già (chậm, khom), ai nhỏ (nhanh, lóng ngóng) | khác nhau ít | mọi người cử động như nhau |
| f. Đi lại | bước khớp quãng đường (không trượt, không lê), dừng/ quay người có nhích chân, chuyển đứng–ngồi–quỳ mượt; log không có `KIEM … trượt chân` | 1–2 chỗ trượt ngắn | trượt rõ/ lướt |
**Mặt 4 = 4** khi a–f đều đạt cột 4 (cho phép 1 lỗi lẻ ở người phụ). Mẫu đối chiếu: `thu-3d/shot/mau-dien-xuat/` (d1–d4, 35 s: Vương Lâm về nhà — so với nháp tập 8 168–204 s).
