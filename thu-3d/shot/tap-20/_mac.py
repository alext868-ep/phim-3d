# Sửa của Mac sau khi chụp thử từng cảnh 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]
    def theo(nv, goc, xa, cao=0, lech=0, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def p(ma, nv, i): return s[ma]['nv'][nv]['hd'][i]['p']
    s['s05']['cuu_khung'] = False  # thẻ gỗ bay ngang bị coi là vật chắn → máy lao vào
    for m, i in (('s11', 1), ('s14', 0)): p(m, 'beo', i).update(handR=[-0.38, 1.02, 0.4], handL=[0.34, 1.02, 0.42])
    p('s15', 'beo', 1) if 'p' in s['s15']['nv']['beo']['hd'][1] else None
    p('s22', 'vl', 0)['handR'] = [-0.1, 1.08, 0.26]; p('s24', 'vl', 0)['handR'] = [-0.3, 0.95, 0.4]
    p('s27', 'ton', 1)['handR'] = [-0.25, 1.1, 0.42]; p('s32', 'ma', 0)['handR'] = [-0.34, 1.12, 0.42]; p('s52', 'ad', 0)['handR'] = [-0.42, 1.05, 0.4]
    # rết trăm trượng: đầu bên trái, thân vắt ngang trời
    def ret(ma, *d):
        for h in s[ma]['hu']:
            if h['loai'] == 'ret': h['duong'] = [list(x) for x in d]
    ret('s36', [0, -6, 27, -44], [6, -12, 26, -40]); may('s36', (0, [1, 1.4, 8], [4, 24, -28], 62))
    ret('s37', [0, 8, 28, -41], [2.6, 4, 27.5, -39]); ret('s38', [0, 6, 28, -42], [14, -2, 27, -38])
    ret('s40', [0, -4, 28, -44], [1.8, 2, 16, -22], [3.6, 6, 0.6, -1]); may('s40', (0, [-1, 2, 8], [5, 11, -15], 60))
    s['s53']['chu'][0]['text'] = 'Vô Phong Cốc · Phiêu Miểu Tông · Thiên Đạo Môn · Hợp Hoan Tông'
    s['s52']['nv']['ad']['hd'][0]['p']['handR'] = [-0.3, 0.88, 0.36]  # tay Âu Dương thôi ngáng ngang miệng Tống sư thúc
    s['s24']['cuu_khung'] = False
    s['s24']['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-28, xa=0.72, cao=0.02), nhin=dict(nv='vl', bo='dau', lech=[0, -0.05, 0]), fov=42)]  # máy trước tủ, không nấp sau tủ
