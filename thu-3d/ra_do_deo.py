# Rà cầm nắm + đồ đeo các tập đã có bản nét → xuat/RENDER-LAI-DO-DEO.md (phim-my-thuat). Chạy: python ra_do_deo.py 1-36 47
import json, glob, re, sys, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
def keys(js, ten):
    src = open(os.path.join(HERE, 'engine', js), encoding='utf-8').read(); i = src.index(ten); j = src.index('};', i)
    return set(re.findall(r"'([a-z0-9-]+)'\s*:|\b([a-z]+[a-z0-9]*)\s*:\s*\{", src[i:j])) and {a or b for a, b in re.findall(r"'([a-z0-9-]+)'\s*:|\b([a-z][a-z0-9]*)\s*:\s*\{", src[i:j])}
GRIP = keys('camnam.js', 'export const GRIP'); DEO = keys('deo.js', 'export const DO_DEO')
NANG = {a for a in re.findall(r"'?([a-z0-9-]+)'?\s*:\s*[0-9.]+", open(os.path.join(HERE, 'engine', 'camnam.js'), encoding='utf-8').read().split('export const NANG')[1].split('};')[0])}
tap = []
for a in sys.argv[1:] or ['1-36', '47']:
    x = a.split('-'); tap += list(range(int(x[0]), int(x[-1]) + 1))
R = collections.defaultdict(lambda: collections.defaultdict(list)); thieu = collections.Counter()
for n in tap:
    for f in sorted(glob.glob(os.path.join(HERE, 'shot', 'tap-%02d' % n, 's*.json'))):
        try: S = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        s = os.path.basename(f)[:-5]
        for id, d in (S.get('nv') or {}).items():
            for c in d.get('cam') or []:
                if not isinstance(c, list) or not c: continue
                ten, bo, o = c[0], (c[1] if len(c) > 1 and c[1] else 'rightHand'), (c[2] if len(c) > 2 and isinstance(c[2], dict) else {})
                if 'Hand' not in bo:
                    if ten in DEO and not o.get('cu'): R[n]['A'].append(f'{s}:{id}:{ten}')
                else:
                    if ten in NANG: R[n]['B'].append(f'{s}:{id}:{ten}')
                    if ten not in GRIP: R[n]['C'].append(f'{s}:{id}:{ten}'); thieu[ten] += 1
                    if o.get('tu') is not None and o.get('tu', 0) > 0.2: R[n]['D'].append(f'{s}:{id}:{ten}@{o["tu"]}')
out = ['# RENDER LẠI VÌ CẦM NẮM + ĐỒ ĐEO (phim-my-thuat, 02/01/2027 — thang v2 mốc 4)', '',
       'Sinh bằng `python thu-3d/ra_do_deo.py 1-36 47` (các tập đã có bản nét). Engine đã sửa tự động cho A, B; C, D cần phim-3d sửa shot.', '',
       '- **A** đồ đeo chuyển sang hệ đeo mới (deo.js: đúng điểm giải phẫu, sát mặt áo, lắc theo người, ngồi theo đùi) → **render lại**',
       '- **B** cầm đồ nặng (tay chùng, thân nghiêng, tay kia đỡ) → **render lại**',
       '- **C** đồ cầm tay chưa có điểm cầm chuẩn (GRIP) → phim-my-thuat thêm GRIP rồi render lại',
       '- **D** đồ tự hiện trong tay giữa shot ("tu") → phim-3d đổi sang `"rut"` (tay với lấy từ chỗ đeo/ nơi để) nếu hợp cảnh', '',
       '| Tập | A đồ đeo | B đồ nặng | C thiếu GRIP | D hiện đột ngột | shot cần render lại (A+B) |', '|---|---|---|---|---|---|']
tong = 0
for n in tap:
    r = R.get(n, {}); sh = sorted({x.split(':')[0] for k in 'AB' for x in r.get(k, [])}); tong += len(sh)
    out.append(f"| {n} | {len(r.get('A', []))} | {len(r.get('B', []))} | {len(r.get('C', []))} | {len(r.get('D', []))} | {' '.join(sh) if sh else '—'} |")
out += ['', f'**Tổng shot render lại vì A+B: {tong}.**', '', '## C — đồ cầm chưa có GRIP (số lần)', ', '.join(f'{k} ({v})' for k, v in thieu.most_common()) or '—', '', '## D — chi tiết', '']
for n in tap:
    if R.get(n, {}).get('D'): out.append(f"- Tập {n}: " + ', '.join(R[n]['D']))
open(os.path.join(HERE, '..', 'xuat', 'RENDER-LAI-DO-DEO.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('tong', tong, 'thieu GRIP', len(thieu))
