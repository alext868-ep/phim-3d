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
Hướng (`huong`, độ): 0 = nhìn +z (nam), 90 = +x (đông), -90 = tây, 180 = bắc. Toạ độ tay/chân trong `tu-the` là hệ nhân vật kiểu Seed-san (x = bên trái nhân vật, z = trước mặt), engine tự co theo cỡ người.

## Đề xuất chờ tích hợp (phim-nghien-cuu → phim-my-thuat quyết)
`de-xuat/README.md`: (1) nhép miệng theo âm tiết tiếng Việt `de-xuat/viseme_vi.py` (thêm `vis` vào giong.json); (2) che khuất môi trường N8AO (gói `n8ao` + `postprocessing` đã cài, thử ở `de-xuat/thu-n8ao.html`); (3) nhịp anime `nhip: 2`; (4) động tác `.vrma` từ mocap CMU.
