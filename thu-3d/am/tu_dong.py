# TỰ GẮN ÂM THANH theo mô tả shot: hành động (HanhDong) → foley, hiệu ứng (hu) → tiếng tiên hiệp, bối cảnh + giờ → lớp nền,
# máy quay + vị trí nhân vật → pan. Tác giả shot không phải ghi gì thêm; `am` trong shot vẫn được cộng thêm/ ghi đè.
import math
import numpy as np

# ---------- bối cảnh → (không gian vang, nền chân, lớp nền [(loại, to)]) ----------
BC = {
    'trong-nha': ('phong', 'go', [('phong', 0.05)]), 'nha-vuong': ('phong', 'go', [('phong', 0.05), ('nguoi', 0.03)]), 'phong-luu': ('phong', 'go', [('phong', 0.05)]),
    'trong-xe': ('phong', 'go', [('banh-xe', 0.10)]), 'kiem-linh-cac': ('ngoai', 'dat', [('gio', 0.05)]), 'dai-dien': ('dai', 'da', [('phong-lon', 0.07)]),
    'hang': ('hang', 'da', [('hang', 0.12)]), 'hang-da': ('hang', 'da', [('hang', 0.12)]), 'hoc-cay': ('phong', 'la', [('gio', 0.06)]), 'hoc-giau': ('hang', 'da', [('hang', 0.08)]),
    'vach-reu': ('hang', 'da', [('hang', 0.09)]), 'day-vuc': ('nui', 'da', [('gio', 0.10), ('hang', 0.05)]), 'vach-vuc': ('nui', 'da', [('gio', 0.16)]),
    'thuong-tung': ('nui', 'da', [('gio', 0.10)]), 'hnp-khu': ('ngoai', 'dat', [('gio', 0.07), ('nguoi', 0.03)]), 'chinh-vien': ('ngoai', 'da', [('gio', 0.07)]),
    'quan-dao': ('ngoai', 'dat', [('gio', 0.08)]), 'phe-tich': ('nui', 'da', [('gio', 0.11)]), 'mong-canh': ('huyen', 'da', [('huyen', 0.06)]),
    'man-hoang': ('rung', 'la', [('gio', 0.06), ('rung', 0.08), ('la', 0.05)]), 'rung': ('rung', 'la', [('gio', 0.05), ('rung', 0.08), ('la', 0.05)]),
    'vuon-thuoc': ('ngoai', 'co', [('gio', 0.05), ('la', 0.04)]), 'dai-trach': ('ngoai', 'da', [('gio', 0.04), ('nguoi', 0.035)]), 'lo-ren': ('phong', 'dat', [('lua', 0.10), ('phong', 0.04)]), 'cong-nui': ('nui', 'da', [('gio', 0.10)]), 'hau-son': ('nui', 'da', [('gio', 0.09)]),
    'bai-hoi': ('ngoai', 'dat', [('gio', 0.07), ('dong', 0.05)]), 'cho-huyen': ('ngoai', 'dat', [('dong', 0.16)]), 'bai-khao-hach': ('ngoai', 'da', [('gio', 0.07), ('dong', 0.08)]),
    'bac-da': ('ngoai', 'da', [('gio', 0.08)]), 'dinh-nui': ('nui', 'da', [('gio', 0.16)]), 'tren-may': ('nui', 'da', [('gio-cao', 0.16)]),
    'suoi-nui': ('ngoai', 'da', [('suoi', 0.14), ('gio', 0.04)]), 'duong-lang': ('ngoai', 'dat', [('gio', 0.05), ('la', 0.04)]), 'dau-lang': ('ngoai', 'dat', [('gio', 0.05), ('la', 0.04), ('nguoi', 0.03)]),
    'duong-nui': ('nui', 'dat', [('gio', 0.09)]), 'quang-truong': ('ngoai', 'da', [('gio', 0.06), ('dong', 0.06)]), 'dem-trang': ('ngoai', 'co', [('gio', 0.05)]),
    'hoang-mac': ('ngoai', 'cat', [('gio', 0.13)]), 'khe-nui': ('nui', 'da', [('gio', 0.12)]), 'bien-may': ('nui', 'da', [('gio-cao', 0.14)]), 'dong-mon': ('ngoai', 'da', [('gio', 0.06)]),
}
NGOAI = {'ngoai', 'nui', 'rung'}
NGAY = {'sang', 'trua', 'chieu', 'sang-suong', 'rang-dong', 'hoang-hon'}
DEM = {'dem', 'trang-dem', 'chang-vang'}


