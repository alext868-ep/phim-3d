# Sửa lỗi Mac báo sau khi render (01/01/2027)
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from _chung import lay, doi_sau
SUA = ['s16', 's53', 's06', 's07', 's07b', 's08', 's09']  # + ngựa kéo xe có xương
def sua_loi(S):
    # s16: Vương Hạo chạy tới chỗ Vương Lâm rồi mới nói → cắt sang cảnh hai người (trước máy đứng yên, Hạo ra khỏi khung)
    lay(S, 's16')['may'].append(dict(t=1.8, vi=[-1.9, 1.45, 3.8], nhin=[-1.95, 1.3, 1.45], fov=40))
    # s53: lời Tam sư huynh ~20 s → máy trước mặt + xen cảnh thí sinh nghe; phụ đề engine tự chia ≤ 12 từ
    lay(S, 's53')['may'] = [dict(t=0, vi=dict(nv='tam', bo='dau', goc=-25, xa=1.6, cao=-0.1), nhin=dict(nv='tam', bo='dau', lech=[0, -0.08, 0]), fov=34),
                           dict(t=6, vi=[-6.5, 1.6, 3.4], nhin=[-6.5, 1.2, -1.3], fov=44),
                           dict(t=10, vi=dict(nv='tam', bo='nguc', goc=20, xa=3.2, cao=0.3), nhin=dict(nv='tam', bo='nguc'), fov=36),
                           dict(t=15, vi=dict(nv='tam', bo='dau', goc=-10, xa=1.2), nhin=dict(nv='tam', bo='dau', lech=[0, -0.06, 0]), fov=30)]
