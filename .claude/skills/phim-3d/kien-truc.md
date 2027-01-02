# Kiến trúc tông môn/ cung điện — quy tắc dựng (phim-3d)

Chủ dự án 02/01/2027: "Tông môn, đại điện, môn phái mà nhà như nhà tranh vách đất… thế mới toát ra khí phách, khí phái." → Mọi bối cảnh tông môn phải dựng bằng thư viện `thu-3d/engine/kientruc.js`, KHÔNG dùng `nha()` tường đất (chỉ dành cho làng quê).

## Nguồn tham khảo (chắt lọc, không lưu ảnh của người khác trong repo)
- Thái Hoà điện (Tử Cấm Thành): đứng trên **nền ba tầng ~8 m**, mỗi tầng viền **lan can bạch ngọc**; 11 gian × 5 gian, cao ~35 m; mái vũ điện hiên kép ngói lưu ly vàng. (Wikipedia "Hall of Supreme Harmony", Lonely Planet "Three Great Halls", China Daily "Taihe Dian")
- Doanh tạo pháp thức (Tống): hệ mô-đun tài-phần; tỉ lệ cột hiên : cao xà hiên ≈ 1 : √2; đấu củng cao ≈ 30–40 % cột; mái lõm + góc vểnh là kết quả kết cấu (mái "cử chiết"). (Song Dynasty architecture – Wikipedia; MDPI Buildings 15/14/2582; HKU Press bản dịch chú giải)
- Tử Tiêu cung Võ Đang: quần thể **xếp tầng theo sườn núi trên một trục đối xứng**, ba lớp sân, điện chính duy nhất mái hiên kép; "ngói biếc tường đỏ". (travelchina.org.cn; chinadaily Wudang; Wikipedia Purple Cloud Temple)
- Tranh "tiên sơn" + donghua tiên hiệp: núi đơn độc dựng đứng, mây quấn sườn, lầu các/ đình trên vách, tùng, cầu đá nối đỉnh, thác, người rất nhỏ so với kiến trúc. (MDPI Religions 17/4/462; tranh fan/ concept xianxia — chỉ tham khảo bố cục)

## Tỉ lệ (đơn vị m, khớp `kientruc.js`)
| Bộ phận | Quy tắc | Tham số |
|---|---|---|
| Gian | số LẺ (3/5/7/9/11), gian giữa là trục; rộng gian 3–4,5 m | `gian`, `rg` |
| Cột | cao ≈ 1,0–1,1 × rộng gian; đường kính ≈ 0,15–0,17 rg; chân cột đá tảng | `cot` |
| Đấu củng | 3–4 lớp xoè, mỗi gian 2 cụm; cao ≈ 0,3 rg; sơn lục-lam, mép vàng | tự động |
| Mái | cao nóc ≈ 0,42–0,5 × sâu nhà; vươn hiên ≈ 0,28 sâu + 0,5; **mặt mái lõm** (thoải mép, dốc nóc); **góc vểnh + bẻ ra** (đuôi yến) | `maiCong {h, over, lift, sweep}` |
| Mái kép | vành dưới cắt ở 38 % dốc, thân trên lùi 1 gian mỗi bên, mái trên `vu` (điện chính) hoặc `hiet` | `kep: true` |
| Nền đài | tu di toạ: chân – eo thắt – mặt; điện chính 1,5–3 m (ba tầng cho điện chưởng môn), nhà phụ 0,45 m | `nen` |
| Bậc | cao 0,17 m/ bậc, sâu ~0,32; bậc giữa có **ngự đạo chạm rồng** khi điện > 20 m | `bacDa {nguDao}` |
| Lan can | bạch ngọc, trụ đầu sen mỗi ~1,3 m, cao 0,95 m | `lanCan` |
| Người | cao 1,7 m ⇒ cửa điện ≈ 2× người, cột ≈ 2,5× người, nóc điện chính ≥ 10× người | — |

## Màu theo cấp bậc (Hằng Nhạc Phái và các tông môn)
- **Ngói vàng** (`vang`): chỉ điện chính/ điện chưởng môn, tháp tổ sư — nổi bật nhất khung hình.
- **Ngói lục lưu ly** (`luc`): điện, lầu, sơn môn, hành lang của tông môn (màu chủ đạo Hằng Nhạc). Truyện tả Chính Viện "ngói lưu ly xanh".
- **Ngói lam** (`lam`): tông môn thứ hai (Huyền Đạo Tông) để phân biệt phe; **ngói đen/ xám** (`den`/`xam`): nhà phụ, dãy phòng đệ tử, Tạp Vụ Xứ, Thi Âm Tông (đen).
- Cột + cửa **đỏ son**, tường điện đỏ son, tường nhà phụ vôi trắng khung gỗ nâu đỏ, chân tường gạch xám.
- Xà **thái hoạ** lục-lam có mép vàng; biển hiệu nền lam thẫm chữ vàng.
- Đá: nền/ bậc/ lan can trắng ngà (`#d6d0c2`), sân lát đá xám be phiến so le (`texLat`).
- Tách nóng-lạnh: mái/ cột ấm dưới nắng, vòm hiên + bóng dưới mái lạnh; hậu cảnh pha màu trời (`phoiCanhXa`).