def boi_canh(S):
    kg, chan, nen = BC.get(S.get('boicanh'), ('ngoai', 'dat', [('gio', 0.06)]))
    bc = S.get('bc') or {}
    if isinstance(bc, dict) and bc.get('tuyet'): chan = 'tuyet'
    nen = list(nen); gio = S.get('gio')
    if kg in NGOAI or kg == 'phong':
        k = 0.35 if kg == 'phong' else 1.0  # trong nhà nghe vọng ra nhỏ
        if gio in NGAY and S.get('boicanh') not in ('tren-may', 'bien-may', 'hoang-mac', 'dinh-nui'): nen.append(('chim', 0.10 * k))
        if gio in DEM: nen.append(('trung', 0.07 * k))
    if gio == 'may-xam': nen.append(('gio', 0.05))
    return kg, chan, nen


# ---------- vị trí nhân vật & máy → pan ----------
def _vi(hd_list, t):
    """vị trí [x, z] của nhân vật ở thời điểm t (hành động gần nhất đã bắt đầu)."""
    cur = None
    for h in hd_list:
        if h.get('t0', 0) <= t + 1e-6: cur = h
    cur = cur or (hd_list[0] if hd_list else {})
    if cur.get('hd') == 'di' and cur.get('tu') and cur.get('den'):
        t0, t1 = cur.get('t0', 0), cur.get('t1', cur.get('t0', 0) + 2); u = min(1, max(0, (t - t0) / max(0.1, t1 - t0)))
        return [cur['tu'][0] + (cur['den'][0] - cur['tu'][0]) * u, cur['tu'][1] + (cur['den'][1] - cur['tu'][1]) * u]
    v = cur.get('vi') or cur.get('tu')
    return v[:2] if isinstance(v, list) and len(v) >= 2 else None


def may_luc(S, t):
    m = S.get('may') or []
    if isinstance(m, dict): return m
    cur = m[0] if m else {}
    for x in m:
        if x.get('t', 0) <= t + 1e-6: cur = x
    return cur


def pan_nv(S, nv, t, rong=0.6):
    """pan −1..1 của nhân vật `nv` trên màn hình ở thời điểm t (0 nếu không rõ)."""
    if not nv: return 0.0
    M = may_luc(S, t); NV = S.get('nv') or {}
    if 'kieu' in M:  # máy kiểu điện ảnh: chủ thể gần giữa, người đối diện (ngoài khung/ qua vai) lệch về một phía cố định theo cặp
        chu, doi = M.get('nv'), M.get('doi')
        ben = M.get('ben', 1 if (str(chu) + str(doi)) < (str(doi) + str(chu)) else -1); ben = 1 if ben in (1, '1', 'phai') else -1
        if nv == chu: return 0.12 * ben * (1 if M.get('kieu') in ('ots', 'hai-nguoi') else 0)
        if nv == doi: return -0.38 * ben * rong / 0.6
        return 0.0
    if nv not in NV or 'vi' not in M or 'nhin' not in M: return 0.0
    if isinstance(M['nhin'], dict) or isinstance(M['vi'], dict):  # máy bám theo một nhân vật: người đó ở giữa, người khác lệch theo phía
        chu = (M['nhin'] if isinstance(M['nhin'], dict) else M['vi']).get('nv')
        if nv == chu or chu not in NV: return 0.0
        a, b = _vi(NV[nv].get('hd', []), t), _vi(NV[chu].get('hd', []), t)
        return 0.0 if not a or not b else float(np.sign(a[0] - b[0]) * 0.55 * rong)
    p = _vi(NV[nv].get('hd', []), t)
    if not p: return 0.0
    c = M['vi']; n = M['nhin']; fx, fz = n[0] - c[0], n[2] - c[2]; L = math.hypot(fx, fz) or 1; fx, fz = fx / L, fz / L
    rx, rz = -fz, fx  # vector phải trên mặt đất (three.js: nhìn −z thì phải là +x)
    dx, dz = p[0] - c[0], p[1] - c[2]; sau = dx * fx + dz * fz; ngang = dx * rx + dz * rz
    if sau <= 0.2: return float(np.clip(np.sign(ngang) * rong, -1, 1))
    nua = math.radians(M.get('fov', 50)) * 0.5 * 16 / 9
    return float(np.clip(math.atan2(ngang, sau) / nua, -1, 1) * rong)


