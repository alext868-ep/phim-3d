## 🔁 QUY TRÌNH CUỐN CHIẾU (chủ dự án chốt 02/01/2027 — thay mọi luật render lại cũ)
- TẬP CŨ ĐÃ XONG THÌ GÁC LẠI, KHÔNG BAO GIỜ RENDER LẠI. Bỏ hết các mục "RENDER LẠI", "render lại toàn bộ vN", "Mac render lại tap-NN" còn treo.
- Vòng lặp: làm xong tập N (nháp → soát → nét) → phim-review rút kinh nghiệm TỪ TẬP N (xuat/KINH-NGHIEM-TAP-NN.md: cái gì chưa tốt, cải tiến gì) → các phiên áp MỌI cải tiến vào engine/ công thức → dùng cho tập N+1 → tập N+1 xong lại rút kinh nghiệm cho N+2… Mỗi tập phải tốt hơn tập trước.
- Cải tiến engine chỉ cần có trước khi tập kế tiếp render; không chờ, không quay lại.

## 🆕 ƯU TIÊN TẬP MỚI (chủ dự án 02/01/2027: "sao không làm tập mới mà cứ làm tập cũ hoài")
- Thứ tự render: TẬP MỚI trước (tập cao nhất đã SẴN shot + giọng mà chưa có nháp → nháp → soát → nét). Render lại tập cũ chỉ xen kẽ: tối đa 1 tập cũ sau mỗi 2 tập mới, và chỉ khi engine có thay đổi LỚN (phiên bản vN) — sửa lặt vặt thì gom, không render lại ngay.
- Máy chủ: phim-3d ưu tiên viết shot + giọng tập mới (52→59…) trước khi vá shot tập cũ; phim-kb được viết tiếp khi khâu shot theo kịp (giữ khoảng cách ≤ 8 tập).

## 💸 (TẠM HOÃN) Script mac_tu_chay.sh — chủ dự án chưa dùng; GIỮ NGUYÊN cách làm hiện tại (Claude-Mac render + tự review) tới hết đêm 02/01/2027.

## ⚔️ CẢNH ĐÁNH MỚI — RENDER NHÁP ĐOẠN MẪU TRƯỚC (phim-canh-danh 02/01/2027) — ƯU TIÊN
Chủ dự án: "đánh nhau tệ, nhịp đều chối tỉ". Hệ mới: `shot/tran_dau.py` + `engine/trandau.js` (luật `.claude/skills/phim-3d/canh-danh.md`).
1. `node opengame_tai.mjs` (nếu chưa có clip) → `node dung_tap.mjs mau-canh-danh --w 854 --h 480` → Releases `mau-canh-danh-nhap.mp4`; soát theo `xuat/TIEN-DO.md` mục CẢNH ĐÁNH MỚI (máy không chui vào người, khoảnh khắc nổ không trắng xoá, clip có chuẩn bị rồi bật, người bị hất đáp trên đài, có khoảng lặng trước đòn khựng).
1b. **Mẫu mới chờ render nháp (03/01/2027, ưu tiên theo thứ tự)**: `node dung_tap.mjs tran-t24 --w 854 --h 480` (khối đánh Tập 24 viết lại đúng nguyên tác, 81 s, có giọng) · `mau-canh-danh` (lượt 6: hết người che khung, đòn khựng trúng người rõ) · `mau-an-quyet` (ấn quyết, 14 s). Lên Releases `*-nhap.mp4`; đã ghi cả vào `xuat/HANG-RENDER.txt`.
2. Từ nay mọi tập render lại tự có khựng/ tiếng va theo lực/ cắt theo va chạm ở shot đánh cũ (engine tự nâng) — soát mặt 11 trên nháp, lỗi ghi `kiem/`.

## 🦴 NÂNG KHUNG XƯƠNG & BIỂU CẢM (chủ dự án 02/01/2027) — làm bằng script trên .vrm (gon_vrm.py hoặc script mới), Vương Lâm trước rồi nhân vật chính
Hiện Vương Lâm: 54 khớp người (24 thân + 30 ngón), 95 xương lắc (tóc/vạt), 127 xương tổng, 14 biểu cảm, KHÔNG có hàm.
1. Thêm chuỗi xương lắc cho TAY ÁO + tà áo rộng (spring bone 2–4 đốt, trọng lực, collider cánh tay/cẳng tay/đùi) → tay áo đung đưa, không xuyên.
2. Thêm xương xoay (twist) cẳng tay + cánh tay theo VRMC_node_constraint (mẫu: thu-3d/tai-ve/VRM1_Constraint_Twist_Sample.vrm) → hết xoắn giấy gói kẹo khi vặn cổ tay.
3. Thêm ~10 biểu cảm riêng (morph/ blendshape tuỳ chỉnh): nhiu-may, nghien-rang, cuoi-khay, lanh-lung, dau-don, tro-mat, tho-doc, ha-mieng-rong (thay xương hàm khi gầm/hét), mim-cuoi-nhe, nhin-xeo. Ghi tên vào thu-3d/nhan-vat/mau/DANH-MUC-MAU.md để engine dùng.
4. Kiểm trong engine (vài khung nháp): tay áo lắc, vặn tay không xoắn, biểu cảm mới chạy. Rồi áp cho mọi nhân vật chính + mẫu gốc (để nhân vật sau tự có).
5. Ghi mục "## Mac" TIEN-DO + backlog XONG; đánh dấu tập cần render lại.

## 🧑‍🎨 TỐI ƯU NHÂN VẬT QUA TỪNG TẬP (chủ dự án 02/01/2027) — NHẤT LÀ VƯƠNG LÂM
Mỗi lô tập mới, nhân vật phải đẹp hơn lô trước. Ưu tiên Vương Lâm (xuất hiện nhiều nhất), rồi nhân vật chính của lô sắp render:
- Mặt: tỉ lệ, mắt (tròng, ánh sáng mắt, lông mi), lông mày, miệng; biểu cảm đủ bộ (vui, buồn, giận, kinh ngạc, quyết tâm, đau đớn, lạnh lùng) có độ sâu — không mặt đơ.
- Tóc: nhiều lớp, có độ rối tự nhiên, xương lắc tóc/đuôi ngựa mượt; không xuyên cổ/vai.
- Da & chất liệu: đổ bóng toon 2 tầng + viền (MToon: shade color, rim, outline) hợp ánh sáng điện ảnh mới của phim-my-thuat; vải có texture (vải thô/lụa), nếp áo, thắt lưng chi tiết.
- Đúng giai đoạn truyện: Vương Lâm lớn dần, gầy/rắn hơn sau tu luyện, áo đổi theo thân phận (ký danh xám → đệ tử …), vết thương/ bẩn khi truyện tả. Tạo biến thể theo giai đoạn (vd vuong-lam-16t, vuong-lam-ao-de-tu…) khi kịch bản cần.
- Sau mỗi lần nâng cấp: xuất .vrm (chạy gon_vrm.py), ảnh so sánh trước/sau <mã>-xem.jpg, ghi mục "## Mac" TIEN-DO, và đánh dấu shot cần render lại (nháp) ở các tập CHƯA render bản nét; tập đã có bản nét thì để đợt nâng cấp lại sau.

## 🔊 ÂM THANH v2 (phim-am-thanh 02/01/2027): LÀM TRƯỚC đợt RENDER LẠI TOÀN BỘ
Luật: `.claude/skills/phim-3d/am-thanh.md`. Chẩn đoán: `xuat/CHAN-DOAN-AM-THANH.md`. Mac chỉ cần numpy (không thêm thư viện).
1. **Đoạn mẫu 65 s** `shot/mau-am/` (trích tập 25 s47–s60: trưởng lão đối thoại → hoảng loạn → giao đấu bùa nổ, linh bảo). Giọng v2 đã tạo sẵn trên máy chủ.
   `git pull && cd thu-3d && node dung_tap.mjs mau-am --w 854 --h 480` (engine tự gọi `am_tap.py` → `am_tap2.py` vì `tap.json` có `am_v2`).
   Nghe bằng tai nghe, so với đoạn cùng chỗ trong `tap-25.mp4`. Soát theo mặt 12 (mốc 4). Đo: `ffmpeg -i ../xuat/mau-am.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12` (I ≈ −14, Peak ≤ −1,5).
   Upload Releases `mau-am-nhap.mp4` (--clobber). Ghi nhận xét (to/nhỏ, tiếng nào lạ, nhạc có hợp không) vào `xuat/TIEN-DO.md` mục ÂM THANH v2. Máy chủ sẽ sửa thư viện rồi báo lại.
2. **Đạt** (chủ dự án hoặc Mac chấm mặt 12 ≥ 4) → mọi tập trong đợt RENDER LẠI TOÀN BỘ đều bật `am_v2`. Máy chủ (phim-am-thanh) bật cờ và tạo giọng v2 cho từng tập. Mac pull rồi render như thường. Chỉ cần trộn lại âm cho tập đã có hình: `python3 am_tap.py tap-NN`, rồi ghép lại (`dung_tap.mjs` tự bỏ qua shot không đổi).
3. (Tuỳ chọn) Thư viện tiếng động CC0 thật: `python3 am/tai_am.py` tải vào `thu-3d/am/kho/` (đã .gitignore). Có tệp `kho/<tên>.wav` thì bộ trộn dùng thay tiếng tổng hợp. Chỉ nhận CC0/CC-BY, ghi công vào GIAY-PHEP.md.

## 🎧 Tiếng thu thật CC0 (phim-am-thanh 03/01/2027) — tự động
`mac_tu_chay.sh` tự chạy `python3 thu-3d/am/tai_am.py` một lần (khi chưa có `thu-3d/am/kho/keng-va`). Lệnh này tải khoảng 190 MB, 26 gói CC0/ PD vào `thu-3d/am/kho/` (đã .gitignore, gắn sẵn vào Docker qua /p), giải nén ra khoảng 300 tệp: bước chân 8 nền, vải, kiếm ra vỏ/ chạm/ vút, va đập, nổ, đá vỡ, cửa, chén, giấy, và nền suối/ mưa/ chim/ dế/ lửa/ rừng. Bộ trộn tự dùng. Chạy tay: `python3 thu-3d/am/tai_am.py`.

## 🐳 Âm thanh trong Docker (phim-am-thanh 03/01/2027): Mac trộn âm trong `phim-render:1` (không có FluidSynth/ VieNeu) → nhạc tự soạn + giọng mới CHƯA chạy được
1. Dựng image âm thanh một lần: `docker build -t phim-render:am -f thu-3d/docker/Dockerfile.am thu-3d/docker` (thêm fluidsynth + vieneu + piper-tts + edge-tts vào phim-render:1).
2. Tải tư liệu ra ngoài repo:
   ```bash
   mkdir -p ~/tts-giong/sf2 ~/tts-giong/piper
   curl -L -o ~/tts-giong/sf2/GeneralUser-GS.sf2 https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main/GeneralUser-GS.sf2
   cd ~/tts-giong/piper && for f in vi_VN-vais1000-medium.onnx vi_VN-vais1000-medium.onnx.json; do curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/vi/vi_VN/vais1000/medium/$f; done
   ```
3. Xong hai bước trên thì `mac_tu_chay.sh` tự làm:
   - Có `phim-render:am` thì dùng nó để trộn (nhạc tự soạn thật). Gắn `~/tts-giong`, cache mô hình VieNeu ở volume `phim-hf`.
   - Tập có `"giong_moi": true` (hiện: **53, 54, 55**) mà giọng còn edge → tạo giọng VieNeu/ Piper trong Docker → xoá mp3 cũ → commit + push → rồi mới render.
   - Kiểm âm (`am/kiem_am.py`) chạy trong Docker trước khi upload. Máy không có ffmpeg thì BỎ QUA, không chặn nhầm.
4. Kiểm nhanh sau khi dựng image: `docker run --rm -v ~/tts-giong:/tts:ro phim-render:am sh -c "fluidsynth --version | head -1; python3 -c 'import vieneu, piper; print(1)'"`.

## 🎼 Nhạc tự soạn (phim-am-thanh 02/01/2027): cài FluidSynth + SoundFont trên Mac (ngoài repo)
1. Cài một lần: `brew install fluid-synth` (nếu không dùng Homebrew: `curl -Ls https://micro.mamba.pm/api/micromamba/osx-arm64/latest | tar -xvj bin/micromamba && ./bin/micromamba create -y -p ~/fs -c conda-forge fluidsynth`, rồi `export FLUIDSYNTH=~/fs/bin/fluidsynth`). SoundFont: `mkdir -p ~/tts-giong/sf2 && curl -L -o ~/tts-giong/sf2/GeneralUser-GS.sf2 https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main/GeneralUser-GS.sf2`.
2. `am/soan.py` tự tìm `fluidsynth` (PATH, /opt/homebrew/bin, $FLUIDSYNTH) và `~/tts-giong/sf2/GeneralUser-GS.sf2` ($SOUNDFONT). Mỗi tập chỉ mất vài chục giây CPU để phối nhạc.
3. **Làm lại mẫu âm:** `git pull && cd thu-3d && node dung_tap.mjs mau-am --w 854 --h 480` → upload `mau-am-nhap.mp4` (--clobber). Dòng log phải in `nhạc: …`, và trong `khung-mau-am/` phải có `nhac-*.wav`. Không có thì FluidSynth chưa cài được → báo TIEN-DO.

