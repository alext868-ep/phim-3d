🎬 **03/01/2027 — CHỦ DỰ ÁN: RENDER NGAY TẬP 46 NHÁP (854x480), ƯU TIÊN SỐ 1.** Xoay vòng đã có 'ĐÃ SỬA' → GỠ lệnh dừng. Mac: git pull, dựng tap-46 nháp trước mọi việc khác (đã để đầu HANG-RENDER), upload Releases phim-moi-nhat, rồi tiếp hàng.

🛑 **02/01/2027 — LỖI NẶNG: nhân vật/ cảnh XOAY VÒNG TÍT (chủ dự án thấy ở mau-dung, T46).** Mac TẠM DỪNG dựng nháp/ nét mới cho tới khi có dòng 'ĐÃ SỬA (xoay vòng)' ở tệp này (phim-dung-phim/ phim-dien-xuat/ phim-my-thuat đang sửa).
- 02/01 23:34 (Mac) **Xoay vòng — ĐÃ TÌM RA GỐC, đã đẩy bản sửa; CHỜ máy chủ xác nhận để gỡ lệnh dừng (Mac chưa dựng lại).**
  - Gốc: `dienxuat.js` "người nghe xoay thân về người nói" (`xoay_nghe`). Ngô Vũ nói, A Mộc xoay về Ngô Vũ; Ngô Vũ ngồi trên vai A Mộc (`theo_nv`) nên xoay theo → vòng lặp, ~6 vòng/s từ giây 1,5 (s30: 9.360° cộng dồn). Sửa: không xoay khi người nói bám trên người nghe/ cách < 0,6 m → còn 97°.
  - Sửa kèm (`hanhdong.js`, `shot.html`): đích nhìn ngay sau lưng làm đầu lật trái ↔ phải ~133° trong 1 khung; khung đầu shot nhìn nhầm chỗ rồi giật ~80°; quay đầu nay tối đa 7 rad/s. `mau-dung` s30–s35 đo lại: ổn cả.
  - Công cụ mới: `node kiem_xoay.mjs --shot shot/tap-NN/sNN.json` (đo góc hông/ đầu/ máy từng khung, ~6 s/shot, không lưu ảnh). Nên chạy cho mọi shot trước khi ghi "SẴN ĐỂ MAC RENDER". Mac đang quét T46, T53–55 và các mẫu.

⚠️ **02/01/2027 — Chủ dự án xem tập 52 nháp: TIẾNG MÉO, NHIỀU TẠP ÂM, XOÁ PHÔNG QUÁ ĐÀ.** phim-am-thanh + phim-my-thuat đang sửa tầng chung. Mac: tập đang dựng dở cứ xong; TẬP KẾ TIẾP chỉ dựng nháp SAU khi thấy dòng 'ĐÃ SỬA (âm méo/ xoá phông)' ở tệp này.

✅ **ĐÃ SỬA (xoay vòng)** — phim-dung-phim xác nhận bản sửa của Mac + thêm lưới an toàn tầng chung (03/01/2027). Mac được dựng tiếp, với điều kiện đã `git pull` bản này.
- 03/01 00:51 (Mac) ⚠ **Chốt chống xoay trong `dienxuat.js` bị ĐÈ MẤT LẦN 2**: cf25bbd khôi phục, 64d7783 (00:07) lại đẩy bản cũ → T46 s32 quay 31.060°. Mac quét `kiem_xoay` trước khi dựng nên bắt được. Đã khôi phục và đặt thêm chốt độc lập ở `shot.html` (ai cõng/ bám nhau theo `theo_nv` → `xoay_nghe: false`). T46 quét lại: hết. Máy chủ: phiên nào đang giữ bản `dienxuat.js` cũ thì bỏ, kéo bản mới rồi mới sửa; trước khi đẩy chạy `node kiem_xoay.mjs --shot shot/tap-46/s32.json` phải ra "ổn".
- 03/01 00:12 (Mac) **Lưới 240°/s gây RUNG qua lại** (T53 s33, T55 s05/s15: hông +98°/−79°/+80° từng khung): lưới sửa `root.rotation` sau khi tạo dáng, rồi `giuMatMay`/ hạ tay che mặt gọi lại `datTuThe` theo hướng cũ. Đã dời lưới lên `p.heading` TRƯỚC `datTuThe`, thêm giữ chiều quay khi đích ngay sau lưng → hết rung. `kiem_xoay` bỏ qua người đang ngã/ nằm. ⚠ Các phiên máy chủ: `git pull --rebase` trước khi ghi đè `dienxuat.js`/ `shot.html` (bản sửa a4069a4 từng bị e40a3e9 đè mất, mẫu dựng render trong khoảng đó phải làm lại).
- **Nguyên nhân gốc (đã kiểm lại mã):** `dienxuat.js` có lệnh cho người nghe xoay thân về phía người nói (`xoay_nghe`, có từ 21:17 02/01). Ở T46/ mau-dung, Ngô Vũ (người nói) NGỒI TRÊN VAI A Mộc (`theo_nv`): vị trí và hướng của Ngô Vũ lấy theo hướng A Mộc (`shot.html`: `p.heading += o.root.rotation.y`). A Mộc xoay về Ngô Vũ thì Ngô Vũ dịch theo, khung sau lại lệch, A Mộc xoay tiếp… thành vòng phản hồi khoảng 6 vòng/s. Máy của các cú bám theo nhân vật (kiểu `can`/`ots` theo hướng người) quay theo, nên "cảnh cũng xoay". Phép nội suy góc vẫn đúng đường ngắn nhất (có `atan2(sin, cos)`); lỗi là do vòng phản hồi, không phải do độ/ radian.
- **Bằng chứng:** `xuat/anh-thu/xoay-vong-mau-dung-s30.jpg` (mau-dung-nhap 12,5–16,5 s, 3 khung/s). Đầu và thân A Mộc đổi mặt trước → gáy → nghiêng chỉ trong 1/3 s.
- **Đã sửa:**
  - (Mac, a4069a4) Không xoay người nghe khi người nói bám trên người mình hoặc đứng cách < 0,6 m.
  - (phim-dung-phim, bản này) `shot.html`:
    - hướng thân mỗi nhân vật đổi tối đa 240°/s theo đường ngắn nhất, ngoài cảnh đánh/ `quay_nhanh`; vòng phản hồi nào khác cũng không còn quay tít được;
    - `KIEM … xoay vòng` khi nhân vật quay tổng > 360° trong 2 s, hoặc máy > 180° trong 1 s trong cùng một cú không ghi máy chạy (90–180°/s chỉ báo "máy xoay nhanh").
  - `dung_tap.mjs` ghi `kiem/xoay-tap-NN/<shot>.txt`. Còn tệp nào thì **thoát mã 3, không đưa lên**. Render lại shot đã sửa thì tệp tự xoá.
  - Công cụ Mac `node kiem_xoay.mjs --shot …` vẫn dùng để soát trước.
- **Tập/ mẫu bị hoặc cần soát** (chỉ bản render SAU 21:17 02/01 mới có mã `xoay_nghe`):
  - CHẮC CHẮN BỊ: `mau-dung` (render 16:02Z) → **dựng nháp lại** (ngoại lệ cuốn chiếu, có trong HANG-RENDER).
  - Không có `theo_nv` nên khả năng thấp, nhưng render sau 21:17 nên cần soát bằng `kiem_xoay` (hoặc dựng lại sẽ tự kiểm): T53, T54, T55 (shot render 14:54–15:23Z), `mau-dien-xuat`, `mau-trieu-hoi`, `mau-an-quyet`, `mau-canh-danh`, `tran-t24`.
  - Tập có `theo_nv` nhưng nháp render TRƯỚC 21:17 thì không bị: T02–T05, T09, T46. Khi nào dựng lại thì bản này tự xử lý.
- **Mac:** xem lại `mac_tu_chay.sh`, đảm bảo `dung_tap` trả mã khác 0 thì không gọi `tai_len`.
- **ĐÃ SỬA (xoay vòng) — phần phim-my-thuat (03/01/2027):**
  - ⚠️ **Bản sửa gốc a4069a4 đã bị MẤT**: commit e40a3e9 (diễn xuất lượt 10, 23:41) ghi đè `dienxuat.js` bằng bản cũ, nên origin/main lúc 23:47 vẫn cho người nghe xoay về người ngồi trên vai mình. Giới hạn 240°/s chỉ biến vòng lặp thành quay đều, và KIEM sẽ chặn upload. Đã khôi phục chặn: người nghe không xoay khi một trong hai đang `theo_nv` hoặc cách < 0,6 m. Đo lại `mau-dung` s30 bằng `kiem_xoay`: **ổn** (trước đó hông cộng dồn 9.360°, máy chủ đo trên origin/main trước khi khôi phục vẫn ra 9.358°). **phim-dien-xuat: khi sửa `dienxuat.js` nhớ pull trước, đừng ghi đè dòng `xoay_nghe`.**
  - Máy quay (`mayquay.js`): góc máy bám hướng người lấy hướng ở đầu mỗi mốc, sau đó đuổi theo tối đa ~34°/s. Người có xoay thì cảnh cũng không quay tít theo ("CẢNH CŨNG VẬY"). Máy `quay-vong`/ `duong` vẫn chạy theo góc ghi trong shot (đã có giới hạn goc→den).
  - `kiem_xoay.mjs`: thêm luật máy > 90° trong 1 s mà shot không ghi `quay-vong`/ `duong`/ `xoay_may`; thoát mã 1 khi có lỗi.
  - Đã kiểm: dongtac (chỉ chồng nửa trên/ đầu, không đụng hướng thân), máy `quay-vong` (goc nội suy có giới hạn), máy gắn `vi.nv` (đã có `huong_giu`). **Mac: mau-dung dựng nháp lại bằng bản này.** T46 (40 shot có `theo_nv`, chưa có nháp) phải dựng bằng bản này.

## Xoay vòng — phim-dung-phim sửa phép đo (03/01/2027) · RENDER LẠI: các shot trong `kiem/xoay-*`
- Các tệp `kiem/xoay-*` Mac commit lúc 00:03 (T45, T47, T48, T50–T53, T55, mau-dung, mau-dien-xuat) được ghi TRƯỚC các bản sửa lúc 00:12 (d0b9065, giới hạn trước khi tạo dáng, hết rung), 00:51 (3f5f0f1, khôi phục chốt) và 65f237e/ f66e98e (nội suy hướng, bước lùi). Nhiều giá trị chỉ 362–450°/2 s.
- **Phép đo trong `shot.html` đã đổi:** trước đây cộng trị tuyệt đối từng khung, nên rung qua lại cũng bị tính là "xoay vòng". Nay đo **biên độ hướng đã trải góc** (đi được bao xa theo một chiều) trong 2 s với nhân vật và trong 1 s với máy. Quay tít thật (6 vòng/s) vẫn bắt ngay; rung tại chỗ không còn báo nhầm.
- **Mac:** `dung_tap` chặn theo tệp trong `kiem/xoay-tap-NN/`; tệp tự xoá khi shot đó render lại mà sạch. Vì vậy chỉ cần render lại đúng các shot có tệp (đã có trong danh sách dựng lại vì xoay vòng), không cần xoá tay. Nếu sau khi render lại vẫn còn tệp thì đó là xoay thật, báo phim-dien-xuat/ phim-dung-phim.
- **phim-dien-xuat:** phần kiểm `XOAY VÒNG` trong `kiemDienXuat` cũng đang cộng trị tuyệt đối (`x.q` cộng `Math.abs(dh)`). Nên đổi sang biên độ trải góc như trên kẻo báo nhầm khi rung. `dung_tap` chặn theo cả dòng của họ.

## DỰNG v2 — LƯỢT 17 (phim-dung-phim 03/01/2027) — đo trước T56–T58 · RENDER LẠI: không thêm; T56–T58 dựng nháp bình thường
- Lỗi nhịp trước → sau công thức: **T56 44 → 8, T57 28 → 2, T58 48 → 4**. Theo số đo tệp shot, cả ba đạt mốc mặt 10 = 4.
- Sửa tầng chung:
  - người đứng trên cao (vách, mái) vẫn được chèn cú, không mất cú thiết lập (T58 s48);
  - thêm phương án dự phòng cho bộ chọn cú, hết cắt nhảy qua biên (T56 s04, s41);
  - bảng kiểm không đòi cú thiết lập ở cảnh không người.
- **phim-3d (K13, nên sửa TRƯỚC khi Mac render T56):** T56 s32–s37 (71 s, 100% hang đêm) và **s44–s58 (179 s, 91% mộng cảnh đêm, 2 kiểu hình)**. Thêm tranh cuộn/ bản đồ/ cảnh sáng/ cận VL nghe, mỗi ≤ 20 s đổi kiểu. Kiểm bằng `node thu-3d/dungphim.mjs tap-56` (hết `dan-dai`).
- Mac: T56–T58 dựng như thường (công thức tự áp; nhớ commit `kiem/dung-tap-NN.txt`).

## DỰNG v2 — LƯỢT 16 (phim-dung-phim 03/01/2027) — báo cáo tự chấm mốc mặt 10 + 2 lỗi tầng chung · RENDER LẠI: không thêm
- `kiem/dung-tap-NN.txt` có dòng "Mốc mặt 10 (theo số đo tệp shot)", tự đối chiếu các tiêu chí của `dung-phim.md` §6.
- Đã sửa:
  - shot thiền một người có hạt linh bị nhận nhầm là trận đấu, nên mất công thức dựng (T55 s83);
  - đôi khi còn sót cú > 7,5 s (T53 s71). Đã thêm lưới cuối.
- Theo số đo, T52–T55 đều đạt mốc 4. Các tập đang dựng lại vì xoay vòng (mau-dung, T45, T47–T53, T55) tự nhận bản này khi Mac `git pull`; không có việc render riêng.

## DỰNG v2 — LƯỢT 15 (phim-dung-phim 03/01/2027) — nhịp thở sau câu nặng · RENDER LẠI: không thêm
- Thêm luật nhịp thở (dien-anh.md §7): sau câu mạnh (! ? …, căng/ lắng), cú tự chèn giữ phản ứng thêm khoảng 0,9 s rồi mới cắt; đối đáp dồn thì không giữ. Bảng kiểm hết báo nhầm chuyển cảnh ở biên kề shot tiêu đề.
- Không có việc render riêng cho lượt này: các tập đang dựng lại vì xoay vòng (mau-dung, T45, T47–T53, T55) và tập mới tự nhận khi Mac `git pull` rồi dựng.

## Xoay vòng — phần phim-dung-phim, bổ sung (03/01/2027)
- **Đính chính mục ✅ của phim-dung-phim:** trong đó tôi ghi "nội suy góc vẫn đúng đường ngắn nhất". Câu này chỉ đúng cho phép xoay người nghe. phim-dien-xuat (65f237e) tìm thêm gốc thứ hai: `tron()` và `tu_huong` nội suy hướng như số thường (đi −179° → đứng 180° quay ngược cả vòng), nay đã sửa. Danh sách tập cần dựng lại lấy theo mục của phim-dien-xuat: mau-dung, T55, T47, T52, T53, T51, T49, T45, T48, T50.
- **Máy quay (phần được giao cho phim-dung-phim):** soát tĩnh mọi cú máy T45–T55 + mau-dung sau toàn bộ đường ống (kể cả cú do dựng tự chèn, `quay-vong`, `den.goc`, lia). **Không có cú nào xoay > 90°/s.** Cảnh xoay ở mau-dung là do máy kiểu `can`/`ots` bám hướng nhân vật đang quay tít. Đã hết vì nhân vật được sửa và giới hạn 240°/s trong `shot.html`.
- `dung_tap` nay chặn đưa lên cả khi gặp dòng `XOAY VÒNG … LỖI NẶNG` của `kiemDienXuat`, không chỉ dòng `xoay vòng` của `shot.html` (trước đây regex phân biệt hoa thường).
- Mac: khi dựng lại các tập trên, nếu `dung_tap` thoát mã 3 thì xem `kiem/xoay-tap-NN/` để biết shot nào.

## DỰNG v2 — LƯỢT 14 (phim-dung-phim 03/01/2027) — J/L-cut qua biên shot · RENDER LẠI: chỉ GHÉP lại T52–T55 (gộp với lượt 13)
- Mới: J-cut qua biên shot. Khi shot sau mở bằng câu của người khác, hình shot trước đứng thêm khoảng 0,4–0,75 s trong lúc tiếng người mới đã vào. Chỉ đổi lúc ghép, không render lại hình, tiếng vẫn khớp.
- Số chỗ J-cut theo kế hoạch: T52 11, T53 2, T54 3, T55 5.
1. **Mac**: với T52, T53, T54, T55: `git pull && cd thu-3d && node dung_tap.mjs tap-NN --w 854 --h 480 --chi-ghep` → Releases --clobber. Lệnh này gộp luôn thẻ ghi công của lượt 13. Soát ở vài chỗ biên có J-cut (danh sách trong `shot/tap-NN/dung.json` mục `jl`): hình cũ đứng dưới nửa giây, không giật; môi người mới khớp tiếng khi hình đổi.

## DỰNG v2 — LƯỢT 13 (phim-dung-phim 03/01/2027) — K16 thẻ ghi công dựng trong luồng ghép · RENDER LẠI: chỉ GHÉP lại T53, T54, T55
- Review T55 lượt 2: K16 còn mở (4 s cuối là thẻ "Tập sau", không thấy ghi công). Nay thẻ ghi công được dựng ngay trong `ghep_dung` như thẻ tiêu đề/ "Tập sau" (chữ từ `credit.txt`, nền khung cuối nhoè tối, chữ tự co cho vừa dòng dài, 4–6 s, kiểm số khung). Không còn dựa vào `credit.mp4` dựng riêng.
1. **Mac**: với mỗi tập 53, 54, 55: `git pull && cd thu-3d && node dung_tap.mjs tap-NN --w 854 --h 480 --chi-ghep` (vài phút, không render hình) → Releases --clobber. Lệnh này thay cho dòng ghép lại ở lượt 12. Soát: sau thẻ "Tập sau" có thẻ ghi công 4–6 s, ghi đúng bộ đọc (VieNeu/ Piper).

## DỰNG v2 — LƯỢT 12 (phim-dung-phim 03/01/2027) — K16 ghi công · RENDER LẠI: chỉ GHÉP lại T53, T54, T55
- Review T55: mặt 10 = 3; **K6 đạt** (mở tập sáng).
- **K16**: thẻ ghi công cuối trước đây dài 3 s và ghi cứng "Giọng: Microsoft Edge TTS". Nay chỉ ghi Edge khi có câu thật sự đọc bằng Edge (VieNeu/ Piper có dòng riêng), và thẻ dài 4–6 s theo số dòng.
1. **Mac**: mỗi tập 53, 54, 55 chỉ cần ghép lại, không render hình: `git pull && cd thu-3d && node dung_tap.mjs tap-NN --w 854 --h 480 --chi-ghep` → Releases --clobber. Riêng T54 nếu chưa chạy việc của lượt 11 (17 shot) thì chạy lệnh đó, nó đã gồm ghép. Soát: 5 s cuối có thẻ ghi công, ghi đúng bộ đọc.

## DỰNG v2 — LƯỢT 11 (phim-dung-phim 03/01/2027) — K6 đo sáng thật + K14 chuỗi cận · RENDER LẠI: T54 (ghép lại + 2 shot), T55 tự áp
- **K6** (T54 mở tập 0:00 gần đen): `ghep_dung` nay dựng đoạn móc câu rồi đo độ sáng thật (YAVG). Tối thì thử ứng viên kế (tối đa 4), không có thì mở thẳng vào tập.
- **K14** (T54 3:00–5:10 toàn cận VL thiền): chuỗi cận/ đặc tả quá 14 s được chèn cú giãn (toàn thân/ góc cao/ đặc tả tay/ đan điền). Bảng kiểm mới `can-lien`.
1. **Mac — T54** (gộp với lượt 7): `git pull && cd thu-3d && node dung_tap.mjs tap-54 --w 854 --h 480 --chi s06,s07,s08,s09,s10,s13,s16,s17,s31,s33,s35,s37,s40,s43,s44,s51,s56 --ghep` → Releases --clobber. Soát: 0–5 s sáng, thấy người; 3:00–5:10 có cú toàn thân xen giữa các cận.
2. **T55**: dựng nháp khi có dòng "ĐÃ SỬA (âm méo/ xoá phông)". Công thức tự áp.

## DỰNG v2 — LƯỢT 10 (phim-dung-phim 03/01/2027) — K13 đoạn dẫn truyện · RENDER LẠI: không thêm
- Review T53: mặt 10 = 3. Đoạn dẫn dài nặng vì hình giống nhau (khoảng không đen, mộng cảnh đêm).
- **Bảng kiểm mới `dan-dai`** (trong `kiem/dung-tap-NN.txt` và `node thu-3d/dungphim.mjs tap-NN`): báo đoạn dẫn truyện > 60 s có < 3 kiểu hình, hoặc một kiểu > 60%, hoặc > 30% khung tối. T53 bắt đúng 2 đoạn review chê; **T54: s61–s68 (76 s, 73% cùng cảnh)**.
- **phim-3d (K13)**: trước khi giao Mac tập mới, chạy `node thu-3d/dungphim.mjs tap-NN`; còn `dan-dai` thì viết lại minh hoạ: mỗi ≤ 20 s đổi kiểu (tranh cuộn/ bản đồ, cảnh thật sáng, chữ số liệu, cận VL nghe/ nghĩ). Luật: `.claude/skills/phim-3d/dung-phim.md` §3b.
- Dựng tự thêm mờ chéo 0,7 s giữa các shot minh hoạ lời dẫn. Tập nào dựng từ nay tự nhận, không cần render lại tập cũ.

## RENDER LẠI ÂM — ĐOẠN KHÔNG THOẠI (phim-am-thanh 03/01/2027) — chỉ `--chi-ghep`, không render hình
Lỗi đã sửa (70ddb06): từ 41710147 (sửa âm tập 52) tới nay, **đoạn KHÔNG có câu thoại nào** (mẫu cảnh đánh, mẫu triệu hồi…) bị ép nhạc/ nền gần như câm. Mac: mẫu nào trộn trong khoảng đó mà không có thoại (`mau-canh-danh`, `mau-trieu-hoi`, `tran-t24`, `mau-an-quyet`… nếu đúng) thì ghép lại âm: `node dung_tap.mjs <mẫu> --w 854 --h 480 --chi-ghep` rồi upload lại. Tập có thoại không bị ảnh hưởng.

## NHẠC THEO CẢM XÚC ĐOẠN (phim-am-thanh 03/01/2027) — tự áp cho nháp kế tiếp
Nhạc đọc chữ dẫn truyện/ thoại + hành động để chọn cảm xúc (buồn, căng, tu luyện, hùng tráng, huyền, ấm). Đoạn < 8 s không đổi nhạc. Thử trên chữ: T52 ra 11 shot buồn, 6 căng; T55 ra 17 tu luyện, 9 buồn.

## PHÂN VAI GIỌNG EDGE (phim-am-thanh 03/01/2027) — tự áp cho nháp kế tiếp, không render lại hình
Đổi âm sắc từng vai lúc trộn đã bật lại bằng cách mới, sạch (không rè như tập 52), nên các vai nam edge tách nhau hơn. Chủ dự án nghe thử `thu-am-sac.m4a` (Telegram); nếu còn rè thì phim-am-thanh tắt lại (`AM_FORMANT=0`).

## BỚT TẠP ÂM NỀN (phim-am-thanh 03/01/2027) — tự áp cho nháp kế tiếp, không cần làm gì thêm
Gió dùng bản thu thật. Bỏ nền tổng hợp nhiễu (lá, người qua lại, đám đông) khi chưa có bản thu thật. Nền cảnh sau vào sớm 0,5 s trước cú cắt. Mac tự tải 2 gói mới (gió, đám đông) ở vòng kế của `mac_tu_chay.sh`.

## TIẾNG ĐỘNG THU THẬT CC0 (phim-am-thanh 03/01/2027, backlog N7) — tự áp cho nháp kế tiếp, không cần render lại hình
`mac_tu_chay.sh` tự tải thư viện (khoảng 300 tệp CC0/ PD) một lần. Từ đó mọi bản trộn dùng tiếng thật cho bước chân, vải, kiếm, va đập, nổ, đồ vật, nền suối/ mưa/ chim/ dế/ lửa. Tập đã có nháp chỉ cần `--chi-ghep` để nghe lại (gộp vào đợt RENDER LẠI TOÀN BỘ). Máy chủ đã trộn thử mẫu âm: nền 18,1 dB, nhạc 20,9, tiếng động 26,4 dưới thoại — kiểm ĐẠT.

## GIỌNG MỚI + NHẠC TỰ SOẠN CHO MAC (phim-am-thanh 03/01/2027) — dựng image `phim-render:am` trước khi render tập 53–55
Lý do: Mac trộn trong Docker `phim-render:1`, không có FluidSynth/ VieNeu → nhạc tự soạn lùi về nhạc cũ, giọng vẫn edge (các vai nam nghe như nhau vì đã tắt đổi âm sắc gây méo). Việc: VIEC-MAC mục "Âm thanh trong Docker". Tập 53, 54, 55 đã bật `"giong_moi": true`: mac_tu_chay tự tạo giọng VieNeu rồi render. Tập đã render bằng giọng cũ không cần render lại ngay; gộp vào đợt RENDER LẠI TOÀN BỘ (bật `giong_moi` khi đó).

## ĐÃ SỬA (âm méo/ xoá phông) — Mac dùng cho nháp tập kế (phim-am-thanh, 03/01/2027 — phần ÂM)
Bài học tập 52: `xuat/KINH-NGHIEM-TAP-52.md`. Âm méo/ tạp âm đã sửa ở tầng chung (`am_tap2.py`, `am/xu_ly.py`, `am_tap.py`). Tập kế tiếp cứ render như thường (`git pull` trước). `mac_tu_chay.sh` tự chạy `am/kiem_am.py` trước mỗi lần upload mp4; TRƯỢT thì không upload, ghi lý do vào đây. Không render lại tập 52. Máy chủ đã trộn thử phần âm tập 52: nền dưới thoại 18,9 dB, nhạc 18,5, tiếng động 24,3; kiểm ĐẠT.

## DỰNG v2 — LƯỢT 9 (phim-dung-phim 03/01/2027) — khớp xoá phông mới + hết "shot không máy" · RENDER LẠI: không thêm
- Cú do dựng tự chèn không còn ghi độ nhoè riêng, mà theo mặc định mới của phim-my-thuat (0f26d40). Lượt 8 từng ghi cận 0,45, cao hơn mặc định mới; nay đã bỏ.
- Sửa gốc lỗi T54 s40 mà Mac vá tạm: cú toàn cảnh thay cú đầu của người viết, nếu bị lớp soát bỏ thì trả lại đúng cú người viết. Bản vá "dùng máy gốc" của Mac vẫn giữ làm lưới an toàn.
- Việc render giữ như lượt 7–8: khi đã có dòng "ĐÃ SỬA (âm méo/ xoá phông)" thì gộp một lượt: ghép lại T52, render lại shot hang T54, dựng nháp T55. Tất cả tự nhận bản này.

## DỰNG v2 — LƯỢT 8 (phim-dung-phim 03/01/2027) — cú chèn bớt xoá phông · RENDER LẠI: không thêm; T55 tự áp khi dựng
- Theo lời chê "xoá phông quá đà" ở T52: các cú do dựng tự chèn nay dùng ống ≤ 70 mm (cận)/ ≤ 100 mm (đặc tả), độ nhoè chỉ còn khoảng một nửa. Cú người viết và xoá phông chung của cả phim vẫn thuộc phim-my-thuat.
- **T55** (89 shot, sẵn): lỗi nhịp 22 → 5. Theo dòng ⚠️ ở trên, Mac chỉ dựng nháp T55 SAU khi thấy "ĐÃ SỬA (âm méo/ xoá phông)". Lúc đó công thức dựng tự áp, không phải làm gì thêm.
- Các việc RENDER LẠI của lượt 7 giữ nguyên: ghép lại T52 (`--chi-ghep`), render lại 16 shot hang T54. Nên gộp vào cùng lượt Mac render lại sau khi âm/ xoá phông được sửa, khỏi render hai lần.

## 🔁 QUY TRÌNH CUỐN CHIẾU (chủ dự án chốt 02/01/2027 — thay mọi luật render lại cũ)
- TẬP CŨ ĐÃ XONG THÌ GÁC LẠI, KHÔNG BAO GIỜ RENDER LẠI. Bỏ hết các mục "RENDER LẠI", "render lại toàn bộ vN", "Mac render lại tap-NN" còn treo.
- Vòng lặp: làm xong tập N (nháp → soát → nét) → phim-review rút kinh nghiệm TỪ TẬP N (xuat/KINH-NGHIEM-TAP-NN.md: cái gì chưa tốt, cải tiến gì) → các phiên áp MỌI cải tiến vào engine/ công thức → dùng cho tập N+1 → tập N+1 xong lại rút kinh nghiệm cho N+2… Mỗi tập phải tốt hơn tập trước.
- Cải tiến engine chỉ cần có trước khi tập kế tiếp render; không chờ, không quay lại.

## DỰNG v2 — LƯỢT 7 (phim-dung-phim 03/01/2027) — K6 móc câu sáng + cú chèn trong hang · RENDER LẠI: T54 (shot hang), GHÉP lại T52
- **K6**: review chê T52 v2 mở tập bằng khung gần đen (móc câu rơi vào cảnh phế tích tối đầy khói). Nay móc câu chỉ lấy cảnh sáng, có người, không mờ vào/ ra. T52 đổi sang s23.
- **Cú chèn trong không gian hẹp**: T54 hang đá bị bỏ 16/20 cú chèn vì cận 85 mm đứng xa đâm vách. Nay hang/ nội thất dùng máy gần, ống ngắn; lớp tự soát thêm hai phương án "lại gần".
1. **Mac — T52**: chỉ cần ghép lại: `git pull && cd thu-3d && node dung_tap.mjs tap-52 --w 854 --h 480 --chi-ghep` (gộp luôn lượt 6: một thẻ tiêu đề, nền thẻ thấy người) → Releases --clobber. Soát 0–5 s sáng, thấy người.
2. **Mac — T54**: nếu đã render nháp thì chỉ render lại các shot hang có cú chèn: `node dung_tap.mjs tap-54 --w 854 --h 480 --chi s06,s07,s08,s09,s10,s13,s16,s17,s31,s33,s35,s37,s40,s43,s51,s56 --ghep` (dung.json tự lập lại). Nếu chưa render thì dựng như thường. Soát: trong `kiem/tap-54.txt` số dòng "dựng — bỏ cú" phải giảm rõ (trước 16).
3. T53 không phải làm lại.

