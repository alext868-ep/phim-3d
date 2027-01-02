# Danh mục mẫu nhân vật (VRoid)

Ảnh xem: `<mẫu>-xem.jpg`. Mọi mẫu cùng một khung mặt/tô màu/khung xương/biểu cảm với `vuong-lam-15t`.
Giấy phép đã đặt sẵn trong tệp: ai cũng dùng, cho thương mại (doanh nghiệp), cho sửa và phân phối lại.

## 1. Mẫu gốc
| Tệp | Dùng cho |
|---|---|
| `mau-nam-thieu-nien.vroid` | nam 15–20, dáng gầy |
| `mau-nam-trung-nien.vroid` | nam 35–50, vai rộng, có nếp nhăn |
| `mau-nam-gia.vroid` | nam 60–90, tóc râu bạc |
| `mau-nu-thieu-nu.vroid` | nữ 14–20, hai búi + tóc xoã |
| `mau-nu-trung-nien.vroid` | nữ 30–50, rẽ ngôi, búi thấp |

## 2. Hai cách làm nhân vật mới
- **Bằng tay:** mở mẫu trong VRoid, lưu thành `<mã>.vroid`, đổi màu + thanh trượt, xuất VRM.
- **Bằng script (nhanh, cách Mac đang dùng):** thêm một dòng `nv('<mã>', …)` vào `cong-cu/ds2.py`, chạy `python ds2.py <mã>` (cần `numpy`, `pillow`; nên chạy trong venv). Ra `cong-cu/<mã>.vroid`, mở bằng VRoid rồi xuất VRM.
- Biến thể chỉ đổi áo: thêm vào bảng `BT` (hàm `bien_the`), giữ nguyên mặt + tóc.

## 3. Thư viện bộ phận (hàm trong `cong-cu/nv.py`)
| Nhóm | Bộ phận | Hàm | Đang dùng ở |
|---|---|---|---|
| Tóc | đuôi ngựa thấp | có sẵn trong mẫu thiếu niên | vuong-lam-15t |
| | đuôi ngựa cao | `duoi_ngua` | truong-su-huynh, nu-de-tu |
| | búi củ tỏi / búi cao | `bui_cao` + `day_buoc` | vuong-hao, de-tu-hnp |
| | búi cao + quan | `bui_cao` + `quan_mu` | bac-ca, ma-truong-lao |
| | nửa buộc + mũ bạc | `mau='kho1'` + `mai_dai` + `quan_mu` | vuong-trac |
| | búi lỏng | `bui_cao(c=…, r lớn, h nhỏ)` | trung-nien-mat-vang |
| | tóc vuốt ngược (kèm lọn bạc) | `toc_vuot(mat2=…)` | cha, bac-ca |
| | rẽ ngôi, búi thấp (nữ) | `toc_re` | me, dan-lang-2 |
| | tóc bạc dài | `mau='kho1'` + bảng màu `TRANG` | ly-truong-lao |
| Râu | lún phún | `skin=dict(stub=…)` | cha |
| | ngắn / dê / ba chòm / ria / ria lưa thưa / quai nón | `rau(kieu='ngan','de','bachom','ria','rialua','quainon')` | chu-tu, bac-ca, tam-su-huynh, chu-sau, hoang-thu-lang, tam-thuc |
| | bạc dài / bạc mượt | `rau(kieu='dai','muot')` | tam-to, cam-bao-lao |
| Áo | vải thô thường dân | `ao(mau, co, va=[…])` + dáng `HEP` | dan-lang-1 |
| | hanfu lụa, đổi màu/hoa văn (`cuon`, `may`, `hoa`) | `ao(co_hv, gau_hv, nen_hv)` + dáng `RONG` | vuong-trac, nu-quyen |
| | đệ tử Hằng Nhạc trắng viền lam | bảng `HN` | truong-su-huynh, de-tu-hnp |
| | ký danh xám | bảng `XAM` | truong-ho |
| | đệ tử vàng | bảng `VANG` | hoang-thu-lang |
| | bào trưởng lão | `RONG` + viền hoa văn | ma-truong-lao |
| | tạp dề | `ao(tap_de=…)` | cha, me |
| | áo rách, vết máu | `ao(rach=…, vet_mau=True)` | vuong-lam-15t-rach |
| | đai vải / đai da / đai ngọc | `dai=(màu, 'thuong'/'da'/'ngoc', màu khoá)` | tất cả |
| Phụ kiện | trâm gỗ | `tram_ngang` | cha, tam-to |
| | quan ngọc / bạc / vàng | `quan_mu` | bac-ca, vuong-trac, ma-truong-lao |
| | khăn buộc đầu, mũ vải | `khan_dau`, `mu_vai` | chu-tu, chu-sau |
| | ngọc bội, thẻ bài gỗ | `ao(ngoc=…)`, `ao(the_bai=True)` | vuong-trac, truong-ho |

Màu da: bảng `DA` (trang, lanh, ngam, sam, vang, do, hong, nhot, gia). Tuổi: `skin=dict(nhan=0…3)`, `ma_hop` (má hóp).

## 4. Không nằm trong .vrm
Đồ cầm tay hay cần tháo ra (gậy đầu rồng, kiếm, chén trà, hạt châu) làm bằng đạo cụ three.js gắn vào xương, để còn rút/đặt xuống được.

## 5. Biểu cảm riêng + xương thêm (`thu-3d/nang_vrm.py`, chạy SAU `gon_vrm.py`)
Mọi .vrm của Mac đã có. Dùng trong shot như biểu cảm thường: `bieucam: [[0, {"cuoi-khay": 1}]]` hoặc `bieucam_co`. Đổi sang mặt khác thì ghi mặt cũ = 0.
| Tên | Dùng khi | Tên | Dùng khi |
|---|---|---|---|
| `nhiu-may` | nghi ngờ, suy tính | `tho-doc` | mệt lả, miệng hé |
| `nghien-rang` | căm giận, gồng sức | `ha-mieng-rong` | gầm, hét |
| `cuoi-khay` | khinh bỉ, mưu mô (nhếch 1 bên) | `mim-cuoi-nhe` | hài lòng kín đáo |
| `lanh-lung` | lạnh nhạt, sát khí | `nhin-xeo` | liếc sang trái nhân vật |
| `dau-don` | đau, chịu đòn | `nhin-xeo-phai` | liếc sang phải nhân vật |
| `tro-mat` | kinh hãi | | |

- Xương xoay: `J_Aim/J_Roll_*_UpperArm`, `J_Roll_*_LowerArm`, `J_Roll_*_Wrist` (tự chạy, vặn cổ tay không thắt).
- Xương lắc tay áo: `J_Sec_*_Sleeve*` (chỉ mẫu tay áo rộng; tay áo bó không có gì để lắc nên bỏ qua).
## 6. Pha mặt mới không cần VRoid (`thu-3d/pha_mat.py`)
`pha(tệp, {'mã mẫu': tỉ lệ}, ham=…, ma=…, ti_le=…, toc=…)`: trộn hình mặt nhiều mẫu, chỉnh hàm/má, phóng người, làm đậm tóc bạc.
