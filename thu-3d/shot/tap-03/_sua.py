# Rà soát Tập 3: ai là ai + khối hành động (trượt chân – ô quang chộp người; kiếm linh hất văng).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong
VL, VLR = 'vuong-lam-15t', 'vuong-lam-15t-rach'
y = lambda x: round(round(x / 0.5) * 0.2 + 0.21, 3)
BD = dict(boicanh='bac-da', gio='trua')
KL = dict(boicanh='kiem-linh-cac', gio='may-xam')
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)

def sua_tap(S):
    ten(S, 's01b', 'Khảo hạch thứ hai: leo bậc đá lên đỉnh trong ba ngày', tu=0.3, den=4.5)
    ten(S, 's13', 'Người trung niên mặt vàng — cao nhân Hằng Nhạc', tu=1.0)
    ten(S, 's26', 'Nữ đệ tử Hằng Nhạc báo cáo Tam sư huynh', tu=0.3)
    ten(S, 's28', 'Khảo hạch cuối: Kiếm Linh Các', tu=3.8)
    ten(S, 's29', 'Người giữ Kiếm Linh Các', tu=0.2)
    # ---- KHỐI 1: trượt chân rơi vực — ô quang chộp giữa không ----
    sua(S, 's01', cham=[[2.0, 3.0, 0.35]])
    chen(S, 's01', 's01c', dai=1.4, **BD, nv=dict(gay=dict(ma='thi-sinh-2', hd=[dict(hd='tu-the', vi=[8.4, 0.75], cao=y(8.4), huong=90, p=dict(spine=[-0.4, 0, 0.3], handL=[0.5, 1.4, 0], handR=[-0.5, 1.4, 0], footR=[-0.1, 0.25, 0.25], fingL='palm', fingR='palm'))], bieucam_co=dict(surprised=1, aa=0.7))),
         hu=[dict(loai='bui-no', vi=[8.5, y(8.5), 0.95], tu=0.2, co=0.4)], may=[dict(t=0, vi=[9.2, y(8.4) + 0.3, 1.9], nhin=[8.5, y(8.4) + 0.2, 0.9], fov=34)], cham=[[0, 1.4, 0.3]], am=dict(sfx=[['vut-nhanh', 0.2, 0.4, 0.5]]))
    sua(S, 's03', va=[[0.75, 0.8]], cham=[[0.6, 1.0, 0.3]], hu=[dict(loai='tia-lua', vi=[8.6, -2.0, 4.6], tu=0.75, mau='tim', n=80, co=1.2)])
    chen(S, 's03', 's03b', dai=2.2, **BD, nv=dict(dt=dict(ma='de-tu-hnp', hd=[dict(hd='dung-kiem', duong=[[0, 8.6, -2.2, 4.6], [2.2, 4, -6, 9]], lech=80)], bieucam_co=dict(neutral=1)),
                                                gay=dict(ma='thi-sinh-2', theo_nv=dict(nv='dt', lech=[0.35, 0.55, 0.1]), hd=[dict(hd='bi-kep', vi=[0, 0], huong=0)], bieucam_co=dict(surprised=0.8, blink=0.5))),
         hu=[dict(loai='phi-kiem', duong=[[0, 8.6, -2.25, 4.6], [2.2, 4, -6.05, 9]], mau='tim', nam=True, co=1.5)], may=[dict(t=0, vi=dict(nv='dt', bo='hong', goc=-30, xa=3.2, cao=0.6), nhin=dict(nv='dt', bo='hong'), fov=40)],
         hk=dict(toc=[0, 0.8, 0.5, 0.5]), am=dict(sfx=[['vut', 0, 0.5, 1.5]]))
    # ---- KHỐI 2: thí sinh đầu bị đẩy lùi ở vạch 5 trượng ----
    sua(S, 's30', va=[[1.45, 0.6]], hu=[dict(loai='bui-no', vi=[-2.2, 0, 0.4], tu=2.0, co=0.8)])
    # ---- KHỐI 3: Vương Lâm qua vạch 3 trượng — kiếm linh nổi giận, hất văng hơn mười trượng ----
    chen(S, 's37', 's37c', dai=2.4, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='di', tu=[3.6, 0], den=[3.95, 0], t0=0.2, t1=1.2), dung([3.95, 0], 90, t0=1.2)])),
         hu=[dict(loai='tia-lua', vi=[6.6, 1.2, 0], tu=1.0, mau='lam', n=40, co=0.6)], may=[dict(t=0, vi=[3.9, 0.25, 0.9], nhin=[3.9, 0.15, 0], fov=30), dict(t=1.0, vi=[6.2, 1.3, 1.6], nhin=[6.6, 1.2, 0], fov=34)],
         cham=[[0, 1.0, 0.35]], am=dict(sfx=[['tim', 0, 0.6, 1.0], ['keng', 1.0, 0.4]]))
    sua(S, 's38', va=[[0.08, 1.0]], cham=[[0.1, 0.9, 0.3]], hu=[dict(loai='bui-no', vi=[-4.6, 0, -0.3], tu=0.95, co=1.2), dict(loai='la-bay', n=40, tam=[0, 1, 0], r=6, toc=8)])
    chen(S, 's38', 's38b', dai=1.6, **KL, nv=dict(vl=dict(ma=VL, hd=[dict(hd='bi-day', vi=[-0.5, 0], den=[-4.6, -0.3], huong=90, bay=1.0, cao=0.8, t0=-0.3)], gio_toc=[3, 0.5, 0])),
         may=[dict(t=0, vi=[-2.6, 0.6, 2.2], nhin=[-3.0, 0.6, 0], fov=40)], cham=[[0, 1.6, 0.4]], hk=dict(tan_anh=[[0, 1.6]], toc=[0, 1.0, 0.6, 0.5]), am=dict(sfx=[['vut', 0, 0.6, 1.2]]))
    xong(S)