# ---------- hành động → foley ----------
def su_kien(S, chan):
    """[(t, tên, to, tham số dict, nv)] — tên là hàm trong am/tieng.py (qua tieu_vat) hoặc 'buoc:<nền>'."""
    ev = []; NV = S.get('nv') or {}; dai = S.get('dai', 4)
    for k, v in NV.items():
        for j, h in enumerate(v.get('hd', [])):
            hd = h.get('hd'); t0 = h.get('t0', 0)
            if hd == 'di':
                t1 = h.get('t1', t0 + 2); tu, den = h.get('tu'), h.get('den')
                dist = math.hypot(den[0] - tu[0], den[1] - tu[1]) if tu and den else 1.5; toc = dist / max(0.2, t1 - t0)
                nhip = float(np.clip(0.72 / max(toc, 0.3), 0.27, 0.62)); to = 0.30 if toc < 2.5 else 0.42
                ev.append((t0, 'buoc-chuoi', to, {'t1': min(t1, dai), 'nhip': nhip, 'nen': chan}, k))
                ev.append((t0, 'vai', 0.05, {'d': min(1.2, t1 - t0)}, k))
            elif t0 > 0.15:  # đổi tư thế giữa shot → có tiếng
                if hd in ('ngoi', 'ngoi-bet', 'ngoi-xom'): ev.append((t0, 'ngoi', 0.22, {}, k))
                elif hd == 'quy': ev.append((t0 + 0.35, 'quy-goi', 0.3, {}, k))
                elif hd in ('nga', 'bi-day', 'roi', 'nam-ngat', 'nhay-xuong'): ev.append((t0 + 0.3, 'nga', 0.42, {}, k))
                elif hd == 'dung-kiem': ev.append((t0, 'phi-kiem', 0.35, {'d': 1.6}, k))
                elif hd == 'toa-thien': pass  # tu luyện: nhạc drone lo, không thêm tiếng ngân
                elif hd == 'tu-the':
                    tay = (h.get('p') or {}) if isinstance(h.get('p'), dict) else {}
                    ev.append((t0, 'vai', 0.09, {'d': 0.4}, k))
                else: ev.append((t0, 'vai', 0.10, {'d': 0.5}, k))
            if h.get('tay') == 'vung-tay' or hd == 'vung-tay': ev.append((t0 + 0.1, 'phat-ao', 0.3, {}, k))
            if hd == 'cuoi-ngua':  # 03/01: cưỡi ngựa có di chuyển → vó ngựa suốt đoạn chạy
                du = h.get('duong') or []
                if len(du) >= 2 and abs(du[-1][1] - du[0][1]) + abs(du[-1][2] - du[0][2]) > 1:
                    ev.append((float(du[0][0]), 'vo-ngua', 0.32, {'d': float(du[-1][0] - du[0][0])}, k))
            if hd in ('leo', 'bo'): ev.append((t0, 'vai', 0.10, {'d': min(1.5, h.get('t1', t0 + 1.5) - t0)}, k))
    for e in S.get('hu') or []:
        if not isinstance(e, dict): continue
        l = e.get('loai'); tu = float(e.get('tu', 0) or 0); den = float(e.get('den', tu + 1.5) or tu + 1.5); nv = e.get('nv')
        d = max(0.6, den - tu)
        if l in ('phi-kiem', 'phi-kiem-la'):
            du = e.get('duong'); d = (du[-1][0] - du[0][0]) if du and isinstance(du[0], list) else 1.4
            ev.append((tu, 'phi-kiem', 0.32, {'d': max(0.8, min(3.5, d))}, nv))
        elif l == 'cu-kiem': ev.append((tu, 'phi-kiem', 0.5, {'d': 2.2}, nv))  # tiếng trúng đích: va_shot
        elif l in ('kiem-quang', 'kiem-khi', 'vong-chem', 'vet-sang', 'vet-tay'): ev.append((tu, 'chem', 0.4, {'d': 0.4}, nv))  # kiếm quang: vút; tiếng kim loại chỉ khi chạm thật (va_shot)
        elif l == 'bui-no': ev.append((tu, 'no-lon', 0.45 * min(1.5, float(e.get('co', 1) or 1)), {}, nv))  # va-cham: tiếng va do va_shot lo (không nổ đôi)
        elif l in ('hao-quang', 'man-sang', 'khien-sang') or (l in ('loe-diem', 'loe-dau') and float(e.get('co', 0.3) or 0.3) >= 1.0): ev.append((tu, 'loe', 0.2, {}, nv))  # loé nhỏ (409 chỗ) im lặng — chỉ loé lớn có tiếng
        elif l in ('to-linh-khi', 'tho-nap', 'ngoc-phu-9', 'than-thuc'): ev.append((tu, 'linh-khi', 0.12, {'d': min(6, d)}, nv))  # chỉ khi nhân vật chủ động vận công; hạt/ quả cầu trôi nền thì im
        elif l == 'phap-tran': ev.append((tu, 'phap-tran', 0.25, {'d': min(8, max(2, d))}, nv))
        elif l in ('hoa-cau', 'chay-tan', 'tia-lua', 'phu-chan'): ev.append((tu, 'bua-chay', 0.3, {}, nv))
        elif l == 'ban-tay-khi':
            ev.append((tu, 'tu-khi', 0.3, {'d': 1.0}, nv)); c = e.get('chop')
            if c: ev.append((float(c), 'va-dap', 0.5, {}, e.get('dich')))
        elif l in ('song-khi', 'cuon-gio', 'phun-khi'): ev.append((tu, 'chem', 0.35, {'d': 0.7}, nv))
        elif l == 'vet-nut': ev.append((tu, 'da-lan', 0.4, {}, nv))
        # 03/01: hiệu ứng có sự kiện trên hình mà trước đây câm (khói/ sương/ đèn/ hạt/ vật tĩnh vẫn im có chủ đích)
        elif l == 'rong-tim':  # rồng gầm (tiếng gam-rong của phim-canh-danh); shot đã ghi tay thì thôi
            if not any(x and x[0] in ('gam', 'gam-rong') for x in ((S.get('am') or {}).get('sfx') or [])): ev.append((tu, 'gam-rong', 0.6, {'d': 2.4}, nv))
        elif l == 'sen-kiem': ev.append((tu, 'phi-kiem', 0.35, {'d': 1.6}, nv))
        elif l == 'thuy-mac': ev.append((tu, 'nuoc', 0.35, {}, nv))
        elif l == 'tay-bang': ev.append((tu, 'da-lan', 0.2, {}, nv))  # băng kết — tiếng nứt nhỏ
        elif l == 'hut': ev.append((tu, 'hut', 0.3, {'d': min(2.0, d)}, nv))
        elif l == 'vat-bay':
            du = e.get('duong')
            if isinstance(du, list) and len(du) >= 2 and isinstance(du[0], list): ev.append((float(du[0][0]), 'chem', 0.18, {'d': 0.5}, nv))  # vật ném/ bay: vút nhẹ
        elif l == 'thu' and e.get('ten') == 'ga': ev.append((0.6, 'ga-gay', 0.25, {}, None))  # gà gáy (tiết chế ≤ 1 lần/ 20 s)
    # va chạm (phim-canh-danh): hk.va = [giây, lực, khung_khựng, kiểu nhe|nang|kiem|no]; shot cũ không ghi va mà có hiệu ứng chiêu → sinh như engine (am_tap.va_shot); kiểu suy theo lực
    import am_tap as _V1
    dai_ = float(S.get('_dai') or S.get('dai') or 4); kiem_ = any(isinstance(e, dict) and e.get('loai') in _V1.KIEM_FX for e in S.get('hu') or [])
    cu_ = S.get('tran_tu_dong') is not False and not S.get('toc_do')
    for ti, *m in _V1.va_shot(S, dai_):
        mm = m[0] if m else 1
        if cu_: mm = max(0.3, mm)
        k = m[2] if len(m) > 2 and m[2] else ('no' if mm >= 1.1 else 'nang' if mm >= 0.5 else 'kiem' if kiem_ else 'nhe')
        if k == 'nhe': ev.append((float(ti), 'va-dap', 0.32 * max(mm, 0.6), {}, None))
        elif k == 'kiem': ev.append((float(ti), 'keng-va', 0.5, {}, None))  # chạm kiếm thật: không bị tiết chế; ev.append((float(ti), 'va-dap', 0.2, {}, None))
        elif k == 'no': ev.append((float(ti), 'no-lon', 0.8 * min(1.5, mm), {}, None)); ev.append((float(ti) + 0.05, 'da-lan', 0.35, {}, None))
        else: ev.append((float(ti), 'va-dap', 0.55 * mm, {}, None)); ev.append((float(ti), 'no-lon', 0.3 * mm, {}, None))
    return ev


