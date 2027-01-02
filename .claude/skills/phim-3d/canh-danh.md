# HỆ THỐNG CẢNH ĐÁNH (phim-canh-danh, 02/01/2027)

Chủ dự án xem tới Tập 24: *"Đánh nhau tệ quá. Hiệu ứng, cử động. Nhịp độ đều chối tỉ. Chán."* → chẩn đoán `xuat/CHAN-DOAN-CANH-DANH.md`.
Luật này áp cho **mọi trận** (tập mới + đợt render lại). Viết trận = gọi công thức, không tự dựng shot đánh bằng tay.

## 1. Công thức: `thu-3d/shot/tran_dau.py`
```python
import sys, os; sys.path.insert(0, os.path.join(D, '..')); from tran_dau import tran_dau, kiem_nhip
S += tran_dau('s30',                                   # tiền tố mã shot → s30a … s30f (6 pha = 6 shot, nhiều cú cắt trong mỗi shot)
    a=dict(id='tl', ma=TL, vi=[-1.8, 0], mau='luc'),   # người A (vi = [x, z] lúc bắt đầu; mau = màu công pháp)
    b=dict(id='lp', ma=LP, vi=[1.8, 0], mau='lam'),
    chieu_thuc=dict(a=['chi', 'can'], b=['chuong', 'can'],          # chiêu thường: chi (kiếm chỉ/ kiếm khí) · chuong · can (cận chiến) · phi-kiem
                    dai=dict(ai='a', loai='sen-kiem', dap='phan')),  # đại chiêu: loai kiem-khi|chuong|sen-kiem|phi-kiem; dap trung|do|phan
    cuong_do=2,            # 1–3: số đòn dồn dập 4/6/8, lực hất, số kiếm khí đại chiêu
    thoi_luong=26,         # giây (≥ 19); chia 18/16/20/9/23/14 % cho 6 pha
    nen=dict(boicanh=..., gio=..., bc=..., dienanh=..., hu=[đám người…]),  # bối cảnh chung mọi pha
    cao=0.6,               # mặt sàn (đài đấu); người bị hất vẫn đáp trên sàn này
    thang='b',             # người thắng (đòn khựng do người thắng đánh)
    xem=dict(cm=..., ad=...), xem_phan_ung=['cm', 'ad'],  # người xem (nhân vật đủ hd) + ai được cắt phản ứng ở dư âm
    seed=24, ben=1)        # ben = phía trục 180° của máy (giữ cả trận)
loi, so = kiem_nhip(S)    # PHẢI rỗng trước khi giao Mac
```
Thoại/ dẫn chuyện trong trận: thêm `thoai` vào shot pha tương ứng sau khi sinh (vd `S[1]['thoai'] = [...]`), ưu tiên pha dạo đầu/ dư âm; giọng bình luận của người xem đặt **đè lên hình đánh** (J/L-cut), KHÔNG cắt sang cận mặt người nói giữa pha dồn dập.
Trung thành nguyên tác: chiêu thức, ai thắng, thứ tự biến cố lấy từ truyện; pha thăm dò/ dồn dập dùng chiêu đã có của nhân vật, không bịa chiêu đổi kết cục. Trận dài nhiều biến cố (ném phù, đổi pháp bảo…) = gọi `tran_dau` nhiều lần liền nhau, hoặc chèn shot biến cố giữa các pha.