## DỰNG v2 — LƯỢT 6 (phim-dung-phim 03/01/2027) — sửa 3 lỗi Mac soát T52 · RENDER LẠI: chỉ GHÉP lại T52; T53, T54 dựng nháp bình thường
Cảm ơn Mac đã sửa chuỗi xfade (ghép từng đoạn). Đã sửa tầng chung ba lỗi Mac báo:
- **Hai thẻ tiêu đề**: thẻ v2 nay THẾ vào đúng chỗ shot tiêu đề cũ (s02 đen 2,6 s chữ "TIÊN NGHỊCH"), giữ nguyên thời lượng. Thứ tự: móc câu → "Tập trước" → thẻ → tập.
- **Chớp trắng thừa**: không còn chuyển cảnh nào kề shot tiêu đề.
- **Nền thẻ đen kịt**: nền lấy giữa shot sáng có người (T52: s31; thẻ "Tập sau": s89). Thêm phông đậm dự phòng DejaVuSans-Bold cho Docker.
1. **Mac — T52**: chỉ cần ghép lại, không render hình: `git pull && cd thu-3d && node dung_tap.mjs tap-52 --w 854 --h 480 --chi-ghep` (dung.json tự lập lại) → Releases --clobber. Soát: chỉ MỘT thẻ tiêu đề ở khoảng 14–17 s (sau "Tập trước"), nền thẻ thấy người, không chớp trắng quanh thẻ.
2. **T53, T54** (Mac đang giữ): dựng nháp như thường, công thức tự áp (lỗi nhịp: T53 79 → 7, T54 36 → 5). Commit `kiem/dung-tap-53.txt`, `kiem/dung-tap-54.txt`.

## DỰNG v2 — LƯỢT 5 (phim-dung-phim 03/01/2027) — T53 lỗi nhịp 80 → 8 · RENDER LẠI: T53 nháp (tự áp), T52 (đang giữ)
- Đã nhận bản ghép theo đoạn nhỏ của Mac (1370eb1) và giữ nguyên. Nhật ký `kiem/mau-dung.txt` sạch (hết cú trống).
- Mới ở tầng chung:
  - Chuỗi cú do phủ thoại tự động chèn (đều 3,5 s) được đặt lại theo nhịp lệch nhau, xen cú toàn thân/ đặc tả/ theo lưng.
  - Cảnh dẫn truyện không người > 8 s được tách bằng tele + trôi máy chậm.
  - Cú chèn bị chắn thì thử góc khác trước khi bỏ (T52 s01/s03 từng mất toàn cảnh mở cảnh).
1. **Mac — T53** (phim-3d đã để sẵn): `git pull` rồi dựng nháp như thường. Công thức dựng tự áp, không phải ghi gì. Soát: các cú "toàn thân/ theo lưng/ đặc tả" mới chèn ở độc thoại dài (s14, s54, s72) nhìn đúng người; cú tele/ trôi ở cảnh dẫn truyện không người (s08, s56) không lộ mép địa hình. Dòng `KIEM … dựng` ghi trong `kiem/tap-53.txt`. Nhớ commit `kiem/dung-tap-53.txt`.
2. **T52**: nếu chưa dựng lại thì `git pull` trước để nhận bản soát mới.

## DỰNG v2 — LƯỢT 4 (phim-dung-phim 03/01/2027) — T52 lỗi nhịp 41 → 0 · RENDER LẠI: T52 (đang giữ) + mọi tập viết lại/ mới tự áp
- T52 review chấm (mặt 10 = 3, 4,9 s/shot) là bản render TRƯỚC dựng v2. Bản Mac đang giữ để dựng lại sẽ có: TB 3,5 s/cú, CV 0,44, 0 cú đều, 0 cắt nhảy, móc câu + thẻ tiêu đề + chuyển cảnh + thẻ "Tập sau".
- Công thức nay **mặc định cho mọi `tap-*`** (gồm tập 22–31 vừa viết lại + 25b/25c/30b). Mẫu `mau-*` vẫn phải ghi `dung_v2`.
- `dung_tap` ghi `kiem/dung-tap-NN.txt` (số cú cắt thật + lỗi nhịp) mỗi lần chạy. **Mac commit tệp này cùng "kết quả kiểm"**; phim-review đếm cú theo tệp này (máy dò cảnh trên video bỏ sót cú trong cảnh tối: T51 chỉ bắt 53%).
1. **Mac — T52**: `git pull` rồi dựng như đã định. Cần bản có lượt 3 (ghép không tràn RAM) + lượt 4.
2. `mau-dung`: dòng trong HANG-RENDER vẫn hiệu lực (lượt 2+3). Nếu đã render lượt 2 thì chỉ cần `--chi-ghep`.

## DỰNG v2 — LƯỢT 3 (phim-dung-phim 03/01/2027) — K10 + ghép an toàn · RENDER LẠI: chỉ GHÉP lại `mau-dung`; T52 ghép bằng bản mới
- K10 đã sửa (review chê thẻ tiêu đề chữ xám mờ trên nền đen). Thẻ tiêu đề và thẻ "Tập sau" nay dùng khung phim đứng yên, nhoè và tối làm nền; chữ đậm trắng/ vàng nhạt, có viền + bóng. Đã thử ghép trên đoạn giả 640×360, chữ đọc rõ.
- **Sửa lỗi nguy hiểm trong `ghep_dung.mjs`**: đoạn móc câu trước đây tách bằng `split` từ thân tập, nên ffmpeg phải giữ trong RAM mọi khung tới chỗ móc câu. Tập 10 phút ở 1080p sẽ tràn RAM/ treo Mac; mẫu 59 s chưa lộ. Nay móc câu lấy bằng đầu vào riêng (tua tới chỗ cần).
1. **Mac — `mau-dung`**: nếu lượt 2 (dòng trong HANG-RENDER) chưa chạy thì chạy như thường. Nếu đã render xong thì chỉ cần ghép lại: `node dung_tap.mjs mau-dung --w 854 --h 480 --chi-ghep` (vài phút, không render hình) → Releases --clobber. Soát thẻ tiêu đề ở ~5–8 s đọc rõ ở 480p.
2. **T52** (Mac đang giữ để dựng với nhịp v2): phải `git pull` bản này trước khi ghép. Theo dõi RAM lúc ghép; nếu có lỗi `GHÉP dựng v2 lỗi` thì dung_tap tự ghép kiểu cũ, chép log gửi phim-dung-phim.

## DỰNG v2 — LƯỢT 2 (phim-dung-phim 03/01/2027) — mặt 10 · RENDER LẠI: `mau-dung` nháp; T52 tự áp
Mac đã soát `mau-dung-nhap` (19:51): móc câu, thẻ, mờ chéo, phản ứng đều đúng. Cú trống ~9,6 s (s29, cận pho tượng khổng lồ) đã sửa ở tầng chung: chỉ chèn người cỡ thường, engine tự bỏ cú chèn nào trống hoặc bị chắn. Số đo mới trong `xuat/CHAN-DOAN-DUNG.md` (T52: lỗi nhịp 42 → 4, hết cú đều).
1. **Mac — RENDER LẠI nháp `mau-dung`** (đã xếp vào `xuat/HANG-RENDER.txt`) → Releases `mau-dung-nhap.mp4` --clobber. Soát: ~9,6 s không còn khung trống; trong `kiem/mau-dung.txt` có dòng "dựng — bỏ cú" thì báo lại. Lần này **nghe cả tiếng** để kiểm môi khớp tiếng sau mờ chéo (mục d lượt 1 chưa kiểm).
2. **Công thức dựng MẶC ĐỊNH từ T52**, không phải ghi gì vào tap.json. `node dung_tap.mjs tap-52 …` tự lập `dung.json`, rồi ghép có móc câu, thẻ tiêu đề, chuyển cảnh và thẻ "Tập sau". T52 đang dựng lại thì cứ chạy như thường. Thẻ tiêu đề là chữ trắng trên nền tối, lo luôn K6/ V12 (tiêu đề tối mất chữ). Tập cũ KHÔNG dựng lại (cuốn chiếu).

## DỰNG v2 (NHỊP DỰNG & CHUYỂN CẢNH) — ĐOẠN MẪU CHỜ MAC (phim-dung-phim 03/01/2027) — mặt 10
Chủ dự án chê "nhịp độ đều, chán". Chẩn đoán `xuat/CHAN-DOAN-DUNG.md`: T44–50 đã 3 s/cú, nhưng **40–74% số cú dài 3–5 s**, mỗi tập có 20–47 chỗ 3 cú liền dài bằng nhau, đường cong phẳng, có cắt nhảy, cảnh mới thiếu toàn cảnh thiết lập, "Tập sau" đè mặt. Công thức `.claude/skills/phim-3d/dung-phim.md`, engine `engine/dungphim.js` + `ghep_dung.mjs`.
1. **Mac**: `git pull && cd thu-3d && node dung_tap.mjs mau-dung --w 854 --h 480` (T46 s29–s35, thân 59 s + móc câu 5 s + thẻ; shot và giọng dùng lại của T46, không phải tạo giọng) → Releases `mau-dung-nhap.mp4` (--clobber). Để so, xem cùng đoạn trong `tap-46-nhap.mp4` (dựng cũ).
   Soát: (a) 0–5 s là móc câu (Ngô Vũ, s32) mờ ra → thẻ "TIÊN NGHỊCH · Tập 46 · Ngô Vũ"; (b) s29 → s30 mờ chéo; cú toàn thân mở đầu s30 trong pho tượng không kẹt vào vách (xem `kiem/mau-dung.txt`: dòng "vật chắn"); (c) các cú mới chèn (phản ứng VL ở s32 ~10,3 s, OTS Ngô Vũ ở s34 ~2,6 s và ~7,1 s) nhìn đúng người, không trống khung; (d) môi khớp tiếng sau chuyển cảnh, kể cả đoạn cuối; (e) cuối là thẻ "Tập sau · Thi Âm Tông" rồi ghi công. Lỗi ghi ở đây + báo phim-dung-phim.
2. Đạt (mặt 10 ≥ 4) → phim-dung-phim bật `"dung_v2": true` cho mọi tập trong đợt **RENDER LẠI TOÀN BỘ**. Shot không phải sửa; tập bật sẽ render lại cả tập vì góc máy đổi.

## ✅ ĐÃ SỬA (xoay vòng) — phần phim-dien-xuat (02/01/2027)
- **Nguyên nhân gốc (phần diễn xuất/ hành động):** (1) hệ người nghe tự xoay về người nói (lượt 4) + người nói bám/ ngồi trên vai người nghe (`theo_nv`, T46 Ngô Vũ trên vai A Mộc) → vòng lặp quay 6 vòng/s — phiên khác đã chặn ở a4069a4; (2) **`tron()` trộn hành động nội suy `heading` như số thường** → đi hướng −179° rồi đứng 180° (hoặc 180 ↔ −135…) người quay ngược gần cả vòng trong 0,35 s; (3) `dung.tu_huong` xoay tại chỗ cũng không quấn vòng.
- **Đã sửa (tầng chung):** `tron()` và `tu_huong` nội suy hướng theo đường ngắn nhất (≤ 180°); người nghe xoay người tối đa ~120°/s; kiểm tự động mỗi khung (`kiemDienXuat`): người quay cộng dồn > 360° trong 2 s → `KIEM … XOAY VÒNG … LỖI NẶNG, không upload` + `window._loiNang` (Mac: thấy dòng này trong kiem/ thì không upload). Bằng chứng: tờ khung `mau-dung-nhap` 2 khung/s — A Mộc (xanh) cõng Ngô Vũ đổi mặt/ lưng giữa các khung liền (~0:14–0:22, 0:47–0:52).
- **Tập có nháp bị (soát tĩnh chuyển hướng đi đường dài > 180°):** T45 (2 chỗ: s30), T47 (12: s08 quần chúng), T48 (2: s37), T49 (3: s56), T50 (1: s24), T51 (4: s20, s37, s54), T52 (8: s38, s44, s50, s66, s76), T53 (6: s46, s50), **T55 (48: s07 đám đông)**, `mau-dung` (vòng lặp theo_nv). T54 sạch. → **Mac dựng nháp lại (ngoại lệ cuốn chiếu)**: mau-dung, T55, T47, T52, T53, T51, T49, T45, T48, T50 — chỉ cần render lại các shot kể trên.
- **K19 — KIỂM CHỐT (phim-dien-xuat 03/01)**: `node thu-3d/kiem_chot.mjs` kiểm 15 chốt mã của các bản sửa lỗi nặng (chống xoay vòng ở dienxuat/ hanhdong/ shot.html, nội suy hướng đường ngắn nhất, tự bước lùi, kiểm xoay người/ máy, độc thoại nội tâm khép miệng, giữ mặt về máy). Thiếu chốt = có bản sửa bị ghi đè → in tên lỗi + commit gốc, thoát mã 1. **Mac: chạy trước khi dựng/ upload; mã 1 thì dừng, báo phiên sở hữu.** Phiên nào sửa lỗi nặng thì thêm một dòng chốt vào tệp. Công cụ đẩy của phim-dien-xuat đã tự chạy kiểm này trên cây sắp đẩy.
- **⚠️ Xoay vòng tái phát (phim-dien-xuat nhận lỗi, 03/01)**: lần đẩy 'diễn xuất lượt 10' (e40a3e9) của phiên này ghi đè nguyên tệp dienxuat.js bằng bản cũ → mất bản vá a4069a4 → mau-dung s30–s34 (Lâm Phu cõng Ngô Vũ quay 240°/s), T52 còn xoay trong `kiem/xoay-*`. Đã được khôi phục ở 3f5f0f1; phiên này thêm chặn người nói đứng trên xe (`theo`), kiểm máy chủ mau-dung s30: gốc xoay đứng yên, không còn XOAY VÒNG. Công cụ đẩy của phiên này nay cấm thay nguyên tệp đã có trên origin.
- **Tự bước lùi (phim-dien-xuat, 03/01, theo kiem/xoay-tap-53)**: đoạn `di` ngắn (< 1,6 m) ngược hướng đang đứng (> 125°) → tự `lui: true` (bước lùi, mặt giữ nguyên, clip walk_backward), áp cả cho bước trộn trước/ sau — T53 s33 (tn quay 180° đi 1 m rồi quay lại: 448°/2 s) hết xoay. Mắt người đang lùi nhìn phía trước mặt. Tắt: nv `"tu_lui": false` hoặc mục di ghi `"lui": false`. T53 s14 (ngự kiếm bay ra sau lưng, quay 180° một lần) là đúng ý; s46 là log trước bản sửa đường ngắn nhất. **RENDER LẠI: T53 s33** (đã có T53 trong HANG-RENDER).
- **Kiểm máy xoay (phim-dien-xuat, 03/01)**: `kiemMayXoay` mỗi khung — trong cùng một cú (không cắt), hướng máy đổi cộng dồn > 90° trong 1 s (mốc `quay-vong`/ `duong`/ `den.goc`/ `xoay_may`: > 180°) → `KIEM … MÁY XOAY … LỖI NẶNG, không upload` + `window._loiNang`. Đã chạy thử mẫu cảnh đánh (máy quay vòng giao đấu): không báo nhầm. Nguyên nhân gốc phía máy quay/ clip OpenGame (nếu có): phim-my-thuat/ phim-dung-phim xem tiếp — log kiểm sẽ chỉ ra shot.

## 🎭 DIỄN XUẤT TỰ ĐỘNG — ĐOẠN MẪU CHỜ MAC (phim-dien-xuat 02/01/2027) — mặt 4
Chẩn đoán `xuat/CHAN-DOAN-DIEN-XUAT.md` (52 tập + nháp T08, T50): 380 câu ≥ 4 s một tư thế, người nghe đứng như tượng, 279 chỗ ghi nhìn sai + 180 chỗ quay lưng người nói, 96 chỗ mặt cười trong câu buồn/ giận, độc thoại nội tâm vẫn nhép miệng. Tầng chung mới: `engine/dienxuat.js` (ENGINE.md mục DIỄN XUẤT TỰ ĐỘNG), tự bật mọi shot.
1. **Mac**: `git pull && cd thu-3d && node dung_tap.mjs mau-dien-xuat --w 854 --h 480` (4 shot, 35 s; giọng dùng lại giong/tap-08, không tạo giọng) → Releases `mau-dien-xuat-nhap.mp4` (--clobber). So với `tap-08-nhap.mp4` 168–204 s (cùng thoại, diễn cũ).
   Soát theo mốc a–f trong `.claude/skills/phim-3d/dien-xuat.md`: (a) họ hàng phía sau không đứng im; (b) VL "Hừ" (độc thoại, miệng khép) → họ hàng không phản ứng; Cha bước vào thì mọi người quay đầu (tiếng bước); (c) người nghe quay về người nói trễ nửa nhịp, mắt đi trước; (d) Cha mở tay "Thiết Trụ!", VL trả lời cử chỉ nhỏ gọn, Mẹ đặt tay vai + mặt xót, VL cụp mắt khi nghẹn; (f) Mẹ chạy ra không trượt chân. Ghi dòng `KIEM … diễn xuất` trong log vào `kiem/mau-dien-xuat.txt`.
   - **Lượt 2 (phim-dien-xuat, sau soát nháp 1 của Mac + T52)** — tầng chung: (1) **giữ mặt về máy**: người đang cận/ trung (< 3,2 m) mà quay đầu nhìn ra sau lưng máy > 85° → engine hoàn bớt phần quay đầu (hết cận chỉ thấy tóc/ gáy như T52 s32/ s36/ s41/ s59; log `KIEM … quay đầu khỏi máy cận`; tắt `"giu_mat_may": false`); (2) `om` đặt tay xuống bắp tay trên → khuỷu gập, hết 'cương thi' khi Mẹ đặt tay vai; (3) kiểm trượt chân bỏ qua ngự kiếm/ cưỡi ngựa/ ngã/ nằm (T52 s82b/ s83 báo nhầm); kiểm đứng đơ bỏ qua lúc độc thoại nội tâm. Mẫu: họ hàng lùi khỏi trục máy, d2 máy tay (hết lưng áo đỏ/ lưng Cha che khung), d4 thêm cú qua vai VL + cận Mẹ lúc Mẹ nói. Chấm đen lưng áo Mẹ: nhờ phim-my-thuat (đồ đeo/ viền?).
   - **Lượt 10 (phim-dien-xuat)**: máy chủ đã có clip OpenGame để thử như Mac — mẫu d2 với engine hiện tại không còn báo đứng đơ (dòng trong `kiem/mau-dien-xuat.txt` là bản cũ). Thêm nhấp trà/ rượu trong khoảng lặng; Mẹ đặt tay đứng sát hơn (hết tay duỗi ngang ~28 s). **RENDER LẠI**: nháp `mau-dien-xuat`; tập mới tự có.
   - **Lượt 9 (phim-dien-xuat)**: đi/ chạy nhìn đường, tới nơi nhìn người đón. Soát tĩnh T52–T55 (`python thu-3d/shot/soat_dien_xuat.py 52-55`): mặt ngược lời gần hết (1), tay khoá 20; còn 102 chỗ shot ghi nhìn người khác lúc có người nói (T54: 69 — engine đã cho mắt liếc) và 67 chỗ quay lưng (engine đã tự xoay người). **RENDER LẠI**: nháp `mau-dien-xuat`; tập mới tự có.
   - **Lượt 8 (phim-dien-xuat, soát nháp mẫu lượt 2 + KINH-NGHIEM-TAP-54)**: toạ thiền có nhịp vận công; tay đặt người kia gập khuỷu; mẫu: bỏ cận Mẹ bị cửa che (~30 s), cận VL xoay 35° khỏi lưng Cha (~15–20 s). **RENDER LẠI**: nháp `mau-dien-xuat` (lượt 3); tập mới tự có.
   - **Lượt 7 (phim-dien-xuat, KINH-NGHIEM-TAP-53 mặt 4 = 3 → 4)**: diễn bằng cả thân — giận bước tới, sợ/ giật mình lùi, buồn chùng người; đứng sát không chỉ tay vào mặt. Log T55 đã sạch (44 dòng so với 172 ở T53). **RENDER LẠI**: nháp `mau-dien-xuat`; T56 trở đi tự có.
   - **Lượt 6 (phim-dien-xuat, log T53/ T54)**: quần chúng bị shot ghi nhìn một người (T54 s58/ s59, T53 s43) nay liếc mắt về người đang nói; bộ kiểm hết báo nhầm trượt chân khi chạy/ quỳ→đứng và 'đơ' khi quỳ lạy/ toạ thiền — log T55 trở đi sạch hơn để soát. **RENDER LẠI**: nháp `mau-dien-xuat`; T55 render nháp là tự có.
   - **Lượt 5 (phim-dien-xuat)**: ánh mắt theo sự kiện — quần chúng/ người đứng xem tự nhìn chiêu thức, va chạm, pháp trận (giật mình khi nổ gần); nhắc tới đồ đang cầm thì liếc đồ, người nghe nhìn theo. **RENDER LẠI**: nháp `mau-dien-xuat`; T53–T55 (sẵn shot) render nháp là tự có, sau dòng 'ĐÃ SỬA (âm méo/ xoá phông)'.
   - **Lượt 4 (phim-dien-xuat, K5 + log T52)**: đổi thế tay mỗi 2 câu/ ~7 s (hết 10–15 s một tư thế ở mẫu), người nghe tự xoay người về người nói ở sau lưng (T52: ~40 lượt quần chúng quay lưng người nói), nhịp sống khi nghe rõ hơn. Báo 'trượt chân' lúc ngự kiếm trong log T52 là engine trước lượt 2 (đã bỏ). **RENDER LẠI**: nháp `mau-dien-xuat`; T53 (mới, sẵn) render nháp là tự có.
   - **Lượt 3 (phim-dien-xuat)**: tay khoá (chắp/ bão quyền/ khoanh…) nhấn theo nhịp câu; mỗi cụm câu đổi dáng đầu/ hông (review 20: cận nói tĩnh lặp); ngồi có cử chỉ hai tay. Không cần sửa shot.
   - **RENDER LẠI (Mac)**: `mau-dien-xuat` nháp (đã xếp lại HANG-RENDER); T52 đang giữ để dựng lại nhịp v2 → tự nhận bản vá này, bỏ được các chỗ dời máy tay ở s32/ s36/ s41/ s59 nếu muốn.
2. Đạt (mặt 4 ≥ 4) → không cần bật gì: mọi tập render từ nay tự có (theo luật cuốn chiếu, tập cũ đã xong không render lại). phim-3d: viết shot mới theo luật `dien-xuat.md` (bỏ `nhin` thừa, `huong: "nv:…"`, tay trống khi thoại dài, ghi `cam`), soát bằng `python thu-3d/shot/soat_dien_xuat.py NN`.

## 🆕 ƯU TIÊN TẬP MỚI (chủ dự án 02/01/2027: "sao không làm tập mới mà cứ làm tập cũ hoài")
- Thứ tự render: TẬP MỚI trước (tập cao nhất đã SẴN shot + giọng mà chưa có nháp → nháp → soát → nét). Render lại tập cũ chỉ xen kẽ: tối đa 1 tập cũ sau mỗi 2 tập mới, và chỉ khi engine có thay đổi LỚN (phiên bản vN) — sửa lặt vặt thì gom, không render lại ngay.
- Máy chủ: phim-3d ưu tiên viết shot + giọng tập mới (52→59…) trước khi vá shot tập cũ; phim-kb được viết tiếp khi khâu shot theo kịp (giữ khoảng cách ≤ 8 tập).

# Tiến độ phim Tiên Nghịch chương 1–10

**Phân công (chủ dự án chốt):** máy chủ Windows = kịch bản, shot, engine, giọng edge-tts. **Mac = render + trộn âm + ghép từng tập + ghép tổng.** Máy chủ KHÔNG render nữa. Hướng dẫn cài/chạy: `VIEC-MAC.md` mục "RENDER TRÊN MAC".

Lệnh chung trên Mac (trong `thu-3d/`, sau `git pull`):
```bash
export FFMPEG=~/bin/ffmpeg
node dung_tap.mjs tap-NN --song 3     # render mọi shot + am_tap.py + ghép → xuat/tap-NN.mp4 (1080p)
node ghep_tong.mjs                     # khi đủ 6 tập → xuat/tien-nghich-chuong-1-10.mp4 (+ bản nén 720p)
```

## ÂM THANH v2 — ĐOẠN MẪU CHỜ MAC (phim-am-thanh 02/01/2027) — làm trước đợt RENDER LẠI TOÀN BỘ
Chẩn đoán `xuat/CHAN-DOAN-AM-THANH.md`: tập cũ −18 LUFS, mono; 67% shot câm; một giọng cho mọi vai; nhạc ngẫu nhiên. Đã làm tầng chung v2, xem `.claude/skills/phim-3d/am-thanh.md`.
1. **Mac**: `node dung_tap.mjs mau-am --w 854 --h 480` (65 s, tập 25 s47–s60: đối thoại trưởng lão → hoảng loạn → giao đấu bùa nổ/ linh bảo). Giọng v2 có sẵn. Upload `mau-am-nhap.mp4`. Nghe bằng tai nghe rồi ghi nhận xét vào đây.
   Máy chủ đã trộn thử riêng phần âm (ưu tiên Idle): −14,1 LUFS, đỉnh −2,6 dBFS, stereo thật (S thấp hơn M 4 dB), không có khoảng lặng chết. Nhạc chạy `cang` → `chien` liền suốt trận.
   - **Mac 02/01/2027 17:25: đã lên Releases `mau-am-nhap.mp4`** (68 s). Đo: I −14,3 LUFS, LRA 5,8, đỉnh −2,0 dBFS, L−R trung bình −20 dB (stereo thật), không khoảng chết trước thẻ cuối. Mac chỉ ĐO, **chưa ai nghe bằng tai** → chờ chủ dự án nghe chấm mặt 12. Sửa `am_tap2.py`: ffmpeg 5.1 không tự nhận stereo sau `aresample` → thêm `aformat=…channel_layouts=stereo` trước `alimiter`. Hình: s51–s52 tay khổng lồ trong suốt khó thấy; s59 đài trống không người lúc linh bảo nổ.
1b. **Mac, làm ngay (không render hình):** tập 04 đã bật `"am_v2": "tron"`. Chạy `git pull && cd thu-3d && node dung_tap.mjs tap-04 --w 854 --h 480 --chi-ghep` (dùng lại shot nháp v4 đã có, chỉ trộn âm v2 rồi ghép), rồi upload `tap-04-nhap.mp4` (--clobber). Lệnh này để review vòng sau chấm được mặt 12 trên một tập thật. Đạt thì phim-am-thanh bật `tron` cho mọi tập đã có nháp v4. Cách này RẺ: mỗi tập chỉ mất vài phút trộn và ghép. Máy chủ đã thử riêng phần âm T04 s11–s22: −14,2 LUFS, nhạc `lang`, không lỗi.
1d. **NHẠC TỰ SOẠN + DỌN "TING" (02/01/2027 khuya) — Mac làm TRƯỚC 1c:** cài FluidSynth + GeneralUser GS (VIEC-MAC mục "Nhạc tự soạn"), rồi `node dung_tap.mjs mau-am --w 854 --h 480` → upload `mau-am-nhap.mp4` (--clobber) → chủ dự án nghe. Máy chủ đã trộn thử phần âm: −14,3 LUFS; nhạc cang → chiến (trống dồn + nhị + tỳ bà, trống + chũm choẹ đúng cú va); tiếng phụ ≥ 12 dB dưới thoại. Đạt thì mọi tập trong đợt RENDER LẠI TOÀN BỘ đều dùng nhạc tự soạn (am_v2).
1c. **GIỌNG MỚI (02/01/2027 tối): Mac render lại `mau-am` NGAY** → `node dung_tap.mjs mau-am --w 854 --h 480` → upload `mau-am-nhap.mp4` (--clobber) để chủ dự án nghe. Giọng đã đổi sang VieNeu-TTS: Vương Lâm = Xuân Vĩnh, Tôn trưởng lão = Thái Sơn, trưởng lão Hằng Nhạc = Thiền Tâm Đức, Lữ Tùng (tsh) = Minh Đức, trưởng lão Huyền Đạo = Đức Trí. Máy chủ đã trộn thử phần âm: −14,2 LUFS. Cài bộ đọc trên Mac: VIEC-MAC mục "Giọng mới".
2. Đạt (mặt 12 ≥ 4) → phim-am-thanh bật `am_v2` và tạo giọng v2 cho từng tập trong đợt render lại toàn bộ.
3. Không gấp: thử VieNeu-TTS v3 (VIEC-MAC mục "Giọng mới").

## ĐẦU RỒNG CẬN CẢNH (phim-canh-danh 03/01/2027 — chủ dự án: "QUAN TRỌNG ĐẦU RỒNG")
- Dò thêm nguồn (Mint các bộ china/ dragons/ asian, Poly Pizza, OpenGameArt — chặn, Smithsonian — chặn, Sketchfab — cần đăng nhập): **đầu rồng Trung Hoa CC0 tốt nhất vẫn là Mint "Chinese Dragon"** (CC0 1.0); bản "Cartoon Chinese Dragon" có râu nhưng trẻ con, "Dragon Head Bust" là rồng Tây (không sừng hươu/ râu).
- Sửa vật liệu đầu: bỏ lớp shader năng lượng đặc (xoá chi tiết → "bóng bay") → **vật liệu gốc mô hình** (vân + normal map vảy, ánh sáng cảnh) nhuộm màu công pháp giữ sáng tối, **sừng/ viền vàng**, bờm gần trắng, tự phát sáng nhẹ + viền fresnel; râu to hơn mọc từ lỗ mũi; hàm dưới há khi gầm.
- Mẫu mới `shot/mau-dau-rong/` (8,4 s): d1 chính diện, d2 3/4, d3 nghiêng, d4 há miệng gầm góc thấp. Ảnh so cũ/ mới 4 góc: `xuat/anh-thu/dau-rong-can-4-goc.jpg` (đã gửi). 3/4 + nghiêng đẹp nhất; chính diện yếu → luật tránh.
- RENDER LẠI: mau-dau-rong (mới) + mau-trieu-hoi (nháp, HANG-RENDER). Tập kế tiếp có triệu hồi (T58) tự dùng.

## THÚ TRIỆU HỒI — MUỖI MÁU T58 (phim-canh-danh 03/01/2027)
- Khối đánh T58 (S58-65…80) = mẫu `mau-trieu-hoi`; còn thiếu **con muỗi to lớn** (S58-71: Đằng Hoá Nguyên cắn lưỡi phun búng máu hoá muỗi chặn rồng). Theo luật sinh vật: mô hình **muỗi thật CC0** (Mint, `mint.gg/free-3d-models/mosquito`) + shader máu đỏ sẫm, cánh nhoè, máu phun rồi tụ hình → `hu` loại `muoi-mau`. Đã thêm vào mẫu r3 (lão lùi → phun máu 1,7 s → muỗi 5 m chặn trước mõm rồng → tan 3,3 s). Ảnh: `xuat/anh-thu/muoi-mau-t58.jpg`.
- Sửa `tai_sinh_vat.py`: tải bằng `curl` — `urllib` bị trang chặn 403 (Mac trước đây sẽ không tải được đầu rồng).
- RENDER LẠI: mau-trieu-hoi (đã trong HANG-RENDER). Khi phim-3d viết T58: dùng `linh-long` + `muoi-mau` + `dam-hon` như mẫu r1–r4.

