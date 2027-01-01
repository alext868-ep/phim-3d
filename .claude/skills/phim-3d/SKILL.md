---
name: phim-3d
description: Quy trình DUY NHẤT làm phim Tiên Nghịch 3D toon (three.js + VRM, render trình duyệt không GPU) trong phim-addons. Dùng cho mọi việc của dự án phim — viết cảnh, dựng nhân vật/bối cảnh/hành động/hiệu ứng tiên hiệp, render, ghép, đẩy git — và để giao việc cho phiên thợ không đi sai hướng.
---

# Phim Tiên Nghịch — quy trình 3D toon (hướng duy nhất, chốt 01/01/2027)

## Hướng đã chốt — KHÔNG làm khác
- Phim **3D tô màu kiểu anime (toon)**, như cutscene game anime: nhân vật VRM có khung xương → diễn thật (đi, ngồi, nói nhép miệng, chớp mắt, ra chiêu), máy quay 3D.
- ĐÃ BỎ (đừng quay lại, đừng gợi ý lại): 2D ảnh tĩnh + lia máy (motion comic), 2D cắt dán con rối, vẽ từng cảnh bằng AI, dựng bằng ảnh Gemini. Lý do: chủ dự án xem và chán — "không có hành động, thà đọc tóm tắt".
- Chủ dự án xem đoạn đánh nhau `thu-3d/thu-danh-nhau-10s.mp4` và thấy ỔN → đây là mốc chất lượng tối thiểu. Việc tiếp là chỉnh bối cảnh, ngữ cảnh, nhân vật cho đúng truyện.

## Công cụ (trong `thu-3d/`)
- `scene.html` (cảnh đời thường), `danh.html` (cảnh đánh nhau tiên hiệp): three.js + `@pixiv/three-vrm`. Thời gian tiến theo khung (deterministic), không realtime.
- `render.mjs`: Playwright mở trang bằng Chrome headless + SwiftShader (máy chủ KHÔNG có GPU), chụp từng khung → thư mục khung (KHÔNG commit, đã .gitignore) → ffmpeg `C:\ProgramData\chocolatey\bin\ffmpeg.exe` ghép + âm thanh.
  `node render.mjs --page danh.html --w 1920 --h 1080 --fps 24 --frames 240 --out khung-x` (`--only 0,60,130` để xem thử vài khung).
- Âm thanh: `am_3d.py`, `am_danh.py` (tự tạo). Giọng: edge-tts (vi-VN-NamMinhNeural / vi-VN-HoaiMyNeural, chỉnh pitch/rate theo vai).
- Nhân vật hiện có: `tai-ve/Seed-san.vrm` (VRM Public License 1.0, cho thương mại, **bắt buộc ghi công "Seed-san model by VirtualCast, Inc."** trong mô tả video — xem `GIAY-PHEP.md`). Nhân vật thật của phim (Vương Lâm, Cha, Mẹ, Chú Tư, Bác Cả, Vương Trác) sẽ do chủ dự án tạo bằng VRoid Studio → `.vrm` đặt vào `thu-3d/nhan-vat/`. Tờ mẫu 2D tham khảo ngoại hình: `nhan-vat/*.jpg`, mô tả `01-nhan-vat.md`.
- Nội dung: `00-tom-tat-chuong.md`, `02-tap01-kich-ban.md` (mạch truyện + thoại đã duyệt), `SO-TAY-DAO-DIEN.md` (luật máy quay/dàn cảnh/diễn xuất — áp dụng cho 3D), `DAN-CANH-TAP01.md`, `02-tap01-kich-ban-ky-thuat.md` (viết cho 2D; lấy ý dàn cảnh/thoại, bỏ phần kỹ thuật 2D).

## Tài liệu chuyên môn (đọc khi làm phần tương ứng)
- `dien-anh.md` — cỡ cảnh/ ống kính, trục 180°, phủ cảnh thoại + cảnh đánh (4 nhịp, hit-stop), bố cục, nhịp dựng, J/L-cut.
- `tu-the.md` — tư thế đẹp, 12 nguyên lý hoạt hình, nhịp anime "đánh trên hai", tay kết ấn, nguồn mocap cho thương mại.
- `anh-sang.md` — ánh sáng toon kể chuyện, bóng đổ three.js (bias, hộp bóng), AO N8AO, thứ tự hậu kỳ.
- `vrm.md` — tham số MToon tường minh, lò xo tóc, biểu cảm, nhép miệng theo âm tiết tiếng Việt, VRMA.
- `hau-ky.md` — ghép ffmpeg an toàn, CRF, chuẩn âm -14 LUFS, kiểm khung lạc (Mac).
- Đề xuất engine chờ tích hợp: `thu-3d/de-xuat/README.md`. Tóm tắt nghiên cứu nguồn: `xuat/NGHIEN-CUU.md`.

