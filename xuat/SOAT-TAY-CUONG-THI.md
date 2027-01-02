# Tay "cương thi" trong shot đã viết (phim-canh-danh 03/01/2027)

Rà tĩnh bằng `python thu-3d/shot/soat_tay.py`: tư thế `tu-the` có đích tay gần ngang vai + duỗi gần hết tầm, giữ > 1 s. Engine đã tự sửa khi render (chongCuongThi: giữ > 0,6 s → kéo tay về gần thân, khuỷu gập, vai hạ) → các shot dưới đây chỉ cần **render lại** (không sửa shot). Khi render, dòng `KIEM … "cương thi"` trong `kiem/tap-NN.txt` = chỗ còn sót (clip/ tay_toi) → phim-3d sửa shot.

```
tap-01 3 tay · s04b s04c s04d
tap-02 2 tay · s08 s25
tap-03 1 tay · s29b
tap-04 3 tay · s09 s40 s41
tap-07 5 tay · s08 s15 s20
tap-09 3 tay · s40 s53 s68
tap-10 2 tay · s40 s40b
tap-11 3 tay · s09
tap-13 9 tay · s16 s40 s41 s42 s43 s44 s48 s57 s58
tap-14 1 tay · s43
tap-15 4 tay · s03 s10 s39 s40
tap-16 8 tay · s17 s20 s23 s25 s27
tap-17 5 tay · s23 s26 s41 s55
tap-18 2 tay · s33
tap-19 1 tay · s52
tap-20 3 tay · s05 s21 s26
tap-21 3 tay · s31 s45 s52
tap-22 4 tay · s14 s33 s39
tap-24 6 tay · s12 s31 s36 s40
tap-25 8 tay · s21 s49 s50 s53 s54 s55 s58
tap-26 2 tay · s10 s15
tap-27 2 tay · s19 s20
tap-28 1 tay · s31
tap-29 8 tay · s09 s29 s33 s49 s52 s53
tap-33 1 tay · s16
tap-34 3 tay · s43 s55
tap-35 18 tay · s04 s06 s07 s09 s10 s20 s27 s28 s29 s32 s39 s40 s45 s46 s51 s53 s56
tap-36 8 tay · s07 s11 s15 s17 s19 s20 s25 s34b
tap-37 3 tay · s06 s17
tap-38 6 tay · s23 s26 s49
tap-39 13 tay · s15 s34 s44 s45 s46 s47 s55 s64 s68
tap-40 2 tay · s04 s48
tap-41 4 tay · s19 s48 s52 s56
tap-42 6 tay · s44 s55 s56 s57 s59 s64
tap-44 3 tay · s13 s73
tap-45 3 tay · s11 s12
tap-46 6 tay · s06 s18 s19 s29 s38b
tap-47 8 tay · s08 s41
tap-48 9 tay · s18 s19 s25 s29a s40 s48 s51
tap-50 1 tay · s19
tap-51 13 tay · s04 s05 s11 s15 s18 s32 s68 s70 s73 s74 s75 s77
TỔNG 196 tay ở 159 shot, 41 tập
```
