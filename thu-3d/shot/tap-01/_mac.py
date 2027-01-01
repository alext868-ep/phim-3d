# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s10c: máy dí sát má, không thấy mặt -> cận mặt ngạc nhiên
    s['s10c']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=35, xa=0.8, cao=0.02), nhin=dict(nv='vl', bo='dau'), fov=24)]
    # s06: ngựa che hết khung -> nhìn từ trong sân qua cổng, thấy chú Tư vẫy tay
    s['s06']['may'] = [dict(t=0, vi=[6.2, 1.5, 1.6], nhin=[10, 1.25, 1.0], fov=46)]
    # s24e: xe chạy qua rồi khung trống -> máy lia theo xe, thêm con đường
    s['s24e']['may'] = [dict(t=a, vi=[x + 4, 2.3, 12.8], nhin=[x + 2.6, 1.5, 20], fov=46, tuyen=True, den=dict(vi=[y + 4, 2.3, 12.8], nhin=[y + 2.6, 1.5, 20])) for a, x, y in ((0, -4, 0.6), (2.17, 0.6, 11.2), (4.33, 11.2, 23.3))]
    s['s24e']['hu'].append(dict(loai='duong-dat', a=[-60, 0, 20], b=[90, 0, 20], rong=3.4))
