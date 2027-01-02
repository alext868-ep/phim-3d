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
- Âm thanh: **v2** (phim-am-thanh 02/01/2027) `am_tap2.py` + thư viện `am/` (tiếng động/ nền/ nhạc cổ phong tự tổng hợp, tự gắn theo hành động/ bối cảnh), bật bằng `"am_v2": true` trong tap.json — luật ở `am-thanh.md`. Giọng: edge-tts + bảng vai `kich-ban/GIONG-VAI.md` (âm sắc formant, cảm xúc `cam` từng câu).
- Nhân vật hiện có: `tai-ve/Seed-san.vrm` (VRM Public License 1.0, cho thương mại, **bắt buộc ghi công "Seed-san model by VirtualCast, Inc."** trong mô tả video — xem `GIAY-PHEP.md`). Nhân vật thật của phim (Vương Lâm, Cha, Mẹ, Chú Tư, Bác Cả, Vương Trác) sẽ do chủ dự án tạo bằng VRoid Studio → `.vrm` đặt vào `thu-3d/nhan-vat/`. Tờ mẫu 2D tham khảo ngoại hình: `nhan-vat/*.jpg`, mô tả `01-nhan-vat.md`.
- Nội dung: `00-tom-tat-chuong.md`, `02-tap01-kich-ban.md` (mạch truyện + thoại đã duyệt), `SO-TAY-DAO-DIEN.md` (luật máy quay/dàn cảnh/diễn xuất — áp dụng cho 3D), `DAN-CANH-TAP01.md`, `02-tap01-kich-ban-ky-thuat.md` (viết cho 2D; lấy ý dàn cảnh/thoại, bỏ phần kỹ thuật 2D).

## Tài liệu chuyên môn (đọc khi làm phần tương ứng)
- `sinh-vat.md` — **SINH VẬT/ THÚ TRIỆU HỒI**: tham khảo trước, mô hình thật có giấy phép (`tai_sinh_vat.py`), tự nặn khối là phương án cuối; đặc điểm rồng/ hổ/ phượng/ xà/ giao long/ kỳ lân/ quy.
- `canh-danh.md` — **HỆ THỐNG CẢNH ĐÁNH** (phim-canh-danh 02/01/2027): công thức `tran_dau()` 6 pha biến nhịp, luật cử động/ hiệu ứng/ máy/ âm, kiểm nhịp `kiem_nhip`. Mọi trận mới PHẢI dùng.
- `dien-anh.md` — cỡ cảnh/ ống kính, trục 180°, phủ cảnh thoại + cảnh đánh (4 nhịp, hit-stop), bố cục, nhịp dựng, J/L-cut.
- `tu-the.md` — tư thế đẹp, 12 nguyên lý hoạt hình, nhịp anime "đánh trên hai", tay kết ấn, nguồn mocap cho thương mại.
- `anh-sang.md` — ánh sáng toon kể chuyện, bóng đổ three.js (bias, hộp bóng), AO N8AO, thứ tự hậu kỳ.
- `vrm.md` — tham số MToon tường minh, lò xo tóc, biểu cảm, nhép miệng theo âm tiết tiếng Việt, VRMA.
- `kien-truc.md` — kiến trúc tông môn/ cung điện (02/01/2027): tỉ lệ cột/ mái/ bậc, màu ngói theo cấp bậc, bố cục trục + nhiều tầng sân; thư viện `engine/kientruc.js`. Tông môn KHÔNG dùng nhà vách đất `nha()`.
- `dien-xuat.md` — **DIỄN XUẤT ngoài cảnh đánh** (phim-dien-xuat 02/01/2027): luật viết shot để `engine/dienxuat.js` tự diễn (không ghi `nhin`, `huong: "nv:…"`, tay để trống khi thoại dài, `cam` theo câu, `nghi` độc thoại), hồ sơ tính cách, hành động đời thường, **mốc chấm mặt 4** (a–f) cho phim-review, soát `shot/soat_dien_xuat.py`.
- `am-thanh.md` — đạo diễn âm thanh: giọng phân vai + cảm xúc, foley tự động, nền, nhạc chủ đề, trộn stereo/ vang/ ducking, mốc chấm mặt 12.
- `hau-ky.md` — ghép ffmpeg an toàn, CRF, chuẩn âm -14 LUFS, kiểm khung lạc (Mac).
- `dung-phim.md` — công thức DỰNG (phim-dung-phim): độ dài cú theo loại cảnh, phá đều, phản ứng/ insert, J/L-cut, thiết lập, chuyển cảnh có ý, đường cong tập, móc câu + thẻ tiêu đề/ "Tập sau", mốc chấm mặt 10. Đo: `node thu-3d/dungphim.mjs tap-NN`.
- Đề xuất engine chờ tích hợp: `thu-3d/de-xuat/README.md`. Tóm tắt nghiên cứu nguồn: `xuat/NGHIEN-CUU.md`.

