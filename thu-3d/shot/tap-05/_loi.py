# Sửa lỗi Mac báo sau khi render (01/01/2027). Da cháy trắng trong hang/ xe ngựa: engine giảm nắng trong nhà + tự hạ đèn khi mặt quá sáng.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s09', 's10', 's10b', 's11', 's12', 's13', 's22', 's22b', 's28', 's31', 's33', 's34', 's35', 's35b', 's36', 's37', 's38', 's39', 's40', 's41', 's41b', 's44', 's44b', 's45', 's45b', 's46', 's47', 's47b', 's48']
def sua_loi(S):
    lay(S, 's22')['nv']['vl']['hd'][0].update(tu=[-3, 2.3], den=[2, 2.0])  # đi men bờ suối (trước đi trên mặt nước)
    lay(S, 's22b')['nv']['vl']['hd'] = [dict(hd='di', tu=[-3, 0.5], den=[0.5, 0.2], t0=0, t1=2.6, chuky=1.3), dict(hd='quy', t0=2.6, vi=[0.5, 0.2], huong=90, quy=0.3),
                                        dict(hd='di', t0=4.0, tu=[0.5, 0.2], den=[2.5, 0.0], t1=6.0, chuky=1.4)]  # rừng phẳng: đi – trượt ngã quỳ – đi tiếp (trước "leo" dốc không có → lơ lửng)
    lay(S, 's44b')['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=1.3, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.12, 0]), fov=34)]
    lay(S, 's45')['may'] = [dict(t=0, vi=dict(nv='vl', bo='tayP', goc=50, xa=0.75, cao=0.2), nhin=dict(nv='vl', bo='tayP'), fov=32)]
    for m in ('s45b', 's47b'):
        c = lay(S, m)['may'][0]; c['vi']['xa'] = 1.0; c['nhin'] = dict(nv='vl', bo='dau', lech=[0, -0.1, 0])
    lay(S, 's46')['may'][0]['nhin'] = [-1.05, 0.7, 0.9]