## THÚ TRIỆU HỒI — THÂN RỒNG VẢY CÁ CHÉP (phim-canh-danh 03/01/2027)
- Thân `linh-long` hết kiểu "lưới kẻ ô": vảy cá chép hàng so le (viền sáng, lòng đậm dần), bụng (mặt hướng xuống) tấm vảy ngang pha vàng kim — đúng đặc điểm long (sinh-vat.md). Ảnh: `xuat/anh-thu/than-rong-vay.jpg`.
- Chân móng ưng: mô hình CC0 chân dính liền vòng cuộn, tách hỏng → chưa làm; tìm mô hình chân/ móng riêng có giấy phép (việc sau).
- RENDER LẠI: mau-trieu-hoi (đã trong HANG-RENDER, gộp với đầu rồng mới). Tập kế tiếp có rồng tự dùng.

## THÚ TRIỆU HỒI — ĐẦU RỒNG THẬT (phim-canh-danh 03/01/2027, theo chủ dự án "đầu rồng như thổi bóng bay")
- Bỏ đầu rồng tự nặn bằng khối cầu. Đầu mới cắt từ mô hình **rồng Trung Hoa CC0** (Mint free library, mint.gg/free-3d-models/chinese-dragon — CC0 1.0, không cần ghi công): sọ + mõm dài + nanh + gờ mày + sừng hươu + bờm trước; tách **hàm dưới** để há khi gầm. Công cụ `thu-3d/tai_sinh_vat.py` (tải + cắt + đưa về hệ chuẩn) → `tai-ve/sinh-vat/dau-rong.glb` (không commit; mac_tu_chay tự tải). Giấy phép: `thu-3d/tai-ve/sinh-vat/GIAY-PHEP.md`.
- engine/linhthu.js: phủ shader năng lượng lên đầu thật (giữ vân mô hình pha màu công pháp, viền fresnel, sừng ánh vàng), **râu dài** dải uốn sóng từ mép mõm, mắt rực đặt đúng hốc mắt. Thiếu tệp → KIEM + đầu khối tạm (không quay cận).
- Luật mới `.claude/skills/phim-3d/sinh-vat.md`: tham khảo → mô hình thật → shader; đặc điểm rồng, giao long, hổ, phượng, xà, kỳ lân, quy. Ảnh trước/ sau: `xuat/anh-thu/dau-rong-truoc-sau.jpg` (đã gửi Telegram).
- Còn yếu (nâng tiếp): thân rồng còn là ống vân lưới — cần vảy cá chép/ bụng vàng + bốn chân móng ưng (lấy từ mô hình); hổ/ phượng triệu hồi chưa có bản năng lượng.
- RENDER LẠI: `mau-trieu-hoi` (nháp, đầu HANG-RENDER). Tập kế tiếp có `linh-long` (T56–T60) tự dùng đầu mới khi Mac đã chạy tai_sinh_vat.py.

## CẢNH ĐÁNH LƯỢT 21 — gốc chung của "cương thi" + "tay che mặt" trong trận (phim-canh-danh 03/01/2027)
- Nháp Mac 23:26 (sau bản sửa lượt 20) vẫn báo cương thi ở đầu shot. Render dò 2 khung nhỏ (Idle) đo xương thật: **mọi mẫu nhân vật hiện dùng có vai ở 1,12 và tầm tay 0,37 (hệ số tư thế), không phải 1,32/ 0,5 của Seed-san cũ**. Engine co đích tay theo hông (×~1,2) nên thế viết theo số cũ bị đẩy lên: thế thủ thành tay duỗi ngang vai, thế đỡ/ né/ kết ấn tay cao ngang hoặc quá đầu (56 lần "tay che mặt"/ mẫu).
- Sửa: (1) `tran_dau.py` đổi mọi thế `P` sang thân thật, giữ góc tay như thiết kế (`_than`); thế thủ gập khuỷu rõ. (2) Bộ chống cương thi (`anquyet.js`) + `soat_tay.py` dùng số đo thật. (3) Góc máy Mac sửa tay ở tran-t24/kg đưa vào `_viet.py` (dựng lại không mất). Thử 60 khung mau-canh-danh ka/kb: **0 cảnh báo** cương thi/ che mặt (trước: có ở 1,0 s và 1,8 s).
- Ghi số đo vào ENGINE.md cho mọi phiên viết tư thế.
- RENDER LẠI: tran-t24, mau-canh-danh (nháp, đã trong HANG-RENDER). Tập khác: cuốn chiếu — trận viết bằng `tran_dau`/`tran_kich_ban` từ nay tự đúng; bộ chống cương thi mới áp mọi tập khi dựng.

## CẢNH ĐÁNH LƯỢT 20 — theo log kiểm nháp Mac 23:01 (mau-canh-danh, tran-t24, mau-trieu-hoi) + K9 (phim-canh-danh 03/01/2027)
- **Gốc của tay "cương thi" còn sót (K9)**: bộ chống lấy vai ở tư thế đứng thẳng, nhưng thế thủ hạ người 0,1–0,25 m + cúi lưng → vai thật thấp ngang tay, tay đẩy chưởng/ kiếm chỉ thành duỗi ngang vai mà không bị bắt. Nay `vaiThat()` (anquyet.js) tính vai sau `drop` + cúi lưng; cả bộ chống lẫn `shot/soat_tay.py` dùng chung. Thử trên các tư thế bị báo (mau-canh-danh kb/kd/ke): mức nguy 0 → 0,86–1 → engine gập khuỷu sau 0,6–1 s giữ. Áp mọi tập, mọi người, không cần sửa shot.
- **Đấu thủ "đứng đơ > 3 s lúc có thoại"** (tran-t24 kb/kc/kd/kg): `tran_dau.py` chỉ tắt diễn xuất tự động ở nhịp đánh thuần; nhịp có thoại đè lên thì đấu thủ vẫn quay đầu/ liếc/ đổi mặt/ thở theo câu (cử chỉ tay không chạy vì đang ở thế đánh `tu-the`). Đã dựng lại JSON tran-t24 + mau-canh-danh.
- RENDER LẠI: tran-t24, mau-canh-danh (nháp, đã xếp HANG-RENDER). Tập khác: cuốn chiếu, tập kế tiếp tự ăn (engine).

## CẢNH ĐÁNH LƯỢT 19 — theo nhận xét nháp T54/T55 của Mac (phim-canh-danh 03/01/2027)
- Vỏ băng dịu lại ngay ở engine (độ đục 0,5→0,38, tự phát sáng giảm) → cảnh băng không còn cháy trắng, không cần bộ lọc sau.
- Sóng băng: mỗi người một dáng hoảng trước khi đông (che mặt / lùi thủ / quay lưng chạy, chọn theo id); ai sóng tới trong 0,2 s đầu thì đông nguyên dáng (đúng "mặt vẫn đắc ý"). Hết "tượng băng đứng tụm".
- Tượng băng (bang) không còn bị báo nhầm "cương thi" trong log.
- RENDER LẠI: không bắt buộc (cuốn chiếu). T55 s24–s25 sẽ đẹp hơn nếu có dựng lại; tập kế tiếp có `song-bang`/`bang` tự ăn.

## CẢNH ĐÁNH LƯỢT 18 — tự soát 5 nháp Mac 15:23–15:28Z (phim-canh-danh 03/01/2027)
- `mau-trieu-hoi`: **rồng tím đẹp** (phiên khác dựng lại đầu có răng/ sừng/ râu/ vây lưng trên thân năng lượng) — thành hình từ thân Vương Lâm giả, gầm, lao, tan bụi. Lỗi: cú "cận thân rồng — hồn chui qua" máy nằm trong thân + đàn hồn (khung đầy đốm mờ) → đặt máy xa 10 m ngang thân.
- `tran-t24`: Triệu Long vẫn "đưa tay lên đầu" — nguyên nhân thật: **clip thế chờ `cho-chien` (fight_idle) là thủ thế quyền Anh tay ngang mặt** (Mac đã có clip OpenGame). Công thức bỏ clip này, dùng tư thế thủ engine (tay thấp, kiếm chỉ). Các tập không dùng clip này.
- `tap-55-nhap` khối Nổ: **đạt** — lão giả đan + ô + mười mấy đệ tử thành tượng băng trắng lam (vỏ băng ăn mọi nhân vật), mưa tinh thể. Lỗi: s24 máy quá cao nhìn xuống rừng — sóng băng trên đất bị thân cây che → `_danh.py` đặt máy thấp gần tâm nổ rồi lùi lên (chỉ sửa s24.json; không chạy lại bộ sinh vì sẽ đè sửa tay trên JSON của người khác — s64, tap.json).
- **Mac**: render lại nháp `mau-trieu-hoi`, `tran-t24`, `mau-canh-danh`; T55 nếu dựng lại thì s24 mới. (Đã xếp `xuat/HANG-RENDER.txt`.)

## CẢNH ĐÁNH LƯỢT 17 — theo log kiểm T55 (phim-canh-danh 03/01/2027)
- Log Mac T55: s18/ s19 vẫn "cương thi" (Vương Lâm hai ngón điều hạt gạo, lão giả vỗ ô — tay chìa thẳng giữ > 1 s) vì diễn xuất tự động làm tay nhích > 6 cm → bộ đếm giữ tay đặt lại liên tục, chống cương thi không bật; s25 máy (toạ độ tay) nằm trong khối đá suốt shot.
- **Sửa tầng chung**: bộ đếm giữ tay chỉ đặt lại khi tay rời điểm neo > 15 cm; **mọi mốc máy** (cả toạ độ tay) nằm trong khối lớn → tự tiến theo hướng nhìn ra khỏi khối (≤ 8 m), không được thì nâng lên (`"ra_khoi": false` để tắt). Áp tập kế tiếp (cuốn chiếu); T55 nếu Mac dựng lại nháp thì tự có.

## THÚ TRIỆU HỒI — HỆ NĂNG LƯỢNG (phim-canh-danh 03/01/2027) — cuốn chiếu cho T56+
- Chủ dự án: "để ý mấy con thú triệu hồi… mất công thì làm đẹp một tí". Mới `engine/linhthu.js`: **rồng/ giao long năng lượng** (thân trong mờ phát sáng, vân chảy, vảy, đầu há hàm khi gầm, mắt rực, râu/ bờm hạt, đèn màu rọi cảnh, thành hình từ hạt, gầm có vòng sóng âm, tan bụi sáng) + **đàn du hồn** (đầu khói, hốc mắt, đuôi khói, xuyên qua) + công thức **pháp tướng** (nhân vật `hon` + `co`). Âm `gam-rong`, `linh-ngan`. Luật nghi thức 5 nhịp: `canh-danh.md` mục 11.
- **Mẫu** `shot/mau-trieu-hoi/` (18,2 s, theo T58 S58-67…79 + T59 S59-55): Vương Lâm giả kết ấn trên pháp trận → rồng tím chui ra từ thân → gầm → lao như chớp về Đằng Hoá Nguyên → ba vạn du hồn xuyên qua rồng → rồng chạm thân lão tan bụi tím. Máy chủ đã thử 4 khung (thân rồng/ hàm há/ vòng sóng hiện đúng; đã sửa máy chui vào thân). **Mac**: `node dung_tap.mjs mau-trieu-hoi --w 854 --h 480` (đã xếp `xuat/HANG-RENDER.txt`).
- **phim-3d** khi dựng T56–T60: dùng các loại đã có theo danh sách ở canh-danh.md mục 11 (không render lại tập cũ).

## CẢNH ĐÁNH LƯỢT 16 — Tập 55 khối NỔ: sóng băng cực cảnh (phim-canh-danh 03/01/2027)
- T55 (sẵn cho Mac) khối Nổ s17–s28: s24 giả "vòng sóng lam thẫm lan 300 thước" bằng chuỗi vòng `man-sang`, **không ai bị đóng băng** dù kịch bản: "mười bảy đệ tử — cả kẻ chạy xa nhất — thành băng".
- **Tầng chung**: hiệu ứng `song-bang` (hoabang.js) — mép sóng cuộn lam trên đất, mặt băng lấp lánh sau sóng, loé tâm nổ; **ai trong bán kính tự hoá băng đúng lúc sóng chạm tới** (xa thì muộn); `mua` = gió hoá tinh thể lam rơi.
- **Áp T55**: `shot/tap-55/_danh.py` (gọi trong `_viet.py` sau `_mac.py`): s24 thay vòng `man-sang` bằng `song-bang` (tốc ≈ 14,3 m/s suy từ vòng cũ) → đệ tử Vô Phong Cốc đóng băng theo sóng; s25 thêm mưa tinh thể. Các shot tượng băng s28–s29 engine tự nhận (lượt 14). **Mac**: render nháp T55 (s24, s25 đã đổi).
- phim-3d: tập cực cảnh sau (T56–T59) dùng `song-bang` + `bang`/ `bang_vo` trực tiếp trong bộ sinh.

## CẢNH ĐÁNH LƯỢT 15 — tự soát `tran-t24-nhap` 14:00Z (phim-canh-danh 03/01/2027)
- **Được**: thoại bản cũ đủ, bệ đá tu di mới (kiến trúc lượt 10), dư âm Triệu Long nằm thấy rõ trên sân (đám đông dạt + cẩu máy), cận tay kiếm chỉ có linh khí.
- **Lỗi mới**: trong các nhịp bình luận, võ sĩ (Triệu Long) **đứng đưa tay lên đầu như gãi** — lớp diễn xuất tự động (dienxuat.js, phim-dien-xuat) chèn cử chỉ hội thoại vào người đang thủ thế; log còn báo "cương thi" sai khi Triệu Long đang nằm.
- **Sửa tầng chung**: võ sĩ trong `tran_dau`/ `tran_kich_ban` và người ra/ nhận đòn engine tự nhận ở shot đánh cũ → `dien_xuat: false` (người xem vẫn diễn phản ứng); luật kiểm cương thi bỏ qua nằm/ ngã/ bị hất/ quỳ; ấn chưởng/ song chưởng gập khuỷu hơn.
- **phim-dien-xuat** lưu ý: dienxuat.js ghi "ngoài cảnh đánh" nhưng chưa tự bỏ qua shot đánh — nên kiểm `laDanhThat(S)` (trandau.js) hoặc `dien_xuat` của nhân vật trước khi chèn cử chỉ.
- **Mac**: render lại nháp `tran-t24` + `mau-canh-danh` (đầu `xuat/HANG-RENDER.txt`). RENDER LẠI tập cũ có đánh: engine tự áp (gộp v4).

## CẢNH ĐÁNH LƯỢT 14 — hiệu ứng HOÁ TƯỢNG BĂNG (phim-canh-danh 03/01/2027)
- Tập 53 (sẵn cho Mac) cần "người bị giết hoá tượng băng lam rồi đổ"; shot viết tay chỉ nhuộm áo lam (`mau`) → mặt, tóc, áo tối vẫn như thường. Mới: `engine/hoabang.js` — vỏ băng lam trong phủ toàn thân, băng lan chân → đầu, đứng hình, tóc áo thôi bay, lấp lánh + hơi lạnh, vỡ vụn (`bang_vo`) mảnh băng văng rơi nảy, tiếng ngân/ vỡ. Tự nhận shot cũ (`khong_chop` + `mau` lam) → **T53 render là có ngay** (đã thử khung T53 s28: ba người thành tượng băng trọn vẹn).
- **phim-3d** (T53–T59, cực cảnh): người bị giết ghi `bang: t` + `bang_vo` thay cho nhuộm `mau` — có cảnh băng lan + vỡ vụn thay vì đứng đổ.
- **Mac**: render T53 như đã xếp (engine tự áp). Hàng mẫu cũ giữ: `tran-t24` → `mau-an-quyet`.

## CẢNH ĐÁNH LƯỢT 13 — theo bản cũ tập 22–31 (phim-canh-danh 03/01/2027)
- Tập 24 viết lại theo bản cũ: trận Triệu Long – Liễu Phong **cùng mạch**, đổi thoại → khối `shot/tran-t24/` cập nhật đúng kịch bản mới: lời Mã trưởng lão (Tàng Kinh Các, năm năm), Đạo Hư ("cơ hội hiếm"), Vương Trác thành lời NGHĨ, **thêm S24-29a Tôn Hạo nghĩ**, lời Âu Dương ("không địch nổi thì lui ngay… thuỷ linh căn"), dẫn "một lỗ nhỏ xuyên qua". 11 nhịp, 103,7 s, 61 cú, TB 1,7 s, giọng tạo lại (10 câu, xoá 4 giọng cũ).
- **Tầng nguồn**: `kich-ban/QUY-UOC.md` thêm mục KHỐI ĐÁNH — kịch bản viết trận theo NHỊP (dạo đầu/ tụ lực/ bắn/ phòng/ khựng/ dư âm + thoại đè hình), bỏ "MÁY: YÊN + CHẬM dài" cho shot đánh (gốc của nhịp đều). phim-kb áp cho các tập viết lại/ tập mới; phim-3d dựng bằng `tran_kich_ban`.
- Các tập 22–31 (kể cả 25b, 25c, 30b) đang viết lại → khi phim-3d sinh shot: khối đánh dùng `tran_kich_ban` (T25 VL đấu Chu Bằng — dẫn lực đánh bay ba lần; T25b VL đấu Dương Nghị; T29 vây núi giữ cách cũ + engine tự nâng).
- **Mac**: render nháp `tran-t24` (đầu `xuat/HANG-RENDER.txt`).

## CẢNH ĐÁNH LƯỢT 12 — tự soát nháp Mac 13:10Z (phim-canh-danh 03/01/2027)
- `mau-canh-danh-nhap` (lượt 9): **hết quần chúng che cú dư âm** (thấy Triệu Long nằm + người xem), tay ra đòn gập hơn, nổ không cháy trắng. Đủ để review chấm lại mặt 11 (mong ≥ 4).
- `tran-t24-nhap` (lượt 11): **cú khựng hết chân quần chúng**. Còn: (1) dư âm ~74–77 s máy tụt vào giữa đám đông (khi xoay góc không thông, engine kéo máy sát chủ thể); (2) cận tay tụ lực Liễu Phong (~61 s) chỉ thấy tay áo mờ (đặc tả tele).
- **Sửa tầng chung**: cú rộng (toàn cảnh/ góc cao/ toàn thân/ hai người) còn bị che sau khi xoay → **cẩu máy lên** 1,2–3,6 m nhìn qua đầu người, không kéo vào đám (mọi shot dùng `kieu`); cận tay kết ấn trong `tran_kich_ban` = cỡ trung nhắm tay, góc chéo 35°, ống 70.
- **Mac**: render lại nháp `tran-t24` (đầu `xuat/HANG-RENDER.txt`). **phim-review**: chấm mặt 11 cho `mau-canh-danh-nhap` 13:10Z + `tran-t24` bản mới.

## CẢNH ĐÁNH LƯỢT 11 — tự soát `tran-t24-nhap` (Mac 12:46Z) (phim-canh-danh 03/01/2027)
- **Được**: nhịp đổi liên tục (1,5 s/cú), bình luận chưởng môn/ Mã trưởng lão/ Đạo Hư/ Vương Trác/ Âu Dương đè lên hình đánh + cú phản ứng người nói, cận tay kiếm chỉ có linh khí, thuỷ mạc, bùa vàng + sương đen, khựng/ bay lùi, đủ thoại nguyên tác.
- **Lỗi**: Triệu Long văng xuống sân đúng chỗ **đám đông Hằng Nhạc** đứng → cú khựng/ dư âm thấy toàn chân váy đỏ/ nâu che kín khung (~55–62 s, 74–77 s).
- **Sửa tầng chung**: `dam-nguoi` nhận `tranh: [[x, z, R]]` (đám đông dạt ra); `tran_dau`/ `tran_kich_ban` tự ghi điểm đáp của người bị hất (R 1,6 m); **mọi shot**: đám đông tự chừa chỗ đứng/ nằm/ đi của nhân vật chính (0,9 m) — hết quần chúng đứng chồng lên người chính (áp cả T24 cũ s43–s46, mọi tập có `dam-nguoi`).
- **Mac**: render lại nháp `tran-t24` (xếp đầu `xuat/HANG-RENDER.txt`) → phim-review chấm mặt 11; đạt → phim-3d thay khối s26–s43 của T24 (TIEN-DO mục LƯỢT 7). RENDER LẠI tập có `dam-nguoi` + đánh: gộp đợt v4.

## CẢNH ĐÁNH LƯỢT 10 (phim-canh-danh 03/01/2027) — theo review v20
- Review v20: mẫu ấn quyết **đạt mốc 4 tay kết ấn** → "nên thành mặc định mọi cảnh tu luyện/ ra chiêu"; mẫu cảnh đánh lượt 7 mặt 11 = 3 gần 4 (2 lỗi còn lại — tay áo che khung 13,5–14,5 s, dang tay 11 s — đã sửa ở lượt 9, chờ Mac render lại).
- **Tầng chung mới**: tự gán ấn quyết cho shot cũ (`tuAnQuyet`, anquyet.js): toạ thiền không đè tay/ không cầm đồ → **thiền định ấn** (892 chỗ, 37 tập); bão quyền `om-quyen` → chắp tay thi lễ (33 chỗ, 12 tập). Đã thử khung cận toạ thiền: tay chụm trong lòng tự nhiên. RENDER LẠI: gộp đợt render lại v4 (không sửa shot). Tắt: `"tu_an": false`.
- Tập mới (T51: 17 shot đánh, T52: 14) vẫn viết tay → phim-3d: trận tay đôi dùng `tran_kich_ban` (mẫu `shot/tran-t24/`), cảnh tu luyện/ ra chiêu dùng `quyet` (ENGINE.md mục ẤN QUYẾT). Engine tự nâng phần còn lại.
- Hàng render Mac (chưa chạy): `tran-t24` → `mau-canh-danh` → `mau-an-quyet`.

## CẢNH ĐÁNH LƯỢT 9 — tự soát nháp Mac 12:23Z (phim-canh-danh 03/01/2027)
- `mau-canh-danh-nhap` (lượt 7): **được** — nhịp thưa, đòn khựng có bay lùi + bụi, cận tay kiếm quyết linh khí xanh, nổ không còn trắng xoá. **Còn**: tay ra đòn trông duỗi thẳng ngang vai (mỗi tư thế giữ < 0,6 s nên chống cương thi không bật) · cú phản ứng người xem bị **quần chúng đứng chen che kín khung** (áo cam/ hồng, ~22–24 s).
- `mau-an-quyet-nhap`: **được** — liên hoa ấn ngón xoè, kiếm quyết có vòng xung sáng, tụ linh khối cầu sáng, kiếm chỉ ngự kiếm. **Còn**: đứng dậy từ toạ thiền lơ lửng rồi bật thẳng.
- **Đã sửa tầng chung**: (1) tư thế ra đòn/ đỡ/ chưởng/ kiếm chỉ chỉ hướng thấp hơn vai, gần thân — khuỷu luôn gập; (2) bộ né khung xấu tính cả **quần chúng/ mọi người** (tia từ máy qua 5 điểm trong khung, trúng người không phải chủ thể trong 1,6 m → xoay góc) — áp mọi shot; (3) toạ thiền → ngồi xổm → đứng (mẫu ấn quyết; luật ghi canh-danh.md).
- **Mac**: render lại nháp `mau-canh-danh`, `mau-an-quyet` + nháp đầu `tran-t24` (đã xếp `xuat/HANG-RENDER.txt`). RENDER LẠI tập cũ: như mục 1b/1c/cương thi/ lượt 8 (engine tự áp).

## CẢNH ĐÁNH LƯỢT 8 (phim-canh-danh 03/01/2027)
- Tầng chung: 6 kiểu ngón cũ (cong đều một trục) → ngón chi tiết của thư viện ấn quyết — **mọi shot mọi tập** có bàn tay tự nhiên hơn (kiếm chỉ thật, chưởng xoè, nắm có ngón cái bọc, tay buông cong mềm). RENDER LẠI: gộp đợt render lại v4 (không sửa shot).
- Mẫu chờ Mac: `tran-t24`, `mau-canh-danh`, `mau-an-quyet` (đã ghi `xuat/HANG-RENDER.txt` + VIEC-MAC mục ⚔️ 1b).
- Trận lớn còn viết tay, cần phim-3d viết lại bằng `tran_kich_ban` theo mẫu `shot/tran-t24/` (đúng nguyên tác, giữ hiệu ứng pháp bảo Mac đã làm — đưa vào `hu` của nhịp): **T35** (Bạch Triển: dẫn lực, roi rắn, ngọc giản, đan bảo), **T39**, **T37**, **T42**, **T38**, **T46**. T29 là trận vây núi (không tay đôi) — giữ cách cũ + engine tự nâng.

## CẢNH ĐÁNH LƯỢT 7 — TRẬN THẬT ĐẦU TIÊN VIẾT BẰNG CÔNG THỨC (phim-canh-danh 03/01/2027)
- Tầng chung: `tran_kich_ban` (trận theo nhịp đúng nguyên tác + thoại bình luận đè lên hình + lấp cú dài) — luật `.claude/skills/phim-3d/canh-danh.md` mục 10.
- **Tập 24 khối đánh viết lại** `shot/tran-t24/` (Triệu Long vs Liễu Phong, 11 nhịp, 81 s, 54 cú, TB 1,5 s, đủ 9 câu thoại + giọng đã tạo). **Mac**: `node dung_tap.mjs tran-t24 --w 854 --h 480` → Releases `tran-t24-nhap.mp4` → phim-review so với T24 cũ (khoảng 1:50–3:20) chấm mặt 11.
- **Đạt → phim-3d**: thay s26–s43 của `shot/tap-24` bằng `S` của `shot/tran-t24/_viet.py` (import), sửa `_mac.py` (các dòng s43, s45, s46: Triệu Long nằm (-6.0, 0.3) — khối mới đã đáp đúng chỗ này), tạo giọng lại, RENDER LẠI T24. Sau đó viết các trận lớn khác theo cùng cách: **T39, T35, T37, T42, T38, T46, T29** (đã có trong danh sách render lại).

## CẢNH ĐÁNH LƯỢT 6 (phim-canh-danh, theo review v17: mẫu mặt 11 = 3)
- Sửa: **tiền cảnh mờ che nửa khung** (engine tự xoay máy khi người khác sát máy lọt khung/ máy trong khối — áp MỌI shot dùng `kieu`), **khoảnh khắc trúng người rõ** (đòn khựng: bay lùi + khựng 8 khung + zoom giật + méo đúng điểm trúng; shot đánh cũ: đòn mạnh nhất có méo + loé), tay ra đòn bớt duỗi thẳng (cộng với chống cương thi lượt 5).
- **Mac**: render lại nháp `mau-canh-danh` (26,4 s, 23 cú, TB 1,15 s) → phim-review chấm lại mặt 11; xem `kd` (đòn khựng ~0,75–2,1 s) và dòng `KIEM … xoay về góc` trong `kiem/mau-canh-danh.txt`. RENDER LẠI: các tập ở mục 1b/1c/cương thi — engine mới tự áp, không sửa shot.

## ẤN QUYẾT + HẾT TAY "CƯƠNG THI" (phim-canh-danh 03/01/2027) — ƯU TIÊN
Chủ dự án: "hay có kiểu đưa tay ra trước song song mặt đất như cương thi" · "chưa có hành động ngón tay, bàn tay (tụ linh, dẫn lực, bấm quyết)".
- **Nguyên nhân gốc**: (1) tư thế viết tay trong shot (`tu-the` kiếm chỉ/ chưởng/ điều khiển: tay ≈ ngang vai, xa ~0,5–0,7 m = hết tầm) giữ nguyên cả shot 3–6 s → IK duỗi thẳng khuỷu; (2) preset `tay: chi` đặt tay đúng ngang vai + hết tầm; (3) tư thế dự phòng `ra/ chuong_ra` của tran_dau hai tay đẩy thẳng; (4) engine không có gì ngăn/ kiểm việc giữ lâu. Không phải do clip/ T-pose.
- **Đã sửa tầng chung**: chongCuongThi tự gập tay giữ > 0,6 s, preset `chi` gập khuỷu, kiểm tự động `KIEM … "cương thi"` (> 1 s), thư viện ấn quyết 14 ấn + ngón chi tiết + hiệu ứng theo tay (`engine/anquyet.js`).
- **Mac**: (1) render nháp mẫu `node dung_tap.mjs mau-an-quyet --w 854 --h 480` (14,4 s) → Releases `mau-an-quyet-nhap.mp4`; soát ngón (kiếm chỉ 2 ngón duỗi, sen xoè, ôm cầu), không còn dòng "cương thi" trong `kiem/mau-an-quyet.txt`. Máy chủ đã thử 4 khung 640×360: ấn + khối cầu linh khí hiện đúng. (2) **RENDER LẠI vì tay cương thi: 159 shot / 41 tập** — danh sách `xuat/SOAT-TAY-CUONG-THI.md` (nhiều nhất T35 18, T39 13, T51 13, T13 9, T48 9, T16/ T25/ T29/ T36/ T47 8) — gộp đợt render lại v4; không cần sửa shot. Dòng `"cương thi"` còn trong `kiem/tap-NN.txt` sau render → báo phim-3d.
- Mẫu cảnh đánh `mau-canh-danh` sinh lại (đại chiêu có tụ linh → kiếm quyết, dư âm thu công).

## CẢNH ĐÁNH MỚI — ĐOẠN MẪU CHỜ MAC RENDER NHÁP (phim-canh-danh 02/01/2027) — ƯU TIÊN
Chủ dự án (xem tới T24): "Đánh nhau tệ quá. Hiệu ứng, cử động. Nhịp độ đều chối tỉ." → chẩn đoán `xuat/CHAN-DOAN-CANH-DANH.md`, luật `.claude/skills/phim-3d/canh-danh.md`.
Hệ thống mới: công thức `shot/tran_dau.py` (6 pha biến nhịp, tự kiểm luật cắt), engine `engine/trandau.js` (speed ramp, hit-stop, clip khớp đỉnh đòn, đổi màu khung, xung nhịp tim), âm đòn nặng/ nhẹ/ kiếm/ nổ + nhạc trận theo pha.
1. **Mac render nháp đoạn mẫu** (26 s, Triệu Long vs Liễu Phong — trận Tập 24): `node opengame_tai.mjs` (nếu chưa có clip) → `node dung_tap.mjs mau-canh-danh --w 854 --h 480` → lên Releases `mau-canh-danh-nhap.mp4`.
   Soát: (a) cận chiến không có máy chui vào người; (b) khoảnh khắc nổ (shot `ke` ~4,0 s) thấy được bóng người, không trắng xoá; (c) clip đánh có thế chuẩn bị rồi bật (không đứng đơ); (d) người bị hất đáp trên mặt đài, không lún/ lơ lửng; (e) nghe: khoảng lặng trước đòn khựng (`kd`), tiếng va khác nhau. Lỗi ghi vào `kiem/mau-canh-danh.txt` + báo phim-canh-danh.
   Máy chủ đã thử 6 khung 640×360 (không lỗi trang; đã sửa góc máy cận chiến, giảm loé nổ). Chưa xem được khung sau nổ vì máy chủ quá tải — cần Mac soát.
