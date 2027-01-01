# Sửa lỗi Mac báo sau khi render (01/01/2027). Da cháy trắng trong hang/ xe ngựa: engine giảm nắng trong nhà + tự hạ đèn khi mặt quá sáng.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s02', 's04', 's04b', 's05', 's05b', 's06', 's32b', 's09', 's10', 's10b', 's11', 's12', 's13', 's22', 's22b', 's28', 's31', 's33', 's34', 's35', 's35b', 's36', 's37', 's38', 's39', 's40', 's41', 's41b', 's44', 's44b', 's45', 's45b', 's46', 's47', 's47b', 's48']
def sua_loi(S):
    lay(S, 's22')['nv']['vl']['hd'][0].update(tu=[-3, 2.3], den=[2, 2.0])  # đi men bờ suối (trước đi trên mặt nước)
    lay(S, 's22b')['nv']['vl']['hd'] = [dict(hd='di', tu=[-3, 0.5], den=[0.5, 0.2], t0=0, t1=2.6, chuky=1.3), dict(hd='quy', t0=2.6, vi=[0.5, 0.2], huong=90, quy=0.3),
                                        dict(hd='di', t0=4.0, tu=[0.5, 0.2], den=[2.5, 0.0], t1=6.0, chuky=1.4)]  # rừng phẳng: đi – trượt ngã quỳ – đi tiếp (trước "leo" dốc không có → lơ lửng)
    lay(S, 's44b')['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=1.3, cao=-0.05), nhin=dict(nv='vl', bo='dau', lech=[0, -0.12, 0]), fov=34)]
    lay(S, 's45')['may'] = [dict(t=0, vi=dict(nv='vl', bo='tayP', goc=50, xa=0.75, cao=0.2), nhin=dict(nv='vl', bo='tayP'), fov=32)]
    for m in ('s45b', 's47b'):
        c = lay(S, m)['may'][0]; c['vi']['xa'] = 1.0; c['nhin'] = dict(nv='vl', bo='dau', lech=[0, -0.1, 0])
    lay(S, 's46')['may'][0]['nhin'] = [-1.05, 0.7, 0.9]

    # ---- THÚ CÓ XƯƠNG (01/01/2027): bạch hổ GLB (engine tự thay cho 'bach-ho'); khối hổ thêm vuốt bổ + đuổi theo ----
    lay(S, 's05b')['hu'][0]['vuot'] = 0.0  # cú vuốt bổ xuống đá (clip tấn công) trùng khung va chạm
    h6 = lay(S, 's06')['hu'][0]; h6.pop('vo', None); h6['chay'] = [[0.15, -1.2, -1.4], [1.0, -0.4, -0.75], [1.5, 0.5, -0.4], [2.2, 1.1, -0.25]]  # đầu hổ bám sau lưng ~1 m (thân hổ dài ~3 m)  # hổ phóng đuổi, khựng ở mép vực khi Vương Lâm hụt chân
    # chim bay ngang miệng hang → bị hút xoáy vào vách → rơi xuống thành xác chim
    s = lay(S, 's32b')
    s['hu'] = [dict(loai='vat', ten='chim-chet', vi=[2.6, 0.06, -1.1], tu=2.2), dict(loai='hut', tu=0, den=2.2),
               dict(loai='thu', ten='chim', duong=[[0, -2.8, 1.5, 0.6], [0.7, -1.0, 1.35, 0.3], [1.8, 1.7, 1.2, -1.25], [2.2, 2.6, 0.12, -1.1]], lich=[[0, 'bay', dict(toc=1.0)], [0.7, 'bay', dict(toc=2.4)]], xoay=[0.7, 1.8, 1.6], an=[[2.2, True]])]
    s['cham'] = [[0.7, 1.8, 0.5]]
    s.setdefault('am', {}).setdefault('sfx', []).extend([['vut', 0.7, 0.4, 1.1], ['cop', 1.8, 0.5]])
    lay(S, 's04b')['may'] = [dict(t=0, vi=[4.4, 1.1, -1.9], nhin=[0.8, 1.0, 0.2], fov=36, den=dict(vi=[3.7, 1.1, -1.5]))]  # hổ có xương to hơn hổ khối → lùi máy
    lay(S, 's02')['may'] = [dict(t=0, vi=[1.2, 0.85, -3.4], nhin=[-1.1, 0.8, -2.7], fov=30)]  # hổ rình nhìn nghiêng qua bụi (mặt thẳng của mẫu sói-hổ trông như chó)
