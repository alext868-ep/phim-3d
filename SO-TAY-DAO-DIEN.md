# SỔ TAY ĐẠO DIỄN — Tiên Nghịch (anime 2D tách lớp)

Bản 1 · 01/01/2027 · phiên `phim-dao-dien`. **Bắt buộc cho mọi phiên** (kịch bản, dựng lớp, con rối, hiệu ứng, vẽ, dựng phim).
Dàn cảnh từng shot Tập 1: `DAN-CANH-TAP01.md`. Thắc mắc: ghi vào `HOI-DAO-DIEN.md`, phiên đạo diễn trả lời.

**Thứ tự ưu tiên khi các tệp nói khác nhau:**
1. Sổ tay này (luật chung) và `DAN-CANH-TAP01.md` (vị trí đứng, hướng nhìn, máy quay, các mục "SỬA:") — thắng về **dàn cảnh, máy quay, diễn xuất**.
2. `02-tap01-kich-ban-ky-thuat.md` — thắng về **thời lượng, thoại, âm thanh, màu, tư liệu** (trừ chỗ DAN-CANH ghi "SỬA:").
3. `02-tap01-kich-ban.md` — mạch truyện, thoại đã duyệt.

Ba câu tóm cả sổ tay:
> **Máy đứng yên, người diễn.** Muốn lại gần thì **cắt** sang cỡ khác, đừng zoom.
> **Ai cũng đang sống**: thở, chớp mắt, nhìn người đang nói, phản ứng.
> **Cái gì động cũng phải có lý do**: máy, khói, lá, ánh sáng, nhạc.

---

## 1. Ngôn ngữ máy quay

### 1.1 Mặc định: MÁY ĐỨNG YÊN
- Mặc định mọi shot **khoá máy**: không zoom, không lia, không trôi. Ở `dung_canh.py`: `"may"` chỉ có **một** khung hình chính (hoặc hai khung giống hệt nhau).
- **Bỏ luật cũ "máy trôi 1–2% cho có sống"** (mục 1.3 kịch bản kỹ thuật). Cảnh sống nhờ **nhân vật và không khí**, không nhờ máy trôi.
- Tối thiểu **60% số shot** của một tập là máy đứng yên. (Tập 1 sau khi sửa: 32/48 shot đứng yên.)

### 1.2 Khi nào được chuyển động máy — phải có MỘT lý do trong bảng này

| Chuyển động | Lý do hợp lệ | Ngưỡng | Ví dụ Tập 1 |
|---|---|---|---|
| **Đẩy vào** (push/zoom vào) | cảm xúc dâng lên **tại một chữ/một khoảnh khắc** cụ thể | ≤ **8%**, bắt đầu đúng chữ/hành động kích hoạt (không bắt đầu ở 0.0s cho có) | S08B "…nhường cho Thiết Trụ", S16B, S19B |
| **Lia theo** (pan/tilt) | đi theo một vật/người **đang di chuyển** | máy khởi động **chậm hơn** chủ thể 4–6 khung, dừng **sau** chủ thể 4–8 khung; luôn chừa khoảng trống phía trước hướng đi | S01C đuổi vệt kiếm, S07B nâng theo sách, S15A theo BC |
| **Mở hé / lộ cảnh** (tilt, cẩu) | **giới thiệu** không gian lớn một lần ở đầu cụm | 1 lần/cụm cảnh | S01A ngẩng lên trăng, S02A hạ xuống làng, S14 cẩu hạ quảng trường |
| **Kéo lùi** (pull back) | bỏ lại / cô đơn / chia ly | **dùng 1 lần/tập** để giữ sức nặng | S23A tiễn biệt |
| **Zoom giật** (smash-in 0.1–0.15s) | sốc, sững sờ | ≤ 8%, tối đa **2 lần/tập** | S09 cha sững người |
| **Rung** | **va chạm vật lý** (tiếp đất, xe khựng mạnh, đòn đánh) hoặc **sức mạnh siêu nhiên** (kiếm bay, chiêu thức) | 0.1–0.3s, nhẹ 2–4 px (đòn đánh về sau mới dùng vừa/mạnh) | S01B kiếm qua trăng, S06 CT tiếp đất, S16A bước chân "cộp" |
| **Rung liên tục nhẹ** | máy đặt trên vật đang chạy (xe ngựa) | 1–2 px | S24A trên xe |

