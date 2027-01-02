# Rà tĩnh tay "cương thi" trong shot đã viết (phim-canh-danh 03/01/2027): đích tay gần ngang vai + duỗi gần hết tầm, giữ > 1 s.
# Cùng công thức nguyCo() ở engine/anquyet.js. Chạy: python shot/soat_tay.py [tap-24 tap-39 …]  (không ghi = mọi tập)
import json, os, sys, glob, math
D = os.path.dirname(os.path.abspath(__file__))
VAI = {'R': (-0.12, 1.12, 0.0), 'L': (0.12, 1.12, 0.0)}; TAM = 0.37  # đo trên mẫu thật (như engine/anquyet.js)
TAY = {'chi_cu': None}  # preset engine đã sửa ('chi'); tư thế trong shot mới là nguồn chính
cl = lambda x: max(0.0, min(1.0, x))
def nguy(h, s, p=None):  # p: tư thế — drop/ spine hạ vai (như vaiThat() ở engine)
    if not isinstance(h, list) or len(h) < 3: return 0
    p = p or {}; vai = list(VAI[s]); vai[1] -= (p.get('drop') or 0) + 0.45 * (1 - math.cos(((p.get('spine') or [0])[0]) or 0))
    v = [h[i] - vai[i] for i in range(3)]; L = math.sqrt(sum(x * x for x in v)) or 1e-3
    return (1 - cl((abs(v[1]) / L - 0.26) / 0.2)) * cl((L / TAM - 0.78) / 0.14) * cl((max(v[2], abs(v[0]) * 0.9) / L - 0.55) / 0.2)
def soat(tap):
    d = os.path.join(D, tap); G = {}
    try: G = json.load(open(os.path.join(d, 'giong.json'), encoding='utf8'))
    except Exception: pass
    out = []
    for f in sorted(glob.glob(os.path.join(d, 's*.json'))):
        try: S = json.load(open(f, encoding='utf8'))
        except Exception: continue
        dai = G.get(S.get('ma'), {}).get('dai', S.get('dai', 4))
        for id, nv in (S.get('nv') or {}).items():
            L = nv.get('hd') or []
            for i, h in enumerate(L):
                t0 = h.get('t0', 0) or 0; t1 = (L[i + 1].get('t0', dai) if i + 1 < len(L) else dai) or dai; p = h.get('p') or {}
                for s, k in (('R', 'handR'), ('L', 'handL')):
                    r = nguy(p.get(k), s, p)
                    if r > 0.5 and t1 - t0 > 1.0: out.append((S['ma'], id, s, round(t1 - t0, 1), p.get(k)))
    return out
if __name__ == '__main__':
    taps = sys.argv[1:] or sorted(x for x in os.listdir(D) if x.startswith('tap-'))
    tong = {}
    for t in taps:
        r = soat(t)
        if r: tong[t] = r; print(t, len(r), 'tay', '·', ' '.join(sorted({x[0] for x in r})))
    print('TỔNG', sum(len(v) for v in tong.values()), 'tay ở', sum(len({x[0] for x in v}) for v in tong.values()), 'shot,', len(tong), 'tập')