## ĐÍCH 6–7/10 (chủ dự án 02/01/2027)
So với phim gốc Tencent Tiên Nghịch = 10, đích của mình là 6–7/10 (thang review v2: mọi mặt ≥ 4/5). Đẩy tối đa bằng đồ miễn phí; khi chạm trần (nâng tiếp không tăng điểm) thì điều phối báo chủ dự án để tính tiếp (AI video/ GPU).

## QUY TRÌNH CUỐN CHIẾU (thay luật render lại)
Tập cũ xong là gác, KHÔNG render lại. Tập N xong → rút kinh nghiệm (xuat/KINH-NGHIEM-TAP-NN.md) → áp mọi cải tiến vào engine/ công thức → tập N+1 → lặp lại. Mọi chỗ khác trong tài liệu nói 'render lại toàn bộ/ tập cũ' coi như BỎ.

**TƯƠNG THÍCH NGƯỢC (để sau này render lại hàng loạt chỉ tốn thời gian máy):** mọi nâng cấp engine phải tự áp được cho shot cũ (thư viện/ mặc định chung, tự suy từ giong.json + cảm xúc), KHÔNG phá định dạng shot cũ. Khi đổi định dạng phải kèm script nâng cấp tự động shot cũ. Tới mốc (vd Tập 100) chủ dự án quyết thì render lại Tập 1→N bằng engine mới nhất.

## ƯU TIÊN TẬP MỚI
Render/ viết shot: tập mới trước; tập cũ chỉ xen kẽ (≤ 1 cũ / 2 mới) và khi engine đổi lớn.

## Luật làm việc
0. **MÁY CHỦ WINDOWS KHÔNG RENDER** (chủ dự án 01/01/2027: render làm máy đơ, gọi điều phối trên Telegram không trả lời được). Render, ghép video, trộn âm = việc của Mac. Máy chủ chỉ làm việc tốn token: viết shot/kịch bản/engine/tài liệu, giọng edge-tts. Cần xem thử thì tối đa vài khung 640x360, chạy ưu tiên thấp (`start /low` hoặc `Start-Process -Priority BelowNormal`/ đặt PriorityClass Idle), không song song.
1. **Máy quay mặc định đứng yên**; chỉ chuyển động khi có lý do. Đổi nhịp bằng cắt cỡ cảnh/góc, không zoom/lia vô nghĩa. Nhân vật luôn có nhịp sống (thở, chớp mắt), người nghe phải phản ứng.
1a. **TRUNG THÀNH NGUYÊN TÁC** (lý do dự án tồn tại — bản phim Tencent bỏ nguyên tác nhiều nên chủ dự án làm lại): giữ đủ tình tiết, thoại quan trọng, nội tâm, thứ tự sự kiện của truyện. KHÔNG cắt/ gộp/ bịa để vừa thời lượng. Không dồn nén: mỗi tình tiết có đủ thời gian để người xem hiểu. Số phút đi theo nội dung, không bao giờ lấy số phút làm tiêu chuẩn. Chỉn chu hơn nhanh; làm ra công thức/ mẫu để về sau nhanh. **Nguồn chuẩn tình tiết = BẢN CŨ của tác giả** (chủ dự án chốt 02/01/2027 — bản các bản dịch Việt dựa theo, khán giả Việt quen): bản gốc Trung bản cũ nếu tìm được, không thì **đa số bản dịch Việt (≥ 2 trang)**; Khởi Điểm hiện tại (bản sửa) chỉ tham khảo/ điền chỗ bản Việt thiếu mà không mâu thuẫn bản cũ. Chi tiết: `nguyen-tac.md`.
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