## Luật làm việc
0. **MÁY CHỦ WINDOWS KHÔNG RENDER** (chủ dự án 01/01/2027: render làm máy đơ, gọi điều phối trên Telegram không trả lời được). Render, ghép video, trộn âm = việc của Mac. Máy chủ chỉ làm việc tốn token: viết shot/kịch bản/engine/tài liệu, giọng edge-tts. Cần xem thử thì tối đa vài khung 640x360, chạy ưu tiên thấp (`start /low` hoặc `Start-Process -Priority BelowNormal`/ đặt PriorityClass Idle), không song song.
1. **Máy quay mặc định đứng yên**; chỉ chuyển động khi có lý do. Đổi nhịp bằng cắt cỡ cảnh/góc, không zoom/lia vô nghĩa. Nhân vật luôn có nhịp sống (thở, chớp mắt), người nghe phải phản ứng.
1a. **TRUNG THÀNH NGUYÊN TÁC** (lý do dự án tồn tại — bản phim Tencent bỏ nguyên tác nhiều nên chủ dự án làm lại): giữ đủ tình tiết, thoại quan trọng, nội tâm, thứ tự sự kiện của truyện. KHÔNG cắt/ gộp/ bịa để vừa thời lượng. Không dồn nén: mỗi tình tiết có đủ thời gian để người xem hiểu. Số phút đi theo nội dung, không bao giờ lấy số phút làm tiêu chuẩn. Chỉn chu hơn nhanh; làm ra công thức/ mẫu để về sau nhanh.
1b. **Độ dài theo nội dung, không bó phút**: người chưa đọc truyện phải hiểu (ai là ai, vì sao, chuyện gì vừa xảy ra); vắn tắt quá là lỗi, lê thê cũng là lỗi. Cảnh hành động/đánh nhau làm thành khối đặc sắc (chuẩn bị – ra đòn – va chạm – dư âm, nhiều góc, quay chậm khoảnh khắc đinh).
1c. **Càng làm càng đẹp** (chủ dự án 02/01/2027): tập sau phải đẹp, hoàn thiện hơn tập trước. Nhân vật có thể anime, nhưng phối cảnh/ quay/ dựng phải điện ảnh 3D — KHÔNG lối mòn truyện tranh (khung phẳng chính diện, dàn hàng ngang, nền phông). Màu có tương phản, tách nóng-lạnh, sáng-tối; không đồng điệu hoá. Tư thế tự nhiên, hiệu ứng đẹp. Phiên phim-my-thuat sở hữu phần đồ hoạ engine (ánh sáng, hậu kỳ, máy quay, tư thế, hiệu ứng); phim-3d viết shot dùng thư viện đó.
2. **Tiên hiệp đúng chất** khi đánh: pháp quyết, phi kiếm, kiếm quang, linh lực toả màu, pháp trận, đạp không, tàn ảnh, linh áp làm áo tóc bay — không đấm đá võ thường.
3. **Làm đến đâu dựng đến đó**: cảnh cần gì mới làm; tái dùng code/hành động/hiệu ứng đã có trước khi viết mới. Hướng đối tượng: NhanVat / HanhDong / BoiCanh / MayQuay / HieuUng dùng lại được; sửa cảnh = sửa mô tả cảnh, không viết lại code.
4. **Thử nhỏ trước**: 1 shot / vài khung (`--only`) → tự xem ảnh khung → rồi mới render dài. Không gửi chủ dự án thứ chưa tự xem.
5. **Miễn phí 100%**: không tiêu tiền, không đăng ký tài khoản (không Mixamo). Tư liệu tải về chỉ nhận giấy phép cho thương mại (CC0/CC-BY/VRM cho phép), trích giấy phép vào `GIAY-PHEP.md`; tệp tải để trong `tai-ve/`, không chạy script lạ.
5a. **Render 2 bước** (Mac): mọi vòng review/sửa lỗi dùng nháp 480p/360p (`--w 854 --h 480`); sửa xong HẾT mới render 1080p bản nét một lần cuối. Cache shot tách theo độ phân giải.
5b. **Gọn nhẹ**: video thành phẩm → GitHub Releases tag `phim-moi-nhat` (`gh release upload ... --clobber`), KHÔNG commit mp4; `.vroid` chỉ ở Mac; `.vrm` texture 1024; bản mới thay bản cũ thì xoá bản cũ (giọng, shot, ảnh thử, khung render). Không để rác.
6. **Không commit**: `tool-gemini/ho-so-chrome/` (phiên đăng nhập), token/khoá, `node_modules/`, thư mục khung render, log. Thành phẩm `.mp4`, `.vrm`, mã nguồn, tài liệu thì commit.
7. **Xong việc**: `git add -A && git commit -m "<việc>" && git push` (nếu máy đã đăng nhập gh), rồi gửi kết quả: `node C:\Users\Administrator\claude-tele-2\send-doc.mjs "<chú thích>" <tệp>`.
8. **Điều phối (phiên Telegram)**: không làm việc nặng; giao phiên thợ bằng `C:\Users\Administrator\claude-tele\chay-phien.ps1 -Name phim-<tên> ...`. Phiên đã có `.id` thì gọi thẳng lại (tự chờ lượt). SAU KHI GIAO PHẢI KIỂM có tiến trình `claude -p` chạy đề bài đó — không tin "queued". Mỗi đề bài phải trích dẫn skill này.
9. **Làm theo MẪU (hướng đối tượng) cho mọi thứ lặp lại**: nhân vật = mẫu gốc (VRoid `thu-3d/nhan-vat/mau/`) + đổi tóc/áo/mặt; biến thể (áo rách, áo đệ tử) = copy nhân vật gốc; bối cảnh = mẫu + đổi đồ vật/giờ; shot = mẫu shot + đổi nhân vật/thoại; hành động/hiệu ứng viết một lần dùng mọi nơi. Lần đầu lâu, lần sau vài phút. Trước khi tạo mới luôn tìm mẫu gần nhất.
10. **Tự quyết, không đánh dấu (?)**: chỗ truyện không tả / chưa rõ (ngoại hình, tính cách, giọng, thoại, phong cách) thì tự thiết kế cho đẹp, hợp tiên hiệp, nhất quán rồi làm luôn — không ghi "(?)", không hỏi lại. Quần chúng: 1 mẫu, nhân bản bằng đổi màu/tỉ lệ.
11. Chủ dự án chỉ nêu VÍ DỤ; Claude chịu trách nhiệm nội dung và tự quyết chuyên môn. Chỉ hỏi khi đụng tiền, tài khoản, hoặc đổi hướng lớn.

