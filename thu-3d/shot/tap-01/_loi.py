# Sửa lỗi Mac báo sau khi render (01/01/2027). s05b đuôi tóc xuyên cổ: đã sửa trong engine (collider cổ/lưng cho tóc).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s05b', 's10c', 's13a', 's21a', 's06', 's15a', 's15b', 's16a', 's16b', 's17', 's21b', 's23a', 's24a', 's24b', 's24c', 's24d', 's24e']  # + ngựa kéo xe có xương, gà sân nhà
def sua_loi(S):
    lay(S, 's10c')['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-8, xa=0.6, cao=0.0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.01, 0]), fov=24)]  # cận mặt, không chỉ thấy má

    # gà mổ thóc trong sân lúc gà gáy (thú có xương)
    for m, L in (('s13a', [[12.0, 2.6, 200], [12.7, 3.1, 150]]), ('s21a', [[11.4, 2.8, 210], [12.1, 3.3, 170], [10.9, 3.5, 240]])):
        for i, (x, z, hg) in enumerate(L):
            lay(S, m).setdefault('hu', []).append(dict(loai='thu', ten='ga', vi=[x, 0, z], huong=hg, lich=[[0, 'mo' if i % 2 == 0 else 'dung', {}], [1.6 + i * 0.7, 'dung' if i % 2 == 0 else 'mo', {}]]))