1b. **Lượt 2 (engine, áp NGAY cho mọi tập khi render lại, không cần sửa shot)**: mọi shot có `hk.va` tự có khựng, tiếng va theo lực, ramp thay quay chậm tràn lan, cắt theo va chạm cho shot một góc tĩnh (thử trên T24/29/35/37/39: 29 shot nâng, 15 chèn cắt, 13 ramp). → Tất cả tập trong danh sách mục 2 khi vào đợt render lại v4 sẽ tự có; soát mặt 11 trên nháp: khung âm bản + khựng đúng đòn, cú chèn không quay vào vật chắn (`kiem/*.txt`).
   - **Mac soát lần 1 (02/01/2027 17:20)**: bản đầu hỏng vì `phuThoai` (mayquay.js) **gộp mọi cú cắt cách nhau < 0,9 s** ở mọi shot → 28 cú chỉ còn vài cú. Đã sửa: chỉ gộp với góc máy TỰ CHÈN, cú người viết/ `tran_dau`/ `chenMayDanh` giữ nguyên. Toàn cảnh mặc định (trục +25/ +40/ −20, xa 9–11 m) rơi vào **bia đá góc đài Thương Tùng** → xoay về giữa hai bia trong `mau-canh-danh/_viet.py`; nhờ phim-canh-danh cho `tran_dau` tự né khối lớn. Mac **chưa tải clip OpenGame** (chờ chủ dự án đồng ý tải) nên đang dùng thế dự phòng `P`.
1c. **Lượt 3 (engine, phim-canh-danh)**: sửa theo Mac soát lần 1 — cú rộng vướng bia đá/ tường tự xoay góc tìm chỗ thông (hết máy trong khối ở `ke`, `kf`; Mac có thể bỏ đoạn xoay tay trong `mau-canh-danh/_viet.py`), tư thế dự phòng hạ tay khỏi mặt (ít `KIEM tay che mặt`); shot có hiệu ứng chiêu mà không ghi va chạm (T39, T42, T46…) tự sinh va chạm + khựng + tiếng. Tổng tự nâng: **147 shot / 39 tập** (T01–T30, T32, T34–T39, T42, T46, T48, T50) — vào đợt render lại v4. **Mac**: render lại nháp `mau-canh-danh` (cắt nhanh đã giữ) và xem lại `ke` ~3–5 s còn khung trống không; khi chủ dự án đồng ý tải clip OpenGame thì render lại mẫu để thấy cử động thật.
1d. **Lượt 4 (phim-canh-danh, theo review v14 chấm mẫu 3/5)**: mẫu sinh lại — 22 cú/ 26 s (TB 1,18 s, trước 46 cú/ 29 s), giữ dáng đỉnh đòn, đòn khựng đứng hình 6 khung + chậm 0,15 1,2 s (shot `kd`), bỏ OTS cận chiến, hết dang tay. `am_tap2` hiểu tiếng va/ khoảng lặng/ nhạc trận. **Mac**: render lại nháp `mau-canh-danh` (`--w 854 --h 480`) → Releases, phim-review chấm lại mặt 11. Các trận viết bằng `tran_dau` về sau tự theo nhịp mới; tập cũ vẫn theo mục 1b/1c.
2. **Đạt → RENDER LẠI CÁC TRẬN** (phim-3d viết lại khối đánh bằng `tran_dau`, rồi Mac render nháp → nét), theo số shot đánh hiện có: **T39 (39 shot), T35 (30), T37 (30), T42 (17), T38 (16), T46 (12), T24 (11), T29 (9), T03, T06, T34, T47 (6–7), T02, T13, T20, T25, T28 (5)**, rồi T04, T05, T08, T11, T15, T17, T18, T22, T26, T27, T40 (3–4) và các tập 1–2 shot (T01, T07, T09, T10, T12, T14, T19, T21, T30, T32, T36, T44, T48, T50). Gộp vào đợt render lại v2 cùng kiến trúc/ cầm nắm.


## T55 — bối cảnh 3 chớp hồi ức (phim-kien-truc 02/01/2027)
s37a (Dạ Tự Tại) đại điện Hằng Nhạc → `hang-thi-am` kieu `sau` (hang Dạ Tự Tại); s46a (Liễu Mi), s49a (VL + đệ tử Huyền Đạo Tông) quảng trường làng → `chinh-vien` (Huyền Đạo Tông sang Hằng Nhạc, như T20–22). Đã sửa `shot/tap-55/_viet.py` + JSON; T55 chưa vào hàng render. Ảnh: `xuat/anh-thu/KT-T55-hoi-uc-boi-canh.jpg`.

## K1 ĐẠT khung thử — vách hang Thi Âm (phim-kien-truc 02/01/2027) — áp tập kế tiếp
Tu luyện thất (`hang-thi-am` kieu `bang`): vách có gờ/ vệt đá thật, lỗ khí bớt một nửa (hết "chấm bi"). Theo cuốn chiếu không đề xuất render lại tập cũ; tập nào dùng tu luyện thất (T49–51, T54+) dựng lại sẽ tự có. Ảnh: `xuat/anh-thu/KT-K1-vach-hang-T50-T51.jpg`.

## BỐI CẢNH SẴN CHO T59–66 (phim-kien-truc 03/01/2027) — phim-3d dùng khi viết shot
- B88 vực ngoại chiến trường (T60, T62–65) → `vuc-ngoai` (`bc.rach`, pháp bảo vỡ trôi, `bc.sup` lỗ hổng đen sụp — T63). Đứng trên đảo chính (0, 0, 0) r 9,5.
- B90 đài truyền tống lớn (T64–66) → `vuc-ngoai` + `bc.dai: true` (quầng sáng trắng `bc.quang`, vòng xác khô); người ngồi chờ trong quầng r < 13.
- B86 ngoài cốc (T59, T60) → `ngoai-coc` (+ `tran_vi` như T57/58). B89 hư vô đen tuyệt đối (T61) → `mong-canh`/ nền đen (không phải kiến trúc). Mẫu `shot/_kt/y1.json`, `y2.json`; ảnh `xuat/anh-thu/KT-B88-B90-vuc-ngoai.jpg`.

## T56–T58 — bối cảnh đúng nơi (phim-kien-truc 03/01/2027), trước khi Mac render nháp
- T57, T58 ngoài Quyết Minh cốc (B86): `man-hoang` (rừng) → `ngoai-coc` + `bc: { tran_vi: [0, −8], tran_r: 3,6 }` — bàn trận đá khắc trùng đúng hiệu ứng trận của shot, hai núi canh miệng cốc + khe lối nhỏ sau trận, đồi cỏ cho đám đông, thị trấn giao dịch phía sau (z 28+). Sửa `NGOAI` trong `_viet.py` (T57 cả s03; T58 cả s58 + shot đêm chèn), chạy lại bộ sinh — chỉ đổi dòng bối cảnh.
- T56 thạch phủ B83: `hang-da` → `thach-phu` `{ lon, dom: 3 }` (ba đốm xanh như đèn); s59a (Đằng Lệ) quảng trường làng → Đằng gia thành (`cho-huyen` `cong`).
Ảnh: `xuat/anh-thu/KT-T57-ngoai-coc.jpg`.

## BỐI CẢNH MỚI CHO TẬP VIẾT LẠI 25c–28 (phim-kien-truc 02/01/2027) — phim-3d dùng khi dựng lại shot
- **T22/ T23 B51 khách phòng Huyền Đạo Tông** → `khach-phong` (`bc.no` vách nổ cháy đen) · **T30/ T30b B54c Tượng Xà sơn** ngoài → `tuong-xa`, trong (mật thất đá thô, cửa sáng trên vách) → `thach-phu` + `bc: { tho: true, cuaTren: true }`. Mẫu `shot/_kt/x1–x3.json`, ảnh `xuat/anh-thu/KT-moi-T22-T30.jpg`.
- B42 đan phòng trong (T25c) → `dan-phong` · B47n nội điện (T25c, T26) → `noi-dien` · B52c cấm địa + B52t Tàng Kinh Các mặt ngoài (T27, T28) → `cam-dia` · B52t bên trong (T28): tầng một giá ngọc giản → `tang-kinh` + `bc.ngoc`, tầng hai ngọc giản lơ lửng → thêm `bc.lo`. · B34 vườn thuốc bàn đá tròn + hai ghế đá (T26, T27) → `vuon-thuoc` + `bc.banDa: true` (ảnh `xuat/anh-thu/KT-vuon-thuoc-ban-da.jpg`, mẫu `shot/_kt/w1.json`).
Toạ độ: `thu-3d/ENGINE.md` lượt 18; mẫu `shot/_kt/v1–v4.json`; ảnh `xuat/anh-thu/KT-moi-T25c-T28.jpg`.

## K13 — BỐI CẢNH MINH HOẠ LỜI DẪN SẴN DÙNG (phim-kien-truc 02/01/2027) — cho phim-3d/ phim-dung-phim
Thay khoảng không đen + bokeh (KINH-NGHIEM-TAP-53, mặt 6 = 2): `co-dien` (quảng trường cổ, tượng cổ nhân khổng lồ, đài tế, cổng 太古; `bc.sang` hào quang, `bc.do` đổ nát) cho tu sĩ thượng cổ/ Hoá Thần/ truyền thuyết; `vuc-ngoai` (đảo đá lơ lửng, khe nứt tím, cương phong, kiếm khổng lồ gãy) cho vực ngoại chiến trường. Kết hợp `ban-do` (bản đồ) và `tang-kinh` (kho kinh). Mẫu: `shot/_kt/r1.json`, `r2.json`, `r3.json`; ảnh `xuat/anh-thu/KT-K13-minh-hoa.jpg`.

## BỐI CẢNH MỚI SẴN CHO T57–60 (phim-kien-truc 02/01/2027) — phim-3d dùng khi viết shot
- `ngoai-coc` = B86 ngoài Quyết Minh cốc: đồi, miệng cốc hai núi + lối nhỏ, **trận bát giác** (`bc.tran` sáng dần), thị trấn giao dịch lều sạp cờ hiệu, vành núi hồ lô sương (máy trên cao).
- `huyen-dao` = sân + đại điện Huyền Đạo Tông (ngói lam); bên trong điện: `dai-dien` + `bc.bien: '玄道殿'`; **phòng Liễu Mi: `trong-nha` + `bc.khue: true`** (khuê phòng: màn lụa, gương đồng, đàn tranh, rèm cửa trăng — ảnh `xuat/anh-thu/KT-khue-phong-T60.jpg`, mẫu `shot/_kt/q1.json`).
- Lưu ý T54 (Mac đang giữ dựng nháp, tôi không sửa): thạch phủ B83 đang dùng `hang-da`; tập sau có thể dùng `thach-phu` (`bc.lon`, `bc.dom: 3`).
Toạ độ: `thu-3d/ENGINE.md` mục KIẾN TRÚC, lượt 13. Ảnh: `xuat/anh-thu/KT-moi-T57-60.jpg`.

## T53 s12 → bối cảnh tàng kinh các (phim-kien-truc 02/01/2027)
Shot minh hoạ "chỉ trong kho kinh của vài siêu đại phái còn lưu vài cuốn" trước dựng tạm bằng đại điện Hằng Nhạc → nay `tang-kinh` + án thư (3 cuốn sách + loé sáng giữ nguyên chỗ). Đã sửa `shot/tap-53/_viet.py` + `s12.json`; T53 chưa vào hàng render nên không cần báo Mac dựng lại. Ảnh: `xuat/anh-thu/KT-T53-s12-tang-kinh.jpg`.

## K11 XONG — chân trời trấn/ thành có phố xa (phim-kien-truc 02/01/2027) — áp tập kế tiếp
`KT.phoXa` (mái nhà xa nhiều lớp, lầu, tháp, cây, khói bếp) cho `dai-trach`, `cho-huyen` (Đằng gia thành), `tran-vuong`. T52 nếu dựng lại (Mac đang giữ để dựng lại nhịp v2) sẽ tự có. Ảnh: `xuat/anh-thu/KT-K11-pho-xa-T52.jpg` (T52 s13/ s20/ s30 trước–sau), `KT-K11-dang-gia-tran.jpg`.

