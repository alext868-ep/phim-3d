# Trộn âm thanh cả tập: giọng (giong.json) + nền + tiếng động + nhạc theo từng shot  ->  khung-<tap>/am.wav
#   python am_tap.py tap-01
import sys, os, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import am_thanh as A
from am_thanh import SR, mix_into, nhieu, t_

FF = os.environ.get('FFMPEG') or (r'C:\ProgramData\chocolatey\bin\ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')


def doc(f):
    raw = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def vang(x, tre=0.18, k=0.35, n=4):  # tiếng vọng (lời nghĩ / vọng lại)
    y = np.concatenate([x, np.zeros(int(SR * tre * n))])
    for i in range(1, n + 1): y[int(SR * tre * i):int(SR * tre * i) + len(x)] += x * k ** i
    return y


def _that(cham, t):  # thời gian cảnh → giây thật theo cham (như engine/trandau.js thatTuCanh)
    tt = p0 = 0.0
    for a, b, r in sorted(cham or []):
        gap = a - p0
        if t <= tt + gap: return p0 + (t - tt)
        tt += gap; sc = (b - a) * r
        if t <= tt + sc: return a + (t - tt) / max(r, 1e-3)
        tt += sc; p0 = b
    return p0 + (t - tt)
FX_VA = {'va-cham': lambda h: (h.get('tu', 0), 0.5 + 0.4 * h.get('co', 1)), 'kiem-khi': lambda h: (h.get('den', h.get('tu', 0) + 0.5), 0.45 + 0.2 * h.get('rong', 0.35)), 'vet-chem': lambda h: (h.get('den', h.get('tu', 0) + 0.2), 0.4),
         'vong-chem': lambda h: (h.get('den', h.get('tu', 0) + 0.3), 0.45), 'song-khi': lambda h: (h.get('tu', 0) + 0.3, 0.5 + 0.2 * h.get('co', 1)), 'cu-kiem': lambda h: (h.get('den', h.get('tu', 0) + 0.6), 0.9), 'tan-cong': lambda h: (h.get('tu', 0) + 0.4, 0.6), 'phi-kiem-la': lambda h: _pkl(h),
         'khien-sang': lambda h: ((h['va'] if isinstance(h['va'], (int, float)) else h.get('tu', 0) + 0.2), 0.6) if h.get('va') is not None else ((h.get('tu', 0) + 0.15, 0.5 + 0.3 * h['nut']) if h.get('nut') else None)}
