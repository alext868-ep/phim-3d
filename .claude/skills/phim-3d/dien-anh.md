# Điện ảnh cho phim 3D toon — cỡ cảnh, dàn cảnh, nhịp cắt

Tài liệu phụ của skill `phim-3d`. Viết lại bằng lời dự án từ ngữ pháp điện ảnh phổ thông + các skill công khai đã đọc (xem "Nguồn" cuối tệp). Dùng khi viết shot JSON; thư viện kiểu shot nằm trong `thu-3d/engine/dienanh.js` + `mayquay.js`.

## 1. Cỡ cảnh và khi nào dùng
| Cỡ | Khung | Dùng khi | Ống kính gợi ý (fov dọc ≈) |
|---|---|---|---|
| Toàn cảnh rộng (EWS) | người rất nhỏ, thấy cả làng/ núi | mở cảnh, đổi địa điểm, sau trận đánh (dư âm) | 18–24 mm (fov 55–65) |
| Toàn (WS) | cả người + môi trường | ai đứng đâu, quan hệ không gian | 24–35 mm (fov 40–55) |
| Trung (MS) | ngang hông | thoại thường, cử chỉ tay | 35–50 mm (fov 27–38) |
| Cận trung (MCU) | ngang ngực | thoại có cảm xúc | 50–85 mm (fov 16–27) |
| Cận (CU) | mặt | phản ứng, quyết định, nội tâm | 85 mm (fov ~16) |
| Đặc tả (ECU) | mắt, tay kết ấn, mũi kiếm | khoảnh khắc đinh, chi tiết truyện | 100–135 mm (fov 10–13) |
Ống dài (fov nhỏ) ép hậu cảnh → nền mờ, nhân vật tách nền; ống rộng đặt gần → méo, năng lượng cao (dùng cho đòn đánh lao vào máy).

## 2. Quy tắc trục 180° và hướng nhìn
- Hai nhân vật nói chuyện = một đường trục nối hai người. Mọi máy của cảnh đó đứng **cùng một bên** trục → A luôn nhìn sang phải khung, B nhìn sang trái. Qua trục chỉ khi: máy di chuyển qua trục trong shot, hoặc chèn một shot đứng ngay trên trục, hoặc nhân vật đổi vị trí trong shot.
- Đường nhìn (eyeline): shot cận của A nhìn lệch về phía B ở đúng độ cao (người lớn nhìn xuống đứa trẻ → máy cận đứa trẻ hơi cao, máy cận người lớn hơi thấp).
- Hướng di chuyển giữ nhất quán giữa các shot (đi từ trái sang phải thì shot sau vẫn trái → phải), nếu không khán giả tưởng quay đầu.

## 3. Phủ cảnh (coverage) cho cảnh thoại
Mẫu chuẩn, chỉnh theo cảm xúc:
1. **Thiết lập** (WS/ master): ai ở đâu, ánh sáng, giờ. 2–4 s.
2. **Qua vai (OTS)** A → B và B → A, đối xứng cỡ cảnh. Thoại thường nằm ở đây.
3. **Cận** khi cảm xúc lên (tin dữ, quyết định). Càng căng càng cận, càng ít người trong khung.
4. **Phản ứng**: cắt sang người NGHE ở câu then chốt — thường mạnh hơn nhìn người nói.
5. **Chèn (insert)**: vật kể chuyện (lá thư, túi bạc, thanh kiếm) ECU.
6. Về lại toàn khi cảnh đổi nhịp hoặc có người vào/ ra.
Không giữ một cú máy > 8 s khi có thoại dài; cắt theo câu hoặc theo nửa câu có cảm xúc.

