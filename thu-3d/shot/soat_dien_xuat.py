# Soát DIỄN XUẤT tĩnh (phim-dien-xuat 02/01/2027) — đọc shot JSON + giong.json, không render.
# Dùng: python shot/soat_dien_xuat.py 2 8 33-50      → in bảng + ghi xuat/SOAT-DIEN-XUAT.md
# Bắt lỗi mặt 4 "tư thế/ diễn": thoại dài tay bị khoá (hệ cử chỉ không chạy được), mắt bị ghi nhìn chỗ khác khi người khác nói,
# người nghe quay lưng người nói, biểu cảm viết tay ngược cảm xúc câu, đi lê/ chạy quá nhanh (trượt chân), động tác lặp, tắt diễn (khong_dien/ tu_nhin false).
import json, os, sys, math, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
try:
    from am import cam_xuc as CX
    doan = CX.doan
except Exception:
    def doan(l): return l.get('cam') or 'thuong'
RANH = {None, 'buong', 'giai-thich', 'mot-tay-sau', 'dui'}  # tay để hệ cử chỉ tự diễn (dienxuat.js tayRanh)
VUI, BUON, GIAN = {'happy'}, {'sad'}, {'angry'}


def tap_ds(args):
    out = []
    for a in args:
        if '-' in a: x, y = map(int, a.split('-')); out += list(range(x, y + 1))
        else: out.append(int(a))
    return out


def vi(a):
    v = a.get('vi') or a.get('den') or a.get('tu') or ((a['ghe'][0], a['ghe'][2]) if a.get('ghe') else None)
    return (v[0], v[1]) if v else None


def hd_tai(d, t):
    l = d.get('hd') or [{'hd': 'dung'}]; c = l[0]
    for x in l:
        if (x.get('t0') or 0) <= t: c = x
    return c


def gia_tri(lst, t):
    if lst is None: return None
    if not isinstance(lst, list) or not lst or not isinstance(lst[0], list): return lst
    v = None
    for tt, x in lst:
        if tt <= t: v = x
    return v


def huong_so(a, d, nvs):
    h = a.get('huong', 0)
    if isinstance(h, (int, float)): return h
    me = vi(a); dich = None
    if isinstance(h, str) and h.startswith('nv:'): o = nvs.get(h[3:]); dich = vi(hd_tai(o, 0)) if o else None
    elif isinstance(h, list): dich = h
    if not me or not dich: return None
    return math.degrees(math.atan2(dich[0] - me[0], dich[1] - me[1])) + (a.get('lech_huong') or 0)


def soat_shot(S, G, ma):
    loi = []; nvs = S.get('nv') or {}; lines = (G.get(ma) or {}).get('thoai') or S.get('thoai') or []
    chinh = {k: v for k, v in nvs.items() if not v.get('nen')}
    if S.get('dien_xuat') is False: loi.append(('tat', ma, '', 'shot tắt diễn xuất'))
    for k, d in chinh.items():
        if d.get('khong_dien') or d.get('tu_nhin') is False or d.get('dien_xuat') is False: loi.append(('tat', ma, k, 'khong_dien/ tu_nhin false/ dien_xuat false'))
    for l in lines:
        sp = l.get('nv'); at = l.get('at', 0); dur = l.get('dur') or max(1.0, len(l.get('text', '')) / 14); cam = doan(l)
        if sp in chinh:
            a = hd_tai(chinh[sp], at + dur / 2); tay = a.get('tay') if a.get('hd', 'dung') in ('dung', 'nhin-xa', 'ngoi') else '*' + a.get('hd', '')
            cam_tay = any(c[1] in ('rightHand', 'leftHand') for c in chinh[sp].get('cam') or [])
            if dur >= 4 and not l.get('nghi') and (tay not in RANH or (a.get('hd') == 'tu-the') or (cam_tay and tay in RANH and a.get('hd') != 'ngoi')):
                loi.append(('khoa', ma, sp, f'thoại {dur:.1f}s một tư thế, tay "{tay or "buong"}"{" + cầm đồ" if cam_tay else ""} — hệ cử chỉ không diễn được'))
            e = {}
            for key in ('bieucam_co',):
                e.update(chinh[sp].get(key) or {})
            for tt, x in chinh[sp].get('bieucam') or []:
                if tt <= at + dur and isinstance(x, dict): e.update(x)
            if cam in ('buon', 'nghen', 'gian', 'het', 'so') and (e.get('happy') or 0) >= 0.5: loi.append(('mat', ma, sp, f'biểu cảm cười (happy {e["happy"]}) khi câu "{cam}"'))
            if cam == 'vui' and (e.get('angry') or e.get('sad') or 0) >= 0.5: loi.append(('mat', ma, sp, f'biểu cảm giận/ buồn khi câu vui'))
        for k, d in chinh.items():
            if k == sp or sp not in chinh: continue
            n = gia_tri(d.get('nhin'), at + dur / 2)
            if n is not None and n != 'nv:' + sp and not (isinstance(n, str) and n.startswith('vat:')):
                loi.append(('nhin', ma, k, f'ghi nhìn {n if isinstance(n, str) else "điểm"} khi {sp} nói ({dur:.1f}s)'))
            a = hd_tai(d, at + dur / 2); b = hd_tai(chinh[sp], at + dur / 2); h = huong_so(a, d, nvs); p, q = vi(a), vi(b)
            if h is not None and p and q and a.get('hd', 'dung') in ('dung', 'ngoi', 'tu-the') and not d.get('nhin'):
                goc = math.degrees(math.atan2(q[0] - p[0], q[1] - p[1])); lech = abs((goc - h + 180) % 360 - 180)
                if lech > 105: loi.append(('lung', ma, k, f'quay lưng người nói {sp} ({lech:.0f}°) — đầu không xoay tới, dùng "huong": "nv:{sp}"'))
    for k, d in chinh.items():
        for a in d.get('hd') or []:
            if a.get('hd') == 'di' and a.get('tu') and a.get('den'):
                L = math.dist(a['tu'][:2], a['den'][:2]); T = (a.get('t1', 3) - a.get('t0', 0)) or 1e-3; v = L / T
                if v > 3.0: loi.append(('di', ma, k, f'đi {v:.1f} m/s ({L:.1f} m trong {T:.1f}s) — quá nhanh, dễ trượt'))
                elif 0.05 < L and v < 0.3 and T > 1: loi.append(('di', ma, k, f'lê {v:.2f} m/s ({L:.2f} m trong {T:.1f}s) — bước lết'))
    return loi, lines, chinh