def _pkl(h):  # phi kiếm lao tới đích nhanh (> 4 m/s đoạn cuối) = trúng
    D = h.get('duong')
    if not isinstance(D, list) or len(D) < 2: return None
    p, q = D[-1], D[-2]; v = ((p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2 + (p[3] - q[3]) ** 2) ** 0.5 / max(1e-3, p[0] - q[0])
    return (p[0], 0.55) if v > 4 else None
def va_shot(S, dai):  # hk.va của shot; shot có hiệu ứng chiêu mà không ghi va → sinh như engine vaTuFx
    va = (S.get('hk') or {}).get('va', [])
    bang = []  # hoá băng (engine/hoabang.js): ngân lúc đóng băng, vỡ giòn lúc vỡ vụn — thời gian cảnh ≈ giây thật (shot không quay chậm)
    for d in (S.get('nv') or {}).values():
        if isinstance(d, dict) and isinstance(d.get('bang'), (int, float)) and d['bang'] >= 0: bang.append([round(_that(S.get('cham'), d['bang']), 3), 0.45, 0, 'kiem'])
        if isinstance(d, dict) and isinstance(d.get('bang_vo'), (int, float)): bang.append([round(_that(S.get('cham'), d['bang_vo']), 3), 0.7, 0, 'no'])
    if bang: return list(va) + bang
    if va or S.get('tran_tu_dong') is False or S.get('toc_do') or S.get('_cat_that'): return va
    L = []
    for h in S.get('hu', []):
        f = FX_VA.get(h.get('loai'))
        if not f or h.get('tu', 0) < -0.5: continue
        r0 = f(h)
        if not r0: continue
        tc, m = r0; tt = _that(S.get('cham'), tc)
        if 0.15 < tt < dai - 0.15: L.append([round(tt, 3), round(min(1.3, m), 2)])
    out = []
    for v in sorted(L):
        if out and v[0] - out[-1][0] < 0.35: out[-1][1] = max(out[-1][1], v[1]); continue
        out.append(v)
    return out[:4]
KIEM_FX = {'kiem-khi', 'vet-chem', 'vong-chem', 'cu-kiem', 'phi-kiem', 'phi-kiem-la', 'kiem-quang', 'tia-lua'}
SFX = {
    'go': lambda d: A.go(600, 1), 'go-duc': lambda d: A.go(900, 1), 'go-tau': lambda d: A.go(420, 1), 'cop': lambda d: A.cop(1), 'tach': lambda d: A.tach(1),
    'vut': lambda d: A.vut(d or 1.0, 1), 'vut-nhanh': lambda d: A.vut(d or 0.4, 1, 400, 6000), 'chuong': lambda d: 0.5 * A.loc_pho(A.chuong(A.hz(-21), d or 3, 1), 0, 1500), 'chuong-cao': lambda d: 0.4 * A.vut(d or 1.5, 1, 600, 2500),  # 02/01: bỏ 'ting' — chuông trầm xa / khí mềm
    'vo-ngua': lambda d: A.vo_ngua(d or 2, 0.45, 1), 'vo-ngua-gap': lambda d: A.vo_ngua(d or 2, 0.3, 1), 'ngua-hi': lambda d: A.ngua_hi(1), 'banh-xe': lambda d: A.banh_xe(d or 2, 1),
    'bat-dua': lambda d: A.bat_dua(d or 2.5, 1), 'tim': lambda d: A.tim(d or 3, 1), 'cuoi-xa': lambda d: A.cuoi_xa(d or 2, 1), 'huyen-ao': lambda d: A.huyen_ao(d or 3, 1),
    'ga-gay': lambda d: A.ga_gay(1), 'gam': lambda d: A.trong(70, 35, 1.5, 0.6) + 0.5 * A.vut(1.5, 1, 100, 900)[:int(1.5 * A.SR)], 'keng': lambda d: 0.6 * A.loc_pho(A.va('kiem'), 0, 5000), 'whoosh': lambda d: A.whoosh(d or 0.35, 1), 'gam-rong': lambda d: A.gam_rong(d or 2.4, 1), 'linh-ngan': lambda d: A.linh_ngan(d or 1.8, 1), 'kiem-rung': lambda d: A.kiem_rung(d or 1.6, 1), 'tu-luc': lambda d: A.tu_luc(d or 2.5, 1), 'hut': lambda d: A.hut(d or 0.5, 1), 'song-xung': lambda d: A.song_xung(1), 'da-vo': lambda d: A.da_vo(d or 1.4, 1), 'tho-doc': lambda d: A.tho_doc(d or 2.0, 1), 'va-nhe': lambda d: A.va('nhe'), 'va-nang': lambda d: A.va('nang'), 'va-kiem': lambda d: A.va('kiem'), 'va-no': lambda d: A.va('no'), 'no': lambda d: A.trong(60, 30, 2.0, 1) + 0.6 * A.vut(2.0, 1, 60, 1500), 'trong': lambda d: A.trong(90, 45, 1.2, 1), 'trong-nho': lambda d: A.trong(330, 180, 0.25, 1), 'gio-manh': lambda d: A.gio(d or 2, 1), 'nuoc': lambda d: 0.7 * A.vut(0.6, 1, 900, 4000)[:int(0.6 * A.SR)] + 0.3 * A.tach(1)[:int(0.6 * A.SR)] if len(A.tach(1)) >= int(0.6 * A.SR) else 0.7 * A.vut(0.6, 1, 900, 4000)[:int(0.6 * A.SR)],
}
NEN = {'suoi': lambda d: 0.6 * A.vut(d, 1, 1500, 6000)[:int(d * A.SR)] if d > 0.2 else np.zeros(int(d * A.SR)), 'gio': lambda d: A.gio(d, 1), 'chim': lambda d: A.chim(d, 1), 'de': lambda d: A.de(d, 1), 'dam-dong': lambda d: A.dam_dong(d, 1), 'lua': lambda d: np.concatenate([A.tach(1) * (i % 7 == 0) for i in range(int(d * 12.5))])[:int(d * SR)] if d > 0.2 else np.zeros(int(d * SR))}


# N6(a) backlog v04: hồ sơ giọng theo nhóm — edge-tts tiếng Việt chỉ có 2 giọng, nên tô thêm chất giọng lúc trộn (không cần tạo lại mp3)
NHOM_GIONG = {
    'gia': {'gia', 'ton', 'alg', 'tdn', 'pnt', 'bc', 'lln', 'dga', 'dhn', 'nvu', 'lgt', 'km', 'lgd'},      # lão nhân: run nhẹ, tối, hơi khàn
    'phan': {'tam', 'tsh', 'vt', 'bd', 'bd2', 'bd3', 'bt', 'lt', 'dhn', 'tdm1', 'tdtk', 'msh', 'tanh', 'lmd', 'vlg'},         # phản diện: dày trầm, vang lạnh
    'quai': {'tm', 'qn', 'qt', 'tk', 'na', 'bdvl', 'dtt', 'ls', 'cmt', 'tlb'},                             # quái/ thi khôi/ quan tài: đục, méo nhẹ, vang hang
    'nu_gia': {'lpn'},                                                          # nữ lớn tuổi: run nhẹ, tối
    'thieu': {'vl', 'vh', 'tsd', 'tl', 'ldx'},                                         # thiếu niên: sáng, gọn
}
def _loc_thap(x, fc):  # lọc thông thấp một cực
    a = np.exp(-2 * np.pi * fc / SR)
    try:
        from scipy.signal import lfilter; return lfilter([1 - a], [1, -a], x)
    except ImportError: pass
    y = np.empty_like(x); z = 0.0
    for i in range(0, len(x), 4096):  # theo khối cho nhanh (đủ cho giọng)
        seg = x[i:i + 4096]; out = np.empty_like(seg)
        for j, v in enumerate(seg): z = (1 - a) * v + a * z; out[j] = z
        y[i:i + 4096] = out
    return y
def chat_giong(x, vai):
    if len(x) < 10: return x
    t = np.arange(len(x)) / SR; g = [k for k, v in NHOM_GIONG.items() if vai in v]
    if 'gia' in g or 'nu_gia' in g:
        x = x * (1 + 0.1 * np.sin(2 * np.pi * 5.5 * t)); lp = _loc_thap(x, 3200); x = lp * 0.8 + x * 0.2
        pass  # 03/01: bỏ cộng nhiễu trắng theo giọng (gây rè/ tạp âm tập 52)
    if 'phan' in g:
        lp = _loc_thap(x, 260); x = x + lp * 0.6; x = vang(x, 0.09, 0.22, 3)
    if 'quai' in g:
        lp = _loc_thap(x, 900); x = np.tanh((x * 0.5 + lp * 0.9) * 1.8) / 1.4; x = vang(x, 0.16, 0.35, 4)
    if 'thieu' in g:
        lp = _loc_thap(x, 500); x = x + (x - lp) * 0.25
    return x


def main(tap):
    sd = os.path.join(HERE, 'shot', tap)
    T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8'))
    if T.get('am_v2', 'tron') or os.environ.get('AM_V2'):  # âm thanh v2 (am_tap2.py) — MẶC ĐỊNH cho mọi tập từ review vòng 17 (T04 đạt mặt 12 = 3); giọng cũ giữ nguyên, chỉ đổi lúc trộn. Muốn về cách cũ: "am_v2": false
        import am_tap2; return am_tap2.main(tap)
    G = json.load(open(os.path.join(sd, 'giong.json'), encoding='utf8'))
    dais = [G[m]['dai'] for m in T['shots']]; tong = sum(dais) + T.get('them_cuoi', 0)
    V = np.zeros(int(tong * SR) + SR); N = np.zeros_like(V); M = np.zeros_like(V); X = np.zeros_like(V)
    off = 0.0; nh = []  # các đoạn nhạc
    LG = []  # khoảng lặng (am.lang)
    NGAN_CUOI = [-1e9]
    for ma, d in zip(T['shots'], dais):
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8')); am = S.get('am', {})
        for l in G[ma]['thoai']:
            x = doc(os.path.join(HERE, l['file'])); x = x[int(l.get('cat', 0) * SR * 0.9):]
            x = chat_giong(x, l['vai'])
            if l.get('nghi'): x = vang(x * 0.85, 0.12, 0.3, 3)
            if l['vai'] == 'dan': x = vang(x, 0.07, 0.18, 2)
            sl = next((q for q in S.get('thoai', []) if q.get('text') == l['text']), {})
            if sl.get('vong'): x = vang(x * 0.7, 0.22, 0.45, 5)
            mix_into(V, x * sl.get('to', 1.0), off + l['at'] - 0.02)
        for ten, to in am.get('nen', []):
            if ten in NEN:
                sig = NEN[ten](d + 0.4); n = len(sig); tt = np.arange(n) / SR
                mix_into(N, to * sig * np.clip(np.minimum(tt / 0.2, (n / SR - tt) / 0.3), 0, 1), off - 0.2)
        for ti, *m in va_shot(S, d):  # khung va chạm → tiếng tự động; [t, mạnh, khung_khựng, kiểu nhe|nang|kiem|no] (cảnh đánh: tran_dau.py)
            mm = m[0] if m else 1
            if S.get('tran_tu_dong') is not False and not S.get('toc_do'): mm = max(0.3, mm)  # sàn lực như engine nangTran
            kieu = m[2] if len(m) > 2 and m[2] else (None if S.get('tran_tu_dong') is False else ('no' if mm >= 1.1 else 'nang' if mm >= 0.5 else 'kiem' if any(h.get('loai') in KIEM_FX for h in S.get('hu', [])) else 'nhe'))  # shot cũ: suy kiểu tiếng theo lực (như engine/trandau.js nangTran)
            if kieu: mix_into(X, min(1.0, 0.55 + 0.45 * mm) * A.va(kieu, 1), off + ti)
            else: mix_into(X, 0.6 * mm * A.trong(80, 40, 1.2, 1), off + ti); mix_into(X, 0.5 * mm * A.cop(1), off + ti); mix_into(X, 0.3 * mm * A.vut(0.35, 1, 800, 7000), off + ti - 0.3)
        for a_, b_ in am.get('lang', []): LG.append((off + a_, off + b_))  # khoảng lặng trước đòn quyết định: nhạc + nền gần tắt
        for s in am.get('sfx', []):
            ten, at, to = s[0], s[1], s[2] if len(s) > 2 else 0.5; dd = s[3] if len(s) > 3 else None
            if ten in ('chuong', 'chuong-cao', 'keng', 'huyen-ao', 'kiem-rung'):  # tiết chế tiếng ngân: ≤ 1 lần / 20 s (am-thanh.md)
                if off + at - NGAN_CUOI[0] < 20: continue
                NGAN_CUOI[0] = off + at
            if ten in SFX: mix_into(X, min(to, 0.35) * SFX[ten](dd) if ten in ('chuong', 'chuong-cao', 'huyen-ao') else to * SFX[ten](dd), off + at)
        k = am.get('nhac', nh[-1][2] if nh else 'im'); to = am.get('nhac_to', 0.5)
        if nh and nh[-1][2] == k and abs(nh[-1][3] - to) < 1e-6: nh[-1][1] = off + d
        else: nh.append([off, off + d, k, to])
        off += d
    for a, b, k, to in nh:
        if k == 'im': continue
        d = b - a + 0.6; x = A.nhac(k, d) * to; n = len(x); e = np.ones(n); f = int(0.4 * SR); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f)
        mix_into(M, x * e, a - 0.1)
    if LG:  # khoảng lặng: nhạc + nền xuống 8% (vào 0,06 s, ra 0,12 s) — tiếng động/ thoại giữ nguyên
        g = np.ones(len(M)); tt_ = np.arange(len(M)) / SR
        for a_, b_ in LG: g = np.minimum(g, 1 - 0.92 * np.clip(np.minimum((tt_ - a_ + 0.06) / 0.06, (b_ + 0.12 - tt_) / 0.12), 0, 1))
        M *= g; N *= g
    # nhạc/nền nhỏ lại khi có thoại
    ve = np.abs(V); w = int(0.25 * SR); cs = np.concatenate([[0], np.cumsum(ve)]); idx = np.arange(len(ve)); lo = np.clip(idx - w // 2, 0, len(ve)); hi = np.clip(idx + w // 2, 0, len(ve)); ve = (cs[hi] - cs[lo]) / np.maximum(1, hi - lo); duck = 1 - 0.45 * np.clip(ve * 12, 0, 1)
    # B1 (backlog v01): stereo — thoại + tiếng động ở giữa; nhạc/ nền mở rộng hai bên (trễ Haas lệch L/R, khử tương quan nhẹ)
    def tre(x, ms): n = int(SR * ms / 1000); return np.concatenate([np.zeros(n), x[:len(x) - n]])
    rong = (M * 0.9 + N * 0.8) * duck; giua = V * 1.0 + X * 0.9
    L = giua + rong * 0.85 + tre(rong, 11) * 0.3; R = giua + tre(rong, 17) * 0.85 - tre(rong, 5) * 0.15
    st = np.stack([L, R], 1); st = st / max(1e-9, np.abs(st).max()) * 0.5  # 03/01: bỏ bão hoà tanh cả bản trộn (méo), chừa −6 dBFS trước limiter
    od = os.path.join(HERE, 'khung-' + tap); os.makedirs(od, exist_ok=True); tho = os.path.join(od, 'am_tho.wav'); ra = os.path.join(od, 'am.wav')
    subprocess.run([FF, '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-y', tho], input=(st * 32767).astype(np.int16).tobytes(), check=True)
    # chuẩn âm 2 lượt: −14 LUFS, đỉnh thật −1.5 dBTP, LRA ≤ 11 (YouTube)
    LN = 'loudnorm=I=-14:TP=-1.5:LRA=11'
    r = subprocess.run([FF, '-hide_banner', '-i', tho, '-af', LN + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8', errors='ignore').stderr
    try:
        j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
        af = LN + f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    except Exception: af = LN
    # hai bước tách riêng: nối loudnorm với alimiter trong một chuỗi lọc làm ffmpeg lỗi 'Error reinitializing filters' ở vài tập
    giua_ = os.path.join(od, 'am_giua.wav'); subprocess.run([FF, '-v', 'error', '-i', tho, '-af', af, '-ar', str(SR), '-ac', '2', '-y', giua_], check=True)
    subprocess.run([FF, '-v', 'error', '-i', giua_, '-af', 'aresample=192000,alimiter=limit=0.84:attack=5:release=50:level=false', '-ar', str(SR), '-ac', '2', '-y', ra], check=True); os.remove(tho); os.remove(giua_)
    print('ok am.wav', round(tong, 1), 's')


if __name__ == '__main__':
    main(sys.argv[1])