## 🎙️ Giọng mới (phim-am-thanh 02/01/2027): CHỦ DỰ ÁN ĐÃ ĐỒNG Ý, cài trên Mac (ngoài repo, không commit mô hình)
Bộ đọc: **VieNeu-TTS v3 Turbo** (Apache-2.0, 25 giọng có sẵn, thẻ mô hình cho phép nội dung kiếm tiền) cho các vai chính, và **Piper vi_VN-vais1000** (dữ liệu CC BY 4.0, giọng nữ) cho vai `nu`. Bảng vai: `kich-ban/GIONG-VAI.md`. Giấy phép: `thu-3d/GIAY-PHEP.md` mục "Giọng đọc mới".
1. Cài một lần:
   ```bash
   python3 -m venv ~/vieneu-venv && ~/vieneu-venv/bin/pip install vieneu          # chạy CPU/ONNX, không cần torch; lần đầu tự tải mô hình (~300 MB)
   python3 -m venv ~/tts-venv && ~/tts-venv/bin/pip install piper-tts
   mkdir -p ~/tts-giong/piper && cd ~/tts-giong/piper && for f in vi_VN-vais1000-medium.onnx vi_VN-vais1000-medium.onnx.json; do curl -LO https://huggingface.co/rhasspy/piper-voices/resolve/main/vi/vi_VN/vais1000/medium/$f; done
   ```
   (`thu-3d/am/tts_ngoai.py` tự tìm `~/vieneu-venv`, `~/tts-venv`, `~/tts-giong/piper`. Máy chưa cài thì tự lùi về edge-tts.)
2. **Tạo giọng cả tập là việc của Mac** (máy chủ: khoảng 20 giây/câu khi ưu tiên thấp, quá nặng cho cả tập). Với tập trong đợt RENDER LẠI TOÀN BỘ: đặt `"am_v2": true` trong `shot/tap-NN/tap.json` → `cd thu-3d && python3 giong.py tap-NN` (tạo theo lô, mỗi bộ đọc nạp một lần) → commit `giong/tap-NN/` + `shot/tap-NN/giong.json` → render như thường. Xoá mp3 cũ không còn trong giong.json.
3. Đoạn mẫu `mau-am` đã có giọng VieNeu (máy chủ tạo). Mac chỉ cần `node dung_tap.mjs mau-am --w 854 --h 480` (giong.json đổi → render lại 7 shot có thoại) → upload `mau-am-nhap.mp4` (--clobber).

## 🐢➡️🐇 RENDER 2 BƯỚC: NHÁP THẤP → DUYỆT → BẢN NÉT (chủ dự án yêu cầu 01/01/2027)
1. Lần đầu mỗi tập/ mỗi lần sửa: render NHÁP 480p (`--w 854 --h 480`, hoặc 640x360 nếu cần nhanh hơn) → `xuat/tap-NN-nhap.mp4`, KHÔNG phóng lên 1080 khi ghép bản nháp. Review + tự sửa trên bản nháp (theo mục TỰ REVIEW).
2. Mọi vòng review/ sửa lỗi (vòng 1, 2, 3…) đều dùng bản NHÁP nhẹ. Chỉ khi ĐÃ SỬA XONG HẾT lỗi (cả tập ổn) mới render BẢN NÉT 1080p một lần cuối → `xuat/tap-NN.mp4` → upload Releases (--clobber).
3. Cache khung/ clip shot phải tách theo độ phân giải (vd thư mục ra-854x480/ và ra-1920x1080/) để bản nháp không lẫn bản nét; sửa dung_tap.mjs nếu cần (pull trước, push ngay sau). Upload cả bản nháp lên Releases để chủ dự án xem nhanh.

## 🧹 GỌN NHẸ DUNG LƯỢNG (chủ dự án chốt 01/01/2027)
- **Video KHÔNG commit vào git nữa** (đã chặn trong .gitignore). Render xong: `gh release upload phim-moi-nhat xuat/tap-NN.mp4 --clobber -R alext868-ep/phim-3d` (bản mới ghi đè bản cũ). Xem/tải: https://github.com/alext868-ep/phim-3d/releases/tag/phim-moi-nhat. Bản tổng cũng upload như vậy. Sau lần pull này các tệp xuat/*.mp4 trên máy sẽ bị git gỡ khỏi theo dõi — bản gốc đã có trên Releases.
- **.vroid chỉ giữ trên Mac**: chép toàn bộ thu-3d/nhan-vat/**/*.vroid ra thư mục ngoài repo (vd ~/phim-vroid/) TRƯỚC, rồi `git rm --cached` các .vroid + thêm `thu-3d/nhan-vat/**/*.vroid` vào .gitignore, commit + push. Thỉnh thoảng nén ~/phim-vroid thành zip và `gh release upload phim-moi-nhat vroid-sao-luu.zip --clobber`.
- **.vrm nhẹ đi**: xuất lại mọi .vrm với giảm texture xuống 1024 (VRoid: Xuất → giảm kích thước texture / gộp atlas 1024), giữ giấy phép thương mại. Mục tiêu mỗi tệp ~4–5MB.
- Bản mới thay bản cũ thì xoá bản cũ (giọng, shot, ảnh thử), không để rác.
- Sắp tới máy chủ sẽ LÀM SẠCH LỊCH SỬ git một lần (xoá video/ tệp nặng cũ khỏi lịch sử, đẩy đè). Khi Mac xong việc đang dở: commit + push hết, tạo tệp `xuat/MAC-SAN-SANG-DON.txt`, push, rồi DỪNG git tới khi thấy trên GitHub có tệp `xuat/DA-DON-LICH-SU.txt`; khi đó chạy `git fetch && git reset --hard origin/main` (đã push hết nên không mất gì) rồi làm tiếp.

## 🎨 TỰ REVIEW THẨM MỸ (chủ dự án yêu cầu 02/01/2027)
Trước khi render BẢN NÉT, chấm bản nháp theo bảng "Tiêu chí review thẩm mỹ" trong `.claude/skills/phim-3d/SKILL.md` (9 tiêu chí × 1–5 điểm, xem tờ ảnh tổng 1 khung/10 s). Ghi điểm vào `xuat/REVIEW-THAM-MY.md` (mục "Mac chấm"). **Chưa đạt ≥ 3 ở MỌI tiêu chí thì KHÔNG render bản nét** — ghi shot + lỗi cho máy chủ sửa, hoặc tự sửa theo lớp `_mac.py` rồi render nháp lại.

