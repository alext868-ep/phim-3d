# Engine 3D phim Tiên Nghịch (thu-3d/)

Một shot = một tệp mô tả JSON `shot/tap-NN/sXX.json`. Sửa cảnh = sửa mô tả, không viết lại code.
Tập 1 sinh bằng `shot/tap-01/_viet.py` (sửa ở đó rồi chạy lại để ra các JSON).

## Quy trình một tập
```
python shot/tap-01/_viet.py          # (nếu dùng bộ sinh) ra sXX.json + tap.json
python giong.py tap-01               # giọng edge-tts theo vai -> giong/tap-01/*.mp3 + shot/tap-01/giong.json (thời lượng, biên độ nhép miệng)
node render.mjs --shot shot/tap-01/s05a.json --w 960 --h 540 --only 0,48   # xem thử vài khung
node dung_tap.mjs tap-01 --song 3    # render mọi shot đã đổi -> khung-tap-01/*.mp4, trộn âm (am_tap.py), ghép -> ../xuat/tap-01.mp4
```

## Mã nguồn
| Tệp | Vai trò |
|---|---|
| `engine/core.js` | renderer, tiện ích, vật liệu toon + viền, hệ hạt (sáng cộng / bụi khói), hậu kỳ 2D (rung, loé, khung va chạm, tàn ảnh, vệt tốc độ, phụ đề, chữ tiêu đề) |
| `engine/nhanvat.js` | `NhanVat.nap(scene, ma)` nạp `nhan-vat/<ma>.vrm`; chưa có thì dùng tạm Seed-san/Twist đổi màu (bảng `TAM`); `datTuThe` = IK tay chân, ngón tay, biểu cảm, gió lên tóc áo |
| `engine/hanhdong.js` | hành động: `dung` (tay: buong/sau/khoanh/om-sach/chap/nam-tay/cam/trao/vay/chong-hong/tau/tay-nai/lau-mat, `cui`, `tu_huong`), `di`, `ngoi` (tay: dui/tau/tau-nghi/an/gap/om-sach/sach-dui/chen/ban, `tu_dung`, `dung_day`), `quy` (quỳ + dập đầu), `nam` (ngửa/nghiêng), `trao`, `xoa-dau`, `tay-vai`, `nhay-xuong`, `dung-kiem` (ngự kiếm), `tu-the` (tư thế tự do + dao động). Lớp phủ: `nhin` (quay đầu), `gat`, nhép miệng theo giọng, chớp mắt, thở, `bieucam` |
| `engine/boicanh.js` | giờ/ánh sáng (`chieu`, `chang-vang`, `dem`, `sang`, `sang-suong`, `trang-dem`), trời, núi xa nhiều lớp; bối cảnh `nha-vuong` (B03/B05), `trong-nha` (B04), `duong-lang` (B02/B08), `quang-truong` (B06), `dau-lang` (B07), `dem-trang` (B01), `bien-may`, `cong-nui` (B09); mái ngói cong, nhà tường đất, hàng rào, chồng gỗ, tượng gỗ, đèn dầu, đèn lồng, khói, cây, ruộng bậc thang, xe ngựa |
| `engine/hieuung.js` | phi kiếm + vệt, vệt sáng, lá bay, bụi nắng, đom đóm; đạo cụ `sach`, `hai-sach`, `tau` (khói + đốm lửa), `bat`, `dua`, `tay-nai`, `chen`, `qua`, `gay`, `bua` |
| `engine/mayquay.js` | mốc máy: vị trí tuyệt đối hoặc theo nhân vật `{nv, bo, goc, xa, cao}`, `den` (đẩy/lia tới cuối mốc), `lac`, `nghieng` |
| `shot.html` | chạy một shot (đọc JSON + giong.json) |
| `render.mjs` | Chrome headless + SwiftShader chụp từng khung (`--shot` hoặc `--page`) |
| `giong.py`, `am_tap.py`, `am_thanh.py` | giọng theo vai, trộn âm cả tập, thư viện tiếng động/nhạc tự tạo |
| `dung_tap.mjs` | dựng + ghép tập, thẻ ghi công |
| `danh.html`, `scene.html` | hai bản thử cũ (mốc chất lượng), giữ nguyên |

## Mẫu shot
```json
{ "ma": "s05a", "dai": 4.2, "boicanh": "nha-vuong", "gio": "dem",
  "nv": { "me": { "ma": "me", "hd": [ {"hd": "ngoi", "ghe": [-0.32, 0.42, -0.05], "huong": 0, "tay": "an"}, {"hd": "ngoi", "t0": 0.5, "tay": "gap", ...} ],
                  "nhin": [[0, "nv:vl"], [2.6, [0.95, 0.7, 0.6]]], "cam": [["dua", "rightHand"]], "bieucam": [[0, {"happy": 0.4}]] } },
  "may": [ {"t": 0, "vi": [0.1, 1.2, 3.0], "nhin": [0, 0.85, 0.35], "fov": 36} ],
  "thoai": [ {"vai": "me", "nv": "me", "at": 1.2, "text": "Ăn đi con. Chú Tư sắp tới rồi."} ],
  "hu": [ {"loai": "vat", "ten": "bat", "vi": [0.42, 0.8, 0.6]} ],
  "hk": { "fade_vao": 0.3, "rung": [[1.6, 0.15]], "loc": "saturate(0.6)" },
  "am": { "nen": [["de", 0.12]], "sfx": [["bat-dua", 0, 0.35, 4]], "nhac": "em", "nhac_to": 0.4 } }
```
Hướng (`huong`, độ): 0 = nhìn +z (nam), 90 = +x (đông), -90 = tây, 180 = bắc. Toạ độ tay/chân trong `tu-the` là hệ nhân vật kiểu Seed-san (x = bên trái nhân vật, z = trước mặt), engine tự co theo cỡ người. **Số đo thật của mọi mẫu hiện dùng (03/01/2027, render dò):** vai ở y ≈ 1,12, cách giữa ±0,12; tầm cả cánh tay ≈ 0,37; đầu (xương head) ≈ 1,23 — KHÔNG phải vai 1,32/ tầm 0,5 của Seed-san cũ (co theo hông ≈ ×1,2 nên tay viết theo số cũ bị đẩy lên ngang vai/ mặt, duỗi thẳng). Viết tay giữ lâu: cách vai ≤ 0,3 (khuỷu gập), cao ≤ 1,05 − drop nếu không cố ý che mặt. Công thức trận (`tran_dau.py` `_than`) đã đổi hết thế sang số thật.

## Đề xuất chờ tích hợp (phim-nghien-cuu → phim-my-thuat quyết)
`de-xuat/README.md`: (1) nhép miệng theo âm tiết tiếng Việt `de-xuat/viseme_vi.py` (thêm `vis` vào giong.json); (2) che khuất môi trường N8AO (gói `n8ao` + `postprocessing` đã cài, thử ở `de-xuat/thu-n8ao.html`); (3) nhịp anime `nhip: 2`; (4) động tác `.vrma` từ mocap CMU.

## ĐIỆN ẢNH (phiên phim-my-thuat, 02/01/2027) — dùng cho MỌI shot từ Tập 7
Mặc định bật cho mọi shot (tự chọn preset theo `gio` + `boicanh`). Tắt hẳn (giữ hình cũ): `"dienanh": false`.

### Hậu kỳ + ánh sáng — `engine/dienanh.js`
Dựng HDR tuyến tính → bloom (chỉ vùng sáng > ngưỡng, hiệu ứng phép thuật toả sáng) → tia sáng (god rays quanh mặt trời/ trăng) → chấm màu:
tone mapping AgX/ACES, sương chiều sâu (xa dần pha màu lạnh), **tách nền** (sau chủ thể lạnh/ nhạt/ tối hơn), **tách màu nóng-lạnh** (bóng xanh, sáng cam),
tương phản đường cong S, điểm đen, trời tối dần ở mép trên, hạt phim, **bokeh** theo cỡ cảnh, **sóng xung kích** méo hình.
Ánh sáng nhân vật tự động: nắng chính (key) ôm bóng đổ theo chủ thể; **đèn key phụ short-lighting** (rọi hẹp từ phía mặt xa máy → mặt có khối); đèn ngược (rim) sau chủ thể; viền fresnel MToon; vùng tối nhân vật pha lạnh.
```json
"dienanh": "chieu-ta"
"dienanh": {"preset": "dem-trang", "tuong_phan": 1.3, "phoi_sang": 1.2, "bao_hoa": 1.1, "tia_sang": 0.6, "dof": {"nv": "vl", "mo": 1.2}, "bloom": {"manh": 0.8, "nguong": 1.0}}
"hk": {"song": [[4.1, [7, 0.8, 0.4], 1.0]]}      // sóng méo hình tại điểm (hoặc "nv:vl"), giây theo thời gian thật
```
Preset: `tuyet` (lượt 14: tự chọn khi `bc.tuyet` hoặc bối cảnh tuyết, trừ đêm/ chạng vạng — bóng tuyết xanh, trời sẫm hơn tuyết, không trắng xoá; bộ chỉnh tay ban-ngay dán sẵn tự nhường; cảnh tuyết không rải cỏ) `ban-ngay` (lượt 11, chỉnh lượt 22: khu nhà/ sân/ vườn/ làng lúc `trua`/`sang` — tự chọn; tương phản 1,24, fill 1,08, tách nền nhẹ, giữ `mat_max` 0,72 nên mặt không cháy; bộ chỉnh tay cũ `{tp 1.17, fill 1.25, mat_max 0.72…}` dán trong shot tự nhường preset) `chieu-ta` `hoang-hon` `dem-trang` `hang` `trong-nha` `le-hoi` `nui-tien` `sang` `suong-som` `tran-dau` `may-xam` (lượt 29: trời âm u kiểu điện ảnh — lam thép lạnh, tương phản 1,28, da ấm) (tham số trong `PRESET`, sửa một chỗ đổi cả phim).
Tự chọn: hang/ đáy vực → hang; trong nhà → trong-nha (đêm → dem-trang); đêm → dem-trang; chạng vạng/ hoàng hôn → hoang-hon; sáng sương → suong-som; núi/ Hằng Nhạc chiều → chieu-ta, sáng → nui-tien.
Ngưỡng bloom mọi preset 1,3 (da/ áo trắng dưới đèn không loé; chỉ hiệu ứng phép, đèn, mặt trời toả). Tia sáng tự che theo độ sâu: nhân vật đứng trước nắng chỉ có viền, không bị phủ trắng.
**Đo sáng tự động** (lượt 6): mỗi khung đo độ chói giữa khung, kéo về xám 18% + giữ vùng sáng không cháy (hạt châu, áo trắng, lửa), mượt theo khung, cắt cảnh thì nhảy ngay. Chỉnh `"dienanh": {"muc_xam": 0.2, "do_manh": 0.35, "do_min": 0.6, "do_max": 1.3}`; tắt `"do_sang": false` (vd cảnh cố ý tối/ loé).
**Giữ màu điểm sáng** (lượt 20): AgX làm nhạt đèn/ lửa/ phép bão hoà thành trắng → sau tone mapping trả lại độ bão hoà cho vùng sáng vốn đậm màu (`bh_sang` mặc định 0,9; đêm/ lễ hội 1,4). Lõi hạt cộng sáng nhuốm màu hạt (không còn đốm trắng trùm đèn lồng). Đèn lồng `denLong`: giấy có gân tre, hai đầu sẫm, sáng HDR; `denCot` ban đêm hắt sáng mạnh gấp đôi.
**Vân chi tiết bề mặt** (lượt 19): mọi vật liệu toon của bối cảnh (đất, vách, nhà, đá) nhân thêm vân theo vị trí thế giới — loang lớn ~4 m + vân nhỏ ~0,5 m → hết mặt phẳng như nhựa, hết texture kéo dãn nhoè. Chỉnh `"dienanh": {"van": 1.5}`; tắt `0`. Không áp cho nhân vật VRM, vật trong suốt, instanced.
**Ánh lụa áo** (lượt 27): vật liệu áo (tên có CLOTH) được thêm vệt bóng mềm theo hướng nhìn (matcap MToon, cộng như viền, nhuốm màu áo, tỉ lệ theo ánh sáng) → vải có độ bóng và khối theo nếp. Chỉnh `"dienanh": {"lua": 0.5}` (áo lụa nội môn, pháp bào), `0.15` (vải thô), tắt `0`.
**Giữ màu da** (lượt 18): vật liệu da (tên có SKIN/ FACE) không nhận màu bóng lạnh của preset; bóng da pha hồng ấm, viền lạnh giảm, thêm chút ấm (`da_am`) và nhuộm da (`da_mau`, hang/ đêm [1, .86, .78]) → hết mặt xanh lục/ tím tái ở hang, đêm. Ngưỡng sáng mặt thấp hơn ở cảnh tối (`mat_max` hang .45, đêm .5, trong nhà .62). Lưu ý: hiệu ứng hạt cộng sáng phủ quanh đầu (vd `to-linh-khi`) vẫn làm mặt trắng — do hiệu ứng, không phải đèn.
**Bóng mây trôi** (lượt 16): cảnh ngày ngoài trời có mảng bóng mây loang, trôi chậm trên mặt đất/ nhà/ người (tái dựng vị trí thế giới từ độ sâu) → bớt phẳng, có sự sống. Mặc định `ban-ngay`/`sang` 0,6, `nui-tien` 0,5, `tuyet` 0,4, `chieu-ta` 0,35; chỉnh `"dienanh": {"may_bong": 0.8}`, tắt `0`.
**Ưu tiên mặt** (lượt 8): đo sáng lấy thêm điểm ở mặt chủ thể, giới hạn độ sáng mặt (`"mat_max": 0.85`) → da còn khối, hết mặt trắng bệch ở cận đêm/ trong nhà. Đêm/ hang/ trong nhà/ lễ hội không kéo sáng khung tối lên (`do_max` 1.0).
**Đo sáng bất đối xứng** (lượt 25): cảnh tối kéo sáng như cũ; cảnh sáng (tuyết, bia/ tường trắng, trời mây) chỉ hạ nhẹ (`do_ha` 0,35) → không còn xám bạc như máy ảnh đo sai tuyết; vùng sáng vẫn được giữ không cháy.
**Chống ngược nắng**: mặt trời trên màn hình nằm sát sau đầu chủ thể → tự hạ tia sáng, bloom, phơi sáng (không cần chỉnh tay `tia_sang: 0` từng cảnh nữa). Tắt: `"nguoc_nang": false`.
Vệt loé ngang kiểu ống anamorphic (điểm rất sáng: đèn lồng, phép, mặt trời → vệt xanh ngang mảnh): mặc định ở `dem-trang` 0,35, `le-hoi` 0,45, `tran-dau` 0,4, `hang` 0,25, `trong-nha` 0,2; chỉnh `"dienanh": {"vet": 0.5, "vet_nguong": 1.5}`, tắt `"vet": 0`.
Che khuất môi trường **N8AO** (CC0, gói `n8ao` — Mac chạy `npm i` trong `thu-3d/` một lần): mặc định 2.5, `hang` 4.5, `trong-nha` 4, đêm/ lễ hội 3; đổi/ tắt: `"dienanh": {"ao": 0}`. Thiếu gói thì tự bỏ (in `KIEM`).
Nhép miệng theo âm tiết tiếng Việt (lượt 31: `giong.py` tự gọi `de-xuat/viseme_vi.py` → mọi tập tạo giọng từ nay có `vis`; tập cũ chạy tay `python de-xuat/viseme_vi.py tap-NN --ghi`): miệng mở theo nguyên âm a/i/u/e/o, khép môi ở phụ âm môi; không có `vis` thì nhép sin như cũ.
Đèn hiệu ứng tự thêm nên đánh dấu `userData.khongTinh = 1` để bộ chống cháy mặt không hạ đèn cảnh.