## Tiêu chí review thẩm mỹ — THANG v2 (chủ dự án 02/01/2027: "nâng tiêu chuẩn để mọi người vào xem và theo dõi")
**MỐC CHẤT LƯỢNG ĐÃ DUYỆT (03/01/2027): shot mẫu chuẩn m01–m04** (`thu-3d/shot/mau-chuan/`, bản nháp `mau-chuan-nhap.mp4` 39 s — chủ dự án "Oke"). Mọi tập mới phải đạt ít nhất mẫu chuẩn ở ánh sáng, máy, cầm nắm, đồ đeo, vải; chấm tập = so từng mặt với mẫu chuẩn (kém hơn mẫu = tối đa 3). Thang đo lớn của chủ dự án: mẫu hiện ~1/10 so với Tiên Nghịch gốc (đích 3–4 rồi 6–7, kế hoạch `xuat/BUOC-NHAY-LON.md`).
Chuẩn so sánh: **khán giả YouTube xem donghua tiên hiệp 3D**. Điểm 3 = "người làm xem được", CHƯA đủ cho khán giả. **Đích: ≥ 4 ở MỌI mặt** (4 = khán giả không thấy gì gợn mắt). Chấm theo tập, ghi ví dụ shot/ giây; mặt nào thấp nhất quyết định việc sửa trước. Mọi phiên (review, Mac, my-thuat, 3d) dùng chung bảng này. Xem tờ khung: `ffmpeg -i tap.mp4 -vf "fps=1/6,scale=480:-2,tile=4x4" k-%02d.jpg` (ưu tiên thấp).

