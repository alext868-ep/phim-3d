# Rà soát Tập 6: ai là ai (các trưởng lão, người quen mới) + khối hành động tụt vực, rơi, trường hồng đáp xuống.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import chen, cat, ten, sua, xong
VLR = 'vuong-lam-15t-rach'
DV = dict(boicanh='day-vuc', gio='chieu')

def sua_tap(S):
    ten(S, 's01', 'Vương Lâm tết dây leo, tự tụt xuống vực thoát thân', tu=0.2)
    ten(S, 's14', 'Đáy vực', tu=0.9)
    ten(S, 's22', 'Trương sư huynh dẫn cha Thiết Trụ đi tìm', tu=0.4)
    ten(S, 's34', 'Đại điện Hằng Nhạc — các trưởng lão bàn chuyện Vương Lâm', tu=0.2)
    ten(S, 's35', 'Mã trưởng lão', tu=0.2, den=2.6)
    ten(S, 's36', 'Trưởng lão mặt lạnh', tu=0.2, den=2.6)
    ten(S, 's37', 'Lão giả áo gấm', tu=0.2, den=2.6)
    ten(S, 's38', 'Lý trưởng lão — người chưởng môn giao việc thu đồ đệ', tu=0.2)
    ten(S, 's42', 'Chuyện cũ — Chú Tư ở lò rèn', tu=0.3)
    ten(S, 's45', 'Hoàng Thử Lang — đệ tử quản việc tạp dịch', tu=0.4)
    ten(S, 's53', 'Trương Hổ — ký danh đệ tử cùng phòng', tu=0.6)
    # ---- KHỐI 1: dây đứt — rơi — chộp được mỏm đá ----
    sua(S, 's01', cham=[[2.0, 3.0, 0.35]], va=[[2.2, 0.5]], sfx=[['tach', 2.2, 0.8]])
    sua(S, 's02', cham=[[0.6, 1.3, 0.35]], va=[[0.9, 0.6]], hu=[dict(loai='bui-no', vi=[1.2, -8.8, 1.7], tu=0.9, co=0.5)])
    # ---- KHỐI 2: hết dây — buông mình — cành gãy — đập xuống đáy vực ----
    sua(S, 's12', cham=[[1.5, 2.4, 0.4]], toc=[1.6, 2.4, 0.5, 0.5])
    sua(S, 's13', va=[[0.4, 0.35], [0.9, 0.45], [1.5, 0.55]], toc=[0, 2.2, 0.6, 0.6])
    sua(S, 's14', cham=[[0.4, 0.9, 0.3]], va=[[0.55, 0.9]], hu=[dict(loai='bui-no', vi=[0, 0, 0.2], tu=0.55, co=1.2), dict(loai='la-bay', n=25, tam=[0, 0.5, 0.2], r=2, toc=3)])
    # ---- KHỐI 3: trường hồng xé trời, đáp xuống đáy vực ----
    sua(S, 's21', toc=[1.6, 2.9, 0.5, 0.5])
    chen(S, 's21', 's21b', dai=1.8, **DV, nv=dict(tsh=dict(ma='truong-su-huynh', hd=[dict(hd='dung', vi=[1.1, 0.3], huong=-120, tay='sau')], an=[[0, True], [0.35, False]]),
                                                cha=dict(ma='cha', hd=[dict(hd='dung', vi=[0.6, 0.5], huong=-140, tay='buong', p=dict(spine=[0.4, 0, 0.1]))], an=[[0, True], [0.35, False]])),
         hu=[dict(loai='kiem-quang', a=[20, 30, -10], b=[1.1, 0, 0.3], tu=-0.4, den=0.1), dict(loai='bui-no', vi=[1.0, 0, 0.35], tu=0.1, co=1.8), dict(loai='la-bay', n=50, tam=[1.0, 0.6, 0.3], r=4, toc=7)],
         may=[dict(t=0, vi=[-1.2, 0.9, -0.6], nhin=[0.9, 1.0, 0.35], fov=48)], cham=[[0, 0.8, 0.35]], hk=dict(va=[[0.1, 0.9]]), am=dict(sfx=[['no', 0.1, 0.5], ['gio-manh', 0.1, 0.5, 1.5]]))
    # ---- KHỐI 4: Trương sư huynh vút lên hang xem xét, phất tay áo cuốn cả ba bay đi ----
    sua(S, 's25', toc=[0.3, 1.4, 0.5, 0.5], va=[[1.4, 0.4]])
    sua(S, 's27', cham=[[0.3, 0.9, 0.4]], va=[[0.55, 0.6]])
    xong(S)
