# Rà soát Tập 5: mốc thời gian (mở màn là cảnh sau, rồi quay về 10 ngày trước) + khối hành động bạch hổ & rơi vực.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong
VL, VLR = 'vuong-lam-15t', 'vuong-lam-15t-rach'
DN = dict(boicanh='dinh-nui', gio='sang', bc=dict(r=4.5))

def sua_tap(S):
    ten(S, 's01', 'Đỉnh núi sau Hằng Nhạc Phái', tu=0.4)
    ten(S, 's09', 'Mười ngày trước — trên xe ngựa về làng', tu=0.3)
    ten(S, 's23', 'Hiện tại — trở lại đỉnh núi', tu=0.3)
    # ---- KHỐI 1: bạch hổ — rình, gầm, vồ, vuốt bổ đá, Vương Lâm lùi hụt chân ----
    chen(S, 's04', 's04b', dai=1.6, **DN, hu=[dict(loai='bach-ho', vi=[-0.3, 0, -1.0], huong=40, gam=0.25)],
         may=[dict(t=0, vi=[2.42, 0.95, 0.32], nhin=[0.35, 0.85, -0.2], fov=42, den=dict(vi=[1.8, 1.0, 0.15]))],
         cham=[[0.25, 1.1, 0.45]], hk=dict(va=[[0.45, 0.5]], rung=[[0.4, 0.5]]), am=dict(sfx=[['gam', 0.3, 0.9]]))
    sua(S, 's05', cham=[[0.85, 1.3, 0.35]], toc=[0.85, 1.3, 0.6, 0.5], sfx=[['gam', 0.0, 0.6], ['vut', 0.85, 0.6, 0.5]])
    chen(S, 's05', 's05b', dai=1.6, **DN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='bi-day', vi=[0.4, 0.1], den=[1.6, 0.6], huong=-140, bay=0.4, cao=0.1)], bieucam_co=dict(surprised=1, blink=0.4))),
         hu=[dict(loai='bach-ho', vi=[-0.3, 0, -1.0], huong=40), dict(loai='vet-chem', tam=[0.3, 0.5, -0.3], r=0.55, tu=0.0, den=0.25, truc=[0.77, 0, -0.64], goc=[-1.2, 1.2], co=0.06, mau='trang'),
             dict(loai='tia-lua', vi=[0.35, 0.05, -0.25], tu=0.15, mau='vang', n=60, co=0.8), dict(loai='bui-no', vi=[0.35, 0, -0.25], tu=0.15, co=1.0)],
         may=[dict(t=0, vi=[-1.7, 0.7, 1.7], nhin=[0.6, 0.5, -0.2], fov=48)], hk=dict(va=[[0.15, 1.0]]), am=dict(sfx=[['no', 0.15, 0.5], ['tach', 0.2, 0.7]]))
    sua(S, 's06', cham=[[1.45, 2.2, 0.4]], tan_anh=[[1.45, 2.2]])
    # ---- KHỐI 2: rơi vực — cành gãy, lực hút kéo vào hang ----
    sua(S, 's24', cham=[[0, 1.0, 0.5]])
    sua(S, 's25', va=[[0.35, 0.35], [0.8, 0.45], [1.3, 0.55]], toc=[0, 2.2, 0.6, 0.6])
    sua(S, 's26', cham=[[0.5, 1.2, 0.35]], va=[[0.9, 0.7]], hu=[dict(loai='bui-no', vi=[0, 0.3, -0.2], tu=0.9, co=0.9)])
    xong(S)