### 6 pha (biến nhịp — quan trọng nhất)
| pha | thời lượng | cắt | nội dung | âm |
|---|---|---|---|---|
| 1 dạo đầu | ~18% | cú mở ≥ 2 s rồi 0,5–1,3 s | toàn cảnh đối mặt (đẩy máy chậm, tiền cảnh đá) → đặc tả mắt → OTS → cận; linh áp xung nhịp tim, bụi đè xuống nền, gió tóc áo | gần lặng, gió, tim đập, kiếm ngân; nhạc `tran-dao` |
| 2 thăm dò | ~16% | 1–1,6 s | 2–3 đòn nhẹ từ xa, né/ đỡ; mỗi đòn: góc người ra đòn → cắt đúng lúc trúng sang người nhận | whoosh nhẹ, va `kiem`/`nhe` |
| 3 dồn dập | ~20% | 0,3–0,8 s, không đều | lao vào (tàn ảnh + vệt sáng), 4–8 đòn cận chiến; **mỗi đòn một góc**, cắt ngay khoảnh khắc trúng, lia nhanh (quay-vong + vệt tốc độ); nhịp anime 2; mỗi đòn hãm 0,55 rồi tăng tốc 1,08 (ramp vi mô) + khựng 2 khung | trống `tran-don`, whoosh theo tốc độ |
| 4 khựng | ~9% | 3 cú | đặc tả người thắng → **khoảng lặng + hút khí** → đòn quyết định: khựng 4 khung, **speed ramp 1 → 0,2 (~0,9 s) → 1**, bật lùi trượt bụi, sóng méo | lặng hẳn (`am.lang`), rồi va `nang` |
| 5 đại chiêu | ~23% | 0,8–1,7 s rồi nhanh dần | tụ lực: pháp trận + hào quang xung 110 bpm + hạt linh khí + **đổi màu toàn khung** → cận tay kết ấn → cận người nhận → theo lưng ra chiêu → (phản xạ) → **toàn cảnh quy mô vụ nổ**: va-cham đá vỡ, bụi, vết nứt, sóng xung kích, rung mạnh-ngắn, ramp 0,35 | `tu-luc` dâng, lặng 0,25 s trước khi bung, `song-xung`, va `no` + đá vụn; nhạc `tran-dai` |
| 6 dư âm | ~14% | cú mở dài ≥ 1,5 s | toàn cảnh bụi lắng, người thua nằm, cận người thắng thở dốc, phản ứng người xem | `tho-doc`, đá vụn, nhạc `tran-du` |

**Luật cắt (kiểm tự động `kiem_nhip`)**: không 2 cú liền lệch độ dài < 0,1 s; không 2 cú liền cùng kiểu máy hoặc cùng cỡ cảnh (W toàn cảnh/ góc cao · F toàn thân/ hai người/ góc thấp/ quay vòng · M trung/ OTS/ theo lưng · C cận · E đặc tả); khối đánh phải có cú < 0,9 s và cú ≥ 2 s; không cú > 5 s; quay chậm ≤ 20% khối; va chạm phải có khựng; ≥ 3 va chạm thì tiếng phải ≥ 2 loại. `tran_dau` tự sửa (đổi kiểu máy, dời ranh cắt ±0,15–0,3 s, bỏ cú < 0,28 s).
Shot đánh viết tay cũ: chạy `kiem_nhip([shot…], giong)` để soát (review mặt 11).

## 2. Cử động
- Mỗi đòn = **chuẩn bị** (0,16–0,6 s: rút tay, xoay hông ngược, hạ trọng tâm `drop` 0,16) → **ra đòn** (bật nhanh, xoay hông về đối thủ) → **quán tính** (tay đi quá đích, thân nghiêng theo) → **hồi** về thế chờ (0,3–0,55 s). Người nhận: đỡ (tay lên trước 0,16 s, trượt lùi 0,25 m + bụi), né (clip né xoay, dạt ngang 0,75 m), trúng (giật thân ra sau, trượt lùi 0,6 m), bay (bi-day: bay lùi 1,5–4 m, đáp xuống sàn `san`, vệt bụi dọc đường, vết nứt, đá vụn).
- Clip OpenGame (Mac có `tai-ve/opengame/`): `"clip": {"id": "chem-ra", "khop": 0.45}` → engine dò **đỉnh đòn** của clip (xương tay/ chân quay nhanh nhất) và đặt nó đúng lúc va chạm; trước đó clip chạy chậm dần thành thế chuẩn bị (x^2,2), sau đỉnh chạy 0,85× = quán tính. Các mục hd nối tiếp của cùng đòn mang cùng clip + `tu0` (âm) để không giật. Không có clip → tư thế dự phòng `P` trong tran_dau.py (chuan_bi/ ra/ quan_tinh/ do/ trung/ ne/ ket_an/ tho).
- Tóc áo giật theo hướng đòn (`gio_toc` tự thêm cho người nhận), biểu cảm gồng/ đau (`bieucam` surprised/ angry/ sad) lúc trúng.
- Tiên hiệp: bắt quyết rõ tay (cận tay kết ấn ở đại chiêu), kiếm chỉ phóng kiếm khí (vệt tay + kiếm khí lõi trắng viền màu công pháp), phi kiếm bay cong Bezier tăng tốc dần (`duong_cong`), đạp không lao tới có tàn ảnh + vệt sáng, không đấm đá võ thường.