### Máy quay điện ảnh — `engine/mayquay.js` (mốc `may` có `kieu`)
| kieu | dùng khi | mặc định |
|---|---|---|
| `toan-canh` | mở cảnh, thiết lập không gian (nhân vật nhỏ, 1/3 dưới) | 24 mm, xa 14, cao 4.5 |
| `toan-than` | cả người trong bối cảnh | 35 mm |
| `trung` | ngang hông, thoại thường | 50 mm, bokeh nhẹ |
| `can` | cận mặt, phản ứng, cảm xúc | 85 mm, bokeh |
| `dac-ta` | đặc tả mắt/ miệng, khoảnh khắc đinh | 135 mm, bokeh mạnh |
| `ots` | qua vai `doi` nhìn `nv` — đối thoại | 60 mm |
| `hai-nguoi` | hai người theo chiều sâu (nv gần máy mép khung, doi sâu phía sau) | 35 mm |
| `goc-thap` | góc thấp uy (máy sát đất nhìn lên, trời làm nền) | 28 mm |
| `goc-cao` | góc cao: nhỏ bé, cô độc, bị áp đảo | 35 mm |
| `theo-lung` | sau lưng nhìn theo hướng nhân vật (đi, nhìn xa, ra chiêu) | 35 mm |
| `quay-vong` | vòng quanh chủ thể (dùng `den.goc`) — vận công, giằng co | 35 mm |
| `duong` | máy bay theo spline `duong: [[x,y,z],…]` | |
Tham số chung: `nv`, `doi`, `ong` (mm), `co` (toan/trung/can/dac-ta), `goc` (độ quanh mặt/ đường nhìn), `xa`, `cao`, `khung` (`trai`/`phai`/`giua`/số; mặc định tự chừa khoảng nhìn), `ben` (phía trục 180°; mọi ots/can của cùng cặp tự cùng phía), `den` (giá trị cuối mốc: goc/xa/cao/ong → đẩy/ cẩu/ vòng máy mượt), `em` (`sm`/`lin`/`vao`/`ra`/`mem`), `tay` (rung tay máy 0.2–1), `dof` (số hoặc `{mo, nv}`), `tien_canh` (`la`/`canh`/`cot`/`rem`/`da`/`co` hoặc `{loai, ben, xa}` — vật tối che mép khung, tự nhoè).
```json
{"t": 0,   "kieu": "hai-nguoi", "nv": "th", "doi": "vl"},
{"t": 2.6, "kieu": "ots", "nv": "vl", "doi": "th"},
{"t": 5.2, "kieu": "ots", "nv": "th", "doi": "vl"},
{"t": 7.5, "kieu": "can", "nv": "vl", "doi": "th", "den": {"ong": 105}, "em": "lin"},
{"t": 0,   "kieu": "toan-canh", "nv": "vl", "goc": 205, "den": {"cao": 3.6, "xa": 10.5}, "em": "mem", "tien_canh": {"loai": "la", "ben": "trai"}}
```
**Tự chia góc máy cảnh GIAO ĐẤU** (lượt 26): `"may": {"tu_dong": "giao-dau", "nv": ["a", "b"], "nhip": 1.8, "ben": 1}` → mở góc thấp uy `a`; luân phiên quay vòng/ OTS/ theo lưng/ cận/ góc thấp có rung tay máy, mỗi cú ~1,5–2 s; với mỗi `hk.va`: 0,4 s trước cắt cận `b` (người nhận đòn), đúng lúc va chạm cắt toàn thân đổi góc, 0,9 s sau là dư âm rộng. `a` = người ra đòn, `b` = người nhận. (Thời điểm `va` tính theo giây thật; cảnh có `cham` quay chậm thì đặt mốc máy tay.)
**Tự chọn tiêu cự OTS/ hai người** (lượt 17): mốc `ots`/`hai-nguoi` không ghi `ong` → hai người cách < 1 m hoặc đang ngồi: ống 40 (hai-nguoi 28); < 1,6 m: 50; xa hơn: 60. `tu_dong` không ghi `ong` cũng theo luật này (không cần `ong: 42` tay nữa).
**Tự chia góc máy cảnh thoại** (nhanh, đúng ngữ pháp điện ảnh): thay danh sách `may` bằng
`"may": {"tu_dong": "doi-thoai", "nv": ["vl", "th"], "mo": "hai-nguoi" | "toan-canh" | "can", "ong": 60, "ben": 1, "tien_canh": "la"}`
→ cú mở thiết lập; mỗi câu cắt sang OTS người nói qua vai người nghe (câu thứ 3, 6… là cận người nói); câu > 3,2 s cắt giữa sang cận phản ứng người nghe; cuối là phản ứng. Cùng trục 180°. Cảnh đặc biệt (hành động, cảm xúc đinh) vẫn viết tay.
**Chống méo cận mặt** (lượt 23): mốc viết tay nhìn điểm cách máy < 1,35 m bằng góc rộng (fov > 23) → máy tự lùi + thu góc về fov 20 (~57 mm; < 0,8 m: fov 16), cỡ khung giữ nguyên → mặt hết phình méo, nền dồn nhoè như ống tele. Bỏ qua mốc có `den`/`duong`. Tắt một mốc `"ong_tu_dong": false`, cả shot `"ong_tu_dong": false`.
**Máy thở** (lượt 30): mốc viết tay đứng yên > 3,5 s → máy đẩy cực chậm về điểm nhìn (6% khoảng cách, nhịp mềm) + rung tay máy rất nhẹ (0,12) → cận thoại dài không thành ảnh tĩnh. Chỉnh một mốc `"tho": 0.1` / tắt `"tho": false`, `"tay": 0`; cả shot `"may_tho": false`. Mốc có `den`/`duong`/`kieu` giữ nguyên.
**Cứu khung** (lượt 10): mỗi khung, nếu vật đặc (tường, cột, nhà, đá) chắn giữa máy và chủ thể → máy tự tiến tới trước vật chắn (không gần hơn 0,6 m); nếu đầu chủ thể bị cắt mép trên (ngực còn trong khung) → ngóc máy lên. In `KIEM … máy mốc N bị vật chắn/ cắt đầu` để sửa gốc trong shot. Tắt: cả shot `"cuu_khung": false`, một mốc `"cuu": false`. Tiền cảnh `tien_canh`, hiệu ứng trong suốt không tính là vật chắn.
**Tự đóng khung mốc viết tay** (lượt 9): mốc máy kiểu cũ (vi/nhin) có đúng một nhân vật chính gần tâm, cận/ trung (≤ 4,2 m) → engine xoay máy (không dời) đặt chủ thể theo 1/3 chừa khoảng nhìn, mắt ở 1/3 trên, xoá phông nhẹ. Giữ nguyên khi có ≥ 2 người giữa khung, toàn cảnh, hoặc người viết đã để lệch. Tắt một mốc: `"khung": "giua"` (hoặc `false`); cả shot: `"khung_tu_dong": false`.
Mốc kiểu cũ (`vi`/`nhin`/`fov`) vẫn chạy; thêm được `ong`, `dof`, `tay`, `em`, `tien_canh`.

**Nhịp anime "đánh trên hai"**: `"nhip": 2` (cả shot) hoặc trong từng nhân vật — tư thế/ biểu cảm đổi mỗi 2 khung, máy quay + hiệu ứng + tóc vải vẫn mượt từng khung (cảm giác anime vẽ tay). Dùng cho cảnh đánh/ hài; khoảnh khắc quay chậm để 1.

### Tư thế tự nhiên — `engine/hanhdong.js`
- Tay mới (`tay` của `dung`/`di`/`tu-the`): `om-quyen` (bão quyền), `ket-an`, `ket-an-1` (kiếm chỉ + tay sau lưng), `mot-tay-sau`, `vuot-rau`, `tay-cam` (chống cằm), `chi`, `giai-thich`, `om-nguc`, `nam-chuoi`, `cam-kiem`, `vung-tay` (phất tay áo ra chiêu).
- **Hướng đứng tự tính**: `"huong": "nv:th"` (quay mặt về nhân vật th) hoặc `"huong": [x, z]` (quay về điểm); `"lech_huong": 20` lệch thêm (đứng chéo, không đối diện thẳng). Dùng được cho mọi hành động và `tu_huong`. NÊN dùng thay số độ để hết lỗi 0/180 quay lưng nhau.
- **Tự nhìn khi thoại**: nhân vật chính không ghi `nhin` thì người nghe tự nhìn người đang nói, người nói nhìn người gần nhất (mắt theo luôn). Tắt: `"tu_nhin": false`.
- **Chống tay che mặt** (lượt 7): sau khi đặt máy, bàn tay nằm trước mặt trên màn hình (và gần máy hơn mặt) thì engine tự hạ tay xuống trước ngực, in `KIEM … tay X che mặt` để sửa shot cho gọn. Bỏ qua tay cố ý gần mặt (`lau-mat`, `tay-cam`, `vuot-rau`, `gai-dau`, `tay-nai`) và nhân vật có `"che_mat": true`; tắt cả shot `"chong_che": false`.
- **Quần chúng vây xem** (lượt 21): quần chúng VRM tự xoay người về tâm các nhân vật chính (lệch ngẫu nhiên ±25°) thay vì hướng cố định của chỗ đứng. Tắt: `"quan_chung_huong": false`.
- **Trọng tâm contrapposto tự động** khi đứng (dồn một chân, hông nghiêng, vai nghiêng ngược, đổi chân chậm). Tắt: `"trong_tam": 0` (vd đứng nghiêm vận công); chọn chân: `1`/`-1`.
- Mắt nhân vật tự nhìn theo mục tiêu `nhin` (không chỉ khi nhìn máy). Tắt: `"mat_theo": false`.
- DÀN CẢNH: không đứng hàng ngang song song máy — đặt chéo/ tam giác theo chiều sâu, người gần người xa, hướng người lệch nhau 100–140°.

### Hiệu ứng HDR — `engine/hieuung3.js` (loai trong `hu`)
`phap-tran` {vi | nv, co, mau, tu, den, xoay, dung} · `kiem-khi` {a, b, tu, den, mau, rong, cong} (lõi trắng + viền màu) · `vong-chem` {tam, truc, r, tu, goc0, goc1} ·
`vet-tay` {nv, bo, tu, den, mau, rong} · `va-cham` {vi, tu, mau, co, tang (tảng đá bị vỡ), n_da} (loé + vòng sóng + tia lửa + đá vụn rơi nảy + méo hình) · `hat-linh` {tam, r, n, mau, cao} · `cot-sang` {a (khe/ cửa sổ/ tán lá), b (điểm chạm đất), r0, r1, manh, mau, bui} — cột sáng có bụi lơ lửng (trong nhà ban ngày, hang, rừng: đặt ít nhất 1 cột sáng cho không khí).
Màu: `lam` `tim` `vang` `do` `luc` `trang` `bac` `lua` `den` hoặc [r,g,b].

### Bối cảnh dùng chung (lượt 5)
- `cay()` trong boicanh.js: thân cong + cành, tán nhiều cụm lá gồ ghề loang màu (tối dưới, sáng trên), viền mảnh — mọi bối cảnh dùng `cay` tự đẹp lên.
- `tungDep(parent, x, z, co, seed)` (lượt 13): cây tùng 5–6 tầng tán rủ mép lởm chởm, sẫm dưới sáng ngọn — `biaRung` và tùng bãi khảo hạch đã dùng; bối cảnh mới dùng hàm này thay nón chồng.
- `trong-nha` ban ngày (lượt 15): nắng lọt ô cửa sổ tường phải — cột sáng có bụi + vệt nắng ô lưới trên sàn + đèn rọi ấm. Tắt: `"bc": {"nang_cua": false}`.
- `mong-canh` (lượt 24): mặt nước soi không ghi độ sâu → quầng/ hiệu ứng lớn hạ qua mặt nước không bị cắt vạch ngang.
- Trời: mây tích fbm trên vòm (sáng theo hướng nắng, đáy xám xanh; đêm mờ tối) thay dải mây sin.

- **Bụi lơ lửng trong nhà** (lượt 28): trong-nha/ đại điện/ hang/ kho/ phòng tự có ~100 hạt bụi li ti (đêm 60, mờ hơn) trôi chậm, lấp lánh ấm, neo lưới thế giới (không trượt theo máy). Chỉnh `"bui_bay": {"n": 200, "mau": [r,g,b]}`, tắt `false`; bật ngoài trời: `"bui_bay": {}`.
- **Rải chi tiết mặt đất** (lượt 12, `engine/moitruong.js`): cảnh ngoài trời (hnp-khu, chinh-vien, vườn thuốc, làng, bãi khảo hạch, chợ, đường núi…) tự rải đám cỏ lún phún, sỏi, lá khô, mảng đất loang quanh nhân vật (bán kính 14 m); chỉ trên mặt đất trống (tránh lối đá, đồ vật, chân người). Chỉnh `"rai_dat": {"r": 14, "co": 1, "soi": 1, "la": 1, "loang": 1, "mau_co": [r,g,b], "tam": [x,z]}`; tắt `"rai_dat": false`; bật cho bối cảnh khác: `"rai_dat": {}`.

### Shot mẫu chuẩn — `shot/mau-chuan/` (MỐC CHẤT LƯỢNG MỚI)
`m01` toàn cảnh núi tiên (cẩu máy + tiền cảnh + góc thấp + cận xoá phông) · `m02` đối thoại OTS chiều tà · `m03` cận mặt đêm trăng · `m04` khối pháp thuật.
Sinh lại: `python shot/mau-chuan/_viet.py && python giong.py mau-chuan`; Mac: `node dung_tap.mjs mau-chuan --w 854 --h 480` (nháp) → xem → `--w 1920 --h 1080`.