**Điểm nhấn (vượt ngưỡng 8%)** chỉ cho các shot đinh đã liệt kê: S14 (cẩu 22%), S18 (đẩy tới 12% — 28% nếu có ảnh G1 nét), S23A (kéo lùi 12%), S24B (đẩy 12%), S25A (đẩy 12%). Phiên nào muốn thêm điểm nhấn → hỏi ở `HOI-DAO-DIEN.md`.

### 1.3 Luật cứng về máy
1. **Tối đa 1 chuyển động máy / shot.** Lia + zoom cùng hướng để "chỉnh khung" một lần tính là 1; zoom vào rồi zoom ra = 2 → cấm.
2. **Cấm zoom vào–ra trong cùng shot** (lỗi thu-c16: 1.0 → 1.65 → 1.08).
3. **Cấm rung khi đang nói thoại** và rung vì "nhạc căng". Nhấn nhạc → dùng **cắt** hoặc đổi biểu cảm, không rung.
4. Chuyển động máy **có đầu có cuối** (easing `inout`/`ra`), không trôi đều lửng lơ suốt shot.
5. **Giới hạn phóng tư liệu:** ảnh nhân vật hiển thị ≤ **2×** kích thước gốc (đầu tờ mẫu ~200–270 px → đầu trên khung ≤ ~540 px, tức ≈ 50% chiều cao khung). Muốn cận hơn → cần ảnh vẽ khổ lớn (G1/G3) hoặc phóng ảnh anime (chờ chủ dự án duyệt). Tính cả zoom máy vào hệ số phóng.
6. Không xoay nghiêng máy (dutch) trừ cảnh tưởng tượng/ác mộng (Tập 1: không có).

### 1.4 Cỡ cảnh và nhịp cắt thay cho zoom
- Muốn lại gần → **cắt** sang cỡ khác. Hai shot liền nhau cùng nhân vật phải khác **≥ 1 bậc cỡ** (TOÀN / TRUNG / TCN / CẬN / ĐT) **hoặc** đổi góc ≥ 30°.
- Mỗi cụm cảnh: **TOÀN định vị** (ai ở đâu) → TRUNG (quan hệ) → CẬN (cảm xúc). Không mở cụm bằng cận trừ khi chủ ý gây bất ngờ.
- Cắt **theo hành động** (đang đứng dậy, đang quay đầu → cắt, shot sau tiếp đúng tư thế đó), **theo ánh nhìn** (nhân vật nhìn ra ngoài khung → cắt sang thứ họ thấy), **theo phản ứng** (câu nói xong → cắt sang mặt người nghe).
- Cắt sau khi câu thoại hết ≥ 0.3s; câu quan trọng giữ thêm 0.5–1.0s để người xem "thấm".

### 1.5 Trục và hướng
- **Trục hành trình (luật số 1 của bộ phim):** thế giới bên ngoài / núi / Hằng Nhạc Phái **luôn ở BÊN PHẢI**. Nhà, làng, quá khứ ở **BÊN TRÁI**. Người từ ngoài đến (Chú Tư, Bác Cả, Vương Trác, dân làng đến chúc) vào khung **từ phải**. Rời làng: đi **trái → phải**. Ngoái nhìn quá khứ = nhìn **trái**.
- **Trục 180° hội thoại:** mỗi cảnh có một đường nối hai phe; máy luôn ở **một phía** đường đó (sơ đồ từng bối cảnh trong DAN-CANH). Gia đình (Cha–Mẹ) bên **trái** nhìn phải; khách/đối thủ bên **phải** nhìn trái.
- **Hướng nhìn khớp nhau:** A nhìn phải thì shot đáp của B phải nhìn trái, độ cao ánh mắt khớp quan hệ (người cao nhìn xuống → shot đáp người thấp nhìn lên một chút).
- **Khớp hành động khi cắt:** tư thế, tay cầm đồ, hướng đầu, ánh sáng cuối shot trước = đầu shot sau. Đồ vật (bát, tẩu, sách, tay nải) phải ở cùng tay, cùng chỗ.
- **Nhìn thẳng ống kính: CẤM** — duy nhất S18 (phá lệ có chủ đích). Nhân vật luôn nhìn **người khác hoặc vật trong truyện**, không nhìn khán giả (lỗi cả 2 video thử).

