# Sửa của Mac sau khi soát nháp 02/01/2027. _viet.py gọi sau cùng nên chạy lại bộ sinh không mất.
def mac(S):
    s = {x['ma']: x for x in S}
    def may(ma, *L):
        s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def theo(nv, goc, xa, cao=0, lech=-0.05, bo='dau'): return dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), dict(nv=nv, bo=bo, lech=[0, lech, 0])
    def can(ma, nv, goc, xa=1.0, fov=30, nhin=None):
        v, n = theo(nv, goc, xa); may(ma, (0, v, n, fov))
        if nhin is not None: s[ma]['nv'][nv]['nhin'] = [[0, nhin]]
    for x in S:  # Tiểu sư đệ đứng dính Từ Phỉ: tách sang bên
        v = x.get('nv', {}).get('tsd')
        if v:
            for a in v['hd']:
                if a.get('vi') and abs(a['vi'][0] - 7.95) < 0.02: a['vi'] = [7.5, 3.05]
    for ma in ('s04', 's05', 's07'): s[ma]['nv']['vl']['mo_mat'] = True
    can('s12', 'vl', 28, 1.2)
    may('s16', (0, [2.0, 1.55, 2.2], [-0.3, 0.75, -0.2], 54))
    s['s18'].update(hu=[]); s['s18']['bc'] = dict(tron=True, mua='bit', vo=None, chong=0.5); s['s18']['bc'].pop('vo')
    s['s18']['nv']['vl']['hd'][0].update(vi=[0, -4.2], huong=0); s['s18']['nv']['vl']['hd'][0]['p']['handR'] = [-0.3, 1.1, 0.35]
    may('s18', (0, [1.8, 1.7, 2.6], [0, 1.35, -4.2], 46))
    s['s19']['hk']['loc'] = 'brightness(0.9)'
    truoc = [2, 9.9, -1.1]
    can('s25', 'tp', -22, 1.05, nhin='nv:lh'); can('s26', 'tp', 20, 0.95, 28, truoc); can('s31', 'tp', 58, 1.05, 32, 'nv:lh'); can('s33', 'tp', -25, 1.05, 30, 'nv:lh')
    can('s29', 'tp', 62, 1.1, 32)
    for ma, g in (('s28', 24), ('s32', 20), ('s37', 20)): can(ma, 'tsd', g, 1.0, 30, 'nv:lh')
    for ma, g in (('s27', -24), ('s34', -20), ('s38', 22), ('s43', -15)): can(ma, 'lh', g, 1.0, 30, truoc)
    a = s['s30']['may'][0]; v, n = theo('tsd', 20, 1.0); may('s30', (0, a['vi'], a['nhin'], a['fov']), (5.3, a['vi'], a['nhin'], a['fov']), (5.31, v, n, 30))
    may('s35', (0, [9.9, 11.5, 6.2], [3.0, 6.2, -0.5], 54))
    may('s44', (0, [1, 4, 12], [6.6, 6.8, 2], 62))
    may('s45', (0, [4.4, 1.7, 8.2], [5.7, 1.5, 2.6], 46))
    can('s50', 'lh', -20, 1.0, 30, [0, 1.5, -4])
    can('s55', 'lh', 26, 1.3, 32)
    s['s69'].update(boicanh='ban-do', gio='trua', bc=dict(tu=0.8, lau=4.0), hk=dict(loc='brightness(0.95)'))
    may('s69', (0, [-1.2, 0.5, 8.2], [-0.8, 0.3, 0], 52), (6, [1.0, -0.4, 7.4], [1.2, -0.5, 0], 52))
    # v3 (02/01/2027): bay trên kiếm buông tay, không chạm thái dương
    for x in S:
        if x['ma'] == 's12': x['nv']['vl']['hd'][0]['p'] = dict(handR=[-0.22, 0.86, 0.02], handL=[0.22, 0.86, 0.02], fingR='relax', fingL='relax'); x['nv']['vl'].pop('nhin', None); x['may'] = [dict(t=0, vi=dict(nv='vl', bo='dau', goc=-24, xa=1.25, cao=0), nhin=dict(nv='vl', bo='dau', lech=[0, -0.05, 0]), fov=32)]
    can('s51', 'tp', -52, 1.0, 32, 'nv:lh'); s['s65']['hu'][0]['co'] = 0.75; can('s64', 'vl', -15, 0.8, 28)  # s31, s51: Lịch Hải đứng ngay trước mặt Từ Phỉ → máy lệch hẳn sang bên; s64: cận quá mất cằm