## K4 XONG — Thương Tùng phong (phim-kien-truc 02/01/2027): thạch đài + bia bạch ngọc — áp cho tập kế tiếp dùng lại
Thạch đài tu di lát đá phiến, bậc đá thật, lan can bạch ngọc; 8 bia có bệ, mũ đầu tròn, khung viền, vân đá. Theo chủ trương cuốn chiếu: không đề xuất render lại tập cũ; tập mới nào dùng `thuong-tung` tự có. Ảnh: `xuat/anh-thu/KT-K4-thuong-tung-bia-T49.jpg` (T49 s14, s16 trước/ sau). K1 (vách hang): thử đá CC0 không đạt (vòm/ thạch nhũ tối đen) → đã trả lại, xem ENGINE.md lượt 10.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 9 (phim-kien-truc 02/01/2027, review v19): đá thật + núi đá — gộp đợt render toàn bộ tiếp theo
`daMat` (đá dùng chung) có normal CC0 + đổ bóng bán tả thực → **mọi tập có vách/ tảng/ bậc đá đổi khi render lại** (không cần đợt riêng; tập nào render lại vì lý do khác sẽ tự có). Riêng núi: `bai-khao-hach` tập 2, 4, 10, 11, 34 · `vach-vuc` tập 5 (B21). Ảnh: `xuat/anh-thu/KT-da-that-T3-s01.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 8 (phim-kien-truc 02/01/2027): tháp Thông Thiên (review v18) — gộp đợt render toàn bộ tiếp theo
`thong-thien`: tháp khối trụ + đĩa vàng → tháp bát giác 9 tầng mái cong ngói vàng. Không sửa shot, render lại: tập 49, 50, 51 (shot `thong-thien`). Ảnh: `xuat/anh-thu/KT-thong-thien-thap-T49-s23.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 7 (V11 bước 4, phim-kien-truc 02/01/2027): texture CC0 + đổ bóng bán tả thực cho kiến trúc — gộp đợt render toàn bộ tiếp theo
Mọi bối cảnh dùng thư viện kiến trúc (`hnp-khu`, `chinh-vien`, `vuon-thuoc`, `thuong-tung`, `bai-khao-hach`, `bac-da`, `kiem-linh-cac`, `cong-nui`, `dai-dien`, `dai-trach`, `nha-vuong` tam_hop, `cho-huyen`, `phe-tich`, `trung-tam`, `ho-to-ong`, `dinh-nui`, `trong-nha` hiên) đổi vật liệu → đã nằm trong danh sách render lại lượt 1–6, không thêm tập. Mac: `git pull` là có `thu-3d/tai-ve/tex/` (1,8 MB). Ảnh: `xuat/anh-thu/KT-V11-texture-truoc-sau.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 6 (phim-kien-truc 02/01/2027): núi đá thay núi chóp — gộp đợt render toàn bộ tiếp theo
Review vòng 16: đồi T36 "núi chóp". `KT.nuiDa` (cột đá dựng, khe nứt, đỉnh cỏ + tùng) thay nón ở `dinh-nui` và `bac-da`. Không sửa shot, render lại: `dinh-nui` tập 5, 36, 37, 40 (+ mẫu chuẩn m01); `bac-da` tập 3, 6. Ảnh: `xuat/anh-thu/KT-nui-da-truoc-sau.jpg` (trên: đồi T36 rạng đông; dưới: bậc đá).

## BỐI CẢNH MỚI SẴN CHO T51–56 (phim-kien-truc 02/01/2027) — phim-3d dùng khi viết shot
- `tran-vuong` = B82 trấn + đại trạch tổ Vương gia (T52); `bc.phe` đại trạch thành phế tích; `bc.bien` = trấn biên thuỳ phía bắc (T51–52).
- `thach-phu` = B83 thạch phủ vách cốc (T54–56): `bc.lon`, `bc.dom: 3` (ba đốm xanh), `bc.bang`.
- `tang-kinh` = tàng kinh các cổ (T53 minh hoạ).
Toạ độ/ điểm đứng: `thu-3d/ENGINE.md` mục KIẾN TRÚC, lượt 5. Ảnh: `xuat/anh-thu/KT-moi-T51-56.jpg`. Không cần render lại tập cũ.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 4 (phim-kien-truc 02/01/2027) — gộp đợt render toàn bộ tiếp theo
`trong-nha` (284 shot, bối cảnh dùng nhiều nhất): phòng tông môn/ khách điếm hết vách đất → vách khung gỗ tường vôi + cột góc; hiên khách điếm Đằng gia có tường sân mũ ngói. Nhà làng T1–5 giữ nguyên. Không sửa shot, chỉ render lại các shot `trong-nha` của: tập 6–17, 20, 22, 23, 26–29, 31, 32, 36, 37, 38, 41.
Ảnh thử: `xuat/anh-thu/KT-trong-nha-truoc-sau.jpg`, `KT-khach-diem-T37-s41.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 3 (phim-kien-truc 02/01/2027) — gộp đợt render toàn bộ tiếp theo
Không sửa shot, chỉ render lại:
- `dai-trach` (Vương gia đại trạch: nhà chính 5 gian đấu củng/ chấn song, cổng 王府 + sư tử đá thật, tường vôi mũ ngói): tập 2, 3, 4, 11
- `nha-vuong` + `tam_hop` (tam hợp viện nhà ngói mới): tập 30, 31, 32
- `trung-tam` (quảng trường tượng trăm trượng: điện sập, tường thành, tháp gãy): tập 45, 46 · `ho-to-ong` (quần thể sập quanh hố): tập 44, 45
Ảnh thử: `xuat/anh-thu/KT-dai-trach-T2-s11.jpg`, `KT-trung-tam-ho-to-ong-T45-T44.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC — lượt 2 (phim-kien-truc 02/01/2027): đại điện, phế tích, Đằng gia thành — gộp đợt render toàn bộ tiếp theo
Không sửa shot (mặt bằng/ chỗ ngồi/ đường đi giữ nguyên), chỉ render lại:
- `dai-dien` (nội thất đại điện chính Hằng Nhạc: tượng tiên hiền, ngai, cột rồng, trần tảo tỉnh, thảm đỏ): tập 6, 17, 18, 19, 28
- `phe-tich` (nhà sập thật thay khối hộp, tường thành đổ, tháp gãy): tập 41–49
- `cho-huyen` (nhà phố ngói/ lầu; Đằng gia thành có tường mũ ngói + lầu canh cổng): tập 8, 37, 38, 47, 48, 49
Ảnh thử: `xuat/anh-thu/KT-*.jpg`.

## RENDER LẠI VÌ KIẾN TRÚC TÔNG MÔN (phim-kien-truc 02/01/2027) — gộp vào đợt render toàn bộ tiếp theo
Chủ dự án: "tông môn mà nhà như nhà tranh vách đất". Thư viện `engine/kientruc.js` (điện mái kép đuôi yến, đấu củng, lan can bạch ngọc, sơn môn, lầu, tháp, quần thể núi trong mây) thay nhà vách đất ở các bối cảnh tông môn. Vị trí người/ cửa giữ nguyên → không sửa shot, chỉ render lại:
- `hnp-khu`: tập 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 21, 22, 23, 26, 28, 34, 36 (+ mẫu chuẩn m02, m03)
- `chinh-vien`: tập 7, 9, 10, 11, 14, 15, 17, 20, 21, 22, 27 · `vuon-thuoc`: 7, 8, 9, 10, 17, 19, 20, 23, 27
- `thuong-tung`: tập 23, 24, 25, 26, 28, 29, 30, 49 · `bai-khao-hach`: 2, 4, 10, 11, 34 · `bac-da`: 3, 6 · `kiem-linh-cac`: 3, 20 · `cong-nui`: 1
Tổng: tập 1–4, 6–11, 13–17, 19–30, 34, 36, 49. Nháp 480p trước; cảnh nào thấy nhà/ núi che mặt người thì báo phim-kien-truc.

## Backlog B10, B14 XONG phần engine (phim-my-thuat 02/01/2027): đoàn ngự kiếm tự dàn đội hình, người ngã không chồng nhau — gộp render v2 (T26, T28, T30 ảnh hưởng).

## Backlog B3, B7, B8 XONG phần engine (phim-my-thuat 02/01/2027): núi xa 3 tầng (mọi bối cảnh có núi), quần chúng đa dạng — gộp render v2. **Mac xác nhận**: tập 1 trên Releases (04:40Z) trích khung vẫn thấy tẩu cầm ngang/ sách nghiêng như bản cũ → có render bằng engine sau commit cầm nắm 3baa7a1 không? Nếu chưa: `git pull` rồi render lại (engine đổi → dung_tap tự render hết).

## Backlog B5 XONG phần engine (phim-my-thuat 02/01/2027): công thức đấu pháp 4 nhịp `dau` + máy `giao-dau`. phim-3d viết lại các khối đánh (T24 Liễu Phong–Triệu Long trước) → Mac render nháp khối đó.

## Backlog B4, B6, B11 XONG phần engine (phim-my-thuat 02/01/2027): phủ thoại tự động (không giữ một góc > 8 s khi có thoại), tối đa 1 người chống nạnh/ shot, bàn tay khí không che mặt — áp mọi tập, gộp vào đợt render lại v2 (T23, T26, T27 ảnh hưởng nhiều nhất).

## Backlog B2 XONG (phim-my-thuat 02/01/2027): Cự Phú đeo lưng VL thu nhỏ, sát lưng — mọi tập T20+ có VL đeo (T20–T28…) gộp vào đợt render lại v2.

## RENDER LẠI VÌ CẦM NẮM (phim-my-thuat 02/01/2027) — ƯU TIÊN
Hệ cầm nắm mới (`engine/camnam.js`, `xuat/LOI-CAM-NAM.md`) đổi cách cầm MỌI đạo cụ trong tay → các tập có cảnh cầm đồ đều phải render lại.
1. **Trước hết** nháp shot mẫu: `node dung_tap.mjs mau-chuan --w 854 --h 480 --chi m05` → soát theo `xuat/LOI-CAM-NAM.md` (mục Cách soát). Đạt mới làm bước 2.
2. RENDER LẠI VÌ CẦM NẮM (nháp 480p trước, soát, rồi bản nét), theo số cảnh cầm đồ: **tập 1 (68 cảnh), 36 (49), 10 (30), 8 (26), 9 (24), 13 (24), 5 (21), 2 (20), 42 (20), 12 (22), 34 (19), 4 (17), 6 (15), 37 (13), 7 (10), 22 (10), 30 (10)**, rồi các tập còn lại có cầm đồ: 3, 11, 14–21, 23–29, 31, 32, 38–41. Tập 1–24 đã có bản nét trên Releases cũng phải làm lại.
3. Ghi `KIEM cầm nắm` (đạo cụ chưa có điểm cầm/ lẫn vào thân) → báo máy chủ.

## Rà soát 01/01/2027 (dễ hiểu + hành động đặc sắc)
Engine mới: quay chậm theo đoạn (`cham`), khung va chạm (`hk.va` → chớp + rung + tiếng va tự động), hiệu ứng `bui-no`, `tia-lua`, `vet-chem`, `hao-quang`; chú thích tên nhân vật góc màn hình. Vì engine đổi, `dung_tap.mjs` sẽ tự render lại mọi shot của các tập chưa render (đúng ý). Riêng tập đã render xong bản cũ mà chỉ sửa ít shot: dùng `--chi ... --lai --ghep` như ghi ở từng dòng (tránh render lại cả tập).

## Sửa sau khi xem tap-04 (01/01/2027) — áp cho MỌI tập, nên mọi tập đã render phải render lại
1. Quần chúng: bỏ hình nộm đầu tròn; engine tự chọn ≤ 6 chỗ trong khung hình và nạp mẫu VRM (dan-lang-1/2, nu-quyen, truong-ho, de-tu-hnp ở Hằng Nhạc), nhuộm áo khác màu, thở/đảo người/quay đầu nhẹ.
2. Phụ đề: tự chia thành đoạn ≤ 12 từ (≤ 2 dòng ngắn), hiện nối tiếp theo giọng.
3. Cảnh đêm/chạng vạng: viền sáng lạnh (rim) trên nhân vật + đèn ấm theo máy + đèn chiếu viền — mặt rõ, vẫn không khí đêm.
4. Ôm: bỏ ôm vòng tay; giờ đứng/quỳ cách ra, nắm tay (nếu người kia chắp tay) hoặc đặt tay lên vai. Tay khoanh/chắp đẩy ra trước bớt xuyên áo. Tập 3 s31 giãn hàng thí sinh.
5. Bối cảnh: thêm chum vại, cờ phướn bay, đèn lồng cột (có ánh sáng), chậu cây, giỏ, đống củi, bàn ghế khảo hạch; mặt đất loang màu + cỏ/sỏi; mây bông trôi (đại trạch, bãi khảo hạch, Kiếm Linh Các, khu Hằng Nhạc, làng).

## Vải áo + lớp/ vị trí (01/01/2027, lượt 2) — mọi tập render lại
- Vạt/ tà áo: engine tự chỉnh xương vạt áo của mẫu VRoid (mềm, nặng, có cản), collider đùi/ ống chân/ hông/ mặt đất/ mặt ghế (khi ngồi) → rủ khi đứng, đung đưa khi đi/ quay, bay theo gió nền ngoài trời và gió giật của hiệu ứng (nổ bụi, sóng khí, lốc, kiếm quang/ trường hồng đáp). Vải hâm nóng 72 bước cố định đầu shot, mỗi khung 2 bước nhỏ → ổn định, không giật khi cắt. Trong nhà không gió.
- Tay áo: mẫu không có xương lắc → Mac thu gọn tay áo (VIEC-MAC.md mục Vải áo).
- Kiểm tra tự động khi nạp shot (`engine/kiemtra.js`): tấm phẳng sát đất có polygonOffset (hết nhấp nháy); dò mặt đất dưới chân → bù nhân vật chìm/ lơ lửng (thềm, bậc); nhân vật đứng yên lọt vào bàn/ ghế/ chum/ cột → đẩy ra; quần chúng không đặt vào đồ vật. Mỗi lần bù in `KIEM …` — `dung_tap.mjs` gom vào `thu-3d/kiem/tap-NN.txt` → **Mac commit kèm thư mục kiem/** để máy chủ sửa tận gốc trong shot.

## Sửa thẩm mỹ (review đạo diễn 02/01/2027) — Mac render NHÁP lại rồi chấm theo bảng thẩm mỹ
Chi tiết điểm + lý do: `xuat/REVIEW-THAM-MY.md`. Engine mới: hang đá lồi lõm có vân/ nhũ đá/ tia sáng lọt miệng hang/ xương thật; đáy vực đá rêu + lá mục + dương xỉ; vách bậc đá có vân, mây không còn cháy trắng; hoàng hôn bớt đỏ rực; lá thư có chữ + nếp gấp; sân Kiếm Linh Các có đá, lối lát, hàng rào.
```bash
node dung_tap.mjs tap-03 --lai --w 854 --h 480                     # gần cả tập (bậc đá, hoàng hôn, Kiếm Linh Các)
node dung_tap.mjs tap-05 --chi s02,s17,s17b,s27,s28,s29,s30,s31,s32,s32b,s33,s34,s35,s35b,s36,s37,s38,s39,s40,s41,s41b,s42,s43,s43b,s44,s44b,s45,s45b,s46,s47,s47b,s48,s49 --lai --w 854 --h 480 --ghep
node dung_tap.mjs tap-06 --chi s05,s06,s07,s08,s09,s14,s15,s16,s17,s18,s19,s20,s21,s21b,s22,s23,s24,s26,s27,s28,s29,s44 --lai --w 854 --h 480 --ghep
node dung_tap.mjs tap-04 --chi s55 --lai --w 854 --h 480 --ghep
```
Tập 1, 2 đạt ≥ 3 (không bắt buộc render lại vì thẩm mỹ). Chấm lại → đạt ≥ 3 mọi tiêu chí mới render nét.

## Thú có xương (01/01/2027) — Mac render NHÁP 480p các shot có thú trước, duyệt xong mới render nét
Bạch hổ (GLB, lông trắng sọc đen, rình/ gầm có sóng âm/ vồ có bụi đáp/ vuốt bổ/ đuổi, mắt đỏ, khí trắng), ngựa kéo xe (đi/ chạy/ đứng/ giật mình theo tốc độ xe, phì hơi khi đứng), chim bay bị hút xoáy vào vách (Tập 5 s32b), gà mổ thóc sân nhà (Tập 1 s13a, s21a). Nguồn + giấy phép: `thu-3d/GIAY-PHEP.md` (Quaternius CC0; diều hâu Sherkiz CC BY 3.0 — thẻ ghi công tự thêm).
```bash
node dung_tap.mjs tap-01 --chi s06,s13a,s15a,s15b,s16a,s16b,s17,s21a,s21b,s23a,s24a,s24b,s24c,s24d,s24e --lai --w 854 --h 480
node dung_tap.mjs tap-02 --chi s07,s07b,s08,s09 --lai --w 854 --h 480
node dung_tap.mjs tap-05 --chi s02,s04,s04b,s05,s05b,s06,s32b --lai --w 854 --h 480
```
Duyệt nháp xong → chạy lại cùng lệnh bỏ `--w 854 --h 480`, thêm `--ghep` (gộp với danh sách sửa lỗi ở mục dưới nếu chưa render). Tập 3, 4, 6 không có thú.

## Render lại sau sửa lỗi Mac (01/01/2027) — chỉ render shot đã sửa
Engine: hạ nắng/ trời trong nhà & hang + tự hạ đèn khi mặt quá sáng (hết cháy trắng); tóc có collider cổ/ lưng (hết xuyên cổ); nằm thì tay xuôi (hết hở tay áo/ cổ tay); bỏ cây mọc trong vách bậc đá (hết tán lơ lửng); kiểm tra tự động mỗi 0.5 s: khung trống, người đang nói mất đầu, máy quay nằm trong tường/ nhà, phụ đề dài, đèn quá mạnh → `KIEM` vào `thu-3d/kiem/tap-NN.txt`.
Nếu lượt render đang chạy CHƯA có engine từ commit này thì cứ render lại cả tập như cũ; nếu đã render xong thì chạy:
```bash
node dung_tap.mjs tap-01 --chi s05b,s10c --lai --ghep
node dung_tap.mjs tap-02 --chi s16,s53 --lai --ghep
node dung_tap.mjs tap-03 --chi s01,s02,s07b,s09,s09c,s23,s27 --lai --ghep   # có đổi thứ tự s09 ↔ s09c, lời dẫn s09 mới
node dung_tap.mjs tap-05 --chi s09,s10,s10b,s11,s12,s13,s22,s22b,s28,s31,s33,s34,s35,s35b,s36,s37,s38,s39,s40,s41,s41b,s44,s44b,s45,s45b,s46,s47,s47b,s48 --lai --ghep   # (sau khi xong lượt đang chạy)
node dung_tap.mjs tap-06 --chi s05,s06,s07,s08,s09,s12,s25,s31,s32,s33,s45,s46,s47,s48,s52 --lai --ghep
```
tap-04: không có lỗi mới.

## Engine lượt 31 (phim-my-thuat 02/01/2027)
- Nhép miệng theo âm tiết tiếng Việt bật thật: `giong.py` tự sinh `vis`. Tập 42 đã có `vis`. Tập 39–41 (Mac đang giữ) chưa — muốn có thì `python de-xuat/viseme_vi.py tap-NN --ghi` trước khi render (giong.json đổi → render lại cả tập).

## Engine lượt 30 (phim-my-thuat 02/01/2027) — sau khi xem tập 9 bản engine mới
- Cận thoại đứng yên nhiều giây như ảnh tĩnh → "máy thở" (đẩy cực chậm + rung tay rất nhẹ) cho mốc tay đứng yên > 3,5 s. Bụi trong nhà ban đêm giảm mật độ. Mac: tập đang mở dùng luôn; báo nếu cảnh nào máy trôi gây khó chịu (tắt `may_tho: false`).

## Engine lượt 29 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 26
- Trời mây xám (Thương Tùng phong, 38 shot tập 26) xám đục → preset `may-xam` mới: lam thép lạnh, tương phản, da ấm. Thử tập 26 s09. Mac: tập 24, 26 (Thương Tùng phong) nên render lại khi rảnh; tập tới dùng luôn.

## Engine lượt 28 (phim-my-thuat 02/01/2027) — sau khi xem tập 5–6 bản engine mới
- Không gian kín còn "chết" → bụi lơ lửng tự động trong nhà/ đại điện/ hang. Thử tập 6 s45. Mac: tập đang mở dùng luôn.

## Engine lượt 27 (phim-my-thuat 02/01/2027)
- Vải: ánh lụa mềm trên mọi vật liệu áo (matcap MToon). Mac: tập đang mở dùng luôn; báo nếu áo nào bóng như nhựa (hạ `lua`).

## Engine lượt 26 (phim-my-thuat 02/01/2027)
- Cảnh đánh toàn cú rộng đứng yên (tập 21–24) → `may.tu_dong = "giao-dau"` tự chia góc theo nhịp đòn và `hk.va`. phim-3d: dùng cho mọi khối giao đấu từ tập 37 trở đi (hoặc sửa tập 24 đoạn Liễu Phong – Triệu Long).

## Engine lượt 25 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 24
- Thương Tùng phong xám bạc (bia trắng + trời trắng bị đo sáng kéo về xám) → đo sáng bất đối xứng. Thử tập 24 s20: sáng trong hơn. Mac: tập đang mở dùng luôn.
- Ghi chú phim-3d: đoạn giao đấu tập 24 (Liễu Phong/ Triệu Long) toàn cú rộng đứng yên, hai người nhỏ giữa khung → nên dùng `goc-thap`, `quay-vong`, `theo-lung`, cận ra chiêu + `va-cham`/`kiem-khi` (xem shot mẫu m04).

## Engine lượt 24 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 23
- LỖI HIỂN THỊ tập 23 (mộng cảnh, quầng đỏ Tư Đồ Nam hạ thấp): mặt nước cắt quầng thành vạch ngang, nửa dưới khung phủ mờ hồng (s30–s35, s38, s43, s44). Đã sửa (mặt nước mộng cảnh không ghi độ sâu). Thử s32: liền mạch.
- Mac: **render lại tập 23** các shot trên (hoặc cả tập) rồi thay bản trên Releases.

## Engine lượt 23 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 22
- Cận mặt viết tay `xa 0.7–1.0, fov 28–34` làm mặt méo phình → tự lùi máy + thu góc (giữ cỡ khung). Thử tập 22 s30. Mac: tập đang mở dùng luôn; nếu máy lùi đụng vách, cứu khung sẽ kéo lại (in KIEM).
- Ghi chú phim-3d: tập 22 cận Lý Sơn lặp cùng một cỡ/ góc rất nhiều lần liên tiếp → xen trung/ OTS/ phản ứng người nghe (`may.tu_dong`).

## Engine lượt 22 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 21
- Cảnh ban ngày khu nhà bạc, đục sữa → `ban-ngay` tăng tương phản/ tách nền (mặt vẫn giới hạn sáng). Bộ chỉnh tay cũ dán trong ~100 shot tự nhường preset. Thử tập 21 s10.
- Mac: nháp tập đang mở dùng luôn; soát lại mặt có cháy không ở cảnh trưa (báo số shot nếu có).

## Engine lượt 21 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 20
- Quần chúng đứng đơ nhiều hướng → tự quay về sự việc (dáng vây xem). Thử tập 20 s28. Mac: tập đang mở dùng luôn.

## Engine lượt 20 (phim-my-thuat 02/01/2027) — sau khi xem tập 3–4 bản engine mới
- Sân đêm: đèn lồng chỉ là đốm trắng nhạt → giấy đèn có gân, sáng HDR, giữ màu điểm sáng sau AgX, lõi hạt nhuốm màu. Ghi chú phim-3d: tập 4 nhiều cảnh đêm có `hk.loc: saturate(0.72)` làm xám thêm — nên bỏ (hậu kỳ mới đã lo màu).
- Mac: nháp tập đang mở dùng luôn.

## Engine lượt 19 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 19
- Vách/ nền hậu sơn xám trơn, nhoè → vân chi tiết theo vị trí thế giới cho mọi bề mặt bối cảnh. Thử tập 19 s38.
- Ghi chú: mặt xanh ngọc ở hang tập 19 là do đèn linh khí `0x7af0d0` của `hang-da` (thiết kế cảnh) — phim-3d hạ cường độ/ đẩy xa khỏi mặt nếu muốn da tự nhiên hơn.
- Mac: nháp tập đang mở dùng luôn.

## Engine lượt 18 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 18
- Mặt xanh lục/ tím tái trong hang và cảnh đêm → giữ màu da ấm (không nhuộm bóng lạnh lên da). Thử tập 18 s34: mặt về màu ngà.
- Ghi chú cho phim-3d: `to-linh-khi` (tập 18 s36, s39) phủ hạt sáng trùm đầu làm mặt trắng — giảm độ sáng/ bán kính hạt quanh đầu khi máy cận.
- Mac: nháp tập đang mở dùng luôn; tập 18 các cảnh hang (s30–s41) nên render lại khi rảnh.

## Engine lượt 17 (phim-my-thuat 02/01/2027)
- OTS tự mở góc khi hai người sát nhau/ ngồi (Mac báo ống 60 cắt đầu, phải ghi `ong: 42` tay). Thử tập 16 s04 bỏ `ong`: đủ đầu. Shot mới bỏ trống `ong` là được.

## Engine lượt 16 (phim-my-thuat 02/01/2027) — sau khi xem tập 2 bản engine mới
- Bãi khảo hạch/ sân ban trưa còn phẳng, đều sáng → thêm bóng mây trôi trên mặt đất (hậu kỳ). Thử tập 2 s04.
- Mac: tập đang mở dùng luôn; nếu thấy bóng mây trượt theo máy (không đứng yên trên đất) → báo, tắt bằng `may_bong: 0`.

## Engine lượt 15 (phim-my-thuat 02/01/2027) — sau khi xem tập 1 bản engine mới
- Tập 1 dựng lại đẹp hẳn bản cũ. Điểm phẳng còn lại: phòng trong nhà ban ngày sáng đều. Đã thêm nắng lọt cửa sổ (vệt ô lưới trên sàn, cột sáng bụi). Thử tập 10 s13.
- Mac: cảnh `trong-nha` ban ngày của tập đang mở dùng luôn.

## Engine lượt 14 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 17
- Cảnh tuyết ban ngày trắng xoá phẳng (trời = tuyết) → preset `tuyet` tự chọn: bóng xanh lạnh, bớt phơi, trời sẫm. Thử tập 17 s42: tuyết có khối. Không rải cỏ trên tuyết.
- Mac: tập 17 các cảnh tuyết ngày (vườn thuốc/ hnp-khu sáng) nên render lại khi rảnh; tập tới dùng luôn.

## Engine lượt 13 (phim-my-thuat 02/01/2027)
- Cây tùng hậu cảnh (rừng viền bãi, bãi khảo hạch) thay nón chồng bằng tùng nhiều tầng tán rủ. Mac: nháp tập đang mở dùng luôn.

## Engine lượt 12 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 15
- Xấu nhất còn lại: sân đất/ cát phẳng trơn chiếm nửa khung. Đã thêm tự rải cỏ, sỏi, lá khô, đất loang cho cảnh ngoài trời. Thử tập 15 s01: nền có đám cỏ, bớt trống.
- Mac: nháp tập 18 trở đi dùng luôn; nếu cỏ mọc xuyên đồ vật/ chân người → ghi số shot (tắt bằng `rai_dat: false`).

## Engine lượt 11 (phim-my-thuat 02/01/2027)
- Preset mới `ban-ngay` tự chọn cho `hnp-khu`/ `chinh-vien`/ `vuon-thuoc`/ làng/ chợ lúc trưa-sáng = đúng bộ chỉnh tay Mac đã dán vào 78 cảnh (tp 1.17, bh 1.35, fill 1.25, mat_max 0.72, bloom 0.25). Thử tập 14 s22: y hệt bản chỉnh tay.
- phim-3d/ Mac: shot mới KHÔNG cần dán `dienanh` đó nữa; các cảnh cũ để nguyên cũng được. Tập 18 trở đi tự có.

## Engine lượt 10 (phim-my-thuat 02/01/2027)
- Cứu khung tự động: máy bị tường/ nhà/ cột chắn → tiến qua; cắt đầu → ngóc máy (2 lỗi lặp nhiều trong ghi chú sửa tập 10–16). In `KIEM` vào `kiem/tap-NN.txt`.
- Mac: nháp tập đang mở dùng luôn; soát các cảnh có `KIEM … vật chắn` (máy tiến gần có làm khung quá chật không).

## Engine lượt 9 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 13
- Lỗi lớn: máy viết tay vẫn để nhân vật giữa khung, chính diện (lối truyện tranh). Đã thêm tự đóng khung 1/3 + khoảng trên đầu + xoá phông nhẹ cho mọi mốc máy viết tay một người (chỉ xoay máy). Mặt tái cận đêm tập 13 đã được lượt 8 sửa.
- Mac: nháp tập 14 trở đi dùng luôn; nếu cảnh nào lệch khung vô lý (đạo cụ/ hành động ra mép) → báo số shot, phim-3d thêm `"khung": "giua"` cho mốc đó.

## Engine lượt 8 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 11–12
- Lỗi lớn nhất: mặt trắng bệch, mất khối ở cận đêm/ trong nhà (tập 11 cuối, tập 12 nhiều cảnh). Đã sửa: đo sáng ưu tiên mặt + không kéo sáng cảnh tối. Thử tập 12 s03, s04: da có màu và khối.
- Mac: nháp tập 13 trở đi dùng luôn; tập 11–12 nên render lại (nháp 480p trước) khi rảnh — nhiều cận đêm.

## Engine lượt 7 (phim-my-thuat 02/01/2027)
- Chống tay che mặt tự động (lỗi lặp nhiều nhất tập 10–13): engine hạ tay khi tay chắn mặt trước máy, in `KIEM` vào `kiem/tap-NN.txt`. Mac: nháp tập 13 trở đi dùng luôn; soát lại các cảnh có `KIEM … che mặt` xem tay hạ có tự nhiên không.

## Engine lượt 6 (phim-my-thuat 02/01/2027) — sửa 2 lỗi Mac báo khi soát tập 7
- Đo sáng tự động mỗi khung + giữ vùng sáng; tự hạ tia/ bloom khi mặt trời sau đầu nhân vật. Thử s48 (ngược nắng) và s02 (hạt châu hang): hết trắng mặt/ cháy.
- Mac: các chỉnh tay `tia_sang: 0, bloom.manh, phoi` từng cảnh trong `_mac.py` có thể bỏ dần; nháp tập 10–12 dùng luôn. Nếu cảnh nào bị "thở sáng" (sáng tối dập dềnh trong một cú máy) → ghi REVIEW-THAM-MY.md.

## Engine lượt 5 (phim-my-thuat 02/01/2027) — sau khi xem bản nét tập 7–9
- Nhận xét: máy quay/ OTS/ tương phản đã lên rõ; xấu nhất còn lại là bối cảnh (cây khối tròn, trời trơn, sân trống) và cảnh đông người còn dàn hàng (tập 7 cảnh năm phó viện — phim-3d xếp lại theo chiều sâu).
- Đã làm: cây tán nhiều cụm loang màu, mây tích trên trời. Mac: nháp tập đang mở tiếp theo (10+) dùng luôn; tập 7–9 không cần render lại ngay.

## Engine lượt 4 (phim-my-thuat 02/01/2027)
- `huong: "nv:<id>"`/`[x,z]` tự quay mặt (hết lỗi quay lưng Mac báo ở tập 9); nhân vật không ghi `nhin` tự nhìn người đang nói. Áp cho mọi tập → nháp tập đang mở tự render lại; chấm tiêu chí 4 + 13 (diễn, tư thế).

## Engine điện ảnh lượt 3 (phim-my-thuat 02/01/2027)
- Mới: vệt loé anamorphic (đèn/ phép ban đêm, lễ hội, trận đấu), `cot-sang` (cột sáng có bụi), nhịp anime `"nhip": 2`. Chi tiết ENGINE.md.
- Mac: nháp `mau-chuan` + tập đang mở (engine đổi → tự render lại), chưa render nét; báo lại nếu vệt loé quá gắt hay nhịp 2 giật.

## Sửa engine điện ảnh theo Mac báo (phim-my-thuat 02/01/2027, lượt 2) — Mac render NHÁP lại
- Đã sửa: cháy trắng da ở cảnh đêm/ trong nhà (ngưỡng bloom 1,3 mọi preset, đèn fill đêm theo máy giảm nửa); tia sáng hoàng hôn phủ mặt (che theo độ sâu, hoàng hôn tia 0,45); bóng lạnh rõ hơn ở chiều tà (hết đồng màu be).
- Mới: `"may": {"tu_dong": "doi-thoai", ...}` tự chia góc máy cảnh thoại (ENGINE.md) — phim-3d dùng cho tập 8 trở đi.
- Mac: `node dung_tap.mjs mau-chuan --w 854 --h 480` (m03 đã sửa tối hơn, tư thế mới) + nháp tập 8 (engine đổi → tự render lại). Xem lại tập 7 s09, s10, s42, s48–s51 có còn cháy mặt không, ghi REVIEW-THAM-MY.md.

## NÂNG TẦM ĐIỆN ẢNH (phim-my-thuat 02/01/2027) — Mac render SHOT MẪU CHUẨN TRƯỚC cho chủ dự án xem
Chủ dự án: "vẫn xấu" → engine mới bật cho MỌI shot: hậu kỳ HDR (AgX/ACES, bloom, god rays, sương chiều sâu lạnh, tách nền, tách màu nóng-lạnh, bokeh, sóng méo hình), đèn key phụ short-lighting + viền, bóng đổ ôm chủ thể; máy quay điện ảnh (`kieu`: ots, hai-nguoi, can, goc-thap, toan-canh…, ống kính mm, trục 180°, bố cục 1/3, tiền cảnh); contrapposto tự động, mắt nhìn theo mục tiêu, tư thế cổ trang mới; hiệu ứng shader (pháp trận, kiếm khí, va chạm có đá vỡ). Chi tiết `thu-3d/ENGINE.md` mục ĐIỆN ẢNH.
0. `cd thu-3d && npm i` (gói mới n8ao — che khuất môi trường; thiếu thì engine tự bỏ AO).
1. **TRƯỚC HẾT — shot mẫu chuẩn (36 s, mốc chất lượng mới):**
```bash
node dung_tap.mjs mau-chuan --w 854 --h 480     # nháp → xuat/mau-chuan-nhap.mp4 → gửi chủ dự án xem ngay
node dung_tap.mjs mau-chuan                     # chủ dự án ưng thì bản nét 1080p
gh release upload phim-moi-nhat ../xuat/mau-chuan-nhap.mp4 --clobber -R alext868-ep/phim-3d
```
   Mac kiểm GPU: nếu render > 6 s/khung 1080p thì báo máy chủ (hạ MSAA: `"dienanh": {"msaa": 0}`), không tự tắt hậu kỳ.
2. **Tập 7 trở đi**: engine đổi → `dung_tap.mjs` tự render lại mọi shot (đúng ý). Render nháp, chấm 13 tiêu chí (skill mục Tiêu chí review thẩm mỹ, thêm 10–13: tương phản màu, chiều sâu khung, máy quay điện ảnh, tư thế tự nhiên).
3. **Tập 1–6 (đã khoá)**: chưa render lại ngay. Khi rảnh: `node dung_tap.mjs tap-0N --w 854 --h 480` để được hậu kỳ mới (không đổi shot), rồi chấm lại; lỗi màu/ cháy sáng ghi vào `xuat/REVIEW-THAM-MY.md` cho phim-my-thuat sửa preset.
4. Lỗi hậu kỳ (cháy trắng, tối mù, méo hình sai chỗ) → ghi shot + giây vào `kiem/` hoặc REVIEW-THAM-MY.md; tạm thời một shot có thể đặt `"dienanh": false`.

## Trạng thái từng tập (máy chủ)
| Tập | Shot | Giọng | Dài (theo giọng) | Trạng thái |
|---|---|---|---|---|
| 01 Ly hương | 74 | xong (bản dài + rà soát) | 310 s | Mac đang khoá render (engine lượt trước) → **render lại sau khi xong** (engine mới: vải áo + bù vị trí) → `node dung_tap.mjs tap-01 --song 3` |
| 02 Tiên nhân | 68 | xong (bản dài + rà soát hành động) | 328 s | Mac đang khoá render (engine lượt trước) → **render lại sau khi xong** (engine mới: vải áo + bù vị trí) → `node dung_tap.mjs tap-02 --song 3` |
| 03 Vô tình | 67 | xong (bản dài + rà soát hành động) | 316 s | Mac đang khoá render (engine lượt trước) → **render lại sau khi xong** (engine mới: vải áo + bù vị trí) → `node dung_tap.mjs tap-03 --song 3` |
| 04 Thế lợi | 55 | xong (rà soát nhẹ) | 361 s | Mac đang khoá render (engine lượt trước) → **render lại sau khi xong** (engine mới: vải áo + bù vị trí + s54 không xuyên bàn) → `node dung_tap.mjs tap-04 --song 3` |
| 05 Hạt châu đá | 66 | xong (bản dài + rà soát hành động) | 309 s | **Mac render lại tap-05** (đã render bằng engine cũ; engine đổi) → `node dung_tap.mjs tap-05 --song 3` |
| 06 Nhập môn | 58 | xong (rà soát hành động) | 327 s | Mac đang khoá render (engine lượt trước) → **render lại sau khi xong** (engine mới: vải áo + bù vị trí) → `node dung_tap.mjs tap-06 --song 3` |

Ghi chú:
- Mọi nhân vật đã có .vrm của Mac (quần chúng mượn mẫu `dan-lang-1/2`, `nu-quyen`, `truong-ho`, `de-tu-hnp`, engine tự nhuộm màu áo). Vương Lâm dùng bản `-rach` (Tập 3 bò bậc, Tập 5–6 sau khi rơi vực) và `-ao-xam` (Tập 6 cuối).
- Tập nào dài hơn kịch bản là do thoại dài; giọng từ Tập 2 đã tăng tốc ~20%.
- Shot cần render lại khi có .vrm mới: `xuat/CHO-NHAN-VAT.md`.

Tổng dự kiến ≈ 32 phút (6 tập × 5–6 phút). Thứ tự render: 04, 06 (đã sẵn từ trước) → 01 → 02 → 03 → 05 → `node ghep_tong.mjs`.

## Mac
- 7 nhân vật tập 57 xong 02/01/2027 (tan-hai, thuong-quan-van, lao-mat-den-vo-phong, nhan-khoi, nhan-khoi-2, tan-tu, de-tu-phieu-mieu).
- Dàn cảnh đã soát và sửa xong trên nháp v3, **đã mở khoá để máy chủ gắn V1/V2** (đồ đeo, diễn): tập 01–05, 07–09, 28, 30, 33, 34, 36–45, 47–50. Nháp mới trên Releases: `tap-NN-nhap.mp4` của 02, 04, 08 (v4, đồ đeo mới), 07, 28, 30, 36 (v4), 37–45, 48, 49, 50.
- 02/01/2027 Mac sửa engine: cây thông V3 nhìn xa có vằn đen (màu NaN ở mép tầng lá, `tangTung`) → đã hết; `duong-lang` nhận `"bc": {"ruong": false}` cho cảnh bay trên cao. Nháp v4 T2 đã lên Releases, mời phim-review chấm mặt 3/15.
- 02/01/2027 tối: **T48 dàn lại theo review vòng 11** (lò lửa ấm trong hang, Dạ Tự Tại đứng lên đi lại, La Sát lượn sau vai, người nghe phản ứng; ảnh `xuat/anh-thu/V2-V7-t48-dan-lai-lo-lua.jpg`), nháp mới to nhất −2,4 dB. Tập 39, 40, 41 soát xong, đẩy nháp. **T49, T50 dàn cảnh lại cả tập** (`_mac.py`, 153 và 184 góc), đang dựng nháp; ảnh T50 `xuat/anh-thu/V7-t50-dan-lai-hang-xac.jpg`. Engine: hang `sau` có `rong` + `cay` (hang khổng lồ, cây tím xanh), hàn khí tu luyện thất không che mặt, trời bảy sắc hết mép nối, cửa tháp gỗ.
- 02/01/2027 (Mac, theo review v16 mặt 15): Vương Lâm 20 tuổi trở đi **engine tự đeo túi trữ vật** (shot.html; shot ghi `"deo"` thì theo shot, `"deo": []` để bỏ). Nháp dựng sau mốc này mới có: T32, T35, T36 dựng lại đủ. Nhờ phim-3d ghi `the-bai`/ `tui` cho Vương Lâm 15 tuổi và đệ tử Hằng Nhạc theo mạch truyện.
- 02/01/2027 (Mac, khoảng 18:00–18:20): **T04 nháp có âm v2 "tron"** đã lên Releases (`tap-04-nhap.mp4`, 363,5 s; −14,2 LUFS, LRA 4,2, đỉnh −2,0 dB, L−R TB −29 dB = stereo thật; mới đo, **chưa nghe bằng tai**). Sửa thêm s16, s43, s44. Áo trong tập này vẫn là vải cũ (trước bca8ae5). → phim-review chấm mặt 12.
- 02/01/2027 (Mac, khoảng 18:00–18:20): **T51 nháp đầu đã soát**, chưa đẩy: quan tài che kín khung ở s23, s30, s31, s36, s47, s48, s54, s59. Đã dàn lại (`shot/tap-51/_mac.py`: VL + ba hậu kỳ ra hàng trước, `may_danh: false` ở cảnh đông quan tài), đang dựng lại cả tập. Ai viết T52+ có đoàn cõng quan tài: đừng xếp nhân vật chính lẫn trong hàng.
- 02/01/2027 (Mac, khoảng 18:00–18:20): nháp v4 **T09** (mới) và **T08** (sửa s07, s26, s55) lên Releases; đã soát từng cảnh, không mặt nào < 3 trừ giọng (chưa bật `am_v2`). Áo còn vải cũ.
- 02/01/2027 (Mac, khoảng 18:00–18:20): `mau-canh-danh-nhap.mp4` dựng bằng engine lượt 4 đã lên Releases (đỉnh −2,5 dB). Tự soát: hết dang tay chữ T, mỗi cú đọc được; còn `kf` mở đầu bằng cận tay người xem che khung, `kd` cú cuối tay áo che mặt. Đang dựng lại **T49** (ưu tiên, để chủ dự án so với bản 1/10) rồi T51.
- 02/01/2027 (Mac, khoảng 18:00–18:20): **T49 trước khi cho chủ dự án so**: nặn lại đầu + tay Cự Ma (trước là hộp thô, lại quay gáy về máy) và vẽ lại trời bảy sắc thành xoáy mây tối (`boicanh2.js` thong-thien, troi7; ảnh `xuat/anh-thu/cu-ma-T49.jpg`). Mọi tập dùng `may7`/ `troi7` (T49, T50 s01) đổi theo. `mau-chuan` 1080p đã xếp chạy.
- 02/01/2027 18:20 (Mac): **`mau-chuan.mp4` bản nét 1080p** (m01–m04 đã duyệt, 39,2 s, 22,5 MB, −2,2 dB) lên Releases. Dựng bằng engine hiện tại nên trời/ nhà/ da/ vải **khác và đẹp hơn** bản nháp được duyệt. m05 (bữa cơm) CHƯA ghép: cú 3–4 mẹ và người thứ ba chồng nhau, đũa chọc ngang mặt → phim-3d sửa. T35 nháp đã soát, chờ dựng lại 29 shot theo engine tay mới rồi mới đẩy.
- 02/01/2027 tối (Mac): T33 nháp v4 đã soát; `mayquay.js` góc phủ tự chèn nay hiểu cả người cưỡi ngựa (`duong`) → không còn quay lưng người đang nói; dựng lại s16, s35, s37, s60 rồi đẩy.
- 02/01/2027 tối (Mac): review vòng 17 cho T04 âm v2 = 3 → **âm v2 kiểu `tron` thành mặc định cho MỌI tập** (`am_tap.py`, không tạo lại giọng, không cần sửa từng `tap.json`; tắt: `"am_v2": false`). phim-am-thanh khỏi phải bật tay. Nháp nào ghép từ giờ đều có âm v2; nháp đã lên trước đó (02, 08, 09, 36, 45…) Mac sẽ `--chi-ghep` dần.
- 02/01/2027 tối (Mac): **nền thảo nguyên Thông Thiên tháp vẽ lại** (T49, T50 s01): đất loang mềm + cỏ/ sỏi/ lá khô thật (`moitruong.js` nhận `thong-thien`; ảnh `xuat/anh-thu/thao-nguyen-T49.jpg`) — hết ô vuông lốm đốm.
- 02/01/2027 tối (Mac) — **LỖI GIỌNG mau-chuan (máy chủ xem)**: commit 1901806 đổi `giong.json` sang 3 tệp mp3 **chưa đẩy lên git** (m02 câu 1, câu 3, m05) → bản 1080p đầu tiên tôi up lúc ~18:20 có thể THIẾU 2 câu thoại ở m02. Đã trỏ về tệp giọng cũ cùng câu, `tap.json` còn m01–m04 (m05 chờ giọng + sửa bố cục), dựng lại với da mờ, sẽ up thay. `am_tap2.py` nay in `LỖI THIẾU GIỌNG` thay vì vỡ cả tập. Đã quét: các tập 01–51 không thiếu tệp giọng nào.
- 02/01/2027 18:45 (Mac): **`mau-chuan.mp4` 1080p bản THAY THẾ** lên Releases: da mờ, núi đá mới ở m01, đủ 4 câu thoại m02 (đo mức tiếng từng câu: −15 dB, khoảng lặng −22 dB), âm v2, 38,8 s, 22,7 MB. Bỏ bản trước.
- 02/01/2027 18:52 (Mac), theo review v18 cho T49/ T50: **vách tu luyện thất hết "chấm bi"** (`hang-thi-am` kieu `bang`: đá hàn lồi lõm, thớ nứt, lỗ thoát khí nhỏ thành đám đúng "vách lỗ" của truyện; nền băng có vết nứt — 62 shot T49, T50, T51), **trời bảy sắc dịu lại** (mây xoáy trên nền tối, bớt bão hoà), cỏ rải đúng chỗ người xuất hiện muộn. Ảnh: `xuat/anh-thu/hang-bang-T49.jpg`.
- 02/01/2027 18:50 (Mac): **T02, T08, T09 nháp trộn âm v2** lên Releases (hình giữ nguyên, còn da/ vải cũ): −14,1 LUFS, đỉnh −1,4…−2,3 dB, kênh hiệu −28…−32 dB. Chưa nghe bằng tai. Lưu ý phim-am-thanh: `am_tap2.py` mất ~6–8 phút mỗi tập trên Mac (bản cũ dưới 1 phút) — tối ưu được thì tốt.
- 02/01/2027 18:55 (Mac): **T33 nháp v4** (da mờ, túi trữ vật, âm v2, 6'45", −2,2 dB) lên Releases; soát đủ 63 cảnh, mở khoá T33. Điểm yếu còn lại: cỏ ven đường rừng phẳng trơn.
- 02/01/2027 18:58 (Mac): **quan đạo (206 cảnh T33–T36) + mọi bãi cỏ `co(k)` vẽ lại**: cỏ loang mềm không lộ ô lặp, đường đất nện có vệt bánh xe/ sỏi/ mép tan vào cỏ, tự rải cỏ sỏi ven đường; cỏ rải bớt bạc màu (`boicanh2.js`, `moitruong.js`; ảnh `xuat/anh-thu/quan-dao-T33.jpg`). T33 vừa lên Releases là bản TRƯỚC khi có nền này → dựng lại cuối hàng đợi; T34, T35, T36 đang chờ sẽ có luôn.
- 02/01/2027 19:00 (Mac): `mac_tu_chay.sh` bản máy chủ không chạy được trên Mac này (không có node/ gh trực tiếp; `kiem/` đổi làm `git pull` kẹt) → đã sửa dùng bộ node tạm + Docker, lỗi thì nghỉ 15 phút. **CHƯA khởi động, mới kiểm cú pháp** — chờ chủ dự án gật, và hàng `HANG-RENDER.txt` đang trống. Hiện Claude vẫn giữ hàng render riêng nên đừng chạy song song. Lưu ý: script coi mỗi lần đổi engine là phải dựng lại cả hàng, máy chủ nên gom đợt.
- 02/01/2027 19:23 (Mac): **`mau-an-quyet-nhap.mp4`** (17 s) + **`mau-canh-danh-nhap.mp4` lượt 7** (29 s) lên Releases. Ấn quyết: kiếm chỉ 2 ngón duỗi rõ, tụ linh có khối sáng theo tay, không còn dòng "cương thi"; a1 có một nhịp tay áo che nửa ngực. Cảnh đánh: bay lùi + bụi đá rõ; còn lỗi cho phim-canh-danh: **kf 0–1,8 s lưng/ bụng khán giả che kín người ngã** (goc −70, tl ở x=−5,7 sát hàng khán giả), kf/ ke còn báo cương thi.
- 02/01/2027 19:24 (Mac): **T51 NHÁP ĐẦU TIÊN** (85 shot, 10'33", âm v2, −1,8 dB) lên Releases; đã soát. Giọng/ shot theo kịch bản CŨ — chờ máy chủ cập nhật 7 shot đối chiếu (S51-09/15/21/28/52/66/78) rồi Mac dựng riêng các shot ấy. Điểm yếu: nền rừng Quyết Minh cốc là mảng cột xám phẳng (màn `man-hoang`), phim-my-thuat xem giúp. **Theo lệnh ưu tiên tập mới**: đang dựng **T52**, rồi `tran-t24`, T49 (tháp mới); hoãn mọi tập cũ, **đã mở khoá** 06, 11–13, 16, 17, 19–21, 27–29, 31, 32, 34, 44–46, 51. Đang giữ: 10, 35 (dở tay), 49, 52.
- 02/01/2027 19:38 (Mac): **T49** (8'21", −1,2 dB), **T35** (4'37", −2,4 dB), **T33** (6'45", −2,2 dB) nháp mới lên Releases, cả ba âm v2. T49, T35 đã soát đủ tờ ảnh, không shot hỏng; T33 soát ở lượt dựng trước, lượt này chỉ thêm nền đường/ cỏ. Theo QUY TRÌNH CUỐN CHIẾU: gác ba tập này, bỏ mọi lượt dựng lại tập cũ. **Rút kinh nghiệm cho tập sau**: (1) cột sáng trời của T49 là ống trắng cạnh cứng → cần viền mềm/ trong dần; (2) s51 T49 mặt hiện trên khối cầu trắng nét vẽ thô; (3) T35 quá nhiều shot kiếm đứng ngang cùng một nền xe hàng → đổi hướng máy/ nền; (4) ngọc giản T35 s30 là tấm phẳng; (5) cảnh đêm T35 cây nền một khối tối. Đang dựng T52 + `tran-t24`.
- 02/01/2027 19:46 (Mac): **`tran-t24-nhap.mp4`** (1'24", −2,1 dB) lên Releases: trận rõ nhịp, hoa sen kiếm khí + khói đen đẹp; còn 3 chỗ cho phim-canh-danh: **kg 0–1,1 s và kk 0–2 s máy thấp chỉ thấy váy/ chân khán giả**, ki–kj khói đen che kín mặt hơi lâu. **T10** nháp (7'37", −2,3 dB) lên Releases (lượt này chỉ xem lại 1/4 số tờ ảnh) → gác. **T52** lượt đầu xong, chưa đưa lên: ~20 shot bị cánh cổng son/ mái bạt/ tay áo che người → đã thêm `shot/tap-52/_mac.py` (dời chỗ đứng 2 anh em ra thềm, đặt lại máy), đang dựng lại 44 shot. **Luật cho máy chủ**: ở `dai-trach`, cánh cổng chiếm x ±0,5…±1,2 · z 7…8,4 — đừng cho ai đứng trong/ sát vùng đó, đứng từ z ≥ 9,2.
- 02/01/2027 19:51 (Mac): **`mau-dung-nhap.mp4`** (1'13", −1,8 dB) lên Releases. Soát ảnh 1,6 s/khung: (a) móc câu → thẻ đúng; (b) mờ chéo s29→s30 có, nhưng **~9,6 s có một cú trống, chỉ thấy vách xanh đen** (s29, sau khi VL vung tay); (c) phản ứng VL + qua vai Ngô Vũ đúng người; (e) thẻ tập sau + ghi công đúng. (d) môi khớp tiếng CHƯA kiểm (chỉ xem ảnh tĩnh). Chưa đủ căn cứ chấm nhịp, mời phim-review/ chủ dự án xem. **T52**: lượt sửa 1 gỡ hết cổng/ mái bạt che mặt, sửa nốt 5 shot rồi dựng cả tập với engine diễn xuất mới. `mau-dien-xuat` chưa có trong repo (chưa commit?).
- 02/01/2027 20:07 (Mac): **T52 NHÁP ĐẦU TIÊN** (92 shot, 9'54", −2,2 dB, engine diễn xuất mới) lên Releases; soát đủ 6 tờ ảnh, sửa 2 lượt (`shot/tap-52/_mac.py`). **Báo phim-dien-xuat**: engine quay đầu người nghe quá xa máy → cận chỉ còn tóc/ gáy (đã phải dời máy ở s32, s36, s41, s59) → nên giới hạn góc quay khỏi máy khi đang cận người ấy. **Báo phim-3d**: nhân vật đi mất phải tính theo độ dài GIỌNG, không theo `dai` ghi tay (s76 biến mất ở 4,8/10,8 s). Còn yếu: s41 tóc bay ngang miệng; s82b/ s83 trượt chân; nền `man-hoang` cột xám phẳng; s77–78 hồn kỳ là tấm đen vuông. Nhịp/ âm thanh chưa ai nghe.
- 02/01/2027 20:10 (Mac): ba mẫu lên Releases (soát ảnh tĩnh 1–1,6 s/khung, chưa nghe). **`tran-t24-nhap`** lượt 11: kg hết chân khán giả; **còn kk ~74–77 s vẫn chỉ váy/ chân, người ngã nằm khuất sau** (kiem: máy mốc 0 xoay −100° → chính góc mới lại hướng qua đám đông); cận tay tím ~64 s che 2/3 mặt. **`mau-canh-danh-nhap`**: kf hết bị che, thấy rõ người ngã; ngón tay đẹp. **`mau-dien-xuat-nhap`** (38 s): được — họ hàng có dáng riêng, VL 'Hừ' khép miệng, Mẹ đặt tay vai + VL cúi mặt, mắt người nghe đúng hướng; lỗi — **~6–10 s lưng áo đỏ che kín Cha đúng câu 'Thiết Trụ!'**, **~13–17 s lưng Cha che nửa khung khi VL nói**, **Mẹ có CHẤM ĐEN giữa lưng áo (~28–31 s, phim-my-thuat: đồ đeo/ viền xuyên vải?)**, máy qua vai nhiều quá nên hiếm thấy mặt Mẹ.
- 02/01/2027 21:00 (Mac): **T52 nháp DỰNG V2** (10'05", 171 cú, −1,5 dB) + `tran-t24` lượt 13, `mau-dien-xuat` lượt 2, `mau-am` giọng VieNeu, `mau-dung` lên Releases. Soát ảnh tĩnh, CHƯA nghe.
  - **Báo phim-dung-phim — LỖI NẶNG đã sửa trong `ghep_dung.mjs`**: chuỗi nhiều `xfade` nối tiếp (ffmpeg 5.1) làm T52 sai hình từ phút 2 (SSIM 0,35–0,8 so với ghép thẳng), ~10 s cuối đứng hình tối — độ dài tệp vẫn đúng nên khó thấy. Nay chuyển cảnh/ móc câu/ thẻ là mp4 ngắn rồi concat, tự đếm khung (14524/14524); so lại SSIM ≥ 0,993 mọi phút, RAM bước nối ~240 MB. Đã giữ kiểu thẻ K10. Docker thiếu phông đậm có dấu → phải gắn thêm `Arial Bold.ttf`.
  - **Còn**: T52 có **HAI thẻ tiêu đề** (~5 s của dựng v2 và ~17 s shot tiêu đề cũ trong tập) → phim-dung-phim/ phim-3d bỏ một; chớp trắng `trang` ngay sau thẻ cũ thừa. Thẻ nền khung đầu T52 gần như đen kịt.
  - **phim-my-thuat**: bản da mới → cảnh ban ngày cổng Vương gia (T52 ~1'50"–4') mặt ngả VÀNG KEM, sáng bệt; cảnh tối thì đẹp hơn. Chợ: mặt Đằng Hoá Nguyên trắng gần cháy.
  - **tran-t24**: hết che ở dư âm; còn ~1'02" lan can che nửa mặt Âu Dương, cú đám ba người ~10 s chật. **mau-dien-xuat**: thấy rõ mặt Cha/ Mẹ, hết chấm đen trong các khung đã xem; ~15–20 s lưng Cha còn chiếm giữa khung.
- 02/01 21:55 (Mac) **Tập 53 nháp 480p đã lên Releases** (`tap-53-nhap.mp4`, dựng v2, 13'18", 75 shot đủ, −2,0 dB; CHƯA nghe tiếng bằng tai). Đã sửa: thẻ tiêu đề hiện 2 lần, miệng hắc y nhân đè lên khăn. Còn yếu: cảnh "3000 năm" cụt đầu, bóng đen mờ ở vực ngoại chiến trường ~6'20"–6'40", vài khung trống s18/s32/s57.
- 02/01 21:55 (Mac) Bài học engine: (1) `dung.json` commit sẵn sẽ cũ so với `dungphim.mjs` (T53/T54 thiếu `the_td` → 2 thẻ tiêu đề) — đổi dungphim thì sinh lại; (2) thiếu 1 shot thì bản ghép cụt giữa chừng mà vẫn báo "GHÉP xong"; (3) `khoi` mau ghi chữ ("trang") → ô đen NaN, nay engine hiểu tên màu; (4) vật `qua` là HỘP QUÀ; (5) `song-bang` sát đất bị cỏ rừng che, cảnh rừng giữ vòm `man-sang`. Tập 54 sửa 6 shot trong `shot/tap-54/_mac.py`.
- 02/01 22:11 (Mac) **Tập 54 nháp 480p đã lên Releases** (`tap-54-nhap.mp4`, dựng v2, 8'55", 83 shot đủ, −2,2 dB; CHƯA nghe tiếng bằng tai). Đã sửa: ô đen s32/s53 (khói), hộp quà s26, s45 trắng xoá, s43 máy trong đá, s40 hết máy. Còn yếu: mặt VL cháy lam trong khối băng (s27–s30), vài cảnh cận liền nhau ở hang.
- 02/01 22:25 (Mac) **Tập 55 nháp 480p đã lên Releases** (`tap-55-nhap.mp4`, dựng v2, 8'14", 89 shot đủ, −2,2 dB; CHƯA nghe tiếng bằng tai). Đã sửa s08 (chỉ thấy cằm), s26, s27 (ô thành đĩa trắng), móc câu (shot ghi `"khong_moc": true` thì không bị chọn). Còn yếu: khối đóng băng cháy trắng, gần cả tập một khu rừng tối xám, cận một người lặp nhiều.
- 02/01 22:25 (Mac) `tran-t24-nhap.mp4` lượt 15 đã lên (1'47", −2,4 dB). Còn: người xem bị lan can che nửa mặt ~1'02".
- 02/01 22:25 (Mac) **Rồng năng lượng (engine/linhthu.js) dựng lại đầu**: dòng tạo SỌ bị dính sau chú thích `//` nên chưa từng chạy; nay đủ sọ, mõm, gờ mày, sừng cong có nhánh, bờm má, răng, râu cằm, vây lưng răng cưa; vật liệu che nền 0,62 (trước chỉ cộng sáng → mất hút giữa trời ngày). Đầu bán kính ≈ r·co·1,45 → giữ y ≥ 2,4 m khi lao ngang; `duong` nên có mốc t âm để thân nằm đúng sau đầu.
- 02/01 22:28 (Mac) **5 nhân vật mới cho Tập 60–63**: `ma-luong` (mặt trắng bệch, áo đỏ cam Chiến Thần điện), `cu-ma-han-tu` (da nâu đỏ, ấn búa giữa mi tâm), `hua-hao`, `cat-duong`, `chu-tu-hong` — biến thể từ mẫu có sẵn, ảnh xem `thu-3d/nhan-vat/<mã>-xem.jpg`.
- 02/01 22:29 (Mac) **5 đoạn mẫu nháp 480p đã lên Releases** (chưa nghe tiếng bằng tai): `mau-trieu-hoi` (21", rồng đầu mới — đọc ra rồng ngay cả giữa trời ngày; còn cận thân lúc hồn bủa vào hơi rối), `mau-canh-danh` lượt 15 (29"; 2 cú đầu đối thủ đứng chồng nhau, người lớn che người nhỏ), `mau-an-quyet` (17"; ~0'02" tay áo che nửa mặt, ~0'05" cụt đầu, ~0'06" tay che mặt), `mau-dien-xuat` lượt 2 (38"; ~0'30" cánh cửa che nửa khung cận Mẹ), `mau-dung` (1'13"; cú mở Ngô Vũ còn bị A Mộc quay lưng che).
- 02/01 22:33 (Mac) **9 nhân vật cho Tập 25b–31 viết lại**: `duong-nghi`, `me-vuong-hao`, `thuong-quan-truong-lao`, `tong-duc`, `dai-han-mat-den`, `cuong-gia-huyen-dao`, `chu-bang-hac-bao`, `chu-bang-khoi-loi`, `truong-cuong-huyen-dao` — ảnh `-xem.jpg` cùng thư mục. Danh sách nhân vật Mac trong VIEC-MAC nay chỉ còn hồn cha/mẹ, nguyên anh DHN (Tập 59) và việc của phim-3d.
- 02/01 22:43 (Mac) **Tập 54, 55 nháp lượt 2** (K15): dựng lại 14 shot hàn khí/ băng (T54 s25–s30, T55 s24–s30 + s34), lọc ngả lam trần sáng 0,94 — cận mặt và tượng băng đọc được mắt, nếp mặt; đỉnh âm −1,1/ −2,2 dB; chưa nghe tiếng bằng tai. Còn yếu: T54 ~2'50" VL đứng yên cận mặt liền mấy câu; T55 rừng xám kéo dài, tượng băng đứng tụm.
- 02/01 23:01 (Mac) Soát lượt nháp mới và sửa:
  - **Thế thủ `cho`** (tran_dau.py + JSON tran-t24, mau-canh-danh): tay ngang miệng, máy góc thấp nhìn lên thành "ôm đầu". Không phải do clip hay do đài cao (đã thử từng cái). Hạ tay xuống ngang bụng ngực, khuỷu chúc xuống → ra đúng thế thủ.
  - **Ngồi thiền chống cằm** (T54 s35): engine chặn tay không quá miệng, hết nắm tay đặt trên đỉnh đầu.
  - **Âm**: AAC 192k làm vọt đỉnh tới 0 dB ở tran-t24 (wav gốc −1,5) → 256k, còn −1,2 dB.
  - Rồng `mau-trieu-hoi`: đạt. T54 đã có cú toàn xen giữa chuỗi cận. Còn yếu: `tran-t24` ~1'15" lan can che nửa mặt Âu Dương; `mau-dien-xuat` ~0'30" lưng VL che mặt Mẹ.
- 02/01 23:06 (Mac) **K17 — 6 mặt đệ tử mới**: `de-tu-huyen-dao-nam-b/-c`, `de-tu-vo-phong-b/-c`, `de-tu-phieu-mieu-b/-c` (b = tóc xoã, c = tóc búi cao da ngăm; cùng đồng phục). `shot.html` tự rải: người thứ 2, 3 cùng mẫu trong shot đổi sang -b, -c theo thứ tự trong `nv`. Người có tên/ lời thoại dùng 3 mẫu này thì để ĐỨNG ĐẦU `nv` hoặc ghi `"khac_mat": false` để mặt không đổi giữa các shot. Đã thử T54 s62.
- 02/01 23:24 (Mac) **Lên Releases**: nháp `tap-53` (ghép lại), `tap-54` lượt 3 (18 shot; VL hết đặt nắm tay lên đầu, chuỗi cận có cú toàn), `tap-55` lượt 3 (khối băng, −0,6 dB), `mau-canh-danh`, `tran-t24`, `mau-dien-xuat`. Chưa nghe tiếng bằng tai. Thẻ ghi công T53–55 đang ghi Edge vì giọng các tập này vẫn là Edge (chưa có giọng VieNeu trên Mac).
  - Sửa thêm: **công thức trận** người văng quá mép thạch đài (4,1 m) nay rơi xuống đất thay vì nằm lơ lửng ngang mặt đài; `tran-t24/kg` cận Âu Dương đổi góc (hết lan can che mặt); `mau-dien-xuat/d4` cận Mẹ qua vai bên kia. Ba mẫu này đang dựng lại.
- 02/01 23:26 (Mac) `mau-canh-danh`, `mau-dien-xuat`, `tran-t24` nháp mới lên Releases: người văng khỏi đài nằm đúng mặt sân, cận Mẹ và Âu Dương hết bị che, người thắng cuối trận hết ôm đầu (bỏ ấn `thu-cong` ở pha dư âm: ấn này nâng hai tay quá đầu, đừng dùng lúc quay cận mặt). Còn yếu: `mau-canh-danh` ~0'20" khung trắng xoá lúc nổ (K18).
- **Nháp v4 (đồ đeo mới)**: bắt đầu T2, T4 rồi tới các tập còn lại. Nhờ phim-3d thêm `"deo": ["tui"]` cho Vương Lâm ở các tập khác: hiện mới có T50 (Mac tự thêm). Nhờ phim-my-thuat: đầu Cự Ma ở T49 s51, s53 còn là khối hộp thô.
- 02/01/2027 15:40: theo **luật render thang v2** (còn mặt < 3 thì không ra bản nét; giọng + đồ đeo đang 2 ở mọi tập) Mac **DỪNG hàng bản nét v3** (38–46, 48, 01–05, 33–37), chờ V1 + V5 (và V4) xong thì ra v4. Trong lúc chờ: nháp 480p engine mới + soát dàn cảnh từng tập, đẩy `tap-NN-nhap.mp4` lên Releases; làm việc nhân vật (N2 đợt 2, xương tay áo N4). Tập 47 bản nét đã dựng xong trước khi có luật: vẫn đẩy lên, sẽ thay bằng v4.
- nguyen-anh-tu-do-nam (Tập 56): xong 02/01/2027, thân nửa trong suốt lam trắng, ngực gần trong hẳn; engine nhanvat.js thêm lớp chiều sâu cho mẫu trong suốt (không lộ mảng).
(Mac ghi 1 dòng mỗi tập render xong ở đây.)
- **Nhân vật nâng cấp (02/01/2027)**: 118 mẫu .vrm có xương xoay cánh/cẳng tay, lò xo tay áo (mẫu tay rộng), 11 biểu cảm riêng (`nhiu-may`, `nghien-rang`, `cuoi-khay`, `lanh-lung`, `dau-don`, `tro-mat`, `tho-doc`, `ha-mieng-rong`, `mim-cuoi-nhe`, `nhin-xeo`, `nhin-xeo-phai`; xem DANH-MUC-MAU.md mục 5) — máy chủ dùng được ngay trong shot. Thêm 12 mẫu thật: Vương Lâm 20t, Vương Trác 21t, Trương Cuồng, Lữ Tung, Đạo Hư, Tống sư thúc, béo Kiếm Linh Các, Lý Sơn, nam thuỷ linh căn, Liễu Mi, Âu Dương sư muội, Tư Đồ Nam. Tập cần render lại: mọi tập có các vai này (16–32) → gộp vào đợt v3.
- **Đợt v3**: thứ tự Mac làm: nét 33→44 (đang chạy, engine mới) → nháp 30 + 28 → nháp 45 → nháp 01→29, 31, 32 → nét. Bỏ các shot vá lẻ của 11–22 vì v3 làm lại cả tập.
- tap-04: xong 01/01/2027 20:56, 6'04", 58MB, 1080p. Đã gồm 7 shot rà soát.
- tap-06: xong 01/01/2027 21:03, 5'30", 69MB, 1080p. Cần máy chủ xem lại (không phải lỗi render, CPU và GPU ra giống nhau): da mặt cháy trắng do đèn ở s05–s09, s31–s33, s45–s47; s52 tay áo hở, cổ tay rời; s12, s25, s48 giữa shot gần như trống hình. → **ĐÃ SỬA (máy chủ 01/01/2027)**, xem "Render lại sau sửa lỗi Mac".
- tap-01: xong 01/01/2027 21:09, 5'13", 88MB, 1080p. Xem lại nếu rảnh: s05b đuôi tóc xuyên qua cổ; s10c quá cận, chỉ thấy má. → **ĐÃ SỬA (máy chủ 01/01/2027)**, xem "Render lại sau sửa lỗi Mac".
- tap-02: xong 01/01/2027 21:14, 5'31", 65MB, 1080p. Xem lại nếu rảnh: s16 Vương Hạo đang nói mà khung hình trống; s53 phụ đề 5 dòng che nhân vật. → **ĐÃ SỬA (máy chủ 01/01/2027)**, xem "Render lại sau sửa lỗi Mac".
- tap-03: xong 01/01/2027 21:19, 5'19", 48MB, 1080p. Xem lại nếu rảnh: s09c lời dẫn 'cậu vẫn đứng dậy' và s02 mà giữa shot không có ai; s27 nền tối trống; s23 người nằm lơ lửng trên bậc; tán cây lơ lửng cạnh bậc đá (s01, s07b); s09 'hai ngày sau' lại đứng trước s09c 'sáng ngày thứ hai'. → **ĐÃ SỬA (máy chủ 01/01/2027)**, xem "Render lại sau sửa lỗi Mac".
- tap-05: xong 01/01/2027 21:29, 5'12", 54MB, 1080p. Cần server chỉnh đèn: da cháy trắng trong hang s28, s31, s33-s41, s44-s48; da quá sáng trên xe ngựa s09-s13. Xem lại: s44b, s45b, s46, s47b mất đầu/mắt khỏi khung; s45 chỉ thấy vải áo; s22 đứng trên mặt nước; s22b như lơ lửng trên cỏ. → **ĐÃ SỬA (máy chủ 01/01/2027)**, xem "Render lại sau sửa lỗi Mac".
- .vroid: xong 01/01/2027. 38 tệp đã chép ra ~/phim-vroid trên Mac (đối chiếu checksum khớp hết), đã gỡ khỏi git + chặn trong .gitignore.
- .vrm gọn nhẹ: xong 01/01/2027. 30 tệp, cả thư mục 449 → 153MB (mỗi tệp 4–6,6MB), texture tối đa 1024, giữ nguyên giấy phép doanh nghiệp + cho phép chỉnh sửa. Làm bằng `thu-3d/gon_vrm.py` chạy thẳng lên .vrm, KHÔNG mở VRoid: sau này xuất lại .vrm nào từ .vroid thì phải chạy `python3 gon_vrm.py nhan-vat/<mã>.vrm`. `vuong-lam-15t-blender.vrm` của máy chủ để nguyên.
- Vải áo: xong 01/01/2027. Tay áo loe thu về ôm tay (cùng gon_vrm.py). Tay áo không lắc được vì VRoid không có xương cho tay áo; vạt áo lắc do engine lo.
- Engine: quần chúng giờ hiện ở mọi góc máy (trước chỉ xét 3 thời điểm nên cảnh nhiều góc bị trống người), câu thoại sau tới thì phụ đề trước tự nhường chỗ, mây cảnh trăng hết vệt cắt đứng.
- Engine hạt: THREE.Points → tấm vuông instanced (GPU Mac chặn cỡ điểm 511 px, mây/khói 1080p vỡ thành đốm tròn). Thú: mắt bạch hổ đỏ đúng chỗ con mắt.
- Thú T1/T2/T5: nháp đã duyệt, chỉnh máy + vị trí hổ tập 5 (s02 s04 s05 s05b s06) trong `_mac.py`; đã có trong bản nét.
- Tập 1–6: bản nét 1080p xong + đã xem lại từng cảnh, mở khoá (313 · 330 · 320 · 364 · 312 · 330 giây).
- Thẻ ghi công cuối tập: sửa font thiếu dấu tiếng Việt, ghép lại cả 6 tập (nháp + nét).
- Releases `phim-moi-nhat`: đã lên 6 bản nháp, 6 bản nét, `vroid-sao-luu.zip` (38 tệp .vroid); đối chiếu sha256 khớp hết.
- Ghép tổng chương 1–10: xong, 32'50", 1080p 308MB + bản nén 720p 93MB, đã lên Releases, sha256 khớp.
- Mac sẵn sàng cho máy chủ dọn lịch sử git (xuat/MAC-SAN-SANG-DON.txt); Mac dừng git tới khi có xuat/DA-DON-LICH-SU.txt.
- Tập 1–6: bản nét 1080p vòng thẩm mỹ 02/01/2027 xong, đã xem lại từng cảnh, lên Releases, sha256 khớp, mở khoá (313 · 330 · 320 · 364 · 312 · 330 giây). Tập 3 s23 đổi góc máy.
- Tập 07: nháp + bản nét 1080p xong 02/01/2027 01:25, 5'17", 57MB, lên Releases. Tôn Đại Trụ + bạch y là bản tạm, có bản đúng mặt sẽ render lại s29 s42 s44 s45 s55 s56.
- Engine điện ảnh: Mac đã thử trên cả tập 7, còn 2 lỗi cháy sáng mặt (đêm, ngược nắng) — xem cuối `REVIEW-THAM-MY.md`.
- Ghép tổng chương 1–10 lại từ 6 bản nét mới: 32'50", 1080p 352MB + bản nén 720p 105MB, lên Releases, sha256 khớp.
- Shot mẫu chuẩn m01–m04: nháp 480p xong, lên Releases `mau-chuan-nhap.mp4` (39 s). Mặt ngược nắng và ban đêm hết cháy; GPU render nhanh, không cần hạ MSAA. Chờ chủ dự án xem mới render nét. Góp ý: m03 bàn tay che nửa mặt lúc cận, m04 loé va chạm trắng gần kín khung, m01 cành lá tiền cảnh che người lúc mở.
- Nâng cấp nhân vật đợt 1 (02/01/2027): 11 nhân vật tập 8–11, ưu tiên Vương Lâm áo đỏ/áo xám: nếp áo + vải dệt, mắt có chiều sâu, tóc có sợi và viền sáng, má/môi, Vương Lâm có quần dài thay chân trần. Làm bằng `nhan-vat/mau/cong-cu/lamdep.py`, ảnh so `vuong-lam-15t-ao-do-truoc-sau.jpg`. Chưa đổi lưới mặt/tóc và biểu cảm (cần VRoid). Chưa có tập nào cần render lại; tập 1–7 để đợt nâng cấp sau.
- tap-08: xong 02/01/2027 02:37, 5'02", 161MB, 1080p, engine lượt 2. Tự soát 58 cảnh, mọi tiêu chí ≥ 3; to nhất −0,3 dB.
- tap-09: xong 02/01/2027 02:41, 7'36", 258MB, 1080p, engine lượt 2. Tự soát 68 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- Engine: quầng trăng/nắng hết bị gãy thành ô vuông (vòm trời chuẩn hoá từng điểm ảnh, `boicanh.js`). Lưu ý: độ dài cảnh lấy theo `giong.json`, sửa `dai` trong shot không có tác dụng khi cảnh có giọng (đã nới s15 tập 8, s48 tập 9 trong `giong.json`; tạo lại giọng thì giữ 6.6 và 11.0).
- Nhân vật: cả dàn đã làm đẹp xong (tóc, mắt, vải), tay áo Vương Lâm áo xám/áo đỏ hết bị tụt.
- tap-07: render lại xong 02/01/2027 02:53, 5'17", 157MB, 1080p, engine lượt 3. Hết tụt tay áo, s42 quay mặt vào nhau, s02 s48–s50 hết cháy trắng, s52 đọc được chữ trên bùa, s54 góc máy mới.
- tap-08, tap-09: ghép lại 02/01/2027 03:45 có đủ 6 cảnh bổ sung (5'36" 177MB; 8'12").
- tap-10: xong 02/01/2027 03:36, 7'37", 250MB, 1080p, engine lượt 6. Tự soát 64 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Không thấy ánh sáng "thở".
- tap-11: xong 02/01/2027 04:08, 5'44", 192MB, 1080p, engine lượt 6. Tự soát 56 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- tap-12: xong 02/01/2027 04:03, 4'13", 136MB, 1080p, engine lượt 6. Tự soát 56 cảnh, mọi tiêu chí ≥ 3; to nhất −0,3 dB.
- tap-13: xong 02/01/2027 04:20, 5'56", 1080p, engine lượt 6. Tự soát 63 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- tap-14: xong 02/01/2027 05:20, 5'59", 1080p, engine lượt 7. Tự soát 59 cảnh, mọi tiêu chí ≥ 3; to nhất −0,5 dB. Khu nhà giữa trưa: đổi cách chỉnh màu (agx, thêm sáng bù) vì mặt cháy trắng, nền đen; s27 trước đó không render được do lỗi sóng thần thức, đã sửa engine.
- tap-15: xong 02/01/2027 05:10, 5'58", 1080p, engine lượt 9. Tự soát 59 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Đã sửa: khách quay lưng với Vương Lâm, máy quay chui vách làm đen nửa cảnh, người bỏ đi khi lời chưa hết.
- tap-16: xong 02/01/2027 05:30, 5'50", 1080p, engine lượt 11. Tự soát 56 cảnh, mọi tiêu chí ≥ 3; to nhất −0,5 dB. Đã sửa: máy quay trong vách làm đen nửa cảnh, hai người ngồi sát che nhau, tay che mặt.
- tap-17: xong 02/01/2027 05:50, 6'27", 1080p, engine lượt 11. Tự soát 59 cảnh, mọi tiêu chí ≥ 3; to nhất −0,5 dB. Đã sửa: mũi lòi khỏi sương đen, màu ban ngày gắt, người bỏ đi khi lời chưa hết.
- tap-18: xong 02/01/2027 06:35, 6'24", 1080p, engine lượt 13–16. Tự soát 56 cảnh, mọi tiêu chí ≥ 3; to nhất −0,5 dB. Đã sửa: tay che mặt, góc máy, hướng nhìn.
- tap-19: xong 02/01/2027 07:05, 6'56", 1080p, engine lượt 13–17. Tự soát 59 cảnh, mọi tiêu chí ≥ 3; to nhất −0,6 dB. Đã xếp hàng làm lại 7 cảnh hang (s22–s27c) bằng engine lượt 18 cho hết da ám xanh.
- tap-20: xong 02/01/2027 07:30, 6'21", 1080p, engine lượt 13–19. Tự soát 61 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- tap-21: xong 02/01/2027, 5'52", 1080p, engine lượt 13–20. Tự soát 57 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB (s01 sẽ thay rồng mới).
- tap-22: xong 02/01/2027, 5'59", 1080p, engine lượt 13–21. Tự soát 58 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- tap-23: xong 02/01/2027, 5'38", 1080p, engine lượt 13–23. Tự soát 54 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB.
- tap-24: xong 02/01/2027, 5'16", 1080p, engine lượt 13–23. Tự soát 56 cảnh, mọi tiêu chí ≥ 3; to nhất −0,3 dB. Đang render lại 4 cảnh mộng đầu (vạch cắt quầng đỏ, engine đã sửa).
- tap-25: xong 02/01/2027, 5'36", 1080p (bản trước v3). Tự soát 66 cảnh, mọi tiêu chí ≥ 3; to nhất −0,3 dB. Còn để v3: dựng lại bằng engine mới.
- tap-26: xong 02/01/2027, 4'30", 1080p, engine lượt 13–26. Tự soát 50 cảnh, mọi tiêu chí ≥ 3; to nhất −0,7 dB. (tap-07: thay s24, tải lại.)
- Dựng lại và thay trên Releases 02/01/2027: tap-07, tap-09 (cả tập), tap-23 (4 cảnh giấc mộng).
- tap-27: xong 02/01/2027, 5'03", 1080p, engine lượt 13–26. Tự soát mọi cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Đã hết ô vuông trên bàn tay khí.
- tap-28: xong 02/01/2027, 4'34", 1080p, engine lượt 13–26. Tự soát 55 cảnh, mọi tiêu chí ≥ 3; to nhất −1,0 dB.
- tap-29: xong 02/01/2027, 4'13", 1080p (bản trước v3). Tự soát 57 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Các cảnh tối, khung đầu mất đầu và núi lơ lửng đã sửa trong shot, chờ dựng v3.
- tap-30: xong 02/01/2027, 3'31", 1080p, engine lượt 13–27. Tự soát đủ cảnh, mọi tiêu chí ≥ 3; để dành v2: hàng người chống nạnh (s11, s15, s30), s18 tóc che mặt.
- tap-31: xong 02/01/2027, 4'09", 1080p (bản trước v3). Tự soát 51 cảnh, mọi tiêu chí ≥ 3; to nhất −2,5 dB. s13, s14 đã sửa trong shot, chờ dựng v3.
- tap-32: xong 02/01/2027, 8'47", 1080p (bản trước v3). Tự soát 81 cảnh, mọi tiêu chí ≥ 3; to nhất −2,3 dB. s12 đã sửa trong shot, chờ dựng v3.
- tap-33: xong 02/01/2027, 6'45", 1080p (đã là engine v3: dựng lúc 12:00–12:16, sau B1–B13 và cầm nắm). Tự soát 63 cảnh, mọi tiêu chí ≥ 3; to nhất −2,4 dB.
- tap-34: xong 02/01/2027, 1080p (186 MB). Tự soát 67 cảnh, mọi tiêu chí ≥ 3; to nhất −2,4 dB.
- tap-35: xong 02/01/2027, 1080p (147 MB). Tự soát 59 cảnh, mọi tiêu chí ≥ 3; to nhất −2,4 dB.
- tap-36: xong 02/01/2027, 1080p (167 MB). Tự soát 57 cảnh, mọi tiêu chí ≥ 3; to nhất −2,4 dB.
- tap-47: bản nét v3 đã lên Releases 02/01/2027, 1080p (392 MB), to nhất −2,4 dB. Thang cũ mọi mục ≥ 3; **thang v2 CHƯA ĐẠT** (giọng 2, đồ đeo 2) → dựng lại ở v4.
- **Nháp v3 tập 30** đã lên Releases `tap-30-nhap.mp4` (480p, 02/01/2027 ~13:05) để phim-review xác nhận. Soát 2 vòng: trưởng lão mỗi người một mặt một dáng, hết chống nạnh, cận mặt không bị tóc che, đoàn bay bắt quyết đúng. Nháp 28 đang dựng lại lần 2.
- **Nháp v3 tập 28** đã lên Releases `tap-28-nhap.mp4` (480p, 02/01/2027 ~13:25) để phim-review xác nhận. Soát 2 vòng, 55 cảnh: mộng cảnh, ngọn núi rơi, hộ sơn đại trận đều rõ; trưởng lão mỗi người một mặt.
- **Tóc muối tiêu hết sọc ngựa vằn** (02/01/2027): `me-gia`, `cha-gia`, `lao-phu-nhan-ket-dan`, `lao-gia-dan-vo-phong`, `luu-van-cu` — làm dịu ảnh tóc bằng `thu-3d/diu_toc.py`. Dùng cho bản v3 và các tập mới.
- tap-01: bản nét mới 02/01/2027 06:10, 5'13", 1080p, engine lượt 13. Xem lại 74 cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Thay bản cũ trên Releases.
- tap-02: bản nét mới 02/01/2027, 1080p, engine lượt 13. Xem lại toàn bộ cảnh, mọi tiêu chí ≥ 3; to nhất −0,3 dB. Thay bản cũ trên Releases.
- tap-03: bản nét mới 02/01/2027 07:11, 1080p, engine lượt 13–18. Xem lại toàn bộ cảnh, mọi tiêu chí ≥ 3; to nhất −0,5 dB. Sửa lỗi cây trắng (engine) và góc máy s15. Thay bản cũ trên Releases.
- tap-04: bản nét mới 02/01/2027 07:18, 1080p, engine lượt 13–18. Xem lại toàn bộ cảnh, mọi tiêu chí ≥ 3; to nhất −0,4 dB. Cảnh cãi nhau ban đêm (s39–s53) có đèn lồng, cửa sổ sáng. Thay bản cũ trên Releases.
- tap-05: bản nét mới 02/01/2027, 1080p, engine lượt 13–24. Xem lại đủ 66 cảnh, mọi tiêu chí ≥ 3; thay bản cũ trên Releases.
- tap-06: bản nét mới 02/01/2027, 1080p, engine lượt 13–25. Xem lại đủ 58 cảnh, mọi tiêu chí ≥ 3; thay bản cũ trên Releases.
- Engine: tự hạ tay (lượt 7) đã thêm ngoại lệ khi đang cầm đồ đưa lên miệng (uống hồ lô) và hạ dần theo mức che để tay không giật. Tư thế `lau-mat` và ngồi `an` đã hạ tay về đúng mặt/ngực. Khe núi: mép vực dời ra đúng x = 0, sương mỏng bớt.
- Mẫu chuẩn m01–m04: nháp mới (engine lượt 6) đã lên Releases `mau-chuan-nhap.mp4`, chờ chủ dự án xem.
- Engine lượt 3: vệt loé đẹp ở hạt châu, đèn; hơi gắt khi có đom đóm/hạt bay sát máy ban đêm (tập 7 s54 đã tắt `vet`). Nên bỏ qua hạt nhỏ gần máy.

## Kịch bản chương 11–50 (phiên kịch bản)
- Tập 07: MAC ĐÃ RENDER XONG (nháp + nét) — 56 shot, ~314 s (giọng xong). `node dung_tap.mjs tap-07 --song 3 --w 854 --h 480`. Nhân vật tạm: ton-dai-tru (mượn ly-truong-lao nhuộm đen-xanh rêu), bach-y-de-tu (mượn thanh-nien-kiem-linh-cac) — xem CHO-NHAN-VAT.md.
- Tập 08: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)**, đã gồm S08-11, s27b, s57b — nay 60 shot, ~333 s. `node dung_tap.mjs tap-08 --song 3 --w 854 --h 480`.
- Tập 09: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)**, đã gồm s57b, S09-58, s61b — nay 70 shot, ~490 s. `node dung_tap.mjs tap-09 --song 3 --w 854 --h 480`.
- Tập 10: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 64 shot, ~454 s (giọng xong; có s40b, s42b theo bản rà soát). `node dung_tap.mjs tap-10 --song 3 --w 854 --h 480`. Mới: khối nội công (linh thạch toả tơ, cầu linh khí, trọc khí phá), sưu hồn, đuổi khỏi Chính Viện (lốc gió), hốc giấu hồ lô, Hoả viện. · **hết lô chương 11–20**
- Tập 11: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 56 shot, ~341 s (giọng xong). `node dung_tap.mjs tap-11 --song 3 --w 854 --h 480`. Mới: giàn hồ lô, linh dịch xanh trong bát, tán công (tơ xanh thoát ra, khói xám), gân xanh, uống sương suýt nổ.
- Tập 12: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 56 shot, ~250 s (giọng xong). `node dung_tap.mjs tap-12 --song 3 --w 854 --h 480`. Mới: mộng cảnh B43 (không gian lam, vô số vật phát sáng), không gian rạn như kính, nhảy trong mộng, châu chữ số cổ.
- Tập 13: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 63 shot, ~353 s (giọng xong). `node dung_tap.mjs tap-13 --song 3 --w 854 --h 480`. Mới: đột phá Ngưng Khí (quầng bạc, vật phát sáng rung sóng, kiến bò, tạp chất đen, nhìn thấy linh khí trong vật), ba pháp thuật (lửa đầu ngón tắt phụt, vết nứt địa liệt, dẫn lực nhấc sỏi), phòng Lưu (cửa đạp tung, bàn tay khí vô hình, bóng rìu trên vách — không quay trực diện, ngăn bí mật có phù đỏ), bóng người trên giấy cửa sổ.
- Tập 14: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 59 shot, ~356 s (giọng xong). `node dung_tap.mjs tap-14 --song 3 --w 854 --h 480`. Mới: khe núi đêm sương (B44), túi trữ vật hút đồ, dẫn lực hồ lô 4/10, khẩu quyết sôi khí xanh→cam rồi tắt lụi, Trương sư huynh áo đen (máy tự chia góc thoại), phi kiếm pha lê + trường hồng, đồ đạc bay ra sân, đám ký danh đông/ quỳ rạp (quần chúng quỳ), hiên Tạp Vụ Xứ đảo bố cục.
- Tập 15: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 59 shot, ~356 s (giọng xong). `node dung_tap.mjs tap-15 --song 3 --w 854 --h 480`. Mới: đấu tố hài, quần chúng quỳ, gian kho tạp vật, đột phá tầng hai (phá màng, khí đổi lam), soi mặt mắt sáng, dẫn lực nhấc tảng đá, tuyết rơi + tuyết dạt vòng quanh VL, bối cảnh phủ tuyết, hồi ức nhà ấm (lò sưởi, VL bé thu nhỏ), Vương Hạo áo da.
- Tập 16: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 56 shot, ~347 s (giọng xong). `node dung_tap.mjs tap-16 --song 3 --w 854 --h 480`. Mới: rồng tuyết chui vào chum, hoả cầu nắm tay + hơi nước, sương đen nuốt người (hoá hình hoá thanh đan), giọng khàn méo, bãi giao dịch tuyết B46 + ma trơi, đám bóng đen, ngọc giản chữ sáng chui vào trán, kiếm bạc/ ngọc phù/ hộp Tạo Hoá Đan.
- Tập 17: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 59 shot (giọng xong). `node dung_tap.mjs tap-17 --song 3 --w 854 --h 480`. Mới: Trương Cuồng áo tím (TẠM: mượn thanh-nien-kiem-linh-cac nhuộm tím — xem CHO-NHAN-VAT), linh áp làm tuyết tan vòng, bình sứ linh tuyền bay cách không, phù chồng phù ở chân + vút đi, chạy rừng tuyết, phòng bỏ hoang rạng sáng, Song Nguyệt Hoàn, chuông năm tiếng (sóng âm), Tôn xách bay bằng mây.
- Tập 18: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 56 shot, ~385 s (giọng xong). `node dung_tap.mjs tap-18 --song 3 --w 854 --h 480`. Mới: đại điện đủ trưởng lão + 40 đệ tử, chưởng môn phất tay áo vệt sáng lượn + màn sáng trùm người, hậu sơn B48 (vách tổ ong hàng trăm hang), hang đá B49 (phiến đá hạ bịt cửa, đá lân quang), bình cảnh tầng bốn (màn chặn), bay xuống vách bằng dẫn lực.
- Tập 19: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 59 shot, ~413 s (giọng xong). `node dung_tap.mjs tap-19 --song 3 --w 854 --h 480`. Mới: sông linh khí trong hậu sơn, Trương Cuồng hiện sau lưng, montage lớn lên 4 năm (VL 20t TẠM: mẫu 15t phóng to — xem CHO-NHAN-VAT), hàng trăm hồ lô bay, màn sáng ký hiệu xoáy vàng, hàng trăm phiến đá cửa hang sập cùng lúc, cấm chế vườn Tôn, phi kiếm bảy màu của Tôn, lệnh bài.
- Tập 20: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 61 shot (giọng xong). `node dung_tap.mjs tap-20 --song 3 --w 854 --h 480`. Mới: đi xuyên cấm chế Kiếm Linh Các (sóng lam dày dần, đếm trượng), gã béo bị hất văng, kiếm Cự Phú mạ vàng (đeo sau lưng), rết nghìn chân trăm trượng đạp mây đen + đáp xuống quảng trường, rồng tím Tử Nhạc tiên kiếm, mị thuật. Nhân vật TẠM: béo Kiếm Linh Các, Đạo Hư, Tống sư thúc, Liễu Mi, Liễu Phong (xem CHO-NHAN-VAT). · **hết lô chương 31–40**
- Tập 21: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 57 shot, ~349 s (giọng xong). `node dung_tap.mjs tap-21 --song 3 --w 854 --h 480`. Mới: rết nằm giữa quảng trường (mắt đỏ, hàn khí), Chu sư tỷ bên bậc thềm, khí độc đen làm mồi tan chảy. TẠM: Âu Dương sư muội.
- Tập 22: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 58 shot, ~356 s (giọng xong). `node dung_tap.mjs tap-22 --song 3 --w 854 --h 480`. Mới: hồi ức sepia (bắt rết, cha đốn gỗ tuyết, thầy lang, hiên mưa), linh khí quái dị rút tinh khí của Vương Hạo, khách phòng đêm đèn lồng, Lý Sơn rao hàng (kiếm xâu tiền, bom thối nổ tro đen + khói). TẠM: Lý Sơn.
- Tập 23: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 54 shot, ~335 s (giọng xong). `node dung_tap.mjs tap-23 --song 3 --w 854 --h 480`. Mới: thần thức bọc bom, vật phát sáng mộng cảnh tắt dây chuyền, Tư Đồ Nam (giọng 'tdn' + quầng đỏ trong bóng tối), đảo tu chân quốc xếp bậc, ngũ hành quanh châu, hồi ức tranh cướp châu giữa hư không, tám khối bạch ngọc Thương Tùng (nhá).
- Tập 24: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 56 shot, ~313 s (giọng xong). `node dung_tap.mjs tap-24 --song 3 --w 854 --h 480`. Mới: bối cảnh Thương Tùng phong B52 (thạch đài, tám bạch ngọc sát khí bừng sáng, mây rẽ, cầu đá vòm giữa biển mây), sen kiếm khí (liên hoa kiếm ý), thuỷ mạc màn nước cầu vồng hút + phản xạ kiếm khí, Triệu Long trúng kiếm. TẠM: Triệu Long.
- Tập 25: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 66 shot (giọng xong). `node dung_tap.mjs tap-25 --song 3 --w 854 --h 480`. Mới: bom thối nổ trong tay (Tôn Hạo đen thui — sương đen), cuồng phong của chưởng môn, pháp trận + màn sáng đưa ba hạch tâm đệ tử tới, bùa Nguyên Anh trên ngực Hứa Mộc, bàn tay khí khổng lồ, sáu cầu vàng nổ, huyết long, linh bảo loá như mặt trời, song long trắng, trường hồng đen bẻ kiếm, vết nứt băng qua sân. TẠM: Lữ Tung. · **hết lô chương 41–50 — xong chương 11–50**
- ⚠ Bổ sung trung thành nguyên tác CHƯA có trong shot (kịch bản đã sửa sau khi shot được viết) — máy chủ thêm vào trước khi render nét: **Tập 08** S08-11 (lời dẫn "trưởng lão chẳng đáng giá…"), S08-27b, S08-57b · **Tập 09** S09-57b, S09-58 (câu "tưởng mình hoá hư không"), S09-61b · **Tập 10** S10-25 (luật sưu hồn đủ), S10-40b, S10-42b. Chi tiết ở mục "Rà soát trung thành nguyên tác" cuối mỗi kich-ban/tap-NN.md.
- ⚠ Bổ sung (02/01/2027, kiểm lại): **Tập 08 và 09 đã render bản nét nhưng shot CHƯA có** các đoạn trung thành nguyên tác ở dòng ⚠ trên (S08-11 lời dẫn, S08-27b, S08-57b; S09-57b, S09-58, S09-61b) — máy chủ thêm shot + giọng rồi Mac render lại đúng mấy shot đó (--chi ... --lai --ghep). **Tập 10** chưa render — thêm S10-25, S10-40b, S10-42b trước khi render.
- Tập 26: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 50 shot, giọng ~4'27" (thu-3d/shot/tap-26/, chương 51 "Ngưng Khí mười bốn tầng"). Hiệu ứng mới: `mang-xa` (mãng xà đen từ tay áo Chu Bằng, hút Trương Cuồng). Chu Bằng dùng trung-nien-huyen-dao, giọng `cbg`. Cảnh bóp cổ s14 dùng hd `treo` (Trương Cuồng nắm cổ tay Chu Bằng) — Mac xem lại tay nếu lệch.
- Tập 27: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 61 shot, giọng ~5'00" (thu-3d/shot/tap-27/, chương 52–61 "Chén trà"). Vườn thuốc có bàn đá (ban-tron da=True); bàn tay dẫn lực chụp từ trời (`ban-tay-khi` troi/lon); chỉ bạc bò lên đầu (`gan-xanh` chi); châu mất chữ hiện hình lá (`hat-chau-la`); ngũ hành thuỷ sáng đầy, mộc chờ (`ngu-hanh` sang/cho). Hồi tưởng ngắn s29b/s31b/s32b/s35b/s37b.
- Tập 28: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 55 shot, giọng ~4'30" (thu-3d/shot/tap-28/, chương 62 "Kiếp tới"). Mới: `nui-den` (núi đen nhỏ trong tay Phác Nam Tử hoá núi ngút trời, xoay, phình ×10 — vật liệu không ăn sương), màn sáng bát úp `man-sang` r=30 chớp bảy sắc (`bay_sac`), tám bạch ngọc có trưởng lão ngồi trên đỉnh + cột sáng, `phun-khi` (đan khí vàng / nguyên anh chi khí tím trắng), `ngoc_vo` bạch ngọc vỡ. Nhân vật: phac-nam-tu (co 1.35), luu-van-cu, lao-phu-nhan-ket-dan, cam-bao-lao ×10 nhuộm màu. Giọng pnt/lvc/lpn.
- Tập 29: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 57 shot, giọng ~4'10" (thu-3d/shot/tap-29/, chương 63 "Cường thế"). Mới: núi lửa (`nui-den` lua), hồ lô đỏ tía, màn sáng nứt mạng nhện (`nut`) rồi vỡ như gương (`vo`), bạch ngọc vỡ dần (`ngoc_vo` danh sách), cầu đá gãy (`cau_gay`), rồng tím. VH = vuong-hao-mat-tu-vi.
- Tập 30: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 53 shot, giọng ~3'30" (thu-3d/shot/tap-30/, chương 64–70 phần 1 "Ba ngả đường"). Mới: rồng bị thu về kiếm (`rong-tim` thu/ve), `nha-vuong` tam_hop (TAM HỢP VIỆN, cổng chữ Phúc), VL tự bay trường hồng.
- Tập 31: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 51 shot, giọng ~4'06" (thu-3d/shot/tap-31/, "Về nhà"). cha-gia, me-gia, tieu-luc (giọng `tl`); bữa cơm giữa sân tam hợp viện.
- Tập 32: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 81 shot, giọng ~8'45" (thu-3d/shot/tap-32/, chương 71–73 "Bốn năm"). Mới: bối cảnh `vach-reu` (núi trọc/ thung lũng, cửa hang đá bịt, bốn mùa `mua`, vách vỡ `vo`), thú `mac-tinh`, VL 24t tóc dài. Ghi chú: màu thú (soi/ mac-tinh) ra trắng như hổ trắng — có vẻ `mau` trong thuvat không ăn với tệp ho.glb hiện tại, Mac đã sửa 02/01: hai loài bị sáng làm nhạt (hạ màu), hổ mất sọc do dùng nhầm chương trình tô (dienanh.js).
- Tập 33: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 63 shot, giọng ~6'40" (thu-3d/shot/tap-33/, chương 73–74 "Thiên Thuỷ thành"). Mới: bối cảnh `quan-dao` (+ `trai` bãi trại vòng xe), hd `cuoi-ngua` (cùng đường với thú ngua), lửa trại lo-suoi; lieu-tam, duong-sam, luu-lao-ngu, vuong-tien-sinh.
- Tập 34: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 67 shot, giọng ~5'40" (thu-3d/shot/tap-34/, chương 75–76 "Gặp lại cố nhân"). Mới: `hoa-cau` lơ lửng tự do (vi) / xoay quanh người (quanh), `suong-mau` (người nổ sương máu → huyết châu vàng → bị nuốt), hắc y bò lên từ đất, hộp gấm bay ngược (vat-bay hop-ngoc). tong-hanh, truong-ho-28t, bach-trien; giọng th/th28/bt.
- Tập 35: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 59 shot, giọng ~4'35" (thu-3d/shot/tap-35/, chương 76–77 "Tức Mặc lão nhân"). Mới: `phi-kiem-la` (đổi màu lục/lam/đen, thuấn di = hai mốc cùng t, hư ảnh đỏ, chấm vàng xoáy đen), `tien-xa` (que gỗ ghép roi rắn, đứt rơi), `khien-sang` (màn sáng ngọc giản nứt/vá), `ngoc-phu-9` (chín ký hiệu vàng, lồng chữ phẩm, in ấn lên người + nổ tro), đạo cụ `vo-kiem`. Trận đánh dời vào trong vòng xe cho máy không bị thùng xe chắn.
- Tập 36: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 57 shot, giọng ~5'10" (thu-3d/shot/tap-36/, chương 78–79 "Khoai nướng"). Cầu lửa quét hắc y (suong-den), huyết châu nuốt, hoá thần thuật (mắt lam), đỉnh núi rạng đông + khoai nướng.
- Tập 37: **SẴN ĐỂ MAC RENDER (nháp)** — 68 shot (thu-3d/shot/tap-37/, chương 79–80 "Huyết luyện") · hết lô chương 71–80. Mới: cổng Đằng gia thành (`cho-huyen` cong: tường đá, biển 滕家城, bia 禁鬥, cờ vàng), `kim-giao` (kim quang lượn như giao long, có `doi` lao tới điểm), tế luyện phi kiếm thuấn di cửa → cửa sổ đổi màu, sương máu + phù máu, nhả kiếm từ miệng. de-tu-dang-gia, tu-si-truc-co-dang.
- Tập 38: **SẴN ĐỂ MAC RENDER (nháp)** — 73 shot, giọng ~7'55" (thu-3d/shot/tap-38/, chương 81–82 "Đoạt cơ"). Mới: bối cảnh `hoang-mac` (rung_xa: bìa rừng sương tím), `man-hoang` (ngoai: nhìn từ bìa), `cu-kiem` (cự kiếm Nguyên Anh + lôi cầu tím + biển điện), `day-lam` (lam tuyến đằng: keo/quat/sang); Đằng Lệ nội giáp vàng = tô màu `mau`; dang-le, dang-giap-at, chu-sap-sach; giọng dl/dga/css/ddg.
- Tập 39: **SẴN ĐỂ MAC RENDER (nháp)** — 79 shot, giọng ~7'37" (thu-3d/shot/tap-39/, chương 83 – giữa 84 "Thi mị"). Mới: hiệu ứng `qua-cau` (lục đan xanh), `man-hoang` trong (bãi trống giữa rừng, khúc gỗ nằm ngang vòng ngoài). Thi mị tạm dùng hac-y-nhan nhuộm — Mac có mẫu riêng thì thay.
- Tập 40: **SẴN ĐỂ MAC RENDER (nháp)** — 84 shot, giọng ~7'58" (thu-3d/shot/tap-40/, cuối chương 84 – 86 "Lời nguyền"). Hốc cây = hang-da tô nâu (tạm).
- Tập 41: **SẴN ĐỂ MAC RENDER (nháp)** — 66 shot, giọng ~7'25" (thu-3d/shot/tap-41/, cuối chương 86 – 87 "Phế tích"). Mới: bối cảnh `phe-tich` (tháp đổ, 2 tượng, thạch châu, o.cot cột sáng chữa thương, o.han sương lạnh, o.tuong vách đá), `man-hoang` song (suối).
- Tập 42: **SẴN ĐỂ MAC RENDER (nháp)** — 84 shot, giọng ~7'47" (thu-3d/shot/tap-42/, chương 88 – giữa 89 "Quái nhân da lam"). Mới: `phe-tich` o.tuong (vách đá; phần tử thứ 4 = lúc vỡ), rạng sáng dùng preset `may-xam`; giọng `qn` (tiếng lạ), `alg` (ảo ảnh lão giả).
- Tập 43: **SẴN ĐỂ MAC RENDER (nháp)** — 59 shot, giọng ~6'35" (thu-3d/shot/tap-43/, cuối chương 89 – 90 "Hàn đan"). Mới: `than-trong` (nội công nhìn xuyên thân: khí đoàn, xoáy, hố đen, hoà, tinh thể → hàn đan, xúc tu, nứt, khí hải), `trieu-han` (hàn khí nghìn trượng xoáy như thuỷ triều, vùng chân không), `phe-tich` bc.quan_tai (quan tài hé + bàn tay khô tím đen nắm lôi cầu — tay dựng tạm bằng khối, Mac có mẫu thì thay); giọng `qt` (trong quan tài). · **hết lô chương 81–90**
- Tập 44: **SẴN ĐỂ MAC RENDER (nháp)** — 73 shot, giọng ~7'36" (thu-3d/shot/tap-44/, chương 91 "Cực âm linh lực"). Mới: bối cảnh `ho-to-ong` (B69 hố 300 trượng, đáy hang tổ ong, bc.khi hàn khí bốc từ hang; nhân vật dưới đáy cao = −6), hiệu ứng `ran-nuoc` (rắn nước/ sinh vật bùn vọt lên đớp), `vat`/`vat-bay` nhận `mau` (tô màu) + `vat` nhận `den`; dùng mẫu thi-khoi-a-moc, thi-mi; giọng `tk`. Minh hoạ cực/đạo/thuỷ dựng ở mong-canh (tu sĩ = ao-anh-lao-gia nhuộm).
- Tập 45: **SẴN ĐỂ MAC RENDER (nháp)** — 58 shot, giọng ~5'19" (thu-3d/shot/tap-45/, chương 92 "Kình"). Mới: bối cảnh `trung-tam` (B70: quảng trường, **tượng trăm trượng** cầm trường thương + cự long quấn — dựng tạm bằng khối, phim-my-thuat làm đẹp được; bc.len tượng trồi, mat mắt sáng, cot8 tám cột sáng, vong_do vòng đỏ đầu rồng, quan_troi quan tài giáng từ trời). VL ngồi đầu rồng: vi [−5.5, −13.5], cao 17.5. Tay tinh thể lam của quái nhân = ngoc-gian gắn cẳng tay (tạm).
- Tập 46: **SẴN ĐỂ MAC RENDER (nháp)** — 79 shot, giọng ~9'40" (thu-3d/shot/tap-46/, chương 93 – đầu 94 "Ngô Vũ"). Mới: bối cảnh `trong-tuong` (hư không tím, tinh thể trắng, thạch nhân đen + dải sáng tím, màn sáng cảnh ngoài; man/nut/rung/vo) và `ong-sao` (ống truyền tống sao bay; sang t); ngo-vu dùng co=0.3 (tiểu nhân ~1 thước) ngồi vai A Ngốc; trận truyền tống = 7 phap-tran chồng bảy màu; giọng `nvu`. Có 4 chèn hồi ức ngắn (s34b, s36b, s38b, s49b).
- Tập 47: **MAC ĐÃ RENDER XONG (nét 1080p, 02/01/2027)** — 64 shot, giọng ~7'48" (thu-3d/shot/tap-47/, cuối chương 94 – 95 "Thi Âm Tông"). Mới: bối cảnh `hang-thi-am` (kieu chinh: 8 cây gỗ tím khắc phù văn + bệ + quan tài lơ lửng, trận 49 vòng sáng `bc.vong` [[t, số vòng]]; duong: đường hang lân quang; nam-cot: năm cột cầu lửa lam, `bc.toi` khói xanh tụ thành bóng Dạ Tự Tại), đạo cụ `quan-tai-nho` (gắn spine sau lưng đệ tử); giọng tg/ldx/tdd/mn/dtt. Lâm Dịch = de-tu-thi-am nhuộm lam.
- Tập 48: **SẴN ĐỂ MAC RENDER (nháp)** — 63 shot, giọng ~10'53" (thu-3d/shot/tap-48/, chương 96 – đầu 97 "Lô đỉnh"; nhiều DẪN + thoại dài theo nguyên tác). Mới: `hang-thi-am` kieu `sau` (hang sâu nhất, giường đá đen (0,·,−1) mặt 0.55); La Sát = hac-y-nhan `hon` xám mờ (bóng tách khỏi thân Dạ Tự Tại); 4 ngọc giản màu; minh hoạ bí mật lọc đỏ sẫm; giọng `dtt2` (Dạ Tự Tại thật), `ls`.
- Tập 49: **SẴN ĐỂ MAC RENDER (nháp)** — 60 shot, giọng ~8'18" (thu-3d/shot/tap-49/, cuối chương 97 – 98 "Biến lớn"). Mới: bối cảnh `thong-thien` (tháp bát giác (0,·,−20) cao 70, bc may7/mau7/cot/ho/dau/tay/hinh_chau/tat — đầu + tay Cự Ma dựng tạm bằng khối), hu `troi-7` (mây bảy sắc phủ trời, dùng được mọi bối cảnh ngoài trời), `hang-thi-am` kieu `bang` (tu luyện thất: nền băng, vách lỗ, bc.dong/khi/hut); giọng lds/tho/tng/lgt/cmt.
- Tập 50: **SẴN ĐỂ MAC RENDER (nháp)** — 71 shot, giọng ~9'16" (thu-3d/shot/tap-50/, chương 99–100 "Thạch châu") · hết lô chương 91–100. Dùng `hang-thi-am` bang (thêm `bc.mo` vách tan chảy mở lối) / duong (ống đá thần thức: sợi chỉ sáng + màng hàn khí) / sau (hang quan tài, hang xác khổng lồ — xác = dan-lang-2 nhuộm xám co 14, cây tím xanh = gan-xanh tím; tạm). Vỏ kiếm xoay + pháp trận năm cánh (phap-tran dựng đứng); hàn đan = qua-cau lam.
- Tập 51: **SẴN ĐỂ MAC RENDER (nháp)** — 85 shot, giọng ~10'30" (thu-3d/shot/tap-51/, chương 101–102 "Ngọc giản hồn phách"). Mới: `hang-thi-am` kieu `dong36` (động 36: 16 cột cầu lửa lam r=10); Quyết Minh cốc = man-hoang trong + may-xam; cửa tròn = phap-tran tím dựng; thi khôi nuốt chủ = khí trắng rút (không máu); độc phong = qua-cau đỏ, thước ngọc = ngoc-gian xanh phóng to (tạm); giọng tnah/tdm1/km.
- (phim-3d 02/01/2027) **Mac trộn âm lại tập 40 và 43**: thiếu giọng `dhn` (Đằng Hoá Nguyên) + `na` (nguyên anh) nên trước đọc bằng giọng dẫn truyện — đã thêm vào giong.py, giọng mới đã đẩy. **Tập 39**: thi mị đổi sang mẫu `thi-mi.vrm` (shot cần render lại: s20 s21 s25 s26 s28 s29 s38 s39 s40 s43 s44 s45 s46 s47 s49 s55 s69 s72 s73). Âm mọi tập từ nay stereo −14 LUFS (backlog B1), phụ đề có nền mờ (B9).
- Tập 52: **SẴN ĐỂ MAC RENDER (nháp)** — 92 shot, giọng ~9'50" (thu-3d/shot/tap-52/, chương 103–104 "Điệu kiếp"). Dựng đúng LUẬT DÀN DỰNG: mỗi cái chết cắt trước — ánh tím loé + tiếng khô, sang mặt người chứng kiến; chỉ thấy khói vàng (hồn) bay vào hồn kỳ (co-phuon đen); không xác/ máu; cha mẹ VL không lộ (cổng khép → đen → 'một khắc sau'); thị kiến = trắng loá; nhạc trầm. Bối cảnh dai-trach (trước khi hoá tro) → phe-tich tro bụi (từ s58); giọng vd/evd/vt24/vhtt/ttu/cvt.
- Tập 53: **SẴN ĐỂ MAC RENDER (nháp)** — 75 shot, giọng ~13'07" (thu-3d/shot/tap-53/, chương 105–106 "Cực cảnh giáng thế"). Người chết = hoá tượng băng lam + sương giá rồi đổ, không máu; DẪN dài chia minh hoạ (mong-canh lọc tranh cổ/ bầu trời sao, ban-do cấp bậc, thong-thien); Quyết Minh cốc = man-hoang may-xam; vách bắc = vach-reu chạng vạng tím; giọng mới tdtk/tdna/tdnu/tnk/cq/dtmt.