## 4. Phủ cảnh cho cảnh đánh (khối hành động)
Nhịp bốn phần cho mỗi "chiêu": **chuẩn bị → ra đòn → va chạm → dư âm**.
- Chuẩn bị: cận mặt/ tay kết ấn, linh lực tụ, máy đứng yên hoặc đẩy chậm vào. Cho khán giả biết chuyện gì sắp tới.
- Ra đòn: cỡ trung/ toàn, ống rộng, máy đi theo hướng đòn; tàn ảnh/ vệt tốc độ.
- Va chạm: **giữ khung 2–4 khung hình (hit-stop)**, loé sáng, rung máy ngắn, có thể đổi góc ngay khoảnh khắc chạm (cắt trên hành động).
- Dư âm: toàn cảnh rộng, bụi/ khói tan, nhân vật đứng lại thở; quay chậm 0.3–0.5× cho khoảnh khắc đinh.
- Luôn rõ **địa lý**: ai ở trái, ai ở phải; sau 3–4 shot cận phải có một shot toàn nhắc lại vị trí.
- Đổi góc theo trục năng lượng: người thắng thế quay góc thấp (to lớn), kẻ thua góc cao (nhỏ bé).

## 5. Bố cục khung
- Quy tắc 1/3: mắt nhân vật nằm trên đường 1/3 trên; người nhìn sang phải thì đặt ở 1/3 trái (chừa **khoảng nhìn** phía trước mặt).
- Tiền cảnh che khung (cành cây, cột nhà, vai người khác mờ) tạo chiều sâu — dùng `tienCanh` trong engine.
- Ba lớp sâu: tiền – trung – hậu cảnh; hậu cảnh tối/ lạnh hơn chủ thể.
- Tránh dàn hàng ngang chính diện (lối truyện tranh). Xếp người theo đường chéo sâu vào khung.
- Headroom vừa đủ; cận thì được cắt đỉnh đầu, không cắt cằm.

## 6. Máy chuyển động có lý do
| Chuyển động | Nghĩa |
|---|---|
| Đẩy vào chậm (dolly in) | nhận ra điều gì, cảm xúc dâng |
| Kéo ra (dolly out) | cô đơn, bị bỏ lại, lộ bối cảnh lớn |
| Lia theo (pan/ track) | đi theo nhân vật đang di chuyển |
| Vòng quanh (orbit) | khoảnh khắc đỉnh, biến đổi, đối đầu |
| Cẩu lên (crane up) | kết cảnh, nhìn trời, siêu thoát |
| Rung tay (handheld nhẹ) | hỗn loạn, sợ hãi |
Đứng yên là mặc định (luật 1 SKILL.md).

## 7. Nhịp dựng
- **Cắt trên hành động**: cắt giữa cử động (đứng dậy, vung tay) → chuyển mượt.
- **J-cut / L-cut**: tiếng của shot sau vào trước hình (J), hoặc tiếng shot trước kéo sang hình sau (L) — làm thoại liền mạch, bớt cảm giác "cắt".
- Độ dài shot theo cảm xúc: đời thường 3–6 s; căng thẳng 1.5–3 s; đánh nhau 0.8–2.5 s; dư âm/ buồn 4–8 s.
- Nhịp thở sau câu quan trọng: giữ 0.5–1 s phản ứng trước khi cắt.
- Chuyển cảnh: cắt thẳng là chính; mờ dần (fade) chỉ khi đổi thời gian lớn; khớp hình (match cut — vầng trăng → chén nước) cho chuyển địa điểm đẹp.

## 8. Kiểm nhanh trước khi render
- [ ] Mỗi cảnh có shot thiết lập? [ ] Giữ trục 180°? [ ] Người nghe có phản ứng?
- [ ] Có cận – trung – toàn luân phiên? [ ] Đòn đánh có đủ 4 nhịp + hit-stop?
- [ ] Không shot nào > 8 s khi có thoại? [ ] Bố cục 1/3, có tiền cảnh/ chiều sâu?

## Nguồn
- Ngữ pháp điện ảnh phổ thông (cỡ cảnh, trục 180°, coverage, cắt trên hành động, J/L cut) — kiến thức chung, viết lại.
- Đọc tham khảo (không chép nguyên văn): `digitalsamba/agent-video-toolkit` (MIT) — skill `video-story`, `video-design`; `Vincentwei1021/video-shotcraft` (Apache-2.0) — ý tưởng "thẻ công thức shot".