## Bố cục khí phái
1. **Một trục thẳng**: sơn môn bài lâu → quảng trường lát đá → bậc dài → điện cao. Đối xứng hai bên (lư hương, đèn đá, cờ phướn thành cặp).
2. **Nhiều lớp sân xếp tầng** theo sườn núi (`quanTheNui`: mỗi tầng lùi ~17 m, cao ~H·0,86/n); điện nối nhau bằng bậc hai bên.
3. **Quy mô so với người**: máy đặt thấp (góc thấp 24–28 mm) nhìn lên điện; người đứng nhỏ dưới bậc.
4. **Hậu cảnh luôn có quần thể**: mọi cảnh trong tông môn thấy đỉnh núi chính có điện vàng trong mây (chèn `quanTheNui` ở hướng "bắc/ nơi cao" của sơ đồ).
5. **Chi tiết đắt giá** (ưu tiên khi cận): đấu củng nhiều màu, biển hiệu chữ Hán, xi vẫn hai đầu nóc, hàng thú nhỏ trên bờ góc, cửa chấn song ô trám, ngự đạo, lư hương khói, cờ phướn gió.
6. Độ cũ (`cu`) + rêu (`reu`): tông môn xuống cấp/ phế tích tăng dần; Hằng Nhạc (tông môn hạng bét ở Triệu quốc) cũ nhẹ `cu 0.2`, Huyền Đạo Tông mới `cu 0`.

## Thư viện `engine/kientruc.js`
`maiCong` (mái vũ điện/ hiết sơn/ vành, lõm + đuôi yến) · `maiChop` (mái chóp n cạnh + hồ lô) · `nenDai` (tu di toạ + lan can) · `lanCan` · `bacDa` (bậc + má bậc + lan can + ngự đạo) · `dien` (điện n gian, mái kép, đấu củng, thái hoạ, cửa chấn song, biển, đèn lồng, cửa mở sáng) · `phong` (dãy phòng đệ tử) · `lauCac` (lầu nhiều tầng có ban công) · `thap` (tháp bát giác n tầng) · `dinh` (đình n cạnh + ghế) · `baiLau` (sơn môn 1/3 gian, trụ gỗ đỏ hoặc đá) · `hanhLang` (hành lang có mái theo đường) · `cauVom` (cầu vòm đá lan can) · `luHuong` · `denDa` · `coPhuon` · `bienHieu` · `texLat` (sân lát đá) · `quanTheNui` (núi + 5 tầng đài + điện vàng đỉnh + lầu/ tháp/ đình/ sơn môn + thác + mây) · `phoiCanhXa` (phối cảnh khí quyển cho hậu cảnh xa).
Tham số chung: `ngoi` (`luc` `vang` `lam` `xam` `do` `den`), `cu`, `reu`, `xa` (bản nhẹ cho hậu cảnh — không viền, ít chi tiết). Chi tiết API: `thu-3d/ENGINE.md` mục KIẾN TRÚC.

## Tư liệu 3D ngoài
Chưa dùng: tự dựng thủ tục đủ đẹp + nhẹ cho SwiftShader, không vướng giấy phép. Nếu cần (tượng rồng, sư tử đá chi tiết): chỉ CC0/ CC-BY (Poly Haven, Kenney, Sketchfab lọc CC), ghi `thu-3d/GIAY-PHEP.md`.

## Nội thất đại điện & phế tích (lượt 2)
- **Đại điện**: trục giữa = thảm đỏ từ cửa tới bậc ngai; ngai trên bậc 2–3 cấp có lan can; sau ngai: bích hoạ sơn thuỷ + tượng tổ sư lớn có hào quang + biển tên điện; hai bên: hàng cột son (hai cột rồng cạnh ngai), dãy tượng tiên hiền, dãy ghế trưởng lão có bàn trà; trần tảo tỉnh lục-lam-vàng; ánh sáng: tia nắng xiên qua cửa sổ song cao (ngày), đèn đồng + lư hương khói (đêm).
- **Phế tích**: không để khối hộp trơn. Mỗi đống đổ nát phải đọc ra "từng là nhà": nền đá, chân cột, cột gãy/ đổ nằm, tường gạch đầu răng cưa, mảng mái còn ngói sập nghiêng, ngói vỡ rải, dây leo/ cỏ mọc. Chân trời có tường thành đổ, tháp gãy ngọn, điện sập — cho quy mô "thành nghìn vạn người".
- **Thành trì tu chân (Đằng gia)**: tường đá xám mũ ngói, cổng có lầu canh, phố nhà ngói thấp + lầu hai tầng, nhiều lớp mái phía sau.
