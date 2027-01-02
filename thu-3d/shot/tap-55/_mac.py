# Tập 55 — Mac sửa sau khi soát nháp 02/01/2027 (_viet.py gọi sau mọi lượt, trước _danh.py)
# s08: nữ đệ tử dẫn đầu đứng quay lưng về phe địch, máy kẹt sau h0 → chỉ thấy cái cằm → quay sang Vô Phong Cốc, tự đặt 2 cú.
# s26: ngọc giản co 8 = tấm trắng khổng lồ → 2,5. s27: ô xoè nhìn ngang thành đĩa trắng → để màu thật, máy nhìn xuống. s51: câu đùa không làm móc câu mở phim.
def mac(S):
    s = {x['ma']: x for x in S}
    for h in s['s08']['nv']['hh']['hd']: h['huong'] = 75
    nhin = dict(nv='hh', bo='dau', lech=[0, -0.05, 0])
    s['s08']['may'] = [dict(t=0, vi=dict(nv='hh', bo='dau', goc=-20, xa=1.1, cao=0), nhin=nhin, fov=31), dict(t=4.4, vi=[3.2, 1.7, 0.6], nhin=[0, 1.15, -3.8], fov=44)]
    s['s08']['dung'] = False
    for h in s['s26']['hu']:
        if h.get('ten') == 'ngoc-gian': h['co'] = 2.5
    s['s26']['may'] = [dict(t=0, vi=[2.0, 1.3, 1.15], nhin=[2.45, 1.2, 0.3], fov=32)]
    for h in s['s27']['hu']:
        if h.get('ten') == 'o-lua': h.pop('mau', None); h['co'] = 0.9; h['rot'] = [0.1, 0, 0.45]; h['vi'] = [2.8, 1.0, 0.3]
    s['s27']['may'] = [dict(t=0, vi=[2.0, 1.12, 1.35], nhin=[2.72, 1.18, 0.3], fov=36)]
    s['s51']['khong_moc'] = True