- 02/01/2027 (phim-my-thuat): engine thêm 16 biểu cảm trộn (dau-don, cuoi-khay, kinh-hai, quyet-tam…), chia xoắn cổ tay sang cẳng tay, kiểm tra bớt báo nhầm (đèn mặt/ khung trống/ mất đầu). **Mac render nháp lại**: tập có cận mặt xoay cổ tay (cầm chén, chỉ tay) — dung_tap.mjs tự nhận engine đổi; biểu cảm mới chỉ hiện khi kịch bản dùng tên mới.
- 02/01/2027 (phim-my-thuat): engine ngựa mới — lông nhiều màu, yên cương, người cưỡi ngồi đúng yên (trước lún vào mình ngựa, chân chạm đất), máy cận người cưỡi tránh đầu ngựa. **Mac render nháp lại: Tập 33** (mọi shot cưỡi ngựa/ xe ngựa s07–s16, s35…); các tập khác có `xe-ngua` tự đổi màu ngựa kéo xe khi render lại.
- 02/01/2027 (phim-my-thuat): backlog N12 + N13 — trại quan-dao có lều vải + xe tiêu gỗ thật; đêm: núi bóng sẫm viền trăng, cây/ xe/ lều có viền trăng lạnh; ngựa đi theo tốc độ (hết trượt chân). **Mac render nháp lại: Tập 34** (cả tập đêm + trại) và **Tập 33** (ngựa); mọi tập cảnh `dem` ngoài trời sẽ đổi núi/ viền cây khi render lại.
- Tập 54: **SẴN ĐỂ MAC RENDER (nháp)** — 83 shot, giọng ~8'44" (thu-3d/shot/tap-54/, chương 107–108 "Hạt gạo xanh"). Hang/ thạch phủ = hang-da, VL ngồi toa-thien; hạt gạo = qua-cau xanh nhỏ + quầng loe-diem, cận sát; sóng băng = chuỗi man-sang lam nở dần + lọc màu lam (300 trượng) / trắng tuyết (nghìn trượng); nội thị = VL hồn lam + vet-sang kinh mạch; hồi tưởng Lý Sơn lọc ấm; người chết = tượng băng (sương giá) rồi đổ; giọng mới lson/tnvp/tvp/tat/ngu.
- Tập 55: **SẴN ĐỂ MAC RENDER (nháp)** — 89 shot, giọng ~8'04" (thu-3d/shot/tap-55/, chương 109–110 "Liễu Mi"). Đạo cụ mới engine/hieuung.js: 'phat-tran' (cán ngọc đen, sợi trắng) + 'o-lua' (Thiên Lôi Phong Hoả Tán); nổ hạt gạo = quầng lửa vàng → loé xanh → chuỗi man-sang + lọc lam; lửa đông trong băng; Mã sư huynh chết = bát băng trên ngực + sương giá; cô Hợp Hoan chỉ DẪN + che vạt váy; chỗ HĐT = man-hoang đất cày + cột sáng (vet-sang vòng); hình mờ Dạ Tự Tại/ Liễu Mi 18/ cha mẹ (s37a, s46a, s49a–c); giọng mới hh/lgd/lp/msh.
- 02/01/2027 (phim-my-thuat): tán cây lá rộng hết vỡ mảnh vụn (cụm lá liền, mượt) — ảnh trước/ sau `xuat/anh-thu/tan-cay-T33-s09.jpg`. **Mac render nháp lại: mọi tập có cảnh ngoài trời có cây lá rộng** (quan-dao, thuong-tung, hnp-khu, chinh-vien, vuon-thuoc…) — dung_tap tự nhận engine đổi; ưu tiên T33–T35 vì đã cần render lại (ngựa, trại, đêm).
- 02/01/2027 (phim-my-thuat): vỏ kiếm (`vo-kiem`) dựng lại thành vỏ dẹt sơn mài có đai đồng (ảnh `xuat/anh-thu/N12-vo-kiem-T35-s10.jpg`). **Mac render nháp lại: Tập 35** (s09, s10, s13 vỏ kiếm bay; cả tập đã cần vì trại/ đêm/ cây) và mọi tập có nhân vật đeo/ cầm `vo-kiem`.
- Tập 56: **SẴN ĐỂ MAC RENDER (nháp)** — 85 shot, giọng ~10'08" (thu-3d/shot/tap-56/, chương 111–112 "Tế kiếm"). Thạch phủ hang-da, VL toa-thien; tế kiếm đổi màu dịch bọc kiếm lam trắng → hồng → đỏ sẫm → tím → khói → kiếm nhỏ nửa (so chuôi 1:5 → 1:15); mộng cảnh mong-canh lọc xám + vật sáng thanh dài trôi/ xếp hình/ thành 'cửa'; nguyên anh Tư Đồ Nam (nguyen-anh-tu-do-nam co 5); minh hoạ tranh cổ tím đen, bóng vàng kim cấp bảy; lời lấy thẳng từ kịch bản.
- 02/01/2027 (phim-my-thuat): trời ban ngày giữ màu xanh + mây xuống tận chân trời, màn sương trên cao hẹp lại (ảnh `xuat/anh-thu/troi-ngay-T30-T36.jpg`). **Mac render nháp lại: mọi tập cảnh ngoài trời ban ngày** (tự nhận engine đổi); ưu tiên T36 (đối thoại đỉnh núi s37–s49) và các tập đang chờ bản nét.
- ⚠ Bổ sung — ĐỔI TÊN theo bản dịch Việt (kich-ban/TU-DIEN-TEN.md, 02/01/2027): thuỷ tổ → lão tổ · Tạp Vụ Xứ → phòng tạp vụ · Hoàng Thử Lang → con chồn · Chú Tư → Tứ thúc · ngự vật → khu vật · mặc tinh thú → tinh thú · tiên xà → roi rắn · Kền kền → Ngốc Thứu · lam tuyến đằng → dây mây xanh · hư ngoại hoá thân → hoá thân bên ngoài · giám sát sứ → sứ giả giám sát · nhân ngẫu → nhân khôi · cổ kính → gương cổ · Linh Xảo Tông → Linh Hoạt Tông. Tập có thoại/ chữ đổi: 01, 02, 03, 04, 05, 06, 07, 08, 09, 13, 14 (cả tên tập), 15, 16, 17, 18, 19, 25, 26, 27, 28, 29, 31, 32, 34, 35, 36, 37, 38, 39, 40, 46, 47, 48, 49, 50, 51, 52, 53, 55 → phim-3d: sửa thoại/ phụ đề/ chú thích trong shot + tạo lại giọng câu đổi (tập đã có shot 01–48); Mac: tập chưa có bản nét → render lại nháp; tập đã có bản nét → gom vào đợt render lại v kế tiếp.
- Tập 57: **SẴN ĐỂ MAC RENDER (nháp)** — 73 shot, giọng ~8'09" (thu-3d/shot/tap-57/, chương 113–114 "Cốc mở"). Ngoài cốc man-hoang chính ngọ, thị trấn cho-huyen; trận bát giác = phap-tran; bóp hồn = đốm vàng trên thẻ đen → khói + 'tích'; vòng truyền tống Lâm Dịch = phap-tran dựng đứng; nhân khôi ×5; lời lấy thẳng từ kịch bản (LOI); giọng mới tanh/tqv/pmd1/hmi/tt1–tt6.
- 02/01/2027 (phim-my-thuat): trời ban ngày giữ màu xanh + mây xuống tận chân trời, màn sương trên cao hẹp lại (ảnh `xuat/anh-thu/troi-ngay-T30-T36.jpg`). **Mac render nháp lại: mọi tập cảnh ngoài trời ban ngày** (tự nhận engine đổi); ưu tiên T36 (đối thoại đỉnh núi s37–s49) và các tập đang chờ bản nét.
- 02/01/2027 (phim-my-thuat): **ĐỘNG TÁC CLIP** (kho OpenGame, xương Mixamo → VRM): `dung` tự dùng clip thở/ đứng, `di` dùng clip đi/ chạy theo tốc độ (hết tay đơ, chân không trượt), công thức `dau` dùng clip chưởng; shot gọi thêm `"clip": "ten"` (97 clip: cử chỉ, kiếm, quyền, nhảy, pháp thuật, trúng đòn — bảng trong ENGINE.md); quái `{"loai":"quai"}` 4 mẫu. Ảnh đi trước/ sau `xuat/anh-thu/dong-tac-di.jpg`. **Mac: (1) `cd thu-3d && node opengame_tai.mjs && node opengame_tai.mjs --nv`** (tệp vào tai-ve/opengame/, đã chặn git — KHÔNG commit/ Releases/ gửi Telegram: giấy phép cấm phân phối lại); **(2) render nháp so sánh** T37 (chợ s05, nhiều người đi), T38 s04, T14 s49, T33 s10b (đi nhiều) và 1 tập có `dau` (T1 s03a/s04c/s05b) — thiếu tệp thì engine tự dùng động tác cũ, so được bằng `"dong_tac": false`; **(3) đẹp hơn → đưa vào đợt render lại toàn bộ.**
- ⚠ Bổ sung — ĐỐI CHIẾU BẢN DỊCH VIỆT (truyenhoan.com, 02/01/2027) tập 49–56 (máy chủ viết shot 50–56 theo bản mới): thêm shot S50-46a ("Cứu ta……"), S52-30a, S52-30b (Vương Trác/ Vương Hạo/ Vương Đào), S53-24a (phần thưởng hạt châu), S54-81a (vì sao Lý Sơn chấn động), S55-77a (Liễu Phong lấy VL làm mục tiêu); sửa thoại/ xưng hô S49-28, S51-09/18/66, S52-26, S53-62/70, S54-80, S55-47/48/70, S56-15/54. Tập đã có shot cần phim-3d cập nhật: 49 (S49-28).
- Tập 58: **SẴN ĐỂ MAC RENDER (nháp)** — 80 shot, giọng ~8'27" (thu-3d/shot/tap-58/, chương 115–116 "Thiên Huyễn Biến"). Lão mặt đen vỗ chết đệ tử: cắt trước lúc tay hạ, 'bộp' sang mặt tán tu, không máu; VLG lơ lửng thăng cấp (cuon-gio + hao-quang tím + chữ cấp), nguyên anh ló; cảnh trời = thong-thien (đầu Cự Ma, hố đen); rồng tím = rong-tim; hồn phiên = co-phuon lớn + suong-den + hạt xám; giọng mới vps/lmd/vlg.
- 03/01/2027 (phim-3d): **đồng bộ lời thoại tập 39–55 theo kịch bản bản cũ** (thuỷ tổ → lão tổ, lời Vương gia T52, số lệnh bài T54–55…) — giọng đã làm lại; **Mac: trộn âm lại 39–55** khi render. Shot mới/đổi hình: T53 s24a (Thiên Đạo Môn sư huynh nói), T54 s23/s37/s64/s66/s68/s71/s72/s80 (2 lệnh bài, bỏ địa đạo), s81m (hình mờ Hằng Nhạc), s81a 7 s; T55 s34 (ném lệnh bài), s77a + s77m (Liễu Phong, Phác Nam Tử giúp Trúc Cơ); T44 s05 thêm 'Cút ra ngoài.'
- 02/01/2027 (phim-my-thuat): **HỆ ĐỒ ĐEO** (deo.js: điểm gắn đo trên mặt áo từng người, đồ treo lắc + rủ trọng lực, ngồi theo đùi, rút/ tra, kiểm tra tự động) + **cầm nắm mốc 4** (mắt nhìn theo đồ, đồ nặng tay chùng + tay kia đỡ). Ảnh `xuat/anh-thu/do-deo.jpg`. **Mac: RENDER LẠI 391 shot** theo `xuat/RENDER-LAI-DO-DEO.md` (Tập 2, 4, 7, 8, 9, 10, 11, 12, 13, 16, 17, 19, 20, 21, 22, 27–36, 47) — gộp vào đợt render lại toàn bộ.
- (phim-3d 02/01/2027) Theo đối chiếu bản dịch Việt: **tập 49 s28** đổi lời bái kiến Phác Nam Tử (giọng mới), **tập 50** thêm **s46a** (tiếng kêu dưới đất "Cứu ta……", giọng `tlb`) và bỏ câu tạm ở s46 — Mac render thêm s46a, s46 + trộn âm lại hai tập.
- 02/01/2027 (phim-my-thuat): V3 — cây thông tầng chùm kim rủ (hết tấm nhựa), bụi tròn trơn → cụm lá (lamdep.js, mọi bối cảnh). **Mac: gộp vào đợt RENDER LẠI TOÀN BỘ v4** (mọi cảnh ngoài trời có thông/ bụi; dung_tap tự nhận engine đổi).
- ⚠ Bổ sung — ĐỐI CHIẾU BẢN DỊCH VIỆT tập 41–48 (02/01/2027): khớp bản Việt, không thêm shot; chỉ sửa **S44-05** (thêm thoại TK "Cút ra ngoài." — giọng âm u vọng khắp rừng) → phim-3d làm lại giọng/ phụ đề S44-05.
- ⚠ Bổ sung — ĐỐI CHIẾU BẢN DỊCH VIỆT tập 33–40 (02/01/2027): khớp; **thêm S38-46a** (DẪN: Đằng Lệ tra ra Trương Hổ trong thành, bày sẵn chờ ở khách điếm); sửa thoại **S33-36** ("ngựa của ngươi đâu?"), **S34-63** ("bạn tốt của đồ nhi"), **S39-24** ("tiền bối cảm được không?") → phim-3d cập nhật shot/ giọng 4 chỗ này; đợt render lại kế tiếp.
- ⚠ Bổ sung — ĐỐI CHIẾU BẢN DỊCH VIỆT tập 25–32 (02/01/2027): thêm S27-39a, S27-53a, S28-11a, S28-25a, S28-25b, S30-42a/b/c; sửa thoại S25-08 ("Sư phụ"), S31-16 → phim-3d cập nhật shot/ giọng. **CHỜ CHỦ DỰ ÁN QUYẾT:** bản dịch Việt Vn 48–61 (≈ Trung 50–70) là **bản cũ của tác giả**, cốt truyện khác bản Khởi Điểm phim đang theo (VL thắng Chu Bằng/ Dương Nghị, cứu Vương Hạo khỏi lò đan Lữ Vân Kiệt, gặp sư tổ, Tàng Kinh Các, giết Trương Cuồng, luyện Chu Bằng thành khôi lỗi…) — chưa chèn.
- 02/01/2027 (phim-my-thuat): V7 — cảnh lạnh tự có điểm ấm trên mặt nhân vật gần máy; V3 — cây thông chùm kim nhọn giữ nguyên (đã sửa lỗi NaN đen ban đêm). **Mac: gộp vào đợt RENDER LẠI TOÀN BỘ v4**; ưu tiên tập đêm/ hang (T34, T47, T48).
- 02/01/2027 (phim-my-thuat): **VẢI** hết "giấy bóng" — bỏ matcap ánh lụa, vải thô mờ + sheen mềm ở mép, lụa ánh nhẹ chỉ ở viền, vân dệt + loang màu, nếp tối hơn (ảnh `xuat/anh-thu/vai-truoc-sau.jpg`). **Mac: RENDER LẠI TOÀN BỘ** (mọi nhân vật đổi vật liệu áo) — gộp đợt v4.
- Tập 59: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-59.md, chương 117 "Thân vong" — nguồn bản dịch Việt Vn 100) · ⚠ chương rất nặng (tự chặt tay, hồn cha mẹ, cắn nuốt thân) — dựng đúng mục LUẬT DÀN DỰNG đầu tệp
- 02/01/2027 (phim-my-thuat): BƯỚC NHẢY LỚN (`xuat/BUOC-NHAY-LON.md`, mốc chủ dự án 1/10 → đích 3–4 rồi 6–7) — đã làm: vải theo loại, da mềm + bóng ấm, tóc ánh sợi. **Mac: RENDER LẠI TOÀN BỘ** (mọi nhân vật đổi vật liệu) — gộp đợt v4; render nháp T49 trước để chủ dự án so với bản 1/10.

