# Tải THƯ VIỆN TIẾNG THU THẬT CC0 vào thu-3d/am/kho/ (đã .gitignore) theo am/kho_nguon.json — chỉ dùng thư viện chuẩn Python.
#   python3 thu-3d/am/tai_am.py            (Mac chạy trên máy thật; máy chủ chỉ thử)
# Mỗi nguồn: {"id", "ten", "trang", "giay_phep": "CC0", "tac_gia", "tai": url, "chon": [{"mau": "<mẫu tên tệp trong gói>", "vao": "<thư mục kho>"}]}
# Chỉ giải nén tệp âm thanh khớp "mau" (fnmatch, không phân biệt hoa/ thường), không chạy gì trong gói; ghi kho/NGUON.txt (ai, giấy phép).
import os, json, fnmatch, urllib.request, zipfile, io

HERE = os.path.dirname(os.path.abspath(__file__)); KHO = os.environ.get('AM_KHO') or os.path.join(HERE, 'kho')
AM = ('.wav', '.ogg', '.flac', '.mp3')


def tai(url):
    rq = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (phim-addons-am)'})
    with urllib.request.urlopen(rq, timeout=180) as r: return r.read()


def main():
    N = json.load(open(os.path.join(HERE, 'kho_nguon.json'), encoding='utf8')); os.makedirs(KHO, exist_ok=True); ghi = []; dem = {}
    for ng in N:
        if ng.get('giay_phep') not in ('CC0', 'PD'): print('BỎ (không phải CC0/ PD):', ng['ten']); continue
        dau = os.path.join(KHO, '.' + ng['id'])  # đã tải gói này → bỏ qua (chỉ tải gói mới thêm vào kho_nguon.json)
        if os.path.exists(dau): ghi.append(f"{ng['ten']} — {ng.get('tac_gia', '?')} — {ng['giay_phep']} — {ng['trang']}"); continue
        try: b = tai(ng['tai'])
        except Exception as e: print('LỖI tải', ng['ten'], e); continue
        ten_goc = ng['tai'].rsplit('/', 1)[-1]
        if ten_goc.lower().endswith('.zip'):
            z = zipfile.ZipFile(io.BytesIO(b)); tep = [(m, z.read(m)) for m in z.namelist() if m.lower().endswith(AM) and '..' not in m and '__MACOSX' not in m and not os.path.basename(m).startswith('._')]
        else: tep = [(ten_goc, b)]
        for c in ng['chon']:
            d = os.path.join(KHO, c['vao']); os.makedirs(d, exist_ok=True)
            for m, data in tep:
                if fnmatch.fnmatch(os.path.basename(m).lower(), c['mau'].lower()) or fnmatch.fnmatch(m.lower(), c['mau'].lower()):
                    ra = os.path.join(d, (ng['id'] + '-' + os.path.basename(m)).replace(' ', '_'))
                    open(ra, 'wb').write(data); dem[c['vao']] = dem.get(c['vao'], 0) + 1
        open(dau, 'w').write('ok'); ghi.append(f"{ng['ten']} — {ng.get('tac_gia', '?')} — {ng['giay_phep']} — {ng['trang']}")
    open(os.path.join(KHO, 'NGUON.txt'), 'w', encoding='utf8').write('\n'.join(ghi) + '\n')
    for k in sorted(dem): print(f'{k:16s} {dem[k]} tệp')


if __name__ == '__main__':
    main()
