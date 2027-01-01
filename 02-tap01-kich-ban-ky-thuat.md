# Tiên Nghịch — Tập 1 "Ly hương" — KỊCH BẢN KỸ THUẬT (phân cảnh chi tiết)

Bản 1 · 01/01/2027 · dựa trên `02-tap01-kich-ban.md` bản 3 (giữ mạch truyện + thoại đã duyệt; chỉ tách câu T08, T10, T13, T15, T22 thành 2 tệp giọng để cắt hình đúng nhịp).
Cách làm: TÁCH LỚP 2.5D — nhân vật PNG (tư thế chốt / con rối) + bối cảnh ghép nhiều lớp + máy quay, hiệu ứng bằng code (`tool-dung/`). Ảnh AI vẽ mới tối đa ~6/ngày → kịch bản này chỉ cần **5 ảnh Gemini bắt buộc** (+1 có điều kiện, +1 tuỳ chọn).

**Tổng: 48 shot · 128.9 giây · 16:9 1920×1080 · 30 khung/giây.**

---

## 0. Quy ước đọc kịch bản (người dựng đọc phần này trước)

| Ký hiệu | Nghĩa |
|---|---|
| VL, CHA, MẸ, CT, BC, VT | Vương Lâm, Cha, Mẹ, Chú Tư, Bác Cả, Vương Trác. Mã kho: `vuong-lam-15t`, `cha`, `me`, `chu-tu`, `bac-ca`, `vuong-trac` |
| `vuong-lam-15t/dau-2` | Mã tư liệu có thật trong `thu-vien/danh-muc.json` |
| ★`vuong-lam-15t/dau-ngac-nhien` | Tư liệu PHẢI VẼ THÊM (xem mục 3, 6) — mã đặt trước, khi vẽ xong lưu đúng tên này |
| P-c02 … | Ảnh cảnh Gemini vẽ sẵn `thu-vien/canh-ve-san/tap01-c02.png` dùng làm "tấm nền liền" (plate). Luôn phóng ≥106% và đặt khung lệch trái-trên để cắt mất ngôi sao Gemini góc phải dưới |
| B03-chieu … | Bối cảnh ghép (mục 2) + biến thể giờ |
| TOÀN / TRUNG / TCN / CẬN / ĐT | Toàn cảnh (người ≤40% cao khung) / trung cảnh (từ gối trở lên) / trung cận (từ ngực) / cận (vai–đầu) / đặc tả (mắt, tay, đồ vật) |
| Toạ độ `(x%, y%)` | Tính từ góc trên-trái khung. Điểm neo: người toàn thân = giữa hai bàn chân; đầu/bán thân = giữa cổ áo dưới cùng. **Cỡ** = chiều cao hình / chiều cao khung (%) |
| Máy quay | `zoom 100→110%` (100% = khung gốc); `lia trái 3%` = khung dịch sang trái 3% bề ngang (nội dung trôi sang phải); `nâng/hạ` = khung dịch lên/xuống. Easing: `cd` chậm dần (ease-out), `nd` nhanh dần (ease-in), `cdh` chậm-nhanh-chậm (ease-in-out), `đều` tuyến tính |
| Thị sai (parallax) | Khi máy lia/zoom, các lớp dịch theo hệ số: L0 trời 0.1 · L1 xa 0.25 · L2 giữa 0.55 · L3 nhân vật/gần 1.0 · L4 tiền cảnh 1.45 (và mờ nhoè 6–10 px) |
| Rung | `rung 0.3s nhẹ` = biên độ 4 px, tần số 18 Hz, tắt dần; `vừa` = 10 px; `mạnh` = 22 px |
| Âm lượng | dB so với đỉnh. Thoại chuẩn −6 dB; nhạc nền −20 dB khi có thoại (tự hạ "ducking" 6 dB), −12 dB khi không thoại; tiếng động −12…−18 dB |
| Thời điểm trong shot | Giây tính từ đầu shot (0.0s). Mốc chung trong cột tiêu đề là giờ tuyệt đối của phim |

Mọi nhân vật nền trắng phải qua **lớp phủ ánh sáng theo giờ** của bối cảnh (mục 1.2): nhân màu + viền sáng (rim) phía nguồn sáng + bóng đổ mềm dưới chân (elip đen 35%, mờ 14 px). Không có nhân vật nào được "dán phẳng" không bóng.

---

## 1. Định hướng hình ảnh toàn tập

### 1.1 Mạch cảm xúc → bảng màu (mỗi đoạn một "nhiệt độ")

| Đoạn | Shot | Cảm xúc | Màu chủ (hex) | Ánh sáng | Bão hoà / tương phản |
|---|---|---|---|---|---|
| A. Móc câu | S01A–S01C | huyền bí, kỳ vĩ | nền #0B1430, trăng #F4F1E0, vệt kiếm #6FD3FF / lõi #FFFFFF, viền mây #2A5CFF | trăng ngược sáng sau lưng nhân vật, viền lam | tương phản cao, đen sâu |
| B. Chiều làng | S02A–S03B | mơ mộng, yên bình | trời #F7B267→#F4845F, bóng tím #6B4E71, nắng #FFE3A3 | nắng xiên thấp bên TRÁI khung (mặt trời lặn phía làng), viền vàng cam lên tóc/má | bão hoà +10%, tương phản vừa |
| C. Tối ấm | S04A–S09 | ấm áp gia đình → sững sờ | đèn dầu #FFB547, bóng #2B1E2F, trời #3D2C5E | đèn dầu thấp ở giữa bàn → sáng từ dưới lên mặt, bóng lớn trên vách | bão hoà 0, vùng tối nâu tím (không đen tuyền) |
| D. Đêm lạnh | S10B, S12 | mơ ước, suy tư | #1B2A4A, trăng #BFD4F2, điểm ấm #E8A75A (đèn ngoài sân) | trăng xanh qua cửa sổ giấy, một điểm ấm nhỏ đối lập | bão hoà −15% |
| E. Lễ hội đỏ | S13A–S15B | rộn ràng, hãnh diện | đèn lồng #D7263D, vàng #F2C14E, nắng #FFD8A8 | nắng chiều + đèn lồng đỏ, nhiều điểm sáng bokeh | bão hoà +15% |
| F1. Đối đầu | S16A–S17 | ngột ngạt | như E nhưng kéo lạnh: bóng #3A1F3D, highlight vàng chói sau lưng VT | NGƯỢC SÁNG sau BC/VT (mặt họ tối hơn 1 bậc) | tương phản +20% |
| F2. Im lặng | S18 | nén giận, kiên định | khử màu 40%, chỉ giữ đỏ đèn lồng mờ ở nền | ánh sáng phẳng trên mặt VL, nền tối dần (vignette 35%) | bão hoà −40% |
| F3. Lời thề | S19A–S19C | ấm, quyết tâm | đỏ đèn lồng #C2283A + vàng ấm #FFC46B lên mặt VL | đèn lồng bên PHẢI hắt lên mặt VL đang nhìn phải | bão hoà +5% |
| F4. Đêm tàn | S20A–S20B | lạnh, cay đắng | #1A1423, đèn #B3122E tắt dần → đen | đèn tắt lần lượt, cuối cùng chỉ còn trăng mờ | bão hoà −25% |
| G. Ly hương | S21A–S24B | lưu luyến | sương #A9B8C4, bóng #6E8596, trắng xám #E6EEF2 | sáng tán xạ, không bóng gắt; sương dày lớp xa | bão hoà −30%, tương phản thấp |
| G'. Hy vọng | S24C | mở ra | nắng lên #FFE9B0 xuyên sương, vệt kiếm #6FD3FF | tia nắng từ PHẢI (phía núi/Hằng Nhạc) | bão hoà về 0 |
| H. Nhá tập sau | S25A–S25B | bí ẩn | lam bạc #C9D6DF, mây trắng #F5F7FA, đá #5B6670 | sáng đỉnh núi, bậc đá chìm sương | tương phản thấp, đen nâng |

Quy tắc chung: tông màu cuối mỗi shot chuyển mượt sang shot sau trong cùng đoạn; giữa các đoạn được "nhảy" màu có chủ đích (A→B khớp hình lam→cam; F4→G qua màn đen 0.4s).

### 1.2 Lớp phủ ánh sáng theo giờ (đặt sẵn trong công cụ dựng, gọi bằng tên)

| Tên giờ | Nhân màu nhân vật | Viền sáng (rim) | Hướng nguồn | Bóng đổ |
|---|---|---|---|---|
| `chieu` | #FFD9A8 nhân 18% | #FFB36B, dày 3 px, phía trái | trái-trên 20° | dài 1.6× về phải |
| `chang-vang` | #E7A07A 22% + tím #6B4E71 10% vùng tối | #FF9E5E 2 px trái | trái thấp | dài, mờ |
| `toi-den-dau` | #FFB547 25%, nửa mặt xa đèn tối 30% | #FFC46B 3 px phía đèn | đèn (ghi theo shot) | ngắn, đậm, đổ lên vách |
| `dem-trang` | #9DB6E0 30%, giảm sáng 35% | #CFE0FF 2 px | trên-phải | mờ, lam |
| `le-hoi` | #FFD0A0 15% + đỏ #D7263D 8% | #FF6B5E 2 px | đèn lồng nhiều hướng | mềm |
| `nguoc-sang` | giảm sáng 25% | #FFF1C9 5 px, phát sáng (glow 12 px) | sau lưng | về phía máy |
| `suong-sang` | #C9D3DA 20%, bão hoà −30% | không | tán xạ | rất mờ |

### 1.3 Nhịp dựng
- Trung bình 2.7 s/shot. Đoạn yên bình (B, C đầu, G) 3–5 s; cao trào F 0.8–3.4 s; tối đa 5.4 s (S14).
- **Cắt theo thoại kiểu J/L**: tiếng của shot sau vào trước hình 0.2–0.6 s (vó ngựa S06, gà gáy S13A) — giúp phim liền mạch, đỡ cảm giác "trình chiếu".
- Không cắt giữa câu trừ khi chủ ý (S02, S22A→S22B). Mỗi shot giữ ít nhất 0.3 s sau khi câu thoại hết rồi mới cắt (trừ cắt nhanh F).
- Không có khung hình nào đứng im tuyệt đối: tối thiểu thở (nhân vật nhún 0.6% chiều cao, chu kỳ 3.2 s) + máy trôi 1–2% + một chuyển động môi trường (khói, lá, tóc, đèn).
- Cảm giác anime: chuyển động máy có **đầu–cuối dứt khoát** (cdh hoặc cd), không trôi đều lửng lơ; khi đổi biểu cảm thì đổi tức thì + nhún 2 khung (giống chuyển key anime), không mờ chéo hai đầu.

### 1.4 Quy tắc góc máy
- **Trục hành trình (luật số 1 của tập):** "thế giới bên ngoài / núi / Hằng Nhạc Phái" luôn ở **BÊN PHẢI** khung. VL nhìn/đi về phải = khát vọng. Người từ ngoài đến (CT, BC, VT) đi vào **từ phải sang trái**. Rời làng: xe đi **trái → phải**. Ngoái nhìn làng = nhìn về **trái** (S24A).
- **Trục 180° hội thoại:** VL ở trái nhìn phải; người lớn/đối thủ ở phải nhìn trái. Không vượt trục. Riêng bữa cơm (S05–S09) trục là đường nối CT ↔ CHA–MẸ: CT bên phải nhìn trái, CHA MẸ bên trái nhìn phải, VL ở giữa-trái.
- **Cỡ cảnh leo dần theo cảm xúc**: mỗi cụm mở bằng TOÀN (định vị), vào TRUNG, chốt bằng CẬN/ĐT. Không cắt hai shot liền cùng nhân vật cùng cỡ cùng góc (lỗi nhảy hình) — đổi ít nhất một cỡ hoặc góc ≥30°.
- **Góc thể hiện quyền lực:** BC/VT luôn góc thấp nhìn lên (S15A, S16B, S17); VL khi bị sỉ nhục quay **ngang tầm mắt** (không hạ thấp VL — cậu không yếu, chỉ im lặng). Cuối tập VL góc thấp nhẹ 10° (S24B) = lớn lên.
- **Bố cục 1/3:** mắt nhân vật nằm trên đường 1/3 trên (y≈33%); chừa khoảng nhìn về phía mắt hướng tới (nhìn phải → đặt ở x≈33%).
- Đầu/thân cắt đúng chỗ: không cắt ngang khớp (cổ, gối, cổ tay, cổ chân).

### 1.5 Chữ trên hình / phụ đề
- Phông: **Be Vietnam Pro** (giấy phép OFL, miễn phí, đủ dấu) cho phụ đề; **Noto Serif** Bold (OFL) cho tiêu đề/chú thích; chữ Hán 仙逆 dùng **Noto Serif SC** (OFL). Dự phòng: `C:/Windows/Fonts/arial.ttf`.
- Phụ đề thoại: trắng #FFFFFF, viền đen 3 px, bóng đổ 40% lệch 2 px; cao chữ 46 px (4.2% H); căn giữa, đáy chữ cách đáy khung 86 px (8% H); tối đa 2 dòng × 38 ký tự.
- Lời dẫn truyện: màu ngà #F3E6C4, cùng kiểu. Lời nghĩ trong đầu: chữ nghiêng. Tiếng vọng/hồi ức (S24A): chữ nghiêng, độ mờ 70%.
- Phụ đề hiện đúng lúc tiếng bắt đầu (−0.05 s), tắt sau tiếng +0.3 s; mờ vào/ra 0.1 s; không vắt qua điểm cắt cảnh (nếu câu vắt, ngắt ở dấu "…").
- Chú thích địa điểm/thời gian ("Triệu quốc — một ngôi làng nhỏ", "Nửa tháng sau"): Noto Serif 40 px, màu #F3E6C4, góc trái dưới (x 6%, y 84%), chữ hiện từng chữ cái 0.03 s/ký tự, có gạch mảnh 1 px dài 18% bề ngang chạy ra trước chữ.
- Logo cuối: "TIÊN NGHỊCH" Noto Serif Black 150 px, mạ vàng gradient #FFF3C4→#C99A3A, viền tối 2 px, nét mực loang phía sau; dưới là "Tập 1: Ly hương" 48 px; phía sau mờ 15% chữ Hán 仙逆 cỡ 420 px.

### 1.6 Nhạc chủ đề (dùng nhạc miễn phí cho thương mại: YouTube Audio Library / Pixabay Music / Freesound CC0 — ghi lại nguồn vào `thu-vien/GHI-CONG.md`)

| Mã | Tên | Chất liệu | Dùng ở |
|---|---|---|---|
| M1 | "Tiên giới" | chuông ngân (bell/celesta), pad dây cao, hợp xướng "aah" xa | S01, S10B, S24C (bản hùng tráng), S25 |
| M2 | "Làng quê" | sáo trúc độc tấu + đàn tranh rải, gió | S02–S05 |
| M3 | "Ơn nghĩa" | nhị hồ ấm + đàn dây trầm, tiết tấu chậm | S07–S11 |
| M4 | "Lễ hội" | trống, chiêng, kèn xô-na, phách | S13–S15 |
| M5 | "Đối đầu" | trống thấp (taiko), dây pizzicato, drone u u | S16–S17 (căng), tắt hẳn ở S18, S20 trầm |
| M6 | "Ly hương" | sáo buồn solo + đàn tranh, có khoảng lặng | S21–S24A; S24B chuyển trống dồn + M1 |

Nếu chỉ kiếm được 3 bản: gộp M1+M6 (một bản tiên hiệp buồn-hùng), M2+M3 (sáo/nhị làng quê), M4+M5 (trống lễ hội cắt lấy đoạn trống trầm cho đối đầu).

---

## 2. Danh mục BỐI CẢNH cần ghép