## 🔁 RENDER KÈM TỰ REVIEW + TỰ SỬA (chủ dự án yêu cầu 01/01/2027)
Mac không chỉ render rồi báo lỗi: trong lúc render phải xem lại từng đoạn (trích khung/ xem nhanh). Đoạn nào lỗi hoặc chưa ổn (khung trống, xuyên người, lơ lửng, mặt cháy sáng, phụ đề dài, vải áo cứng, tóc xuyên, sai thứ tự, góc quay vô nghĩa…) thì TỰ SỬA luôn trong shot/engine (thu-3d/shot/tap-NN/, thu-3d/engine/, thu-3d/*.mjs|html) → render lại đúng shot đó (--chi sXX) → review lại → đến khi ổn mới ghép và push.
- Tập đang có tệp khoá của Mac (xuat/dang-render-tap-NN.txt) thì Mac được sửa shot của tập đó; máy chủ không đụng tập đang khoá.
- Sửa engine dùng chung: commit + push NGAY (commit nhỏ, ghi rõ sửa gì) để máy chủ pull về, tránh đè nhau; trước khi sửa engine thì git pull.
- Ghi 1 dòng tóm tắt đã sửa gì vào mục "## Mac" trong xuat/TIEN-DO.md.

## 🎬 RENDER TRÊN MAC (chủ dự án chốt) — MÁY CHỦ KHÔNG RENDER NỮA
Phân công: **máy chủ Windows** = việc tốn suy nghĩ/viết: kịch bản, shot (`thu-3d/shot/tap-NN/`), engine, giọng edge-tts (`thu-3d/giong/` + `shot/tap-NN/giong.json`). **Mac** = mọi việc xử lý nặng: **render + trộn âm (`am_tap.py`) + ghép từng tập + ghép tổng**.
Cài 1 lần (không Homebrew): Node.js LTS (.pkg ở nodejs.org); ffmpeg bản dựng sẵn (evermeet.cx/ffmpeg → `~/bin/ffmpeg`); python3 có sẵn + `pip3 install --user numpy` (am_tap.py cần numpy).
```bash
cd thu-3d && npm install && npx playwright install chromium
export FFMPEG=~/bin/ffmpeg
node dung_tap.mjs tap-NN --song 3        # render shot chưa có/đã đổi → trộn âm (am_tap.py) → ghép → xuat/tap-NN.mp4 (1080p, có thẻ ghi công)
node dung_tap.mjs tap-NN --chi s13a,s14 --lai --ghep   # chỉ render lại vài shot (theo xuat/CHO-NHAN-VAT.md) rồi ghép lại
node ghep_tong.mjs                        # khi đủ tap-01..06 → xuat/tien-nghich-chuong-1-10.mp4 + bản nén 720p
```
(Đọc `thu-3d/ENGINE.md`; tập nào sẵn ghi trong `xuat/TIEN-DO.md` dòng "SẴN ĐỂ MAC RENDER". Trên Mac render tự dùng GPU Metal; đặt `CPU=1` nếu lỗi đồ hoạ.)
Vòng lặp: git pull → tập "SẴN ĐỂ MAC RENDER" mà chưa có `xuat/tap-NN.mp4` (hoặc CHO-NHAN-VAT ghi cần render lại) → render → tự xem vài khung → commit `xuat/tap-NN.mp4` (>90MB thì nén lại; bản ghép tổng >90MB thì KHÔNG commit, chỉ gửi bản nén) → gửi chủ dự án → ghi 1 dòng vào `xuat/TIEN-DO.md` mục "Mac". Máy chủ không còn tạo tệp khoá `xuat/dang-render-tap-*.txt`.
Lưu ý: cả 6 tập là **bản dài 5–6 phút** (chủ dự án chốt); bản Tập 1 cũ 2'27" đã xoá — render Tập 1 mới từ đầu. Giọng do máy chủ làm sẵn (`giong/` + `giong.json`), Mac **không chạy `giong.py`**.

## 👘 VẢI ÁO (chủ dự án yêu cầu 01/01/2027)
Tà áo, vạt áo, tay áo phải cử động và rủ theo trọng lực. Khi rảnh giữa các lượt render: mở từng .vroid → cấu hình xương lắc (Bone/ lắc lư) cho tay áo, vạt áo, tà áo (trọng lực vừa, độ cứng thấp, có va chạm với đùi/tay) → xuất lại .vrm (giữ giấy phép thương mại). Chỗ vải to khó lắc đẹp thì CẮT NGẮN/ THU NHỎ vạt và tay áo. Ưu tiên nhân vật chính: vuong-lam-15t (+rach, +ao-xam), vuong-trac, cha, me, chu-tu, bac-ca. Xong nhân vật nào thì ghi vào xuat/CHO-NHAN-VAT.md để render lại shot có nhân vật đó.
**Máy chủ đã kiểm (01/01/2027):** mọi .vrm đều CÓ xương vạt áo `J_Sec_*CoatSkirt*` (trước/sau/hông, 3 tầng) nhưng xuất ra cứng (độ cứng 0.75, không trọng lực, không cản, không collider chân). Engine giờ TỰ chỉnh khi nạp: vạt mềm + nặng, có cản, collider đùi/ống chân/hông/mặt đất/mặt ghế, gió nền + gió giật theo hiệu ứng → **Mac KHÔNG cần chỉnh lắc vạt áo nữa.**
**Việc Mac cần làm thật:** TAY ÁO không có xương lắc (VRoid không gắn xương lắc cho tay áo được) → tay áo luôn cứng theo cánh tay. Vì vậy trong VRoid **thu gọn tay áo**: ống tay ôm vừa cánh tay, dài tới cổ tay, KHÔNG loe rộng/ rủ dài (tay áo rộng sẽ cứng như ống và xuyên thân khi khoanh/ chắp tay). Vạt áo giữ dài tới gối–bắp chân là được (đã lắc được). Nếu muốn tay áo lắc thật: thêm phụ kiện “tay áo rủ” dạng tóc (Hair/ Accessory có xương lắc) gắn ở cổ tay — làm thử cho vuong-lam-15t trước, đặt tên xương chứa chữ `Sleeve`, máy chủ sẽ chỉnh thông số.

## ⚡ LÀM THEO MẪU (hướng đối tượng — chủ dự án yêu cầu): nhân vật sau chỉ ~5 phút
Không tạo từ đầu mỗi nhân vật. Làm một lần bộ MẪU GỐC, sau đó mọi nhân vật = copy mẫu + sửa vài điểm.
1. Tạo trước các mẫu gốc (lưu `thu-3d/nhan-vat/mau/`):
   - `mau-nam-thieu-nien.vroid` (từ vuong-lam-15t: dáng gầy 15–17t), `mau-nam-trung-nien.vroid` (35–50t: vai rộng hơn, mặt già hơn), `mau-nam-gia.vroid` (60–90t), `mau-nu-thieu-nu.vroid`, `mau-nu-trung-nien.vroid`.
   - Cùng phong cách mặt/tô màu/khung xương/biểu cảm với vuong-lam-15t → cả bộ phim đồng nhất.
2. Thư viện bộ phận dùng lại (VRoid: lưu thành preset/ item tuỳ chỉnh, ghi danh sách vào `thu-3d/nhan-vat/mau/DANH-MUC-MAU.md`):
   - Tóc: đuôi ngựa thấp, búi củ tỏi, búi cao + quan, nửa buộc + mũ bạc, búi lỏng, tóc bạc dài; râu: lún phún, râu ngắn, râu dê, râu ba chòm, râu bạc dài, ria.
   - Áo: áo vải thô thường dân, hanfu lụa (đổi màu/hoa văn), áo đệ tử Hằng Nhạc trắng viền lam, áo ký danh xám, áo đệ tử vàng, áo bào trưởng lão, tạp dề, thắt lưng/đai.
   - Phụ kiện: trâm gỗ, quan ngọc/bạc, khăn buộc đầu, ngọc bội, gậy.
3. Nhân vật mới = mở mẫu gần nhất → Lưu thành `<mã>.vroid` → đổi tóc/áo/màu + chỉnh mặt vài thanh trượt (tuổi, mắt, lông mày) → xuất. Nhóm "biến thể từ …" trong danh sách dưới: copy thẳng nhân vật gốc đó.
4. Mọi lần xuất VRM: Giấy phép = ai cũng dùng được, **cho phép thương mại (doanh nghiệp)**, cho phép chỉnh sửa/phân phối lại. (vuong-lam-15t.vrm hiện đang đặt phi thương mại + cấm sửa → xuất lại, xem Ghi chú từ phim-3d cuối tệp.)

Ưu tiên từ trên xuống. KHÔNG đánh dấu (?) hay hỏi lại: chỗ nào chưa rõ thì tự quyết cho đẹp, hợp tiên hiệp rồi làm luôn. Quần chúng chỉ cần 1 mẫu.

## Chương 1
- [x] vuong-lam-15t — Vương Lâm 15 tuổi — nhan-vat/vuong-lam-15t-goc.jpg (Mac đã làm)
- [x] vuong-trac — Vương Trác 17 tuổi, đẹp trai kiêu ngạo, tóc dài nửa buộc mũ bạc nhỏ, áo lụa trắng thêu vàng nhạt, ngọc bội xanh — nhan-vat/vuong-trac-goc.jpg → `vuong-trac.vrm`/`.vroid`/`-xem.jpg`
- [x] cha — Vương Thiên Thuỷ ~40 tuổi, thợ mộc, mặt sạm nếp nhăn, râu lún phún, búi tóc đen điểm bạc, áo nâu xắn tay + tạp dề — nhan-vat/cha-vuong-thien-thuy-goc.jpg → `cha.vrm`/`.vroid`/`-xem.jpg`
- [x] me — mẹ ~38 tuổi hiền, búi thấp cài trâm gỗ, áo vải xanh nhạt (KHÔNG vá) + tạp dề — nhan-vat/me-goc.jpg → `me.vrm`/`.vroid`/`-xem.jpg`
- [x] chu-tu — Chú Tư ~35 tuổi tinh tráng, râu ngắn gọn, búi tóc + khăn buộc đầu xanh đậm, áo đi đường xanh đậm, thắt lưng da, ủng — nhan-vat/chu-tu-goc.jpg → `chu-tu.vrm`/`.vroid`/`-xem.jpg`
- [x] bac-ca — Bác Cả ~55 tuổi, mặt gầy, râu dê, mắt híp tính toán, mũ ngọc, áo lụa tím đậm viền vàng — nhan-vat/bac-ca-goc.jpg → `bac-ca.vrm`/`.vroid`/`-xem.jpg`
- [x] dan-lang — 1 dân làng nam + 1 dân làng nữ đơn giản (áo vải nâu) — quần chúng: CHỈ 1 mẫu mỗi giới, máy chủ tự đổi màu áo/tóc + tỉ lệ để ra nhiều người — tự thiết kế → `dan-lang-1.vrm`/`.vroid`/`-xem.jpg`, `dan-lang-2.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (dan-lang): -1 = nam, -2 = nữ.

## Chương 2–10
Mô tả chi tiết từng nhân vật: `kich-ban/nhan-vat-c1-10.md` (truyện tả ít → phần lớn là thiết kế riêng, giữ đúng chỗ truyện có tả). Chưa có tờ mẫu ảnh: làm thẳng theo mô tả. Sắp theo thứ tự xuất hiện (tập đầu tiên ghi trong ngoặc).
- [x] tam-to — (Tập 1, 4) Tam tổ thúc ~75 tuổi, bậc cao nhất họ Vương, tóc bạc trắng búi gọn trâm gỗ, râu bạc dài tới ngực, lưng hơi còng, chống gậy gỗ đầu rồng, áo dài nâu sẫm + áo khoác xám tro — tự thiết kế → `tam-to.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (tam-to): gậy đầu rồng không nằm trong .vrm, cần làm đạo cụ three.js gắn vào xương tay (rightHand); dáng còng chỉnh bằng tư thế xương sống.
- [x] vuong-hao — (Tập 2) Vương Hạo 15 tuổi, con chú Ba, da ngăm, mặt tròn "đầu hổ", mắt to láu lỉnh, lông mày rậm, tóc ngắn búi củ tỏi trên đỉnh buộc dây đỏ, áo vải vàng đất cộc tay + quần nâu, bụng áo độn phồng (giấu hộp ngọc) — tự thiết kế → `vuong-hao.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (vuong-hao): bụng áo phồng mới hơi nhẹ; cần phồng hơn thì gắn thêm hộp ngọc dưới áo lúc dựng cảnh.
- [x] truong-su-huynh — (Tập 2) Trương sư huynh (đệ tử Hằng Nhạc Phái họ Trương) ~22 tuổi, mặt lạnh góc cạnh, mày sắc, mắt hẹp sáng, tóc đen dài buộc cao đuôi ngựa + quan ngọc trắng nhỏ, áo đệ tử Hằng Nhạc trắng tay rộng viền xanh lam, đai lam, kiếm đeo lưng — tự thiết kế (mẫu áo đệ tử dùng chung) → `truong-su-huynh.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (truong-su-huynh): kiếm không nằm trong .vrm để còn rút ra được; gắn đạo cụ vào xương upperChest.
- [x] tam-su-huynh — (Tập 2) Tam sư huynh (người chủ trì tuyển chọn) ~45 tuổi, "tiên phong đạo cốt", mặt dài lạnh, râu ba chòm đen gọn, tóc búi cao cài trâm ngọc đen, áo bào ĐEN tay rộng viền bạc, đai bạc — tự thiết kế → `tam-su-huynh.vrm`/`.vroid`/`-xem.jpg`
- [x] thieu-nu-linh-can — (Tập 2) thiếu nữ 15 tuổi đạt linh căn, thanh tú, mắt to sáng, tóc đen hai búi nhỏ + tóc xoã lưng, dây buộc hồng, áo vải hồng phấn + váy trắng — tự thiết kế → `thieu-nu-linh-can.vrm`/`.vroid`/`-xem.jpg`
- [x] thi-sinh — (Tập 2–3) thí sinh quần chúng: dùng luôn dan-lang (KHÔNG cần làm thêm — máy chủ đổi màu) — tự thiết kế
  - Ghi chú Mac (thi-sinh): dùng lại dan-lang-1.vrm / dan-lang-2.vrm, không làm tệp riêng.
- [x] de-tu-hnp — (Tập 2–6) 1 đệ tử Hằng Nhạc quần chúng (nam), áo trắng viền lam như truong-su-huynh — chỉ 1 mẫu, máy chủ nhân bản — biến thể từ truong-su-huynh → `de-tu-hnp.vrm`/`.vroid`/`-xem.jpg`
- [x] trung-nien-mat-vang — (Tập 3) người trung niên mặt vàng như sáp ~50 tuổi, gầy, mắt buồn thương cảm, râu thưa, tóc búi lỏng dây vải, áo bào xám tro giản dị tay rộng — tự thiết kế → `trung-nien-mat-vang.vrm`/`.vroid`/`-xem.jpg`
- [x] nu-de-tu — (Tập 3) nữ đệ tử Hằng Nhạc ~25 tuổi (ký danh lâu năm, gốc võ), mặt lạnh rắn rỏi, tóc buộc cao gọn, áo trắng viền lam bó tay kiểu võ, xà cạp — biến thể từ de-tu-hnp → `nu-de-tu.vrm`/`.vroid`/`-xem.jpg`
- [x] thanh-nien-kiem-linh-cac — (Tập 3) thanh niên áo trắng coi Kiếm Linh Các ~24 tuổi, mặt trắng nhợt, mắt khinh người, tóc xoã buộc nửa, áo trắng tinh không viền, quạt/phất trần không cần — biến thể từ truong-su-huynh, đổi mặt + tóc → `thanh-nien-kiem-linh-cac.vrm`/`.vroid`/`-xem.jpg`
- [x] chu-sau — (Tập 4) Chú Sáu (em thứ sáu của Cha) ~35 tuổi, béo bụng phệ, mặt tròn đỏ, ria mép, mũ vải tròn, áo lụa nâu đỏ căng bụng — tự thiết kế → `chu-sau.vrm`/`.vroid`/`-xem.jpg`
- [x] ngu-thuc — (Tập 4) Ngũ thúc (chú thứ năm của Cha, bậc trên) ~60 tuổi, gầy, mắt híp nhỏ ti hí, râu dê bạc, mũ đen, áo dài xanh rêu — tự thiết kế → `ngu-thuc.vrm`/`.vroid`/`-xem.jpg`
- [x] tam-thuc — (Tập 4) Chú Ba (em thứ ba của Cha, cha Vương Hạo) ~38 tuổi, da ngăm, mặt tròn giống Vương Hạo, râu quai nón ngắn, khăn đầu nâu, áo vải vàng đất sang hơn — tự thiết kế → `tam-thuc.vrm`/`.vroid`/`-xem.jpg`
- [x] nu-quyen — (Tập 4) 1 phụ nữ họ hàng ~40 tuổi, búi cao cài trâm, áo lụa đỏ mận — chỉ 1 mẫu, máy chủ đổi màu áo ra nhiều người — tự thiết kế → `nu-quyen.vrm`/`.vroid`/`-xem.jpg`
- [x] vuong-lam-15t-rach — (Tập 3, 5, 6) biến thể Vương Lâm 15t: cùng mặt/tóc, áo xám nâu rách toạc thành dải, vết máu khô ở tay/gối/ống chân, tóc rối xoã bớt — biến thể từ vuong-lam-15t (chỉ đổi áo/texture) → `vuong-lam-15t-rach.vrm`/`.vroid`/`-xem.jpg`
- [x] ma-truong-lao — (Tập 6) Mã trưởng lão ~65 tuổi, mặt đỏ au, lông mày rậm bạc, râu ngắn bạc, nóng tính, quan vàng nhỏ, áo bào đỏ thẫm viền đen — tự thiết kế → `ma-truong-lao.vrm`/`.vroid`/`-xem.jpg`
- [x] trung-nien-mat-lanh — (Tập 6) vị trung niên mặt lạnh trong nhóm trưởng lão (người nhận khối tinh thiết của Chú Tư) ~45 tuổi, mặt vuông lạnh, khoé miệng hơi cười, tóc búi quan bạc, áo bào lam sẫm — tự thiết kế → `trung-nien-mat-lanh.vrm`/`.vroid`/`-xem.jpg`
- [x] cam-bao-lao — (Tập 6) lão giả áo gấm ~70 tuổi, bụng tròn, mặt hồng hào ung dung, râu bạc chải mượt, áo gấm vàng nâu hoa văn mây, cầm chén trà — tự thiết kế → `cam-bao-lao.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (cam-bao-lao): chén trà là đạo cụ rời, gắn vào xương tay.
- [x] ly-truong-lao — (Tập 6) Lý trưởng lão ~90 tuổi, mặt đầy nếp nhăn, hay nhắm mắt, tóc + râu bạc dài, áo bào trắng ngà giản dị — tự thiết kế → `ly-truong-lao.vrm`/`.vroid`/`-xem.jpg`
- [x] hoang-thu-lang — (Tập 6) gã áo vàng coi Tạp Vụ Xứ (biệt danh "Hoàng Thử Lang") ~25 tuổi, mặt nhọn "mắt giặc mũi chuột", mắt ti hí đảo, ria lưa thưa, tóc búi lệch, áo đệ tử VÀNG đất viền nâu — tự thiết kế → `hoang-thu-lang.vrm`/`.vroid`/`-xem.jpg`
- [x] hoang-y-de-tu — (Tập 6) đệ tử áo vàng quần chúng: dùng luôn hoang-thu-lang đổi mặt (hoặc bỏ qua — máy chủ đổi màu) — biến thể từ hoang-thu-lang, đổi mặt → `hoang-y-de-tu.vrm`/`.vroid`/`-xem.jpg`
- [x] truong-ho — (Tập 6) Trương Hổ 15–16 tuổi, ký danh đệ tử, gầy nhom, má hóp, mắt mệt nhưng lanh, tóc búi rối dây vải, áo ký danh XÁM bạc màu có mụn vá — tự thiết kế → `truong-ho.vrm`/`.vroid`/`-xem.jpg`
- [x] ky-danh-de-tu — (Tập 6) ký danh đệ tử quần chúng: dùng luôn truong-ho (KHÔNG cần làm thêm — máy chủ đổi màu/tóc) — biến thể từ truong-ho
  - Ghi chú Mac (ky-danh-de-tu): dùng lại truong-ho.vrm, không làm tệp riêng.
- [x] vuong-lam-15t-ao-xam — (Tập 6) biến thể Vương Lâm 15t mặc áo ký danh đệ tử Hằng Nhạc: áo xám trơn tay hẹp, đai xám, thẻ bài gỗ đeo hông, dây đeo hạt châu lộ ở cổ (ẩn trong áo) — biến thể từ vuong-lam-15t → `vuong-lam-15t-ao-xam.vrm`/`.vroid`/`-xem.jpg`
  - Ghi chú Mac (vuong-lam-15t-ao-xam): dây hạt châu không nằm trong .vrm (hạt châu là đạo cụ của phim-3d), gắn vào xương neck khi cần lộ.
- Không làm bằng VRoid (phim-3d tự lo, ghi để biết): bạch hổ (Tập 5), chim bay (Tập 5), hạt châu Thiên Nghịch (đạo cụ, Tập 5–6).

## Chương 11–50
Mô tả chi tiết: `kich-ban/nhan-vat-c11-50.md`. Sắp theo thứ tự xuất hiện (tập đầu tiên trong ngoặc). Màu áo Hằng Nhạc (truyện): ký danh xám/vàng; nội môn từ cao xuống thấp **tím – đen – trắng – đỏ** (áo trắng viền lam của de-tu-hnp = bậc "trắng"). Quần chúng nội môn áo đỏ/đen/tím: máy chủ nhuộm từ `de-tu-hnp`, KHÔNG cần làm thêm.
### Lô chương 11–20 (Tập 7–10)
- [x] ton-dai-tru — (Tập 7) Tôn trưởng lão — Tôn Đại Trụ ~65 tuổi, gầy, mặt **nhiều nếp nhăn, mắt sáng quắc**, lạnh, keo kiệt tham lam, râu dê bạc ngắn (hay vuốt cằm), tóc bạc búi gọn trâm ngọc xanh, **áo bào đen viền xanh rêu** (bậc trưởng lão nhị đại, hạng bét) — từ mẫu `mau-nam-gia` → **có BẢN TẠM dùng được 02/01/2027** (từ `tam-to`, áo đen viền xanh rêu, râu còn dài); bản đúng mặt chờ xuất từ VRoid
- [x] bach-y-de-tu — (Tập 7) thanh niên áo trắng gác Chính Viện ~22 tuổi, mặt kiêu lười, mắt nhướng, tóc búi lệch buông vài lọn, áo trắng nội môn — biến thể từ `thanh-nien-kiem-linh-cac` (đổi tóc + mặt) → **có BẢN TẠM dùng được 02/01/2027** (từ `thanh-nien-kiem-linh-cac`, áo trắng viền lam); bản đúng mặt chờ xuất từ VRoid
- [x] vuong-lam-15t-ao-do — (Tập 9) Vương Lâm mặc **áo đỏ nội môn** (đỏ son trơn, viền trắng, đai đỏ sẫm) + **túi trữ vật xám** nhỏ đeo hông; hạt châu đựng trong túi khâu trong áo (không lộ) — biến thể từ `vuong-lam-15t` → `vuong-lam-15t-ao-do.vrm`/`-xem.jpg`
- [x] vuong-trac-ao-do — (Tập 10) Vương Trác mặc áo đỏ nội môn (cùng kiểu VL nhưng vải bóng, viền vàng nhạt), giữ mũ bạc + ngọc bội xanh — biến thể từ `vuong-trac` → `vuong-trac-ao-do.vrm`/`-xem.jpg`
- [x] tu-su-muoi — (Tập 10) **Từ sư muội** = thiếu nữ đạt linh căn ở Tập 2, giờ nội môn: **tết một bím tóc to đen nhánh** thả trước vai, **mày rậm, mắt to đen láy**, lanh mồm, áo đỏ nội môn — biến thể từ `thieu-nu-linh-can` (đổi tóc + áo) → **có BẢN TẠM dùng được 02/01/2027** (từ `thieu-nu-linh-can`, áo đỏ; chưa có bím tóc to); bản đúng mặt chờ xuất từ VRoid
- [x] chu-su-ty — (Tập 10) **Chu sư tỷ** ~17 tuổi, dịu dàng, **mắt to như nho pha lê, hàng mi dài cong**, giọng êm, tóc đen dài búi nửa cài trâm ngọc trắng, áo đỏ nội môn — từ mẫu `mau-nu-thieu-nu` → **có BẢN TẠM dùng được 02/01/2027** (từ `nu-de-tu`, áo đỏ ngắn; chưa có tóc dài búi nửa); bản đúng mặt chờ xuất từ VRoid
- [x] mat-ngua — (Tập 10) sư huynh mặt ngựa ~28 tuổi, **mặt dài như mặt ngựa, cằm luôn hếch, mắt trợn ngược** khinh người, tóc búi cao dây đỏ, áo đỏ nội môn — từ mẫu `mau-nam-trung-nien` (trẻ lại) → **có BẢN TẠM dùng được 02/01/2027** (từ `hoang-thu-lang`, áo đỏ; mặt chưa dài, còn ria mép); bản đúng mặt chờ xuất từ VRoid
- [x] vuong-hao-dong-tu — (Tập 11) Vương Hạo làm đồng tử đan phòng: **áo cộc (tiểu quái) nâu đất** xắn tay, tạp dề vải, mặt lấm muội than — biến thể từ `vuong-hao` → `vuong-hao-dong-tu.vrm`/`-xem.jpg`

### Lô chương 21–30 (Tập 11–15)
- [x] truong-su-huynh-ao-den — (Tập 14) Trương sư huynh lên **áo đen** (Ngưng Khí tầng 5), ~27 tuổi, mặt góc cạnh hơn, ánh mắt bớt lạnh; **áo đen viền bạc tay rộng**, đai bạc, quan ngọc trắng giữ nguyên — biến thể từ `truong-su-huynh`
- [x] nu-ky-danh — (Tập 15) nữ ký danh đệ tử ~18 tuổi có nhan sắc, mắt lúng liếng, tóc búi lệch cài hoa giấy, **áo ký danh xám** bó eo — 1 mẫu nữ quần chúng áo xám (máy chủ nhuộm/đổi tóc ra nhiều người) — biến thể từ `thieu-nu-linh-can` (đổi áo xám + tóc)
- [x] vuong-hao-ao-da — (Tập 15) Vương Hạo mùa đông: **mũ da lông** úp tai, **áo da** lót lông nâu, má đỏ vì lạnh — biến thể từ `vuong-hao-dong-tu`

### Lô chương 31–40 (Tập 16–20)
- [x] truong-cuong — (Tập 17) **Trương Cuồng — nhị sư huynh áo tím** ~29 tuổi, Ngưng Khí tầng 6, mạnh nhất lứa nội môn; mặt **lạnh, gầy dài, mắt hẹp sắc như dao**, môi mỏng, cười mà không cười; tóc đen dài buộc cao **quan tím**, **áo tím sẫm viền vàng kim** tay rộng — từ mẫu `mau-nam-thieu-nien` (lớn tuổi) hoặc biến thể `truong-su-huynh` (đổi mặt + áo tím) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] chuong-mon — (Tập 18) **Chưởng môn Hoàng Long chân nhân** trông ~40 tuổi, "tiên phong đạo cốt", **mắt như điện**, râu ba chòm đen dài, tóc búi cao quan ngọc, **trường sam lam** giản dị mà sang, thắt lưng ngọc — từ mẫu `mau-nam-trung-nien` (gần `tam-su-huynh`, đổi áo lam) → **XONG 02/01/2027** (biến thể từ `tam-su-huynh`, trường sam lam, đai ngọc)
- [x] ton-hao — (Tập 18) **Tôn Hạo** ~25 tuổi, **áo trắng** nội môn, Ngưng Khí tầng 4 đỉnh, bạn hùa của Vương Trác; mặt vuông bóng, mắt ti hí kiêu, tóc búi dây trắng — biến thể từ `bach-y-de-tu` (đổi mặt) → **XONG 02/01/2027** (biến thể từ `hoang-y-de-tu` (mắt ti hí), áo trắng; mặt chưa vuông như tả)
- [x] vuong-lam-20t-ao-do — (Tập 19) **Vương Lâm ~20 tuổi** sau 4 năm tập huấn: cao hơn (~1,72 m), vai rộng hơn, mặt **góc cạnh, trầm tĩnh**, mắt đen sâu **có điểm sáng**, tóc dài hơn buộc túm thấp dây đỏ sẫm, áo đỏ nội môn (cũ hơn) + túi trữ vật — biến thể từ `vuong-lam-15t-ao-do` (tăng tuổi) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] vuong-trac-21t — (Tập 19) **Vương Trác ~21 tuổi** (tầng 5 đỉnh): cao, tuấn tú sắc nét hơn, ngạo mạn hơn, giữ mũ bạc + ngọc bội, áo đỏ nội môn vải bóng — biến thể từ `vuong-trac-ao-do` (tăng tuổi). (Chu sư tỷ, Từ sư muội, Trương sư huynh, Vương Hạo: máy chủ tăng nhẹ tỉ lệ — không cần tệp mới) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] dao-hu — (Tập 20) **Đạo Hư chân nhân** (sư phụ Vương Trác) ~60 tuổi trông, gầy cao, **mặt xương, lông mày dài bạc rủ**, râu dê đen điểm bạc, **đạo bào xám bạc** + phất trần — từ mẫu `mau-nam-gia` → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] tong-su-thuc — (Tập 20) **Tống sư thúc** ~70 trông, **mặt nhiều nếp nhăn, lờ đờ uể oải**, bụng hơi phệ, mũi đỏ (mê ủ rượu), **áo bào nâu rượu** rộng, hồ lô rượu đeo hông — từ mẫu `mau-nam-gia` → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] beo-kiem-linh-cac — (Tập 20) đệ tử **áo trắng mập mạp ~30** coi Kiếm Linh Các, mặt tròn cười hề hề, má phính, tóc búi nhỏ — biến thể từ `bach-y-de-tu` (béo ra) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] au-duong — (Tập 20) **Âu Dương lão giả** — trưởng đoàn Huyền Đạo Tông ~70 trông, **hồng hào cười sảng khoái**, râu bạc dài chải mượt, mê rượu, **đạo bào tím than** hoa văn rết vàng — từ mẫu `mau-nam-gia` → **XONG 02/01/2027** (biến thể từ `cam-bao-lao`, áo tím than thêu rết vàng)
- [x] tan-co-loi — (Tập 20) **Tần Cổ Lôi** (Huyền Đạo Tông) ~65 trông, mặt gầy lạnh, mày chổi xể, râu ngắn bạc, giọng sấm, **đạo bào tím than** — biến thể từ `au-duong` (đổi mặt) → **XONG 02/01/2027** (biến thể từ `ma-truong-lao`, áo tím than thêu rết bạc)
- [x] lieu-mi — (Tập 20) **Liễu Mi** (Huyền Đạo Tông) ~18 tuổi, **đơn thuỷ linh căn**, mị thuật trời sinh: **tuyệt sắc, tóc dài đen như thác, mắt phượng, môi anh đào**, ánh mắt mê người; **áo tím** ôm dáng thêu sóng nước bạc, dải lụa tím — từ mẫu `mau-nu-thieu-nu` → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] nam-thuy-linh-can — (Tập 20) nam đệ tử đơn thuỷ linh căn (Huyền Đạo Tông, đứng đầu) ~20 tuổi, **anh tuấn phi phàm, dương cương**, tóc dài thả bay, **lưng đeo bảo kiếm tua dài**, áo tím tay rộng — từ mẫu `mau-nam-thieu-nien` → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] trung-nien-huyen-dao — (Tập 20) **người trung niên bí ẩn** đứng cuối đoàn Huyền Đạo Tông (ai cũng kính sợ) ~45, mặt **bình thường dễ quên**, mắt trầm, râu ngắn, **áo xám** giản dị giữa đám áo tím — từ mẫu `mau-nam-trung-nien` → **XONG 02/01/2027** (biến thể từ `dan-lang-1`, áo xám, râu lún phún)
- [x] de-tu-huyen-dao — (Tập 20) đệ tử Huyền Đạo Tông quần chúng (1 nam + 1 nữ), **áo tím**, mặt ưa nhìn — máy chủ nhuộm/nhân bản — biến thể từ `nam-thuy-linh-can` / `lieu-mi` (đổi mặt) → **XONG 02/01/2027** (2 tệp: `de-tu-huyen-dao-nam.vrm`, `de-tu-huyen-dao-nu.vrm`)
- Không làm bằng VRoid (phim-3d lo): **thiên túc ngô công** (rết nghìn chân dài ~100 trượng, đen tuyền, đạp mây đen), **rồng tím** hoá từ Tử Nhạc tiên kiếm, phi kiếm **Cự Phú** (tấm ván mạ vàng khảm kim cương), phi kiếm bảy màu của Tôn, tiểu kiếm bạc (giao dịch hội).

### Lô chương 41–50 (Tập 21–25)
- [x] vuong-hao-20t — (Tập 22) **Vương Hạo ~20 tuổi** (đồng tử đan phòng 4 năm sau): cao hơn, mặt tròn gầy bớt, **mắt hơi thâm quầng, da tái lạ** (dấu hiệu công pháp quỷ dị hút tinh khí), áo cộc nâu + tạp dề — biến thể từ `vuong-hao-dong-tu` (tăng tuổi) → **XONG 02/01/2027** (biến thể từ `vuong-hao`, mắt thâm quầng, da tái; mặt chưa gầy bớt)
- [x] ly-son — (Tập 22) **Lý Sơn** (Huyền Đạo Tông) ~20 tuổi, **mặt vuông, mày rậm, trông rất chính khí** nhưng mắt láu lỉnh, miệng dẻo; áo tím Huyền Đạo Tông, túi trữ vật căng phồng, thắt lưng treo lủng lẳng đồ lặt vặt — biến thể từ `nam-thuy-linh-can` (đổi mặt vuông, mày rậm) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] au-duong-su-muoi — (Tập 21) **Âu Dương sư muội** (Huyền Đạo Tông) ~17 tuổi, **yêu kiều mong manh "như nước"**, má trắng hồng, cười khúc khích, tóc búi hai bên dải lụa tím, áo tím — biến thể từ `lieu-mi` (đổi mặt + tóc) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] trieu-long — (Tập 24) **Triệu Long** ~30, đệ tử đắc ý của Mã trưởng lão, Ngưng Khí tầng 6: **vóc vừa, mặt đen sạm, vạm vỡ như võ giả giang hồ**, ít nói, tóc búi gọn khăn đen, **áo đen nội môn** — từ mẫu `mau-nam-trung-nien` → **XONG 02/01/2027** (biến thể từ `tam-thuc`, da sạm, khăn đen)
- [x] hua-moc — (Tập 25) **Hứa Mộc** (Huyền Đạo Tông) ~25 tuổi, **trắng trẻo, mày thanh mắt tú**, ít lời; áo tím — khi cởi áo lộ **lá bùa vàng sẫm dán trước ngực** (đạo cụ rời) — biến thể từ `nam-thuy-linh-can` (đổi mặt) → **XONG 02/01/2027** (biến thể từ `truong-su-huynh`, áo tím)
- [x] lu-tung — (Tập 25) **Lữ Tung — ngũ sư huynh áo tím** ~40 tuổi (thiên tài trăm năm của Hằng Nhạc), mặt **rắn rỏi, mày kiếm, râu ngắn đen**, khí thế mạnh, **áo tím viền vàng** như Trương Cuồng — biến thể từ `truong-cuong` (đổi mặt, già hơn) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- [x] tu-y-hnp — (Tập 25) hạch tâm đệ tử áo tím thứ ba của Hằng Nhạc (đi cùng Lữ Tung, Trương Cuồng) ~35, **nữ**, mặt lạnh kiêu, tóc búi cao trâm tím, áo tím — từ mẫu `mau-nu-trung-nien` (trẻ lại) → **XONG 02/01/2027** (biến thể từ `mau-nu-trung-nien`, áo tím viền vàng)
- [x] tu-do-nam — (Tập 23) **Tư Đồ Nam** — hồn lão quái trong hạt châu (chỉ hiện trong **hồi ức / hình ảo** trong mộng cảnh): trông ~60, **ngạo nghễ cuồng dã**, mày rậm xếch, **mắt đỏ rực**, tóc râu đen điểm bạc **bù xù tung bay**, **áo bào đỏ thẫm thêu chim Chu Tước lửa** — từ mẫu `mau-nam-gia`. (Trong mộng cảnh dựng dạng **bóng mờ trong suốt** — máy chủ làm shader.) → **XONG 02/01/2027** (pha mặt bằng `thu-3d/pha_mat.py`, không cần VRoid)
- Quần chúng Tập 21–25: đôi nam nữ nội môn (dùng de-tu-hnp + nu-de-tu), "họ Triệu" mua kiếm (de-tu-hnp đổi mặt) — **không cần tệp mới**.
- Không làm bằng VRoid (phim-3d lo): Tý Ngọ kim tiền kiếm (xâu tiền đồng ánh lam), phích lịch đạn (quả cầu đen), tín vật Hợp Hoan Tông, **đoá sen kiếm khí**, **thuỷ mạc**, **bàn tay tử mang**, 6 quả cầu vàng, **huyết long + lá bùa linh bảo**, **trường hồng đen** bẻ kiếm, tám khối bạch ngọc.

## Chương 51–70 (đọc sẵn — kịch bản tập sẽ viết khi khâu shot bắt kịp)
Mô tả: `truyen/tom-tat-chuong-51-70.md`. (Bản Khởi Điểm hiện hành gộp chương 52–61 và 64–70 thành chương rút gọn.)
- [x] phac-nam-tu — **Phác Nam Tử** — thuỷ tổ Nguyên Anh Huyền Đạo Tông: thân hình **cao lớn**, **mặt rộng tai to**, uy nghiêm, mày rậm xếch, râu đen dài, **đạo bào đen tím** thêu mây lửa, hồ lô đỏ tía bên hông — từ mẫu `mau-nam-trung-nien` (to cao hơn, 1,95 m) → **XONG 02/01/2027** (biến thể từ au-duong, râu tóc đen; cao lớn: đặt `co` 1.12 trong shot)
- [x] luu-van-cu — **Lưu Văn Cử** — Kết Đan sư tổ Hằng Nhạc: **tóc hạc mặt trẻ** (tóc bạc trắng, da hồng hào không nếp nhăn), **mắt sáng quắc**, râu bạc ngắn, **đạo bào trắng viền lam** như đệ tử Hằng Nhạc nhưng sang — từ mẫu `mau-nam-gia` (mặt trẻ lại) → **XONG 02/01/2027** (biến thể từ chuong-mon)
- [x] lao-phu-nhan-ket-dan — **lão phụ nhân Kết Đan** của Hằng Nhạc: ~80 trông, **mặt đầy nếp nhăn, âm trầm, cương trực**, tóc bạc búi chặt trâm đen, **áo bào xám đen** tay rộng, chống gậy trúc — từ mẫu `mau-nu-trung-nien` (già đi) → **XONG 02/01/2027** (biến thể từ nu-quyen; gậy trúc là đạo cụ)
- [x] tieu-luc — **Tiểu Lục** — học trò của cha VL (bạn chơi hồi nhỏ của VL), ~20, mặt tròn hiền, tay chai, **áo vải nâu + tạp dề thợ mộc**, khăn buộc đầu — biến thể từ `dan-lang-1`
- [x] cha-gia — Cha sau 5 năm: **tóc bạc nhiều hơn, nếp nhăn dày**, lưng hơi còng, áo nâu sạch (nhà khá giả hơn) — biến thể từ `cha`
- [x] me-gia — Mẹ sau 5 năm: **dung nhan già đi**, tóc điểm bạc, áo xanh nhạt mới — biến thể từ `me`
- [x] vuong-hao-mat-tu-vi — Vương Hạo sau khi mất tu vi: **mặt trắng bệch, tiều tuỵ, mắt trũng**, người như có **vẻ chiều tà u ám**, áo vải thường dân nâu — biến thể từ `vuong-hao-20t`
- Không làm bằng VRoid (phim-3d lo): **mãng xà đen** của Chu Bằng (gặp gió lớn thành mãng xà ngút trời), **núi đen** của Phác Nam Tử (hoá núi khổng lồ, bọc lửa đỏ sẫm từ hồ lô), màn sáng **Vô Hình Hoá Hư Đại Trận**, rồng tím bị thu phục.
- Tập 27 (không cần nhân vật mới): phim-3d lo **chén trà sứ trắng**, **bàn đá tròn + ghế đá** trong vườn Tôn (B34), **bàn tay dẫn lực khổng lồ** chụp từ trời giữ người, **chỉ bạc bò dưới da**, biến thể **Thiên Nghịch châu không chữ, hình lá mờ lục**.
- Tập 28 cần: **phac-nam-tu**, **luu-van-cu**, **lao-phu-nhan-ket-dan** (đã ghi ở trên — làm trước các mục khác) + **10 Trúc Cơ trưởng lão** = mẫu `cam-bao-lao` nhân bản đổi màu râu/ áo. Phim-3d lo: Thiên Nghịch châu **có dây đeo cổ**, núi đen xoay tít, màn sáng bát úp trùm hai đỉnh, đan khí, nguyên anh chi khí, bạch ngọc vỡ.
- Tập 29 cần: **vuong-hao-mat-tu-vi** (đã ghi ở trên) + các nhân vật có sẵn. Phim-3d lo: **hồ lô đỏ tía** của Phác Nam Tử, lửa đỏ sẫm bọc núi, vết nứt mạng nhện, đỉnh núi lún + cầu đá gãy, trận vỡ như gương, một gia đình dân làng nấp trong nhà (1 mẫu).
- Tập 30 cần: nhân vật có sẵn (VH mất tu vi đã ghi). Phim-3d lo: **B55 tam hợp viện nhà VL** (xem boi-canh-c11-50.md), làng nhìn từ trên cao, VL tự bay hoá trường hồng.
- Tập 31 cần: **tieu-luc**, **cha-gia**, **me-gia** (đã ghi ở trên) + Chú Tư (có sẵn). Phim-3d lo: B55 sân + xưởng mộc + bếp + nhà chính, mâm cơm đầy món, tượng gỗ nhỏ.

## Chương 71–80 (lô mới — Tập 32 →)
Mô tả: `truyen/tom-tat-chuong-71-80.md`.
- [x] vuong-lam-24t-toc-dai — (Mac xong 02/01/2027, biến thể .vrm) **VL sau 4 năm bế quan** (~24 trông ~20): **tóc đen dài tới eo** buông xoã, da trắng, mắt sáng lạnh; áo đỏ nội môn cũ đã bạc màu → về sau đổi **áo xanh đen thường** (tự quyết) — biến thể từ `vuong-lam-20t-ao-do`
- [x] lich-hai — (Mac xong 02/01/2027, biến thể .vrm) **Lịch Hải** (tam sư huynh Huyền Đạo Tông): trung niên ~40, **áo đen**, mắt như điện, râu ngắn, đạp **phi kiếm xanh lục nhỏ**
- [x] tu-phi — (Mac xong 02/01/2027, biến thể .vrm) **Từ Phi** (= Từ sư muội ~19): **áo tím Huyền Đạo Tông**, bím tóc to đã búi lên, mày ngài mắt sáng, yêu kiều hơn — biến thể từ `tu-su-muoi`
- [x] tieu-su-de-hd — (Mac xong 02/01/2027, biến thể .vrm) tiểu sư đệ Huyền Đạo Tông: cậu bé 8–9 tuổi, áo tím nhỏ, mặt tròn, nhát
- [x] lieu-tam — (Mac xong 02/01/2027, biến thể .vrm) **Liễu Tam** đại tiêu đầu: ~45, không vạm vỡ mà rắn chắc, râu quai nón tỉa gọn, áo chẽn nâu + đai da, cưỡi ngựa
- [x] duong-sam — (Mac xong 02/01/2027, biến thể .vrm) **Dương Sâm** tiêu sư: ~20, tinh tráng, tóc buộc cao, áo chẽn xám xanh, cười nhếch
- [x] luu-lao-ngu — (Mac xong 02/01/2027, biến thể .vrm) **Lưu Lão Ngũ**: ~35, **mặt đen**, to con, áo chẽn đen
- [x] vuong-tien-sinh — (Mac xong 02/01/2027, biến thể .vrm) **Vương tiên sinh** thư sinh tướng số: ~45, **áo lam**, mặt trắng **trán rộng**, râu ba chòm
- [x] tieu-su — (Mac xong 02/01/2027, biến thể .vrm) tiêu sư/ hộ vệ (quần chúng, 1 mẫu): áo chẽn xám, khăn đầu, đao
- [x] tong-hanh — (Mac xong 02/01/2027, biến thể .vrm) **Tống Hành "Kền kền"**: lão ~60 **gầy như que củi**, mũi khoằm, áo đen
- [x] hac-y-nhan — (Mac xong 02/01/2027, biến thể .vrm) hắc y nhân (quần chúng, 1 mẫu): áo đen bó, khăn che nửa mặt
- [x] truong-ho-28t — (Mac xong 02/01/2027, biến thể .vrm) **Trương Hổ ~28**: mặt **âm trầm, mấy vết sẹo sâu**, áo đen đại đương gia — biến thể từ `truong-ho` (lớn lên)
- [x] bach-trien — (Mac xong 02/01/2027, biến thể .vrm) **Bạch Triển**: trung niên ~40, **áo trắng**, mặt xanh xao, môi đỏ (hút huyết), mắt dị quang
- [x] de-tu-dang-gia — (Mac xong 02/01/2027, biến thể .vrm) đệ tử Đằng gia gác cổng (1 mẫu): áo vàng nhạt, tươi cười
- [x] tu-si-truc-co-dang — (Mac xong 02/01/2027, biến thể .vrm) tu sĩ Trúc Cơ ~30 mặt âm trầm (Đằng gia thành): áo bào xám bạc, tay áo rộng
- Phim-3d lo: hang núi trọc bịt đá phủ dây leo, mặc tinh thú (thú đen có tinh thể trên lưng — tự quyết), đoàn xe ngựa tiêu cục, phi kiếm đổi màu + vỏ kiếm đen, tiên xà (que gỗ đen), ngọc phù chín ký hiệu vàng, Đằng gia thành (thị trấn tu chân).
- Tập 32 cần: **vuong-lam-24t-toc-dai**, **lich-hai**, **tu-phi**, **tieu-su-de-hd** (làm trước) + cha-gia, me-gia.
- Tập 33 cần: **lieu-tam**, **duong-sam**, **luu-lao-ngu**, **vuong-tien-sinh**, **tieu-su** (1 mẫu). Phim-3d lo: ngựa ×~20 + xe ngựa ×~12, cờ tiêu "Uy Vũ", lều, lửa trại.
- Tập 34 cần: **tong-hanh**, **hac-y-nhan** (1 mẫu), **truong-ho-28t**, **bach-trien** (làm trước). Phim-3d lo: hộp gấm + nhân sâm dán bùa vàng, cầu lửa, người nổ sương máu → huyết châu vàng, hắc y bò lên từ đất.
- Tập 35 (không cần nhân vật mới). Phim-3d lo: phi kiếm đổi màu lục/lam/đen + hư ảnh đỏ, **thuấn di**, vỏ kiếm đen có vạch 1/5–2/5, tiên xà que gỗ nối, ngọc giản → màn sáng, **ngọc phù + chín ký hiệu vàng + lồng điện tam giác**, thân nổ thành tro.
- Tập 36 (không cần nhân vật mới). Phim-3d lo: hai củ khoai lang nướng, ngọc giản, lam quang mắt + lam mang (hoá thần thuật), đạp kim châu bay, B60 đỉnh núi đá.
- Tập 37 cần: **de-tu-dang-gia**, **tu-si-truc-co-dang** (đã ghi ở trên). Phim-3d lo: B61 Đằng gia thành, B62 phòng khách điếm, sương máu + phù máu vẽ cách không, kiếm bay ra từ miệng, hai kim quang giao long.

## Chương 81–90 (lô mới — Tập 38 →)
Mô tả: `truyen/tom-tat-chuong-81-90.md`.
- [x] dang-le — (Mac xong 02/01; kèm `dang-le-tham-hai`) — **Đằng Lệ** (thiếu chủ Đằng gia, Trúc Cơ hậu kỳ): ~25, mắt sao mày kiếm, **áo trắng như tuyết**, cổ tay áo **thêu một cành dây leo đen**; lớp trong **nội giáp vàng** — biến thể `dang-le-tham-hai`: nội giáp mất ánh bong từng mảng, tay phải rũ, tóc xoã rối, mặt xanh mét
- [x] dang-giap-at — (Mac xong 02/01) — **Đằng Giáp / Đằng Ất**: hai lão giả mặt đầy nếp nhăn giống nhau, áo xám vàng (1 mẫu, dùng hai lần)
- [x] chu-sap-sach — (Mac xong 02/01) — chủ sạp bán sách trận: ~30, mí mắt sụp, áo bào xám
- [x] dang-hoa-nguyen — (Mac xong 02/01) — **Đằng Hoá Nguyên** (lão tổ Nguyên Anh Đằng gia): lão giả **áo bào đen**, râu bạc dài, mặt âm trầm uy áp
- [x] vuong-lam-27t-truc-co — (Mac xong 02/01; kèm `vuong-lam-27t-truc-co-den`) — VL sau 3 năm dưới đất (Trúc Cơ): như `vuong-lam-24t-toc-dai` nhưng **áo bào xanh đen sẫm** mới (tự quyết), tóc dài buộc nửa; biến thể `...-den` toàn thân **phủ cáu đen** lúc trồi lên
- [x] lam-phu-quai-nhan — (Mac xong 02/01; da lam + ký hiệu phủ cả áo (thân dưới áo VRoid không có nên không cởi trần được); chín lá bùa vàng: dán bằng đạo cụ trong shot) — **quái nhân da lam**: hình người cao to cơ bắp, **da lam**, **ký hiệu kỳ dị kín từng tấc da** (vân sáng được), **chín lá bùa vàng nửa tấc** dán trên người, tóc đen rối, mắt khát máu
- [x] ao-anh-lao-gia — (Mac xong 02/01) — lão giả ảo ảnh trong hạt châu: **áo trắng**, tuổi cổ lai hy, **tóc hạc da gà, mỏ diều mắt cắt**, chắp tay sau lưng
- Phim-3d lo: cự kiếm Nguyên Anh + lôi cầu tím, thuấn di (tinh thể lam lan khắp người), Man Hoang tùng lâm sương tím đen, **lam tuyến đằng** (dây leo có chỉ lam), **thi mị** (xác thối lộ xương đen + lục đan), chuông nhỏ hoá bán trong suốt úp người, tượng băng lam, huyết/ nhục/ cốt/ hồn cầu, nguyên anh tím + trận nguyền rủa hình thoi, mãng xà + vượn khổng lồ, **phế tích thành chết** (tháp gãy, hai tượng cầm kiếm, thạch châu 2 trượng, cột sáng chữa thương), tiểu mê tung trận, hàn khí cuộn như thuỷ triều, **cỗ quan tài + bàn tay khô tím đen**.
- Tập 38 cần: **dang-le**, **dang-giap-at**, **chu-sap-sach** (làm trước).
- Tập 39 cần: **dang-le-tham-hai** (biến thể, đã ghi ở dang-le). Phim-3d lo: thi mị + lục đan tự bạo, nguyên bảo, chuông nhỏ, tượng băng lam. · (Mac 02/01/2027: đã làm **thi-mi.vrm**, không cần mượn hac-y-nhan nữa)
- Tập 40 cần: **dang-hoa-nguyen**, **vuong-lam-27t-truc-co** (+ biến thể cáu đen) (đã ghi ở trên). Phim-3d lo: bốn cầu huyết/ nhục/ cốt/ hồn, tiểu nhân khói trắng, nguyên anh tím + trận nguyền rủa nửa trời + hình thoi, hốc cây B65, mãng xà + vượn.
- Tập 41 (không cần nhân vật mới). Phim-3d lo: **B66 phế tích thành chết**, **B67 tháp gãy + hai tượng + thạch châu + cột sáng chữa thương**, thú nhỏ bị thương nhiều loài, hàn khí xanh lam đặc, cầu thử phẩm đỏ, sương giá trên tóc.
- Tập 42 cần: **lam-phu-quai-nhan**, **ao-anh-lao-gia** (đã ghi ở trên — làm trước). Phim-3d lo: máu lam đông băng, ký hiệu da loé, khí xanh chữa lành, kiếm 3/5 đỏ, khối đất có trận nâng như núi nhỏ, hạt châu ảo thuật nứt + khói trắng hoá lão giả.
- Tập 43 (không cần nhân vật mới). Phim-3d lo: thân trong suốt (khí đoàn, hố đen, tinh thể → hàn đan + xúc tu), hàn khí cuộn theo bán kính 10→1000 trượng, xoáy thuỷ triều nhìn từ trời, **B68 + quan tài + bàn tay khô tím đen + lôi cầu tím**.

## Chương 91–100 (lô mới — Tập 44 →)
Mô tả: `truyen/tom-tat-chuong-91-100.md`.
- [x] thi-khoi-a-moc — **thi khôi A Mộc** (Nguyên Anh trung kỳ): nam tử **khô như xác ướp, da bọc xương**, tóc đen rũ, áo tang đen rách, mắt đục lạnh; tay khô **ánh tím đen**
- [x] ngo-vu — **Ngô Vũ** (nguyên anh xuất thể): **tiểu nhân cao ~1 thước**, dáng **đồng tử**, áo bào tím nhạt, toàn thân **mờ ảm đạm** (shader trong suốt nhẹ)
- [x] vuong-lam-27t-ao-den — VL mặc **áo vải đen** (biến thể từ vuong-lam-27t-truc-co)
- [x] de-tu-thi-am — đệ tử Thi Âm Tông (1 mẫu): áo xám đen cổ đứng, mặt tái; **quan tài gỗ đen** lơ lửng sau lưng (đạo cụ phim-3d) — dùng cho tám người gác trận, thanh niên dẫn đường, người canh lối
- [x] moc-nhung — **Mộc Nhũng**: **tóc hạc mặt trẻ**, hồng hào, áo bào xám lam, Trúc Cơ trung kỳ
- [x] da-tu-tai — **Dạ Tự Tại**: ~40, tuấn tú, **mày như điểm thương, mắt như sao cuộn, mặt trắng như ngọc**, áo bào đen viền tím
- [x] lam-dich-su-gia — **Lâm Dịch** (giám sát sứ): lão giả **người tròn, bụng phệ**, trường sam **lụa xanh**, mặt hiền mà mắt híp
- [x] tran-hoan / tran-nghien — Hợp Hoan Tông: nam ~30 tuấn tú **tà dị**; thiếu phụ **quyến rũ** khoé mắt đưa tình
- [x] dao-nhan-toc-trang — đạo nhân tóc trắng Phiêu Miểu Tông (áo trắng) · [x] lao-gay-thien-dao — lão gầy Thiên Đạo Môn (áo đen) · (các Nguyên Anh khác: nhân bản đổi màu áo)
- [x] phac-nam-tu-ao-xam — Phác Nam Tử mặc **áo vải xám** (biến thể)
- (Mac 02/01/2027: đủ 13 tệp .vrm; Ngô Vũ ảnh màu thường — phim-3d thu nhỏ + làm mờ bằng shader; quan tài đệ tử Thi Âm Tông là đạo cụ phim-3d)
- Phim-3d lo: thi khôi đứng trên **quan tài mây đen**, lồng giam mười trượng, **hố lớn đáy tổ ong**, cầu thử phẩm 2→3→4, **pho tượng trăm trượng (tóc dài cầm trường thương, rồng quấn)** + tám tháp thạch châu chiếu tám cột sáng + không gian trong tượng (tinh thể trắng, thạch nhân đen), **trận năm góc bảy sắc**, ống truyền tống sao, **hang Thi Âm Tông** (trận tám cây gỗ tím + 49 vòng sáng; năm cột đá + **lam viêm ma hoả**), tu luyện thất băng lam có vách lỗ nhỏ, **mây bảy sắc phủ trời**, **Thông Thiên tháp bát giác**, cột sáng xoáy + hố đen + **đầu/tay khổng lồ Cự Ma tộc**, bảy lệnh bài, **xác khổng lồ mọc cây tím xanh**, phù văn năm cánh trong vỏ kiếm, hàn đan tan thành dịch lam.
- Tập 44 cần: **thi-khoi-a-moc** (làm trước). Phim-3d lo: tấm da thú hoàng quang, lồng giam mười trượng, B69 hố tổ ong, thuỷ triều hàn khí mười dặm, băng thạch, tranh cổ ba cảnh cực/đạo/thuỷ.
- Tập 45 (không cần nhân vật mới). Phim-3d lo: nắm đấm linh lực lam khổng lồ, tay hoá tinh thể lam, đầm xương thú, tám tháp thạch châu + cột sáng ngang trời, **B70 tượng trăm trượng** trồi lên, vòng sáng đỏ trên đầu rồng, sương đen ngưng thành quan tài.
- Tập 46 cần: **ngo-vu** (đã ghi ở trên). Phim-3d lo: chín màu khí, xoáy đen trên vách tượng, không gian trong tượng (tinh thể trắng, thạch nhân đen, dải tím, màn sáng), điểm sáng tụ thành tiểu nhân, tượng nứt vỡ, **trận năm góc bảy sắc**, **ống truyền tống sao**.
- Tập 47 cần: **vuong-lam-27t-ao-den**, **de-tu-thi-am** (×10 biến thể áo), **moc-nhung**, **da-tu-tai** (Mac đã làm — xác nhận tên tệp). Phim-3d lo: B71–B74, quan tài lơ lửng, 49 vòng sáng bừng theo số, lam viêm ma hoả, khói xanh tụ thành bóng người. · (Mac xác nhận: đủ tệp, đúng tên vuong-lam-27t-ao-den, de-tu-thi-am, moc-nhung, da-tu-tai)
- Tập 48 (nhân vật đã có). Phim-3d lo: **La Sát — bóng hư ảo xám mờ tách khỏi thân Dạ Tự Tại**, anh hoả lam, màn sáng cách âm, khói truyền tin chui vào trán, B75 giường đá đen; minh hoạ hình thang tông phái, lễ luyện thi khôi, chợ đoạt xá.
- Tập 49 cần: **phac-nam-tu-ao-xam**, **lam-dich-su-gia**, **tran-hoan**, **tran-nghien**, **dao-nhan-toc-trang**, **lao-gay-thien-dao** (Mac đã làm) + Nguyên Anh khác nhân bản đổi áo. Phim-3d lo: mây bảy sắc che trời, **B77 Thông Thiên tháp** + bảy luồng màu + cột sáng xoáy + hố đen, **đầu/ tay khổng lồ Cự Ma tộc**, bảy lệnh bài, mây hoá hình hạt châu.
- Tập 50 (nhân vật đã có; thêm biến thể **de-tu-thi-am** già hơn cho người Trúc Cơ hậu kỳ canh lối). Phim-3d lo: châu đọng dịch + hình lá 2/3, hồ lô lam thẫm u quang, **sợi thần thức trong ống đá**, **B78 quan tài nguồn hàn khí**, **B79 xác nam khổng lồ + cây tím xanh ngọ nguậy**, máu đông băng, hình năm cánh trên vỏ kiếm, hàn đan tan thành dịch lam.

## Chương 101–110 (lô mới — Tập 51 →)
Mô tả: `truyen/tom-tat-chuong-101-110.md`. **Chương 103–104 có cảnh tàn sát Vương gia — dựng không máu me.**
- [x] do-tran — **Đỗ Trần** (Thi Âm Tông, Trúc Cơ hậu kỳ giả đan): trung niên **áo đen**, mặt vuông lạnh (dùng de-tu-thi-am biến thể già) + 2 hậu kỳ khác (nhân bản)
- [x] thi-khoi-long-den — thi khôi **xác khô lông đen dài, mắt xanh lè** (phá quan tài nuốt chủ) — sau khi nuốt **đổi giống hệt chủ** (dùng mẫu đệ tử)
- [x] thanh-nien-ao-hoa — đệ tử Thiên Đạo Môn **áo hoa**, cười cợt + ba sư huynh (hai nam một nữ, áo đen đỏ Thiên Đạo Môn)
- [x] khai-minh — **Khải Minh**: lão tu sĩ **tiên phong đạo cốt**, mặt nhiều nếp nhăn mà phiêu dật, **đạo bào trắng xám**, tay cầm **cổ kính**
- [x] vuong-dao + em gái — gia nhân gác cổng **áo vải xanh** ướt mồ hôi + tì nữ cầm bát sứ xanh
- [x] vuong-trac-24t — **Vương Trác** ~24: **áo kình đen**, kiếm sau lưng tua bay, tuấn tú, khoé mắt vết nhăn, vẻ tang thương (biến thể vuong-trac-21t)
- [x] vuong-hao-truong-thanh — **Vương Hạo**: **lưng hổ eo gấu**, đường hoàng, áo phú hộ nâu (biến thể)
- [x] tam-thuc / tam-tham / tu-thuc / cha-vuong-trac / tam-thuc-to — tộc nhân Vương gia (dùng mẫu dân làng/ cha-me đổi áo phú hộ, thêm râu tóc)
- [x] chu-quyen — **Chu Quyền** (Nguyên Thiên phái): thanh niên **áo trắng** · [x] lao-gia-dan-vo-phong — lão ~70 Vô Phong Cốc **giả đan**, mắt tinh, + 17 đệ tử áo đỏ thẫm (nhân bản) · [x] nu-de-tu-hop-hoan — nữ dẫn đầu Hợp Hoan Tông (áo hồng) · [x] dao-nhan-phieu-mieu-truc-co — thanh niên áo trắng Phiêu Miểu Tông
- [x] lieu-mi-truc-co — **Liễu Mi** Trúc Cơ + **phất trần sợi như tóc trắng, cán như ngọc đen** (biến thể lieu-mi) · [x] lieu-phong-30t — Liễu Phong ~30 · [x] ma-su-huynh — lão **Mã sư huynh** Huyền Đạo Tông (Trúc Cơ trung kỳ, mặt âm)
- (Mac 02/01/2027) Tên tệp: do-tran · thi-khoi-long-den · thanh-nien-ao-hoa · su-huynh-thien-dao · su-ty-thien-dao · khai-minh · vuong-dao · vuong-dao-muoi · vuong-trac-24t · vuong-hao-truong-thanh · cha-vuong-trac · tam-tham · tu-thuc · tam-thuc-to (tam-thuc dùng mẫu có sẵn) · chu-quyen · lao-gia-dan-vo-phong · de-tu-vo-phong · nu-de-tu-hop-hoan · dao-nhan-phieu-mieu-truc-co · lieu-mi-truc-co · lieu-phong-30t · ma-su-huynh. Còn thiếu: đạo cụ **phất trần** (phim-3d dựng bằng code).
- Phim-3d lo: **hàn hoả** lam lạnh trong vỏ kiếm, hang 16 cột + cầu lửa, **cửa tròn truyền tống**, **Quyết Minh cốc** (sương, rừng, suối, vách bắc), **khói hồng** từ ngọc giản hồn, quan tài vỡ + thi khôi nuốt chủ (**không máu**: khí trắng rút khỏi người), thước ngọc xanh + linh chi đen + **độc phong đỏ**, **cổ kính** lớn thành cửa, **đại trạch Vương gia** + màn tím bao trạch + **hồn kỳ đen** có mặt người, cực cảnh (băng lam lan mấy chục trượng, tia sét bị đóng băng), **hạt gạo xanh** nổ vòng băng 300/1000 trượng, **Thiên Lôi Phong Hoả Tán**, cột sáng trận Huyền Đạo Tông.
- [x] (Tập 54; Mac: ly-son.vrm có sẵn, quần chúng đổi màu áo bằng `mau`) **ly-son** dùng lại mẫu Tập 22 (vài năm sau, vẫn Ngưng Khí, áo tím Huyền Đạo Tông, **đeo túi phồng**) · quần chúng Trúc Cơ **năm màu áo** (5 phái, 1 mẫu đổi màu) · phim-3d lo: **B83 hang/ thạch phủ vách cốc**, **hạt gạo xanh** (hạt nhỏ + quầng lớn, lõi tơ), **sóng băng tròn lan mặt đất** (300 trượng/ nghìn trượng), **người ẩn thân mờ nửa**, nội thị phóng sát thấy **tơ lam thẫm**
- [x] (Mac 02/01: đủ mẫu, không cần tạo mới) (Tập 55) dùng mẫu đã có (lao-gia-dan-vo-phong, de-tu-vo-phong ×17, nu-de-tu-hop-hoan, dao-nhan-phieu-mieu-truc-co, lieu-mi-truc-co, lieu-phong-30t, ma-su-huynh) · phim-3d lo đạo cụ: **Thiên Lôi Phong Hoả Tán** (ô ba tấc hoạ tiết lửa vàng, bung ra gió xoáy + lửa tách khỏi ô), **phất trần** (sợi như tóc trắng, cán ngọc đen); bối cảnh **B84**; hiệu ứng **lửa đông trong băng vẫn sáng**, **cột sáng tròn trận pháp**

## Chương 111–116 (lô mới — Tập 56 →; chương 117+ là VIP trả phí, chưa đọc)
Mô tả: `truyen/tom-tat-chuong-111-116.md`.
- [x] (Mac 02/01: `"co": 5.6` = ~3 trượng, `toa-thien` + `cao` để lơ lửng, kèm `hao-quang`; ảnh thử thu-3d/nhan-vat/nguyen-anh-tu-do-nam-xem.jpg; biến người khác thành hồn trong suốt: thu-3d/trong_suot.py) nguyen-anh-tu-do-nam — (Tập 56) **nguyên anh Tư Đồ Nam**: người khổng lồ **cao ~3 trượng** ngồi xếp bằng lơ lửng; **tướng mạo bình thường** mà khí **âm trầm**; thân **nửa trong suốt** (vật liệu trong, lam trắng), **ngực gần trong suốt hẳn**, bên trong gợn linh khí; nhắm mắt, thân chợt sáng chợt tối (có thể dùng mẫu tu-do-nam phóng to + vật liệu trong suốt)
- [ ] (Tập 56) phim-3d lo: bối cảnh **B85 mộng cảnh không gian** (xám mờ vô biên, tầng mây xám đen đè thấp, **vô số vật sáng thanh dài** trôi — điều khiển xếp hình/ tản/ tụ/ xếp thành **cửa**), **kiếm mới** (nhỏ nửa, chuôi gần mất 1:15, vệt máu, tơ băng chớp tắt), chuỗi hiệu ứng tế kiếm (hàn dịch bọc → huyết vụ → phù máu → đổi màu đỏ sẫm/ tím → khói trắng)
- [x] (Tập 57) **tan-hai** — lão tổ Phiêu Miểu Tông: lão áo trắng, râu dài, mặt vuông âm trầm · **thuong-quan-van** — lão tổ Nguyên Thiên phái: béo trắng, mắt híp, cười xã giao · **lao-mat-den-vo-phong** — Nguyên Anh Vô Phong Cốc: lão **mặt đen**, không biểu cảm, áo đỏ thẫm · **nhan-khoi** ×5 — đệ tử Thi Âm Tông dung hợp thi khôi: áo đen, **mắt đỏ rực**, da tái, âm hàn khí (biến thể de-tu-thi-am) · tán tu/ tiểu phái ×30 (áo vải, 1 mẫu đổi màu) · đệ tử Phiêu Miểu ×8 (áo trắng) · phim-3d lo: **B86 ngoài Quyết Minh cốc** (đồi, phường thị lều vải, miệng hồ lô hai núi, lối nhỏ, **trận bát giác**), **hồn kỳ** (cờ đen nhỏ có đốm hồn vàng — bóp tan thành khói), vòm sáng chặn thần thức, vòng sáng truyền tống dựng đứng → **MAC XONG nhân vật 02/01/2027**: tan-hai, thuong-quan-van (mắt híp + cười: đặt `bieucam_co {happy:0.45}`), lao-mat-den-vo-phong, nhan-khoi + nhan-khoi-2 (tóc dài / tóc búi, xen nhau cho đủ 5), tan-tu (đổi `mau` cho 30 người, xen dan-lang-1/2, vuong-dao), de-tu-phieu-mieu (8 người, xen dao-nhan-phieu-mieu-truc-co); ảnh `*-xem.jpg` cùng thư mục. Còn lại B86 + hồn kỳ là phần phim-3d.
- [ ] (Tập 58) **Vương Lâm giả** (Thiên Huyễn Biến): dùng mẫu vuong-lam-27t-ao-den + biểu cảm lạnh/ tà, **tóc bay ngược** (gió lốc quanh người) · phim-3d lo: **hồn phiên** (đại kỳ bảy thước, mặt người khói xám gào không tiếng, du hồn chỉ có đầu), **rồng tím** khổng lồ (chui ra từ thân người, gầm sóng âm), **muỗi máu** từ huyết vụ, **vòng hắc quang giao long** + **màng vực ngoại** (xác/ pháp bảo trôi phía sau) + **linh vụ trắng** từ bốn phía, **nguyên anh một thước** ló trên đầu, chữ cảnh giới nổi đổi liên tiếp; bối cảnh **trong thông đạo** sau trận bát giác (B86 — lối tối giữa hai núi)
- [ ] (Tập 59) **hồn cha/ hồn mẹ Vương Lâm**: bóng sáng trắng mờ mang nét mặt mẫu cha-me (Tập 3/31), không thương tích; **khối băng hồn** lam trong nhỏ · **nguyên anh Đằng Hoá Nguyên** (tiểu nhân mặt lão ~1 thước, nhỏ dần) · **nội giáp vàng** dưới áo DHN (lộ qua góc áo rách) · VL27A **cụt tay phải** (tay áo trống, mép băng lam) · phim-3d lo: **lưới máu**, **tám cột đỏ lồng giam → tượng băng**, **thân tan thành bụi sáng xám** (thay mọi cảnh cắn nuốt — không máu), **thân nổ thành luồng sáng**
- [ ] (Tập 60) **Mã Lương** (ma-luong — thanh niên Trúc Cơ mặt trắng bệch, áo Chiến Thần điện Hoả Phần quốc) · **hán tử Cự Ma** (cu-ma-han-tu — trung niên cỡ người, **ấn hình cây búa giữa mi tâm**; = người khổng lồ Tập 49/57–59 thu nhỏ) · **xác tộc nhân Cự Ma** mặc giáp rách · tiểu sư muội (hình mờ) · phim-3d lo: bối cảnh **B88 vực ngoại chiến trường** (tím đen, cương phong xám, xác/ pháp bảo trôi, vết rách không gian trắng → khe đen hút người), **con thoi đỏ** (phóng lớn kéo người bay), **ngọc phù vực ngoại** (màn chắn gió), thân khổng lồ **thu nhỏ** → **Mac XONG 02/01/2027: ma-luong, cu-ma-han-tu** (có ảnh -xem.jpg); xác tộc nhân = dùng cu-ma-han-tu + `mau` xám; phần phim-3d còn lại chưa làm
- [ ] (Tập 61) tập không có người — phim-3d lo: bối cảnh **B89 hư vô trong vết rách** (đen tuyệt đối, nguồn sáng chỉ từ vật), **hồn lửa VL** (đốm lửa trắng lam, yếu → sáng → khối thần thức khổng lồ như sương lân tinh), **xác tổ ma Cự Ma** (khổng lồ, **đầu búa đen nổi trên trán**), **sinh vật khói hai sừng** xám tím (nhân bản), **thần thức lạ** đỏ sẫm + 3 khối khác màu, mảnh ký ức sáng ấm, trận đồ tự suy diễn, khe nứt rạn như băng
- [ ] (Tập 62) **Hứa Hạo** (hua-hao — thanh niên ~30, mắt âm trầm, Linh Vũ Tông Cự Lộc quốc, pháp bảo **xoa đen**) · **Cát Dương** (cat-duong — trung niên áo đen) · **Vương Lâm trong thân Mã Lương** = dùng mẫu **ma-luong** + mắt tinh quang lam, thần thái lạnh (**từ Tập 62 VL mang mặt Mã Lương**) · đạo cụ: lồng lớn úp thần thức, phi kiếm tím tự bay, ngọc giản truyền âm, bảng mười hạng (hồi ức) → **Mac XONG 02/01/2027: hua-hao, cat-duong**; đạo cụ chưa làm
- [ ] (Tập 63) **Chu Tử Hồng** (chu-tu-hong — nữ đệ tử Chiến Thần điện Hoả Phần quốc, áo đỏ cam, dáng điềm tĩnh môi hơi nhếch) + 2 sư huynh (quần chúng cùng áo) · **ba thôn hồn** (ba khối thần thức khổng lồ đỏ sẫm/ lục thẫm/ tím) · phim-3d lo: minh hoạ **Liên minh tu chân** (tinh không, chỉ vàng), **Chu Tước tinh** (tinh cầu đỏ cam, 108 cửa vực ngoại), **cây phả hệ các nước** (Cự Ma tộc → Thanh Long quốc → Triệu quốc), **lò luyện vũ trụ**, **vực ngoại sụp: lỗ hổng đen nuốt không tiếng** → **Mac XONG 02/01/2027: chu-tu-hong**; 2 sư huynh dùng ma-luong đổi `co`/tóc; phần phim-3d chưa làm
- [ ] (Tập 64) **Dương sư huynh** (duong-hung — sư huynh già nhất Chiến Thần điện, áo đỏ cam) · **Lâm Đào** (lam-dao — đệ tử Chiến Thần điện, mắt lấp loé) · **du hồn biến dị** (hai sừng, thân đục nhiều lớp, thấp thoáng mặt người) · VL-ML: **vạt áo trước ngực dính máu khô** · phim-3d lo: bối cảnh **B90 truyền tống trận lớn** trong vực ngoại (đài đá lơ lửng, **quầng sáng trắng úp như bát**, vòng xác khô xám lơ lửng ngoài quầng), ngọc phù tư cách Hoả Phần quốc (đỏ cam)
- [ ] (Tập 66) phim-3d lo: **tơ đen pháp tắc giới luật** (sợi đen bóng chớp nhanh trên quầng truyền tống), **nghìn du hồn tan như gió lốc**, du hồn hoá tro, **Quy Giáp Huyền Diệt trận** (vẽ ký hiệu bằng bột linh thạch giữa không → 49 ký hiệu vàng kim khảm vào **trận nhãn pha lê**, dán mi tâm → gợn sóng vô hình quanh người), nổ huỷ diệt tím đen trong thức hải · quần chúng trong trận: 1 nữ tu khóc, 1 tu sĩ bị nuốt (xa)

## Bản cũ — tập 22–31 viết lại (02/01/2027, chủ dự án chốt nguồn chuẩn = bản cũ; thêm tập 25b, 25c, 30b)
- [x] duong-nghi — **Dương Nghị** (nhị sư huynh Huyền Đạo Tông, đấu VL ở Tập 25b) · [x] me-vuong-hao (hình mờ) · Trương Nhân = người mặt vàng Tập 3 (gọi tên ở Tập 25b–c) · Chu Bằng giữ mã TNB → **Mac XONG 02/01/2027**
- [x] thuong-quan-truong-lao — **trưởng lão Thượng Quan** (Trúc Cơ, áo vải lam, mặt khô gầy — biến thể cam-bao-lao) · giọng **sư tổ** (không hiện hình — dùng giọng luu-van-cu) → **Mac XONG 02/01/2027**
- [x] tong-duc · dai-han-mat-den · hai cường giả Huyền Đạo Tông (1 mẫu) · **chu-bang-hac-bao** · **chu-bang-khoi-loi** (khôi lỗi: mắt đờ, phù trên trán) · Trương Cuồng mặc áo Huyền Đạo Tông → **Mac XONG 02/01/2027**: tong-duc, dai-han-mat-den, `cuong-gia-huyen-dao` (hai cường giả), chu-bang-hac-bao (khăn đen bịt nửa mặt, da đen bụi), chu-bang-khoi-loi (phù vàng trên trán, mắt lục), `truong-cuong-huyen-dao`
- [ ] phim-3d lo bối cảnh: B42 **đan phòng + lò đan khổng lồ** (25c) · B47n nội điện · B52c **cấm địa Thương Tùng** (đá lởm chởm, lầu các cổ) · B52t **Tàng Kinh Các** 4 tầng (ngọc giản lơ lửng tầng hai) · B54a núi lẻ · B54b trời mây đen (chở rết) · B54c **Tượng Xà sơn** + môn phủ · B55a đại thụ ngoài làng · B55b hang
- [ ] đạo cụ: ngọc bội tím (mở cấm địa), ấm đất + chén sứ, ngọc giản nhãn đỏ, hồ lô đỏ, chuông đen, bình dịch thể, ngọc giản mở cửa, **bình nước sông** (đổi lấy độc rết)

## Ghi chú từ phim-3d (01/01/2027)
- [x] (Mac đã xuất lại, giấy phép mới: thương mại doanh nghiệp + cho sửa/phân phối lại + ai cũng dùng được) vuong-lam-15t.vrm hiện có meta `commercialUsage: personalNonProfit`, `modification: prohibited`, `avatarPermission: onlyAuthor` → KHÔNG đăng kiếm tiền được. Nhờ xuất lại (VRoid: Xuất VRM → Giấy phép: cho phép thương mại (doanh nghiệp), cho phép chỉnh sửa, ai cũng dùng được), và đặt như vậy cho mọi nhân vật sau.

## 🧰 Công cụ mới (phim-nghien-cuu 02/01/2027) — việc nặng, chạy trên Mac, không gấp
Tài liệu: `.claude/skills/phim-3d/tu-the.md` §6, `vrm.md` §4, `thu-3d/de-xuat/README.md`.
1. **Động tác mocap miễn phí → .vrma** (đi, chạy, ngồi, ngã, võ thuật):
   - Nguồn: CMU Graphics Lab Motion Capture Database (http://mocap.cs.cmu.edu, bản BVH). Điều khoản gốc: dùng được trong sản phẩm thương mại, **cấm bán lại dữ liệu**; ghi "motion data from mocap.cs.cmu.edu" vào thẻ ghi công. KHÔNG lấy bản đóng gói lại gắn CC BY-NC (vd 4TU). KHÔNG dùng Bandai Namco dataset (NC-ND).
   - Chuyển: `git clone https://github.com/vrm-c/bvh2vrma` (MIT, VRM Consortium) vào thư mục ngoài repo → `npm i && npm run dev` → kéo BVH vào trang → tải `.vrma`. Đặt vào `thu-3d/dong-tac/<ten>.vrma` (đặt tên tiếng Việt: di-bo, chay, ngoi-xuong, nga-sau, dam-chuong…), mỗi tệp ≤ 1 MB, chỉ lấy đoạn cần.
   - Ghi nguồn từng tệp (số subject/ trial CMU) vào `thu-3d/GIAY-PHEP.md`. Commit `.vrma` + push; phim-my-thuat thêm hành động `vrma` vào engine.
2. **Động tác từ video tự quay (MediaPipe + Kalidokit)** — cho đòn thế tiên hiệp không có trong CMU:
   - Chỉ dùng **video tự quay** (người nhà diễn trước điện thoại), không lấy video người khác (bản quyền).
   - Gói: `@mediapipe/tasks-vision` (Apache-2.0, Google) PoseLandmarker + `kalidokit` (MIT) cài cục bộ vào một thư mục thử trên Mac. Trang web mở video, tua **từng khung** (video.currentTime += 1/24, chờ seeked), chạy PoseLandmarker `detectForVideo`, `Kalidokit.Pose.solve(...)` → lưu góc xương mỗi khung ra JSON `thu-3d/dong-tac/<ten>.json`, lọc rung bằng trung bình trượt 3–5 khung.
   - ĐÃ LOẠI: XR Animator/ SystemAnimator (CC BY-NC-SA).
   - Việc này thử sau khi mục 1 chạy ổn; báo kết quả vào `xuat/NGHIEN-CUU.md`.
3. **Render thử đề xuất** (nháp 480p): N8AO (che khuất môi trường) và nhịp anime `nhip: 2` — chỉ khi phim-my-thuat đã tích hợp vào engine; so bản có/ không rồi chấm tiêu chí #1, #4.

## Cầm nắm (phim-my-thuat 02/01/2027) — LÀM TRƯỚC khi render lại các tập
1. `git pull`, rồi trong `thu-3d/`: `node dung_tap.mjs mau-chuan --w 854 --h 480 --chi m05` (shot mẫu cầm nắm: bữa cơm — mẹ gắp vào bát con, cha hút tẩu).
2. Tự soát nháp m05 theo `xuat/LOI-CAM-NAM.md` (mục "Cách soát": đồ nằm trong tay, ngón ôm, hướng đúng, không xuyên, hai tay chạm vật). Chưa đạt → ghi vào LOI-CAM-NAM.md cho máy chủ sửa, KHÔNG render tập.
3. Đạt → RENDER LẠI VÌ CẦM NẮM theo danh sách trong `xuat/TIEN-DO.md` (nháp 480p → soát → bản nét), kể cả tập 1–24 đã có bản nét; thay bản trên Releases.
4. Khi render, nhật ký `kiem/tap-NN.txt` có `KIEM cầm nắm: …` (đạo cụ chưa có điểm cầm/ lẫn vào thân) → commit kèm để máy chủ thêm điểm cầm.
