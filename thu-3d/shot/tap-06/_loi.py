# Sửa lỗi Mac báo sau khi render (01/01/2027). Da cháy trắng (s05–s09 hang, s31–s33, s45–s47 trong nhà): engine giảm nắng trong nhà + tự hạ đèn khi mặt quá sáng.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s05', 's06', 's07', 's08', 's09', 's12', 's25', 's31', 's32', 's33', 's45', 's46', 's47', 's48', 's52']
def sua_loi(S):
    lay(S, 's12')['may'] = [dict(t=0, vi=[2.8, -27.5, 4], nhin=dict(nv='vl', bo='nguc'), fov=40)]  # máy bám theo lúc buông dây rơi
    s = lay(S, 's25')  # Trương sư huynh vút lên hang: thêm cảnh người đứng trên kiếm trước miệng hang (trước chỉ có vệt sáng → giữa shot trống)
    s['nv'] = dict(tsh=dict(ma='truong-su-huynh', hd=[dict(hd='dung-kiem', duong=[[0, 0.5, -0.9, 1.4], [3.6, 0.5, -0.9, 1.4]], lech=60)], an=[[0, True], [1.35, False], [2.25, True]], nhin=[[0, [0, 0, -0.3]]]))
    c0 = {k: v for k, v in s['may'][0].items() if k != 't'}
    s['may'] = s['may'] + [dict(t=1.35, vi=[2.2, -0.5, 4.2], nhin=[0.4, -0.3, 0.9], fov=40), dict(t=2.25, **c0)]
    lay(S, 's48')['may'][0]['vi'] = [-3.5, 1.5, 3.5]  # máy cũ nằm trong nhà phía nam (z 4–8) → chỉ thấy tường
    lay(S, 's52')['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=60, xa=0.7, cao=0.45), nhin=dict(nv='vl', bo='dau'), fov=28)]  # nằm: máy nhìn mặt; tay xuôi (engine) → hết hở tay áo/ cổ tay
