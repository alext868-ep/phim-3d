# BƯỚC NHẢY LỚN — từ 1/10 lên 3–4/10, rồi 6–7/10 (phim-my-thuat, 02/01/2027)

Mốc: chủ dự án xem Tập 49 nháp và chấm **1/10** so với bản Tiên Nghịch gốc (Tencent, donghua bán tả thực). Đích trước mắt 3–4/10, sau đó 6–7/10.
So sánh dựa trên ảnh quảng bá công khai của phim gốc (chỉ xem để tham khảo, không lưu) và khung của mình (T36, T48, T49).

## 5 khác biệt LỚN NHẤT (xếp theo tác động ÷ công sức)

| # | Khác biệt | Phim gốc | Mình hiện tại | Giải pháp miễn phí (three.js + GPU Mac) | Tác động | Công sức | Chủ |
|---|---|---|---|---|---|---|---|
| 1 | **Đổ bóng nhân vật** | bán tả thực: da có tán xạ (đỏ ấm ở rìa bóng), bóng mềm nhiều cấp, tóc có ánh sợi dài, áo nhiều lớp + thêu | toon 2 cấp (MToon), da phẳng, tóc khối, áo một lớp | (a) MToon mềm: toony da 0,45 + màu bóng da đỏ ấm (SSS giả) + viền da ấm; (b) tóc: dải ánh sợi (anisotropic giả) theo hướng tóc; (c) vải theo loại (đã làm 02/01); (d) về lâu: shader bán tả thực riêng (Lambert ấm + SSS giả + tóc Kajiya-Kay) thay MToon | rất lớn | thấp → vừa | my-thuat |
| 2 | **Ánh sáng điện ảnh** | một nguồn chính rõ hướng, tương phản mạnh, viền sáng (rim) dày, khí quyển/ tia sáng, bóng mềm | sáng đều, phẳng, phơi sáng tự động kéo tương phản xuống | (a) công thức "ánh sáng chính + viền" mặc định cho cận/ trung: key 45° một bên, fill yếu, rim ngược sáng mạnh; (b) bóng mềm PCSS/ VSM trên Mac GPU; (c) khí quyển thể tích (god rays có sẵn + sương chiều sâu mạnh hơn khi ngược sáng); (d) AO mạnh hơn (N8AO đã có → tăng bán kính/ cường độ ở cận) | rất lớn | thấp | my-thuat |
| 3 | **Bối cảnh tả thực** | đá, gỗ, đất, mái ngói có vân thật; cây cỏ dày có lá; núi xa nhiều lớp mây | khối low-poly màu trơn, vân vẽ canvas, cây khối | (a) texture CC0 (ambientCG/ Poly Haven: đá, đất, gỗ, ngói, cỏ) 1K–2K + normal map, áp theo tên vật liệu; (b) cỏ/ lá instancing + gió; (c) HDRI trời CC0 cho trời + chiếu sáng môi trường; (d) thư viện kiến trúc (phim-kien-truc đang làm kientruc.js) | lớn | vừa | my-thuat + phim-kien-truc |
| 4 | **Hiệu ứng (FX)** | hạt dày, ánh phép nhiều lớp, khói/ mây thể tích, lửa mềm, méo không khí | hạt thưa, lửa khối, khói sprite | (a) hạt GPU số lượng lớn + bloom nhiều lớp; (b) lửa/ khói shader nhiễu (flipbook thủ tục); (c) méo không khí (đã có sóng xung); (d) ánh phép có lõi trắng + quầng màu + tia | vừa–lớn | vừa | phim-canh-danh |
| 5 | **Máy quay & nhịp** | ống kính dài, nông sâu (DOF) rõ, máy luôn chuyển động nhẹ, cắt theo nhịp nhạc, góc hùng tráng (thấp, rộng) | DOF có, máy tĩnh nhiều, nhịp đều | (a) máy thở/ trôi nhẹ mặc định cho mọi mốc; (b) DOF mạnh hơn ở cận; (c) mẫu cú máy hùng tráng (toàn cảnh thấp, xoay quanh); (d) cắt theo nhịp (phim-3d) | vừa | thấp | my-thuat + phim-3d |