## 3. Hiệu ứng
- Va chạm: khung âm bản 2 khung (`hk.va`) + khựng 2–4 khung + tia lửa (`tia-lua`, màu công pháp) + khiên sáng khi đỡ mạnh + `va-cham` (vòng sóng, đá vụn) khi trúng; méo không gian `hk.song` ở đòn nặng.
- Kiếm khí: `kiem-khi` lõi trắng + viền màu, rộng theo lực, cong nhẹ ngẫu nhiên; đại chiêu 4–6 luồng so le.
- Linh lực xung nhịp tim: `hao-quang` có `"xung": 64–110` (bpm) — dạo đầu chậm, tụ lực nhanh.
- Đổi màu toàn khung khi đại chiêu: `"hk": {"doi_mau": [[tu, den, "#2bd67a", 0.28, "overlay"]]}`.
- Rung máy: tự theo lực va (`hk.va` mạnh), đòn nặng thêm `hk.rung` — mạnh nhưng tắt nhanh.
- **Không phủ trắng khung**: loé ≤ 0,45, va-cham co ≤ 1,6; màn nước/ khiên tắt ngay sau khi hết tác dụng; cận người đứng sau màn hiệu ứng thì đặt máy góc ngang (±65°).

## 4. Máy quay
- Cận chiến (hai người < 1,5 m): cận/ trung/ đặc tả đặt **góc ngang trục ±65–80°** (góc 30° mặc định chui vào người đối diện); OTS qua vai người nhận nhìn người ra đòn; quay-vong xa 3,2 + `den.goc` ±75° `em: 'vao'` = lia theo đòn (whip).
- Góc thấp khi ra chiêu/ người thắng thế; góc cao người thua; toàn cảnh (24 mm, xa ≥ 11 m) cho quy mô vụ nổ; cận tay kết ấn (`dac-ta` `bo: 'tayP'`); cận mắt ở dạo đầu.
- Cắt trên hành động: cú mới bắt đầu đúng khung va chạm (khung âm bản rơi vào cú mới).
- `may.tu_dong: 'giao-dau'` cũ vẫn chạy cho cảnh ngắn một đòn; trận thật dùng `tran_dau`.

## 5. Âm thanh (am_tap.py/ am_thanh.py)
- `hk.va[i] = [giây, mạnh, khung_khựng, kiểu]`, kiểu `nhe` (gọn) · `nang` (trầm dày) · `kiem` (kim loại ngân) · `no` (nổ + đá vụn) → am_tap tự trộn đúng tiếng.
- sfx mới: `whoosh` (d ngắn = đòn nhanh, cao sắc; d dài = nặng, trầm), `kiem-rung`, `tu-luc` (âm dâng), `hut` (hút khí ngược), `song-xung`, `da-vo`, `tho-doc`, `va-nhe/ va-nang/ va-kiem/ va-no`.
- `am.lang: [[tu, den]]` khoảng lặng: nhạc + nền xuống 8% (tiếng động giữ) — dùng trước đòn quyết định và trước khi đại chiêu bung.
- Nhạc trận theo pha: `tran-dao` (trầm + trống tim thưa) · `tran-don` (trống 150 bpm + đàn gảy) · `tran-dai` (dâng, trống dày dần) · `tran-du` (nền thấp + chuông xa); pha khựng `im`.

