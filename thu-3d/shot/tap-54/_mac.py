# Tập 54 — Mac sửa sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng)
# (đã thử song-bang cho s24/s25/s45: sóng sát đất bị cỏ rừng cao che gần hết → giữ vòm man-sang) s45: máy bay cao 80 m vào sương nên trắng xoá → hạ máy.
# s26: 'qua' là HỘP QUÀ (không phải quả cây) → bỏ, cận hoa. s32: tay cầm bình che mặt → hạ bình. s43: máy tự chèn đâm vào đá → giữ cận hạt.
def mac(S):
    s = {x['ma']: x for x in S}
    s['s45']['may'] = [dict(t=0, vi=[0, 9, 20], nhin=[0, 0, -6], fov=58, den=dict(vi=[0, 20, 34]))]
    s['s45']['hk'] = dict(loc='saturate(0.35) brightness(1.1)', loe=[[0.3, 0.5]])
    s['s26']['hu'] = [h for h in s['s26']['hu'] if h.get('ten') != 'qua']
    s['s26']['may'] = [dict(t=0, vi=[1.3, 2.5, 2.2], nhin=[0.6, 1.9, 0.2], fov=40, den=dict(vi=[1.0, 2.4, 1.8]))]
    s['s45']['hu'] = [h for h in s['s45']['hu'] if h['loai'] != 'man-sang'] + [dict(loai='man-sang', vi=[0, 0, 0], r=r, tu=tu, mau=0x5080d0) for r, tu in ((9, 0.2), (16, 1.0), (25, 1.9))]
    s['s43']['hu'] = [h for h in s['s43']['hu'] if not (h.get('ten') == 'tang-da' and h['vi'][2] > 1)]  # đá trước mặt trùm lên máy
    for h in s['s32']['nv']['vl']['hd']:
        if h.get('p', {}).get('handR'): h['p']['handR'] = [0.14, 1.08, 0.34]
    s['s32']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=28, xa=1.15, cao=0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=32)]
    for m in ('s32', 's43', 's45', 's26'): s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
