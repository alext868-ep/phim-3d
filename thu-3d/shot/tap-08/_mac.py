# Sửa của Mac sau khi tự xem bản render. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=-0.12, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    # nằm giường: nằm ngửa thì đầu quay vào tường trong (huong 0), nằm nghiêng thì huong = góc lăn người (quay mặt ra phòng)
    for x in S:
        for n in x.get('nv', {}).values():
            for h in n['hd']:
                if h['hd'] == 'nam': h['huong'] = -70 if h.get('nghieng') else 0; h['vi'] = [h['vi'][0], -0.35]
    may('s01', (0, [-4.3, 1.25, 4.2], [-3.1, 0.35, 2.0], 40))
    # s06: mái nhà che hết trời
    may('s06', (0, [0.6, 1.5, 6.8], [4.5, 6.5, -4.0], 52)); s['s06']['may'][0]['den'] = dict(nhin=[-4.5, 1.6, 0.4])
    # s10: quay mặt nhìn trưởng lão -> máy theo hướng mặt
    may('s10', (0, *theo('luu', -55, 0.95, 0.12), 32))
    # s14, s15: hai giường đều thấy; đi khỏi thì máy đứng lại nhìn phòng trống
    may('s14', (0, [-1.5, 1.55, 2.3], [0.55, 0.85, -0.7], 48))
    s['s15']['may'].append(dict(t=1.7, vi=[-1.5, 1.55, 2.3], nhin=[0.55, 0.95, -0.4], fov=48))
    # rừng: dọn cỏ trước ống kính
    for m, q in (('s16', [-0.6, 1.9, 0.6, 3.2]), ('s17', [-0.5, 1.2, 0.7, 2.6]), ('s18', [-1.5, 1, 0.5, 2]), ('s19', [-13, 3.2, 0.5, 4.5]), ('s20', [-7, 7, 1.0, 9]), ('s21', [-3.5, 3, -2.2, 3]), ('s22', [-12, 12, 0.3, 2.6])): s[m]['bc'] = dict(quang=[q])
    may('s16', (0, [-1.7, 0.75, 2.5], [0, 0.55, 1.0], 42), (2.4, [-2.0, 1.2, 2.7], [0, 1.0, 1.0], 42))
    s['s16']['bc']['quang'] = [[-2.4, 0.6, 0.4, 3.2]]
    s['s18']['nv']['vl']['bieucam'] = [[0, dict(surprised=0.6)], [1.0, dict(happy=0.45)]]
    # s19, s20: thấy người chạy
    s['s19']['nv']['vl']['hd'][1].update(den=[-9, 1.2], t1=2.0); s['s19']['hk']['tan_anh'] = [[0.6, 2.2]]
    may('s19', (0, [2.0, 1.1, 4.6], [1.5, 0.95, 1.0], 44)); s['s19']['may'][0]['den'] = dict(nhin=[-6.5, 0.9, 1.0])
    s['s20']['nv']['vl']['hd'][0].update(tu=[7, 1.2], den=[-7, 2.4]); may('s20', (0, [0, 1.3, 7.2], [0, 1.0, 1.5], 46))
    s['s22']['nv']['vl']['hd'][0].update(tu=[9, 1.0], den=[-9, 1.0])
    # s31: tay cha đưa thấp, thấy cả hai mặt
    for h in s['s31']['nv']['cha']['hd']:
        if h['hd'] == 'tu-the': h['p'].update(handR=[-0.08, 0.95, 0.32], handL=[0.08, 0.95, 0.32])
    may('s31', (0, [10.3, 1.5, -0.9], [9.2, 1.25, 1.5], 40))
    # s33: cột cổng che -> máy trong sân nhìn ra
    may('s33', (0, [4.4, 1.5, 3.9], [8.3, 1.2, 1.5], 44))
    s['s34']['nv']['vl']['hd'] = [dict(s['s34']['nv']['vl']['hd'][0], tay='buong'), dict(s['s34']['nv']['vl']['hd'][0], t0=1.6)]
    # s36, s37: thấy mặt người nói
    may('s36', (0, [-2.3, 1.5, 2.5], [0.2, 1.1, 0.8], 42))
    s['s37']['nv']['nq']['hd'][0]['p'] = dict(handR=[-0.28, 0.85, 0.3], fingR='cam'); may('s37', (0, [-3.7, 1.3, 4.7], [-2.65, 0.9, 2.3], 40))
    # s39: tẩu che mặt, mặt quay về phía con
    c = s['s39']['nv']; c.pop('vl'); c['cha'].pop('cam'); c['cha']['hd'][0]['tay'] = 'dui'; c['cha']['nhin'] = [[0, [-0.2, 1.15, -0.3]]]
    may('s39', (0, *theo('cha', 25, 0.95), 32))
    may('s40', (0, [5.5, 1.5, 0.5], [3.9, 0.9, -1.3], 46))
    # s43: lau mắt chứ không giơ tay quá đầu
    s['s43']['nv']['me']['hd'][0]['p'] = dict(handR=[-0.06, 1.02, 0.18], fingR='cam')
    may('s45', (0, *theo('me', 22, 1.15, 0.12, -0.28), 34))
    # s47: người chạy qua giữa khung, không bị gốc cây che
    s['s47']['nv']['vl']['hd'][0].update(tu=[-7, 0.1], den=[7, 0.1]); s['s47']['hk']['loc'] = 'brightness(0.95) saturate(0.7)'
    may('s47', (0, [-5.5, 1.3, 1.1], [1.5, 1.15, -0.2], 50))
    # hạt châu trước ngực, không che mặt
    s['s48']['nv']['vl']['hd'][0]['p'] = dict(handR=[-0.06, 0.82, 0.34], handL=[0.08, 0.84, 0.34], fingR='cam', fingL='sword'); may('s48', (0, *theo('vl', 32, 1.05, 0.08, -0.2), 34))
    may('s51', (0, [0.3, 1.05, -1.15], [1.35, 0.6, -1.65], 38)); may('s52', (0, [-0.35, 1.5, -1.5], [1.1, 0.9, -0.5], 48), (2.0, [-0.6, 1.4, 1.4], [1.0, 0.8, -0.6], 42))
    s['s53']['nv']['vl']['hd'][1]['p'].update(handR=[-0.07, 0.98, 0.2], handL=[0.07, 0.92, 0.2])
    s['s57']['nv']['vl']['hd'][0]['p'].update(handR=[-0.06, 0.8, 0.32], handL=[0.08, 0.76, 0.32]); may('s57', (0, *theo('vl', 30, 1.1, 0.1, -0.2), 34)); s['s57']['may'][0]['den'] = dict(fov=29)
    may('s58', (0, [2.0, 1.45, -2.0], [0.4, 1.05, -1.3], 50), (3.4, *theo('vl', -25, 1.0), 34))
    s['s15']['nv']['th'] = dict(s['s14']['nv']['th'])
    s['s10']['nv']['luu']['bieucam'] = [[0, dict(surprised=0.7)], [1.2, dict(happy=0.3, sad=0.3)]]
    may('s06', (0, [2.2, 1.6, 6.2], [5.0, 6.0, -4.0], 54)); s['s06']['may'][0]['den'] = dict(nhin=[-3.5, 1.7, 0.4])
    s['s45']['nv']['me']['hd'][0]['p'] = dict(handL=[0.13, 0.9, 0.32], handR=[-0.1, 0.94, 0.3], fingL='cam', fingR='cam', spine=[0.25, 0, 0], head=[0.25, 0, 0])
    s['s45']['nv']['me']['cam'] = [['ao-khau', 'leftHand', dict(pos=[0.1, 0.0, 0.02])]]
    s['s47']['hk']['loc'] = 'brightness(0.72) saturate(0.75) contrast(1.15)'
    for h in s['s15']['hu']: h['b'] = [2.2, 1.6, -0.6]
    may('s52', (0, [1.9, 1.55, 1.2], [1.0, 0.85, -0.9], 48), (2.0, [-0.6, 1.4, 1.4], [1.0, 0.8, -0.6], 42))
    may('s58', (0, [2.0, 1.45, -2.0], [0.4, 1.05, -1.3], 50), (3.4, *theo('vl', -50, 1.0), 34)); s['s58']['dienanh'] = dict(tia_sang=0)
    may('s57', (0, *theo('vl', 30, 1.35, 0.1, -0.13), 34)); s['s57']['may'][0]['den'] = dict(fov=30)
    s['s39']['dienanh'] = dict(tia_sang=0.25); may('s33', (0, [4.2, 1.5, 4.2], [7.7, 1.15, 1.4], 48))
    s['s58']['bc'] = dict(s['s58']['bc'], tuongTruoc=True); may('s58', (0, [2.0, 1.45, -2.0], [0.4, 1.05, -1.3], 50), (3.4, *theo('vl', 12, 1.0, 0, -0.08), 34))
    # cảnh rộng ban đêm: áo đen của Tôn trưởng lão lẫn vào nhà -> nâng phơi sáng riêng
    for m in ('s06', 's07', 's08', 's09', 's12'): s[m]['dienanh'] = dict(s[m].get('dienanh') or {}, phoi=1.25, den=0.02)
    # s15: nói hết câu (4.8 s) rồi mới hoá vệt sáng bay đi
    x = s['s15']; x['dai'] = max(x['dai'], 6.6); t = x['nv']['ton']; t['hd'][1]['t0'] = 4.6; t['an'] = [[5.4, True]]; x['hu'] = [dict(h, tu=5.3, den=5.7) if h.get('loai') == 'vet-sang' else h for h in x['hu']]; x['may'][1]['t'] = 4.4