## 6. Thời gian (engine/trandau.js)
- `toc_do: [[giây thật, tốc], …]` nội suy tuyến tính (speed ramp); `hk.va[2]` khựng N khung (tốc 0,03); `cham` cũ vẫn nhân vào.
- Máy quay, hành động, hiệu ứng dùng **thời gian cảnh**; phụ đề, hk, âm dùng **giây thật**. tran_dau.py lên kế hoạch bằng giây thật rồi đổi bằng `bang_tg` (giống hệt JS) — viết tay thì nhớ điều này.

## 6b. Shot đánh cũ tự nâng (engine `nangTran` + `chenMayDanh`, lượt 2) — mọi tập, không cần viết lại
Shot có `hk.va` mà không do `tran_dau` sinh: mỗi va tự có khựng 2–4 khung theo lực + kiểu tiếng (`no` ≥ 1,1 · `nang` ≥ 0,5 · `kiem` nếu có kiếm khí/ tia lửa · `nhe`), lực tối thiểu 0,3; quay chậm phủ > 35% shot → speed ramp (thường → 0,25 đúng đòn mạnh nhất 0,45 s → tốc vừa, giữ tổng thời gian cảnh); shot một góc tĩnh → chèn góc thấp người ra đòn (0,55 s trước) → toàn thân người nhận đúng lúc trúng → cận phản ứng → trả góc cũ; người nhận tóc áo giật + bụi chân. Tắt: `"tran_tu_dong": false` / chỉ máy `"may_danh": false`.
**Lượt 3**: shot có hiệu ứng chiêu mà KHÔNG ghi `hk.va` → engine tự sinh va (≤ 4, cách ≥ 0,35 s) lúc chiêu tới đích: `va-cham` (tu), `kiem-khi`/`vet-chem`/`vong-chem`/`cu-kiem` (den), `song-khi`, `tan-cong`, `phi-kiem-la` lao tới nhanh > 4 m/s ở đoạn cuối, `khien-sang` có `va`/`nut`; thời gian hiệu ứng (cảnh) đổi ra giây thật theo `cham`; am_tap sinh tiếng y hệt (`va_shot`). Cú rộng (toàn cảnh/ góc cao/ toàn thân/ hai người/ góc thấp) vướng khối lớn (bia đá, tường) → engine xoay quanh chủ thể ±15…90° tìm góc thông (in `KIEM … vướng khối → xoay`), tắt `"ne_khoi": false`. Toàn bộ: 147 shot ở 39 tập được nâng (34 sinh va từ hiệu ứng, 78 chèn cắt, 49 ramp).
**Lượt 4 (theo review v14 mẫu: 46 cú/29 s quá nhanh, dang tay chữ T, tay áo che khung, chưa thấy khoảnh khắc đinh)**: `tran_dau` cắt thưa hơn — TB ≥ 1,0 s/cú (thử 72 tổ hợp: TB 1,24, không lỗi), cú ngắn nhất 0,45 s; dạo đầu 3 cú; thăm dò mỗi lượt MỘT cú rộng thấy cả hai người (ai đánh ai), cú người nhận chỉ ở lượt cuối; dồn dập cắt cách 2 đòn, số đòn theo độ dài pha, bỏ OTS trong cận chiến (vai/ tay áo che nửa khung); đòn cuối dồn dập chậm 0,3 nửa giây; **đòn khựng: đứng hình 6 khung + chậm 0,15 trong 1,2 s**; **giữ dáng ở đỉnh đòn ~7 khung** (clip `giu` 0,28 s, tư thế dự phòng giữ `ra` tới +0,3 s); tư thế dự phòng hết dang tay (tay thu về hông/ ngực). `kiem_nhip` thêm lỗi "cắt quá nhanh TB < 1,0" và "cú < 0,4 s".
Âm `am_tap2` (bộ trộn v2 của phim-am-thanh) nay cũng hiểu cảnh đánh: kiểu tiếng va (nhe/ nang/ kiem/ no, suy theo lực cho shot cũ, va sinh từ hiệu ứng), khoảng lặng `am.lang`, nhạc `tran-dao→cang`, `tran-don/ tran-dai→chien`, `tran-du→tram`.
Đây là vá tầng chung cho tập cũ (có khựng/ cắt theo đòn/ tiếng khác nhau) — **chưa** thay được cấu trúc 6 pha: khối đánh lớn vẫn phải viết lại bằng `tran_dau`.
Soát nhịp một tập (review mặt 11, số đo trước khi engine tự nâng): `python shot/tran_dau.py soat tap-24 tap-39`.

