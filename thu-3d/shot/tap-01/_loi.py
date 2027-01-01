# Sửa lỗi Mac báo sau khi render (01/01/2027). s05b đuôi tóc xuyên cổ: đã sửa trong engine (collider cổ/lưng cho tóc).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s05b', 's10c']
def sua_loi(S):
    lay(S, 's10c')['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-8, xa=0.6, cao=0.0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.01, 0]), fov=24)]  # cận mặt, không chỉ thấy má
