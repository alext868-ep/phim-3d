# RENDER LẠI VÌ CẦM NẮM + ĐỒ ĐEO (phim-my-thuat, 02/01/2027 — thang v2 mốc 4)

Sinh bằng `python thu-3d/ra_do_deo.py 1-36 47` (các tập đã có bản nét). Engine đã sửa tự động cho A, B; C, D cần phim-3d sửa shot.

- **A** đồ đeo chuyển sang hệ đeo mới (deo.js: đúng điểm giải phẫu, sát mặt áo, lắc theo người, ngồi theo đùi) → **render lại**
- **B** cầm đồ nặng (tay chùng, thân nghiêng, tay kia đỡ) → **render lại**
- **C** đồ cầm tay chưa có điểm cầm chuẩn (GRIP) → phim-my-thuat thêm GRIP rồi render lại
- **D** đồ tự hiện trong tay giữa shot ("tu") → phim-3d đổi sang `"rut"` (tay với lấy từ chỗ đeo/ nơi để) nếu hợp cảnh

| Tập | A đồ đeo | B đồ nặng | C thiếu GRIP | D hiện đột ngột | shot cần render lại (A+B) |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 1 | — |
| 2 | 7 | 0 | 0 | 1 | s13 s14 s19 s21 s23 s24 s26 |
| 3 | 0 | 0 | 0 | 0 | — |
| 4 | 8 | 2 | 2 | 0 | s04 s05 s06 s20 s21 s23 s26 s43 s44 s47 |
| 5 | 0 | 0 | 0 | 1 | — |
| 6 | 0 | 0 | 0 | 1 | — |
| 7 | 0 | 4 | 0 | 0 | s13 s14 s20 s29 |
| 8 | 0 | 1 | 4 | 0 | s23 |
| 9 | 0 | 18 | 0 | 0 | s29 s31 s32 s33 s34 s36 s37 s38 s39 s40 s41 s42 s43 s44 s45 s47 s48 s55 |
| 10 | 0 | 8 | 1 | 0 | s03 s18 s19 s21 s51 |
| 11 | 0 | 3 | 0 | 0 | s33 s41 s42 |
| 12 | 23 | 2 | 5 | 0 | s49 s52 s53 s54 s55 s56 |
| 13 | 14 | 5 | 0 | 1 | s01 s03 s04 s08b s18 s51 |
| 14 | 0 | 0 | 0 | 0 | — |
| 15 | 0 | 0 | 1 | 0 | — |
| 16 | 0 | 4 | 0 | 1 | s29 s34 s35 s36 |
| 17 | 0 | 1 | 0 | 0 | s41b |
| 18 | 0 | 0 | 0 | 0 | — |
| 19 | 0 | 3 | 0 | 1 | s14 s15 s16 |
| 20 | 1 | 2 | 2 | 0 | s24 s26 s51 |
| 21 | 0 | 4 | 0 | 0 | s46 s47 s48 s51 |
| 22 | 0 | 1 | 0 | 1 | s05 |
| 23 | 0 | 0 | 0 | 2 | — |
| 24 | 0 | 0 | 0 | 0 | — |
| 25 | 0 | 0 | 0 | 0 | — |
| 26 | 0 | 0 | 0 | 0 | — |
| 27 | 6 | 0 | 0 | 0 | s47 s48 s50 s51 s52 s53 |
| 28 | 7 | 1 | 0 | 0 | s14 s15 s16 s17 s19 s32 s48 |
| 29 | 5 | 0 | 0 | 0 | s16 s17 s18 s47 s55 |
| 30 | 17 | 0 | 0 | 0 | s23 s24 s25 s26 s27 s28 s29 s36 s37 s39 s40 s42 s46 s47 s48 s49 s50 |
| 31 | 33 | 3 | 0 | 0 | s01 s03 s06 s07 s08 s10 s12 s13 s14 s15 s16 s17 s19 s20 s25 s26 s27 s28 s29 s30 s31 s32a s33 s34 s35 s36 s37 s38 s39 s40 s41 s42 s43 s44 |
| 32 | 32 | 1 | 0 | 1 | s01 s03 s04 s05 s06 s07 s08a s08b s08c s09 s11 s12 s14 s15 s16 s17 s18 s19 s57 s58 s59 s60 s61 s62 s63 s64 s65 s66 s67 s68 s70 s71 |
| 33 | 42 | 0 | 0 | 0 | s01 s03 s04 s05 s05b s06 s07 s17 s22 s24 s25 s26 s27 s28 s29 s30 s31 s32 s33 s34 s35 s36 s37 s38 s39 s40 s43 s46 s47 s48 s49 s50 s51 s52 s53 s54 s55 s56 s57 s58 s59 s60 |
| 34 | 55 | 0 | 0 | 0 | s01 s03 s04 s05 s06b s07 s08 s09 s10 s11 s13 s14 s15 s16 s17 s18 s19 s20 s21 s22 s23 s24 s25 s26 s27 s28 s29 s30 s31 s32 s33 s34 s35 s38 s39 s40 s41 s42 s43 s44 s45 s46 s47 s48 s49 s50 s51 s52 s53 s54 s55 s57 s59 s62 s64 |
| 35 | 41 | 0 | 0 | 0 | s03 s04 s06 s07 s10 s11 s12 s13 s14 s16 s17 s18 s20 s22 s23 s25 s26 s27 s28 s29 s33 s34 s35 s36 s38 s39 s40 s44 s45 s46 s47 s48 s49 s51 s53 s54 s55 s56 s57 s58 |
| 36 | 39 | 0 | 0 | 0 | s01 s03 s04 s05 s06 s07 s08 s10 s11 s16 s17 s19 s20 s22 s23 s24 s27 s29 s30 s31 s32 s33 s34 s35 s36 s37 s38 s39 s40 s41 s42 s43 s44 s45 s46 s47 s48 s49 s50 |
| 47 | 38 | 0 | 0 | 0 | s01 s26 s27 s28 s29 s30 s31 s32 s33 s34 s35 s36 s37 s38 s39 s40 s41 s42 s43 s44 s47 s48 s49 s50 s51 s52 s53 s54 s55 s56 s57 s58 s59 s60 s61 s62 s63 s64 |

**Tổng shot render lại vì A+B: 391.**

## C — đồ cầm chưa có GRIP (số lần)
hat-chau-10 (5), ghe-bang (2), hat-chau-6 (2), hat-chau-7 (2), cu-phu (2), hat-chau-9 (1), tuong-go (1)

## D — chi tiết

- Tập 1: s07a:vl:hai-sach@1.9
- Tập 2: s47:tam:hop-ngoc@0.6
- Tập 5: s40:vl:hat-chau@1.6
- Tập 6: s54:th:khoai@3.0
- Tập 13: s36:luu:dao-gam@0.3
- Tập 16: s36:vl:dan-xanh@1.6
- Tập 19: s54:vl:lenh-bai@0.6
- Tập 22: s58:vl:bom-den@3.4
- Tập 23: s03:ls:ngoc-phu@1.6, s11:vl:hat-chau-so@2.6
- Tập 32: s04:vl:ho-lo@1.0
