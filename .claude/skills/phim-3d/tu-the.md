# Tư thế và diễn xuất nhân vật 3D toon

Tài liệu phụ của skill `phim-3d`. Áp dụng khi viết `hd`/ `tu-the` trong shot JSON và khi thêm hành động mới vào `thu-3d/engine/hanhdong.js`.

## 1. Tư thế đứng đẹp (tránh "đứng như hình nộm")
- **Dồn trọng tâm một chân (contrapposto)**: hông nghiêng về chân chịu lực, vai nghiêng ngược lại, đầu hơi nghiêng. Không bao giờ hai chân, hai vai song song hoàn toàn.
- **Bất đối xứng**: hai tay làm hai việc khác nhau (một tay buông, một tay chắp sau/ cầm vật). Tay khuỷu hơi gập, ngón tay không duỗi thẳng cứng.
- **Đường hành động (line of action)**: cả cột sống + đầu + chân trụ tạo thành một đường cong C hoặc S rõ. Tư thế mạnh = đường cong rõ.
- **Bóng dáng (silhouette)** phải đọc được khi tô đen: tay tách khỏi thân, không giấu tay sau người khi nhìn từ máy.
- Tính cách qua tư thế: Vương Lâm (trầm, ẩn nhẫn) — vai thả lỏng, đầu hơi cúi, ít cử chỉ; kẻ kiêu ngạo — ngực ưỡn, cằm nâng, tay khoanh/ chắp sau; trưởng lão — lưng hơi còng nhưng vững, tay chắp sau.

## 2. Diễn xuất: 12 nguyên lý hoạt hình áp vào 3D
| Nguyên lý | Cách làm trong engine |
|---|---|
| Chuẩn bị (anticipation) | trước đòn/ bước nhảy: lùi/ hạ người 0.15–0.3 s ngược hướng |
| Theo đà + chồng lớp (follow-through, overlap) | tóc/ áo/ tay áo trễ nhịp (spring bone), đầu dừng sau thân 2–4 khung |
| Nén – giãn (squash & stretch) | tiết chế với người thật; dùng cho hiệu ứng, kiếm quang, phi kiếm |
| Nhanh – chậm (slow in/out) | mọi nội suy dùng easing (smoothstep), không tuyến tính |
| Quỹ đạo cong (arcs) | tay vung, đầu quay đi theo cung, không đường thẳng |
| Hành động phụ | nói thì tay cử chỉ nhẹ, nghe thì gật/ chớp mắt/ đổi trọng tâm |
| Nhấn (exaggeration) | khoảnh khắc đinh: mở tư thế thêm 20–30% so với thật |
| Giữ khung (hold) | sau động tác lớn giữ 6–12 khung "moving hold" (vẫn thở nhẹ) |

## 3. Nhịp anime: "đánh trên hai" (animate on 2s)
Phim anime 2D chạy 24 khung nhưng nhân vật thường đổi tư thế mỗi **2 khung** (cảnh nhanh: mỗi khung; cảnh chậm: mỗi 3 khung). 3D toon kiểu game anime (Guilty Gear Xrd, Spider-Verse) bắt chước bằng cách **làm tròn thời gian tư thế xuống bước 2 khung** trong khi máy quay, hạt, hiệu ứng vẫn chạy mỗi khung → cảm giác vẽ tay, bớt "trơn như game". Đề xuất cờ `nhip: 2` cho từng nhân vật/ shot — mẫu code ở `thu-3d/de-xuat/README.md`. Cảnh đánh nhau: chuẩn bị on 2s, ra đòn on 1s, giữ khung va chạm.

## 4. Nhìn và phản ứng
- Mắt dẫn trước đầu 2–4 khung, đầu dẫn trước thân. Khi đổi hướng nhìn: **chớp mắt** ngay lúc quay đầu (rất tự nhiên).
- Người nghe: mỗi 2–4 s có một vi phản ứng (gật, nheo mắt, hít thở sâu, liếc đi).
- Biểu cảm VRM trộn nhẹ: `happy 0.3 + relaxed 0.2` đẹp hơn `happy 1.0`. Mức 1.0 chỉ cho khoảnh khắc đinh.

## 5. Tay kết ấn/ pháp quyết (tiên hiệp)
- Kiếm chỉ: ngón trỏ + giữa duỗi, hai ngón còn lại gập, ngón cái ép — giơ trước ngực/ ngang mắt điều khiển phi kiếm.
- Chắp ấn hai tay trước ngực (ngón đan nhau) khi niệm chú; tay trái ngửa đỡ, tay phải úp trên khi tụ linh lực.
- Đẩy chưởng: lòng bàn tay mở, cổ tay gập ngược ra trước, khuỷu hơi cong — không đấm nắm tay.
- Đạp không/ ngự kiếm: hai chân trước sau, gối chùng, thân nghiêng về hướng bay, tay áo + tóc bay ngược.

## 6. Nguồn động tác có sẵn (miễn phí, cho thương mại)
- **CMU Graphics Lab Motion Capture Database** (mocap.cs.cmu.edu): ~2600 đoạn (đi, chạy, ngồi, võ thuật, nhảy). Điều khoản gốc: được dùng trong sản phẩm thương mại, **cấm bán lại dữ liệu**; ghi nhận "The data used in this project was obtained from mocap.cs.cmu.edu". Cẩn thận: vài bản đóng gói lại (vd 4TU) gắn CC BY-NC — chỉ lấy bản BVH gốc/ bản chuyển đổi ghi đúng điều khoản CMU.
- Chuyển BVH → `.vrma`: `vrm-c/bvh2vrma` (MIT, công cụ chính thức của VRM Consortium). Nạp `.vrma` bằng `@pixiv/three-vrm-animation` (MIT, **đã có trong `thu-3d/package.json`**). Quy trình cho Mac: `VIEC-MAC.md` mục "Công cụ mới".
- ĐÃ LOẠI: Bandai Namco Research Motion Dataset (CC BY-NC-ND — cấm thương mại), XR Animator/ SystemAnimator (CC BY-NC-SA), gói VRMA miễn phí trên BOOTH (điều khoản "dùng sở thích"/ không rõ thương mại), Mixamo (cần tài khoản).

## Nguồn
- 12 nguyên lý hoạt hình (Thomas & Johnston, "The Illusion of Life") — kiến thức chung, viết lại.
- Kỹ thuật "animate on 2s" trong 3D toon: bài nói GDC 2015 của Arc System Works về Guilty Gear Xrd — kiến thức chung, viết lại.
- CMU mocap: https://mocap.cs.cmu.edu ; bvh2vrma: https://github.com/vrm-c/bvh2vrma (MIT).
