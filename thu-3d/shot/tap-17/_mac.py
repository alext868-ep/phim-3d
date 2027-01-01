# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    for m in ('s39', 's53'): s[m]['dienanh'] = dict(mat_max=0.55)
    s['s28']['dienanh'] = dict(phoi=1.7, do_max=2.0); s['s21']['dienanh'] = dict(phoi=1.4, do_max=1.6)
    for x in S:  # người đứng giữa vòng vẽ sau đám đông
        hu = x.get('hu') or []; le = [h for h in hu if h['loai'] == 'dam-bong' and len(h['vi']) <= 4]
        if le: x['hu'] = [h for h in hu if h not in le] + le
