# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s08: Vương Lâm đứng bật dậy trên xe, mất đầu khỏi khung -> ngồi yên nói chuyện
    s['s08']['nv']['vl']['hd'] = s['s08']['nv']['vl']['hd'][:1]
    # s16: Vương Hạo nói mà khung trống -> máy theo lúc chạy tới, rồi cận mặt lúc nói
    s['s16']['may'] = [dict(t=0, vi=[0.6, 1.4, 5.6], nhin=dict(nv='vh', bo='nguc'), fov=38), dict(t=1.75, vi=dict(nv='vh', bo='dau', goc=32, xa=1.5, cao=0.05), nhin=dict(nv='vh', bo='dau', lech=[0, -0.12, 0]), fov=34)]
    # s24: Vương Trác nói mà quay lưng -> quay ra trước mặt
    s['s24']['may'] = [dict(t=0, vi=dict(nv='vt', bo='dau', goc=30, xa=1.3, cao=-0.12), nhin=dict(nv='vt', bo='dau', lech=[0, -0.1, 0]), fov=34)]
    # s29: nhìn thẳng xuống bãi cỏ trống -> bay lướt qua làng, thấy nhà, ruộng, núi
    s['s29']['may'] = [dict(t=0, vi=[14, 17, 14], nhin=[2, 0, -18], fov=50, tuyen=True, den=dict(vi=[-8, 20, 2], nhin=[-20, 0, -32]))]
    # --- vòng 2 (xem nháp 480p) ---
    for m in ('s01a', 's01b', 's01c'):  # tam sư huynh đang nói mà mất đầu -> ngang tầm mắt, qua vai thí sinh
        s[m]['may'] = [dict(t=0, vi=[-1.5, 1.6, 0.9], nhin=[-0.15, 1.4, -0.85], fov=40)]
    s['s45']['may'] = [dict(t=0, vi=[-2.2, 1.25, 1.1], nhin=[-0.2, 1.05, -0.75], fov=42)]
    s['s51']['may'] = [dict(t=0, vi=[-1.5, 1.6, 0.9], nhin=[-0.15, 1.35, -0.85], fov=42)]
    # s08: chú Tư hỏi thì thấy chú Tư, Vương Lâm đáp thì thấy Vương Lâm
    s['s08']['may'] = [dict(t=0, vi=[12.5, 2.0, 1.1], nhin=[10.6, 1.5, 0.35], fov=46, lac=0.3)] + [dict(s['s08']['may'][0], t=3.0)]
    s['s26b']['nv']['vl']['gio_toc'] = [0.6, 1.0, 0.3]  # tóc dựng ngược như điện giật
    for m in ('s01a', 's01b', 's01c', 's51'): s[m]['may'] = [dict(t=0, vi=[1.5, 1.5, 0.5], nhin=[-0.2, 1.3, -0.75], fov=36)]
    s['s08']['may'][0].update(vi=[13.4, 2.0, 1.9], nhin=[10.6, 1.6, 1.2], fov=42)
    s['s26b']['hu'][0]['tam'] = [-0.9, 0, 4.2]
    s['s47']['may'] = [dict(t=0, vi=dict(nv='tam', bo='dau', goc=18, xa=1.35, cao=0.05), nhin=dict(nv='tam', bo='dau', lech=[0, -0.2, 0]), fov=36)]
    for h in s['s47']['nv']['tam']['hd'][1:]: h['p'].update(handR=[-0.1, 1.0, 0.36], handL=[0.12, 0.98, 0.34], elbowL=[0.5, -0.7, 0], elbowR=[-0.5, -0.7, 0])
    # s56: leo lên không trung cạnh cây (chân núi còn xa) -> đi bộ theo lối đá phẳng dẫn vào núi
    for k, (a, b, t0) in dict(vl=([12.4, -11.4], [14.6, -19.0], 0), t1=([13.0, -11.0], [13.8, -17.0], 0.5), t2=([14.8, -11.0], [15.2, -16.4], 0.9), t3=([13.8, -10.0], [14.3, -14.6], 1.3)).items():
        d = s['s56']['nv'][k]; d['hd'] = ([] if t0 == 0 else [dict(hd='dung', vi=a, huong=180, tay='buong')]) + [dict(hd='di', tu=a, den=b, t0=t0, t1=5.2)]
