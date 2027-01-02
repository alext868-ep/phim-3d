# Tập 51 — Mac dàn cảnh 02/01/2027 (_viet.py gọi sau cùng). Lỗi chính của nháp đầu: VL và ba hậu kỳ đứng lẫn trong hàng người cõng quan tài → cận nào cũng bị quan tài che kín.
import json, math, os
D = os.path.dirname(os.path.abspath(__file__))
def mac(S):
    s = {x['ma']: x for x in S}; G = json.load(open(os.path.join(D, 'giong.json')))
    def dung(vi, h, **k): return dict(dict(hd='dung', vi=vi, huong=h, tay='buong'), **k)
    def di(a, b, t0, t1, **k): return dict(hd='di', tu=a, den=b, t0=t0, t1=t1, **k)
    def tt(vi, h, t0=None, cao=None, **p):
        d = dict(hd='tu-the', vi=vi, huong=h, p=p); d.update({'t0': t0} if t0 is not None else {}); d.update({'cao': cao} if cao is not None else {}); return d
    def canh(v, n, fov=48, v2=None, n2=None):
        d = dict(vi=v, nhin=n, fov=fov)
        if v2: d['den'] = dict(vi=v2, nhin=n2 or n, fov=fov)
        return d
    def cat(ma, *L): s[ma]['may'] = [dict(d, t=t) for t, d in L]; s[ma]['cuu_khung'] = False; s[ma]['phu_thoai'] = False
    def hu(ma, *L): s[ma]['hu'] = list(L)
    def nv(ma, **k): s[ma]['nv'] = k
    def loe(vi, tu, mau='lam2', co=0.3): return dict(loai='loe-diem', vi=vi, tu=tu, mau=mau, co=co)
    def M(n, goc, xa=1.05, fov=31, lech=-0.06, cao=0): return dict(vi=dict(nv=n, bo='dau', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='dau', lech=[0, lech, 0]), fov=fov)
    def NG(n, goc, xa=2.3, fov=42, cao=0.1, lech=-0.12): return dict(vi=dict(nv=n, bo='nguc', goc=goc, xa=xa, cao=cao), nhin=dict(nv=n, bo='nguc', lech=[0, lech, 0]), fov=fov)
    def ngat(ma, t):  # mốc cắt rơi vào chỗ lặng của câu nói gần t nhất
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
    LO = lambda vi, co=0.9, to=0.5, sang=4: dict(loai='vat', ten='lo-suoi', vi=vi, co=co, to=to, sang=sang)
    RUNG = lambda ma, t, d=0.3, m=0.4: s[ma]['hk'].update(rung=[[t, d]], rung_manh=m)
    for x in S: x.setdefault('hk', {}); x.setdefault('hu', []); pass

    # CHỖ ĐỨNG: VL + ba hậu kỳ ra hàng trước, không lẫn vào hàng quan tài. [x, z] và [t?, x, y, z]
    HANG_ = {(4.4, 2.6): (5.7, 1.5), (1.9, 2.0): (1.1, 1.0), (3.1, 2.9): (3.3, 1.0), (-4.2, 2.9): (-3.6, 1.1)}
    RUNG_ = {(2.0, -0.6): (-0.9, -0.9), (0.4, -0.5): (-2.0, -0.9)}
    def doi(o, B):
        if isinstance(o, dict): return {k: doi(v, B) for k, v in o.items()}
        if isinstance(o, list):
            if o and all(isinstance(v, (int, float)) for v in o):
                n = len(o); x, z = (o[0], o[-1]) if n in (2, 3) else (o[1], o[3]) if n == 4 else (None, None)
                if x is not None:
                    for (a, b), (c, d) in B.items():
                        if abs(x - a) < 0.25 and abs(z - b) < 0.36 and (n > 2 or (abs(x - a) < 0.01 and abs(z - b) < 0.01)):
                            o = list(o); i, j = (1, 3) if n == 4 else (0, n - 1); o[i] = round(x - a + c, 3); o[j] = round(z - b + d, 3); break
                return o
            return [doi(v, B) for v in o]
        return o
    for x in S:
        so = int(''.join(c for c in x['ma'] if c.isdigit()))
        for k in ('nv', 'hu'):
            if 20 <= so <= 37: x[k] = doi(x[k], HANG_)
            elif 42 <= so <= 60: x[k] = doi(x[k], RUNG_)
    VL, H1, H2, DTR = [5.7, 1.5], [1.1, 1.0], [3.3, 1.0], [-3.6, 1.1]
    # ĐỘNG 36
    cat('s22', (0, canh([6.9, 1.6, 2.1], [6, 1.45, 4], 32)))
    ke('s23', M('vl', 32, 1.0), NG('vl', 48, 2.0, 40), M('vl', 42, 0.95, 30))
    ke('s24', canh([2.4, 1.7, -2.6], [1.6, 1.35, 1.6], 50), M('h1', -24), M('h2', 24), M('dtr', -22), M('vl', 26, 0.85, 28))
    ke('s26', NG('dt', -20, 2.2, 40), M('dt', 24), canh([4.5, 2.6, -5.5], [-0.4, 2.7, 0.6], 54), M('dt', -28), M('dtr', 24))
    ke('s28', canh([3, 2.6, -4.5], [-1, 2.6, 0], 56), M('dt', -24), M('dtr', -26), M('dt', 26))
    cat('s30', (0, M('vl', 26, 0.95, 30)))
    cat('s31', (0, M('vl', -26, 1.05, 32)), (2.6, NG('vl', -34, 1.7, 38)))
    ke('s33', M('dt', -25, 0.95, 30), M('vl', 24), NG('dt', 26, 2.1, 42), canh([7.6, 2.2, -2.6], [1.5, 2.9, -0.4], 54), M('dt', 20))
    cat('s36', (0, M('vl', 34, 1.0)), (2.0, M('h1', -26)))
    # QUYẾT MINH CỐC
    cat('s41', (0, canh([0, 8, 16], [0, 1, -6], 62, [1.5, 7, 13])))
    cat('s43', (0, canh([3.5, 2.3, -5.6], [-1.6, 1.5, 0.2], 56)))
    cat('s44', (0, canh([-0.4, 1.6, -4.2], [-0.4, 1.3, 0], 50)))
    cat('s46', (0, canh([5, 1.3, -2.6], [1, 0.9, 0.6], 56)), (round(G['s46']['dai'] * 0.5, 2), M('vl', 26)))
    cat('s47', (0, canh([1.7, 1.5, -2.3], [0.9, 1.3, 0], 42)))
    cat('s48', (0, canh([2.6, 1.9, -4.0], [0.5, 0.95, -0.1], 42)))
    cat('s49', (0, canh([1.9, 1.5, -2.1], [2.7, 1.15, 0.5], 50)))
    cat('s50', (0, canh([3.4, 2.2, -4.6], [-0.4, 1.1, 0], 54)))
    cat('s51', (0, canh([4.5, 2.2, -5.0], [-1.6, 1.3, 0.2], 58)))
    # THI KHÔI: quan tài ở SAU lưng chủ (z + 0,6) → bụi vỡ nắp + xác khô từ phía sau nhảy qua đầu chủ ra trước
    hq = [[-3 + i * 0.7, 1.2 + (i % 3) * 0.7] for i in range(12)]
    for ma in ('s54', 's59'):
        for h in s[ma]['hu']:
            if h['loai'] in ('bui-no', 'va-cham'): h['vi'] = [h['vi'][0], 1.3, round(h['vi'][2] + 1.25, 3)]
    for i in range(1, 8):
        t, (x, z) = round(0.3 + i * 0.35, 2), hq[i]
        s['s59']['nv'][f'k{i}']['hd'][1].update(duong=[[t, x, 0.9, z + 0.6], [t + 0.45, x, 2.0, z], [t + 0.85, x, 0, z - 0.65]], lech=0)
    s['s54']['nv']['k0']['hd'][1].update(vi=[-3.75, 1.9], huong=200)
    cat('s54', (0, canh([-6.0, 1.6, 0.2], [-3.3, 1.25, 1.6], 42)))
    cat('s59', (0, canh([-0.5, 2.3, -4.6], [0, 1.3, 1.4], 58)))
    ke('s61', M('vl', 24), NG('vl', -26), M('vl', -24))
    # NGOÀI RỪNG
    cat('s65', (0, canh([-1.6, 1.5, 6.2], [-1.0, 1.2, 2], 56)))
    s['s68']['nv']['tn']['hd'][1]['p']['handR'] = [-0.25, 1.2, 0.5]; cat('s68', (0, M('tn', 28)))
    s['s69']['nv']['vl']['hd'] = [dung([-3.2, 2.2], 90)]; cat('s69', (0, M('vl', -28)), (2.0, M('vl', 26, 0.85, 28)))
    cat('s70', (0, canh([-1.4, 1.6, 5.6], [-1.4, 1.3, 2], 56)), (1.9, M('tn', 26)))
    cat('s71', (0, canh([-7.6, 1.55, 4.6], [-5.0, 1.3, 2.6], 44)))
    cat('s73', (0, canh([0.7, 1.65, 4.1], [1.25, 1.45, 1.5], 40)))
    cat('s74', (0, canh([0.2, 1.7, 4.3], [0.9, 1.6, 1.5], 46)))
    # TRẤN BIÊN THUỲ
    cat('s80', (0, NG('km', -24, 1.9)), (2.0, M('km', 22)))
    ke('s83', M('dh', -25), NG('dh', 28, 2.0), M('km', 22), M('dh', 26, 0.9, 29))
    ke('s84', M('km', -22), canh([0, 1.6, -1.7], [0, 1.35, 1.6], 46), M('km', 24, 0.9, 29))
    # Cảnh đông người cõng quan tài: góc máy đánh tự chèn đâm vào quan tài → giữ góc viết tay
    for ma in ('s47', 's48', 's49', 's50', 's51', 's54', 's56', 's57', 's58', 's59'): s[ma].update(may_danh=False, tran_tu_dong=False)
    for x in S:  # ngoài rừng: nền đen kịt → trời sương, cùng nơi với bãi Quyết Minh cốc
        if 63 <= int(''.join(c for c in x['ma'] if c.isdigit())) <= 78: x['gio'] = 'sang-suong'
    for ma in ('s79', 's80', 's81', 's82', 's83', 's84'): s[ma].update(boicanh='tran-vuong', bc=dict(bien=True))  # trấn biên thuỳ phía bắc (kiến trúc lượt 5)
