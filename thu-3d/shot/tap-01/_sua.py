# Rà soát Tập 1 (người xem mới hiểu + hành động đặc sắc). Gọi sau _them.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong

def sua_tap(S):
    # --- ai là ai: chú thích tên lần đầu xuất hiện ---
    ten(S, 's02b', 'Vương Lâm (Thiết Trụ) — 15 tuổi', tu=1.0)
    ten(S, 's04b', 'Vương Thiên Thuỷ — cha Thiết Trụ, thợ mộc')
    ten(S, 's04d', 'Mẹ Thiết Trụ')
    ten(S, 's06', 'Chú Tư — em ruột của cha', tu=2.0)
    ten(S, 's13e', 'Thầy đồ dạy chữ trong làng', tu=2.0)
    ten(S, 's14b', 'Tam tổ phụ — bậc trưởng lão cao nhất họ Vương')
    ten(S, 's15a', 'Bác Cả Vương Thiên Sơn — anh cả, người cầm hết gia sản họ Vương')
    ten(S, 's16b', 'Vương Trác — con trai Bác Cả, 17 tuổi', tu=0.5)
    # --- móc câu: tiên nhân ngự kiếm thành khối ngắn nhiều góc ---
    TIEN = dict(ma='truong-su-huynh', toi=0.12)
    P = [[0, -10.2, 4.6, -10.6], [3.4, 1.6, 5.2, -14.8]]
    chen(S, 's01b', 's01b2', dai=1.8, boicanh='dem-trang', gio='trang-dem', nv=dict(tien=dict(**TIEN, hd=[dict(hd='dung-kiem', duong=P, lech=70)])),
         hu=[dict(loai='phi-kiem', duong=[[0, -10.2, 4.55, -10.6], [3.4, 1.6, 5.15, -14.8]], mau='lam', nam=True, co=1.6)],
         may=[dict(t=0, vi=dict(nv='tien', bo='chanP', goc=-40, xa=1.6, cao=0.1), nhin=dict(nv='tien', bo='chanP'), fov=36)],
         cham=[[0, 1.8, 0.35]], hk=dict(toc=[0, 1.8, 0.5, 0.5], tan_anh=[[0, 1.8]]), am=dict(sfx=[['vut', 0.0, 0.5, 1.6]]))
    chen(S, 's01b', 's01b3', dai=1.6, boicanh='dem-trang', gio='trang-dem', hu=[dict(loai='vet-sang', a=[-14, 5.5, -12], b=[10, 6.2, -16], tu=0.0, den=0.9, co=2.0), dict(loai='bui-no', vi=[-1, 5.6, -14], tu=0.45, co=3.0, mau=[0.75, 0.8, 0.95])],
         may=[dict(t=0, vi=[0, 0.3, 0], nhin=[-1, 5.8, -14], fov=44)], hk=dict(va=[[0.45, 0.6]]), am=dict(sfx=[['no', 0.45, 0.4]]))
    xong(S)