## 7. Đoạn mẫu
`thu-3d/shot/mau-canh-danh/` (Triệu Long vs Liễu Phong, Tập 24, 26 s, 28 cú cắt, TB 0,93 s/cú, ngắn nhất 0,5 s, dài nhất 2,15 s). Sinh: `python shot/mau-canh-danh/_viet.py`. Mac: `node opengame_tai.mjs` (nếu chưa) → `node dung_tap.mjs mau-canh-danh --w 854 --h 480`.

## 8. Ấn quyết & tay (lượt 5, 03/01/2027) — `engine/anquyet.js`, xem ENGINE.md mục ẤN QUYẾT
- Tay nhân vật không bao giờ đưa thẳng ra trước ngang vai quá 0,6 s (engine tự gập, kiểm `KIEM "cương thi"`). Chỉ/ ra chiêu giữ lâu → dùng ấn (`kiem-chi-chi`, `chuong`: khuỷu hơi gập, tay dưới vai).
- Tu luyện/ toạ thiền: `quyet` `dinh-an` → `tu-linh` (khối cầu lớn dần) → `thu-cong`. Trước đại chiêu: cận tay `kiem-quyet`/ `ket-an` (xung sáng khi ấn thành). Ngự kiếm: `kiem-chi-chi` + `vach` theo đường phi kiếm, mắt `nhin` theo kiếm.

## 9. Lượt 6 (review v17: tiền cảnh mờ che nửa khung, chưa thấy trúng người rõ)
- **Cú máy xấu tự sửa (mọi shot, shot.html `neVach`)**: cú kiểu (toàn cảnh, góc cao/ thấp, toàn thân, hai người, trung, cận, đặc tả, theo lưng) bị khối che, máy nằm trong khối, hoặc **người khác gần máy hơn 0,75 lần chủ thể trong 1,6 m mà lọt khung** (chân/ tay áo mờ che nửa khung) → xoay quanh chủ thể ±20…130° tìm góc sạch; kiểm lại mỗi 0,4 s (người bị hất kéo máy theo vào bia đá). OTS/ hai người giữ vai tiền cảnh (cố ý). In `KIEM … người che khung → xoay`. Tắt một mốc: `"ne_khoi": false`.
- **Đòn khựng (pha 4) trúng người rõ**: người thắng đánh → người thua BAY lùi 2,2 m (vệt bụi, nứt, đá vụn); khựng 8 khung; cú ngang trục ±88° thấy cả nắm tay lẫn thân → **zoom giật** cận mặt người trúng ngay sau khựng → toàn cảnh thấy bay trên đài; méo không gian đúng điểm trúng + loé + rung khi hết khựng.
- Tư thế dự phòng ra đòn/ chưởng rút tầm (z 0,56) — duỗi hết chỉ lúc đòn, không thẳng cứng.
- Shot đánh cũ: đòn mạnh nhất tự có méo không gian tại ngực người nhận + loé nhẹ.