| # | Mặt | 2 (phải sửa) | 3 (người làm xem được) | 4 (khán giả không gợn — ĐÍCH) | 5 (ngang donghua tốt) |
|---|---|---|---|---|---|
| 1 | Nguyên tác & dễ hiểu | bỏ/ đảo tình tiết, người mới không theo được | đủ tình tiết, có dẫn truyện/ chú thích | người chưa đọc truyện hiểu ai, vì sao, chuyện gì; nội tâm rõ; không lê thê | kể có nhịp, cài đặt – trả ý, đoạn cao trào được dồn nén đúng chỗ |
| 2 | Nhân vật | sai giai đoạn/ đổi mặt giữa tập, mặt cháy trắng, quần chúng nhân bản | mặt đúng vai, đồng nhất, biểu cảm cơ bản | biểu cảm theo câu thoại (giận, đau, cười khẩy…), mắt có hồn, quần chúng khác mặt | vi biểu cảm (mí, mày, môi), dáng/ khí chất riêng từng vai |
| 3 | Cầm nắm & tay | đồ lơ lửng cạnh tay, xuyên, sai hướng | đồ dính tay đúng hướng | ngón ôm đúng kiểu đồ (nắm/ kẹp/ đỡ), tay đổi tư thế khi nhấc/ đặt, không xuyên, mắt nhìn theo đồ | đồ có trọng lượng (vai/ khuỷu chùng), tay kia hỗ trợ tự nhiên, không lỗi nào cả tập |
| 4 | Tư thế, diễn, đi lại | đứng/ ngồi đơ > 5 s nhiều lần, trượt chân, tay xuôi thẳng | có trọng tâm, cử chỉ cơ bản nhưng lặp, đôi chỗ đơ | diễn bằng cả thân theo cảm xúc, người nghe phản ứng, đi/ chạy không trượt, chuyển tư thế mượt | diễn xuất có nhịp anime (đánh trên hai, giữ dáng), không tư thế nào lặp lộ |
| 5 | Vải áo, tóc | xuyên thân, cứng như ống, giật | tà/ tóc đung đưa, ít xuyên | tay áo/ tà/ tóc theo chuyển động + gió, không xuyên ở cận | vải có trọng lượng, linh áp làm áo tóc bay có chủ đích |
| 6 | Bối cảnh | nền trơn, khối nguyên thuỷ lộ rõ (chóp, hộp, bụi khối to), lặp | đủ đồ, có tầng, nhưng low-poly/ lặp nhận ra | chi tiết đời sống + chất liệu, nhiều tầng sâu, không vật nào "giả" ở cỡ cảnh đang dùng | nơi chốn có bản sắc riêng, nhìn là nhớ |
| 7 | Ánh sáng | phẳng đều, cháy trắng, tối mù | có nguồn sáng, có bóng | ánh sáng kể chuyện (hướng, viền, ấm/ lạnh) ở mọi cảnh, mặt luôn đọc được | ánh sáng đổi theo cảm xúc/ thời gian trong cảnh |
| 8 | Màu & tương phản | một tông xám/ be/ đỏ suốt cảnh | hợp giờ/ nơi, nhân vật tách nền | bảng màu có chủ đích, tách nóng–lạnh, điểm nhấn màu | màu dẫn cảm xúc theo mạch tập |
| 9 | Máy quay & bố cục | chính diện ngang mắt mọi cú, cắt đầu, khung trống, lối truyện tranh | đổi cỡ cảnh + góc theo nhịp | ngôn ngữ điện ảnh: 1/3, tiền cảnh, OTS giữ trục, góc thấp/ cao có lý do, máy chạy có động cơ | cú máy đáng nhớ (theo kiếm, xoáy quanh đòn, lộ cảnh) |
| 10 | Nhịp dựng & chuyển cảnh | một góc > 8 s khi thoại, hội thoại dài toàn cận, cắt giật | cắt theo câu thoại, 3–6 s/shot | đổi nhịp theo cảm xúc, J/L-cut, chuyển cảnh có ý, không đoạn nào dài lê | nhịp tạo hồi hộp/ dư âm rõ |
| 11 | FX tiên hiệp & đánh (luật: `canh-danh.md`) | đấm đá võ thường, FX che mặt/ phủ trắng khung, pháp bảo tấm dẹt; **nhịp đều** (shot đánh dài bằng nhau ~4 s, một góc tĩnh, quay chậm tràn lan), đứng im ra chiêu | có pháp thuật, màu linh lực, có va chạm loé + rung; có ít nhất một cú < 1 s | **nhịp có dồn/ nghỉ rõ** (dạo đầu dài – dồn dập 0,3–0,8 s – khựng – đại chiêu – dư âm), **không 2 cú liền cùng độ dài/ cỡ/ góc** (`kiem_nhip` không lỗi), **mỗi đòn có chuẩn bị – va chạm – dư âm** (hit-stop 2–4 khung, người nhận bật lùi/ trượt bụi), tiếng va chạm nặng/ nhẹ khác nhau | khối đánh đặc sắc: speed ramp ở khoảnh khắc đinh, khoảng lặng trước đòn quyết định, đại chiêu tụ lực có âm dâng + đổi màu khung, toàn cảnh thấy quy mô vụ nổ, linh áp lên môi trường (bụi, nứt đất, tóc áo) |
| 12 | Giọng, tiếng, nhạc | giọng máy đều đều, sai vai, quá nhỏ/ vỡ | đúng giới/ tuổi, chuẩn −14 LUFS | giọng phân biệt vai + có cảm xúc (giận, sợ, thì thầm), tiếng động khớp hành động, nhạc theo cảnh | diễn giọng tốt, thiết kế âm làm cảnh lớn lên |
| 13 | Phụ đề & chữ | > 2 dòng, che mặt, lỗi chữ | ≤ 2 dòng, dễ đọc | chú thích tên/ chiêu/ địa danh gọn đẹp, không đè mặt, khớp giọng | chữ thiết kế theo phong cách phim |
| 14 | Lỗi kỹ thuật | khung trống/ đen, lơ lửng, nhấp nháy, máy trong vật, lẫn shot cũ–mới | lỗi lẻ tẻ | không lỗi nào khán giả nhận ra cả tập | — |
| 15 | **Đồ đeo** (kiếm hông, túi trữ vật, hồ lô, ngọc bội, hộp/ kiếm lưng, vòng tay, túi gấm…) | thiếu đồ truyện có, che khung, xuyên thân, sai chỗ | có đúng đồ, đúng chỗ khi đứng | đúng vị trí theo giải phẫu + trang phục, lắc theo người, không xuyên khi đi/ chạy/ ngồi, rút/ cất chuyển tay mượt | đồ đeo kể chuyện (lộ ra đúng lúc, phát sáng khi dùng) |
| 16 | **Chất lượng hình tổng thể** (so bản Tiên Nghịch gốc Tencent) | toon phẳng 2 cấp, khối low-poly màu trơn, không vân, không bóng mềm | da/ tóc có bóng mềm, vài vật liệu có vân, ánh sáng có hướng | đổ bóng bán tả thực (da tán xạ, tóc ánh sợi), vật liệu có vân + normal (đá, gỗ, vải, ngói), bóng mềm + AO, khí quyển — người xem không thấy "đồ hoạ game rẻ" | ngang bản gốc |