### Mac 02/01/2027
- Bối cảnh `ban-do` (bản đồ tranh cổ): `bc {diem:[[tên,x,y,cỡ],[…]], tu, lau}` — vệt son chạy từ điểm đầu tới điểm cuối; máy nhìn mặt phẳng z=0 (16×9 m), vd vi [0,0,8].
- `vach-reu`: lá thường xuân thật, miệng hang méo viền đá; `chong: t` = đá bay tới bít cửa hang (dẫn lực thuật), để nhân vật ở (0,-4.2).
- `rong-tim` nay là rồng có hình khối (thân vảy, đầu sừng, chân vuốt); `nui-den` `lua:t` có dung nham + lửa bọc + hắt đỏ.
- `vat-bay` thêm `den` (giờ biến mất); `vet-sang` thiếu `den` mặc định tu+1,6.
- Sân `tam_hop`: trống trong x −8…8, z 0,6…3,0 — dãy nhà đông choán x 4,5…7,5, z −3,4…0,6: đừng đặt người/máy vào đó. `duong-nui`: mặt đường ở |z|<1,4, đi chéo ra ngoài sẽ lún.
- `khoi` nhận `tu`/`den` (giờ bắt đầu/thôi bốc) — trước đây khói luôn có từ đầu shot.
- `vat` `lo-suoi` nay có ngọn lửa toon thật (`luaChay`: `to` cao lửa, `sang` độ hắt). Trại `quan-dao` `trai:true` ban đêm: lửa là nguồn sáng chính trên mặt, trăng tự yếu đi.
- `hoa-cau` nay là cầu lửa có thân (lõi vàng, lưỡi lửa cuộn, đuôi khi bay). `may-den` {vi,r,tu,lau,tu_vi}: mây đen kéo tới che trời. `suong-mau` dày hơn.
- Vật mới: `nhan-sam`, `hop-sam` (hộp gấm mở nắp, xoay y=180° so với mặt người cầm để nắp nằm phía trong), `dau-toc`. `quan-dao` `cayTo:[x,z]`: cây lớn có cành ngồi được tại [x−1.6, 3.2, z−0.62].
- Trại `quan-dao`: thùng xe r=5 ở góc 0,36,72…: đứng trong r<4,2 hoặc đi qua khe 18°,54°,198°… kẻo lọt vào/đứng trên thùng xe. Danh sách `hu` dùng chung (LUA…): đừng `+=`, phải tạo list mới.
- **Pháp bảo tập 35 làm lại (Mac 02/01/2027)**: `phi-kiem-la` là kiếm có lưỡi/chuôi thật, thêm `mui:[x,y,z]` (mũi luôn chỉ điểm đó), `hu_toi` (hư ảnh đỏ bay tới điểm), `sang`; `tien-xa` có đầu rắn + đốt khớp đồng (`n`, `to`); `khien-sang` lưới lục giác + vết nứt mạng nhện (`nut`, `va`, `dap`); `ngoc-phu-9` chín chữ vàng + lồng sét, thêm `ngang` (độ, để hàng chữ song song khung hình), `cach`, `con` (số chữ còn hiện), `ve3` (ba chữ bay về). `ban-tay-khi` thêm `dich_vi:[x,y,z]` nắm vật giữa không trung. `vo-kiem` miệng vỏ ở −z. Đèn pháp bảo phải đặt cách vật ≥0,6 m kẻo cháy trắng.
- **Thêm ở tập 36 (Mac)**: hiệu ứng `chay-tan` {nv, tu, chay, den, to}: lửa toon trùm người rồi tan thành tro. Giờ `rang-dong` (trời tím hồng). `dinh-nui` `bc.dep:true`: tùng ở mép, cỏ, tảng đá ngồi thứ hai (0.25, 1.3). Người NGỒI cầm đồ: `handR [-0.2, 0.64, 0.28]` (cao hơn 0.8 là tay giơ ngang che mặt).
- `trong-nha` `bc.hien:true` (đi kèm `tuongTruoc`): mặt ngoài khách điếm — dãy phòng cửa giấy, sàn hiên gỗ, mái ngói cột đỏ, đèn lồng, sân lát đá có tường; ban ngày có nắng xiên. Người ngoài cửa đứng ở z≈3.15. (Mac, tập 37)
- **Tập 38 (Mac 02/01/2027)**: `cu-kiem` là kiếm có lưỡi thật + cầu tím + tia sét, chém cắm mũi tại `dich`; `day-lam` là dây leo liền khối có chỉ lam và lá. Bối cảnh `man-hoang`: rừng nhiều lớp, trong rừng chừa lối |z|<5,5 (|x|<16); `ngoai:true` = bìa rừng, cây ở x<−2,5, cát ở x>0. Hành động `dung-kiem` nhận thêm `p` để đổi dáng tay. `trong-nha` nhận `hien:true` (hiên trước cửa).
- **Hết vỡ ô vuông (Mac 02/01/2027)**: `ban-tay-khi` lệch độ sâu lớp lót; mái quán `cho-huyen` là tấm có độ dày, không nhận bóng. Vật mỏng hai mặt đừng dùng `PlaneGeometry` + `DoubleSide` khi nhận bóng: dùng hộp mỏng.
- **Máy lướt (Mac 02/01/2027)**: mỗi mốc trong `may` là một CÚ CẮT; muốn lướt phải ghi `den`. `_mac.py` tập 35 trở đi gọi `shot/luot_may.py` ở cuối để tự nối hai mốc toạ độ thành lướt (cắt thật: hai mốc t và t+0.001).
- **Rừng đêm (Mac 02/01/2027)**: `man-hoang` + gio `trang-dem`/`dem` tự hắt trăng xanh lên đất và thân cây; đừng đẩy `brightness` > 1,25 (cháy mặt). `qua-cau` giờ là viên ngọc khí cuộn, `roi: 2` = rọi sáng quanh nó. `kim-giao` nhận `mau:[r,g,b]`.
- **Người xoay giữa góc máy (Mac 02/01/2027)**: máy `vi:{nv,goc,xa}` không còn quét vòng theo mặt khi người quay lưng/ lùi; nó giữ hướng người đứng lâu nhất (`theo_mat:true` = bám mặt như cũ). Bước giật lùi: `hd:'di', lui:true`.
- **Hốc cây + hồn phách (Mac 02/01/2027, tập 40)**: bối cảnh `hoc-cay` (lòng cổ thụ, cửa trăng ở +x, nấm sáng; máy quay đứng phía −x). `man-hoang` thêm `bc:{co_thu:[x,z,r], hoc:giây, hoc_huong:độ}` = cây khổng lồ có cửa hốc. Nhân vật `hon:[r,g,b]` (+ `hon_mo` 0..1) = hồn/ nguyên anh trong mờ tự sáng, dùng kèm `co`. `phap-tran` có `sang` (trận to > 8 m để 0.3, không thì cháy trắng). `bui-no` có `gio` (người đứng giữa bụi: 0.1).

### CẦM NẮM — `engine/camnam.js` (phim-my-thuat, 02/01/2027)
- `"cam": [["dua", "rightHand"], ["bat", "leftHand"]]` là đủ: mỗi đạo cụ có điểm cầm + hướng chuẩn (bảng `GRIP`), ngón tay tự ôm theo kiểu cầm (`NGON`: nam/ kep/ do/ sach/ om/ ngon/ xach). **Không ghi `pos`/`rot`** cho tay (bị bỏ qua); chỉnh nhỏ `{"lech": [x,y,z], "xoay": độ}`; giữ cách cũ `{"cu": true}`. Gắn vào ngực/ hông/ vai vẫn theo `pos/rot` như cũ.
- Đồ `thang` (bát, chén, bình, hộp, gậy…) luôn thẳng đứng; lòng tay úp → cầm vành. Tẩu: tay gần mặt thì đầu ngậm vào miệng.
- Hai tay: đạo cụ có `hai` (thư, quà, hai-sach, hop-ngoc) → tay kia tự IK tới điểm đó (tắt `{"hai": false}`).
- **`tay_toi`** (IK đưa tay tới đích): trong nhân vật `"tay_toi": [[t0, t1, đích, "R"|"L", cao]]`, đích `[x,y,z]` | `"nv:id:bo"` | `"vat:id:ten"` (đạo cụ người khác đang cầm, vd `"vat:vl:bat"`). Vào/ ra mềm 0,4 s. `nhin` cũng nhận `"vat:id:ten"`.
- Đạo cụ mới: thêm một dòng vào `GRIP` (kiểu, trục y/z theo 'ngon'/'cai'/'long', điểm cầm trong hệ đạo cụ). Thiếu → `KIEM cầm nắm: ... chưa có điểm cầm`.
- Mẫu: `shot/mau-chuan/m05` (bữa cơm: gắp vào bát con, hút tẩu). Lỗi đã soát: `xuat/LOI-CAM-NAM.md`.
- **Đeo lưng** (backlog B2): `cam` đồ dài (`cu-phu`, `vo-kiem`) vào `upperChest`/`chest`/`spine` → engine tự đặt cỡ + vị trí sau lưng (chuôi sau vai phải, thân chéo xuống), bỏ qua pos/rot của shot. Giữ kiểu cũ `{"cu": true}`.
- **Phủ thoại tự động** (backlog B4): mốc máy nào giữ một góc > 8 s trong lúc có thoại → engine chèn góc mỗi ~3,5 s (OTS/ cận người nói/ phản ứng người nghe; giọng không hình → `qua-vai-diem` nhìn vào quầng/ `nguon`, cận nguồn). Tắt shot `"phu_thoai": false`, một mốc `"phu": false`; `"phu_thoai": {"gioi_han": 10, "nguon": [x,y,z]}`. Kiểu máy mới `qua-vai-diem` {nv, diem}.
- **Bàn tay khí** (backlog B11): `ban-tay-khi` chộp xong giữ rõ 2 s rồi mờ; shot nối tiếp đang giữ thì mờ theo cỡ cảnh; ống cổ tay ≤ 1,5 m; che mặt người nói → tự mờ + KIEM. Giữ rõ suốt: `"giu": true`.
- **Chống nạnh** (backlog B6): tối đa 1 người/ shot, người sau tự đổi tư thế; giữ nguyên: `"chong_nanh": "giu"`.
- **Công thức đấu pháp 4 nhịp** (backlog B5, `engine/congthuc.js`): trong shot `"dau": [{"a": "người ra đòn", "b": "người nhận", "tu": 0.5, "mau": "lam", "co": 1, "chieu": "kiem-khi"|"chuong", "lui": 1.3, "chuan_bi": 0.9, "bay": 0.55}]` → engine tự thêm tư thế a (kết ấn → kiếm chỉ → phất tay → thu thế), pháp trận, hào quang, vệt tay, kiếm khí/ chưởng khí, va chạm (loé, sóng méo, đá vụn, bụi), `hk.va` + rung, b bị hất lùi (`bi-day`) + tóc áo bay. Kèm `"may": {"tu_dong": "giao-dau", "nv": [a, b]}` để máy tự cắt theo va chạm. Nhiều đòn: thêm phần tử vào `dau` (tu tăng dần, đổi a/b).
- **Núi xa 3 tầng** (backlog B3): `nuiXa` có < 3 lớp thì tự thêm tầng gần sẫm; hoà sương theo tầng (gần rõ khối, xa nhạt). Tắt thêm tầng: `nuiXa(k, {lop, them_gan: false})`.
- **Quần chúng đa dạng** (backlog B8): 8 mẫu xen kẽ, chiều cao ±5%, 4 màu tóc; đổi bộ mẫu `"quan_chung_mau_nv": ["de-tu-hnp", …]`.
- **Đoàn bay** (backlog B14, `congthuc.js danDoanBay`): nhiều người `dung-kiem` cùng hướng bay → tự dàn đội hình (ngang cách ≥ 1,4 m, lệch cao ±0,6 m, so le, đường bay lệch dần, góc đứng khác nhau). Tắt `"doan_bay": false`.
- **Tách người ngã/ nằm** (backlog B10, `congthuc.js tachNga`): điểm ngã (`bi-day`/`nga` → `den`) hoặc chỗ nằm (`nam`) của hai người cách < 1 m → đẩy người sau ra 1,05 m. Tắt `"tach_nga": false`.

### Biểu cảm trộn, xoắn cổ tay, kiểm tra đỡ báo nhầm (phim-my-thuat 02/01/2027, backlog N3/N4/N5)
- **Biểu cảm trộn** (`BIEUCAM` trong hanhdong.js): dùng tên công thức như biểu cảm chuẩn, số = độ mạnh 0..1, trộn được với nhau/ với chuẩn:
  `"bieucam": [[0, {"dau-don": 1}], [2, {"quyet-tam": 0.8}]]`, hoặc giữ cả shot `"bieucam_co": {"cuoi-khay": 0.8}`.
  Tên: `dau-don, nghien-rang, gian-du, cuoi-khay, kinh-hai, quyet-tam, met-la, nghi-ngo, buon-lang, ngac-nhien, cam-dong, lanh-lung, so-hai, mim-cuoi, khinh-bi, ngu-ngac`.
- **Xoắn cổ tay** (nhanvat.js): 55% góc xoay cổ tay dồn sang cẳng tay → hết "xoắn kẹo" khi ngửa/ úp tay.
- **Kiểm tra** (shot.html): `"sang_toi_da": 6.5` = trần độ sáng mặt (mặc định ban ngày 6,5/ trong nhà-đêm 4,2); "khung trống" không báo khi `"co_y_trong": true` (shot) hoặc `"co_y": true` (mốc máy) hoặc máy nhìn điểm cách mọi nhân vật > 3 m; "người nói mất đầu" không báo khi máy đang quay người khác có đầu trong khung.

### Ngựa + cưỡi ngựa (phim-my-thuat 02/01/2027)
- **Ngựa** (`thuvat.js` `lamNgua`, tự chạy cho mọi `{"loai":"thu","ten":"ngua"}`): mỗi con một màu lông theo vị trí (bảng `LONG_NGUA`: hồng mã, hạt dẻ, ô truy, bạch mã, thanh thông, vàng bờm đen), mặt mượt (hết khối gãy), **yên da + chăn yên màu + viền + đai bụng + dây và bàn đạp**, **dây cương + dây má** theo xương đầu.
  Tuỳ chọn trong mục `hu`: `"long": 0..5` hoặc `[[lông],[cẳng],[bụng],[bờm],[mõm]]` (sRGB), `"chan_yen": [r,g,b]`, `"yen": false` (ngựa trần). Ngựa kéo xe (`xe-ngua`) tự trần, màu theo tên xe; `"long"` trong mục xe cũng dùng được.
- **Cưỡi** (`cuoi-ngua`): yên mặc định 1,47 m (= lưng ngựa 1,42 m; trước 1,12 làm người lún 30 cm vào mình ngựa, chân chạm đất), hông lùi `"lui": 0.3` vào giữa yên, chân xỏ bàn đạp, tay cầm cương thấp, khuỷu gập. Cương tự nối vào đúng bàn tay người cưỡi đứng gần gốc ngựa nhất.
- **Máy** (`mayquay.js`): trung/ cận/ đặc tả người đang cưỡi ngựa tự xoay ra ≥ 62° so với hướng ngựa + nâng 0,12 m → đầu cổ ngựa không che nửa khung. Tắt: `"ne_ngua": false` trong mốc máy.

### Trại + đêm ngoài trời (phim-my-thuat 02/01/2027, backlog N12/N13)
- `engine/trai.js`: `leuVai(s, [x,0,z], gocY, {mau, dai, rong, cao, hat})` lều vải mái chữ A (cột, xà nóc, mái võng, vách sau, cửa vén hai vạt, dây néo + cọc; cửa theo +x cục bộ) · `xeTieu(s, [x,0,z], gocY, {bat, co, hat, cang, cang_dai})` xe tiêu gỗ 2 bánh nan (thành ván, càng chống đất, hàng phủ bạt buộc dây, cờ tiêu tam giác). Bối cảnh `quan-dao` + `"bc": {"trai": true}` tự dùng.
- Tấm vải mỏng hai mặt: **không bật viền mực** (`outline: false`) — vỏ ngược dẫm độ sâu với mặt → mảng đen loang.
- Đêm (`gio` chứa "dem"): `nuiXa` tự tối núi thành bóng + viền trăng sống núi (tắt `nuiXa(k, {dem: false})`); hậu kỳ thêm **viền trăng** fresnel lạnh cho vật tĩnh mặt đứng — chỉnh `"dienanh": {"vien_trang": 0.5}` (0 = tắt; ban ngày cũng bật được nếu cần viền).
- Ngựa đi theo `duong`: clip + nhịp tự theo tốc độ (đứng < 0,05 m/s, đi ≤ 3,2 m/s nhịp = tốc/1,5, trên đó phi). Giữ lịch tay: `"tu_dong": false`.

### Tán cây lá rộng liền khối (phim-my-thuat 02/01/2027)
- `cay()` (boicanh.js) — dùng ở mọi bối cảnh ngoài trời: cụm lá `cumLa` trước bị vỡ thành mảnh tam giác vụn (lưới icosa của three không chia sẻ đỉnh + nhiễu theo chỉ số đỉnh → mỗi tam giác lệch riêng). Nay gộp đỉnh (`mergeVertices`) rồi nhiễu theo vị trí → cụm lá liền, pháp tuyến mượt, viền mực liền nét. Cùng số tam giác như cũ.
- Luật chung: **muốn làm méo khối đa diện (Icosahedron/Dodecahedron/Octahedron) thì nhiễu theo vị trí, không theo chỉ số đỉnh**; cần mượt thì `mergeVertices` trước.
- `vo-kiem` (hieuung.js doVat, phim-my-thuat 02/01/2027): vỏ kiếm dẹt thật — mặt cắt thoi 5,4×2,4 cm thon 28% về mũi, sơn mài đen đỏ, miệng vỏ đồng (−z), 2 đai + khoen treo (cạnh +y), đầu bịt đồng tròn; dài 0,7 m, trục/ gốc như cũ nên vị trí đeo lưng (DEO) và cầm tay không đổi.

### Trời ban ngày giữ màu (phim-my-thuat 02/01/2027)
- Hậu kỳ `"troi_giu"` (dienanh): pixel trời (độ sâu vô cực) được nén điểm sáng + trả lại độ bão hoà trước tone mapping → phơi sáng theo mặt không còn làm trời cháy xám trắng. Mặc định 0,6 ban ngày/ chiều; 0 cho đêm, hang, trong nhà. Shot chỉnh: `"dienanh": {"troi_giu": 0.3}` (nhạt hơn) … `1.2` (xanh đậm).
- Shader trời (`troi`, boicanh.js): dải chân trời pha 32% màu giữa (bớt trắng), mây tích xuống tận chân trời.
- `manSuong` (màn sương 140 m khi đứng trên cao): dải mờ hẹp lại — ngang tầm mắt ~28% (trước ~55%), trên chân trời ~1° trong hẳn.