def main():
    ds = tap_ds(sys.argv[1:] or ['1-50']); tong = collections.Counter(); bang = []; chi_tiet = []
    for n in ds:
        tap = f'tap-{n:02d}'; sd = os.path.join(HERE, tap)
        if not os.path.exists(os.path.join(sd, 'tap.json')): continue
        T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8'))
        try: G = json.load(open(os.path.join(sd, 'giong.json'), encoding='utf8'))
        except Exception: G = {}
        c = collections.Counter(); tay_noi = collections.Counter(); so_cau = 0; cau_dai = 0
        for ma in T.get('shots', []):
            p = os.path.join(sd, ma + '.json')
            if not os.path.exists(p): continue
            S = json.load(open(p, encoding='utf8')); loi, lines, chinh = soat_shot(S, G, ma)
            for x in loi: c[x[0]] += 1; chi_tiet.append((tap,) + x)
            for l in lines:
                so_cau += 1; cau_dai += (l.get('dur') or 0) >= 4
                if l.get('nv') in chinh: a = hd_tai(chinh[l['nv']], l.get('at', 0)); tay_noi[a.get('hd', 'dung') + ':' + str(a.get('tay') or 'buong')] += 1
        lap = tay_noi.most_common(1)[0] if tay_noi else ('', 0)
        bang.append((tap, so_cau, cau_dai, c['khoa'], c['nhin'], c['lung'], c['mat'], c['di'], c['tat'], f'{lap[0]} {100 * lap[1] // max(1, sum(tay_noi.values()))}%'))
        tong.update(c)
    md = ['# Soát diễn xuất tĩnh (shot/soat_dien_xuat.py)', '',
          '| tập | câu | câu ≥4s | thoại dài tay khoá | ghi nhìn sai | quay lưng | mặt ngược lời | đi lê/ quá nhanh | tắt diễn | tư thế nói lặp nhiều nhất |', '|---|---|---|---|---|---|---|---|---|---|']
    md += ['| ' + ' | '.join(map(str, r)) + ' |' for r in bang]
    md += ['', f'Tổng: tay khoá {tong["khoa"]}, nhìn sai {tong["nhin"]}, quay lưng {tong["lung"]}, mặt ngược lời {tong["mat"]}, đi {tong["di"]}, tắt diễn {tong["tat"]}.', '', '## Chi tiết (tối đa 300 dòng)', '']
    md += [f'- {a} {b} `{c}`: {d}' for a, _, b, c, d in chi_tiet[:300]]
    out = os.path.join(os.path.dirname(ROOT), 'xuat', 'SOAT-DIEN-XUAT.md')
    if os.path.isdir(os.path.dirname(out)): open(out, 'w', encoding='utf8', newline='\n').write('\n'.join(md) + '\n')
    print('\n'.join(md[:len(bang) + 6]))


if __name__ == '__main__':
    main()