## Tiêu chí review thẩm mỹ (chủ dự án yêu cầu 02/01/2027 — Mac và mọi phiên dùng chung)
Review kỹ thuật (xuyên, lơ lửng, khung trống, cháy sáng) CHƯA ĐỦ. Mỗi tập nháp phải chấm thêm 13 tiêu chí, mỗi tiêu chí 1–5 điểm (xem tờ ảnh tổng: `ffmpeg -i tap-NN-nhap.mp4 -vf "fps=1/10,scale=320:-2,tile=6x6" -frames:v 1 to.jpg`, chạy ưu tiên thấp). **Không đạt ≥ 3 ở MỌI tiêu chí thì không render bản nét** — sửa bối cảnh/ engine/ shot trước.

| # | Tiêu chí | 1–2 điểm (phải sửa) | 3 điểm (đạt) | 4–5 điểm (đẹp) |
|---|---|---|---|---|
| 1 | Bối cảnh có chiều sâu | mặt phẳng trơn, nền trống, một lớp | có tiền/ trung/ hậu cảnh, có chất liệu | nhiều tầng, chất liệu đá/ gỗ/ vải rõ, chi tiết đời sống |
| 2 | Ánh sáng có chủ đích | phẳng đều, cháy trắng, tối mù | có nguồn sáng rõ, có bóng | ánh sáng kể chuyện: tia sáng, viền sáng, tương phản ấm/ lạnh |
| 3 | Đạo cụ có hình khối | que/ tấm/ khối trơn (xương như que, thư là giấy trắng) | nhận ra vật | có chi tiết thật (khớp xương, chữ + nếp gấp, men bát…) |
| 4 | Nhân vật diễn | đứng đơ, không nhìn nhau | có tư thế, nhìn đúng người | cử chỉ theo thoại, biểu cảm, phản ứng |
| 5 | Bố cục khung | chủ thể lệch/ cắt đầu, khung trống, nhìn thẳng mặt thú | chủ thể rõ | quy tắc 1/3, có điểm nhấn, khoảng thở, tiền cảnh che khung |
| 6 | Màu sắc thống nhất theo cảm xúc | một màu gắt (đỏ rực, xám chết) suốt cảnh | hợp giờ/ nơi | bảng màu có chủ đích theo cảm xúc, chuyển màu theo nhịp truyện |
| 7 | Hiệu ứng không khí | sương cháy trắng che mặt, không có gì | có bụi/ sương/ khói vừa phải | không khí làm cảnh sống (bụi trong tia sáng, lá bay, hơi thở) |
| 8 | Nhịp cắt | một cú máy kéo dài > 8 s khi có thoại dài, cắt giật | cắt theo câu thoại | đổi góc theo cảm xúc, có cận – trung – toàn |
| 9 | Phụ đề/ chữ | dài > 2 dòng, che mặt, lỗi chữ | ≤ 2 dòng, dễ đọc | chú thích tên/ mốc thời gian gọn, đẹp |
| 10 | Tương phản màu (02/01) | cả khung một tông (toàn be/ nâu/ cam), nhân vật chìm vào nền | nhân vật tách nền bằng sáng-tối | tách nóng-lạnh rõ: nắng/ đèn ấm, bóng/ trời lạnh; điểm nhấn màu có chủ đích |
| 11 | Chiều sâu khung (02/01) | nền phông phẳng, mọi thứ cùng độ nét/ độ sáng, nhân vật dàn hàng ngang | có tiền/ trung/ hậu, người đứng chéo | tiền cảnh che mép, xoá phông cận cảnh, sương xa, người xếp tam giác theo chiều sâu |
| 12 | Ngôn ngữ máy quay điện ảnh (02/01) | khung chính diện ngang tầm mắt mọi cú, lối truyện tranh | đổi cỡ cảnh + góc theo nhịp | tiêu cự có chủ đích (24–35 toàn, 50 trung, 85–135 cận), OTS giữ trục 180°, góc thấp/ cao có lý do, máy chuyển động mượt có động cơ |
| 13 | Tư thế tự nhiên (02/01) | đứng nghiêm đơ, tay xuôi thẳng, không nhìn nhau | có trọng tâm, cử chỉ theo thoại | diễn bằng cả thân: dồn chân, tay theo vai/ tâm trạng (chắp sau lưng, bão quyền, chống cằm…), mắt nhìn đúng chỗ |