# ---------- nhạc: cảm xúc theo shot ----------
NHAC_CU = {'tran-dao': 'cang', 'tran-don': 'chien', 'tran-dai': 'chien', 'tran-du': 'tram', 'em': 'em', 'lang': 'lang', 'le-hoi': 'le-hoi', 'cang': 'cang', 'buon': 'buon', 'dang': 'dang', 'ket': 'ket', 'tram': 'tram', 'huyen': 'huyen', 'im': 'im'}


def la_danh(S):
    hu = [e.get('loai') for e in (S.get('hu') or []) if isinstance(e, dict)]
    m = S.get('may'); td = isinstance(m, dict) and m.get('tu_dong') == 'giao-dau'
    return td or bool((S.get('hk') or {}).get('va')) or sum(x in ('kiem-quang', 'va-cham', 'phi-kiem', 'song-khi', 'ban-tay-khi', 'kiem-khi') for x in hu) >= 2


# nhạc tự chọn khi tập chưa đặt `am.nhac` (shot câm nhạc lâu là khoảng chết): theo bối cảnh + giờ, nhỏ (0,35)
NHAC_BC = {'huyen': {'hang', 'hang-da', 'phe-tich', 'mong-canh', 'man-hoang', 'day-vuc', 'hoc-giau', 'vach-reu', 'rung', 'hoang-mac', 'khe-nui'},
           'tu-luyen': {'thuong-tung', 'chinh-vien', 'hnp-khu', 'dai-dien', 'hau-son', 'vuon-thuoc', 'dinh-nui', 'tren-may', 'bien-may', 'dong-mon', 'quang-truong', 'bai-khao-hach', 'phong-luu', 'bac-da', 'cong-nui'},
           'lang': {'dai-trach', 'kiem-linh-cac', 'lo-ren', 'nha-vuong', 'trong-nha', 'duong-lang', 'dau-lang', 'cho-huyen', 'bai-hoi', 'quan-dao', 'trong-xe', 'suoi-nui', 'duong-nui'}}


