# Sửa lỗi Mac báo sau khi render (01/01/2027). Tán cây lơ lửng cạnh bậc (s01, s07b; che máy ở s09c): đã bỏ cây trong vách ở engine.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s01', 's02', 's07b', 's09', 's09c', 's23', 's27']
def sua_loi(S):
    lay(S, 's02')['may'] = [dict(t=0, vi=[7.5, 5.5, 4.5], nhin=dict(nv='gay', bo='nguc'), fov=46)]  # máy bám theo người rơi
    # thứ tự: đêm ngày 1 (s09b) → sáng ngày 2 (s09c) → chiều ngày 2 (s09)
    s = lay(S, 's09'); s['chu'] = [dict(text='Chiều ngày thứ hai', kieu='goc', tu=0.3, den=3.6)]
    s['thoai'][0]['text'] = 'Chiều ngày thứ hai. Những người đi trước đã khuất bóng. Không biết bao nhiêu người đã bỏ cuộc.'
    doi_sau(S, 's09', 's09c')
    # s23: nằm ngất ngang trên một bậc (trước nằm dọc, thân lơ lửng qua nhiều bậc)
    lay(S, 's23')['nv']['vl']['hd'] = [dict(hd='bo', tu=[39.6, 0.0, 16.01], den=[40.0, 0.0, 16.21], t0=0, t1=1.4, met=True), dict(hd='nam-ngat', t0=1.4, vi=[40.0, 0], cao=16.21, huong=90)]
    # s27: lời Tam sư huynh ~14 s → đổi góc: cận — toàn cảnh hai người — nữ đệ tử — cận
    lay(S, 's27')['may'] = [dict(t=0, vi=dict(nv='tam', bo='dau', goc=-20, xa=1.1), nhin=dict(nv='tam', bo='dau', lech=[0, -0.1, 0]), fov=32),
                           dict(t=4.5, vi=dict(nv='tam', bo='nguc', goc=60, xa=3.6, cao=0.4), nhin=[50, 18.6, 1.0], fov=40),
                           dict(t=9, vi=dict(nv='ndt', bo='dau', goc=-20, xa=1.2), nhin=dict(nv='ndt', bo='dau', lech=[0, -0.08, 0]), fov=32),
                           dict(t=11.5, vi=dict(nv='tam', bo='dau', goc=15, xa=1.3), nhin=dict(nv='tam', bo='dau', lech=[0, -0.1, 0]), fov=32)]
