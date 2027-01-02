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
    # --- vòng 2 (xem nháp 480p) ---
    for m in ('s05a', 's05c'): s[m]['nv']['cha'].pop('cam', None)  # tẩu dựng đứng giữa bàn như cây gậy
    s['s05c']['may'] = [dict(t=0, vi=[0.1, 1.5, 3.1], nhin=[-0.6, 1.15, 0.4], fov=40)]  # cha đứng dậy mất đầu
    s['s07b']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=1.0, cao=0.0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=36)]
    s['s22a']['may'] = [dict(t=0, vi=[7.65, 1.55, 3.3], nhin=[7.65, 1.15, 1.5], fov=40)]
    s['s11']['may'] = [dict(t=0, vi=[2.05, 1.25, 4.9], nhin=[2.05, 0.95, 2.6], fov=54)]
    s['s22d']['may'] = [dict(t=0, vi=[6.5, 1.45, 5.0], nhin=[7.25, 0.95, 2.0], fov=42)]
    s['s22d']['nv']['me']['hd'][0]['vi'] = [6.2, 2.0]
    s['s14']['quan_chung'] = 16  # tiệc họ hàng kéo đến mà bàn trống trơn
    # --- vòng 3 (engine lượt 6) ---
    s['s10b']['dienanh'] = dict(phoi=0.72, vet=0, bloom=dict(manh=0.2), suong=dict(dac=0.004, max=0.25))  # biển mây chiều cháy vàng, người cưỡi kiếm chìm trong sương
    # buổi sáng nắng: cùng cách chỉnh màu dịu với tập 14–17 (mặt không cháy, bóng không đen kịt)
    for x in S:
        if x.get('gio') == 'sang' and x.get('boicanh') in ('nha-vuong', 'duong-lang') and not x.get('dienanh'): x['dienanh'] = dict(tm='agx', tp=1.17, bh=1.35, fill=1.25, mat_max=0.72, den=0.018, bloom=dict(manh=0.25))
    # --- v3 (soát nháp 02/01) ---
    s['s12']['may'] = [dict(t=0, vi=[-3.1, 1.45, 1.3], nhin=[-0.1, 0.85, -1.0], fov=46)]  # đầu Vương Lâm nằm ngoài khung