**MỐC CHẤT LƯỢNG MỚI (02/01/2027): `thu-3d/shot/mau-chuan/` m01–m04** (toàn cảnh núi tiên, đối thoại OTS chiều tà, cận đêm trăng, khối pháp thuật). Tập mới phải đạt mức này. Công cụ: hậu kỳ `engine/dienanh.js` (tự bật), kiểu máy `kieu` trong `may`, tư thế/ hiệu ứng mới — xem `thu-3d/ENGINE.md` mục ĐIỆN ẢNH. Viết shot mới: ưu tiên `kieu` (hai-nguoi/ ots/ can/ goc-thap/ toan-canh…) thay vì toạ độ máy tay, mỗi cảnh thoại ít nhất 1 toàn thiết lập + cặp OTS/ cận; không dàn nhân vật hàng ngang.

Ghi điểm + việc sửa theo shot vào `xuat/REVIEW-THAM-MY.md`. Tư liệu thêm chỉ dùng CC0/ CC-BY (ghi `thu-3d/GIAY-PHEP.md`). Chất liệu/ đạo cụ dùng lại: `thu-3d/engine/chatlieu.js` (vân đá, khối đá lồi lõm, nhũ đá, xương/ sọ/ lồng ngực, lá thư có chữ, tia sáng lọt khe).