def nhac_tu_chon(S):
    bc, gio = S.get('boicanh'), S.get('gio')
    for k, v in NHAC_BC.items():
        if bc in v:
            if k == 'lang' and gio in DEM: return 'em'
            if k == 'tu-luyen' and gio in DEM: return 'huyen'
            return k
    return 'tram' if gio in DEM else 'em'


# ---------- TIẾT CHẾ (02/01/2027, chủ dự án: "nhiều âm thanh rác, ting ting") ----------
# Tiếng CHÍNH (có cú đánh/ sự kiện rõ trên hình) đứng dưới thoại ~4 dB. Tiếng PHỤ (vải, bước chân, khí, loé…) đứng dưới thoại ≥ 12 dB.
# Tiếng NGÂN (kim loại/ khí ngân) tối đa 1 lần mỗi 20 s, trừ cảnh pháp thuật (tối đa 1 lần mỗi 4 s).
CHINH = {'no-lon', 'va-dap', 'keng2', 'keng-va', 'gam', 'gam-rong', 'phi-kiem', 'chem', 'da-lan', 'bua-chay', 'tu-khi', 'sam', 'nga'}
NGAN = {'ga-gay', 'loe', 'linh-khi', 'keng2', 'kiem-rung', 'chuong', 'chuong-cao', 'keng', 'huyen-ao'}
PHAP = {'phap-tran', 'to-linh-khi', 'tho-nap', 'ngoc-phu-9', 'than-thuc', 'khien-sang', 'kiem-quang', 'phi-kiem', 'phi-kiem-la', 'cu-kiem', 'ban-tay-khi', 'hoa-cau'}