Mỗi bối cảnh = 5 lớp: **L0 trời** · **L1 xa** · **L2 giữa** · **L3 gần (mặt bằng nhân vật đứng)** · **L4 tiền cảnh** (mờ, che mép khung). Công thức lưu ở `thu-vien/boi-canh/<mã>.json` (định dạng do phiên `phim-lop` làm). Biến thể giờ = cùng đồ vật, đổi L0 + lớp phủ giờ + bật/tắt nguồn sáng.

| Mã | Lớp đồ vật | Giờ (biến thể) | Shot dùng | Thay thế tạm |
|---|---|---|---|---|
| **B01 troi-dem-trang** | L0 trời đêm gradient #050A1E→#14224A + sao; trăng tròn khổng lồ (đường kính 46% H) có quầng; L1 dãy núi đen răng cưa 2 lớp (lớp sau lam đậm #1C2B55, lớp trước đen #070B18); L2 mây mỏng ngang trăng (2–3 dải, cắt được để "xé đôi"); L3 rặng cây/mái làng bóng đen ở đáy khung; L4 — | đêm | S01A, S01B, S01C, (S10B dùng lại mây, đổi tông vàng) | P-c01 (cắt lớp trăng/núi bằng tay nếu cần) |
| **B02 duong-lang** | L0 trời chiều + mây vệt; L1 núi xa tím mờ, con đường mòn uốn vào khe núi (BÊN PHẢI); L2 ruộng bậc thang ánh nước, 2–3 nhà mái ngói có khói bếp; L3 đường đất, bờ cỏ, hàng rào tre; L4 cỏ lau đung đưa mép trái-dưới | chiều | S02A, S02B, S03A (nền mờ), S03B | P-c02, P-c03 |
| **B03 nha-vuong-lam-san** | L0 trời; L1 mái ngói nhà hàng xóm, cây xa; L2 nhà chính mái ngói cong, vách gỗ, cửa giấy, hiên treo ngô/ớt khô, đèn lồng giấy; L3 sân đất nện, bàn gỗ vuông, ghế đẩu, chồng gỗ, bàn bào, tượng gỗ khắc dở, vụn gỗ, chum nước; L4 cột hiên / khung cửa / gỗ dựng mép | `chang-vang` (S04A, S04B), `toi-den-dau` (S05–S11), `dem-trang` (S12 nhìn từ trong ra) | S04A, S04B, S05A, S05B, S07A, S07B, S08A, S08B, S09, S10A, S11 | P-c04, P-c05 |
| **B04 nha-vuong-lam-trong** | L0 — (trong nhà); L1 vách gỗ tối; L2 cửa sổ giấy song gỗ ô vuông, ánh trăng xuyên qua (giấy sáng #BFD4F2), bóng hai người cụng chén in lên giấy (bóng do code dựng từ `cha/toan-than-nghieng` + `chu-tu/toan-than-nghieng-guong`, tô đen, mờ 4 px); L3 giường gỗ, gối vải, chăn chàm; L4 mép màn treo | `dem-trang` | S12 | — (phải ghép) |
| **B05 cong-nha** | L0 trời; L1 mái nhà làng, cây; L2 tường đất vàng, cổng gỗ hai cánh mái ngói nhỏ, hai đèn lồng đỏ treo cổng; L3 đường đất trước cổng, vết bánh xe; L4 cành cây/ bụi tre mép trái | `chang-vang` tím (S06), sáng `le-hoi` (S13A, S13B), `suong-sang` (S21A, S21B, S22A–S22C) | S06, S13A, S13B, S21A, S21B, S22A, S22B, S22C | — |
| **B06 quang-truong-tiec** | L0 trời chiều; L1 mái làng + cây đa cổ thụ; L2 hàng trăm mâm cỗ bàn tròn (nhân bản 1 mâm + biến tấu màu khăn), dây đèn lồng đỏ giăng chéo, cờ phướn; L3 đám đông dân làng (bóng/ người phụ G5 nhân bản, đổi màu áo, mờ dần theo xa); L4 cột đèn lồng gần, mép bàn | `le-hoi` chiều (S14), đêm tàn (S20A) | S14, S20A | — |
| **B06b goc-sau-quang-truong** | L1 tường gạch xám, mái hiên; L2 một chuỗi đèn lồng đỏ bên PHẢI khung; L3 nền lát đá, chum, góc tường; L4 tán lá tối mép trên | `le-hoi` tối dần (chạng vạng đỏ) | S18 (nền mờ), S19A, S19B, S19C, S20B | B06 đổi góc |
| **B07 dau-lang** | L0 trời; L1 đồi xa; L2 cổng làng gỗ có biển chữ (không viết chữ thật — vệt mực), cây đa, đá mốc; L3 đường đất rộng, phiến đá lát thưa; L4 bụi cỏ, cột cổng | `chieu` + `nguoc-sang` (S15A–S17), `suong-sang` (S23A) | S15A, S15B, S16A, S16B, S17, S23A | P-c16 (là phố lát đá — chỉ dùng ở S16B với DOF mạnh) |
| **B08 duong-nui** | L0 trời sương sáng dần; L1 núi xa nhiều lớp chồng (kiểu tranh thuỷ mặc nhạt, 4 lớp sương); L2 vách núi, thông; L3 đường đất men sườn núi; L4 cành thông mép trên | `suong-sang` → nắng lên | S24A, S24B, S24C | — |
| **B09 cong-hang-nhac** | L0 trời lam bạc; L1 đỉnh núi chọc mây, thấp thoáng mái điện; L2 cổng sơn môn đá (chưa có chữ), biển mờ sương; L3 bậc đá dài dẫn lên, rêu; L4 sương trôi + cành tùng | sáng sương | S25A | — |
| **B10 khong-gian-mo** | Lớp mây vàng kim mờ (tái dùng mây B01 đổi tông #FFE3A3), tia sáng, bóng tiên nhân bay | — | S10B (lồng trên S10A) | — |

Đồ vật cần tìm cho các bối cảnh xem mục 6.2.

---

## 3. Danh mục TƯ THẾ / BIỂU CẢM nhân vật

Kho hiện có (từ tờ mẫu, đã tách nền): mỗi nhân vật 4 thân (`toan-than-thang`, `-nghieng` nhìn trái, `-nghieng-guong` nhìn phải, `-sau`) + 3 đầu (+ bản gương). **Lưu ý độ nét:** thân cao ~640 px, đầu ~190–270 px → dùng TOÀN/TRUNG thoải mái; CẬN phải phóng 2.5–3× sẽ mờ → các cận quan trọng của VL lấy từ ảnh vẽ mới khổ lớn (G1), cận nhân vật khác giữ ở cỡ TCN (đầu ≤ 38% H, phóng ≤ 2×) + nền mờ sâu để mắt người xem không soi nét (xem mục 7, quyết định 1).

Kỹ thuật tận dụng (thay vì vẽ mới): **ghép đầu lên thân** (đầu bán thân đặt lên cổ thân toàn thân, che mối nối bằng cổ áo), **lật gương**, **quay lưng** (`-sau`), **bóng đen** (silhouette ngược sáng), **người ngoài khung** (chỉ nghe tiếng / thấy mép tay áo), **cắt đặc tả** (tay, mắt) thay cho tư thế khó, **con rối** (xoay đầu ±8°, gật, nghiêng người, tay xoay khớp vai/khuỷu nếu rig của `phim-lop` đạt).

### 3.1 Bảng tư thế theo nhân vật

✅ = đã có trong kho · 🧩 = tạo bằng ghép/con rối/code từ cái đã có · ★ = phải vẽ mới (mã ảnh Gemini G1–G7)

**Vương Lâm (`vuong-lam-15t`)**

| Mã dùng | Mô tả | Nguồn | Shot |
|---|---|---|---|
| `toan-than-thang` | đứng thẳng cầm sách | ✅ | S19B (thân, ghép đầu) |
| `toan-than-nghieng-guong` | đứng nghiêng nhìn phải | ✅ | S05A, S07A, S11 (con rối quỳ), S20A, S24A (thân) |
| `toan-than-sau` | quay lưng | ✅ | S20B (VL bị bỏ lại, nhìn từ sau), S22C (vai tiền cảnh) |
| `dau-1` | bình thường, mỉm nhẹ, nhìn thẳng | ✅ | S05B (trước khi cười), S07A |
| `dau-2` | quyết tâm, nhìn phải | ✅ | S19B, S24B |
| `dau-2-guong` | quyết tâm, nhìn trái | ✅ | (dự phòng) |
| `dau-3` / `dau-3-guong` | buồn, nhìn trái/phải | ✅ | S20A (gương = nhìn phải), S24A (`dau-3` = ngoái trái, tạm) |
| 🧩 ngồi bên đường nhìn trời | | P-c02 | S02B |
| 🧩 cận nhìn xa | | P-c03 hoặc `dau-2`/`dau-1` phóng (tạm) | S03A |
| 🧩 nằm trên gối | `dau-1` xoay −78°, mắt nhắm/mở bằng ★`dau-nham-mat` | ghép | S12 |
| 🧩 quỳ dập đầu | con rối `toan-than-nghieng-guong`: gập gối + gập hông; nếu xấu → ★G6 | con rối / G6 | S11 |
| ★`dau-ngac-nhien` | ngơ ngác, mắt mở to, môi hé, 3/4 nhìn phải | G1 | S10A |
| ★`dau-cuoi-tuoi` | cười tươi rạng rỡ, 3/4 nhìn phải | G1 | S05B, S07B |
| ★`dau-nhin-sau` | mặt tĩnh lạnh, mắt đen sâu nhìn THẲNG ống kính, môi mím, khổ lớn | G1 | **S18** (đinh) |
| ★`dau-nham-mat` | nhắm mắt bình thản (dùng cho chớp mắt mọi cận + nằm) | G1 | S12, chớp mắt |
| ★`dau-ngoai-lai` | nhìn qua vai trái về sau, buồn lưu luyến | G1 | S24A |
| ★`mat-dac-ta` | dải hai mắt cực cận 3/4 phải, khổ ngang 16:9 | G1 | S10C, S24B (cuối) |
| ★`tay/vl-nam-mo` / ★`tay/vl-nam-siet` | nắm tay thiếu niên, ống tay xám nâu | G2 | S19A |

**Cha (`cha`)** — tờ mẫu cầm tẩu kiểu Tây: chỉ dùng thân `-nghieng`/`-sau` (tay không cầm tẩu), tẩu tre gắn bằng đạo cụ ★`dao-cu/tau-tre`.

| Mã dùng | Mô tả | Nguồn | Shot |
|---|---|---|---|
| ngồi ghế hút tẩu (cả cảnh) | | P-c04 (tẩu nõ đồng dài — chấp nhận được) | S04B |
| `toan-than-nghieng-guong` + đầu | đứng nhìn phải | ✅🧩 | S15B (thân), S23B (tạm) |
| `toan-than-nghieng` + `dau-2` | đứng nhìn trái, nghiêm | ✅🧩 | S22C |
| `toan-than-sau` | lưng | ✅ | S19B (vai tiền cảnh), S23A |
| `dau-1` | cười lớn | ✅ | S05A (nếu ghép) |
| `dau-3` / `dau-3-guong` | rưng rưng: `dau-3` nhìn trái (về VL); `dau-3-guong` = quay mặt đi | ✅ | S19C; S22C |
| tay áo nâu mép khung | cắt từ `cha/toan-than-thang` (cánh tay phải, phần không có tẩu) | 🧩 | S11 |
| ★`cha/dau-sung-so-tau` | cận, tẩu tre khựng gần môi, mắt mở to, nhìn phải | G3 | **S09** |
| ★`cha/dau-cuoi-guong` | cười gượng, khoé miệng kéo, mắt không cười, nhìn phải | G3 | S15B |
| ★`cha/dau-nghieng-rit-tau` | nghiêng nhìn phải, ngậm tẩu tre rít, mắt nheo ướt, nếp nhăn sâu | G3 | **S23B** |

**Mẹ (`me`)** — áo tờ mẫu có vá: chỉ dùng TOÀN hoặc bán thân thấy cổ áo.

| Mã | Nguồn | Shot |
|---|---|---|
| `toan-than-nghieng-guong` | ✅ | S05A (ghép nếu không dùng P-c05) |
| `toan-than-sau` | ✅ | S23A |
| `dau-1` cười hiền | ✅ | S05A |
| `dau-3` khóc, nhìn trái (về VL) | ✅ | S22B |
| ★`tay/me-trao-tay-nai` | G2 | S22A |

**Chú Tư (`chu-tu`)**

| Mã | Nguồn | Shot |
|---|---|---|
| `toan-than-nghieng` (nhìn trái) | ✅ | S06, S11, S21B |
| `toan-than-thang` + `dau-1` cười lớn | ✅🧩 | S06 (vẫy = con rối xoay tay phải) |
| `dau-3` mỉm cười nhìn trái | ✅ | S07A, S10B (ngoài khung) |
| `dau-2` nghiêm | ✅ | S08A, S08B, S21B |
| ★`tay/ct-xoa-dau` | G2 | S07A |

**Bác Cả (`bac-ca`)**

| Mã | Nguồn | Shot |
|---|---|---|
| `toan-than-nghieng` (nhìn trái) + `dau-1` cười xã giao | ✅🧩 | S15A |
| `toan-than-thang` + `dau-3` cười đắc ý | ✅🧩 | S17 |
| tay đặt lên vai VT | con rối: cánh tay phải BC xoay 55° ra phía VT | 🧩 | S17 |

**Vương Trác (`vuong-trac`)**

| Mã | Nguồn | Shot |
|---|---|---|
| bước xuống xe ngược sáng | P-c16 (góc thấp sẵn) hoặc `toan-than-thang` trên B07 | S16B |
| chân bước xuống bậc | cắt phần dưới `toan-than-nghieng` | 🧩 | S16A |
| `toan-than-thang` + `dau-1` nhếch mép → hất cằm (xoay đầu −6°, nâng 2%) | ✅🧩 | S17 |
| `toan-than-nghieng` + `dau-3` cười đắc ý nhìn trái (thì thầm) | ✅🧩 | S20A |
| giọng vọng (không hình) | — | S24A |

**Vai phụ không tờ mẫu**
- Bóng tiên nhân: BÓNG ĐEN ngược sáng (code: tô đen thân `vuong-trac/toan-than-nghieng-guong`, kéo áo bay bằng biến dạng, thêm thanh kiếm hình thoi dài) — hoặc dùng sẵn P-c01. Không lộ mặt.
- Dân làng: ★G5 (6 người) → nhân bản, đổi màu áo, lật gương → đám đông.
- Tam tổ phụ: dùng ông cụ chống gậy trong G5, xuất hiện thoáng ở S14 (không thoại).

### 3.2 Ảnh phải vẽ thêm — theo ưu tiên (chi tiết lời nhắc ở mục 6.1)

| Ưu tiên | Mã ảnh | Nội dung (1 ảnh Gemini = nhiều tư liệu) | Phục vụ shot | Nếu chưa có thì… |
|---|---|---|---|---|
| 1 | **G1** | Tờ 6 đầu lớn VL: ngạc nhiên, cười tươi, nhìn sâu thẳng ống kính, nhắm mắt, ngoái lại, dải mắt cực cận | S05B, S07B, S10A, S10C, S12, S18, S24A, S24B | dùng `dau-1/2/3` phóng to — S18 sẽ yếu rõ |
| 2 | **G3** | Tờ 3 đầu Cha: sững sờ cầm tẩu tre, cười gượng, nghiêng rít tẩu | S09, S15B, S23B | S09 dùng `cha/dau-2` + tẩu đạo cụ; S23B dùng `cha/toan-than-sau` |
| 3 | **G2** | Tờ tay & đạo cụ: tay CT xoa đầu, nắm tay VL mở/siết, tay mẹ trao tay nải, 2 cuốn sách đóng chỉ, tẩu tre dài, khoai lang nướng, chén rượu | S07A, S07B, S19A, S22A, S09 | bỏ đặc tả, đổi sang trung cảnh |
| 4 | **G4** | Xe ngựa gỗ của CT (nghiêng, sau) + ngựa nâu (nghiêng, đầu cận) + xe sang của BC (nghiêng) | S06, S15A, S21B, S23A, S24A, S24C | dùng tiếng vó ngựa + xe ngoài khung, chỉ thấy bóng |
| 5 | **G5** | 6 dân làng toàn thân (gồm ông cụ chống gậy) | S13A, S13B, S14 | đám đông = bóng mờ nhân bản từ thân CHA/MẸ/CT đổi màu |
| 6 (có điều kiện) | G6 | VL quỳ dập đầu (nghiêng phải) + quỳ thẳng lưng | S11 | chỉ vẽ nếu con rối cúi lạy xấu |
| 7 (tuỳ chọn) | G7 | Mẹ trung cảnh, áo không vá, ôm tay nải khóc | S22B | dùng `me/dau-3-guong` |

→ **Bắt buộc 5 ảnh (G1–G5) = 1 ngày hạn mức Gemini.** G6/G7 làm ngày sau nếu cần.

---

## 4. PHÂN CẢNH TỪNG SHOT

### 4.0 Bảng tổng (48 shot · 128.9 s)

| Shot | Cảnh gốc | Giây | Mốc | Cỡ · góc | Nội dung ngắn | Thoại |
|---|---|---|---|---|---|---|
| S01A | 1 | 2.2 | 00:00.0 | TOÀN · thấp | trăng khổng lồ trên núi đen | T01 vào |
| S01B | 1 | 1.6 | 00:02.2 | TOÀN · thấp | bóng tiên nhân phi kiếm lao ngang trăng | T01 |
| S01C | 1 | 0.8 | 00:03.8 | ĐT | vệt sáng quét kín khung → khớp hình | T01 hết |
| S02A | 2 | 2.6 | 00:04.6 | TOÀN · ngang | vệt mây chiều, thung lũng làng | T02 vào, chữ "Triệu quốc" |
| S02B | 2 | 3.2 | 00:07.2 | TOÀN · ngang | VL ngồi bên đường nhìn trời | T02 |
| S03A | 3 | 3.2 | 00:10.4 | CẬN · ngang | mặt VL, zoom vào mắt | T03 |
| S03B | 3 | 1.6 | 00:13.6 | TOÀN · POV | đường mòn khuất vào núi | — |
| S04A | 4 | 1.4 | 00:15.2 | TOÀN · cao nhẹ | nhà thợ mộc chạng vạng | — |
| S04B | 4 | 4.6 | 00:16.6 | TRUNG · ngang | CHA hút tẩu giữa sân gỗ | T04 |
| S05A | 5 | 4.2 | 00:21.2 | TRUNG · ngang | bữa cơm, MẸ gắp thịt | T05 |
| S05B | 5 | 1.2 | 00:25.4 | CẬN | VL ngẩng lên cười | — |
| S06 | 6 | 3.4 | 00:26.6 | TOÀN→TRUNG | xe ngựa tới cổng, CT nhảy xuống | T06 |
| S07A | 7 | 2.6 | 00:30.0 | TCN | CT xoa đầu VL | T07 |
| S07B | 7 | 1.2 | 00:32.6 | ĐT→CẬN | sách đóng chỉ, VL ôm vào ngực | — |
| S08A | 8 | 2.2 | 00:33.8 | TRUNG · ngang | CT nghiêm mặt, máy vòng | T08a |
| S08B | 8 | 3.2 | 00:36.0 | TCN · thấp nhẹ | CT báo tin nhường suất | T08b |
| S09 | 9 | 3.0 | 00:39.2 | CẬN | CHA sững người, tẩu khựng | T09 |
| S10A | 10 | 2.2 | 00:42.2 | CẬN | VL ngơ ngác | T10a |
| S10B | 10 | 3.5 | 00:44.4 | TOÀN tưởng tượng | tiên nhân bay giữa mây vàng | T10b |
| S10C | 10 | 1.0 | 00:47.9 | ĐT | mắt VL phản chiếu vệt sáng | — |
| S11 | 11 | 4.2 | 00:48.9 | TRUNG · thấp | VL quỳ dập đầu trước CT | T11 |
| S12 | 12 | 3.6 | 00:53.1 | TCN · nghiêng | đêm, VL nằm, bóng cụng chén trên cửa giấy | T12 |
| S13A | 13 | 2.6 | 00:56.7 | TOÀN · lia | dân làng mang quà tới cổng | T13a |
| S13B | 13 | 2.4 | 00:59.3 | TRUNG | hai người thì thầm ghen tị | T13b |
| S14 | 14 | 5.4 | 01:01.7 | TOÀN · cao→ngang | quảng trường trăm mâm, đèn lồng | T14 |
| S15A | 15 | 2.8 | 01:07.1 | TRUNG · thấp | BC xuống xe chắp tay | T15a |
| S15B | 15 | 2.4 | 01:09.9 | TCN | CHA cười gượng | T15b |
| S16A | 16 | 0.8 | 01:12.3 | ĐT · thấp | giày trắng bước xuống bậc xe | — |
| S16B | 16 | 3.4 | 01:13.1 | TRUNG · rất thấp | VT ngược sáng, nhìn xuống | T16 |
| S17 | 17 | 4.0 | 01:16.5 | TRUNG · thấp | BC đặt tay vai VT, VT hất cằm | T17 |
| S18 | 18 | 3.4 | 01:20.5 | CẬN→ĐT | VL nhìn thẳng, im lặng | — |
| S19A | 19 | 1.0 | 01:23.9 | ĐT | nắm tay siết | — |
| S19B | 19 | 4.2 | 01:24.9 | TCN · qua vai CHA | VL ngẩng nhìn cha, thề | T19 |
| S19C | 19 | 1.4 | 01:29.1 | CẬN | CHA rưng rưng | — |
| S20A | 20 | 3.4 | 01:30.5 | TRUNG | đèn tắt dần, VT ghé tai thì thầm | T20 |
| S20B | 20 | 2.0 | 01:33.9 | TOÀN · sau lưng | VT bỏ đi, VL một mình, đèn cuối tắt | — |
| S21A | 21 | 1.2 | 01:35.9 | — | đen → "Nửa tháng sau" → sương | — |
| S21B | 21 | 4.4 | 01:37.1 | TRUNG | CT ghìm xe trong sương | T21 |
| S22A | 22 | 2.0 | 01:41.5 | ĐT | tay mẹ trao tay nải, nước mắt rơi | T22a vào |
| S22B | 22 | 1.8 | 01:43.5 | CẬN | MẸ khóc | T22a |
| S22C | 22 | 2.8 | 01:45.3 | TRUNG · qua vai VL | CHA dặn | T22b |
| S23A | 23 | 4.4 | 01:48.1 | TOÀN · sau lưng | cha mẹ nhìn xe đi xa, máy kéo lùi | — |
| S23B | 23 | 2.6 | 01:52.5 | CẬN · nghiêng | CHA rít tẩu, nếp nhăn | — |
| S24A | 24 | 2.6 | 01:55.1 | TCN | VL ngoái nhìn làng | T24 (vọng) |
| S24B | 24 | 2.4 | 01:57.7 | CẬN→ĐT · thấp nhẹ | VL quay ra trước, mắt kiên định | — |
| S24C | 24 | 3.6 | 02:00.1 | TOÀN | xe trên đường núi, vệt kiếm, logo | chữ logo |
| S25A | 25 | 4.4 | 02:03.7 | TOÀN · thấp | cổng Hằng Nhạc mờ sương, bậc đá | T25, chữ |
| S25B | 25 | 0.8 | 02:08.1 | — | đen, tiếng ngân | — |

Đường cắt dự phòng (nếu muốn ≤118 s): bỏ S03B, S10C, S16A, S19C, S22B (−8.0 s) — bớt "chất" nhưng mạch truyện còn nguyên.

---

### ĐOẠN A — MÓC CÂU (00:00.0–00:04.6) · nhạc M1

#### S01A · 2.2s · 00:00.0–00:02.2 · B01 troi-dem-trang · ĐÊM
- **Cỡ/góc:** TOÀN · góc thấp ngửa ~20°, nhìn thẳng.
- **Lớp:** L0 trời đêm + sao (40 điểm lấp lánh ngẫu nhiên, chu kỳ 1.5–3 s) · trăng tâm (62%, 38%) đường kính 46% H, quầng #F4F1E0 mờ 60 px · L1 núi lam #1C2B55 đáy ở y 78% · L2 dải mây mỏng ngang trăng ở y 40% · L3 núi đen + ngọn cây bóng đen y 82–100%.
- **Nhân vật:** — (chưa thấy).
- **Máy:** 0.0–2.2s nâng khung 6% (núi tụt xuống) + zoom 100→104%, `cd`.
- **Động:** mây L2 trôi phải 0.8%/s; sao lấp lánh.
- **Hiệu ứng/chuyển:** 0.0–0.6s mở từ ĐEN. Hạt bụi sáng lam li ti (25 hạt) trôi lên.
- **Thoại/chữ:** 0.6s DẪN **T01** "Người ta nói… trên trời có những người biết bay." (nam trầm, chậm, như kể chuyện cổ — vắt sang S01C).
- **Âm:** 0.0 gió đêm núi −24 dB (suốt đoạn A) · 0.3 chuông ngân xa một tiếng −18 dB · M1 pad dây vào 0.0 từ −40 → −22 dB.

#### S01B · 1.6s · 00:02.2–00:03.8 · B01 · ĐÊM
- **Cỡ/góc:** TOÀN · thấp, cùng máy S01A (KHÔNG cắt — tách shot chỉ để đánh dấu hành động).
- **Lớp:** như S01A + lớp **bóng tiên nhân** giữa L2 mây và L1 núi.
- **Nhân vật:** bóng đen tiên nhân đứng trên phi kiếm, nghiêng nhìn phải, cỡ 22% H. Đường bay: 0.0s (−10%, 48%) → 1.2s (112%, 30%) — cắt ngang mặt trăng, chéo lên về PHẢI, `nd` nhẹ. Tà áo + tóc bay ngược phía sau (biến dạng sóng 2 Hz).
- **Máy:** zoom 104→107% `đều`; khi bóng qua tâm trăng (0.55s) **rung 0.25s nhẹ**.
- **Hiệu ứng:** vệt sáng sau kiếm: lõi trắng 6 px + viền lam #6FD3FF 28 px phát sáng, đuôi dài 55% bề ngang, mờ dần sau 0.6s; mây L2 bị **xé đôi** theo đường bay (2 nửa dạt lên/xuống 3% trong 0.4s); 0.55s trăng loé +25% độ sáng 0.15s.
- **Thoại:** T01 tiếp.
- **Âm:** 0.1 kiếm xé gió "vút" (lia âm trái → phải) −10 dB · 0.55 chuông ngân cao −14 dB · M1 thêm hợp xướng "aah" −24 dB.

#### S01C · 0.8s · 00:03.8–00:04.6 · ĐT vệt sáng
- **Cỡ/góc:** ĐẶC TẢ đuôi vệt sáng (máy "đuổi theo" kiếm).
- **Lớp:** nền B01 phóng 140% mờ 20 px; vệt sáng lam to chiếm dải y 40–60%, quét trái → phải.
- **Máy:** lia phải 12% `nd`.
- **Chuyển cảnh:** **KHỚP HÌNH** — 0.4–0.8s vệt lam đổi sang cam #F7B267 và hoá thành **vệt mây chiều** của S02A (cùng vị trí y 40–60%, cùng độ nghiêng); mờ chéo 0.4s giữa hai nền, vệt giữ nguyên chỗ làm "khớp".
- **Thoại:** T01 kết "…biết bay." (~0.5s).
- **Âm:** vút tắt dần; 0.6 gió đêm chuyển sang gió chiều + 1 tiếng chim xa (pre-lap S02A).

### ĐOẠN B — CHIỀU LÀNG (00:04.6–00:15.2) · nhạc M2

#### S02A · 2.6s · 00:04.6–00:07.2 · B02 duong-lang · CHIỀU TÀ (~17h)
- **Cỡ/góc:** TOÀN thung lũng · ngang, hơi cao (máy trên sườn đồi).
- **Lớp:** L0 trời cam #F7B267→#F4845F, vệt mây khớp hình ở y 40–60%; mặt trời lặn ngoài khung TRÁI (quầng mép trái) · L1 núi tím #6B4E71 2 lớp, đường mòn uốn vào khe núi ở (78%, 55%) · L2 ruộng bậc thang ánh nước, 3 nhà mái ngói, 3 cột khói bếp · L3 đường đất chéo từ trái-dưới lên phải · L4 cỏ lau mép trái-dưới (mờ 8 px).
- **Máy:** hạ khung 4% (từ trời xuống làng) + zoom 108→104% (lùi, mở không gian), `cdh`.
- **Động:** khói bếp uốn sang phải, mây trôi 0.5%/s, ruộng lấp lánh, 3 con chim bay trái → phải (0.8–2.4s).
- **Hiệu ứng:** bụi nắng vàng (30 hạt) vùng trái; lớp phủ `chieu`.
- **Thoại/chữ:** 0.2s DẪN **T02** "Vương Lâm, mười lăm tuổi. Cả làng gọi cậu là Thiết Trụ." (ấm; vắt sang S02B). 0.6s chú thích "Triệu quốc — một ngôi làng nhỏ" (gõ dần, giữ hết S02A, mờ ra 0.3s đầu S02B).
- **Âm:** 0.0 M2 sáo trúc vào −14 dB, hạ −20 dB khi có giọng · gió chiều −22 dB · 0.9 chim kêu · 1.8 trâu "nghé" rất xa −30 dB.

#### S02B · 3.2s · 00:07.2–00:10.4 · B02 (P-c02) · CHIỀU
- **Cỡ/góc:** TOÀN thân VL ngồi · ngang tầm người ngồi.
- **Lớp:** P-c02 nền liền (phóng 108%, khung lệch trái-trên 4% để mất ngôi sao) + L4 cỏ lau riêng mép phải-dưới (tạo thị sai).
- **Nhân vật:** VL (có sẵn trong P-c02) ~ (66%, 80%), ngẩng nhìn trời phía PHẢI-trên. Tóc đuôi ngựa lay (biến dạng lưới vùng tóc 4 px, 0.8 Hz); trang sách trên đùi lật nhẹ 1 lần (0.9–1.5s).
- **Máy:** zoom 108→113% vào VL, lia phải 2%, `cd`.
- **Động:** mây trôi; khói code phủ trùng 2 cột khói trên plate; cỏ L4 đung đưa.
- **Hiệu ứng:** 1–2 lá khô bay trái → phải (1.2–3.0s); loé ống kính nhạt mép trái.
- **Thoại:** T02 tiếp, hết ~2.9s.
- **Âm:** gió, M2, 1.0 lật trang sột soạt −20 dB.

#### S03A · 3.2s · 00:10.4–00:13.6 · B02 (P-c03 hoặc ghép) · CHIỀU
- **Cỡ/góc:** CẬN mặt VL 3/4 nhìn PHẢI · ngang tầm mắt.
- **Lớp:** L1 nền làng/núi mờ 18 px · L3 VL: P-c03 nếu mắt nhìn phải; nếu không → `vuong-lam-15t/dau-2` bỏ nét cau (tạm `dau-1`), cỡ 70% H, neo (34%, 100%) · L4 nhánh cỏ mờ mép phải-dưới.
- **Ánh sáng:** `chieu` — nắng hắt má TRÁI (rim cam 4 px), nửa phải mặt tối 1 bậc.
- **Máy:** zoom 100→116% tâm vào mắt (≈ (40%, 36%)), `cd`.
- **Động:** tóc mái lay, thở; 2.3s chớp mắt (★`dau-nham-mat` 3 khung).
- **Hiệu ứng:** bụi nắng trước mặt.
- **Thoại:** 0.1s VL nghĩ (thiếu niên, khẽ, vang nhẹ trong đầu) **T03** "Bên kia núi… là thế giới thế nào?" — phụ đề nghiêng.
- **Âm:** M2 rút còn một nốt sáo dài; gió.

#### S03B · 1.6s · 00:13.6–00:15.2 · B02 · CHIỀU — POV
- **Cỡ/góc:** TOÀN · ngang, góc nhìn của VL về PHẢI.
- **Lớp:** L0 trời · L1 núi tím nhiều lớp sương, khe núi ở (55%, 50%) · L3 đường mòn từ đáy khung uốn vào khe núi, nhỏ dần.
- **Máy:** đẩy tới zoom 100→108% theo con đường, `cd`.
- **Động:** sương khe núi trôi; 1 cánh chim bay vào khe núi (biến mất 1.2s).
- **Chuyển:** **mờ chéo 0.5s** sang S04A (chiều → chạng vạng).
- **Âm:** sáo kết câu; 1.2 chuông chùa rất xa −30 dB (gợi "thế giới bên kia").

### ĐOẠN C — TỐI ẤM Ở NHÀ (00:15.2–00:42.2) · nhạc M2 → M3

#### S04A · 1.4s · 00:15.2–00:16.6 · B03 chang-vang · CHẠNG VẠNG
- **Cỡ/góc:** TOÀN nhà thợ mộc · cao nhẹ 10° (nhìn qua tường rào).
- **Lớp:** L0 trời cam→tím #3D2C5E · L1 mái hàng xóm · L2 nhà chính, cửa sổ vừa ánh đèn vàng · L3 sân, chồng gỗ · L4 cành cây đen mép trên.
- **Máy:** lia phải 3% + hạ 2%, `cd`.
- **Động:** khói bếp; đèn lồng hiên lắc 2° (chu kỳ 2.4 s).
- **Âm:** dế bắt đầu −26 dB · đục gỗ "cốc… cốc" (0.3, 0.9) · M2 chuyển đàn tranh rải.

#### S04B · 4.6s · 00:16.6–00:21.2 · B03 (P-c04) · CHẠNG VẠNG
- **Cỡ/góc:** TRUNG · ngang. CHA ngồi ghế đẩu nhìn phải (có sẵn trong P-c04, tẩu dài nõ đồng — chấp nhận).
- **Lớp:** P-c04 phóng 107% (che sao) + L4 thanh gỗ dựng mờ mép trái (thị sai).
- **Nhân vật:** CHA ~ (66%, 88%). Khói tẩu code từ nõ tẩu (2 cuộn uốn lên phải); thở; chớp mắt 2.8s nếu tách được mí, không thì bỏ.
- **Máy:** zoom 107→115% vào nửa người trên CHA, lia phải 2%, `cd`.
- **Động:** khói tẩu; đèn lồng lắc; vụn gỗ lăn nhẹ.
- **Thoại:** 0.2s gõ tẩu vào chân ghế "cộc cộc"; 0.5s CHA **T04** "Thiết Trụ, sang năm thi huyện, con phải đỗ cho cha." (trung niên giọng quê, nửa nghiêm nửa thương; nhấn "đỗ").
- **Âm:** dế; đàn tranh; 4.3 bát đũa lách cách pre-lap S05A.

#### S05A · 4.2s · 00:21.2–00:25.4 · B03 toi-den-dau (P-c05) · TỐI
- **Cỡ/góc:** TRUNG bàn ăn · ngang.
- **Lớp:** P-c05 phóng 108%; nếu ghép: L2 vách + bóng người lớn trên vách · L3 bàn gỗ, mâm cơm, đèn dầu giữa bàn (50%, 62%); MẸ (`me/toan-than-nghieng-guong` cắt ngực + `me/dau-1`) trái nhìn phải; VL (`dau-1`) giữa-phải; CHA mép trái.
- **Ánh sáng:** `toi-den-dau` — mặt sáng từ dưới, bóng lớn lắc trên vách theo lửa.
- **Máy:** lia trái 3% theo đũa MẸ, `cdh`.
- **Động:** 0.4–1.4s đũa MẸ gắp miếng thịt theo cung từ đĩa → bát VL; lửa đèn lay (sáng ±6%, ngẫu nhiên ~7 Hz); hơi cơm bốc.
- **Thoại:** 0.1s MẸ **T05** "Ăn đi con. Chú Tư sắp tới rồi." (dịu, cưng chiều, cười trong giọng).
- **Âm:** bát đũa −18 dB · dế · M2 tắt dần.

#### S05B · 1.2s · 00:25.4–00:26.6 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** CẬN VL 3/4 phải · ngang.
- **Lớp:** nền mờ 16 px; bát cơm có miếng thịt tiền cảnh dưới (mờ).
- **Nhân vật:** VL cỡ 62% H, neo (40%, 100%). 0.0s đầu cúi (xoay −6°, hạ 3%) → 0.3s ngẩng (về 0°) + đổi sang ★`dau-cuoi-tuoi` (tạm `dau-1`) tức thì + nhún 2 khung. 0.9s xoay đầu nhẹ về PHẢI 4° (như nghe thấy gì).
- **Máy:** zoom 100→103% `cd`.
- **Âm:** 0.6 VÓ NGỰA xa vào (pre-lap S06) −26 dB tăng dần.

#### S06 · 3.4s · 00:26.6–00:30.0 · B05 cong-nha · CHẠNG VẠNG TÍM
- **Cỡ/góc:** TOÀN → TRUNG · ngang. Cổng nhà, 2 đèn lồng đỏ.
- **Lớp:** L0 trời tím sẫm, sao đầu tiên · L2 tường đất, cổng gỗ, đèn lồng · L3 đường đất · ★`xe/xe-ct-nghieng` + ★`ngua/nau-nghieng` (hướng TRÁI) · L4 bụi tre mép trái.
- **Nhân vật/đồ vật:** 0.0–1.0s xe vào từ PHẢI (x 120% → 62%) `cd`, ngựa nhún bước; 1.0s dừng (xe giật lùi 1%), ngựa ngẩng đầu 6°. 1.2s CT (`chu-tu/toan-than-nghieng` + `dau-1` cười lớn) **nhảy xuống**: (60%, 70%) → (48%, 92%) theo cung 0.35s, tiếp đất nhún 4% (2 khung) + bụi. 1.8–2.8s CT vẫy tay (con rối: cánh tay 0→−110°→−80°→−110°).
- **Máy:** 0.0–1.0s lia trái 4% theo xe; 1.2–1.6s đẩy zoom 100→112% `cd` vào CT; rung 0.2s nhẹ lúc tiếp đất.
- **Động:** ngựa phì hơi, đuôi phẩy, đèn lồng lắc mạnh hơn khi xe tới.
- **Thoại:** 1.5s CT **T06** "Nhị ca! Em tới rồi đây!" (sang sảng, cười lớn).
- **Âm:** vó ngựa gần dần · bánh xe lọc cọc · 1.0 ngựa hí ngắn −12 dB · 1.55 tiếp đất "bịch" · 2.6 M3 nhị hồ vào nhẹ.

#### S07A · 2.6s · 00:30.0–00:32.6 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** TCN hai người · ngang (VL ngồi trái nhìn phải, CT đứng phải nhìn trái).
- **Lớp:** L2 vách + bóng · L3 VL (`dau-1` ghép thân `toan-than-nghieng-guong` cắt ngực) (30%, 100%) cỡ 70% H; CT `chu-tu/toan-than-nghieng` cắt hông + `dau-3` mỉm cười, (74%, 100%), mắt y 24% · ★`tay/ct-xoa-dau` trên đỉnh đầu VL · L4 đèn dầu mờ mép trái-dưới.
- **Động:** 0.2–1.8s tay CT xoa qua lại 3 lần (±3% ngang, 0.5s/lần), đầu VL lắc theo 1.5°, tóc mái xô; 0.4s VL đổi sang ★`dau-cuoi-tuoi`. 1.8s tay CT rút ra phải-trên.
- **Máy:** cố định, trôi zoom 100→102%.
- **Thoại:** 0.3s CT **T07** "Thiết Trụ, quà của cháu đây." (ấm, trìu mến).
- **Âm:** M3 câu ấm · dế · 2.3 tiếng sách đặt xuống.

#### S07B · 1.2s · 00:32.6–00:33.8 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** ĐT → CẬN (chuyển trong shot bằng kéo máy).
- **Lớp:** ★`dao-cu/sach-dong-chi-2` (tay VL từ G2 hoặc sách đặt trên bàn); nền mờ.
- **Động/Máy:** 0.0–0.5s ĐT hai cuốn sách, ánh đèn lướt qua bìa (vệt sáng ngang 0.4s); 0.5–1.2s nâng khung + zoom 130→100% `cd` lộ VL ★`dau-cuoi-tuoi` ôm sách vào ngực (sách đi lên, xoay 8°).
- **Hiệu ứng:** 3–4 đốm sáng lấp lánh quanh mặt VL (kiểu anime "vui"), 0.6–1.2s.
- **Âm:** sột soạt; 0.6 "ting" nhỏ −24 dB; M3 hết câu.

#### S08A · 2.2s · 00:33.8–00:36.0 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** TRUNG · ngang, máy sau-trái CHA MẸ (vai họ mờ tiền cảnh trái) nhìn sang CT bên phải.
- **Lớp:** L4 vai CHA (`cha/toan-than-sau` cắt vai, mờ 10 px) mép trái 0–28% · L4 đèn dầu (46%, 80%) — ngọn lửa là tiêu điểm phụ · L3 CT ngồi (`chu-tu/toan-than-nghieng` cắt ngực + `dau-2` nghiêm) (70%, 100%), mắt y 32% · L2 vách: bóng CT phóng 1.6×, lay theo lửa.
- **Máy:** "vòng quanh bàn" giả bằng thị sai: lia phải 6% `cdh`; L4 dịch 1.45×.
- **Động:** CT từ `dau-3` → 0.2s đổi `dau-2` + cúi 2°.
- **Thoại:** 0.3s CT **T08a** "Hằng Nhạc Phái thu đệ tử." (hạ giọng, chậm, trịnh trọng).
- **Âm:** **nhạc lặng hết** ở 0.2s; dế −6 dB; chỉ còn lửa tí tách.

#### S08B · 3.2s · 00:36.0–00:39.2 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** TCN CT · thấp nhẹ 8°.
- **Lớp:** L2 vách tối · L3 CT `dau-2` + thân cắt ngực, cỡ 78% H, neo (66%, 100%) · L4 đèn dầu mờ trái-dưới, hắt cam lên má trái.
- **Máy:** đẩy chậm zoom 100→110% `đều` (tăng căng).
- **Động:** thở; 1.2s (ở "…") liếc xuống rồi ngẩng (đầu −3° → 0°).
- **Thoại:** 0.1s CT **T08b** "Suất tiến cử của em… nhường cho Thiết Trụ." (dừng 0.4s ở "…", vế cuối dứt khoát, ấm).
- **Âm:** 2.9 **lửa đèn "tách"** rõ −12 dB · 2.9 một tiếng chuông M1 rất nhỏ.

#### S09 · 3.0s · 00:39.2–00:42.2 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** CẬN CHA 3/4 nhìn PHẢI · ngang.
- **Lớp:** nền vách tối mờ · L3 ★`cha/dau-sung-so-tau` cỡ 72% H neo (38%, 100%); tạm: `cha/dau-2` + ★`dao-cu/tau-tre` đặt ở miệng.
- **Ánh sáng:** đèn dầu phải-dưới → mặt sáng từ dưới, mắt loé.
- **Động:** khói tẩu đang bay → 0.3s **khói đứng lại** (tốc độ còn 10%, như thời gian ngưng) · 0.0–0.2s tẩu khựng cách môi (giật 1%).
- **Máy:** 0.0s **zoom giật** 100→108% trong 0.12s (smash-in kiểu anime) + rung 0.2s nhẹ; rồi giữ yên.
- **Hiệu ứng:** 0.0–0.15s chớp trắng 25%; đường tốc độ mờ 15% hướng vào mặt 0.0–0.5s.
- **Thoại:** 0.5s CHA **T09** "Môn phái… của tiên nhân?!" (hụt hơi, run; "tiên nhân" vỡ giọng).
- **Âm:** 0.0 "whoosh" ngắn −16 dB · nền gần như im (dế −30 dB).

### ĐOẠN D — TIÊN NHÂN LÀ GÌ · ƠN CHÚ · ĐÊM (00:42.2–00:56.7) · nhạc M1 / M3

#### S10A · 2.2s · 00:42.2–00:44.4 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** CẬN VL 3/4 nhìn PHẢI (về CT) · ngang.
- **Lớp:** nền mờ; VL ★`dau-ngac-nhien` (tạm `dau-1`) cỡ 66% H, neo (36%, 100%); sách ôm trước ngực ở đáy khung.
- **Động:** 0.0s nghiêng đầu 4° (ngây thơ); chớp mắt 1.5s.
- **Máy:** trôi zoom 100→103%.
- **Thoại:** 0.1s VL **T10a** "Tiên nhân là gì ạ?" (ngây thơ, lên giọng cuối).
- **Âm:** im; 1.8 M1 chuông + pad vào (−30 → −18 dB).

#### S10B · 3.5s · 00:44.4–00:47.9 · B10 khong-gian-mo · TƯỞNG TƯỢNG
- **Cỡ/góc:** TOÀN cảnh tưởng tượng · thấp nhìn lên.
- **Lớp:** 0.0–0.8s mờ chéo từ S10A (VL còn ở dưới-trái mờ 40% rồi tan); nửa trên nở biển mây vàng kim #FFE3A3, tia sáng xuyên mây; bóng tiên nhân (hình S01B, viền vàng) bay (15%, 70%) → (80%, 25%) `cdh`, vệt sáng lam-vàng.
- **Hiệu ứng:** viền khung mờ sáng trắng 30% = dấu hiệu tưởng tượng; hạt sáng bay lên.
- **Máy:** nâng khung 5%, zoom 100→106% `cd`.
- **Thoại:** 0.1s CT (ngoài khung, vang nhẹ) **T10b** "Là người bay lượn trên trời, thần thông quảng đại." — nhấn "thần thông quảng đại".
- **Âm:** M1 hợp xướng nở −16 dB · 1.4 vút kiếm nhẹ (gọi lại S01B) −20 dB.

#### S10C · 1.0s · 00:47.9–00:48.9 · ĐT mắt VL · TỐI
- **Cỡ/góc:** ĐT ★`vuong-lam-15t/mat-dac-ta` (dải mắt kín ngang khung).
- **Động:** trong con ngươi phản chiếu vệt sáng nhỏ quét trái → phải (0.1–0.6s, cộng sáng, mặt nạ con ngươi); con ngươi nở 6% (0.2–0.8s).
- **Máy:** zoom 100→104% `cd`.
- **Âm:** "ting" pha lê −18 dB ở 0.15; M1 hạ dần; 0.7 một nhịp tim.

#### S11 · 4.2s · 00:48.9–00:53.1 · B03 toi-den-dau · TỐI
- **Cỡ/góc:** TRUNG · NGANG THẤP (máy sát đất ~30 cm). VL trái quỳ hướng PHẢI; CT phải đứng hướng TRÁI; mép trái: tay áo nâu của CHA (CHA ngoài khung).
- **Lớp:** L1 vách mờ · L2 bàn ăn mờ · L3 nền đất (gần máy mờ dần) · VL con rối quỳ (từ `toan-than-nghieng-guong`) (34%, 90%) cỡ 52% H · CT `chu-tu/toan-than-nghieng` (78%, 96%) cỡ 88% H, bị mép trên cắt ngang ngực (người lớn nhìn xuống) · L4 tay áo CHA (cắt từ `cha/toan-than-thang`) thò vào mép trái 0% → 9%, chỉ xuống VL lúc 0.3s.
- **Động:** 0.2–3.85s VL quỳ thẳng lưng nghe (thở mạnh, chu kỳ 2.0 s). **3.6–4.1s VL cúi rạp**: thân xoay 0 → 72° quanh hông, `nd` rồi khựng; 4.05s trán chạm đất. 3.9s CT hơi cúi, tay đưa ra như đỡ (con rối tay 0 → 30°).
- **Máy:** 0.0–3.6s zoom 100→104%; 4.05s rung 0.1s rất nhẹ (2 px).
- **Hiệu ứng:** 6 hạt bụi đất khi trán chạm; bóng VL dài trên nền.
- **Thoại:** 0.2s CHA (ngoài khung) **T11** "Thiết Trụ, đời này không được quên ơn chú Tư!" (nghiêm mà nghẹn; kéo dài "ơn").
- **Âm:** 4.05 "cộp" khẽ −14 dB · 3.6 M3 nhị hồ vào câu cảm động, vắt sang S12.
- **Chuyển:** **mờ chéo 0.6s** sang S12 (tối → đêm).

#### S12 · 3.6s · 00:53.1–00:56.7 · B04 nha-vuong-lam-trong · ĐÊM TRĂNG
- **Cỡ/góc:** TCN · ngang tầm gối. Mặt VL trái-dưới, cửa sổ giấy chiếm 2/3 phải.
- **Lớp:** L1 vách tối · L2 cửa sổ giấy sáng lam #BFD4F2, song gỗ; **bóng hai người cụng chén** trên giấy (bóng `cha/toan-than-nghieng` + `chu-tu/toan-than-nghieng-guong`, cắt ngồi, tô đen, mờ 4 px, cỡ 45% H, tại (62%, 62%) và (86%, 62%)) · L3 gối, chăn chàm; VL `dau-1` xoay −78° (nằm nghiêng), mắt mở nhìn ra cửa sổ, cỡ 58% H, mặt tại (26%, 64%) · L4 mép màn mờ phía trên.
- **Ánh sáng:** `dem-trang` — dải trăng chéo rọi ngang mắt VL.
- **Động:** 0.6s hai bóng cụng chén (nhún 2%), 2.4s cụng lần 2; mây qua trăng (sáng −15% từ 1.0–2.0s); 2.8s VL chớp chậm (★`dau-nham-mat` giữ 0.3s) rồi mỉm cười nhẹ.
- **Máy:** lia phải 2% `cd`.
- **Thoại:** 0.4s VL nghĩ (thì thầm, vang) **T12** "Thế giới bên ngoài… mình sắp được thấy rồi."
- **Âm:** dế đêm −22 dB · 0.6 + 2.4 chén "cạch" xa (lọc như sau vách) · tiếng cười trầm xa CHA–CT −28 dB · 3.2 gà gáy xa (pre-lap S13A). **Cắt thẳng** sang S13A.

### ĐOẠN E — TIN LAN · LỄ HỘI (00:56.7–01:07.1) · nhạc M4

#### S13A · 2.6s · 00:56.7–00:59.3 · B05 cong-nha · SÁNG (~8h)
- **Cỡ/góc:** TOÀN · ngang, máy lia theo đám đông.
- **Lớp:** L0 trời xanh nhạt nắng sớm · L2 tường, cổng, đèn lồng · L3 dân làng ★G5 nhân bản 8–10 người (đổi màu áo, lật gương, 2 tầng cỡ 55% và 42% H) đi từ PHẢI vào cổng, xách gà, giỏ trứng, vò rượu; MẸ (`me/toan-than-thang` + `dau-1`) đứng cổng cúi chào (30%, 92%) · L4 vai người mờ đi ngang tiền cảnh 0.8–1.6s (`cha/toan-than-sau` đổi màu, mờ 12 px).
- **Máy:** lia trái 8% `đều`.
- **Động:** dân làng nhún bước (0.5s/bước, lệch pha); cờ, đèn lồng lắc.
- **Thoại:** 0.1s dân làng nữ **T13a** "Nhà họ Vương có phúc rồi!" (vui, to).
- **Âm:** 0.0 gà gáy · đám đông vui −18 dB (W13) · 0.2 M4 phách + sáo vui −16 dB.

#### S13B · 2.4s · 00:59.3–01:01.7 · B05 · SÁNG
- **Cỡ/góc:** TRUNG hai người ghé tai · ngang.
- **Lớp:** nền cổng + đám đông mờ 14 px · L3 hai dân làng G5 (người nói ghé đầu sang tai người kia, xoay 8°) (58%, 100%) và (72%, 100%) cắt ngực; mắt liếc về TRÁI (phía nhà VL).
- **Ánh sáng:** họ đứng trong vùng râm (tối hơn nền 1 bậc) — ẩn ý ghen tị.
- **Máy:** cố định; 1.0s đẩy nhẹ 100→105% `cd`.
- **Thoại:** 0.0s dân làng nam **T13b** "Hừ, gặp may thôi." (khinh, khẽ, "hừ" bằng mũi).
- **Âm:** walla; M4; câu được tràn 0.1s sang S14 (cắt L).

#### S14 · 5.4s · 01:01.7–01:07.1 · B06 quang-truong-tiec · CHIỀU (~16h)
- **Cỡ/góc:** TOÀN quảng trường · từ rất cao hạ xuống ngang tầm đầu người (cẩu máy giả).
- **Lớp:** L0 trời chiều · L1 mái làng + cây đa · L2 hàng trăm mâm bàn tròn xếp theo phối cảnh, 2 tầng dây đèn lồng đỏ giăng chéo · L3 đám đông (~40 người G5 nhân bản, nhỏ và mờ dần theo xa); Tam tổ phụ (ông cụ chống gậy G5) chậm rãi đi ở (44%, 80%) · L4 dây đèn lồng gần nhất băng qua mép trên khi máy hạ qua (3.0–4.0s).
- **Máy:** hạ khung 22% + zoom 120→100%, `cdh`; thị sai mạnh (L4 1.45×).
- **Động:** đèn lồng lắc, khói bếp cỗ, người đi lại (0.3–1%/s, lệch hướng), cờ phướn bay.
- **Hiệu ứng:** bokeh đỏ vàng tiền cảnh 3–4s; lớp phủ `le-hoi`.
- **Thoại:** 0.1s DẪN **T14** "Họ hàng từng khinh rẻ, đuổi cha cậu khỏi gia tộc… nay cũng kéo đến." (trầm; mỉa nhẹ ở "nay cũng kéo đến").
- **Âm:** M4 trống chiêng đầy đủ −14 dB (hạ khi có dẫn) · walla tiệc · 3.8 M4 kết bằng một tiếng chiêng rồi **tắt** (báo không khí đổi) · 4.6 bánh xe xe sang + nhạc ngựa leng keng pre-lap S15A.

### ĐOẠN F — CAO TRÀO: SỈ NHỤC · IM LẶNG · LỜI THỀ (01:07.1–01:35.9) · nhạc M5

#### S15A · 2.8s · 01:07.1–01:09.9 · B07 dau-lang · CHIỀU + NGƯỢC SÁNG
- **Cỡ/góc:** TRUNG · thấp 12°. Xe sang BC đỗ bên PHẢI (cắt nửa xe), BC bước xuống quay TRÁI về phía CHA (ngoài khung trái).
- **Lớp:** L0 trời chiều chói phía sau xe · L2 cổng làng, cây đa · L3 ★`xe/xe-sang-bc` (sơn đỏ thẫm, viền vàng) mép phải 70–100% · BC `bac-ca/toan-than-nghieng` + `dau-1` (cười xã giao) (58%, 98%) cỡ 86% H · L4 cột cổng làng mờ mép trái.
- **Ánh sáng:** `nguoc-sang` — rim vàng quanh BC, mặt tối 1 bậc.
- **Động:** 0.0–0.5s BC bước xuống bậc xe (dịch xuống 6% + nhún); 0.8–1.2s chắp tay (con rối: hai cẳng tay xoay lên trước ngực; nếu rig không làm được → cắt ngang ngực, chỉ thấy vai nhún 2 lần như vái); áo lụa tím phất nhẹ.
- **Máy:** lia trái 3% theo BC, `cd`.
- **Thoại:** 0.2s BC **T15a** "Nhị đệ, chúc mừng." (kẻ cả, ngọt nhạt, kéo dài "chúc mừng").
- **Âm:** nhạc ngựa leng keng tắt · bánh xe kẽo kẹt dừng 0.0 · M5 drone trầm vào −28 dB (rất nhỏ, gợn).

#### S15B · 2.4s · 01:09.9–01:12.3 · B07 · CHIỀU
- **Cỡ/góc:** TCN CHA 3/4 nhìn PHẢI (về BC) · ngang (CHA ở bên TRÁI — đúng trục).
- **Lớp:** nền cổng làng + đám đông mờ 16 px · L3 CHA ★`cha/dau-cuoi-guong` (tạm `cha/dau-1` cắt bớt — chỉ dùng 0.8s) ghép thân `cha/toan-than-nghieng-guong` cắt ngực, cỡ 76% H, neo (32%, 100%).
- **Động:** 0.0s CHA từ mặt nghiêm `cha/dau-2` → 0.3s đổi cười gượng (tức thì, khoé miệng giật); 1.4s tay mời hướng sang phải (con rối cẳng tay phải 0 → 40°). Giữ tiết chế, không thêm mồ hôi/hiệu ứng hài.
- **Máy:** cố định, zoom 100→102%.
- **Thoại:** 0.1s CHA **T15b** "Đại ca… mời vào." (nuốt khan ở "…", gượng gạo).
- **Âm:** M5 drone; walla xa hạ −6 dB.

#### S16A · 0.8s · 01:12.3–01:13.1 · B07 · CHIỀU — ĐT
- **Cỡ/góc:** ĐT · sát đất, nhìn ngang. Một chiếc giày đen đế trắng + vạt áo trắng viền vàng đặt xuống bậc xe rồi xuống đất đá.
- **Lớp:** nền đất mờ, bậc xe gỗ đỏ; chân cắt từ `vuong-trac/toan-than-nghieng` (phần dưới gối), phóng 2× + mờ chuyển động 6 px.
- **Động:** 0.1s chân hạ xuống (cung 0.25s) → 0.35s chạm đất, vạt áo bung (biến dạng) + bụi tung nhẹ.
- **Máy:** 0.35s rung 0.15s nhẹ.
- **Âm:** 0.35 tiếng bước "cộp" đanh −10 dB (nhấn mạnh) · M5 trống taiko một tiếng ở 0.35.

#### S16B · 3.4s · 01:13.1–01:16.5 · B07 (hoặc P-c16) · CHIỀU — NGƯỢC SÁNG
- **Cỡ/góc:** TRUNG (gối trở lên) · RẤT THẤP 25° nhìn lên. VT đứng giữa-phải, nhìn XUỐNG về TRÁI (nơi VL đứng, ngoài khung).
- **Lớp:** P-c16 phóng 110% (cắt sao + đẩy phố lát đá xuống dưới khung, mờ sâu 14 px vùng phố để không lộ là phố huyện); nếu ghép: L0 trời chói, mặt trời ngay sau đầu VT (quầng #FFF1C9) · L2 xe sang mép phải · L3 VT `vuong-trac/toan-than-thang` + `dau-2` (lạnh lùng) → `dau-1` (nhếch mép) cỡ 115% H (mép dưới cắt gối), neo (58%, 115%).
- **Ánh sáng:** `nguoc-sang` mạnh, viền sáng 5 px + glow; mặt tối 1 bậc nhưng mắt có điểm sáng.
- **Động:** gió thổi áo trắng–vàng và tóc dài bay sang TRÁI (biến dạng sóng 1.2 Hz, biên độ 10 px vạt áo); 1.0s đổi đầu `dau-2` → `dau-1` (nhếch mép) đúng chữ "Thằng ngốc"; 0.0–3.4s VT hơi ngẩng cằm dần (xoay đầu −3°).
- **Máy:** 0.0–3.4s đẩy chậm zoom 100→106%, hạ khung 2% (nhấn cảm giác VT cao dần), `đều`.
- **Hiệu ứng:** loé ống kính từ mặt trời sau đầu VT (2 vòng sáng chéo xuống trái); hạt bụi vàng trong nắng.
- **Thoại:** 0.2s VT **T16** "Thằng ngốc này đi cũng chỉ phí công." (kiêu, lạnh, chậm, khinh khỉnh; "phí công" nhẹ hẫng như chuyện hiển nhiên).
- **Âm:** M5 dây pizzicato căng vào 0.0 −18 dB · gió −20 dB · đám đông im bặt 0.4s.

#### S17 · 4.0s · 01:16.5–01:20.5 · B07 · CHIỀU — NGƯỢC SÁNG
- **Cỡ/góc:** TRUNG hai người · thấp 12°. Cả hai đứng bên PHẢI khung, quay TRÁI nhìn xuống phía nhà VL; BC sau-trái VT một chút.
- **Lớp:** nền cổng làng mờ · L3 VT `vuong-trac/toan-than-thang` + `dau-1` (68%, 104%) cỡ 96% H; BC `bac-ca/toan-than-thang` + `dau-1` → `dau-3` (cười đắc ý, nhìn trái) (46%, 104%) cỡ 92% H · tay BC (con rối) đặt lên vai VT.
- **Động:** 0.2–0.6s BC đưa tay đặt lên vai VT (cánh tay xoay 55°), vai VT nhún 1%; 0.6s BC đổi `dau-3` cười đắc ý; 2.2s VT **hất cằm** (đầu xoay −6°, nâng 2%, 0.2s, `cd`) đồng thời đổi `vuong-trac/dau-3` (cười khinh nhìn trái) — đúng lúc BC nói "Đạo Hư thượng tiên".
- **Máy:** 2.2s **rung 0.3s nhẹ** theo nhịp trống; zoom 100→104% `cd`.
- **Thoại:** 0.1s BC **T17** "Con ta đã được Đạo Hư thượng tiên để mắt tới." (khoe khoang, to cho cả làng nghe, nhấn "Đạo Hư thượng tiên").
- **Âm:** 2.2 trống taiko một tiếng −10 dB · M5 dây căng dần · walla "ồ…" của đám đông −20 dB ở 2.6 · 3.6 mọi âm thanh **rút đi** trong 0.4s (chuẩn bị im lặng S18).

#### S18 · 3.4s · 01:20.5–01:23.9 · B06b (nền mờ) · CHIỀU — **ĐINH: IM LẶNG**
- **Cỡ/góc:** CẬN → ĐT mắt · ngang tầm mắt, nhìn THẲNG vào ống kính (phá lệ duy nhất của tập — người xem bị nhìn thẳng).
- **Lớp:** nền đám đông + đèn lồng đỏ mờ 24 px, tối dần (vignette 35% → 55%) · L3 VL ★`dau-nhin-sau` cỡ 80% H, tâm mặt (50%, 46%) (đối xứng giữa — cũng là phá lệ 1/3, tạo cảm giác đối diện).
- **Màu:** khử màu 40% toàn khung (trừ đỏ đèn lồng nền giữ 50%).
- **Động:** HOÀN TOÀN không chớp mắt, không đổi biểu cảm. Chỉ: vài sợi tóc mái lay (2 px, chậm 0.4 Hz); thở rất chậm (nhún 0.3%).
- **Máy:** 0.0–3.4s đẩy cực chậm zoom 100→128% vào hai mắt (tâm (50%, 40%)), `đều` — cuối shot hai mắt chiếm ~70% bề ngang (nếu G1 đủ nét; nếu không dừng ở 112%).
- **Hiệu ứng:** không gì cả. (Tuỳ chọn: 2.6–3.4s ánh đỏ đèn lồng loé thành vệt nhỏ trong con ngươi.)
- **Thoại:** — (không phụ đề, không chữ).
- **Âm:** **im lặng gần tuyệt đối**: 0.0 tất cả nhạc/đám đông đã tắt; chỉ còn nhịp tim trầm "thình… thình" ở 0.6, 1.5, 2.4 (−16 dB, có reverb dài) + tiếng gió rất mỏng −34 dB. 3.2 hít một hơi qua mũi (VL) −22 dB.

#### S19A · 1.0s · 01:23.9–01:24.9 · B06b goc-sau-quang-truong · CHẠNG VẠNG ĐỎ
- **Cỡ/góc:** ĐT nắm tay phải của VL bên hông · ngang.
- **Lớp:** nền tường gạch + đèn lồng đỏ bokeh · ★`tay/vl-nam-mo` → ★`tay/vl-nam-siet`.
- **Động:** 0.2s thay "mở" → "siết" + rung tay 2 px liên tục 0.4s (gân lực).
- **Máy:** 0.2s zoom giật 100→106% (0.1s).
- **Âm:** 0.2 tiếng vải/khớp tay "rắc" khẽ −16 dB · 0.3 M5 → **M1 motif anh hùng** bắt đầu dâng (một nốt dây kéo dài, crescendo).

#### S19B · 4.2s · 01:24.9–01:29.1 · B06b · CHẠNG VẠNG ĐỎ
- **Cỡ/góc:** TCN VL qua vai CHA · VL nhìn PHẢI-LÊN về CHA (máy hơi cao 5° — góc nhìn của cha xuống con, nhưng VL ngẩng lên đầy ý chí).
- **Lớp:** L4 vai + gáy CHA (`cha/toan-than-sau` cắt vai, mờ 10 px) chiếm mép PHẢI 72–100% · L3 VL `toan-than-thang` cắt ngực + `dau-2` (quyết tâm, nhìn phải) cỡ 74% H, neo (38%, 100%) · L2 chuỗi đèn lồng đỏ bên phải hắt sáng ấm lên mặt VL · L1 tường gạch.
- **Ánh sáng:** F3 — vàng ấm #FFC46B + đỏ #C2283A từ PHẢI lên mặt VL; rim đỏ 3 px.
- **Động:** 0.0s VL cúi đầu (xoay −5°) → 0.4s ngẩng lên (0° và hơi ngửa 3°) `cd`; 2.4s (ở "nhất định") gật mạnh 1 lần (hạ 2% rồi về, 0.25s); gió nhẹ thổi tóc; đèn lồng lắc.
- **Máy:** 0.0–4.2s đẩy chậm zoom 100→108% `cd`; thị sai vai CHA (L4) trôi trái 2%.
- **Thoại:** 0.3s VL **T19** "Cha yên tâm. Con nhất định sẽ được chọn!" (vế 1 dịu, trấn an; vế 2 chắc nịch, to dần, "chọn" dứt khoát).
- **Âm:** M1 motif anh hùng dâng −18 → −12 dB, đỉnh ở 3.6 (ngay sau chữ "chọn") · đèn lồng kẽo kẹt.

#### S19C · 1.4s · 01:29.1–01:30.5 · B06b · CHẠNG VẠNG ĐỎ
- **Cỡ/góc:** CẬN CHA 3/4 nhìn TRÁI (xuống VL) · ngang.
- **Lớp:** nền mờ · CHA `cha/dau-3` (rưng rưng, nhìn trái) cỡ 64% H, neo (64%, 100%).
- **Động:** 0.3s gật nhẹ chậm (hạ 1.5%, 0.4s); 0.6s một vệt sáng long lanh ở mắt (điểm trắng 4 px nhấp nháy) — không cho nước mắt rơi (CHA kìm).
- **Máy:** cố định.
- **Âm:** M1 câu kết nhẹ; 1.0 nhạc **chuyển xuống trầm** (M5 drone) cho S20.
- **Chuyển:** **mờ chéo 0.4s** sang S20A (chạng vạng → đêm).

#### S20A · 3.4s · 01:30.5–01:33.9 · B06b → đêm tàn · ĐÊM
- **Cỡ/góc:** TRUNG hai người · ngang. VL đứng trái nhìn phải (`toan-than-nghieng-guong` + `dau-3-guong` buồn — nhưng sau câu đổi `dau-2`); VT đi từ PHẢI tới, ghé sát tai VL.
- **Lớp:** L1 quảng trường đêm tàn: mâm ngổn ngang, đèn lồng nền tắt dần · L2 3 đèn lồng gần còn sáng · L3 VL (36%, 100%) cỡ 90% H; VT `vuong-trac/toan-than-nghieng` + `dau-3` (cười đắc ý nhìn trái) đi từ (90%, 100%) → (50%, 100%) trong 0.0–0.6s `cd`, cúi đầu 6° về tai VL · L4 bàn tiệc mờ mép dưới.
- **Ánh sáng:** F4 — đèn lồng tắt lần lượt ở 0.0, 0.3, 0.7 (mỗi cái: chớp 2 lần rồi tắt, sáng vùng giảm 20%).
- **Động:** 0.7–3.3s VT thì thầm (đầu nhích 1% theo nhịp chữ); 3.3s VL **không quay đầu**, chỉ đổi sang `dau-2` (quyết tâm) — mắt vẫn nhìn phía trước bên PHẢI.
- **Máy:** zoom 100→105% `cd`, chậm.
- **Thoại:** 0.7s VT (thì thầm sát tai, hơi thở nhiều, mỉa) **T20** "Mày không có cái số đó đâu."
- **Âm:** M5 drone trầm −24 dB · dế lạnh · tiếng bàn ghế dọn xa · 0.0/0.3/0.7 tiếng "phụt" nến đèn lồng tắt −22 dB.

#### S20B · 2.0s · 01:33.9–01:35.9 · B06 quang-truong-tiec · ĐÊM TÀN
- **Cỡ/góc:** TOÀN · sau lưng VL, hơi cao. VL đứng một mình giữa quảng trường vắng; VT đi xa dần về PHẢI-sâu.
- **Lớp:** L1 mái làng đen, trăng mờ · L2 bàn tiệc trống, 1 đèn lồng cuối cùng còn sáng ở (70%, 30%) · L3 VL `toan-than-sau` (42%, 88%) cỡ 34% H; VT `vuong-trac/toan-than-sau` thu nhỏ dần (cỡ 30% → 22%, x 58% → 74%).
- **Động:** 1.4s đèn lồng cuối cùng tắt → khung chìm tối (sáng −60% trong 0.3s), chỉ còn viền trăng trên vai VL.
- **Máy:** kéo lùi zoom 106→100% `cd` (VL nhỏ đi trong không gian).
- **Chuyển:** 1.7–2.0s về ĐEN; giữ đen **0.4s** nằm đầu S21A.
- **Âm:** 1.4 "phụt" tắt · gió đêm · M5 tắt hẳn ở 1.7. Im.

### ĐOẠN G — LY HƯƠNG (01:35.9–02:03.7) · nhạc M6 → M1

#### S21A · 1.2s · 01:35.9–01:37.1 · ĐEN → B05-suong · SÁNG SỚM
- 0.0–0.4s đen hoàn toàn · 0.4s chú thích "Nửa tháng sau" hiện (gõ dần) góc trái dưới · 0.6–1.2s **mờ từ đen** ra cổng nhà trong sương xám xanh (TOÀN, ngang), sương dày trôi ngang.
- **Âm:** 0.3 gà gáy xa, chim sáng sớm · 0.8 vó ngựa GẤP vào (pre-lap S21B) −20 dB tăng nhanh.

#### S21B · 4.4s · 01:37.1–01:41.5 · B05 cong-nha · SÁNG SƯƠNG
- **Cỡ/góc:** TRUNG · ngang. Xe CT vào từ PHẢI, ghìm ngựa trước cổng; CT trên ghế đánh xe nhìn TRÁI về cổng.
- **Lớp:** L0 trời xám xanh · L2 cổng, đèn lồng (tắt), tường ẩm · L3 ★`xe/xe-ct-nghieng` + ★`ngua/nau-nghieng` hướng trái; CT `chu-tu/toan-than-nghieng` cắt ngồi + `dau-2` (nghiêm, gấp) ngồi trên xe (62%, 70%) · L4 sương trôi ngang nhanh 3%/s + cành tre mép trái.
- **Ánh sáng:** `suong-sang`.
- **Động:** 0.0–0.6s xe lướt vào khựng lại (ngựa chồm nhẹ: đầu ngựa ngẩng 10°, chân trước nhấc); 0.7s ★`ngua/nau-dau-phi-hoi` — ngựa phì hơi sương trắng 2 luồng (hạt khói trắng 0.8s); CT ghìm cương (tay kéo 15°).
- **Máy:** 0.0–0.6s lia trái 4% theo xe, khựng 0.6s (rung 0.15s nhẹ); sau đó cố định.
- **Thoại:** 0.3s CT **T21** "Sáng mai Hằng Nhạc Phái tới nhận người. Đi ngay thôi!" (gấp, dứt khoát nhưng vẫn ấm).
- **Âm:** vó ngựa gấp khựng 0.6 · ngựa hí ngắn · 0.7 phì hơi · M6 chưa vào (để khoảng trống).

#### S22A · 2.0s · 01:41.5–01:43.5 · B05 · SÁNG SƯƠNG — ĐT
- **Cỡ/góc:** ĐT hai bàn tay · ngang. Giữ trục: tay MẸ (ống tay xanh nhạt) vào từ PHẢI, đặt tay nải vải chàm vào hai tay VL (ống tay xám nâu) đưa ra từ TRÁI.
- **Lớp:** nền cổng sương mờ 20 px · ★`tay/me-trao-tay-nai` (tay mẹ từ phải) + tay VL (từ G2 — hoặc chỉ tay mẹ đưa vào khung và tay nải rời khỏi khung bên trái).
- **Động:** 0.0–0.8s tay mẹ đưa tay nải vào giữa khung; 0.8s tay mẹ nắm chặt tay VL một nhịp (siết 2%); **1.2s một giọt nước mắt rơi** từ mép trên xuống mặt vải tay nải (giọt trong 12 px, rơi 0.3s, khi chạm vải để lại vết thấm sẫm loang ra 0.4s).
- **Máy:** cố định; zoom 100→103%.
- **Thoại:** 0.3s MẸ **T22a** "Áo mới, khoai nướng… con nhớ ăn." (nghẹn, cố cười; vắt sang S22B).
- **Âm:** M6 sáo buồn vào 0.0 −20 dB · vải sột soạt · 1.5 giọt nước "tách" rất nhỏ −26 dB.

#### S22B · 1.8s · 01:43.5–01:45.3 · B05 · SÁNG SƯƠNG
- **Cỡ/góc:** CẬN MẸ 3/4 nhìn TRÁI (về VL) · ngang.
- **Lớp:** nền mờ · MẸ `me/dau-3` (khóc, nhìn trái) cỡ 64% H, neo (64%, 100%) (bán thân, chỉ thấy cổ áo — không lộ miếng vá).
- **Động:** vai run nhẹ (rung dọc 1.5 px, 6 Hz, ngắt quãng); 0.8s một giọt nước mắt mới lăn trên má (vệt sáng chạy xuống 0.5s).
- **Máy:** cố định.
- **Thoại:** T22a hết ("…con nhớ ăn.") ~0.2s.
- **Âm:** M6; tiếng sụt sịt nhẹ 0.9 −24 dB.

#### S22C · 2.8s · 01:45.3–01:48.1 · B05 · SÁNG SƯƠNG
- **Cỡ/góc:** TRUNG CHA qua vai VL · ngang. CHA đứng phía sau-phải (đứng sau MẸ — MẸ ra khỏi khung), nhìn TRÁI về VL.
- **Lớp:** L4 vai + đầu VL (`vuong-lam-15t/toan-than-sau` cắt vai) mép TRÁI 0–30%, mờ 10 px · L3 CHA `cha/toan-than-nghieng` (nhìn trái) cắt ngang hông + `cha/dau-2` (nghiêm) (66%, 100%) cỡ 84% H · L2 cổng mờ sương.
- **Động:** 0.0s CHA nghiêm; 0.3s nói; 2.2s (sau câu) quay mặt đi nửa (đổi `cha/dau-3-guong` — mặt quay sang phải, tránh ánh mắt con) để giấu cảm xúc.
- **Máy:** đẩy chậm zoom 100→104%.
- **Thoại:** 0.2s CHA **T22b** "Không được chọn thì cứ về." (cộc, nhỏ giọng, giấu thương — nghỉ 0.2s sau "chọn").
- **Âm:** M6 đàn tranh rải một câu.

#### S23A · 4.4s · 01:48.1–01:52.5 · B07 dau-lang (suong) · SÁNG SƯƠNG — **ĐINH: TIỄN BIỆT**
- **Cỡ/góc:** TOÀN · sau lưng CHA MẸ, ngang tầm vai. Hai người đứng ở đầu làng (đối xứng hai bên con đường), nhìn theo xe ngựa nhỏ dần trên đường núi ở xa giữa khung.
- **Lớp:** L0 trời sương sáng · L1 núi chồng sương (4 lớp nhạt dần) · L2 đường đất uốn lên núi; ★`xe/xe-ct-sau` cỡ 10% → 3% H, đi từ (52%, 58%) → (60%, 44%) (xa dần, lên dốc, hơi lệch PHẢI) · L3 CHA `cha/toan-than-sau` (34%, 100%) cỡ 78% H; MẸ `me/toan-than-sau` (60%, 100%) cỡ 70% H; cột cổng làng hai bên mép · L4 sương trôi.
- **Động:** 0.0–4.4s xe thu nhỏ + mờ dần vào sương (độ mờ 0 → 60%); 1.8s MẸ đưa tay lên che miệng (con rối cẳng tay; nếu không → vai MẸ run); CHA đứng yên; 2.6s khói tẩu bắt đầu bay lên từ phía trước mặt CHA (khói trắng xám cuộn lên ngang đầu, lệch phải theo gió).
- **Máy:** **kéo lùi** zoom 112→100% `cd` suốt shot — hai bóng lưng nhỏ dần trong khung, không gian trống mở ra.
- **Thoại:** — (KHÔNG thoại; để im).
- **Âm:** M6 sáo buồn độc tấu câu chính −14 dB · vó ngựa + bánh xe nhỏ dần từ −20 → −40 dB · gió sớm · 3.0 tiếng chim lẻ.

#### S23B · 2.6s · 01:52.5–01:55.1 · B07 (suong) · SÁNG SƯƠNG — **ĐINH: CHA RÍT TẨU**
- **Cỡ/góc:** CẬN nghiêng CHA nhìn PHẢI (theo hướng xe đi) · ngang.
- **Lớp:** nền núi sương mờ 18 px (bên PHẢI có khoảng trống lớn — khoảng nhìn rộng = nhớ thương) · L3 ★`cha/dau-nghieng-rit-tau` (tạm: `cha/toan-than-nghieng-guong` cắt vai + ★`dao-cu/tau-tre`) cỡ 70% H, neo (30%, 100%).
- **Ánh sáng:** `suong-sang`, thêm viền sáng lạnh 2 px trên sống mũi và nếp nhăn.
- **Động:** 0.3s rít tẩu: đốm lửa nõ tẩu sáng cam lên (#FF8A3D, glow 10 px) 0.6s rồi dịu; má hóp nhẹ (nếu có ảnh vẽ); 1.2s nhả khói: luồng khói từ môi bay sang PHẢI, che dần khoảng trống (khói dày, cuộn chậm); 1.6s mắt nheo lại (nếp nhăn đậm hơn: lớp nét nhăn thêm độ đậm 0 → 100% trong 0.6s — vẽ sẵn trong G3); KHÔNG khóc thành tiếng.
- **Máy:** cố định tuyệt đối (cảm giác đứng lặng) — chỉ zoom 100→102%.
- **Âm:** 0.3 tiếng rít tẩu "sss…" khẽ −20 dB · M6 kết câu sáo dài, ngân, tắt ở 2.4 · gió.

#### S24A · 2.6s · 01:55.1–01:57.7 · B08 duong-nui · SÁNG SƯƠNG
- **Cỡ/góc:** TCN VL ngồi trên xe, ngoái về TRÁI-sau (về làng) · ngang.
- **Lớp:** L1 núi sương trôi qua (thị sai: xe đang chạy về PHẢI nên nền trôi sang TRÁI: L1 0.4%/s, L2 cây thông 3%/s, L4 cành thông vụt qua 9%/s) · L3 VL ★`dau-ngoai-lai` (tạm `dau-3` nhìn trái) ghép thân `toan-than-nghieng-guong` cắt ngực, cỡ 72% H, neo (58%, 100%) · thành xe gỗ mép dưới.
- **Động:** xe xóc: toàn L3 nảy 0.8% không đều (chu kỳ 0.35–0.6s); tóc + dây buộc tóc bay về TRÁI (gió ngược chiều đi); 1.4s ánh mắt chùng xuống (đổi `dau-3` buồn).
- **Máy:** rung nhẹ liên tục 2 px theo xe; zoom 100→103%.
- **Thoại:** 0.1s **T24** giọng VT vọng lại (cắt từ T20, thêm vang dài 1.8s + lọc trầm, như ký ức) "…không có cái số đó đâu." — phụ đề nghiêng, mờ 70%.
- **Âm:** bánh xe lọc cọc đều −18 dB · gió · M6 im → 2.0 **trống nhỏ dồn bắt đầu** (tim đập nhanh dần) −24 dB.

#### S24B · 2.4s · 01:57.7–02:00.1 · B08 · SÁNG — NẮNG LÊN — **ĐINH: QUAY RA TRƯỚC**
- **Cỡ/góc:** CẬN → ĐT mắt · THẤP nhẹ 10° (VL lớn hơn). VL quay ra trước, nhìn PHẢI (hướng Hằng Nhạc).
- **Lớp:** nền: sương tách ra, nắng vàng nhạt #FFE9B0 xuyên qua từ PHẢI; L3 VL `dau-2` (quyết tâm, nhìn phải) cỡ 74% H, neo (36%, 100%) → 1.6s cắt nhanh trong shot sang ★`mat-dac-ta` (dải mắt) 0.8s.
- **Động:** 0.0–0.3s VL xoay đầu từ ngoái trái → nhìn phải (thay `dau-3` → `dau-2` ở 0.15s, kèm mờ chuyển động 8 px ngang + tóc vung theo quán tính); tóc bay về TRÁI mạnh hơn; 1.6s ĐT mắt — con ngươi phản chiếu bầu trời sáng.
- **Máy:** 0.3–1.6s đẩy nhanh zoom 100→112% `cd`; 1.6–2.4s ĐT zoom 100→104%.
- **Hiệu ứng:** tia nắng (god rays) quét từ phải; lens flare ngang nhẹ khi đầu quay vào nắng (0.3s).
- **Âm:** trống dồn tăng tốc −18 → −12 dB · 0.3 hợp xướng M1 (bản hùng tráng) vào · 2.3 im 0.1s trước cú trống lớn.

#### S24C · 3.6s · 02:00.1–02:03.7 · B08 duong-nui · NẮNG SÁNG — LOGO
- **Cỡ/góc:** TOÀN rộng · ngang hơi cao. Xe ngựa nhỏ (★`xe/xe-ct-nghieng` + ngựa, cỡ 7% H) chạy TRÁI → PHẢI trên đường men núi ở 1/3 dưới; núi trùng điệp, sương tan.
- **Lớp:** L0 trời nắng · L1 núi xa 4 lớp · L2 vách núi, thông · L3 đường + xe · L4 cành thông mép trên trái.
- **Động:** xe dịch phải 6% trong shot; **0.0s cú trống lớn** + 0.1–0.7s **vệt sáng lam** (tiên nhân xa, chỉ là vệt) vút qua đỉnh núi phía PHẢI-trên từ (60%, 18%) → (105%, 10%) — gọi lại móc câu; mây trên đỉnh núi bị xé.
- **Máy:** 0.0–3.6s nâng khung 4% + zoom 104→100% `cd`.
- **Chữ:** 1.0s logo **TIÊN NGHỊCH** hiện giữa khung (50%, 42%): nét mực loang mở ra 0.5s (mặt nạ mực) rồi ánh vàng quét qua chữ trái → phải 0.6s; chữ Hán 仙逆 mờ 15% phía sau; 1.8s "Tập 1: Ly hương" hiện dưới (50%, 58%) mờ vào 0.4s. Giữ tới hết shot.
- **Âm:** 0.0 trống lớn "đùng" −6 dB + chiêng · 0.1 vút kiếm −14 dB · M1 bản hùng tráng đỉnh −10 dB · 3.0 nhạc giảm dần.

### ĐOẠN H — NHÁ TẬP SAU (02:03.7–02:08.9) · nhạc M1 nhẹ

#### S25A · 4.4s · 02:03.7–02:08.1 · B09 cong-hang-nhac · SÁNG SƯƠNG
- **Cỡ/góc:** TOÀN · thấp 15° nhìn lên. Bậc đá dài từ đáy khung dẫn thẳng lên cổng sơn môn chìm trong mây ở giữa-trên.
- **Lớp:** L0 trời lam bạc · L1 đỉnh núi + mái điện thấp thoáng · L2 cổng sơn môn đá (50%, 34%) · L3 bậc đá (điểm tụ ở cổng) · L4 sương trôi + cành tùng mép phải.
- **Chuyển vào:** 0.0–0.5s mờ chéo từ S24C (logo tan theo sương).
- **Máy:** 0.0–4.4s đẩy chậm lên bậc đá: zoom 100→118% + nâng khung 6%, `cdh`.
- **Động:** sương cuộn qua bậc đá, 2 cánh hạc nhỏ bay qua cổng (1.5–3.5s), chuông gió.
- **Thoại/chữ:** 0.5s DẪN **T25** "Thiết Trụ… liệu có được chọn?" (chậm, bí ẩn). 2.6s chữ "Tập sau: Ngày tuyển chọn" (Noto Serif 52 px, ngà) hiện giữa dưới (50%, 80%), mờ vào 0.5s, giữ đến hết.
- **Âm:** M1 pad + chuông xa −18 dB · gió núi · chuông chùa lớn một tiếng ở 2.6 (vang dài).

#### S25B · 0.8s · 02:08.1–02:08.9 · ĐEN
- 0.0–0.3s mờ về đen; tiếng chuông S25A ngân tắt dần hết 0.8s. (Màn hình cuối/đăng ký kênh thêm sau nếu cần — không tính vào thời lượng.)

---

## 5. Những khoảnh khắc "ĐINH" — phải làm xuất sắc

### Đinh 1 — Móc câu 4.6 giây đầu (S01A–S01C)
- Mục tiêu: người lướt YouTube dừng lại trong 2 giây. Hình phải lạ và lớn: trăng chiếm gần nửa khung, bóng người bay **ngược sáng** (không lộ mặt = tò mò).
- Mẹo: mở từ đen + **âm thanh vào trước hình** 0.3 s (gió + chuông) → não chú ý. Vệt kiếm phải **có trọng lượng**: tăng tốc (nd), rung máy đúng lúc qua trăng, mây bị xé — không chỉ là vạch sáng trôi.
- **Khớp hình** vệt lam → vệt mây cam: phải trùng vị trí và độ nghiêng tới từng pixel; làm thử 3 kiểu thời lượng (0.3/0.4/0.6 s) chọn cái mượt nhất.
- Câu dẫn đọc chậm, thì thầm; dấu "…" nghỉ đủ 0.4 s.

### Đinh 2 — Sỉ nhục của Vương Trác (S16A–S17)
- Dựng theo công thức "**chân → toàn thân → câu nói**": ĐT giày đặt xuống bậc (0.8 s, tiếng "cộp" + trống) báo hiệu kẻ quyền lực trước khi thấy mặt.
- **Ngược sáng + góc rất thấp**: mặt trời ngay sau đầu VT, viền sáng quanh người, mặt tối 1 bậc — đẹp nhưng lạnh. Gió thổi áo/tóc VT về TRÁI = khí thế ép về phía VL.
- Đổi biểu cảm đúng chữ: "Thằng ngốc" = nhếch mép; BC nói "Đạo Hư thượng tiên" = VT hất cằm + trống + rung máy.
- Không quay VL lúc bị sỉ nhục (VL ngoài khung trái) → dồn cảm xúc cho S18.

### Đinh 3 — Im lặng của Vương Lâm (S18) + lời thề (S19A–S19C)
- S18 là **khoảnh khắc duy nhất phá luật**: nhìn thẳng ống kính, bố cục giữa, khử màu, **tắt hết nhạc**, chỉ nhịp tim. Giữ đủ 3.4 s — đừng cắt sớm; sự im lặng chính là câu trả lời.
- Ảnh S18 (★`dau-nhin-sau`) phải là ảnh nét nhất của cả tập — ưu tiên vẽ đầu tiên. Không chớp mắt.
- S19: chuỗi **ĐT nắm tay siết → TCN ngẩng lên thề → CẬN cha rưng rưng** (cắt nhanh 1.0/4.2/1.4). Nhạc anh hùng **bắt đầu dâng đúng lúc tay siết**, đỉnh ngay sau chữ "chọn". Ánh đèn lồng đỏ-vàng chuyển từ khử màu (S18) sang ấm (S19) = lửa trong lòng.
- S20A–S20B: lời thì thầm của VT **không làm VL quay đầu** (VL đã khác). Đèn lồng tắt từng chiếc → đen → "Nửa tháng sau".

### Đinh 4 — Tiễn biệt (S22A–S23B)
- **Đặc tả tay + giọt nước mắt rơi lên tay nải** (vết thấm loang) — chi tiết nhỏ, cảm xúc lớn, không cần mặt.
- S23A: **từ sau lưng, máy kéo lùi**, không thoại, chỉ sáo — người xem tự thấy nỗi buồn. Xe mờ dần vào sương.
- S23B: CHA không khóc — rít tẩu, đốm lửa đỏ duy nhất trong khung xám (điểm màu đối lập), khói che khoảng trống phía con đi. Giữ máy cố định tuyệt đối.

### Đinh 5 — Kết (S24A–S25B)
- Cấu trúc "**ngoái lại (quá khứ, trái) → quay ra trước (tương lai, phải)**": giọng VT vọng (lời nguyền) → VL quay đầu vào nắng, sương tan, trống dồn → cú trống lớn + vệt kiếm lam (nối móc câu) + logo.
- Cú quay đầu S24B làm **kiểu anime**: 0.15 s đổi đầu + mờ chuyển động + tóc vung theo quán tính + loé nắng, rồi ĐT mắt.
- Im 0.1 s ngay trước cú trống lớn (khoảng lặng làm cú trống nổ hơn).
- Màn nhá: đẩy máy lên bậc đá chậm, chuông chùa vang, câu hỏi bỏ lửng.

### Mẹo chung cho chất "không rẻ tiền"
1. **Mọi lớp đều động** (thở, khói, sương, tóc, đèn) và **có thị sai** khi máy di chuyển — cái làm 2.5D khác slideshow.
2. **Ánh sáng đồng nhất**: nhân vật nền trắng luôn qua lớp phủ giờ + viền sáng đúng phía nguồn + bóng đổ. Thiếu bước này là lộ "dán hình" ngay.
3. **Độ sâu trường ảnh**: tiền cảnh (L4) mờ, nền mờ theo cỡ cảnh (cận → nền mờ 16–24 px).
4. **Tiếng động dày**: không có giây nào chỉ có nhạc + giọng; luôn có nền (gió, dế, đám đông) + tiếng động khớp từng hành động.
5. Đổi biểu cảm **tức thì + nhún 2 khung**, không mờ chéo đầu.
6. Hạt bụi/khói/sương cùng màu ánh sáng cảnh (không trắng tinh giữa cảnh chiều cam).
7. Hiệu chỉnh màu cuối cùng (grade) theo bảng 1.1 cho cả shot, kể cả các tấm nền Gemini (P-c..) để đồng bộ với cảnh ghép.

---

## 6. Danh sách việc cho các khâu

### 6.1 Ảnh cần vẽ thêm (app Gemini) — 5 bắt buộc + 2 dự phòng
Quy ước chung cho mọi lời nhắc: **đính kèm tờ mẫu** của nhân vật (`nhan-vat/*-goc.jpg`) + câu cố định trong `01-nhan-vat.md`; nền TRẮNG TRƠN để tách lớp; khổ 16:9; mỗi ô cách nhau rộng (dễ cắt tự động); không chữ, không khung; ánh sáng trung tính (để lớp phủ giờ tự tô). Sau khi tải về: tách nền bằng `tool-dung/tach_nen.py`, đặt tên đúng mã ★, chạy `danh_muc.py`.

**G1 — Tờ 6 đầu lớn Vương Lâm** (đính kèm `nhan-vat/vuong-lam-15t-goc.jpg`)
```
Use the attached character sheet as the exact reference for this boy: same face, same hair, same eyes, same grey-brown linen robe collar, same 2D Japanese anime style, cel shading, clean line art. Create an expression sheet on a plain pure white background, 16:9, 2 rows x 3 columns, LARGE head-and-shoulders close-ups (each head fills its cell), evenly spaced with wide white gaps, neutral soft lighting, no text, no watermark:
1) three-quarter view facing right, surprised and curious, eyes wide open, lips slightly parted;
2) three-quarter view facing right, bright happy smile, eyes slightly squinting with joy;
3) front view looking straight into the camera, calm cold expression, deep dark determined eyes, lips pressed together, no smile — very detailed eyes;
4) three-quarter view facing right, eyes closed peacefully;
5) looking back over his left shoulder, sad and nostalgic expression, eyes slightly lowered;
6) extreme close-up strip of both eyes only, three-quarter facing right, determined, highly detailed irises with light reflections.
Character: Wang Lin, 15-year-old thin Chinese village boy, gentle scholarly face, deep black determined eyes, long black hair tied in a low ponytail with a brown cloth string, plain grey-brown coarse linen robe. 2D Japanese anime style, cel shading, clean line art, vibrant colors, ancient Chinese xianxia setting.
```
→ lưu: `vuong-lam-15t/dau-ngac-nhien`, `dau-cuoi-tuoi`, `dau-nhin-sau`, `dau-nham-mat`, `dau-ngoai-lai`, `mat-dac-ta`.

**G3 — Tờ 3 đầu Cha với tẩu tre** (đính kèm `nhan-vat/cha-vuong-thien-thuy-goc.jpg`)
```
Use the attached character sheet as the exact reference for this man: same face, wrinkles, stubble, topknot with grey streaks, same brown work robe, same 2D Japanese anime style, cel shading, clean line art. IMPORTANT: his pipe is a long STRAIGHT thin bamboo Chinese tobacco pipe (about arm length) with a tiny brass bowl at the far end — NOT a Western curved pipe. Plain pure white background, 16:9, 3 large head-and-shoulders close-ups in one row, wide white gaps, neutral lighting, no text, no watermark:
1) three-quarter view facing right, shocked and frozen, eyes wide, the long bamboo pipe stopped just before his lips, his hand holding it;
2) three-quarter view facing right, forced awkward smile — mouth smiling but eyes not smiling, slightly tense;
3) side profile facing right, drawing on the long bamboo pipe held in his mouth, eyes narrowed and moist, deep wrinkles, holding back tears, a thin wisp of smoke.
Character: Wang Tianshui, 40-year-old Chinese carpenter father, weathered tanned face with deep wrinkles, short stubble, black hair in a simple topknot with streaks of grey, brown work robe. 2D Japanese anime style, cel shading, clean line art, vibrant colors, ancient Chinese xianxia setting.
```
→ lưu: `cha/dau-sung-so-tau`, `cha/dau-cuoi-guong`, `cha/dau-nghieng-rit-tau`.

**G2 — Tờ tay & đạo cụ** (đính kèm `nhan-vat/vuong-lam-15t-goc.jpg` làm mẫu phong cách + màu ống tay)
```
Use the attached image only as a style and color reference (same 2D Japanese anime style, cel shading, clean line art). Create a props and hands sheet on a plain pure white background, 16:9, 8 separate items evenly spaced with wide white gaps, neutral lighting, no text, no watermark:
1) an adult man's right hand with a dark blue robe sleeve, palm down, gently ruffling hair (hand only, as seen from the side);
2) a thin teenage boy's right hand with a grey-brown linen sleeve, open and relaxed, side view;
3) the same boy's right hand clenched into a tight fist, knuckles tense, side view;
4) two women's hands with faded light-blue cotton sleeves holding out an indigo cloth travel bundle tied with a knot;
5) two old thread-bound Chinese books stacked, one blue cover and one brown cover, slightly angled;
6) a long straight thin bamboo Chinese tobacco pipe with a tiny brass bowl, horizontal;
7) two roasted sweet potatoes;
8) a small rough ceramic wine cup.
```
→ lưu: `tay/ct-xoa-dau`, `tay/vl-nam-mo`, `tay/vl-nam-siet`, `tay/me-trao-tay-nai`, `dao-cu/sach-dong-chi-2`, `dao-cu/tau-tre`, `dao-cu/khoai-nuong`, `dao-cu/chen-ruou`.

**G4 — Xe ngựa & ngựa** (đính kèm `canh/tap01/c16.png` làm mẫu phong cách)
```
Use the attached image only as an art style reference (2D Japanese anime style, cel shading, clean line art). Plain pure white background, 16:9, 5 separate items with wide white gaps, neutral lighting, no people, no text, no watermark:
1) a simple wooden two-wheeled horse cart with a small canvas canopy, plain village style, side view facing LEFT;
2) a brown horse harnessed, standing, side view facing LEFT, full body;
3) close-up of the same brown horse's head, side view facing left, nostrils flared, breathing out;
4) the same simple wooden cart seen from directly behind, small;
5) an expensive dark red lacquered carriage with gold decorations and curtains, side view facing LEFT.
Ancient Chinese xianxia setting.
```
→ lưu: `xe/xe-ct-nghieng`, `ngua/nau-nghieng`, `ngua/nau-dau-phi-hoi`, `xe/xe-ct-sau`, `xe/xe-sang-bc`.

**G5 — Dân làng** (đính kèm `nhan-vat/me-goc.jpg` làm mẫu phong cách)
```
Use the attached image only as an art style reference (same 2D Japanese anime style, cel shading, clean line art). Do NOT copy the woman. Create 6 different ancient Chinese villagers, full body, three-quarter view facing LEFT, standing in a row on a plain pure white background, 16:9, wide white gaps, neutral lighting, no text, no watermark:
1) a very old man with long white hair and white beard, leaning on a wooden walking stick, dignified grey robe;
2) an old woman with a basket of eggs;
3) a middle-aged farmer carrying a chicken;
4) a young woman holding a small wine jar;
5) a thin man with narrow envious eyes, leaning sideways as if whispering;
6) a plump man with a sly smirk, listening.
Simple coarse cotton clothes in muted browns, greys and blues. Ancient Chinese xianxia setting.
```
→ lưu: `dan-lang/ong-cu-gay` (dùng làm Tam tổ phụ), `dan-lang/ba-cu-trung`, `dan-lang/nong-dan-ga`, `dan-lang/co-gai-ruou`, `dan-lang/gay-thi-tham`, `dan-lang/beo-nhech-mep`.

**G6 (có điều kiện) — VL quỳ** (chỉ khi con rối cúi lạy xấu; đính kèm tờ mẫu VL)
```
Use the attached character sheet as the exact reference for this boy (same face, hair, grey-brown linen robe, same 2D Japanese anime style, cel shading, clean line art). Plain pure white background, 16:9, 2 full-body poses, side view facing RIGHT, wide white gap, neutral lighting, no text, no watermark: 1) kneeling upright on both knees, hands on thighs, head slightly lowered, respectful; 2) kowtowing — kneeling and bowing deeply with forehead touching the ground, hands flat on the ground in front.
```
→ `vuong-lam-15t/quy-thang`, `vuong-lam-15t/quy-dap-dau`.

**G7 (tuỳ chọn) — Mẹ trung cảnh** (đính kèm `nhan-vat/me-goc.jpg`)
```
Use the attached character sheet as the exact reference for this woman (same face, bun with wooden hairpin, same 2D Japanese anime style). Her light-blue cotton robe is clean and NOT patched. Plain pure white background, 16:9, waist-up, three-quarter view facing LEFT, crying softly while holding an indigo cloth bundle to her chest, no text, no watermark.
```
→ `me/trung-om-tay-nai-khoc`.

Thứ tự vẽ đề xuất: G1 → G3 → G2 → G4 → G5 (đủ 1 ngày hạn mức). Mỗi tờ kiểm: đúng mặt? đúng hướng nhìn (phải/trái)? tẩu tre thẳng? nền trắng sạch? → sai thì vẽ lại ô đó bằng lượt sau.

### 6.2 Tư liệu đồ vật cần tìm (miễn phí, cho phép thương mại — CC0 ưu tiên, CC-BY ghi công)

| Nhóm | Đồ vật | Dùng ở bối cảnh |
|---|---|---|
| Trời & khí quyển | trời chiều có mây vệt; trời đêm sao; trăng tròn; mây mỏng (PNG trong); sương/khói texture; tia nắng | B01, B02, B08, B09, mọi cảnh |
| Núi & thiên nhiên | dãy núi bóng lớp (kiểu thuỷ mặc); ruộng bậc thang; cây đa cổ thụ; rặng tre; thông; cỏ lau; bụi cỏ tiền cảnh; lá khô bay | B01, B02, B05, B07, B08, B09 |
| Kiến trúc làng | nhà mái ngói cong làng quê (nhiều góc); tường đất vàng; cổng gỗ mái ngói nhỏ; cổng làng gỗ; hiên nhà; cửa sổ giấy song gỗ; vách gỗ trong nhà; giường gỗ; tường gạch xám | B03, B04, B05, B06b, B07 |
| Đồ thợ mộc & sinh hoạt | bàn gỗ vuông; ghế đẩu; chồng gỗ; bàn bào; đục, búa; tượng gỗ khắc dở; vụn gỗ; chum/vò; ngô/ớt khô treo; mâm cơm, bát, đũa, đĩa; đèn dầu; chén rượu | B03, B04 |
| Lễ hội | đèn lồng đỏ (nhiều cỡ, sáng/tắt); dây đèn lồng; cờ phướn; bàn tròn + mâm cỗ; khăn bàn đỏ | B05, B06, B06b |
| Tiên môn | cổng sơn môn đá; bậc đá dài; mái điện trên núi; hạc bay | B09 |
| Hiệu ứng ảnh (bổ sung cho hiệu ứng code) | lens flare; bokeh; bụi đất tung; vệt mực loang (cho logo) | toàn tập |
| Phông chữ | Be Vietnam Pro, Noto Serif, Noto Serif SC (OFL — Google Fonts) | chữ |
| Âm thanh (Freesound CC0 / Pixabay) | gió núi, gió chiều, dế, chim sáng, gà gáy, trâu, vó ngựa (đi/gấp), ngựa hí, ngựa phì hơi, bánh xe gỗ, nhạc ngựa leng keng, bát đũa, lửa đèn tách, đục gỗ, chén cụng, đám đông lễ hội, đám đông xì xào, chiêng, trống taiko, chuông chùa, chuông ngân, kiếm vút, nhịp tim, vải sột soạt, lật sách, tẩu rít, giọt nước | toàn tập |
| Nhạc | M1–M6 (mục 1.6) | toàn tập |

Bối cảnh nào thiếu đồ phù hợp phong cách → báo lại; phương án dự phòng là vẽ cả tấm nền bằng Gemini (nền không người, 1 ảnh/bối cảnh, 16:9) rồi tách lớp bằng tay/độ sâu.

### 6.3 Giọng đọc cần thu (mã câu thoại)
Giọng nháp edge-tts hiện có ở `dung/tap01/giong/cNN-k.mp3` (thời lượng đã khớp kịch bản này). Khi thu bản chính: mỗi câu một tệp `giong/<mã>.mp3`, chừa 0.15 s im đầu/cuối, chuẩn hoá −16 LUFS.

| Mã | Shot | Vai | Câu | Cảm xúc / chỉ dẫn | Tệp nháp |
|---|---|---|---|---|---|
| T01 | S01 | DẪN | Người ta nói… trên trời có những người biết bay. | trầm, chậm, thì thầm kể cổ tích | c01-1 (3.7s) |
| T02 | S02 | DẪN | Vương Lâm, mười lăm tuổi. Cả làng gọi cậu là Thiết Trụ. | ấm | c02-1 (5.5s) |
| T03 | S03A | VL nghĩ | Bên kia núi… là thế giới thế nào? | khẽ, mơ màng, vang trong đầu | c03-1 (3.0s) |
| T04 | S04B | CHA | Thiết Trụ, sang năm thi huyện, con phải đỗ cho cha. | giọng quê, nửa nghiêm nửa thương | c04-1 (4.3s) |
| T05 | S05A | MẸ | Ăn đi con. Chú Tư sắp tới rồi. | dịu, cưng chiều | c05-1 (4.1s) |
| T06 | S06 | CT | Nhị ca! Em tới rồi đây! | sang sảng, cười | c06-1 (3.0s) |
| T07 | S07A | CT | Thiết Trụ, quà của cháu đây. | trìu mến | c07-1 (2.4s) |
| T08a | S08A | CT | Hằng Nhạc Phái thu đệ tử. | hạ giọng, trịnh trọng | tách từ c08-1 |
| T08b | S08B | CT | Suất tiến cử của em… nhường cho Thiết Trụ. | nghỉ ở "…", dứt khoát | tách từ c08-1 |
| T09 | S09 | CHA | Môn phái… của tiên nhân?! | hụt hơi, run | c09-1 (2.7s) |
| T10a | S10A | VL | Tiên nhân là gì ạ? | ngây thơ | c10-1 (2.0s) |
| T10b | S10B | CT | Là người bay lượn trên trời, thần thông quảng đại. | vang nhẹ, kính sợ | c10-2 (3.3s) |
| T11 | S11 | CHA | Thiết Trụ, đời này không được quên ơn chú Tư! | nghiêm, nghẹn | c11-1 (3.6s) |
| T12 | S12 | VL nghĩ | Thế giới bên ngoài… mình sắp được thấy rồi. | thì thầm, háo hức | c12-1 (3.0s) |
| T13a | S13A | Dân nữ | Nhà họ Vương có phúc rồi! | vui, to | c13-1 (2.3s) |
| T13b | S13B | Dân nam | Hừ, gặp may thôi. | khinh, khẽ | c13-2 (2.4s) |
| T14 | S14 | DẪN | Họ hàng từng khinh rẻ, đuổi cha cậu khỏi gia tộc… nay cũng kéo đến. | trầm, mỉa nhẹ cuối | c14-1 (5.2s) |
| T15a | S15A | BC | Nhị đệ, chúc mừng. | kẻ cả, ngọt nhạt | c15-1 (2.6s) |
| T15b | S15B | CHA | Đại ca… mời vào. | gượng, nuốt khan | c15-2 (2.2s) |
| T16 | S16B | VT | Thằng ngốc này đi cũng chỉ phí công. | kiêu, lạnh, chậm | c16-1 (3.0s) |
| T17 | S17 | BC | Con ta đã được Đạo Hư thượng tiên để mắt tới. | khoe khoang, to | c17-1 (3.8s) |
| T19 | S19B | VL | Cha yên tâm. Con nhất định sẽ được chọn! | dịu → chắc nịch | c19-1 (3.9s) |
| T20 | S20A | VT | Mày không có cái số đó đâu. | thì thầm sát tai, mỉa | c20-1 (2.8s) |
| T21 | S21B | CT | Sáng mai Hằng Nhạc Phái tới nhận người. Đi ngay thôi! | gấp, ấm | c21-1 (4.1s) |
| T22a | S22A–B | MẸ | Áo mới, khoai nướng… con nhớ ăn. | nghẹn, cố cười | c22-1 (3.4s) |
| T22b | S22C | CHA | Không được chọn thì cứ về. | cộc, nhỏ, giấu thương | c22-2 (2.5s) |
| T24 | S24A | VT (vọng) | …không có cái số đó đâu. | cắt từ T20 + vang dài + lọc trầm | c24-1 (2.5s) |
| T25 | S25A | DẪN | Thiết Trụ… liệu có được chọn? | chậm, bí ẩn | c25-1 (2.5s) |

Tiếng phụ (không lời/ngắn, thu hoặc lấy kho): W13 đám đông vui ở cổng · W14 tiệc ồn · W17 đám đông "ồ…" · E18 VL hít mũi · E22 MẸ sụt sịt · E06 CT cười lớn · E12 tiếng cười xa CHA–CT.

---

## 7. Chỗ cần chủ dự án quyết

1. **Độ nét cận cảnh:** ảnh tờ mẫu nhỏ (đầu ~200 px) → cận cảnh nhân vật khác VL sẽ hơi mờ. Chọn: (a) chấp nhận, giữ cỡ trung cận + nền mờ (mặc định kịch bản này); (b) cho cài công cụ phóng ảnh anime miễn phí chạy trên máy (Real-ESRGAN anime, tải ~50 MB, không tốn tiền) — đề xuất (b).
2. **Dùng 6 ảnh cảnh Gemini có sẵn làm nền liền** (S01, S02B, S03A, S04B, S05A, S16B) cho đỡ việc, hay ghép lại hết cho đồng bộ phong cách? Đề xuất: dùng, có hiệu chỉnh màu; riêng P-c16 là phố huyện (không phải đầu làng) — dùng tạm, nếu chủ dự án thấy lệch thì ghép B07.
3. **Tổng 128.9 s** (dài hơn bản 3 ~26 s do tách shot cho đẹp). Giữ, hay cắt về ~118 s theo "đường cắt dự phòng" (bỏ 5 shot phụ)?
4. **Thứ tự vẽ 5 ảnh Gemini** G1→G3→G2→G4→G5 (1 ngày hạn mức) — duyệt lời nhắc ở mục 6.1.
5. **Nhạc:** chỉ dùng nhạc miễn phí thương mại (YouTube Audio Library/Pixabay) — đồng ý? Có muốn nhạc tiên hiệp chủ đề riêng (phải tự sáng tác/đặt) cho các tập sau?
6. **Tam tổ phụ** chỉ xuất hiện thoáng (ông cụ dân làng) và lược cảnh cha nâng chén (như bản 3) — giữ vậy?
