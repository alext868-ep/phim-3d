# Rà soát Tập 2: ai là ai + khối hành động (kiếm quang giáng, tay áo cuốn người, bay xuyên mây, đáp đất, thử linh căn).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong
VL, CT, BC, VT, VH, TSH, TAM = 'vuong-lam-15t', 'chu-tu', 'bac-ca', 'vuong-trac', 'vuong-hao', 'truong-su-huynh', 'tam-su-huynh'
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
DT = dict(boicanh='dai-trach', gio='sang')
B14 = dict(boicanh='bai-khao-hach', gio='sang')

def sua_tap(S):
    ten(S, 's04', 'Bãi khảo hạch dưới chân núi Hằng Nhạc', tu=0.4)
    ten(S, 's07', 'Mười ngày sau buổi tiệc — Chú Tư đưa Thiết Trụ lên huyện', tu=0.3)
    ten(S, 's11', 'Đại trạch họ Vương ở huyện thành', tu=0.3)
    ten(S, 's13', 'Bác Cả · Vương Trác · Vương Hạo (con Chú Ba)', tu=0.6)
    ten(S, 's19', 'Trương sư huynh — đệ tử Hằng Nhạc Phái', tu=1.2)
    ten(S, 's34', 'Tam sư huynh — người chủ trì khảo hạch', tu=1.1)
    # ---- KHỐI 1: kiếm quang giáng xuống sân đại trạch ----
    sua(S, 's18', cham=[[0.9, 1.4, 0.3]], va=[[1.35, 0.9]], hu=[dict(loai='bui-no', vi=[0.6, 0, 0.2], tu=1.2, co=1.8)])
    BA = dict(vl=dict(ma=VL, hd=[dung([-2.4, 1.4], 80, 'cam'), dict(hd='tu-the', t0=0.3, vi=[-2.4, 1.4], huong=80, p=dict(handL=[0.05, 1.3, 0.2], handR=[-0.05, 1.32, 0.2], fingL='palm', fingR='palm', spine=[0.2, 0, 0], drop=0.1))], bieucam_co=dict(surprised=0.6, blink=0.7), gio_toc=[-2.5, 0.5, -1.5]),
              vh=dict(ma=VH, hd=[dung([5.4, 0.6], -90), dict(hd='tu-the', t0=0.2, vi=[5.4, 0.6], huong=-90, p=dict(handL=[0.05, 1.3, 0.2], handR=[-0.05, 1.32, 0.2], fingL='palm', fingR='palm', spine=[0.25, 0, 0], drop=0.12))], gio_toc=[2.5, 0.5, -1.5]),
              bc=dict(ma=BC, hd=[dict(hd='bi-day', vi=[1.6, 1.0], den=[2.4, 1.9], huong=-130, bay=0.6, cao=0.15)]))
    chen(S, 's18', 's18b', dai=2.6, **DT, nv=BA, hu=[dict(loai='bui-no', vi=[0.6, 0, 0.2], tu=0.0, co=2.0), dict(loai='la-bay', n=60, tam=[0.6, 0.8, 0.2], r=5, toc=6), dict(loai='kiem-quang', a=[30, 45, -40], b=[0.6, 0.0, 0.2], tu=-0.5, den=-0.01)],
         may=[dict(t=0, vi=[0.6, 0.4, 5.8], nhin=[0.6, 0.8, 0.2], fov=52), dict(t=1.2, vi=[-3.6, 1.3, 3.6], nhin=[-2.2, 1.2, 1.2], fov=40)], cham=[[0, 1.2, 0.4]], hk=dict(rung=[[0, 0.3]]),
         am=dict(sfx=[['gio-manh', 0, 0.6, 2.6]]))
    # ---- KHỐI 2: phất tay áo cuốn ba đứa hoá trường hồng ----
    sua(S, 's25', cham=[[1.6, 2.6, 0.4]], hu=[dict(loai='vet-chem', tam=[0.6, 1.3, 0.6], r=0.9, tu=1.7, den=2.1, truc=[0, 0, 1], goc=[-0.5, 2.6], co=0.15)])
    chen(S, 's26', 's26b', dai=2.2, **DT, nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[-0.9, 2.2], huong=180, p=dict(spine=[-0.2, 0, 0], handL=[0.3, 1.1, 0.2], handR=[-0.3, 1.1, 0.2], fingL='palm', fingR='palm'))], bieucam_co=dict(surprised=0.9, blink=0.5), gio_toc=[0, 3, 0])),
         hu=[dict(loai='cuon-gio', tam=[-0.9, 0, 2.2], tu=0, den=2.2, r=0.7, cao=2.0)], may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=32, lac=1.5)],
         cham=[[0, 2.2, 0.35]], hk=dict(va=[[1.9, 0.7]]), am=dict(sfx=[['gio-manh', 0, 0.7, 2.2], ['vut', 1.6, 0.6, 0.8]]))
    # ---- KHỐI 3: bay xuyên mây + đáp đất ----
    chen(S, 's28', 's28b', dai=2.0, boicanh='tren-may', gio='sang', hu=[dict(loai='truong-hong', a=[-30, 2, -6], b=[30, 4, 6], tu=0.2, den=1.2, co=0.8)],
         may=[dict(t=0, vi=[0, 2.5, 2], nhin=[-10, 2.5, -2], fov=40, den=dict(nhin=[12, 3, 3]))], hk=dict(toc=[0.2, 1.4, 0.5, 0.5], rung=[[0.7, 0.2]]), am=dict(sfx=[['vut', 0.2, 0.8, 1.2]]))
    sua(S, 's31', va=[[0.3, 0.7]], hu=[dict(loai='bui-no', vi=[0, 0, 0.5], tu=0.25, co=1.4)])
    # ---- KHỐI 4: thử linh căn — Vương Trác loé vàng; Vương Lâm "Không hợp lệ" ----
    sua(S, 's40', cham=[[0.3, 1.2, 0.35]], hu=[dict(loai='hao-quang', nv='ts', tu=0.4, den=3.6, mau='vang', manh=0.8)], va=[[0.45, 0.4]])
    sua(S, 's51', cham=[[0.4, 1.0, 0.3]], va=[[0.55, 0.5]])
    xong(S)
