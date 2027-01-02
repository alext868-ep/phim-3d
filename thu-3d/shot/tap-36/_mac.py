# Sửa của Mac sau khi soát nháp 02/01/2027 (_viet.py gọi sau cùng).
import math
def mac(S):
    s = {x['ma']: x for x in S}
    A, NGA_V, V = [-2.1, 7.1], [-2.8, 6.0], [0.4, 8.6]
    def may(ma, *L): s[ma]['may'] = [dict(t=t, vi=v, nhin=n, fov=f) for t, v, n, f in L]; s[ma]['cuu_khung'] = False
    def hd(ma, nv, *L): s[ma]['nv'][nv]['hd'] = list(L)
    def dung(vi, h, **k): return dict(hd='dung', vi=vi, huong=h, tay='buong', **k)
    def tt(vi, h, t0=None, **p): d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); return d
    def can(ma, nv, goc, xa=1.0, fov=30, lech=-0.05, cao=0, nhin=True):
        s[ma]['may'] = [dict(t=0, vi=dict(nv=nv, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo='dau', lech=[0, lech, 0]), fov=fov)]; s[ma]['cuu_khung'] = False
        if nhin: v = s[ma]['nv'][nv]; h = v['hd'][0]; a = math.radians(h.get('huong', 0) + goc * 0.35); p = h.get('vi') or h['ghe'][::2]; v['nhin'] = [[0, [p[0] + math.sin(a) * 4, 1.4, p[1] + math.cos(a) * 4]]]
    def L2W(p, h, x, y, z): # điểm trước mặt nhân vật: x phải(−)/trái(+), z ra trước
        a = math.radians(h); return [round(p[0] + math.sin(a) * z + math.cos(a) * x, 3), y, round(p[1] + math.cos(a) * z - math.sin(a) * x, 3)]
    SANG = dict(loc='brightness(1.0) saturate(0.95)'); LUA = dict(loai='vat', ten='lo-suoi', vi=[-1.1, 0, 10.7], co=0.6)
    for x in S:
        if x['boicanh'] == 'quan-dao' and x['ma'] != 's02':
            x['hk'] = dict(x.get('hk') or {}, **SANG); x['hu'] = [dict(h) for h in x.get('hu') or [] if h.get('ten') != 'lo-suoi'] + [LUA]
    CAU = lambda tu=-2, **k: [dict(loai='hoa-cau', quanh=['hz', 0.75, 1.6, i * 2.09], tu=tu + 0.1 * i, co=0.9, **k) for i in range(3)]
    def hu(ma, *L, giu=()): s[ma]['hu'] = [h for h in s[ma]['hu'] if h['loai'] in giu or h.get('ten') == 'lo-suoi'] + list(L)
    GIO = dict(handR=[-0.3, 1.2, 0.4], fingR='palm')
    # A–B
    may('s01', (0, [-0.3, 1.5, 12.2], [1.4, 1.75, 9.9], 46), (6, [0.0, 1.5, 11.9], [1.4, 1.75, 9.9], 44)); s['s01']['hk']['loc'] = 'sepia(0.3) brightness(0.95)'
    K = L2W(A, 60, -0.2, 1.18, 0.44)
    hd('s03', 'vl', tt(A, 60, handR=[-0.2, 1.1, 0.4], fingR='palm'), dung(A, 220, t0=2.0, tu_huong=60, xoay=0.6)); hu('s03', dict(loai='phi-kiem-la', duong=[[0, *L2W(A, 60, -0.25, 1.45, 0.55)], [1.9, *L2W(A, 60, -0.25, 1.42, 0.55)], [2.3, *K]], mau=[[0, 'den'], [1.0, 'luc']], run=[[0, 1.0]], co=0.7, den=2.3, tu=0), dict(loai='loe-diem', vi=L2W(A, 60, -0.25, 1.42, 0.55), tu=0.95, mau='vang', co=0.3)); s['s03']['nv']['vl']['cam'] = [c for c in s['s03']['nv']['vl']['cam'] if 'kiem' not in c[0]]
    may('s03', (0, L2W(A, 60, 0.75, 1.5, 1.35), L2W(A, 60, -0.12, 1.42, 0.15), 40))
    may('s04', (0, [-1.35, 1.1, 6.15], [NGA_V[0], 0.8, NGA_V[1]], 46), (1.6, [-1.5, 1.45, 6.1], [NGA_V[0], 1.38, NGA_V[1]], 40), (4, [-1.65, 1.45, 6.1], [NGA_V[0], 1.42, NGA_V[1]], 38))
    can('s05', 'vl', -25, 0.95, 28)
    hd('s06', 'hz', dung(NGA_V, 40), tt(NGA_V, 40, 0.5, handR=[-0.03, 1.12, 0.17], fingR='palm', head=[0.15, 0, 0])); can('s06', 'hz', 20, 1.15, 30, -0.1)
    hu('s07', *CAU(2.5)); hd('s07', 'hz', dict(hd='di', tu=NGA_V, den=V, t0=0, t1=1.8) if False else s['s07']['nv']['hz']['hd'][0], dung(V, 300, t0=1.6), tt(V, 300, 2.3, **GIO)); may('s07', (0, [-1.5, 1.6, 9.9], [V[0] - 0.4, 1.35, V[1]], 46), (4, [-1.25, 1.5, 9.8], [V[0], 1.4, V[1]], 42))
    # C
    hu('s08', *CAU()); may('s08', (0, [1.5, 1.75, 7.9], [-2.0, 1.35, 11.4], 52), (4.6, [1.3, 1.7, 8.1], [-2.0, 1.35, 11.4], 50))
    may('s09', (0, [5.2, 1.5, 12.4], [7.2, 1.35, 9.6], 50), (2.6, [5.0, 1.5, 12.1], [7.1, 1.35, 9.6], 48)); s['s09']['hu'] = [LUA, dict(loai='hoa-cau', vi=[4.9, 1.9, 9.2], tu=-2, co=1.0)]
    can('s10', 'vl', 20, 0.9, 28)
    hd('s11', 'hz', tt(V, 75, **GIO), tt(V, 75, 0.5, handR=[-0.2, 1.3, 0.55], fingR='palm')); hu('s11', *[dict(loai='hoa-cau', vi=[V[0] + 0.5, 1.55 + (i == 1) * 0.25, V[1] - 0.5 + i * 0.5], tu=-2, nem=[0.6 + i * 0.28, *[[5.6, 1.5, 6.9], [6.0, 1.6, 9.4], [5.2, 1.5, 12.0]][i]], co=1.5) for i in range(3)])
    may('s11', (0, [3.4, 1.05, 7.3], [V[0] + 0.3, 1.45, V[1]], 46), (0.9, [3.4, 1.05, 7.3], [V[0] + 0.6, 1.45, V[1]], 46), (1.15, [2.9, 1.65, 7.6], [5.6, 1.3, 9.6], 56), (3.6, [3.1, 1.65, 7.6], [5.8, 1.25, 9.6], 56))
    HYN = [q for q in s['s12']['nv'] if q.startswith('h')]
    hu('s12', *[dict(loai='chay-tan', nv=q, tu=0.25 + 0.13 * abs(i - 4)) for i, q in enumerate(HYN)], dict(loai='chay-tan', nv='th', tu=2.9, to=1.2))
    may('s12', (0, [1.9, 2.55, 11.2], [6.6, 1.1, 8.3], 54), (2.55, [1.6, 2.5, 11.5], [6.6, 1.1, 8.5], 54), (2.551, [-2.4, 1.3, 9.6], [-4.0, 0.7, 7.4], 46), (9, [-2.3, 1.3, 9.8], [-4.0, 0.7, 7.4], 46)); s['s12']['cham'] = None; s['s12'].pop('cham')
    MIENG = L2W(V, 60, 0, 1.42, 0.14)
    hu('s13', *[dict(loai='vat-bay', ten='hat-chau', duong=[[0, *L2W(V, 60, 0.9 - i * 0.2, 1.75 + (i % 2) * 0.14, 0.7)], [1.2 + i * 0.3, *L2W(V, 60, 0.35 - i * 0.2, 1.66 + (i % 2) * 0.1, 0.6)], [1.7 + i * 0.3, *MIENG]], den=1.7 + i * 0.3, co=0.9) for i in range(3)], *[dict(loai='loe-diem', vi=L2W(V, 60, 0.35 - i * 0.2, 1.66 + (i % 2) * 0.1, 0.6), tu=1.0 + i * 0.3, mau='vang', co=0.25) for i in range(3)]); can('s13', 'hz', -25, 1.3, 32, 0.02)
    may('s14', (0, [0.3, 1.6, 8.9], [-2.2, 1.35, 11.6], 42), (3.6, [0.0, 1.55, 9.2], [-2.2, 1.35, 11.6], 40))
    hd('s15', 'hz', dung(V, 60), dung(V, -60, t0=0.4, tu_huong=60, xoay=0.6), tt(V, -60, 1.0, **GIO)); hu('s15', *CAU(0.6)); may('s15', (0, [-1.6, 1.45, 9.9], [V[0], 1.35, V[1]], 42))
    can('s16', 'vl', -25, 0.85, 28)
    for m, g, xa in (('s17', -28, 1.25), ('s19', 25, 1.0), ('s21', -20, 1.25)):
        hd(m, 'hz', tt(V, -80, **GIO) if m != 's21' else tt(V, -80, **GIO)); hu(m, *(CAU(den=0.8) if m == 's21' else CAU())); can(m, 'hz', g, xa, 30)
    hd('s21', 'hz', tt(V, -80, **GIO), dung(V, -80, t0=0.8))
    can('s18', 'vts', -20, 1.35, 32, -0.12)
    # D
    hu('s20', *[dict(loai='loe-diem', vi=[-3.6 + i * 0.5, 1.0, 5.7], tu=0.9 + 0.2 * i, mau='lam', co=0.12) for i in range(5)]); hd('s20', 'vl', dung(A, 220), tt(A, 220, 0.3, handR=[-0.28, 1.35, 0.48], fingR='palm')); may('s20', (0, [1.9, 1.7, 5.6], [-2.2, 1.4, 8.6], 56), (3.6, [1.7, 1.5, 5.2], [-2.8, 1.6, 6.6], 56))
    G = L2W(A, 220, -0.24, 1.42, 0.52)
    hd('s22', 'vl', tt(A, 220, handR=[-0.22, 1.08, 0.4], fingR='palm', head=[0.18, 0, 0])); hu('s22', dict(loai='vat', ten='ngoc-gian', vi=G, rot=[0, math.radians(220), 0], co=1.2), dict(loai='loe-diem', vi=G, tu=0.4, mau='luc', co=0.07)); s['s22']['nv']['vl']['cam'] = [c for c in s['s22']['nv']['vl']['cam'] if c[0] != 'ngoc-gian']; may('s22', (0, L2W(A, 220, 0.5, 1.5, 1.25), L2W(A, 220, -0.08, 1.36, 0.15), 38), (6, L2W(A, 220, 0.45, 1.48, 1.05), L2W(A, 220, -0.1, 1.34, 0.2), 36))
    T = L2W(A, 220, 0, 1.66, 0.2)
    hd('s23', 'vl', dung(A, 220)); hu('s23', dict(loai='vat', ten='ngoc-gian', vi=T, rot=[0, math.radians(220), 0], co=0.7), dict(loai='loe-diem', vi=T, tu=0.6, mau='luc', co=0.05), dict(loai='loe-diem', vi=T, tu=2.0, mau='luc', co=0.06)); s['s23']['nv']['vl']['cam'] = [c for c in s['s23']['nv']['vl']['cam'] if c[0] != 'ngoc-gian']; can('s23', 'vl', -28, 1.15, 30, -0.1)
    M = lambda x: L2W(A, 220, x, 1.578, 0.17)
    hu('s24', *[dict(loai='loe-diem', vi=M(x), tu=1.2 + d, mau="lam", co=0.045) for d in (0, 0.5, 1.0, 1.5, 2.0) for x in (-0.037, 0.037)]); hd('s24', 'vl', dung(A, 220)); can('s24', 'vl', -5, 0.62, 26, -0.03)
    TC = lambda j: [A[0] - 2.6 + j * 0.5, A[1] - 1.4 - (j % 2) * 0.6]
    hu('s25', *[dict(loai='loe-diem', vi=[TC(j)[0] + 0.08, 2.42, TC(j)[1] + 0.1], tu=0.8 + r * 0.7, mau='lam', co=0.16) for j in range(7) for r in range(3)]); s['s25']['nv']['vl'] = dict(ma='vuong-lam-20t-ao-do', hd=[tt(A, 220, handR=[-0.25, 1.35, 0.48], fingR='palm')]) if 'vl' in s['s20']['nv'] else None
    s['s25']['nv']['vl']['ma'] = s['s20']['nv']['vl']['ma']
    may('s25', (0, [-0.7, 1.15, 7.9], [-3.1, 1.75, 5.4], 56), (4.6, [-0.9, 1.1, 7.7], [-3.2, 1.65, 5.4], 54))
    hd('s26', 'hz', dung(V, 240)); can('s26', 'hz', -20, 0.95, 28)
    # E — đỉnh núi: hai người ngồi hai tảng đá cạnh nhau, mặt quay ra +x; VL (0,0) xoay về z+, Trương Hổ (0.25,1.3) xoay về z−; khoai cầm tay
    PV, PH, HV, HH = [0, 0.45, 0], [0.25, 0.42, 1.3], 62, 118
    def ngoi(p, h, t0=None, **q): d = dict(hd='ngoi', ghe=p, huong=h, tay='dui'); d.update(dict(p=q) if q else {}); d.update({'t0': t0} if t0 is not None else {}); return d
    KH = [['khoai', 'rightHand', dict(pos=[0, 0.02, 0.05], scale=1.15)]]
    CAMK = dict(handR=[-0.2, 0.64, 0.28], fingR='cam'); CAMK_H = dict(handR=[-0.2, 0.64, 0.28], fingR='cam')
    for x in S:
        if x['boicanh'] != 'dinh-nui': continue
        m = x['ma']; so = int(m[1:3]); x['gio'] = 'rang-dong' if so <= 36 else 'sang'; x['bc'] = dict(r=4.5, dep=True); x['hu'] = []
        if so < 31: continue
        v, h = x['nv'].get('vl'), x['nv'].get('hz'); co = so < 47
        if v: v['hd'] = [ngoi(PV, HV, **CAMK) if co else ngoi(PV, HV)]; v['cam'] = [c for c in v['cam'] if c[0] != 'khoai'] + (KH if co else [])
        if h: h['hd'] = [ngoi(PH, HH, **CAMK_H) if co else ngoi(PH, HH)]; h['cam'] = KH if co else []
    hd('s29', 'hz', dict(hd='dung-kiem', duong=[[0, -6, 6, -3], [1.3, 0.4, 0, 1.6]], lech=60), tt([0.4, 1.6], 95, 1.3, spine=[0.3, 0, 0], handR=[-0.14, 1.0, 0.3], fingR='palm')); hd('s29', 'vl', dict(hd='dung-kiem', duong=[[0, -7, 8, -5], [0.6, -7, 8, -5], [2.2, -0.1, 0, 0.4]], lech=60), dung([-0.1, 0.4], 75, t0=2.2)); may('s29', (0, [4.1, 1.5, 1.4], [0.1, 1.5, 0.9], 50), (3.6, [3.7, 1.4, 1.3], [0.1, 1.15, 0.9], 48))
    s['s30']['nv']['hz'].update(hd=[dung([0.5, 1.5], 118), ngoi(PH, HH, 0.9, **CAMK_H), ngoi(PH, HH, 1.9, handR=[-0.2, 0.78, 0.44], fingR='palm')], cam=KH); s['s30']['nv']['vl']['hd'] = [dung([-0.1, 0.1], 62)]; may('s30', (0, [2.6, 1.5, 1.9], [0.25, 1.1, 1.0], 42), (4, [2.1, 1.3, 1.7], [0.25, 1.05, 1.0], 40))
    KV = L2W(PV[::2], HV, -0.2, 0.68, 0.32); may('s31', (0, L2W(PV[::2], HV, 0.75, 1.3, 1.25), L2W(PV[::2], HV, -0.06, 0.98, 0.15), 40), (6, L2W(PV[::2], HV, 0.65, 1.25, 1.0), L2W(PV[::2], HV, -0.08, 0.92, 0.18), 40)); s['s31']['hu'] = [dict(loai='khoi', vi=[KV[0], KV[1] + 0.05, KV[2]], cao=0.4, n=8, co=0.025, a=0.35)]
    for m, g, xa, f in (('s32', -30, 1.25, 32), ('s33', 22, 1.0, 30), ('s34', -18, 1.2, 32), ('s35', 20, 0.9, 28), ('s37', -28, 1.3, 32), ('s39', 24, 1.05, 30), ('s40', -18, 0.9, 28), ('s42', -28, 1.25, 32), ('s44', 22, 1.1, 30), ('s46', -22, 1.1, 30), ('s47', -25, 1.3, 32), ('s49', 20, 1.0, 30)): can(m, 'hz', g, xa, f, -0.08)
    for m, g, xa, f in (('s36', 25, 0.95, 28), ('s38', 28, 1.0, 30), ('s43', -18, 0.85, 28), ('s45', 24, 0.95, 28), ('s48', -20, 1.0, 30)): can(m, 'vl', g, xa, f, -0.08)
    hd('s46', 'hz', ngoi(PH, HH, **CAMK_H), ngoi(PH, HH, 0.8, handR=[-0.12, 0.8, 0.26], fingR='cam', head=[-0.08, 0, 0])); hd('s48', 'vl', ngoi(PV, HV, handR=[-0.12, 0.72, 0.24], fingR='cam'))
    may('s41', (0, [3.0, 1.35, 1.9], [0.1, 0.95, 0.65], 40), (4, [2.7, 1.3, 0.4], [0.1, 0.95, 0.65], 40)); may('s50', (0, [2.6, 1.25, 0.2], [0.1, 0.98, 0.65], 42), (6, [3.6, 1.6, 0.9], [0.0, 1.05, 0.65], 42))
    import luot_may; luot_may.luot(S)
    # người đứng trùng thùng xe → bị nâng lên mặt xe, trông lơ lửng
    CHO = {(-2.4, 12.9): [-0.9, 12.5], (-3.6, 12.3): [-3.4, 11.3]}
    for m in ('s08', 's14', 's18', 's20'):
        for d in s[m]['nv'].values():
            for h in d['hd']:
                if len(h.get('vi', [])) == 2 and tuple(h['vi']) in CHO: h['vi'] = list(CHO[tuple(h['vi'])])
                if 'duong' in h and (h['duong'][0][1], h['duong'][0][3]) in CHO: q = h['duong'][0]; c = CHO[(q[1], q[3])]; h['duong'][0] = [q[0], c[0], q[2], c[1]]
    for m in ('s20', 's25', 's27'): s[m]['bc'] = dict(s[m]['bc'], bo_xe=[6, 7])
    s['s34b']['hk']['loc'] = 'brightness(1.1) saturate(0.5)'; s['s42b']['hk']['loc'] = 'brightness(1.2) saturate(0.45)'
    DAP = {'t1': [-5.2, 5.1], 't2': [-5.7, 5.9]}  # đáp xa ống kính, không che Vương Lâm
    for m in ('s20', 's25', 's27'):
        for k, c in DAP.items():
            for h in s[m]['nv'][k]['hd']:
                if h.get('vi') and h['vi'][1] < 6: h['vi'] = list(c)
                if 'duong' in h:
                    for q in h['duong'][1:]: q[1], q[3] = c
    # v3 (rà vòng 09): thoại dài trên đỉnh núi -> cắt ở chỗ ngừng lời, xen toàn cảnh hai người và phản ứng người nghe
    import json, os; G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'giong.json')))
    def M(n, goc, xa=1.15, fov=32, cao=0, lech=-0.08): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def ngat(m, t):
        l = G[m]['thoai'][0]; e = l['env']; b = l['dur'] / len(e); i = min(range(len(e)), key=lambda i: sum(e[max(0, i - 1):i + 2]) * 1.2 + abs(l['at'] + i * b - t) * 0.5); return round(l['at'] + i * b, 2)
    def ke(m, *L): d = G[m]['dai']; n = len(L); s[m]['may'] = [dict(x, t=0 if i == 0 else ngat(m, d * i / n)) for i, x in enumerate(L)]; s[m]['cuu_khung'] = False; s[m]['phu_thoai'] = False
    HAI = dict(vi=[3.2, 1.35, 1.5], nhin=[0.1, 0.9, 0.65], fov=40, den=dict(vi=[2.8, 1.3, 0.7], nhin=[0.1, 0.9, 0.65], fov=40))
    RONG = dict(vi=[5.4, 2.1, -1.6], nhin=[0, 0.95, 0.7], fov=40, den=dict(vi=[4.9, 2.0, -0.7], nhin=[0, 0.95, 0.7], fov=40))
    ke('s37', M('hz', -28, 1.3), HAI, M('hz', 24, 1.15)); ke('s39', M('hz', 20, 1.2), RONG, M('hz', -24, 1.15))
    ke('s42', M('hz', -28, 1.25), RONG, M('hz', 22, 1.15), M('vl', -22, 1.2), HAI); ke('s44', M('hz', 22, 1.1), M('vl', -22, 1.2), HAI)
    ke('s47', M('hz', 22, 1.2), HAI, M('hz', -26, 1.15), RONG)