def la_phap(S):
    return sum(isinstance(e, dict) and e.get('loai') in PHAP for e in S.get('hu') or []) >= 1


class TietChe:
    def __init__(s): s.cuoi = -1e9

    def cho(s, ten, t_tuyet_doi, phap):
        if ten not in NGAN: return True
        if t_tuyet_doi - s.cuoi < (4.0 if phap else 20.0): return False
        s.cuoi = t_tuyet_doi; return True


# ---------- CẢM XÚC ĐOẠN từ chữ (dẫn truyện + thoại) và hành động — cho nhạc khi shot không ghi am.nhac (03/01/2027) ----------
import re as _re
_TU = [  # (cảm xúc nhạc, mẫu từ) — ưu tiên từ trên xuống
    ('buon', r'(khóc|nước mắt|tang|mộ|qua đời|đã chết|chết rồi|vĩnh biệt|cha mẹ già|nhớ nhà|cô độc|lạnh lẽo|tuyệt vọng|đau đớn|bi thương)'),
    ('cang', r'(sát khí|sát ý|nguy hiểm|nguy rồi|rình|mai phục|truy sát|đuổi giết|máu|giết|uy áp|run rẩy|sợ hãi|kinh hãi|bóp cổ)'),
    ('tu-luyen', r'(tu luyện|nhập định|ngồi thiền|đả toạ|linh khí|linh lực|kinh mạch|đan điền|đột phá|luyện hoá|thổ nạp|công pháp|hấp thu)'),
    ('hung-trang', r'(hùng vĩ|bao la|trời đất|vạn trượng|tông môn|đại điện|tiên nhân|ngự kiếm|bay lên|thiên địa)'),
    ('huyen', r'(bí ẩn|kỳ lạ|quỷ dị|mộng|ảo ảnh|sương mù|cổ xưa|thần bí|phế tích|hồn phách)'),
    ('em', r'(mỉm cười|ấm áp|bữa cơm|gia đình|mẹ|cha|thân thiết|vui vẻ|hiền)'),
]


def cam_chu(S, thoai_giong):
    """(cảm xúc nhạc, số từ khớp) của shot từ chữ (mọi câu, kể cả dẫn truyện) + hành động; (None, 0) nếu không rõ."""
    chu = ' '.join((l.get('text') or '') for l in thoai_giong).lower()
    if any(h.get('hd') == 'toa-thien' for v in (S.get('nv') or {}).values() for h in v.get('hd', [])): return 'tu-luyen', 2
    diem = {}
    for k, mau in _TU:
        n = len(_re.findall(mau, chu))
        if n: diem[k] = n
    if not diem: return None, 0
    k = max(diem, key=lambda k: (diem[k], -[x for x, _ in _TU].index(k))); return k, diem[k]


def gon(ev, toi_da=2, cach=0.4):
    """gọn sự kiện tự động trong MỘT shot: cùng tên thì ≤ toi_da lần, cách nhau ≥ cach giây (giữ cái to nhất trước);
    vó ngựa/ bước chân nhiều người: một vòng dài nhất (to hơn chút). Cú va thật (va-dap/ keng-va/ no-lon) giữ nguyên."""
    ra = []; nhom = {}
    for e in ev: nhom.setdefault(e[1], []).append(e)
    for ten, L in nhom.items():
        if ten == 'vo-ngua':
            dai = max(L, key=lambda e: e[3].get('d', 0)); ra.append((dai[0], ten, min(0.45, dai[2] * (1 + 0.15 * (len(L) - 1))), dai[3], dai[4])); continue
        if ten in ('buoc-chuoi', 'vai') and len(L) > 3: L = sorted(L, key=lambda e: -e[2])[:3]  # bước chân/ vải của ≤ 3 người
        elif ten not in ('buoc-chuoi', 'va-dap', 'keng-va', 'no-lon'):  # cú va thật của cảnh đánh (va_shot) giữ nguyên
            chon = []
            for e in sorted(L, key=lambda e: -e[2]):
                if len(chon) >= toi_da: break
                if all(abs(e[0] - c[0]) >= cach for c in chon): chon.append(e)
            L = chon
        ra += L
    return sorted(ra, key=lambda e: e[0])
