# Lập xuat/CHO-NHAN-VAT.md: shot nào đang dùng nhân vật tạm (chưa có .vrm của Mac) — từ khung-tap-NN/*.tam sau khi render,
# và từ mã nhân vật trong shot/tap-NN/*.json so với thu-3d/nhan-vat/*.vrm (cho tập chưa render).
#   python cho_nhan_vat.py
import os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
co = {os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(HERE, 'nhan-vat', '*.vrm'))}
dong = ['# Shot đang dùng nhân vật tạm (chờ .vrm của Mac)', '', 'Khi Mac push .vrm mới: `cd thu-3d && node dung_tap.mjs tap-NN --chi <các shot> --lai --ghep` rồi gửi lại tập.', '',
        'Nhân vật đã có .vrm: ' + ', '.join(sorted(co)), '']
thieu_all = set()
for sd in sorted(glob.glob(os.path.join(HERE, 'shot', 'tap-*'))):
    tap = os.path.basename(sd); T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8'))
    rows = []
    for ma in T['shots']:
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8'))
        can = sorted({d.get('ma', k) for k, d in (S.get('nv') or {}).items()})
        MUON = {'lu-tung': 'thanh-nien-kiem-linh-cac (nhuộm tím)', 'trieu-long': 'truong-su-huynh-ao-den', 'ly-son': 'de-tu-huyen-dao-nam', 'au-duong-su-muoi': 'de-tu-huyen-dao-nu', 'beo-kiem-linh-cac': 'truong-ho (nhuộm trắng)', 'dao-hu': 'ly-truong-lao', 'tong-su-thuc': 'tam-to', 'lieu-mi': 'de-tu-huyen-dao-nu', 'nam-thuy-linh-can': 'de-tu-huyen-dao-nam', 'vuong-lam-20t-ao-do': 'vuong-lam-15t-ao-do (phóng to)', 'vuong-trac-21t': 'vuong-trac-ao-do (phóng to)', 'truong-cuong': 'thanh-nien-kiem-linh-cac (nhuộm áo tím)', 'ton-dai-tru': 'ly-truong-lao', 'bach-y-de-tu': 'thanh-nien-kiem-linh-cac', 'tu-su-muoi': 'thieu-nu-linh-can', 'chu-su-ty': 'nu-de-tu', 'mat-ngua': 'de-tu-hnp', 'thay-do': 'ngu-thuc', 'dan-lang-3': 'dan-lang-1', 'dan-lang-4': 'dan-lang-2', 'thi-sinh-1': 'dan-lang-1', 'thi-sinh-2': 'dan-lang-2', 'thi-sinh-3': 'dan-lang-2', 'thi-sinh-4': 'dan-lang-1', 'ky-danh-de-tu': 'truong-ho', 'nu-quyen-1': 'nu-quyen', 'nu-quyen-2': 'nu-quyen', 'nu-quyen-3': 'nu-quyen', 'tam-thuc': 'dan-lang-1', 'chu-sau': 'dan-lang-1', 'nu-de-tu': 'de-tu-hnp', 'thanh-nien-kiem-linh-cac': 'de-tu-hnp', 'hoang-y-de-tu': 'hoang-thu-lang'}
        thieu = [c for c in can if c not in co and MUON.get(c) not in co]
        tf = os.path.join(HERE, 'khung-' + tap, ma + '.tam')
        da_render_tam = open(tf, encoding='utf8').read().replace('"', '').split(',') if os.path.exists(tf) else None
        render_lai = da_render_tam is not None and any((c in co or MUON.get(c) in co) for c in da_render_tam if c)
        if thieu or render_lai: rows.append(f'| {ma} | {", ".join(thieu) or "—"} | {"**cần render lại** (đã có .vrm)" if render_lai else ""} |')
        thieu_all.update(thieu)
    if rows: dong += [f'## {tap}', '| shot | nhân vật tạm | ghi chú |', '|---|---|---|'] + rows + ['']
dong += ['## Mã nhân vật còn thiếu .vrm', ', '.join(sorted(thieu_all)) or '(không)']
os.makedirs(os.path.join(HERE, '..', 'xuat'), exist_ok=True)
open(os.path.join(HERE, '..', 'xuat', 'CHO-NHAN-VAT.md'), 'w', encoding='utf8').write('\n'.join(dong) + '\n')
print('\n'.join(dong[-2:]))
