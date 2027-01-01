# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng (sau _sua) nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    # s02: mất nửa đầu bạch hổ
    s['s02']['may'] = [dict(t=0, vi=[-0.4, 1.35, -0.2], nhin=[-1.75, 1.05, -2.8], fov=40)]
    # s13: mất đỉnh đầu
    s['s13']['may'] = [dict(t=0, vi=[0.1, 1.5, 1.0], nhin=[0.1, 1.38, -0.8], fov=42, lac=0.2)]
    # s15: ngồi dậy thì mất đầu
    s['s15']['may'] = [dict(t=0, vi=[0.6, 1.2, -1.0], nhin=[-0.9, 0.7, -1.4], fov=40), dict(t=2.4, vi=[1.0, 1.25, -0.9], nhin=dict(nv='vl', bo='dau', lech=[0, -0.15, 0]), fov=38)]
    # s16: cột che nhân vật
    s['s16']['may'] = [dict(t=0, vi=[-0.6, 1.5, -0.6], nhin=dict(nv='vl', bo='nguc', lech=[0, 0.15, 0]), fov=42)]
    # s17, s17b: chỉ thấy tay áo / mặt bàn -> thấy người viết, rồi thấy cả lá thư
    s['s17']['may'] = [dict(t=0, vi=[1.75, 1.25, -2.15], nhin=[0.6, 0.9, -1.6], fov=44)]
    s['s17b']['may'] = [dict(t=0, vi=[0.72, 1.2, -1.6], nhin=[0.6, 0.62, -1.97], fov=30)]
    for m in ('s17', 's17b'):  # tờ thư chìm trong mặt bàn
        for h in s[m]['hu']:
            if h.get('ten') == 'thu': h['vi'] = [h['vi'][0] + 0.02, 0.665, h['vi'][2] + 0.07]
    # s25: người rơi ra ngoài khung
    s['s25']['may'] = [dict(t=0, vi=[4, 8, 12], nhin=dict(nv='vl', bo='nguc'), fov=40)]
    # s36: mất đầu khi quỳ
    s['s36']['may'] = [dict(t=0, vi=[0.9, 1.3, 2.1], nhin=[-0.75, 0.7, 0.7], fov=46)]
    # s40, s45: tay áo / đầu gối che tay -> nhìn chếch bên, thấy bàn tay
    s['s40']['may'] = [dict(t=0, vi=dict(nv='vl', bo='tayT', goc=40, xa=0.8, cao=0.25), nhin=dict(nv='vl', bo='tayT'), fov=32)]
    s['s45']['may'] = [dict(t=0, vi=dict(nv='vl', bo='tayP', goc=-40, xa=0.8, cao=0.3), nhin=dict(nv='vl', bo='tayP'), fov=32)]
    # --- vòng 2 (xem nháp 480p) ---
    for x in S:  # trong xe ngựa: cán tẩu che ngang mặt cha -> cha để tay lên đùi, không cầm tẩu
        c = (x.get('nv') or {}).get('cha')
        if x.get('boicanh') == 'trong-xe' and c:
            c.pop('cam', None)
            for h in c['hd']: h['tay'] = 'dui'
    s['s10']['may'] = [dict(t=0, vi=dict(nv='cha', bo='dau', goc=15, xa=1.0, cao=0.02), nhin=dict(nv='cha', bo='dau', lech=[0, -0.08, 0]), fov=34)]
    # s21, s22: gần 1 giây đầu chưa có ai trong khung
    s['s21']['nv']['vl']['hd'][0]['tu'] = [-2.7, 0.5]; s['s22']['nv']['vl']['hd'][0]['tu'] = [-1.5, 2.3]
    # trong xe: khung từ thắt lưng trở lên (ngồi ghế thấp, đầu gối xuyên lên khỏi sàn xe)
    s['s09']['may'] = [dict(t=0, vi=[0.05, 1.55, 0.85], nhin=[0, 1.42, -0.8], fov=29, lac=0.2)]
    s['s13']['may'] = [dict(t=0, vi=[0.15, 1.58, 0.85], nhin=[0, 1.42, -0.8], fov=29, lac=0.2)]
    s['s10b']['may'] = [dict(t=0, vi=[0.1, 1.55, 0.7], nhin=[-0.22, 1.42, -0.8], fov=29, lac=0.2)]
    # --- bạch hổ mới (GLB dài 2.9 m, to hơn hổ khối cũ): lùi máy, lùi hổ để không dính vào máy / xuyên Vương Lâm ---
    ho = lambda m: next(h for h in s[m]['hu'] if h['loai'] == 'bach-ho')
    ho('s02')['buoc'] = 0
    s['s02']['may'] = [dict(t=0, vi=[3.0, 1.0, -2.6], nhin=[-1.2, 0.98, -2.9], fov=36)]
    s['s04']['may'] = [dict(t=0, vi=[2.3, 0.9, 1.6], nhin=[-1.0, 0.95, -2.0], fov=34)]
    ho('s05')['vo'] = [0.9, 1.4, [-1.2, 0, -2.2], [-0.7, 0, -1.5]]
    ho('s05b')['vi'] = [-0.75, 0, -1.55]
    ho('s06')['chay'] = [[0.15, -2.0, -1.7], [1.0, -1.3, -1.15], [1.5, -0.2, -0.6], [2.2, 0.6, -0.3]]
