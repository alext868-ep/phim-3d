# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s07: mất nửa đầu
    s['s07']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=1.25), nhin=dict(nv='vl', bo='dau', lech=[0, -0.2, 0]), fov=36)]
    # s13: rơi quá nhanh, cuối shot chui xuống đất -> bắt đầu cao hơn, máy bám theo
    s['s13']['nv']['vl']['hd'][0]['tu'] = [0.6, -23, 1.4]
    s['s13']['may'] = [dict(t=0, vi=[5, -28, 10], nhin=dict(nv='vl', bo='nguc'), fov=34)]
    # s15, s16, s19: tay áo che mặt / mất nửa người
    s['s15']['may'] = [dict(t=0, vi=[1.9, 0.9, 3.2], nhin=[0, 0.25, 1.3], fov=44)]
    s['s16']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=100, xa=0.8, cao=0.3), nhin=dict(nv='vl', bo='dau'), fov=32)]
    s['s19']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=140, xa=0.9, cao=0.45), nhin=dict(nv='vl', bo='dau'), fov=36)]
    # s25: Trương sư huynh mất đầu
    s['s25']['may'][1] = dict(t=1.35, vi=[2.4, 0.1, 5.0], nhin=[0.4, 0.25, 0.9], fov=44)
    # s26: người nói quay lưng -> cận mặt, rồi cả nhóm nhìn từ bên kia
    s['s26']['may'] = [dict(t=0, vi=dict(nv='tsh', bo='dau', goc=-30, xa=1.4, cao=-0.05), nhin=dict(nv='tsh', bo='dau', lech=[0, -0.15, 0]), fov=36), dict(t=4.2, vi=[-1.8, 1.3, 3.6], nhin=[0.5, 0.95, 1.6], fov=44)]
    # s39: 20 giây một góc, không thấy Mã trưởng lão -> mỗi người nói một cận, xen góc qua vai
    s['s39']['may'] = [dict(t=0, vi=dict(nv='ma', bo='dau', goc=15, xa=1.4), nhin=dict(nv='ma', bo='dau', lech=[0, -0.15, 0]), fov=36),
                       dict(t=5.5, vi=dict(nv='ly', bo='dau', goc=-15, xa=1.5), nhin=dict(nv='ly', bo='dau', lech=[0, -0.15, 0]), fov=36),
                       dict(t=11, vi=[-4.3, 1.9, 1.0], nhin=[-1.2, 1.2, -3.0], fov=44),
                       dict(t=15.5, vi=dict(nv='ly', bo='dau', goc=10, xa=1.1), nhin=dict(nv='ly', bo='dau', lech=[0, -0.08, 0]), fov=32)]