---

## 2. Dàn cảnh (blocking)

### 2.1 Vị trí theo quan hệ
| Quan hệ | Cách đặt |
|---|---|
| Gia đình (Cha–Mẹ–VL) | **gần nhau**, khoảng cách ≤ 1 thân người, cùng độ cao, cùng phía trục (trái); hay chạm nhau (tay mẹ, tay chú xoa đầu) |
| Chú Tư (ân nhân, người ngoài nhưng thân) | vào từ **phải**, rồi **bước vào vòng gia đình** (đứng/ngồi sát VL) — khoảng cách thu hẹp dần theo cảnh |
| Bác Cả, Vương Trác (kẻ khinh người) | đứng **xa** (≥ 2 thân người), **cao hơn** (trên bậc xe, bậc đá cổng làng, máy thấp), **chiếm khung** (cỡ to, ngược sáng, áo bay), không chạm vào nhà VL; chỉ chạm nhau (tay BC lên vai VT = phe cánh) |
| Dân làng (nền) | chia **ngưỡng mộ** (ở vùng sáng, quay về nhà VL, cười) và **ghen tị** (vùng râm, ghé tai, liếc) |

### 2.2 Vào / ra khung
- Người vào khung bắt đầu **hoàn toàn ngoài khung** và vào **bằng hành động** (đi, nhảy xuống, quay người) — **không hiện ra tại chỗ**.
- Ra khung: đi hết khỏi khung rồi mới cắt, hoặc cắt khi còn nửa người (cắt theo hành động). Không biến mất giữa khung.
- Hướng vào/ra theo trục hành trình (mục 1.5). Một người ra khung bên phải ở shot A thì ở shot B phải vào từ bên **trái** (tiếp tục cùng hướng đi).
- **Đi bộ:** chân phải có điểm chạm đất, tốc độ trượt nền = độ dài bước × nhịp; **cấm trượt băng** (thân trôi mà chân đứng im — lỗi thu-c16). Khi rig chân chưa xong: khung từ hông trở lên, hoặc che chân bằng tiền cảnh (bàn, chum, bờ rào, cỏ).
- Đổi từ dáng nghiêng sang dáng thẳng phải có **động tác quay người** (2–3 khung trung gian: chớp mắt + nhún + lật), không "bụp" đổi ảnh.

### 2.3 Đặt người trong khung
- Mắt ở đường 1/3 trên (y ≈ 30–36%). Chừa **khoảng nhìn** phía mắt nhìn tới (nhìn phải → đặt x ≈ 30–40%).
- Không đặt hai nhân vật đứng thẳng hàng cùng cỡ cùng tư thế quay mặt ra máy như ảnh thẻ (lỗi thu-c16). Lệch độ sâu (một người gần một người xa), lệch độ cao, nghiêng về phía nhau.
- Mỗi khung có **tiền cảnh – trung cảnh – hậu cảnh**: tiền cảnh mờ (cột hiên, gỗ, cỏ, vai người) để tạo chiều sâu; nhân vật ở trung cảnh; hậu cảnh kể bối cảnh (nhà, cổng, núi).
- Nhân vật đứng phải **đứng trên mặt đất của bối cảnh** (chân khớp đường đất/sàn, bóng đổ khớp hướng sáng), đúng **tỉ lệ** với cửa, bàn, xe (người cao ~1.7 lần chiều cao bàn ăn; cửa cao hơn đầu người).

