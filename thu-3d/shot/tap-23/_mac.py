# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    for h in s['s25']['hu']:
        if h['loai'] == 'bui-no': h.update(co=0.5, mau=[0.35, 0.0, 0.0])
    s['s46']['may'][0]['vi'].update(goc=-30, xa=0.55, cao=0.12); s['s46']['may'][0]['fov'] = 42
    for h in s['s13']['hu']:
        if h['loai'] == 'man-sang': h['mau'] = 0x3a5cb0
