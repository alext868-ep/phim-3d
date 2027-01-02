# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
# Sân tam hợp viện trống trong x -8..8, z 0.6..3.0; dãy nhà đông choán x 4.5..7.5, z -3.4..0.6 (bản cũ cho cha con gặp nhau lọt trong nhà)
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L):
        s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    may('s03', (0, [7.2, 1.55, 2.2], [9.2, 1.4, 1.5], 44))
    may('s04', (0, [5.2, 1.6, 2.8], [3.5, 1.1, -0.4], 38))
    may('s07', (0, [5.0, 1.5, 2.7], [8.1, 1.35, 1.5], 42))
    a = ([5.1, 1.55, 2.6], [3.9, 1.2, -0.3], 36); b = ([5.4, 1.5, 2.5], [7.4, 1.35, 1.5], 34)
    may('s08', (0, *a), (1.35, *a), (1.36, *b))
    may('s09', (0, [2.9, 1.4, -1.0], [3.95, 1.0, -0.6], 40))
    may('s10', (0, [4.9, 1.5, 1.2], [3.9, 1.42, -0.3], 32))
    may('s11', (0, [4.75, 1.5, 0.65], [3.9, 1.42, -0.3], 32)); s['s11']['nv']['cha']['che_mat'] = True
    P1, P2, P3, P4 = [3.5, 1.3], [3.95, 1.3], [4.7, 1.3], [4.25, 1.3]
    c, v = s['s12']['nv']['cha']['hd'], s['s12']['nv']['vl']['hd']
    c[1]['den'] = P1; c[2].update(vi=P1, huong=90); v[0]['den'] = P2; v[1].update(vi=P2, huong=-90)
    may('s12', (0, [3.3, 1.55, 2.95], [4.0, 1.25, 1.2], 52))
    s['s13']['nv']['cha']['hd'][0].update(vi=P1, huong=90); s['s13']['nv']['vl']['hd'][0].update(vi=P2, huong=-90)
    q, n = theo('cha', -38, 1.2, 0.05, -0.04); may('s13', (0, q, n, 32))
    s['s14']['nv']['cha']['hd'][0].update(vi=P1, huong=90); v = s['s14']['nv']['vl']['hd']; v[0].update(tu=P2, den=P3); v[1].update(vi=P3, huong=-90)
    may('s14', (0, [3.0, 1.6, 2.9], [4.5, 0.95, 1.3], 46))
    c = s['s15']['nv']['cha']['hd']; c[0].update(tu=P1, den=P4); c[1].update(vi=P4, huong=90); c[2].update(vi=P4, huong=-130)
    for x in s['s15']['nv']['vl']['hd']: x.update(vi=P3, huong=-90)
    may('s15', (0, [5.5, 1.6, 2.95], [4.4, 1.1, 1.3], 50))
    s['s16']['nv']['cha']['hd'][0].update(vi=P4, huong=90); s['s16']['nv']['vl']['hd'][0].update(vi=P3, huong=-90)
    q, n = theo('cha', -60, 1.5, 0.05, -0.08); may('s16', (0, q, n, 38))
    s['s17']['nv']['cha']['hd'][0].update(vi=P4, huong=-130); s['s17']['nv']['vl']['hd'][0].update(vi=P3, huong=-130)
    may('s17', (0, [1.9, 1.6, 2.2], [0.0, 1.15, -2.4], 42))
    s['s19']['nv']['vl']['hd'][0]['tu'] = P3
    p = s['s20']['nv']['me']['hd'][0]['p']; p.update(spine=[0.12, 0, 0], head=[0.12, 0, 0], handL=[0.25, 0.9, 0.4], handR=[-0.25, 0.92, 0.42])
    s['s23']['cuu_khung'] = False; s['s23']['may'][0]['vi'] = [4.3, 1.5, 2.9]
    for ma in ('s26', 's29'): s[ma]['nv']['vl']['hd'][0]['p']['handR'] = [-0.3, 0.84, 0.4]
    may('s32a', (0, [11.0, 1.7, 4.4], [8.8, 1.35, 1.6], 46))
    may('s32c', (0, [4.1, 1.6, 2.9], [3.5, 1.0, -0.3], 44))
    for a in s['s34']['nv']['cha']['hd']:
        if a.get('p') and 'handR' in a['p']: a['p']['handR'] = [-0.32, 0.95, 0.38]
    # cha đứng sát cột hiên (x 3,9) nên bị khuất: dời vào giữa bàn bào
    for ma in ('s04', 's08', 's09', 's10', 's11', 's12'):
        for a in s[ma]['nv']['cha']['hd']:
            if a.get('vi') == [3.9, -0.3]: a['vi'] = [3.45, -0.3]
            if a.get('tu') == [3.9, -0.3]: a['tu'] = [3.45, -0.3]
    may('s04', (0, [4.9, 1.6, 2.8], [3.1, 1.1, -0.4], 36))
    a = ([4.6, 1.55, 2.5], [3.35, 1.2, -0.3], 34); may('s08', (0, *a), (1.35, *a), (1.36, *b))
    may('s09', (0, [2.45, 1.45, -0.1], [3.45, 1.0, -0.6], 42))
    may('s10', (0, [4.15, 1.5, 1.05], [3.45, 1.42, -0.3], 34))
    may('s11', (0, [4.0, 1.5, 0.6], [3.45, 1.42, -0.3], 34))
    for h in s['s23']['nv']['tl']['hd']:
        if h['hd'] == 'di': h['t0'] = 2.9
    s['s34']['nv']['cha']['hd'][0]['p'] = dict(handR=[-0.3, 0.78, 0.3], fingR='relax')
    # soát bản nét 02/01/2027: cằm bị cắt khi cúi đầu, cột quét qua mặt
    for ma, nv, goc in (('s36', 'vl', -22), ('s37', 'me', 22), ('s40', 'me', -24), ('s42', 'vl', -24), ('s21', 'cha', 24)):
        s[ma]['may'] = [dict(t=0, vi=dict(nv=nv, bo='dau', goc=goc, xa=0.95 if ma != 's21' else 0.8, cao=0), nhin=dict(nv=nv, bo='dau', lech=[0, -0.07, 0]), fov=29 if ma != 's21' else 32)]
    # v3 (02/01/2027): hai cha con ôm nhau không duỗi tay qua mặt; quỳ rồi hãy vào cảnh
    a = {x['ma']: x for x in S}
    a['s13']['nv']['cha']['hd'][0]['p'] = dict(handL=[0.2, 1.06, 0.3], handR=[-0.2, 1.02, 0.3], fingL='relax', fingR='relax', head=[0.15, 0, 0])
    a['s13']['nv']['vl']['hd'][0]['p'] = dict(handL=[0.2, 1.0, 0.3], handR=[-0.2, 1.04, 0.3], fingL='relax', fingR='relax', head=[0.12, 0, 0])
