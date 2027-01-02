# Tập 52 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Lỗi chính của nháp đầu: Vương Đào và em gái đứng SÁT cánh cổng son (cánh ở x 0,5–1,2 · z 7–8,4) → cận nào cũng bị mảng đỏ che; máy ở chợ nằm dưới mái bạt.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
def mac(S):
    s = {x['ma']: x for x in S}; G = json.load(open(os.path.join(D, 'giong.json')))
    for x in S: x.setdefault('hk', {})
    def canh(v, n, fov=48, v2=None, n2=None):
        d = dict(vi=v, nhin=n, fov=fov)
        if v2: d['den'] = dict(vi=v2, nhin=n2 or n, fov=fov)
        return d
    def cat(ma, *L): s[ma]['may'] = [dict(d, t=t) for t, d in L]; s[ma]['cuu_khung'] = False; s[ma]['phu_thoai'] = False
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    def ngat(ma, t):
        best, bt = 9, t
        for l in G[ma].get('thoai', []):
            e = l['env']
            for i in range(2, len(e) - 2):
                T = l['at'] + i / 24
                if abs(T - t) < 1.1:
                    v = (e[i - 1] + e[i] + e[i + 1]) / 3 + 0.12 * abs(T - t)
                    if v < best: best, bt = v, T
        return round(bt, 2)
    def ke(ma, *goc): dai = G[ma]['dai']; n = len(goc); cat(ma, *[(0 if i == 0 else ngat(ma, dai * i / n), g) for i, g in enumerate(goc)])

    # CHỖ ĐỨNG trước cổng: hai anh em ra hẳn bậc thềm, quay về phía khách
    CHO = {('vd', 0.6, 8.6): ([0.35, 9.7], -68), ('em', 1.4, 8.2): ([1.45, 9.25], -62), ('em', 1.0, 8.0): ([1.15, 9.1], -62)}
    for x in S:
        if x['boicanh'] != 'dai-trach': continue
        for n, v in (x.get('nv') or {}).items():
            for h in v['hd']:
                for k in ('vi', 'den', 'tu'):
                    p = h.get(k)
                    if isinstance(p, list) and len(p) == 2 and (n, p[0], p[1]) in CHO:
                        moi, hg = CHO[(n, p[0], p[1])]; h[k] = list(moi)
                        if h.get('huong') == 180: h['huong'] = hg if 'vt' in x['nv'] else 20
        for h in x.get('hu') or []:
            if h.get('ten') == 'bat': h['vi'] = [1.5, 0.05, 9.9]   # bát nước mơ rơi chỗ cô em vừa đứng
    em = s['s14']['nv']['em']['hd']; em[0].update(tu=[0, 3.5], den=[0, 8.6], t0=0, t1=2.8); em.insert(1, dict(hd='di', tu=[0, 8.6], den=[1.45, 9.25], t0=2.8, t1=3.6))
    DOI = canh([0.2, 1.55, 13.0], [0.8, 1.15, 9.4], 36)

    # CHỢ: máy ra khỏi mái bạt
    ke('s01', M('dh', -25, 0.8, 28), NG('dh', 35, 1.9, 40))
    ke('s03', M('dh', -30, 0.8, 28), NG('dh', 30, 1.8, 38), M('dh', -12, 1.1, 30))
    cat('s05', (0, canh([-2.6, 1.5, 3.5], [0.0, 1.7, 1.2], 50, [-2.2, 1.5, 3.3])))
    cat('s07', (0, canh([3.0, 1.6, 2.5], [-0.1, 1.7, 1.0], 52)), (ngat('s07', 2.6), M('km', 30, 1.1, 32)))
    cat('s10', (0, canh([3.5, 1.5, 2.6], [0.1, 1.35, 0.4], 50, [3.0, 1.5, 2.3])))
    # CỔNG ĐẠI TRẠCH
    cat('s14', (0, canh([1.9, 1.6, 12.6], [0.4, 1.25, 6], 46, [1.6, 1.5, 12.3], [0.9, 1.2, 8.8])))
    ke('s16', canh([0.85, 1.4, 10.75], [1.45, 1.32, 9.25], 32), DOI)
    cat('s22', (0, DOI), (1.5, M('em', 25, 1.0, 32, -0.1)))
    ke('s33', M('km', -30, 0.95, 30), NG('km', 42, 2.0, 42))
    cat('s35', (0, M('dh', 28, 0.9, 29)))
    dh = s['s38']['nv']['dh']['hd']; dh[1:] = [dict(hd='di', tu=[2.2, 10.8], den=[0, 9.0], t0=1.5, t1=2.7), dict(hd='di', tu=[0, 9.0], den=[0, 6.6], t0=2.7, t1=4.0)]
    cat('s38', (0, M('dh', 28, 0.9, 29)), (1.9, canh([-1.1, 1.3, 2.6], [0.1, 1.45, 8], 44)))
    cat('s42', (0, canh([2.3, 0.7, 11.0], [1.45, 0.1, 9.8], 40)), (1.7, canh([1.5, 1.5, 12.0], [-1.8, 1.4, 9.5], 32, [1.1, 1.5, 11.7])))
    # engine diễn xuất quay đầu người nghe về người nói → máy phải đứng phía người ấy nhìn
    cat('s32', (0, canh([0.9, 1.35, 12.2], [-1.45, 1.15, 10.4], 34)))
    cat('s36', (0, M('vt', 42, 0.9, 30)))
    cat('s41', (0, M('vl', 38, 1.05, 32)))
    cat('s59', (0, M('vt', 22, 1.15, 32, -0.1, -0.35)))
    # RỪNG, SÂN, PHẾ TÍCH
    ke('s40', M('vl', -28, 1.6, 36, -0.2), M('vl', 24, 1.0, 30), NG('vl', -45, 2.4, 42))
    cat('s56', (0, canh([-1.6, 1.0, 4.9], [-2.6, 0.8, 3.9], 40)), (3.5, M('vh', -25, 1.2, 34, -0.08)))
    cat('s65', (0, M('x5', 32, 1.15, 32)))
    for n, v in s['s76']['nv'].items():
        if n != 'km':
            for h in v['hd']:
                if isinstance(h.get('vi'), list) and abs(h['vi'][0]) < 50: h['vi'] = [h['vi'][0] + 0.9, h['vi'][1] + 0.3]
    T = round(G['s76']['dai'] - 1.3, 2)   # giọng dài 10,8 s: hai người đi mất ở cuối câu, không phải ở 4,8 s
    for v in s['s76']['nv'].values(): v['hd'][-1]['t0'] = T
    for h in s['s76']['hu']:
        if h['loai'] == 'loe-diem': h['tu'] = T
    cat('s76', (0, M('km', -25, 0.9, 30)), (ngat('s76', 3.4), canh([3.0, 1.35, -3.2], [3.0, 1.25, 0.7], 44, [3.0, 1.35, -2.8])))
    cat('s79', (0, canh([2.4, 1.6, 11.4], [0.1, 1.6, 5.5], 46, [2.0, 1.6, 10.8])))
    cat('s88', (0, canh([6.5, 2.2, 3.6], [4, 0.8, -1], 50, [7.2, 3.2, 5.2])))