## Thứ tự làm (tác động ÷ công sức)
1. **Vải** theo loại — XONG 02/01 (hết "giấy bóng").
2. **Đổ bóng da + tóc mềm hơn** (1a, 1b) — XONG 02/01 (ảnh `xuat/anh-thu/da-toc-truoc-sau.jpg`).
3. **Công thức ánh sáng chính + viền + AO** (2a, 2d) — ĐANG LÀM. Đã thử 02/01: giảm fill 0,62, rim 2,6, AO 4 → gần như không đổi (phơi sáng tự động san lại); đèn chính nhân vật đã chếch 60°. **Nút thắt thật: mặt VRoid có pháp tuyến bị làm đều + ngưỡng bóng cao → mặt không bao giờ có khối**; đã thử hạ màu bóng da + shadingShift −0,3 → không đổi. Bước kế: tính lại pháp tuyến mặt (hoặc trộn 50% pháp tuyến hình học) + mặt nạ bóng mũi/ hốc mắt, thử trên 3 mẫu.
4. **Texture CC0 cho đá/ đất/ gỗ** (3a) — lượt kế, phối hợp phim-kien-truc.
5. Bóng mềm + khí quyển (2b, 2c), cỏ instancing (3b), HDRI (3c).
6. FX nhiều lớp (4) — phim-canh-danh.
7. Shader bán tả thực riêng (1d) — đợt lớn khi 2–5 xong.

## Nhật ký
- 02/01/2027 (phim-kien-truc): bước 4 phần kiến trúc — texture CC0 ambientCG (ngói, vôi, đá, gạch, gỗ, núi) + MeshStandard nhám cho kiến trúc (ảnh `xuat/anh-thu/KT-V11-texture-truoc-sau.jpg`). Bài học: normal map trên toon 3 bậc gần như không lộ (bóng lượng tử hoá nuốt mất) → kiến trúc phải dùng đổ bóng liên tục; ảnh màu ngói CC0 làm lưu ly thành màu bùn → giữ màu men vẽ tay, chỉ mượn normal.
- 02/01/2027: vải theo loại (ảnh `xuat/anh-thu/vai-truoc-sau.jpg`).
- 02/01/2027: da mềm + bóng ấm, tóc có dải ánh sợi (ảnh `xuat/anh-thu/da-toc-truoc-sau.jpg`).
- 02/01/2027: thử ánh sáng tương phản + bóng da — chưa ăn (xem mục 3), đã trả lại; nút thắt là pháp tuyến mặt VRoid.
- 03/01/2027: chủ dự án chê da bản 02/01 "bóng như đánh bóng/ mài" → lùi độ mềm (toony 0,78), chỉ giữ chút ấm vùng tối + giảm viền sáng da. Bài học: da donghua mờ, khối nhờ ánh sáng + pháp tuyến, KHÔNG nhờ làm mềm gradient. Tóc ánh sợi giữ.
- 03/01/2027: thử KHỐI MẶT — trộn 50% pháp tuyến hình học vào da mặt (2.266 đỉnh/ mẫu) + bóng da mặt sẫm vừa + shadingShift −0,45 → **hình không đổi một điểm ảnh**. Kết luận: mặt bị tô gần hết bằng ánh môi trường (đèn bán cầu/ GI của MToon), đèn hướng góp rất ít → mọi chỉnh pháp tuyến/ bóng vô tác dụng. **Bước kế (mục 2a): cho nhân vật giảm GI (MToon `giEqualizationFactor`/ ánh bán cầu riêng cho nhân vật), tăng đèn chính chếch → rồi mới bật lại khối mặt.** Đã trả code về như cũ.
- 03/01/2027: **KHỐI MẶT ĐẠT** — nút thắt đúng là ánh môi trường: da nhân vật trực tiếp ×1,45 + gián tiếp ×0,55, thêm 50% pháp tuyến hình học ở da mặt → má khuất tối, hàm tách cổ, gò má có khối, da vẫn mờ (ảnh `xuat/anh-thu/khoi-mat-truoc-sau.jpg`). Bước kế: áp cùng cách (giảm gián tiếp) cho tóc/ áo để cả người có khối theo đèn chính; rồi bóng mềm + AO.
- 03/01/2027: áo cũng giảm ánh môi trường (trực tiếp ×1,25, gián tiếp ×0,7) → thân áo có khối theo đèn chính (ảnh `xuat/anh-thu/vai-gi-truoc-sau.jpg`). Tóc chưa đổi (đã có ánh sợi).
- 03/01/2027: tóc giảm ánh môi trường (trực ×1,3, gián ×0,65) → cả người (da, áo, tóc) cùng có khối theo một đèn chính (ảnh `xuat/anh-thu/toc-gi-truoc-sau.jpg`). Bước kế: mặt nạ da trong hậu kỳ (cảnh lạnh không nhuộm lạnh mặt — V7), bóng mềm + AO ở cận.
- 03/01/2027: thử "vải đen không đen tuyệt đối" (nâng màu gốc tối lên 0,04/ 0,015) → 0,04 làm áo đen thành nâu cam (đêm, có điểm ấm)/ xám phẳng (trong nhà); 0,015 không khác → BỎ. Áo đen phẳng trong cảnh tím (mau-dung) là do ánh sáng một tông, không do vật liệu. Mặt nạ da hậu kỳ (V7) đã xong.