### 2.4 Nhân vật nền (dân làng, đám đông)
- Luôn có việc: xách quà, phe phẩy quạt, bế con, gật gù nói chuyện — chu kỳ chậm, biên độ nhỏ, **lệch pha** nhau.
- **Phản ứng** với sự kiện chính: câu nói to → quay đầu nhìn (lệch nhau 0.1–0.3s); VT sỉ nhục → im, khựng, vài người ghé tai.
- Không nhìn máy, không đi ngang trước mặt nhân vật chính khi họ đang nói, không sáng hơn nhân vật chính.
- Càng xa càng nhỏ, mờ, nhạt màu (theo sương/ánh sáng).

---

## 3. Diễn xuất con rối

### 3.1 Nhịp sống (bật mặc định cho MỌI nhân vật trong khung, trừ khi ghi rõ)
| Nhịp | Thông số |
|---|---|
| Thở | nhún 0.4–0.8% chiều cao, chu kỳ 3–4.5s, **mỗi người lệch pha**; hồi hộp/khóc: chu kỳ 1.5–2s |
| Chớp mắt | ngẫu nhiên **3–5 giây/lần** (người lo âu 2–3s); 1 lần chớp ≈ 5 khung (mở→hé→nhắm→hé→mở); hay chớp **khi quay đầu** hoặc khi đổi ý nghĩ |
| Đổi trọng tâm | 4–8 giây/lần: thân dịch 0.5–1% ngang + nghiêng 0.5–1° rồi ở yên |
| Vi động đầu | đầu lắc rất chậm ±1° (nhiễu mượt), không đều tăm tắp |
| Tóc/áo | gió nhẹ theo **hướng gió của cảnh** (thống nhất mọi lớp: khói, lá, tóc cùng một hướng) |

Ngoại lệ có chủ đích: **S18** (VL không chớp, không đổi gì — sự im lặng là diễn xuất).

### 3.2 Nói và nghe
- **Người nói:** miệng mấp máy theo biên độ tiếng (tối thiểu 3 hình miệng: khép / hé / mở; giữ mỗi hình ≥ 2 khung; khép lại ở chỗ ngắt > 0.15s; **ngừng nói là khép miệng**). Lời nghĩ trong đầu / lời dẫn: **không** mấp máy. Kèm 1 cử chỉ nhấn ở chữ quan trọng (gật, đưa tay, hất cằm, gõ tẩu).
- **Người nghe phải phản ứng** trong 0.3–0.6s sau chữ quan trọng: chớp, gật, đổi biểu cảm, khựng tay, liếc sang người khác. **Người nghe nhìn người nói.**
- Không ai đứng im như tượng trong khung > 1.5s (trừ chủ ý, có ghi trong DAN-CANH).

### 3.3 Động tác: chuẩn bị → thực hiện → dư âm
- **Chuẩn bị** (anticipation): ngược hướng 10–15% biên độ, 3–6 khung (nhún trước khi nhảy, rụt tay trước khi vẫy, hít vào trước khi hét).
- **Thực hiện:** nhanh, dứt khoát (easing `vao`/`ra`), không tuyến tính.
- **Dư âm** (follow-through): vượt quá 5–10% rồi về, tóc/áo/tay áo đến **trễ** 2–4 khung so với thân, tiếp đất có nén 2 khung.
- Đổi biểu cảm: **đổi tức thì + nhún 2 khung** (kiểu chuyển khoá hình anime), không mờ chéo hai mặt.
- Động tác lớn mà con rối không làm được (quỳ, đặt tay lên vai, ôm) → tư thế chốt (ảnh riêng) + chuyển tiếp nhanh 2–4 khung + nhún, hoặc **cắt cận** sang tay/mặt để giấu đoạn khó.