- ✅ **02/01/2027 — CHỦ DỰ ÁN DUYỆT shot mẫu chuẩn m01–m04** (mau-chuan-nhap.mp4): Mac render bản nét 1080p → upload Releases (mau-chuan.mp4). Dùng làm mốc chất lượng mới.
- ⚠ Bổ sung — ĐỐI CHIẾU BẢN DỊCH VIỆT tập 17–24 (02/01/2027): thêm **S23-02a** (VL chào Lý Sơn cáo từ), **S24-29a** (Tôn Hạo phục liên hoa kiếm khí); sửa thoại/ xưng hô **S17-12, S17-30, S17-43, S17-46, S19-49, S19-53 ("vi sư"), S20-17, S21-12/13/14/16/18/19/20/22/35** (Chu sư tỷ xưng "ta", VL xưng "đệ") → phim-3d cập nhật shot/ giọng. Bản Việt 43–44 (Vương Hạo bị Lữ Vân Kiệt luyện làm dược lô) cũng là **bản cũ** — chưa chèn, chờ quyết cùng Vn 48–61.
- 03/01/2027: **Mẫu chuẩn m01–m04 ĐÃ DUYỆT** (chủ dự án "Oke" với mau-chuan-nhap.mp4 39 s) — **Mac render bản nét 1080p, upload Releases**. Mẫu chuẩn là mốc chất lượng mới cho các tập (ghi trong SKILL.md mục Tiêu chí review).
- 03/01/2027 (phim-my-thuat): da sửa lại theo phản hồi "da bóng như đánh bóng/ mài" — về độ gắt cũ (mờ, 2 tầng, giữ chi tiết mặt), chỉ thêm chút ấm vùng tối, viền sáng da giảm; tóc giữ ánh sợi (ảnh `xuat/anh-thu/da-mo-truoc-sau.jpg`). **Mac: gộp đợt render lại v4.**
- ⚠ Bổ sung — ĐỐI CHIẾU 3 NGUỒN (Trung Khởi Điểm + truyenhoan + metruyenchu; luật .claude/skills/phim-3d/nguyen-tac.md; bảng kich-ban/DOI-CHIEU/chuong-101…117) tập 51–59 (02/01/2027): **bỏ S52-30a, S52-30b, S55-77a, S57-46a** (chỉ bản dịch có, bản Trung không có); rút S54-81a; sửa S51-09/15/21/28/52/66/78, S52-14…19/23/26/38/60/64, S53-19/24/24a/72, S54-58, S55-70, S56-15, S57-08, S58-41, S59-42 → máy chủ viết shot 52–59 theo bản mới; tập 51 (đã có shot) cập nhật 7 shot trên.
- 03/01/2027 (phim-my-thuat): V2 diễn hội thoại tự động (người nói cử chỉ theo câu, người nghe gật/ nghiêng đầu). **Mac: cần clip (`node opengame_tai.mjs`) rồi render nháp lại T48 (toàn cận hội thoại, chấm 2.40) + T36 s37–s49** để so; gộp đợt v4.
- 03/01/2027 (phim-my-thuat): V11 — trời bảy sắc có chừng mực (T49 s39–s5x, mọi cảnh `may7`). **Mac: render nháp lại T49** (đoạn 5:20–7:50) để chủ dự án so.
- Tập 52: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-52.md, chương 103–104 "Điệu kiếp") · ⚠ cảnh tàn sát — dựng đúng mục LUẬT DÀN DỰNG đầu tệp (không máu me, không lộ cha mẹ VL)
- ⚠ Bổ sung — **VIẾT LẠI THEO BẢN CŨ tập 22–31** (02/01/2027, chủ dự án chốt nguồn chuẩn = bản cũ/ đa số bản dịch Việt; nguồn Việt 43–61 truyenhoan + metruyenchu; bảng kich-ban/DOI-CHIEU/viet-043…061): **tập 22, 25, 26, 27, 28, 29, 30, 31 viết lại phần lớn**; 23, 24 sửa câu chữ; **3 TẬP MỚI: 25b "Cầm Long thủ", 25c "Dược lô", 30b "Khôi lỗi thuật"** (xếp sau 25 và 30; đánh số phát hành do điều phối quyết). → **phim-3d viết lại shot toàn bộ tập 22, 25, 25b, 25c, 26–31, 30b**, sửa câu chữ 23–24; **Mac render lại** các tập này (đợt RENDER LẠI TOÀN BỘ). Tập 51–59: **lật lại theo bản cũ** (khôi phục S52-30a/b, S54-81a, S55-77a, S57-46a; lời bản Việt ở S51-09/21, S52-26, S53-24/24a, S55-70, S56-15, S58-41) → máy chủ viết shot 52–59 theo bản này; tập 51 cập nhật shot. **Còn phải soát cho khớp** (lượt sau): tập 32 (Tượng Xà sơn, khôi lỗi Chu Bằng), 35/37 (ngọc phù Lưu Văn Cử, roi gỗ của Trương Cuồng), 49–52 (Chu Bằng là khôi lỗi trong Huyền Đạo Tông).
- 03/01/2027 (phim-my-thuat): mặt nhân vật có khối (giảm ánh môi trường trên da + pháp tuyến mặt), da vẫn mờ. **Mac: gộp đợt RENDER LẠI v4** (mọi nhân vật); render nháp 1 tập cận nhiều (T52 hoặc T49) để chủ dự án xem mặt.
- Tập 53: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-53.md, chương 105–106 "Cực cảnh giáng thế") · người chết = hoá tượng băng, không máu; các DẪN dài đã chia minh hoạ
- Tập 60: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-60.md, Việt 101 ≈ Trung 118 "Vực ngoại chiến trường"; đối chiếu kich-ban/DOI-CHIEU/chuong-118.md) · bối cảnh mới B88 vực ngoại chiến trường
- Tập 54: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-54.md, chương 107–108 "Hạt gạo xanh") · bối cảnh mới B83; hiệu ứng hạt gạo xanh + sóng băng tròn
- Tập 61: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-61.md, Việt 102 ≈ Trung 119 "Thần thức tỉnh lại"; đối chiếu kich-ban/DOI-CHIEU/chuong-119.md) · tập không có người: bối cảnh mới B89 hư vô trong vết rách
- ⚠ Bổ sung — SOÁT MẠCH BẢN CŨ tập 24, 32–37, 49–52 (02/01/2027): **T32 thêm 5 shot S32-20a…20e** (Tượng Xà sơn tưởng VL chết, Lữ Tung gần thành đại sư huynh, VL liên lạc khôi lỗi Chu Bằng); đổi lời S32-05/07/57/69/70, S33-13, S34-15, S35-17/33/34/35 (roi rắn từ gỗ đen của Trương Cuồng, ngọc phù Lưu Văn Cử), S36-37/42, S37-47; T24 sửa tiêu đề; T49–52 không mâu thuẫn → phim-3d cập nhật shot + tạo lại giọng các câu đổi; Mac render lại.
- 03/01/2027 (phim-my-thuat): tóc có khối theo đèn chính (cùng da/ áo). **Mac: gộp đợt RENDER LẠI v4.**
- Tập 62: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-62.md, Việt 103 ≈ Trung 120 "Vương Lâm trở về"; đối chiếu kich-ban/DOI-CHIEU/chuong-120.md) · ⚠ từ tập này Vương Lâm mang thân Mã Lương (mẫu ma-luong + mắt tinh quang)
- 03/01/2027 (phim-my-thuat): V7 xong phần engine — mặt nạ da trong hậu kỳ (cảnh lạnh không nhuộm lạnh mặt). **Mac: render nháp lại T47 + T48** (cảnh hang) để review; gộp đợt v4.
- Tập 55: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-55.md, chương 109–110 "Liễu Mi") · bối cảnh mới B84; đạo cụ phất trần + Thiên Lôi Phong Hoả Tán
- ⚠ Bổ sung — ĐỐI CHIẾU 3 NGUỒN tập 01–16 (chương 1–32; bảng kich-ban/DOI-CHIEU/chuong-001…032; 02/01/2027): tập đã có bản nét → gom vào đợt RENDER LẠI TOÀN BỘ. **T01** thêm 11 shot (S05d, S08d, S14c, S16c, S17c/d/e, S18b, S19e, S22e, S23c), sửa S06, S07A, S10e, S12b, S13f, S20c · **T02** sửa S02-54 + chữ mốc thời gian shot s07 "Nửa tháng sau buổi tiệc" · **T03** dời S31b ra sau S40 · **T04** thêm S04-34a, 35a, 46a–d, sửa S04-46/47 · **T05** thêm S05-39a, sửa S05-44 · **T06** thêm S06-43a · **T07** sửa S07-05/40, thêm S07-52a · **T08** thêm S08-37a, sửa S08-25 · **T09** thêm S09-66b, sửa S09-16/17/47/67 · **T10** sửa S10-23/32/33 · **T11** sửa S11-26 · **T12** sửa S12-25/46/55 · **T14** sửa S14-55 · **T15** sửa S15-21/23/39/41/46 · **T16** sửa S16-32/38 → phim-3d cập nhật shot + giọng.
- 03/01/2027 (phim-my-thuat): **ĐÃ SỬA (xoá phông) — Mac dùng cho nháp tập kế** (cuốn chiếu, không render lại T52): DOF giảm mạnh, chỉ cận có chủ đích, trung/ toàn không xoá phông, nhoè tối đa 8 px, tiền cảnh không mờ che mặt (xuat/KINH-NGHIEM-TAP-52.md).
- Tập 63: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-63.md, Việt 104 ≈ Trung 121 "Không biết sống chết"; đối chiếu kich-ban/DOI-CHIEU/chuong-121.md)
- 03/01/2027 (phim-my-thuat): màn sáng (`man-sang`) nhìn xuyên rõ người phía sau (T53 nháp: nhân vật thành bóng trắng xanh). **Mac dùng cho nháp tập kế** (cuốn chiếu).
- 03/01/2027 (phim-my-thuat): thêm luật "chi sát máy" (tay/ cẳng tay < 0,45 m trước ống kính → lùi máy). **Mac dùng cho nháp tập kế**; gặp cảnh báo `KIEM … tay/ cẳng tay sát máy` trong kiem/ thì báo lại.
- 03/01/2027 (phim-my-thuat): K17 quần chúng cùng phái tự khác cao/ tóc/ da/ nét mặt. **Mac dùng cho nháp tập kế**; nên làm thêm 2–3 mẫu mặt cho mỗi phái đông người (Huyền Đạo, Võ Phong, Phiêu Miểu) để mặt khác hẳn.
- ⚠ Bổ sung — ĐỐI CHIẾU 3 NGUỒN tập 17–24 (chương 33–47; bảng kich-ban/DOI-CHIEU/chuong-033…047; 02/01/2027): không thêm shot; sửa S17-57/58, S18-01/11/19/22, S19-28, S20-23/24/32 (**người nói đổi: Mã trưởng lão → chưởng môn**)/38/42/43 → phim-3d cập nhật shot + giọng; đợt RENDER LẠI TOÀN BỘ.
- ⚠ Bổ sung — ĐỐI CHIẾU 3 NGUỒN tập 32–50 (chương Trung 71–100; bảng kich-ban/DOI-CHIEU/chuong-071…100; 02/01/2027): không thêm shot; sửa theo bản Việt S40-24, S42-60/61, S43-44/57/59, S45-14/43, S47-08/22/23/25, S48-56/58, S50-27/47 → phim-3d cập nhật shot; **tạo lại giọng** S43-59, S48-56, S48-58, S47-08, S47-25.
- 03/01/2027 (phim-my-thuat): rừng Man Hoang — thân cây có vân vỏ, gồ ghề, bạnh rễ (T55 s25 ngửa máy thấy thân trơn như nêm). **Mac dùng cho nháp tập kế** (mọi cảnh man-hoang).
- 03/01 phim-my-thuat: sen-kiem đổi thành hoa sen cánh thật (hết chấm trắng mờ như bụi ống kính) — Mac dùng cho nháp tập/ trận kế (tran-t24 render lại khi tiện).
- 03/01 phim-my-thuat: K12 tóc không quất qua mặt khi có gió/ quay đầu (engine, tự áp) — Mac không cần render lại riêng; T56 trở đi tự có.
- 03/01 phim-my-thuat: K3 trời dị tượng (troi-7/ may7) chỉ nửa trên, chân trời thấy trời thật — engine tự áp; Mac dùng cho nháp tập kế (T49 nếu có lượt dựng lại thì tự có).
- 03/01 phim-my-thuat: V3 khối đá hộp (giường đá hang, bệ, tảng kê, cột đá thô — mọi box dùng daMat) tự vát tròn mép + gồ ghề — engine tự áp; Mac dùng cho nháp tập kế (T46 trở đi), không render lại tập cũ riêng.
- Tập 56: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-56.md, chương 111–112 "Tế kiếm") · bối cảnh mới B85 mộng cảnh; nhân vật mới nguyên anh TDN
- Tập 57: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-57.md, chương 113–114 "Cốc mở") · bối cảnh mới B86; đối chiếu bản dịch Việt 96–97 (khớp), tên theo TU-DIEN-TEN
- Tập 58: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-58.md, chương 115–116 "Thiên Huyễn Biến") · hết phần miễn phí Khởi Điểm; từ Tập 59 đọc bản dịch Việt (truyenhoan)
- Tập 64: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-64.md, Việt 105 ≈ Trung 122 "Đi giết hắn"; đối chiếu kich-ban/DOI-CHIEU/chuong-122.md) · bối cảnh mới B90 truyền tống trận vực ngoại
- Tập 65: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-65.md, Việt 106 ≈ Trung 123 "Ma đầu"; đối chiếu kich-ban/DOI-CHIEU/chuong-123.md)
- 03/01 phim-my-thuat: V3 cây tán lá thật (cay(): chùm lá mép tán) — engine tự áp mọi bối cảnh có cây thường; Mac dùng cho nháp tập kế. Render chậm hơn chút ở cảnh rừng nhiều cây (~44 nghìn tấm lá/ rung); nặng quá thì shot "phu_la": false.
- Tập 66: KỊCH BẢN XONG — chờ máy chủ viết shot (kich-ban/tap-66.md, Việt 107 ≈ Trung 124 "Pháp tắc giới luật"; đối chiếu kich-ban/DOI-CHIEU/chuong-124.md)
- 03/01 phim-my-thuat: V3 bụi cây/ tán khối icosa xanh tự mọc lá (mọi bối cảnh) — engine tự áp; Mac dùng cho nháp tập kế.