## 10. Kịch bản trận theo nhịp — `tran_kich_ban` (lượt 7) — DÙNG CHO TRẬN TRONG TRUYỆN
`tran_dau` (6 pha chung) hợp trận cận chiến tự do; trận trong truyện có diễn biến riêng (đấu pháp, phản xạ, ném bùa, bình luận của người xem) → viết **danh sách nhịp** đúng thứ tự nguyên tác, không bịa đòn:
```python
from tran_dau import tran_kich_ban
S += tran_kich_ban('s26', a=dict(id='tl', ma=TL, vi=[-1.6, 0], mau='luc'), b=dict(id='lp', ma=LP, vi=[1.6, 0], mau='lam'), cao=0.6, nen=NEN, xem=XEM, nhip=[
    dict(loai='dao-dau', dai=3.6),
    dict(loai='tu-luc', ai='a', quyet='kiem-quyet', hu=[SEN(tu=0.6)], thoai=[dict(vai='gia', nv='cm', text='…')]),
    dict(loai='ban', ai='a', so_don=4, dap='do'|'trung'|'hut', khong_kiem_khi=True, hu=[SEN(ban=[0.4, 3.4], dich='lp')]),
    dict(loai='phong', ai='b', quyet='ket-an', lui=1.2, hu=[TM(tu=0.2)], thoai=[dict(vai='tsh', nv='lp', text='Thuỷ mạc!')]),
    dict(loai='khung', ai='b', den=[-6.0, 0.3], san=0),  # văng khỏi đài, đáp xuống sân
    dict(loai='du-am', ai='b', thoai=[dict(vai='dan', text='…')], khong_cat_noi=True)])
```
- Thoại trong nhịp = lồng tiếng đè lên hình đánh (J/L-cut), nhịp tự dài ra vừa câu (~0,07 s/ký tự); người nói có mặt → một cú phản ứng ≤ 2 s (sau ít nhất 1,2 s hình đánh) rồi trở lại hình đánh; cú nào > 3,2 s (đặc tả/ cận > 2,2 s) tự chia thêm cú (toàn thân/ góc thấp/ cận phản ứng/ toàn cảnh/ Vương Lâm đứng xem).
- `hu` của nhịp: hiệu ứng riêng của truyện (thuỷ mạc, sen kiếm, bùa, sương đen…), khoá thời gian theo giây thật trong nhịp. Người bị hất rơi khỏi đài: `den` + `san` → các nhịp sau đứng/ nằm trên sàn đó.
- Mẫu thật: `shot/tran-t24/` (khối đánh Tập 24 viết lại: 11 nhịp, 81 s, 54 cú, đủ 9 câu thoại nguyên tác, giọng đã tạo).
- **Ngón cũ → ngón chi tiết (lượt 8, mọi tập)**: `sword`/`seal` → `kiem-chi` (ngón cái đè áp út + út), `palm` → `chuong` (xoè nhẹ), `fist` → `nam-quyet` (ngón cái bọc), `relax` → `mem`, `om` → `om-cau`; `cam` giữ nguyên (camnam). Giữ kiểu cũ cho một nhân vật: `nv.ngon_cu = true`.
- **Lượt 9 (tự soát nháp)**: tư thế ra đòn không đưa tay ngang vai quá tầm cả khi giữ ngắn (y ≤ 1,12, z ≤ 0,46 hệ Seed-san); cú máy không để quần chúng chen kín khung (engine tự xoay, tính cả quần chúng); toạ thiền → đứng: `toa-thien` → `ngoi-xom` (tron 0,55) → `dung` (tron 0,6), không trộn thẳng.
- **Lượt 10**: ấn quyết là mặc định (review v20 đạt mốc 4): engine tự gán thiền định ấn cho toạ thiền, thi lễ cho bão quyền; shot mới ra chiêu/ tu luyện ghi `quyet` rõ (tu-linh → ket-an/ kiem-quyet → kiem-chi-chi; thu-cong khi xong).
- **Lượt 11**: người bị hất văng xuống sân/ vào khu khán giả → đám đông tự dạt (engine); khi viết tay, `den` của `bi-day` nên ngoài vòng `dam-nguoi` hoặc thêm `tranh`.
- **Hoá băng (lượt 14)**: người bị cực cảnh giết → `bang: t` (băng lan 0,7 s, đứng yên, lấp lánh) rồi `bang_vo: t+1…2` (vỡ vụn) — không máu; xem ENGINE.md mục HOÁ TƯỢNG BĂNG.
- **Nổ băng cực cảnh (lượt 16)**: dùng `song-bang` (một dòng hu) thay chuỗi vòng `man-sang` giả sóng — ai trong bán kính tự đóng băng theo khoảng cách; shot sau ghi tượng `bang: -1`. Sửa tập đã viết mà không đụng bộ sinh của phim-3d: tệp `shot/tap-NN/_danh.py` (hàm `danh(S)`), `_viet.py` gọi sau `_mac.py`. Lượt 21: thế tay trong `tran_dau.P` viết theo thân Seed-san cũ → đổi sang thân thật (vai 1,12, tầm 0,37; xem ENGINE.md "Số đo thật"); thế tay mới viết theo số thật. Lượt 19: sóng băng tự cho mỗi người một dáng hoảng trước khi đông (không còn "tượng đứng tụm" y hệt); người đã có tư thế riêng thì giữ nguyên; `dang:false` để tắt.

