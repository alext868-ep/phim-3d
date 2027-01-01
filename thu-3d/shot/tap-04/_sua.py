# Rà soát Tập 4 (Mac đang render bản cũ → chỉ sửa ít shot, không thêm shot): ai là ai + nhấn va chạm.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong
SUA = ['s01', 's11', 's16', 's17', 's43', 's44', 's46']  # Mac render lại: node dung_tap.mjs tap-04 --chi <các shot này>

def sua_tap(S):
    ten(S, 's01', 'Chú Sáu — họ hàng nhà Vương', tu=0.4)
    ten(S, 's11', 'Ngũ thúc · Chú Ba (cha Vương Hạo) · Bác Cả', tu=0.4)
    ten(S, 's46', 'Tam tổ phụ — bậc trưởng lão cao nhất họ Vương', tu=0.3)
    sua(S, 's16', va=[[1.2, 0.8]], toc=[0.1, 1.2, 0.5, 0.5])
    sua(S, 's17', hu=[dict(loai='bui-no', vi=[0.3, 0, 1.6], tu=0.0, co=1.4), dict(loai='la-bay', n=40, tam=[0.3, 0.6, 1.6], r=4, toc=5)])
    sua(S, 's43', va=[[0.3, 0.5]], rung=[[0.3, 0.3]])
    sua(S, 's44', cham=[[0.4, 0.9, 0.35]], va=[[0.6, 0.7]])
    xong(S)