**Mặt 16 (thêm 02/01/2027 18:30)**: chủ dự án chấm nháp T49 **1/10 so với bản gốc Tencent** — khoảng lệch nằm ở chất lượng hình tổng thể, trước đây bị rải vào mặt 2/6/7 nên điểm 15 mặt (~3.2) cao hơn cảm nhận. Mặt 16 chấm chặt theo bản gốc; kế hoạch nâng: `xuat/BUOC-NHAY-LON.md`.

**Luật render (thang v2):** không render bản nét nếu có mặt < 3; tập mới phải ≥ 3 mọi mặt và có ít nhất một nửa số mặt ≥ 4. Thang cũ 13 tiêu chí (trước 02/01 chiều) bỏ; điểm cũ không so trực tiếp với thang v2.

**MỐC CHẤT LƯỢNG MỚI (02/01/2027): `thu-3d/shot/mau-chuan/` m01–m04** (toàn cảnh núi tiên, đối thoại OTS chiều tà, cận đêm trăng, khối pháp thuật). Tập mới phải đạt mức này. Công cụ: hậu kỳ `engine/dienanh.js` (tự bật), kiểu máy `kieu` trong `may`, tư thế/ hiệu ứng mới — xem `thu-3d/ENGINE.md` mục ĐIỆN ẢNH. Viết shot mới: ưu tiên `kieu` (hai-nguoi/ ots/ can/ goc-thap/ toan-canh…) thay vì toạ độ máy tay, mỗi cảnh thoại ít nhất 1 toàn thiết lập + cặp OTS/ cận; không dàn nhân vật hàng ngang.

Ghi điểm + việc sửa theo shot vào `xuat/REVIEW-VONG-NN.md` (phim-review) và `xuat/BACKLOG-CAI-TIEN.md`. Tư liệu thêm chỉ dùng CC0/ CC-BY (ghi `thu-3d/GIAY-PHEP.md`). Chất liệu/ đạo cụ dùng lại: `thu-3d/engine/chatlieu.js` (vân đá, khối đá lồi lõm, nhũ đá, xương/ sọ/ lồng ngực, lá thư có chữ, tia sáng lọt khe).