## 11. Thú triệu hồi / pháp tướng (03/01/2027) — `engine/linhthu.js`, mẫu `shot/mau-trieu-hoi/`
**Hình dáng sinh vật theo `sinh-vat.md`** (tham khảo → mô hình thật có giấy phép → shader năng lượng; không tự nặn khối). Rồng đã dùng đầu mô hình thật; hổ/ phượng/ xà/ kỳ lân: lấy mô hình trước, chưa có thì không quay cận.
Điểm nhấn thị giác — không làm khối đặc. **Nghi thức 5 nhịp** (mỗi lần triệu hồi):
1. **Kết ấn**: `quyet` tu-linh → ket-an/ kiem-quyet (xung sáng), `phap-tran` + `hao-quang` xung 90–110 dưới chân, `hat-linh` xoáy; máy góc thấp ngước → cận tay.
2. **Thành hình**: `linh-long` `tu_nv` = người triệu hồi, `hien` 1,2–1,5 s (linh khí hút vào, thân hiện từ đầu tới đuôi); `doi_mau` màu công pháp 0,2; toàn cảnh góc thấp thấy thú so với người.
3. **Gầm**: `gam: [t]` + `hk.rung` 0,5 + `hk.song` tại đầu + sfx `gam-rong`; cắt cận mặt thú (máy xa ≥ 8 m, ống dài).
4. **Tấn công**: đường đầu lao nhanh (thân thành vệt quỹ đạo), `tan_anh` + vệt tốc độ `hk.toc`, speed ramp chậm lúc gần mục tiêu.
5. **Tan**: `tan` → bụi sáng + `linh-ngan`.
Pháp tướng khổng lồ: nhân vật phụ `hon` + `co` 4–6 sau lưng, mờ 0,25–0,35, chuyển động chậm, ánh sáng xuyên qua. Hồn: `dam-hon`.
Danh sách cần cho tập tới (rà 03/01): T56 nguyên anh khổng lồ Tư Đồ Nam (pháp tướng) · T58 người khổng lồ + hai giao long hắc quang (linh-long mau den) · T58–59 **rồng tím** (Vương Lâm giả, xuyên hồn, tan bụi tím) + ba vạn du hồn (dam-hon) + muỗi máu · T59 nguyên anh tiểu nhân DHN · T60 giao long thông đạo tan.