### 3.4 Tính cách qua dáng
| Nhân vật | Dáng & nhịp |
|---|---|
| Vương Lâm | ít động tác, chậm, ánh mắt làm việc chính; khi quyết tâm: một động tác dứt khoát (ngẩng, siết tay, gật) |
| Cha | nặng, chậm, tay không rời tẩu; cảm xúc giấu sau việc làm (gõ tẩu, rít tẩu, quay mặt đi) |
| Mẹ | mềm, hay chạm con (gắp, vuốt áo, nắm tay), mắt hay nhìn con |
| Chú Tư | to, nhanh, rộng tay, cười cả người; nghiêm thì hạ hẳn giọng và ngồi yên |
| Bác Cả | ít động, tay chắp sau lưng/ trước bụng, cằm hơi ngẩng, cười không tới mắt |
| Vương Trác | đứng thẳng, cằm ngẩng, nhìn xuống, động tác lười và chậm (khinh không thèm cố) |

---

## 4. Ánh sáng, màu, hiệu ứng không khí

### 4.1 Ánh sáng có nguồn
- Mỗi bối cảnh có **nguồn sáng chính có thật** (mặt trời, đèn dầu, đèn lồng, trăng) ghi trong sơ đồ DAN-CANH. Hướng sáng trên mặt nhân vật, viền sáng (rim) và **bóng đổ** phải khớp nguồn — **giữ nguyên hướng trong suốt cảnh**, kể cả khi cắt góc.
- **Ngược sáng** (mặt trời sau lưng): mặt tối 1 bậc + viền sáng dày + bóng đổ **về phía máy**. (thu-c16: mặt trời sau lưng VT mà mặt VT sáng đều, không viền → sai.)
- Màu theo cảm xúc giữ đúng bảng 1.1 kịch bản kỹ thuật (chiều ấm → tối ấm → đêm lạnh → lễ hội đỏ → đối đầu lạnh → sương xám).
- Đổi ánh sáng trong shot chỉ khi có **sự kiện**: đèn tắt (S20), mây che trăng (S12), nắng xuyên sương (S24B).

### 4.2 Hiệu ứng không khí: có chủ đích, có nguồn
1. **Có nguồn trong truyện:** khói phải bốc từ bếp/ống khói/tẩu/bát cơm; lá rơi chỉ khi **có cây** trong cảnh hoặc ngay ngoài khung đã được định vị; bụi nắng chỉ trong **vệt nắng**; đom đóm chỉ ở cảnh đêm có cỏ/ruộng.
2. **Tối đa 3 hiệu ứng không khí / shot**, trong đó **1 hiệu ứng chính** (nhìn thấy rõ), còn lại rất nhẹ. Cận mặt: tối đa 1 (thường là bụi nắng mờ sau đầu).
3. **Cùng hướng gió, cùng màu ánh sáng** (hạt bụi cảnh chiều màu cam, không trắng tinh).
4. Không cho hạt/lá **bay ngang mặt** nhân vật đang nói (thu-c03: lá bay ngang mặt VL, không có cây).
5. Hiệu ứng điện ảnh (loé, chớp, vệt tốc độ, viền tối mạnh): chỉ ở khoảnh khắc đinh; Tập 1 dùng: S01B, S09 (chớp 25%), S10B (viền sáng tưởng tượng), S24B–C. **Không vệt tốc độ ở Tập 1** (chưa có đánh nhau).
6. Hiệu ứng **kể chuyện** được ưu tiên: khói tẩu đứng lại (S09), đèn lồng tắt từng chiếc (S20), giọt nước mắt thấm vải (S22A), khói tẩu che khoảng trống con đi (S23B).

---

## 5. Âm thanh và nhịp

- **Thoại là vua:** khi có thoại, nhạc hạ (−20 dB), tiếng động nền giữ nhỏ.
- **Khoảng lặng trước câu quan trọng** 0.3–0.6s (không nhạc dâng, chỉ tiếng nền). Sau câu quan trọng giữ hình 0.5–1.0s.
- **Luôn có tiếng nền** của bối cảnh (dế, gió, đám đông xa) — không có giây nào "chết" trừ im lặng chủ ý (S18, trước cú trống S24C).
- **Tiếng động khớp hành động** từng khung: tiếp đất, gõ tẩu, đặt bát, cụng chén, bước chân "cộp".
- **Nhạc vào/ra ở chỗ đổi cảm xúc hoặc đổi cảnh**, không khởi động lại ở mỗi shot. Cắt nhạc dứt khoát khi cần sốc (S08A nhạc lặng, S18 tắt hết).
- Âm thanh **đi trước hình** 0.2–0.6s khi chuyển cảnh (vó ngựa, gà gáy) — nối cảnh mượt.
- Nhịp cắt theo nhịp thoại và nhạc: cảnh êm 3–5s/shot, cao trào 1–3s.