## ĐỘNG TÁC CLIP (phim-my-thuat 02/01/2027) — `engine/dongtac.js`, `engine/quaivat.js`
Nguồn: kho OpenGame Game Character Database (168 clip xương Mixamo + mô hình rig Mixamo). **Giấy phép cấm phân phối lại**: tệp chỉ nằm ở `thu-3d/tai-ve/opengame/` (đã chặn .gitignore), không commit/ Releases/ Telegram; repo chỉ có code + danh sách id (`thu-3d/opengame_ds.json`). Máy render tự tải: `node opengame_tai.mjs` (97 clip, ~10 MB) và `node opengame_tai.mjs --nv` (mô hình quái, 4 × ~11 MB).
- **Retarget** (dongtac.js): quaternion xương Mixamo → xương VRM humanoid chuẩn hoá (q' = quayCha_nghỉ · q · quayXương_nghỉ⁻¹, cách three-vrm); chồng lên tư thế engine cuối `datTuThe` với trọng số + mặt nạ:
  đầu/ cổ lấy 35% (giữ hướng nhìn); **tay đang cầm đồ (camnam) hoặc đang với tới vật (tay isWorld) giữ tay engine**; hông lấy nhịp lên xuống theo chiều cao hông nhân vật, trôi ngang bỏ (gốc do engine dẫn) trừ `dich: true`; chân thu sải `buoc` (áo dài — sải rộng xé vạt áo).
  Trộn clip ↔ clip/ động tác cũ tính thẳng từ dòng thời gian hành động (`tron`, mặc định 0,35 s) → render chia đoạn không giật. **Không có tệp clip → engine dùng động tác tự viết như cũ.**
- **Tự thay (không cần sửa shot)**: `dung` (tay buông/ không đang nói: cả người; tay sau/ khoanh/ cầm…: thân + chân, tay giữ engine) → thở/ đứng thường/ đứng yên theo nhân vật (`"buon": true` → sad_idle; `"cho": "ngo-quanh"` chọn clip đứng khác; `"tu_dong_tac": false` tắt);
  `di` → đi thường (tốc > 1,7 m/s chạy bộ, > 2,4 chạy, > 4,2 chạy nhanh; `lui` đi lùi, `met` đi bị thương, `buon` đi buồn, `rinh` rón rén), nhịp bước theo quãng đường thật (không trượt chân), `buoc` 0,62 (chạy 0,75); công thức `dau` → người ra chiêu dùng clip chưởng (kiếm khí: 1 tay, chưởng: 2 tay).
  Tắt cả shot: `"dong_tac": false`; tắt một người: `"dong_tac": false` trong nv.
- **Gọi tay**: trong mục hd bất kỳ `"clip": "cui-chao"` hoặc `{"id": "chuong", "tu": 0.5, "toc": 1, "w": 1, "bo": "than"|"toan"|"tren"|"duoi", "tay": true, "giu_tay": ["R"], "dich": false, "lap": false}` — `tu` giây bắt đầu trong clip, `bo: 'toan'` lấy cả đầu (cúi chào sâu), `tren` chỉ nửa trên (vd vừa đi vừa chỉ tay).
- **Bảng tên** (`CLIP_TEN`, dùng tên Việt hoặc id kho) ↔ hành động engine nên dùng:
  | nhóm | tên → clip | thay/ bổ cho hành động engine |
  |---|---|---|
  | đứng | tho, dung-yen, dung-thuong, ngo-quanh, buon, chan, vui, cho-chien, thu-the, phap-the, thang, thua | `dung` (tự động) |
  | đi/ chạy | di, chay, chay-nhanh, chay-cham, chay-bo, rinh, lui, chay-lui, di-thuong, di-buon, di-hung | `di` (tự động) |
  | cử chỉ | cui-chao (cúi nhẹ ~20° — chào tiên hiệp sâu vẫn dùng tay `om-quyen`), cam-on, vay-tay, chi-tay, gian, quat, gam, khieu-khich, nhun-vai, gat-dau, vang, xua-tay, cuoi-lon, khoc, that-vong, vo-tay, reo, hao-hung | `dung` + `clip` (thay `cuoi-lon`, tay `chi`, `vay`, nói có cử chỉ) |
  | kiếm | chem-vao, chem-ra, kiem-lien-hoan, dam-kiem, dai-kiem, bo-kiem, xoay-chem, nhay-chem, van-khi-kiem, dam-dao-gam | đánh kiếm (trước: tay `vung-tay`) |
  | quyền cước | dam, dam-thang, lien-quyen, cui-cho, da, da-vong, toan-phong-cuoc, phi-cuoc, lon-da, do-don, lon-dam | giao đấu tay không |
  | nhảy/ né | nhay, nhay-da, nhay-danh, nhay-lui, lon-nguoc, lon-xuoi, ne-tren-khong, ne-xoay, roi-tu-do, tiep-dat, roi-lan, lan-tron | `nhay`, `roi`, `nhay-xuong` (dùng `dich` cho clip có di chuyển) |
  | pháp thuật | cau-lua, niem-chu, tri-thuong, trieu-hoi, thi-phap, chieu-len, chuong, quet-chieu, song-chuong, dap-dat, phong-tia | kết ấn/ tung chiêu (tay `ket-an`, `vung-tay`), công thức `dau` (tự động) |
  | trúng đòn/ ngã | trung-don, trung-bung, quy-nga, dau-don, chet-dung, nga-ngua, nga-sap, ngat, bi-danh-nga, nga-dap, dung-day, giay-chet | `bi-day`, `nga`, `nam-ngat` (ghép: `dung` + clip `dich: true`) |
  Không có trong kho: ngồi, quỳ, tọa thiền, nằm, leo, cưỡi, ngự kiếm → giữ động tác engine (`ngoi`, `quy`, `toa-thien`, `nam`, `leo`, `cuoi-ngua`, `dung-kiem`).
- **Quái/ yêu thú** (quaivat.js): `{"loai": "quai", "ma": id, "vi": [x,0,z], "huong": độ, "cao": m, "mau": [r,g,b] nhân màu, "mat": 0xff3010 mắt rực, "sung": true, "dong_tac": [[t, "gam"], [t2, "chuong", {"lap": false}]], "duong": [[t,x,z]…]}` — vật liệu đổi sang toon + viền mực, chạy thẳng clip kho (cùng xương Mixamo). Mẫu đã chọn cho phim-3d:
  `sorel-spindle-of-quarry` quỷ sừng vảy đá (ma đầu/ yêu vương), `istra-oxbow-of-quarry` thú nhân bờm bện (yêu tộc lực sĩ), `istra-rime-of-quarry` quỷ đói da tái (âm hồn/ thi quỷ — Thi Âm Tông), `venn-pebble-of-tideland` tiểu yêu tai thỏ (linh thú nhỏ/ hề). Trong kho còn 38 mẫu cùng 4 dòng (spindle/ oxbow/ rime/ pebble, danh sách trong catalogue) để đổi màu tạo biến thể.

## KIẾN TRÚC TÔNG MÔN (phim-kien-truc 02/01/2027) — `engine/kientruc.js`
Quy tắc tỉ lệ/ màu: `.claude/skills/phim-3d/kien-truc.md`. Import: `import * as KT from './kientruc.js'` (boicanh.js, boicanh2.js đã có). Mặt tiền nhìn +z, xoay `huong` (độ). Chung: `ngoi` `luc|vang|lam|xam|do|den`, `cu` 0..1, `reu` 0..1, `xa:true` bản nhẹ hậu cảnh.
| Hàm | Dùng |
|---|---|
| `KT.dien(p, {vi, huong, gian 3/5/7/9, rg, sau, cot, nen, bac, kep, kieu 'hiet'/'vu', ngoi, bien '正殿', mo, sang, den})` | điện: nền tu di + lan can bạch ngọc + bậc (ngự đạo khi rộng > 20 m), cột son, xà thái hoạ, đấu củng, cửa chấn song, biển, mái đuôi yến (kép). `nen: 0` = không nền (giữ cao độ sân cũ) |
| `KT.phong(p, {vi, huong, w, d, h, nen 0.45, ngoi 'xam', cuaSo, cua, mo, sangDen, hien})` | dãy phòng đệ tử/ nhà phụ tông môn (thay `nha()` vách đất; cùng chỗ đứng: nền lấn 0,45 m như cũ) |
| `KT.lauCac` `KT.thap` `KT.dinh` `KT.baiLau({gian 1/3, rong, cao, chu, da})` `KT.hanhLang(p, [[x,z]…])` `KT.cauVom(p, a, b)` | lầu nhiều tầng, tháp bát giác, đình, sơn môn, hành lang, cầu vòm |
| `KT.maiCong(p, {w, d, h, kieu 'hiet'/'vu'/'vanh', over, lift, sweep})` `KT.maiChop(p, {r, h, n})` | mái riêng (vd mũ tường: `kieu 'hiet', d 0.6, h 0.35, sweep 0, khongXiVan`) |
| `KT.nenDai` `KT.lanCan(p, [[x,y,z]…])` `KT.bacDa(p, a, b, {rong, nguDao})` `KT.luHuong` `KT.denDa` `KT.coPhuon` `KT.bienHieu(p, '雜務處', pos, {w, h, rot})` `KT.texLat(mau, rep)` | nền, lan can, bậc, đồ sân, biển chữ Hán, đá lát |
| `KT.quanTheNui(k, {vi, huong, cao, tang, ten, sonMon, ngoi, ngoiDinh, suong})` | hậu cảnh hùng vĩ: núi + 5 tầng đài (điện/ lầu, nhà hai bên, bậc), điện vàng đỉnh, tháp, đình, sơn môn, thác, mây quấn. Mặt tiền nhìn +z local; đặt 150–200 m; `suong` 0..1 tự pha màu trời (không phụ thuộc sương cảnh, `KT.phoiCanhXa`) |
Đã lắp: `hnp-khu` (phòng tông môn + biển 雜務處 + núi chính phía bắc +x), `chinh-vien` (tường trắng mũ lưu ly xanh, môn lâu, chính điện 5 gian mái kép 正殿, núi sau), `thuong-tung` (Hằng Nhạc phong ở −x qua biển mây), `bai-khao-hach` (điện vàng đỉnh + tháp, lầu/ đình dọc bậc xoắn, sơn môn 恒岳派 chân bậc), `bac-da` (cổng đá + điện sân đỉnh + lan can + núi), `kiem-linh-cac` (nhà thường ngói xám + biển 劍靈閣), `cong-nui` (sơn môn), `vuon-thuoc` (gian nhà Tôn trưởng lão). Bàn thử: bối cảnh `kt-mau` (`shot/_kt/kt1.json`).
- **Lượt 2 (phim-kien-truc 02/01/2027):** nội thất điện `KT.texTaoTinh` (trần tảo tỉnh), `KT.texBichHoa` (bích hoạ sơn thuỷ), `KT.tuongTienHien(p, pos, {rot, co, seed, mau, haoQuang})`, `KT.cotDien(p, pos, h, r, {rong})` (cột son đai vàng, rồng quấn), `KT.gheTL(p, pos, rot, {vua, ban})` (ghế trưởng lão/ ngai chưởng môn), `KT.denDong`. Phế tích: `KT.nhaDo(p, {vi, huong, w, d, h, seed, reu, mai, xa})` (nền nứt, cột gãy/ đổ, tường gạch răng cưa, mái sập nghiêng, ngói vỡ, dây leo), `KT.tuongThanhDo(p, [x,z], [x,z], {cao})`, `KT.thap({gay:true})` (gãy ngọn).
- **Lượt 3 (phim-kien-truc 02/01/2027):** `KT.suTuDa(p, pos, {rot, co, cai})` (sư tử đá canh cổng: bệ, bờm xoăn, tú cầu/ sư tử con). `dai-trach`: nhà chính Vương gia = `KT.dien` 5 gian ngói xám biển 王府 (đêm tự sáng cửa + đèn lồng), hành lang tường vôi chân gạch mái cong, cổng tường vôi mũ ngói + biển 王府 + sư tử đá. `nha-vuong` `bc.tam_hop` (sau 5 năm): nhà chính/ bếp/ dãy đông thành nhà ngói `KT.phong`. `trung-tam`, `ho-to-ong`: 2/3–3/4 khối đá thành `KT.nhaDo` (điện lớn sập + nhà đổ), chân trời trung tâm có tường thành đổ + tháp gãy.
- **Lượt 4 (phim-kien-truc 02/01/2027):** `KT.matVach(dai)` (vách khung gỗ tường vôi: xà/ cột gỗ thẫm chia ô, chân ván 0,8 m), `KT.cotPhong(p, pos)`. `trong-nha`: có `cuaSang` (phòng tông môn/ khách điếm T6+) → vách khung gỗ + cột góc thật; không có (nhà làng T1–5) → giữ vách đất; ép bằng `bc.vach: 'go' | 'dat'`. `hien` (khách điếm T37): vách hiên khung gỗ, tường sân vôi chân gạch mũ ngói.
- **Lượt 5 (phim-kien-truc 02/01/2027) — bối cảnh mới cho T51–56** (`engine/boicanh3.js`, ảnh `xuat/anh-thu/KT-moi-T51-56.jpg`): `tran-vuong` B82 trấn + đại trạch tổ Vương gia — phố chính dọc x, mặt đường |z| < 3; cổng đại trạch (0, 0, −6) bài lâu 王府 + sư tử đá; sân z −7…−15; từ đường mái kép 王氏宗祠 z −22,5 (bậc tới z −16,4); hai dãy ngang x ±10,5; xưởng mộc (−24, 4,2) (26, 4,2); dãy tiệm có biển dọc 王記木坊…; trả về `cong`, `duong`, `san`. `bc.phe`: đại trạch thành phế tích + bụi khói (T52 sau cú giậm chân). `bc.bien`: trấn biên thuỳ phía bắc (T51–52: không đại trạch, ngói đen cũ, cờ bạc màu). Đêm tự thắp đèn lồng. `thach-phu` B83 thạch phủ vách cốc — phòng đá 7×5 cao 3 (`bc.lon` 10×7 cao 4), cửa 1,6×2,2 ở +z, giường đá, bàn + đôn đá, hai hốc vách; `bc.dom` số đốm xanh lơ lửng (hạt gạo), `bc.bang` hang cũ phủ băng; trả về `cua`, `giuong`, `ban`. `tang-kinh` tàng kinh các cổ (T53 minh hoạ) — lầu sách cao 11 m, 12 kệ 6 tầng + kệ lớn vách sau, hành lang tầng hai có lan can, thang, tia nắng cửa sổ cao; kệ gần trống, còn cuốn "極" ở (−6,3; 3,3; −11) (6,3; 6,2; −3); `bc.day` kệ đầy.
- **Lượt 6 (phim-kien-truc 02/01/2027):** `KT.nuiDa(p, pos, {r, h, seed, mau, co, n, tung, xa})` núi đá tiên sơn (kiểu Hoàng Sơn/ Trương Gia Giới): 3–7 cột đá dựng sát nhau, khe nứt dọc, vân tầng ngang, chân loe, đỉnh phủ cỏ; `tung: n` trả `userData.tung` [[x,y,z,cỡ]…] để đặt `tungDep` trên đỉnh. Thay núi chóp hình nón (lathe) ở `dinh-nui` (núi xa + 8 đỉnh nhô khỏi mây, có tùng) và `bac-da` (đỉnh phía vực). Dùng cho mọi bối cảnh núi mới thay `LatheGeometry`.
- **Lượt 7 (phim-kien-truc 02/01/2027) — V11 bước 4 texture CC0:** `thu-3d/tai-ve/tex/` (ambientCG, 1,8 MB, giấy phép GIAY-PHEP.md). Vật liệu kiến trúc (`KT.mT(mau, 'go'|'da'|'vo'|'gach'|'nui')`, ngói) chuyển sang **MeshStandard nhám bán tả thực** + ảnh màu/ normal thật: tường vôi/ son, nền/ bậc/ lan can bạch ngọc, sân lát sáng (`texLat` màu sáng → đá phiến thật), chân gạch, gạch phế tích, thớ gỗ cột, vân đá núi; ngói giữ màu men vẽ tay + gờ ngói normal CC0 (lưu ly có ánh men). `shot.html` chờ `choTex()` trước `window.ready` (tất định). So sánh: URL `&kt_tex=0` (tắt texture) hoặc `&kt_toon=1` (giữ toon 3 bậc). Ảnh `xuat/anh-thu/KT-V11-texture-truoc-sau.jpg`.
- **Lượt 8 (phim-kien-truc 02/01/2027):** `thong-thien` (B77, review v18): tháp Thông Thiên = `KT.thap` bát giác 9 tầng đá (tường có vân `mT 'da'`), mái cong ngói vàng từng tầng, hồ lô đỉnh, nền lan can; cao ~70 m, cửa gỗ cũ giữ nguyên (z 4,35), `CHOP` không đổi. Mặt dưới mái (mọi `maiCong`/ `maiChop`) đổi rui son sẫm — nhìn ngược lên không còn đen kịt.
- **Lượt 9 (phim-kien-truc 02/01/2027, review v19 "núi, đá vẫn khối"):** `chatlieu.daMat` (đá dùng chung: vách, tảng `daKhoi`, bậc đá, nền đá…) giữ ảnh màu vân canvas của từng cảnh + **normal đá thật CC0** (`KT.matDaThat`), đổ bóng bán tả thực; `?kt_tex=0`/ `?kt_toon=1` trả như cũ. Hang có vật liệu riêng không đổi. `bai-khao-hach`: núi chính giữ dáng (bậc xoắn bám theo) + vân đá, 3 núi phụ → `KT.nuiDa`; `vach-vuc`: 6 đỉnh xa → `KT.nuiDa`. Ảnh `xuat/anh-thu/KT-da-that-T3-s01.jpg`.
- **Lượt 10 (phim-kien-truc 02/01/2027, KINH-NGHIEM-TAP-49 K4):** `thuong-tung`: thạch đài = `KT.nenDai` tu di + mặt lát đá phiến CC0 + 4 dãy `KT.bacDa` + lan can bạch ngọc chừa 4 lối; 8 bia bạch ngọc có vân đá (`KT.mT 'da'`), bệ, mũ bia đầu tròn, khung viền nổi quanh mặt chữ (con của mesh bia → `ngoc_vo` ẩn cả bia, `ngoc_sang` vẫn chạy). Chỗ đứng/ mặt đài cao 0,6 như cũ. K1 (vách hang Thi Âm): thử đá CC0 có normal → mặt trong vòm (BackSide) + thạch nhũ tối đen, cột đá ám màu rêu mất tông lam tím → **đã trả lại**; lỗ khí vách tu luyện thất là chi tiết truyện (Mac đã vẽ lại), cần cách khác (normal trên toon hoặc đèn hắt vách).
- **Lượt 11 (phim-kien-truc 02/01/2027, KINH-NGHIEM-TAP-52 K11):** `KT.phoXa(k, {tam, r0, r1, n, ngoi, boQua: [[độ từ, độ đến]], thap, khoi, cay: (g, x, z, cỡ, seed) => …, seed})` — vành phố xa quanh tâm: nhà ngói/ lầu hai tầng (bản nhẹ), cây (bối cảnh truyền hàm cây), một tháp, khói bếp, pha màu trời. Đã lắp: `dai-trach` (r 20–60, quanh đại trạch Vương gia), `cho-huyen` (r 30–72; `bc.cong` Đằng gia thành chừa ±60° phía ngoài tường +x), `tran-vuong` (r 48–85). Hết "đồng trống tới chân trời" sau tường trấn/ thành.
- **Lượt 12 (phim-kien-truc 02/01/2027):** `tang-kinh` thêm `bc.an` (án thư gỗ giữa lối ở (0, 0, −1), mặt bàn y 1,1 — đạo cụ đặt y ≈ 1,2; đèn dầu nhỏ có lửa) + đèn lồng ấm khi `gio` đêm/ chạng vạng. T53 s12 (minh hoạ "kho kinh siêu đại phái còn vài cuốn") chuyển từ `dai-dien` sang `tang-kinh` (sửa cả `shot/tap-53/_viet.py`).
- **Lượt 13 (phim-kien-truc 02/01/2027) — bối cảnh mới T57–60** (ảnh `xuat/anh-thu/KT-moi-T57-60.jpg`): `ngoai-coc` B86 ngoài Quyết Minh cốc — miệng cốc ở −z: hai núi đá tâm x ±19 z −42 kẹp lối nhỏ lát đá |x| < 2,7 (z −19…−61), **trận bát giác khắc đá** tâm (0, 0,05, −62) r 7, `bc.tran: [[t, mức 0..1]…]` sáng dần (ánh lục ngọc, hạt bay, đèn); đồi thấp trống cho người z −18…18 |x| < 30; **thị trấn giao dịch** z 28…60 (phố |x| < 3 trống, sạp gỗ mái vải bày quặng sáng/ bình đan/ pháp bảo, lều, cờ hiệu 玄道 天道 合歡 無風 縹緲 滕, nhà gỗ sau), `bc.pho: false` bỏ thị trấn; vành núi hồ lô sương phủ sau miệng (tâm z −100, −165). Trả `tran`, `loi`, `doi`, `pho`. `huyen-dao` Huyền Đạo Tông — sân lát đá |x| < 14 z −9…12, đại điện mái kép ngói lam 玄道殿 (bậc tới z ≈ −9,6, nền 2 m), hai dãy phòng ngói lam x ±17,5, lư hương, đèn đá, cờ lam, sơn môn 玄道宗 z 14, quần thể núi ngói lam; trả `dien`, `san`, `cong`. `dai-dien` nhận `bc.bien` (vd '玄道殿') làm đại điện Huyền Đạo Tông bên trong. Phòng Liễu Mi: `trong-nha` có `cuaSang` (vách khung gỗ) giờ đêm.
- **Lượt 14 (phim-kien-truc 02/01/2027, K1):** `hang-thi-am` kieu `bang` (tu luyện thất): vòm vách dùng `KT.matDaThat(lo, 6, {side: BackSide})` — giữ ảnh màu của Mac, thêm gờ đá normal CC0, bán tả thực; cụm lỗ khí 46 → 20. Bài học: **không chèn chú thích `//` giữa dòng code nối tiếp** — nó nuốt phần sau (lần trước mất `s.add(vom)` → vách đen, tưởng do vật liệu).
- **Lượt 16 (phim-kien-truc 02/01/2027):** `trong-nha` biến thể thứ tư `bc.khue` (true hoặc mã màu lụa) = khuê phòng nữ tu (`KT.khuePhong`): giường màn lụa 4 cột (rèm trước vén hai bên), bàn trang điểm gương đồng dưới bức thư pháp (1,0; −2,15), án thấp + đàn tranh trên chiếu, bình hoa mai góc (2,15; −2,15), rèm cửa sổ vách +x, đèn lồng giấy góc (−1,9; 1,4). Dùng cho T60 phòng Liễu Mi (ví dụ `shot/_kt/q1.json`: đêm, `cuaSang '#c9d6f0'`, `den: false`).
- **Lượt 17 (phim-kien-truc 02/01/2027, K13 minh hoạ lời dẫn):** `co-dien` quảng trường cổ thượng cổ — lối đá trục −z, hai hàng 7 tượng cổ nhân khổng lồ (~20 m) tâm x ±18, cột x ±9,5, đài tế + lư đồng (0; 1,5; −40), cổng đá 太古 z −100, núi đá xa; `bc.sang` (0..1) tượng toả hào quang, `bc.do` đổ nát (tượng nghiêng, cột đổ); người đứng quanh (0, 0, 8); giờ hợp hoang-hon/ chieu/ trang-dem. `vuc-ngoai` vực ngoại chiến trường — đảo chính dưới chân (0, 0, 0) r 9,5, 26 đảo đá lơ lửng, khe nứt tím rạch trời (`bc.nut`), cương phong (`bc.gio`), kiếm khổng lồ gãy cắm đảo (−34, ·, −52), mảnh vỡ trôi; giờ hợp dem/ trang-dem. Dùng thay khoảng không đen + bokeh cho đoạn giảng lịch sử/ truyền thuyết.
- **Lượt 18 (phim-kien-truc 02/01/2027) — bối cảnh cho tập viết lại 25c–28** (ảnh `xuat/anh-thu/KT-moi-T25c-T28.jpg`): `dan-phong` B42 đan phòng trong — lò đan đồng khổng lồ (0, 0, −1) lửa hắt đáy + khói (`bc.lua`, `bc.khoi`), tủ thuốc trăm ngăn vách sau, giá dược liệu + chum, thảo dược treo xà, bồ đoàn (0; 0,12; 2), phòng x ±6 z −5…5 cửa +z. `noi-dien` B47n nội điện — ghế chủ vị trên ba bậc (0; 0,6; −3,4), bình phong đá khắc mây sau ghế, cột gỗ đỏ sẫm, hai ghế khách x ±3,2, đèn đồng, biển `bc.bien` (mặc định 靜思). `cam-dia` B52c cấm địa — vào từ +z: bãi đá lởm chởm z 20…40 (lối |x| < 2), cổng đá 禁地 z 18, sân đá cổ z −6…14, **Tàng Kinh Các** 3 tầng z −14 (B52t mặt ngoài, bậc tới z ≈ −7,5), lầu các cổ x ±16, vách núi ôm thung; `bc.ngoai` sương dày. `tang-kinh` (B52t bên trong) thêm `bc.ngoc` (giá đầy ngọc giản thay sách) + `bc.lo` (số ngọc giản lơ lửng xoay vòng toả sáng ở tầng hai, mặc định 12).
- **Lượt 19 (phim-kien-truc 02/01/2027):** `vuon-thuoc` (B34) thêm `bc.banDa` (true → (5,1; 0,8) hoặc [x, z]): bàn đá tròn + hai ghế đá (z ±0,85) + ấm chén sứ trắng — cho T26/ T27 bản viết lại; mặc định tắt nên shot cũ không đổi chỗ. Cổng tre mái ngói lưu ly thư viện; giờ chạng vạng/ hoàng hôn/ đêm tự treo 2 đèn lồng hiên nhà Tôn (3,6 / 5,4; −4,95). Trả thêm `banDa`.
- **Lượt 20 (phim-kien-truc 02/01/2027) — tập viết lại T22, T30** (ảnh `xuat/anh-thu/KT-moi-T22-T30.jpg`): `khach-phong` B51 khách phòng Huyền Đạo Tông ở Hằng Nhạc — sân lát |x| < 9 z −4…8 trống cho đám đông vây vòng, dãy phòng khách ngói lục z −10 (biển 賓館) + hai dãy ngang x ±12,5, ba dây đèn lồng giăng ngang sân (đêm tự sáng), bức vách đơn (0, 0, 10) — `bc.no` vết nổ nứt mạng nhện cháy đen, bãi thử bom hố cháy z 12…20, núi Hằng Nhạc xa; trả `san`, `vach`, `phong`. `tuong-xa` B54c Tượng Xà sơn (ngoài) — hoang mạc gợn cát, núi trọc xám nâu khổng lồ −z, cổng môn phủ đá thô 象蛇 + bậc, cửa tối (0, 0, −13), gió cát; trả `cua`, `tam`. `thach-phu` thêm `bc.tho` (vách đá thô không rêu, lồi lõm mạnh hơn) + `bc.cuaTren` (cửa sáng trên vách trái, tia nắng xiên) — dùng cho mật thất/ thạch thất Tượng Xà sơn; trần rộng hơn phòng + trụ đá 4 góc (hết lọt trời qua khe nối vách).
- **Lượt 21 (phim-kien-truc 02/01/2027):** `hnp-khu` lối chính (x −26…34, |z| < 1,2) = đá phiến lát CC0 + viền đá bó vỉa hai bên (trước: dải vân canvas nâu); phẳng, không đổi chỗ đứng. Ảnh `xuat/anh-thu/KT-hnp-loi-da.jpg`.
  Bối cảnh `dai-dien` chuyển sang `engine/boicanh3.js` (mặt bằng cũ giữ nguyên: ghế, lư, bậc ngai; thêm thảm đỏ, 12 tượng tiên hiền dọc vách, tượng tổ sư hào quang, bích hoạ + biển 恒岳殿, cột rồng cạnh ngai, trần tảo tỉnh, cửa sổ song + tia nắng (ngày), 8 ghế trưởng lão hai dãy, đèn đồng; `bc.toi` = đêm). `phe-tich`: 3/5 khối đá thành `nhaDo`, chân trời có tường thành đổ + tháp gãy + điện sập. `cho-huyen`: nhà phố ngói/ lầu hai tầng, dãy mái phố phía sau; `bc.cong` (Đằng gia thành) tường đá mũ ngói + lầu canh trên cổng.


## HỆ ĐỒ ĐEO + cầm nắm mốc 4 (phim-my-thuat 02/01/2027, chuẩn khán giả v2) — `engine/deo.js`
- **Điểm gắn chuẩn** (`DIEM`): `hong-trai/ hong-phai` (hông, hơi ra sau — không trùng bàn tay buông), `truoc`, `truoc-trai/ truoc-phai` (thắt lưng trước), `sau`, `sau-trai/ sau-phai`, `lung` (lưng giữa), `nguc`, `nguc-trai/ nguc-phai`, `co` (mặt dây chuyền), `vai-trai/ vai-phai`, `co-tay-trai/ co-tay-phai`, `bui-toc`.
  Vị trí **đo trên mặt áo/ tóc thật của từng nhân vật** (bắn tia từ ngoài vào lúc nạp) → đồ áp sát áo đúng bề dày, không xuyên, tự theo tỉ lệ người (thiếu niên, người to…).
- **Đồ** (`DO_DEO`: chỗ mặc định theo thứ tự ưu tiên, chỗ trùng thì sang chỗ kế): vỏ kiếm hông trái (xiên: miệng vỏ ra trước chếch lên, đuôi chúc sau), hồ lô hông phải, túi trữ vật thắt lưng trước phải, ngọc bội trước trái, lệnh bài/ thẻ bài trước phải, dao găm sau phải, hạt châu (mọi loại) mặt dây trước ngực, bùa vàng giắt ngực trái.
- **Chuyển động**: đồ treo rủ theo trọng lực + con lắc theo gia tốc người (lò xo tắt dần); kiếm hông lắc ít; ngồi/ quỳ (đùi gập > 0,9 rad) → đồ hông xoay theo đùi (kiếm nằm dọc đùi, không đâm vào ghế).
- **Shot**: nv `"deo": ["vo-kiem", "ho-lo", ["tui", "truoc-trai"], ["ngoc-boi", {"diem": "truoc", "scale": 0.9, "lech": [0.02, -0.01]}]]`. Cách cũ `"cam": [[ten, "hips"|"upperChest"|"spine", {pos}]]` tự chuyển sang hệ mới nếu đồ có trong DO_DEO (giữ đúng pos cũ: `"cu": true`). Vỏ kiếm/ Cự Phú đeo lưng (gắn upperChest) vẫn theo DEO lưng cũ.
- **Rút/ lấy – tra/ cất**: nv `"rut": [[t, "vo-kiem", "R", "kiem-bac"]]` — tay với tới đồ (t − 0,45 s → t, mắt nhìn theo), tới t đồ thứ 4 hiện trong tay (kiếm rút, vỏ ở lại); bỏ ô 4 = chính món đó sang tay (lấy túi, lấy hồ lô uống). `"tra": [[t, ten, "R", khac]]` ngược lại. Cần tay với tới vật bất kỳ: `"tay_toi": [[t0, t1, "deo:ho-lo", "R"]]`.
- **Cầm nắm mốc 4**: tay với tới đồ → **mắt tự nhìn theo đồ** (shot không ghi `nhin`); **đồ nặng** (`NANG` trong camnam.js: thùng 3, bao tải 2,6, đá 4, quan tài nhỏ 3, ghế 2,2, Cự Phú 2,5…) → tay chùng xuống, thân nghiêng đối trọng; ≥ 2,5 và tay kia rảnh → **tay kia đỡ dưới đồ** (tắt: `"do_ho": false`).
- **Kiểm tra tự động**: đồ đeo chạm đất/ chìm ghế, tuột xa điểm gắn > 0,7 m → `KIEM đồ đeo: …`; đồ cầm tay chưa có điểm cầm chuẩn → `KIEM cầm nắm: …` (như cũ). Rà cả loạt: `python thu-3d/ra_do_deo.py 1-36 47` → `xuat/RENDER-LAI-DO-DEO.md`.
- **Danh mục đồ đeo theo truyện** (phim-3d ghi vào `"deo"` của từng shot; không tự thêm để giữ đúng mạch truyện):
  | nhân vật | đồ đeo | từ khi |
  |---|---|---|
  | Vương Lâm | `hat-chau-la` (Thiên Nghịch Châu, mặt dây ngực) | ch.1 (nhặt hạt châu) |
  | Vương Lâm | `tui` túi trữ vật (trước phải); `the-bai` thẻ đệ tử (trước trái) | vào Hằng Nhạc phái (tạp dịch → đệ tử); túi của Tôn Đại Trụ sau ch.30 |
  | Vương Lâm 20t+ | `tui` (**engine tự đeo**, shot không cần ghi; muốn bỏ: `"deo": []`), `hat-chau-la`; `ho-lo` (hồ lô đựng linh dịch) khi truyện có | — |
  | Trương Hổ, đệ tử Hằng Nhạc | `the-bai` (trước phải), `tui` | khi là đệ tử |
  | Tôn Đại Trụ, lão nhân/ thầy thuốc | `ho-lo` (hông phải), `tui` | — |
  | kiếm tu (Bạch Triển, Lữ Tùng, đệ tử Kiếm Linh Các…) | `vo-kiem` hông trái (hoặc lưng: cam upperChest) | — |
  | nhà giàu/ trưởng bối (Vương Trác, Vương Hạo…) | `ngoc-boi` (trước trái) | — |
  | người mang bùa (đạo sĩ, Thi Âm Tông) | `bua-vang` (ngực trái), `lenh-bai` | — |
- Đồ mang lớn: `quan-tai-nho` (cam "spine" cũ hoặc `"deo": ["quan-tai-nho"]`) → đeo lưng bằng hai đai + quai vai, mặt quan tài áp lưng, đỉnh cao hơn đầu ~0,3 m (T47 trước lơ lửng cạnh người). Thêm đồ mang lưng khác: mục DO_DEO với `diem: ['lung']`, `treo` = điểm áp trên mặt đồ, `dai: [y…]` vị trí đai.


## CẢNH ĐÁNH — `engine/trandau.js` + `shot/tran_dau.py` (phim-canh-danh 02/01/2027)
Luật + công thức đầy đủ: `.claude/skills/phim-3d/canh-danh.md`. Trận mới: `S += tran_dau('s30', a=…, b=…, chieu_thuc=…, cuong_do=2, thoi_luong=26, nen=…, cao=…)` → 6 shot (dạo đầu · thăm dò · dồn dập · khựng · đại chiêu · dư âm), `kiem_nhip(S)` phải rỗng. Mẫu: `shot/mau-canh-danh/`.
- **Thời gian**: `"toc_do": [[giây thật, tốc], …]` speed ramp (nội suy); `"hk": {"va": [[giây, mạnh, khung_khựng, kiểu]]}` — khung_khựng 2–4 = hit-stop (cảnh đứng hình tốc 0,03), kiểu `nhe|nang|kiem|no` chọn tiếng va (am_tap). Máy/ hành động/ hiệu ứng chạy thời gian cảnh; phụ đề/ hk/ âm giây thật. Shot không có `toc_do` và va không khựng → giữ cách tính `cham` cũ.
- **Khớp đỉnh đòn clip**: `"clip": {"id": "chem-ra", "khop": 0.45, "tu0": 0, "toc_sau": 0.85, "chuan_bi": 0.7}` → đỉnh đòn (tự dò: lúc xương tay/ chân quay nhanh nhất) rơi đúng `khop` giây sau t0 − tu0; trước đó clip chậm dần (thế chuẩn bị), sau đó quán tính.
- **Đổi màu khung**: `"hk": {"doi_mau": [[tu, den, "#rrggbb", mạnh, "overlay"]]}` (giây thật, vào/ ra 0,25 s).
- **Xung nhịp tim**: `hao-quang` `"xung": bpm`.
- `bi-day` nhận `san` (m): bay lùi rồi đáp xuống sàn cao (đài đấu), không rơi xuống đất.
- Âm: sfx `whoosh` `kiem-rung` `tu-luc` `hut` `song-xung` `da-vo` `tho-doc` `va-nhe|nang|kiem|no`; `am.lang: [[tu, den]]` khoảng lặng (nhạc + nền 8%); nhạc `tran-dao|tran-don|tran-dai|tran-du`.
### V3 bối cảnh: thông + bụi tự nhiên (phim-my-thuat 02/01/2027) — ảnh `xuat/anh-thu/V3-thong-bui-T36.jpg`
- `tangTung` (boicanh.js, mọi cây tùng/ thông `tungDep`): 40 cạnh × 5 tầng, mép xẻ 9–12 chùm kim rủ nhọn, gân kim dọc + lốm đốm (khe sẫm, gờ sáng). Lưu ý: `u` phải kẹp ≥ 0 trước `Math.pow` (số âm li ti → NaN → tầng lá đen kịt không ăn sương ban đêm — đã sửa).
- `engine/lamdep.js` — bước chung sau khi dựng mọi bối cảnh: mesh tĩnh khối cầu/ đa diện màu lá (bụi, tán tròn) → cụm lá liền 3–5 bướu, dưới sẫm trên sáng, lốm đốm chùm lá, giữ cỡ/ chỗ/ màu gốc. Tắt: `"bc": {"lam_dep": false}`; giữ riêng một vật: `mesh.userData.lamDep = false` hoặc nhóm cha `userData.khongLamDep = true`.
- **Tự nâng shot đánh cũ** (lượt 2): shot có `hk.va` không do tran_dau sinh → khựng + kiểu tiếng theo lực (sàn 0,3), cham > 35% → ramp giữ tổng thời gian, một góc tĩnh → chèn cắt theo va chạm, người nhận tóc giật + bụi. Tắt `"tran_tu_dong": false` / `"may_danh": false`. Soát: `python shot/tran_dau.py soat tap-NN`.
- **Lượt 3**: shot có hiệu ứng chiêu mà không có `hk.va` → tự sinh va lúc chiêu tới đích (va-cham, kiem-khi, vet-chem, cu-kiem, song-khi, phi-kiem-la lao nhanh, khien-sang nứt…); cú rộng vướng khối lớn → tự xoay góc quanh chủ thể (`"ne_khoi": false` để tắt).

### V7 điểm ấm cảnh lạnh (phim-my-thuat 02/01/2027) — ảnh `xuat/anh-thu/V7-diem-am-dem.jpg`
- shot.html: tổng màu đèn cảnh ngả lam (xanh > đỏ × 1,12) → 3 đèn điểm ấm nhỏ (cam, tầm 2,6 m), mỗi khung gán cho 3 nhân vật gần máy nhất, đặt thấp chếch bên trước mặt (như hắt đuốc/ linh thạch), lập loè nhẹ. Bỏ qua người đã có lửa/ đèn ấm sẵn rọi đủ mạnh tới mặt (tổng cường độ theo khoảng cách > 2).
- Shot: `"diem_am": false` tắt, `true` ép bật, `"diem_am_mau": 0xff9a50`, `"diem_am_manh": 2.2`.
- Lưu ý: cảnh có lửa mạnh mà mặt vẫn lạnh (vd T48 s21) là do hậu kỳ preset `hang` nhuộm lạnh cả khung — chưa xử lý, cần mặt nạ da trong hậu kỳ.

### VẢI theo loại (phim-my-thuat 02/01/2027 — chủ dự án: "bóng như giấy bóng") — ảnh `xuat/anh-thu/vai-truoc-sau.jpg`, `vai-can.jpg`
- Bỏ "ánh lụa matcap" lượt 27. Vật liệu vải (tên CLOTH/ Tops/ Bottoms) theo `VAI_LOAI` (dienanh.js):
  | loại | matcap ánh | viền sáng (sheen) | fresnel | toony | nếp (nhân bóng) | sợi/UV | vân dệt | loang |
  |---|---|---|---|---|---|---|---|---|
  | `tho` vải thô/ cotton (mặc định) | 0 (mờ) | 0,22 | 2,6 rộng | 0,62 mềm | 0,82 | 900 | 0,07 | 0,07 |
  | `day` đay/ gai/ vải rách | 0 | 0,14 | 2,4 | 0,60 | 0,78 | 600 | 0,12 | 0,10 |
  | `lua` lụa/ gấm | 0,10 chỉ ở mép | 0,32 | 3,2 | 0,70 | 0,86 | 1600 | 0,03 | 0,04 |
  Sheen = fresnel rộng, yếu, màu vải pha sáng (vải đen ×1,6 pha 55% trắng → nếp xám mềm), trộn theo ánh sáng (chỗ tối không tự sáng). Vân dệt + sợi không đều + loang màu chèn vào shader MToon (trước alphamap).
- Loại vải: shot `"vai": "lua"|"tho"|"day"` trong nv; không ghi → đoán theo tên mẫu (tiên nhân/ trưởng lão/ chưởng môn/ công chúa/ Tư Đồ Nam… = lụa; rách/ ăn mày/ dân làng/ tạp dịch = đay; còn lại thô).

### Bước nhảy 1a/1b: da + tóc bán tả thực (phim-my-thuat 02/01/2027) — ảnh `xuat/anh-thu/da-toc-truoc-sau.jpg`; kế hoạch `xuat/BUOC-NHAY-LON.md`
- Da (vật liệu SKIN/ FACE): `shadingToony` ≤ 0,42 (chuyển sáng-tối mềm), màu bóng pha 25% đỏ ấm (tán xạ dưới da giả). Chỉnh `"dienanh": {"da_mem": 0.42}` (1 = toon gắt cũ).
- Tóc (vật liệu HAIR): toony ≤ 0,6 + **dải ánh sợi** (anisotropic giả) quanh đầu theo pháp tuyến nhìn, bẻ vụn theo sợi dọc UV, nhuốm màu tóc, theo độ sáng cảnh. Chỉnh/ tắt `"dienanh": {"toc_anh": 1 | 0}`.
## ẤN QUYẾT + CHỐNG "CƯƠNG THI" — `engine/anquyet.js` (phim-canh-danh 03/01/2027)
- **Ngón chi tiết**: `fingR`/`fingL` nhận tên trong `NGON` (`duoi` `mem` `kiem-chi` `chuong` `trao` `om-cau` `sen` `nam-quyet` `bam-quyet` `dinh`) hoặc object `{f: [[gốc, giữa, đầu] × trỏ/giữa/áp út/út], xoe: [4], cai: [gập vào lòng, cong gốc, cong đầu]}` — từng khớp + xoè ngang + ngón cái 2 trục (nhanvat.js `fingers()` gọi `apNgon`). Tên cũ `relax/fist/sword/palm/seal/cam/om` giữ nguyên; tay đang cầm đồ (camnam) vẫn ưu tiên ngón cầm.
- **Ấn quyết**: trong nhân vật `"quyet": [[t, "tu-linh", {"mau": "lam", "tu_dai": 3}], [t2, "ket-an"], [t3, "kiem-chi-chi", {"vach": [[dx,dy,dz]…], "vach_dai": 4}], [t4, null]]` (khoá `quyet` — `an` đã là 'ẩn nhân vật'). Đè lên mọi hành động (đứng/ đi/ toạ thiền tự hạ tay theo tư thế ngồi), chuyển mượt `chuyen` (0,35 s), tay thở nhẹ, `tay: "R"|"L"` chỉ một tay, `fx: false` tắt hiệu ứng, `null` trả tay về hành động.
  Ấn có: `kiem-chi` (kiếm chỉ dựng trước ngực, tay kia sau lưng) · `kiem-chi-chi` (kiếm chỉ chỉ hướng/ vạch quyết — điều khiển phi kiếm) · `ket-an` (liên hoa ấn) · `kiem-quyet` (kiếm quyết hai tay) · `ti-ngo` (tí ngọ quyết) · `thai-cuc` (thái cực ấn) · `chuong` · `song-chuong` · `trao` · `tu-linh` (ôm khối cầu) · `dan-luc` (hai tay lướt đường cong) · `thu-cong` (hạ về đan điền) · `chap-le` (bão quyền thi lễ) · `dinh-an` (thiền định ấn, khi toạ thiền).
  Hiệu ứng theo tay (tự gắn theo ấn, màu `mau`): đầu ngón sáng + vệt theo ngón khi vạch (kiếm chỉ) · xung vòng sáng khi ấn thành (liên hoa/ kiếm quyết/ tí ngọ) · khối cầu linh khí lớn dần giữa hai lòng tay + linh khí xoáy tụ vào (tụ linh/ thái cực) · sáng lòng bàn (chưởng/ trảo) · luồng sáng theo hai tay (dẫn lực) · linh khí chảy về đan điền (thu công).
- **Chống cương thi** (mọi shot, tự động): đích tay gần ngang vai + duỗi gần hết tầm (nguyCo) giữ > 0,6 s → kéo tay về gần thân, hạ cổ tay, khuỷu gập xuống/ ra ngoài (vai hạ); ra đòn nhanh vẫn duỗi được. Tắt: `"cuong_thi": "giu"` (nhân vật/ shot). Preset `tay: "chi"` đã sửa (trước duỗi thẳng ngang vai).
- **Kiểm tự động** (kiemtra.js re-export `kiemCuongThi`): sau khi đặt xương (kể cả clip), cánh tay ±20° ngang + khuỷu > 160° liên tục > 1 s → `KIEM tay … "cương thi"`. Rà tĩnh shot đã viết: `python shot/soat_tay.py [tap-NN]` → `xuat/SOAT-TAY-CUONG-THI.md`.
- `tran_dau` dùng ấn: dạo đầu người A `kiem-chi`; đại chiêu `tu-linh` → `kiem-quyet` đúng cú cận tay → nhả lúc ra chiêu; dư âm người thắng `thu-cong`. Mẫu: `shot/mau-an-quyet/` (toạ thiền tụ linh → đứng dậy liên hoa ấn → kiếm quyết → kiếm chỉ ngự kiếm, 14,4 s).
- **Cú máy xấu tự sửa** (phim-canh-danh lượt 6, shot.html `neVach`/`xauMay`): bị khối che/ máy trong khối/ người khác sát máy che khung → xoay góc quanh chủ thể (kiểm lại mỗi 0,4 s); OTS/ hai người bỏ qua người che. `"ne_khoi": false` tắt một mốc.
- **Kịch bản trận theo nhịp** (`shot/tran_dau.py` `tran_kich_ban`, phim-canh-danh lượt 7): nhịp dao-dau/ tu-luc/ ban/ phong/ khung/ du-am + thoại đè hình + hiệu ứng riêng của truyện; `bi-day` nhận `nen` + `san` để văng khỏi đài đáp xuống sân. Mẫu: `shot/tran-t24/`.

### V2 diễn hội thoại tự động (phim-my-thuat 03/01/2027) — ảnh `xuat/anh-thu/V2-dien-thoai-T36-s37.jpg` (trên tắt, dưới bật)
- Người nói (hd `dung`/`ngoi`/`ngoi-bet`/`tu-the`, không có `clip` riêng): thoại tách câu theo dấu (giờ mỗi câu ước theo số chữ), đầu mỗi câu chồng clip cử chỉ nửa trên (≤ 3,2 s, trộn vào 0,35 s/ ra 0,4 s):
  câu hỏi → nhún vai `shrugging`; có "không/ đừng/ chớ/ thôi" → xua tay `dismissing_gesture`; "đa tạ/ cảm ơn" → `thankful`; cảm thán → chỉ tay `pointing_forward`, có từ giận (giết, cút, to gan, láo, dám…) → `angry_gesture`, "!!"/ quát → `yelling`; câu thường → cử chỉ tay engine cũ. Tay đang cầm đồ giữ nguyên (chỉ tay rảnh + thân diễn).
- Người nghe (không đang nói): khi người khác nói, 0,5 s sau đầu câu gật `head_nod_yes` (câu lẻ) hoặc nghiêng đầu `acknowledging` (câu chẵn), chỉ cổ/ đầu/ ngực trên, lực 0,55.
- Tắt: nv hoặc shot `"dien_thoai": false`; người nghe không phản ứng: `"phan_ung": false`. Cần tệp clip (opengame_tai.mjs); thiếu → như cũ. Mặt nạ clip mới: `bo: 'dau'` (cổ/ đầu/ ngực trên); `bo: 'tren'` nay không lấy hông (ngồi/ đi vẫn giữ).
- **Ngón cũ tự nâng** (phim-canh-danh lượt 8, nhanvat.js `fingers` + `NGON_CU` trong anquyet.js): sword/seal→kiem-chi, palm→chuong, fist→nam-quyet, relax→mem, om→om-cau (cam giữ). Mọi tập render lại tự có.

### DỰNG PHIM — `engine/dungphim.js` (phim-dung-phim, 03/01/2027) — mặt 10
Luật + công thức: `.claude/skills/phim-3d/dung-phim.md`. Chẩn đoán: `xuat/CHAN-DOAN-DUNG.md`. Trận đấu KHÔNG đụng (phim-canh-danh).
- Bật theo tập: `tap.json` `"dung_v2": true`. `dung_tap.mjs` tự chạy `dungphim.mjs` để lập `shot/tap-NN/dung.json` (nhịp từng cảnh, cú cuối shot trước, đầu/ cuối cảnh, chuyển cảnh, móc câu, tên tập sau). shot.html đọc tệp này rồi chạy `dungPhim` sau `phuThoai`: phá đều (gộp giữ dài / tách dài + ngắn), phản ứng người nghe (L-cut), J-cut, chèn chi tiết, toàn cảnh thiết lập, nhịp thở cuối cảnh, chống cắt nhảy qua biên shot. `ghep_dung.mjs` ghép: móc câu → thẻ tiêu đề → thân (mờ chéo/ cắt đen/ loé trắng/ lia nhanh) → thẻ "Tập sau" → ghi công. Chuyển cảnh không đổi tổng thời lượng nên âm vẫn khớp hình. Tập không bật chạy y như cũ.
- **Bật (lượt 4)**: MẶC ĐỊNH cho mọi `tap-*` dựng từ nay (cuốn chiếu), `mau-*` ghi `"dung_v2": true`, tắt `false`. `dung_tap` ghi `kiem/dung-tap-NN.txt` (số cú thật + lỗi nhịp). Cú tự chèn chỉ nhắm người cỡ thường; shot.html tự bỏ cú chèn trống/ bị chắn; cảnh > 100 s chia đoạn; cắt nhảy tính cả góc máy (đổi ≥ 30° thì không tính).
- **Lượt 5**: chuỗi ≥ 3 cú do phuThoai/ phuMay tự chèn được đặt lại theo mẫu độ dài lệch nhau (`MAU_NHIP`), xen cú toàn thân/ đặc tả/ theo lưng; cảnh không người dẫn truyện > 8 s tách bằng tele + trôi máy (`canhVang`); shot.html: cú chèn bị chắn thử góc ngược/ phía trục kia/ lùi/ toàn thân 24 mm trước khi bỏ.
- **Lượt 6**: thẻ tiêu đề v2 THẾ chỗ shot tiêu đề cũ (chữ `tieu-de` trong 90 s đầu, `dung.json` `the_td`), không chuyển cảnh kề nó; nền thẻ = giữa shot sáng có người (`nen_td`/ `nen_ts`); phông đậm dự phòng DejaVuSans-Bold.
- **Lượt 7**: móc câu chỉ lấy cảnh sáng có người (trừ đêm/ hang/ `brightness` ≤ 0,7/ `may-xam`/ khói dày/ shot mờ vào-ra; K6); bối cảnh hẹp (`HEP`: hang, trong-*, hốc, phòng, kho…) cú chèn dùng máy gần ống ngắn; shot.html thêm 2 phương án lại gần khi cú chèn bị chắn.
- **Lượt 8**: cú do dựng tự chèn/ tự chia: cận ≤ 70 mm, đặc tả ≤ 100 mm, `dof` ~½ mặc định (chủ dự án chê T52 xoá phông quá đà); cú người viết giữ nguyên.
- **Lượt 9**: cú tự chèn KHÔNG ghi `dof` (theo mặc định kiểu máy sau 0f26d40), chỉ trần ống 70/100 mm; cú toàn cảnh thay cú đầu mang `_thay` → bị lớp soát bỏ thì trả lại cú người viết.
- **Lượt 10 (K13)**: bảng kiểm `dan-dai` — đoạn chỉ có lời dẫn > 60 s mà < 3 kiểu hình/ một kiểu > 60%/ > 30% tối; mờ chéo 0,7 s giữa các shot minh hoạ lời dẫn (`laDan`, `laToi` trong dungphim.js).
- **Lượt 11**: K14 chuỗi cận/ đặc tả > 14 s (kể cả qua shot, `ctx.can_lien`) → chèn cú giãn `_dung: gian` (toàn thân/ góc cao/ đặc tả tay/ đan điền), bảng kiểm `can-lien`; K6 `ghep_dung` đo YAVG đoạn móc câu, < 45 thì thử `moc_ung`.
- **Lượt 12 (K16)**: ghi công — chỉ ghi "Microsoft Edge TTS" khi có câu `may` = edge; dựng v2 thẻ ghi công 3 + 0,35 s/dòng (4–6 s).
- **Lượt 13 (K16)**: thẻ ghi công dựng trong `ghep_dung` (đọc `credit.txt`, nền khung cuối nhoè tối, chữ tự co, 4–6 s, kiểm số khung); `credit.mp4` chỉ còn làm dự phòng.
- **Lượt 14**: J/L-cut qua biên shot — `dung.json` `jl` {ma: {kieu: J|L, k}}; `ghep_dung` thay k khung đầu shot sau bằng khung cuối shot trước đứng yên (J) hoặc ngược lại (L), tổng khung giữ nguyên.
- **CHỐNG XOAY VÒNG (02/01/2027, lỗi nặng mau-dung)**: shot.html giới hạn hướng thân ≤ 240°/s theo đường ngắn nhất (trừ cảnh đánh/ `quay_nhanh`; tắt `gioi_han_quay: false`; đổi `toc_quay_max`), KIEM `xoay vòng` khi nhân vật quay > 360°/2 s hoặc máy > 180°/1 s trong cùng cú không ghi máy chạy (90–180°/s: `máy xoay nhanh`, chỉ báo); dung_tap ghi `kiem/xoay-tap-NN/` theo shot và thoát mã 3 → không đưa lên.
- Trong shot: `"dung": false` (tắt cả shot) · mốc `"giu": true` hoặc `"ly_do": "…"` (cố ý giữ lâu) · `"loai_canh": "thoai-lang"` (ép loại) · `"chuyen": "den" | "mo-cheo" | "trang" | "lia" | {"kieu", "dai"}` (chuyển vào shot này).
- Đo (máy chủ, không render): `node dungphim.mjs tap-NN` · `--truoc` (dựng cũ) · `--ghi`. `engine/package.json` `{"type":"module"}` để node import được engine.

## DIỄN XUẤT TỰ ĐỘNG — `engine/dienxuat.js` (phim-dien-xuat 02/01/2027; luật viết shot + mốc chấm: `.claude/skills/phim-3d/dien-xuat.md`)
Tự chạy cho mọi nhân vật chính khi shot có thoại (không cần sửa shot). Gọi trong `tuThe` (hanhdong.js): `nhinDX` (ánh mắt) + `thanDX` (thân, mặt, tay, chớp) thay khối "đang nói" cũ; `kiemDienXuat` trong shot.html mỗi khung.
- **Người nói**: biểu cảm theo cảm xúc câu (`cam` của giọng v2, hoặc đoán từ chữ như `am/cam_xuc.py`; shot ghi `"cam"` trong `thoai` cũng nhận) — vào trước câu 0,3 s, nhả 1,2 s sau; cử chỉ tay theo **cụm câu** (chia ở chỗ ngắt hơi trong `env`): mở tay, nhấn, chỉ (chỉ khi giận/ kiêu/ uy), nắm tay, tay lên ngực ("ta/ tại hạ"), xua, ngửa tay (câu hỏi), hai tay che (sợ); **nhấn tay + gật đúng âm nhấn** (đỉnh `env`); lắc đầu ở "không/ chẳng/ đừng", gật ở "vâng/ được"; nghiêng đầu cuối câu hỏi; lấy hơi trước câu; thân cúi/ ngả theo cảm xúc; thở dốc/ run/ thở dài; chớp ở chỗ ngắt hơi.
- **Người nghe**: quay về người nói **trễ 0,3–0,8 s** (mắt đi trước đầu, chớp khi đảo mắt); phản ứng theo cảm xúc người nói × tính cách: `gat` gật · `nhiu` nhíu mày · `giat` giật mình (nảy, tắt dần) · `cui` cúi mặt buồn · `mim` mỉm · `ngac` · `khinh` (ngẩng, quay đi cuối câu dài) · `lanh` · `quay`; gật đệm theo nhịp nhấn người nói; đổi trọng tâm mỗi câu; đầu/ thân trôi chậm (hết "tượng"); sắp tới lượt thì lấy hơi, hé môi.
- **Ánh mắt**: người nói nhìn **người mình đáp lời** (người nói câu trước), không phải người gần nhất; im lặng nhìn người vừa nói, thỉnh thoảng đưa mắt đi chỗ khác rồi quay lại; liếc nhỏ (saccade) chỉ ở mắt, giận = trừng không liếc, sợ = liếc nhanh; buồn/ trầm tư cụp mắt giữa câu; **độc thoại dài**: nhịp nghĩ đổi điểm nhìn mỗi 3–4,5 s, nghiêng đầu, thở ra.
- **Độc thoại nội tâm** (`nghi`): miệng khép (`ctx.nghi`), người khác không phản ứng, clip cử chỉ V2 không chạy.
- **Tiếng động**: shot `"tieng": [[giây, [x,y,z] | "nv:id"]]` → ai không ghi `nhin` quay đầu về nguồn trễ 0,15–0,5 s, giữ 1,8 s.
- **Hồ sơ tính cách** (`HOSO`, theo mã mẫu): `tram` Vương Lâm · `lanh` · `kieu` (ngẩng cằm, nghe thì chắp tay sau lưng) · `lao` (chậm 0,7×, khom, một tay sau lưng) · `nu` · `nhat` (nhanh 1,35×, lóng ngóng). Chỉnh một người: nv `"dien": {"nang": 0.5, "bieu": 1, "phan": 0.6, "tre": 1, "gat": 0.3, "toc": 1, "chop": 3.6, "liec": 0.7, "tay_nghe": "sau", "cam": -0.07, "khom": 0.1, "loay": 1}`.
- **Trộn với shot viết tay**: `nhin` ghi tay thắng; `bieucam`/`bieucam_co` có cảm xúc (> 0,15) → phần tự động còn 35 %; tay khoá (`chap`, `khoanh`, `cam`, cầm đồ, `tu-the` ghi tay) → chỉ diễn đầu + mặt; `sau` → chỉ rút tay phải ra khi câu có lực. Clip cử chỉ V2 (dongtac, Mac có clip) chồng lên câu có dấu hiệu (?, không, !, đa tạ); người nghe do dienxuat lo (clip gật chỉ chạy khi tắt diễn xuất).
- **Phản ứng viết tay**: nv `"phan_ung": [[giây, "giat"]]`; tắt phản ứng: `"phan_ung": false`. Tắt cả hệ: shot/ nv `"dien_xuat": false` (hoặc `khong_dien` như cũ).
- **Kiểm khi render** (`KIEM … diễn xuất —`): đứng đơ > 3 s lúc có thoại (đầu xoay < 0,03 rad, tay nhích < 2 cm), trượt chân (bàn chân sát đất trượt > 0,45 m/s cộng dồn > 0,5 s), người nghe không nhìn người nói > 1,5 s (gợi ý `"huong": "nv:…"`). Tắt: shot `"kiem_dien_xuat": false`. Soát tĩnh không render: `python shot/soat_dien_xuat.py 1-59` → `xuat/SOAT-DIEN-XUAT.md`.
- **Hành động đời thường mới** (hanhdong.js; `a.ghe` = làm khi ngồi): `thi-le` {lay, cui 0.45, giu 0.9} vái chào bão quyền + cúi, tay đi theo thân · `uong` {tu, hop} đưa chén/ hồ lô lên miệng, ngửa đầu · `rot-tra` {chen [x,y,z], tu, rot} bình nghiêng rót (camnam nhận `nv._nghieng`), tay trái đỡ ống tay áo, mắt nhìn chén · `doc-sach` {lat} hai tay đỡ sách, mắt nhìn trang, lật trang · `day-cua` {tu, day, xa} áp tay rồi đẩy, người đổ tới · `tay-vai` thêm `vo` (số cái vỗ/ giây). Hành động có `p._nhin` (điểm hệ nhân vật) tự nhìn vào đó khi shot không ghi `nhin`.
- **Bước dự phòng không trượt**: `di` không có clip → nhịp bước tự nhanh theo tốc độ đỉnh (sải ≤ 1,1, nhịp ≥ 0,32 s).
- Mẫu: `shot/mau-dien-xuat/` d1–d4 (35 s, Vương Lâm về nhà — họ hàng nịnh → "Hừ" → Cha lo → VL trấn an → Cha gọi Mẹ → Mẹ chạy ra xót con → VL nghẹn lòng), không ghi `nhin`/ `bieucam`/ cử chỉ. Sinh lại: `python shot/mau-dien-xuat/_viet.py` (giọng dùng lại giong/tap-08). Mac: `node dung_tap.mjs mau-dien-xuat --w 854 --h 480`.
- **Lượt 10**: người đang cầm chén/ bát/ hồ lô/ bình tự **nhấp một ngụm** trong khoảng lặng (không câu nào trong 2,2 s quanh đó; mỗi 5–8 s, ~55 %): tay đưa tới trước miệng thật (toạ độ thế giới theo đầu), ngửa đầu, hạ xuống — tắt nv `"nhap": false`. `om` đứng sát 0,45 m (trước 0,6) → tay nắm khuỷu người kia còn gập.
- **Lượt 9 (ánh mắt khi đi)**: đang `di` mà không nói/ nghe → nhìn đường phía trước (6 m, hơi cúi), thỉnh thoảng liếc sang bên; 0,9 s cuối chuyển sang người đứng gần đích (< 3 m) hoặc điểm đến — hết cảnh vừa đi vừa ngoái nhìn người gần nhất.
- **Lượt 8**: toạ thiền im lặng có **nhịp vận công** (mỗi 6–8 s hít sâu, ngực nâng, đầu ngẩng nhẹ, mày nhíu gắng sức, thở ra chậm — review T54 tu luyện dài); `om` nắm quanh khuỷu tay người kia (người thấp đặt tay không còn duỗi ngang).
- **Lượt 7 (diễn bằng cả thân — mốc 4)**: người nói đứng: giận nửa bước tới người nghe (0,1 m), quát 0,16 m, sợ/ ngạc nhiên lùi 0,07–0,1 m (có nhấc chân, trả về sau câu; đứng gần < 0,9 m thì không bước tới); buồn/ nghẹn chùng người (hông hạ, ngực gập). Người nghe giật mình khi bị quát gần (< 3,5 m) lùi nửa bước. Đứng sát < 1,15 m: cử chỉ chỉ tay đổi thành nắm tay. Tắt `"buoc_cam": false`.
- **Lượt 6 (theo log kiểm T53/ T54)**: shot ghi `nhin` cố định vào người/ điểm khác khi người khác nói → **mắt liếc người nói** (đầu giữ theo shot) trễ 0,3–0,8 s, ~1,2 s rồi về, câu > 4 s liếc lần nữa (`matLiec`; tắt nv `"liec": false`); người nói cũng có nhịp trôi đầu. Kiểm chính xác hơn: trượt chân chỉ xét bàn chân trụ, bỏ 0,6 s sau đổi hành động (hết báo nhầm khi chạy/ quỳ→đứng); đứng đơ bỏ qua quỳ lạy/ nằm/ toạ thiền; 'không nhìn người nói' bỏ qua người có `nhin` ghi tay (soát tĩnh đã báo).
- **Lượt 5 (ánh mắt theo sự kiện/ đồ vật)**: hiệu ứng lớn có `tu` trong `hu` (va-cham, nổ, bụi nổ, cháy tan, mây đen, sét, cầu lửa — lớn; pháp trận, cột sáng, kiếm khí, vòng chém, phi kiếm, cự kiếm, bàn tay khí, khiên sáng, hào quang — thường) → ai không ghi `nhin` và không phải người gây ra (`nv`/`a`) quay nhìn trễ 0,12–0,4 s, giữ 1,6–2,2 s; sự kiện lớn cách < 8 m → giật mình (ngửa, trợn, chớp). Tắt một hiệu ứng `"nhin": false`. Người nói nhắc tới đồ (này/ đây/ vật/ đan/ kiếm/ châu/ bình/ sách/ ngọc/ phù/ túi/ thư/ lệnh bài/ hộp/ chén…) mà đang cầm đồ → liếc xuống đồ ~1 s, người nghe nhìn theo.
- **Lượt 4 (K5 KINH-NGHIEM-TAP-52)**: **đổi thế tay theo nhịp hội thoại** — người đứng tay buông (shot không chọn `tay`) cứ mỗi 2 câu trong shot, hoặc ~7 s không có câu mới, chọn lại thế nghỉ theo tính cách (`THE`: buông/ chắp tay sau lưng; lão giả thêm một tay sau lưng; không khoanh — IK bẻ tay — và không chống nạnh), chuyển 0,7 s + nhích chân; tắt `"doi_the": false`. **Người nghe xoay người** khi người nói ở sau lưng/ bên hông > 60°: xoay thân về phía họ (nhích hai chân), giữ tới hết câu + 1,4 s; tắt `"xoay_nghe": false`.
- **Lượt 3 (tay khoá + cận tĩnh)**: người nói tay `chap`/ `om-quyen`/ `khoanh`/ `om-sach`/ `trao`/ `om-nguc`/ `ket-an` → cả cụm hai tay nhấn theo âm nhấn + nhấc nhẹ ở nửa số cụm câu; mọi người nói đổi dáng theo từng cụm câu (đầu xoay ±4°, nghiêng ±2,5°, dồn hông đổi bên) → câu dài/ cận dài không còn một thế; ngồi (`dui`) dùng được cử chỉ hai tay.
- **Giữ mặt về máy** (lượt 2, `giuMatMay`, shot.html gọi sau khi đặt máy): người trong khung cách máy < 3,2 m mà phần quay đầu do nhìn làm mặt lệch máy > 85° → hoàn bớt tới 0,9 rad (không vặn quá tư thế gốc; người quay lưng theo hành động giữ nguyên). Tắt shot/ một người `"giu_mat_may": false`. `om`: tay đặt bắp tay trên, khuỷu gập.
- **Tự gán ấn quyết** (phim-canh-danh lượt 10, `tuAnQuyet` trong anquyet.js, shot.html gọi lúc nạp): nhân vật chưa có `quyet` → toạ thiền (không đè tay, không cầm đồ) = `dinh-an`, tay `om-quyen` = `chap-le`, `ket-an` = `ket-an`, `ket-an-1` = `kiem-chi`. Tắt `"tu_an": false` (shot hoặc nhân vật).
- **Đám đông dạt** (phim-canh-danh lượt 11): `dam-nguoi` nhận `tranh: [[x, z, R]]`; mọi shot đám đông tự chừa chỗ nhân vật chính (vi/ den/ tu của hd, 0,9 m); tran_dau/ tran_kich_ban tự thêm chỗ người bị hất đáp (1,6 m).
- Trời bảy sắc `troi7` (boicanh2.js, mọi cảnh dùng `may7`): ánh ngũ sắc nhạt trên mây xám (màu kéo 30% về xám + lớp mây xám), độ phủ 0,8 (`o.dac`), tắt `troi_giu` cho cảnh có vòm này (hậu kỳ tăng bão hoà pixel trời từng làm nó thành cầu vồng gắt). Ảnh `xuat/anh-thu/V11-troi-bay-sac-T49.jpg`. Cờ chung: `k.khongGiuTroi = true` → DienAnh bỏ `troi_giu` (trừ khi shot ghi rõ).
- **Cẩu máy khi cú rộng bị che** (phim-canh-danh lượt 12, shot.html `neVach`): toàn cảnh/ góc cao/ toàn thân/ hai người còn bị khối hoặc người che sau khi xoay góc → nâng máy 1,2–3,6 m nhìn xuống chủ thể; không kéo máy sát chủ thể (kéo sát chỉ còn cho cú trung/ cận).

### Khối mặt: giảm ánh môi trường cho da + pháp tuyến mặt (phim-my-thuat 03/01/2027, bước nhảy mục 2a) — ảnh `xuat/anh-thu/khoi-mat-truoc-sau.jpg` (cũ | GI | GI + pháp tuyến)
- dienanh.js: da nhân vật (SKIN/ FACE) `col = trực tiếp × 1,45 + gián tiếp × 0,55` (chèn shader MToon) → đèn chính chếch tạo khối (má khuất tối, hàm tách cổ); trước đây ánh môi trường tô phẳng cả mặt. Chỉnh `"dienanh": {"da_gi": [0.55, 1.45]}` ([1, 1] = cũ).
- nhanvat.js `lamKhoiMat(vrm, k)`: trộn k = 0,5 pháp tuyến hình học (gộp đỉnh trùng, chỉ đỉnh da mặt) vào pháp tuyến VRoid đã làm đều → gò má, sống mũi nhận bóng. Shot/ nv `"khoi_mat": 0..1` (0 tắt).
- Da vẫn MỜ (toony 0,78, không matcap/ bóng) theo phản hồi chủ dự án 03/01.
- Áo (VAI_LOAI): cùng cách như da, nhẹ hơn — trực tiếp × 1,25 + gián tiếp × 0,7 → nếp/ thân áo có khối theo đèn chính. `"dienanh": {"vai_gi": [0.7, 1.25] | false}`. Ảnh `xuat/anh-thu/vai-gi-truoc-sau.jpg`.

## HOÁ TƯỢNG BĂNG — `engine/hoabang.js` (phim-canh-danh 03/01/2027; cực cảnh Vương Lâm, Tập 53–59)
- Nhân vật: `"bang": t` (giây cảnh bắt đầu đóng băng; `-1` = tượng băng từ đầu shot), `"bang_dai": 0.7` (băng lan từ chân lên đầu), `"bang_vo": t2` (vỡ vụn: người biến mất, ~90 mảnh băng văng + rơi nảy trên nền, loé), `"bang_mau": [r,g,b]`.
- Khi băng: **lớp vỏ băng** (bản sao lưới da cùng khung xương, lam trong — ăn cả áo/ tóc texture tối) + vật liệu gốc nhuộm lam, viền sáng; tư thế đứng yên từ lúc băng; tóc/ áo lò xo thôi bay; lấp lánh tinh thể + hơi lạnh bốc; không áp chống cương thi (tượng không cử động).
- Tự nhận kiểu viết tay cũ: `"khong_chop": true` + `"mau"` ngả lam → `bang: -1` (Tập 53 s28, s30… tự thành tượng băng thật).
- Âm (am_tap/ am_tap2 qua `va_shot`): đóng băng = tiếng ngân (`kiem`), vỡ = `no`.

- Tóc (HAIR): trực tiếp × 1,3 + gián tiếp × 0,65 → mặt dưới tóc tối, đỉnh sáng theo đèn chính (cùng cách da/ áo). `"dienanh": {"toc_gi": [0.65, 1.3] | false}`. Ảnh `xuat/anh-thu/toc-gi-truoc-sau.jpg`.
- V7 mặt nạ da trong hậu kỳ (03/01): điểm ảnh gần máy có màu gốc kiểu da (R > G > B rõ, đủ sáng) → bớt 80% nhuộm lam vùng tối (tách tông) + ấm nhẹ. `"dienanh": {"da_giu": 0..1}` (mặc định 0,6 đêm/ hang, 0,25 cảnh khác; 0 tắt). Ảnh `xuat/anh-thu/V7-mat-na-da.jpg` (trên T48 s21 hang, dưới đêm; trái cũ/ phải mới).
- **Sóng băng** (`song-bang` trong hu, hoabang.js): `{tam, tu, toc (m/s), r, mau, mua: [t0, t1], khong_bang: [id]}` — vòng sóng lam thẫm lan trên đất, để lại mặt băng lấp lánh; mọi nhân vật trong `r` chưa có `bang` tự hoá băng lúc sóng chạm tới (tu + khoảng cách/ toc); `mua` = tinh thể lam rơi từ trời. Dùng cho nổ cực cảnh (T55 s24–s25 qua `shot/tap-55/_danh.py`). Người đang đứng thường (hd một bước `dung`, không `p`) và sóng tới sau 0,2 s tự có **dáng hoảng** 0,45 s trước khi đóng băng — che mặt / lùi thủ / quay lưng chạy, chọn theo id; tắt bằng `dang: false`. Tượng băng không bị kiểm tra "cương thi".

### DOF (xoá phông) mặc định mới (phim-my-thuat 03/01/2027 — chủ dự án T52: "xoá phông quá đà")
- Theo cỡ cảnh (mayquay KIEU): cận 0,35 · đặc tả 0,5 · ots 0,3 · qua-vai-điểm 0,2 · trung/ toàn/ hai-người/ theo-lưng/ quay-vòng **0** (không xoá phông). DOF tự động chỉ khi khung < 0,9 m, mức 0,3.
- Hậu kỳ: trần `dof_max` 0,45 (mọi `dof` shot ghi cao hơn bị chặn), nhoè tối đa 8 px, tiền cảnh mờ một nửa (không che mặt). Muốn xoá phông mạnh có chủ đích: `"dienanh": {"dof_max": 1}` + `"dof": {"mo": 0.8}` ở mốc máy.
## THÚ TRIỆU HỒI NĂNG LƯỢNG — `engine/linhthu.js` (phim-canh-danh 03/01/2027; chủ dự án: "để ý mấy con thú triệu hồi… nó đẹp ở mấy cái đó")
- **`linh-long`** (rồng/ giao long khí) trong `hu`: `{mau: "tim"|[r,g,b], co, dai (m thân, 15), r (bán kính, 0.75), duong: [[t,x,y,z]…] (đường ĐẦU rồng, thời gian cảnh — nên bắt đầu từ giây âm để thân có sẵn đường bay), tu, hien (giây thành hình), tu_nv: "id" (chui ra từ ngực người đó), gam: [t…] (há hàm + 3 vòng sóng âm), tan: t, tan_dai, xuyen: [t0,t1] (thân trong hơn), den: false (tắt đèn màu)}`.
  Thân = ống thuôn bám đường bay (tự uốn lượn, phồng nhịp) + shader năng lượng cộng sáng (viền fresnel, vân chảy dọc thân, vảy mờ, mép đang thành hình sáng rực); đầu sọ + mõm + hàm (há khi gầm) + sừng; mắt rực; râu + bờm bằng dải hạt; đèn màu rọi cảnh; thành hình từ đầu → đuôi (linh khí hút từ người triệu hồi); tan thành bụi sáng.
  Lưu ý máy: cận đầu rồng đặt máy **xa ≥ 8–9 m** nhìn theo đường bay (ống 36–50); đầu đứng yên lâu thì thân tự cuộn quanh — cho đầu bay chậm theo vòng cung.
- **`dam-hon`** (du hồn chỉ có cái đầu, khói xám): `{tu, den, tu_vi: [x,y,z] (mặt cờ/ nguồn), dich: [x,y,z] | "nv:id", n, toc, r (độ toả), xuyen: true (bay xuyên qua rồi ra sau)}` — đầu khói + hai hốc mắt tối + đuôi khói.
- **Pháp tướng khổng lồ sau lưng**: nhân vật phụ cùng mẫu (hoặc mẫu riêng) `"hon": [r,g,b], "hon_mo": 0.3, "co": 4–6`, đứng sau người, `cot-sang` xuyên qua, chuyển động chậm (tu-the + dao).
- Âm: sfx `gam-rong` (gằn trầm, vang núi), `linh-ngan` (linh khí ngân mềm, không 'ting').

- `man-sang` (vòm màn sáng, hieuung2.js) 03/01: vân lục giác + mây chỉ còn 30% ở chỗ nhìn thẳng (mép vẫn rực theo fresnel), đoạn vòm cách máy < 1–4 m mờ dần → nhìn xuyên vòm người phía sau không còn thành bóng trắng (T53 5:31–5:41). Ảnh `xuat/anh-thu/man-sang-xuyen-T53.jpg`.
- **Máy ra khỏi khối** (phim-canh-danh lượt 17, shot.html `raKhoi`): mọi mốc máy nằm trong khối lớn (bia, tường, đá) → tiến theo hướng nhìn ra ngoài (≤ 8 m), không được thì nâng lên. Tắt `"ra_khoi": false`. Chống cương thi: đếm giữ tay đặt lại khi tay rời neo > 15 cm.
- CHI SÁT MÁY (shot.html, 03/01): sau khi đặt máy, tay/ cẳng tay của bất kỳ ai nằm trong khung mà cách máy < 0,45 m → lùi máy theo hướng nhìn cho đủ (liên tục theo khoảng cách, có cảnh báo `KIEM … tay/ cẳng tay sát máy`). Tắt `"chi_gan": false`. Lý do: T54 nháp ~3:44 cận 0,6 m, nhân vật giơ tay → cẳng tay phủ nửa khung. Chưa thấy luật này kích hoạt trong bài thử (engine hiện tại + chống che mặt đã tránh được ca T54) — theo dõi `KIEM` trong nháp tập kế.
- K17 quần chúng cùng phái khác nhau (shot.html, 03/01): nhiều nv cùng một mẫu → từ người thứ 2: cao ±6%, đầu ±3%, tóc (đen/ nâu sẫm/ điểm bạc/ nâu), tông da, nét mặt nền khác nhau (chỉ khi shot chưa ghi `bieucam`), ổn định theo id; áo giữ đồng phục. Tắt cả shot `"khac_mat": false`, một người `"khac_mat": false` trong nv. Giới hạn: khuôn mặt gốc vẫn cùng mẫu VRoid — muốn khác hẳn cần Mac làm thêm mẫu mặt cho từng phái. Ảnh `xuat/anh-thu/K17-quan-chung-khac-T54.jpg`.
- Rừng `man-hoang` (boicanh2.js, 142 shot) 03/01: thân cây khổng lồ có vân vỏ (canvas: sọc dọc, gờ nứt, mắt gỗ; bản rêu ngả xanh), 16 cạnh méo theo nhiễu, chân bạnh rễ → ngửa máy không còn "nêm trơn hình học" (T55 s25). Ảnh `xuat/anh-thu/man-hoang-than-cay-T55.jpg`.
- **sen-kiem (hieuung2.senKiem, 03/01/2027 phim-my-thuat)**: thay vòng đốm tròn mờ ("bụi ống kính") bằng hoa sen thật — 2 tầng × 8 cánh giọt nước cong lòng thuyền (trắng ngà trong 0,5 + tầng trong cộng sáng xanh nhạt), cánh nở theo `mo`, nhuỵ sáng nhỏ; cỡ hoa ~0,25–0,4 m. Tham số cũ giữ nguyên (`n, nv, tu, ban, dich`). Ảnh `xuat/anh-thu/sen-kiem-tran-t24.jpg`.
- **Chống XOAY VÒNG — phần máy quay + chặn vòng lặp (03/01/2027 phim-my-thuat)**:
  - `dienxuat.js`: khôi phục chặn của a4069a4 (commit e40a3e9 diễn xuất lượt 10 ghi đè mất): người nghe KHÔNG xoay thân về người nói khi một trong hai đang `theo_nv` (ngồi vai/ bám) hoặc cách < 0,6 m. Giới hạn tốc độ thân (shot.html 240°/s) chỉ biến vòng lặp thành quay đều — phải cắt vòng lặp.
  - `mayquay.js`: góc máy bám hướng người (kieu trung/ cận/ đặc tả/ theo-lưng, `vi.nv` có `goc`, tự đóng khung 1/3) lấy hướng thật ở ĐẦU mỗi mốc máy, sau đó đuổi theo đường ngắn nhất tối đa 0,6 rad/s (~34°/s); nhảy thời gian/ đổi mốc → lấy lại hướng thật. Người có xoay thì cảnh cũng không quay tít theo.
  - `kiem_xoay.mjs`: thêm luật máy > 90° trong 1 s khi shot không có `quay-vong`/ `duong`/ `"xoay_may": true`; mã thoát 1 khi có lỗi.
