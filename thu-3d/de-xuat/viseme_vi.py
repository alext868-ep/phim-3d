# Nhép miệng theo NGUYÊN ÂM tiếng Việt (viseme) — thay cho nhép "sóng sin" hiện tại.
# Tiếng Việt viết theo âm: mỗi chữ = 1 âm tiết, đọc ra được nguyên âm chính -> chọn hình miệng VRM (aa/ih/ou/ee/oh),
# phụ âm cuối m/p/b -> khép môi. Rải âm tiết lên các đoạn có tiếng của đường biên độ `env` (giong.py đã tính sẵn), không cần mạng.
#   python de-xuat/viseme_vi.py tap-08            # in thử vài câu
#   python de-xuat/viseme_vi.py tap-08 --ghi      # ghi thêm khoá "vis" (chuỗi 1 ký tự/khung) vào shot/tap-08/giong.json
# Ký tự mỗi khung: a=aa  i=ih  u=ou  e=ee  o=oh  -=khép môi  .=im. Độ mở = env của khung đó.
# Ý tưởng tham khảo: TalkingHead (met4citizen, MIT) — bộ lipsync theo chữ cho từng ngôn ngữ; ở đây viết lại cho tiếng Việt.
import sys, os, json, re, unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DAU_THANH = {'̀', '́', '̃', '̉', '̣'}  # huyền sắc ngã hỏi nặng (giữ mũ/ móc/ trăng)
PHU_DAU = ['ngh', 'ng', 'nh', 'ch', 'gh', 'gi', 'kh', 'ph', 'qu', 'th', 'tr', 'b', 'c', 'd', 'đ', 'g', 'h', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'v', 'x']
PHU_CUOI = ['ng', 'nh', 'ch', 'c', 'm', 'n', 'p', 't']
NGUYEN_AM = {'a': 'a', 'ă': 'a', 'â': 'a', 'ơ': 'a', 'e': 'e', 'ê': 'e', 'i': 'i', 'y': 'i', 'ư': 'i', 'o': 'o', 'ô': 'o', 'u': 'u'}
KHEP_DAU = {'b', 'm', 'p', 'ph', 'v'}  # môi chạm nhau/ răng chạm môi khi bắt đầu


def bo_thanh(s):
    return unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFD', s) if c not in DAU_THANH))


def am_tiet(chu):
    """'người' -> (đầu, [nguyên âm...], cuối) = ('ng', ['u','a'...], 'i')"""
    w = bo_thanh(chu.lower())
    dau = next((p for p in PHU_DAU if w.startswith(p) and len(w) > len(p)), '')
    if dau == 'gi' and not any(c in NGUYEN_AM for c in w[2:]): dau = 'g'  # 'gì' = g + i
    r = w[len(dau):]
    cuoi = next((p for p in PHU_CUOI if r.endswith(p) and len(r) > len(p)), '')
    r = r[:len(r) - len(cuoi)] if cuoi else r
    # bán âm cuối: ai, ao, au, ay, oi, ui, êu, iu...
    if not cuoi and len(r) >= 2 and r[-1] in 'iyou' and r[-2] in NGUYEN_AM: cuoi, r = r[-1], r[:-1]
    nhan = [NGUYEN_AM[c] for c in r if c in NGUYEN_AM] or ['a']
    return dau, nhan, cuoi


def hinh_mieng(chu, n):
    """Chuỗi n khung hình miệng cho một âm tiết."""
    if n <= 0: return ''
    dau, nhan, cuoi = am_tiet(chu)
    seq = []
    if dau in KHEP_DAU and n >= 3: seq.append(('-', 1))
    for v in nhan: seq.append((v, 3))
    if cuoi in ('m', 'p'): seq.append(('-', 1.5))
    elif cuoi in ('u', 'o'): seq.append(('u', 1.5))
    elif cuoi in ('i', 'y', 'nh', 'ch'): seq.append(('i', 1))
    tong = sum(w for _, w in seq); out = ''
    for v, w in seq: out += v * max(1, round(n * w / tong))
    while len(out) < n: out += out[-1]
    # giữ khép môi đầu/ cuối nếu có, cắt phần giữa cho vừa
    while len(out) > n:
        k = max(range(len(out)), key=lambda j: (out[j] not in '-', -abs(j - len(out) / 2)))
        out = out[:k] + out[k + 1:]
    return out


def vis_cau(text, env, nguong=0.08):
    chu = re.findall(r"[^\W\d_]+", text, re.UNICODE)
    N = len(env); out = ['.'] * N
    if not chu or not N: return ''.join(out)
    co = [e > nguong for e in env]
    # các đoạn có tiếng (ngắt khi im >= 3 khung)
    doan, i = [], 0
    while i < N:
        if not co[i]: i += 1; continue
        j = i
        while j < N and (co[j] or any(co[j:j + 3])): j += 1
        doan.append((i, j)); i = j
    if not doan: return ''.join(out)
    # chia âm tiết theo độ dài đoạn
    tong = sum(b - a for a, b in doan); k = 0
    for d, (a, b) in enumerate(doan):
        so = len(chu) - k if d == len(doan) - 1 else max(1 if b - a >= 3 else 0, round(len(chu) * (b - a) / tong))
        so = min(so, len(chu) - k)
        if so <= 0: continue
        bien = [a + round((b - a) * q / so) for q in range(so + 1)]
        for q in range(so):
            s = hinh_mieng(chu[k + q], bien[q + 1] - bien[q])
            out[bien[q]:bien[q + 1]] = list(s)
        k += so
    return ''.join(out)


def main(tap, ghi=False):
    gp = os.path.join(HERE, 'shot', tap, 'giong.json')
    G = json.load(open(gp, encoding='utf8')); n = 0
    for ma, sh in G.items():
        for l in sh.get('thoai', []):
            l['vis'] = vis_cau(l.get('text', ''), l.get('env', [])); n += 1
            if not ghi and n <= 4: print(ma, '|', l['text'][:50], '\n   ', l['vis'][:80])
    if ghi: json.dump(G, open(gp, 'w', encoding='utf8'), ensure_ascii=False); print('ghi', n, 'câu ->', gp)


if __name__ == '__main__':
    main(sys.argv[1], '--ghi' in sys.argv)