---

## 6. ĐIỀU CẤM (rút từ nhận xét chủ dự án + lỗi 2 video thử)

1. ❌ Zoom/lia **không lý do**; máy trôi "cho có sống"; zoom vào rồi ra trong một shot.
2. ❌ > 1 chuyển động máy / shot; zoom > 8% ngoài các điểm nhấn đã duyệt.
3. ❌ Rung máy khi nói thoại hoặc để "nhấn nhạc".
4. ❌ Nhân vật **nhìn thẳng ống kính** (trừ S18), nói chuyện với khán giả thay vì với nhau.
5. ❌ Đứng im như tượng; người nghe không phản ứng; miệng không mấp máy khi nói; miệng mấp máy khi đang nghĩ.
6. ❌ **Trượt băng**: thân trôi ngang mà chân không bước.
7. ❌ Hiện ra/biến mất tại chỗ; đổi dáng nghiêng → thẳng "bụp" không có động tác quay.
8. ❌ Hai nhân vật đứng thẳng hàng, cùng cỡ, quay mặt ra máy như ảnh thẻ.
9. ❌ Khách/đối thủ đi vào từ bên **trái** (vùng nhà/làng); vượt trục 180°.
10. ❌ Phóng ảnh nhân vật quá 2× (mặt mềm nhoè).
11. ❌ Ánh sáng không có nguồn; ngược sáng mà mặt sáng đều; thiếu bóng đổ hoặc bóng sai hướng.
12. ❌ Lá/hạt/khói không có nguồn; > 3 hiệu ứng không khí một shot; hạt bay ngang mặt người đang nói.
13. ❌ Nền vẽ code dạng khối hộp xám (dãy "nhà" hình chữ nhật, đất phẳng một màu) xuất hiện rõ nét — chỉ được làm lớp rất xa, mờ, hoặc thay bằng tư liệu ghép.
14. ❌ Một shot dài kể nhiều nhịp (thu-c16 gộp 10s): mỗi nhịp kịch (vào – nói – phản ứng) là **shot riêng** theo kịch bản kỹ thuật.
15. ❌ Khung đen chữ "cảnh NN" trong bản gửi chủ dự án (chỉ dùng nội bộ).
16. ❌ Đạo cụ sai truyện: tẩu Tây cong (phải tẩu tre dài thẳng), áo mẹ có vá ở cận cảnh.

---

## 7. Quy trình cho mỗi shot (trước khi dựng video)

1. Đọc mục shot trong `DAN-CANH-TAP01.md`: ai đứng đâu, nhìn đâu, máy làm gì, **điểm nhấn** là gì.
2. Xuất **3 ảnh kiểm** (`--chi-khung` đầu / giữa / cuối) → tự kiểm theo bảng dưới.
3. Đạt mới dựng video. Không chắc → hỏi `HOI-DAO-DIEN.md` thay vì đoán.

**Bảng tự kiểm (trả lời "có" hết mới dựng):**
- [ ] Máy đứng yên, hoặc đúng 1 chuyển động có lý do trong bảng 1.2?
- [ ] Ai nhìn ai đúng sơ đồ? Không ai nhìn ống kính?
- [ ] Người vào/ra đúng phía trục hành trình?
- [ ] Mọi người trong khung có thở + chớp mắt + người nghe phản ứng?
- [ ] Chân chạm đất đúng mặt nền, bóng đổ đúng hướng nguồn sáng, tỉ lệ đúng với đồ vật?
- [ ] Hiệu ứng ≤ 3, có nguồn, cùng hướng gió?
- [ ] Ảnh nhân vật phóng ≤ 2×?
- [ ] Shot này **nói được một điều** (điểm nhấn) — người xem thấy gì, cảm gì?
