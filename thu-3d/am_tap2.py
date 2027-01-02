# TRỘN ÂM v2 (đạo diễn âm thanh 02/01/2027) — bật bằng "am_v2": true trong tap.json (am_tap.py tự chuyển sang đây).
#   python am_tap2.py tap-01 [--ra tep.wav]
# Lớp: THOẠI (EQ theo vai, nén, vang theo không gian, pan theo vị trí, hậu kỳ cảm xúc) · FOLEY/ FX (tự gắn theo hành động + hiệu ứng)
#      · NỀN môi trường liên tục (theo bối cảnh + giờ, nối mượt qua các cắt cảnh) · NHẠC cổ phong theo cảm xúc (vào/ ra mượt, nhường thoại).
# Chuẩn ra: stereo 48 kHz, −14 LUFS, đỉnh thật ≤ −1,5 dBTP.
import sys, os, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from am import soan as SO
from am import kho as KH
import am_tap as V1  # va_shot (phim-canh-danh)
from am import xu_ly as XL, tieng as TG, nhac as NH, tu_dong as TD, giong_vai as GVm
from am.xu_ly import SR
from am.tieng import mix

FF = os.environ.get('FFMPEG') or (r'C:\ProgramData\chocolatey\bin\ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
try:
    from giong import VAI as V1_VAI  # bảng vai cũ để suy formant cho vai không có trong giong_vai.GV
except Exception: V1_VAI = {}
from am import cam_xuc as CX
KHO = os.path.join(HERE, 'am', 'kho')  # tệp tải về (không commit) — có <tên>.wav thì dùng thay tiếng tự tổng hợp


def doc(f):
    raw = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def chuan(x, db):  # đưa RMS phần có tiếng về db
    m = np.abs(x) > 0.02 * (np.abs(x).max() + 1e-9); r = np.sqrt(np.mean(x[m] ** 2)) if m.any() else 1e-9
    return x * 10 ** (db / 20) / (r + 1e-12)


_KHO = {}


def tieng(ten, to, seed, d=None):
    x = KH.lay(ten, seed, d)  # tiếng thu thật CC0 (am/kho/<tên>/) nếu có
    if x is not None: return to * x
    f = os.path.join(KHO, ten + '.wav')
    if os.path.exists(f):
        if f not in _KHO: _KHO[f] = doc(f)
        x = _KHO[f]; return to * x / (np.abs(x).max() + 1e-9)
    x = TG.tieu_vat(ten, to, seed, d)
    if x is None:
        import am_tap as V1  # tên cũ (v1) vẫn chạy
        if ten in V1.SFX: x = to * V1.SFX[ten](d)
    return x


# ---------- lớp nền: mỗi loại một vòng lặp 24 s (L/R khác hạt → rộng), nối xuyên suốt tập ----------
NEN_HAM = {
    'la': lambda d, s: TG.dinh(XL.bp(np.random.default_rng(s).standard_normal(int(d * SR)), 1500, 7000)) * np.clip(TG.gio(d, 1, s + 3) * 4, 0, 1) ** 2,  # lá xào theo gió
    'nguoi': lambda d, s: TG.dam_dong(d, 1, s, 0.35) * 0.7,  # người qua lại xa
    'gio': lambda d, s: TG.gio(d, 1, s), 'gio-cao': lambda d, s: TG.gio(d, 1, s, 1.8), 'chim': lambda d, s: TG.chim(d, 1, s), 'trung': lambda d, s: TG.con_trung(d, 1, s),
    'suoi': lambda d, s: TG.suoi(d, 1, s), 'nuoc-xa': lambda d, s: TG.suoi(d, 1, s, 2.0), 'lua': lambda d, s: TG.lua(d, 1, s), 'mua': lambda d, s: TG.mua(d, 1, s),
    'dong': lambda d, s: TG.dam_dong(d, 1, s), 'phong': lambda d, s: TG.phong_nen(d, 1, s), 'phong-lon': lambda d, s: TG.phong_nen(d, 1, s, 1.6),
    'hang': lambda d, s: TG.hang_nen(d, 1, s), 'rung': lambda d, s: TG.chim(d, 0.6, s, (1, 2)) + 0.5 * TG.gio(d, 1, s + 7, 1.4), 'huyen': lambda d, s: XL.lp(TG.linh_khi(d, 1, s, -12), 3000) * 0.6,
    'banh-xe': lambda d, s: TG.dinh(XL.lp(np.random.default_rng(s).standard_normal(int(d * SR)), 400)) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * XL.t_(d))),
}
NHIEU_GIA = {'la', 'nguoi', 'dong'}  # nền tổng hợp từ nhiễu dải rộng — bỏ nếu không có tệp thu thật
NEN_CU = {'de': 'trung', 'dam-dong': 'dong', 'gio': 'gio', 'chim': 'chim', 'suoi': 'suoi', 'lua': 'lua'}
VONG = 24.0


def vong_lap(loai, seed, n):
    y = KH.nen(loai, n, seed)  # nền thu thật (am/kho/nen-<loại>/) nếu có
    if y is not None: return y
    d = VONG; x = NEN_HAM[loai](d + 2, seed); f = int(2 * SR); body = x[:int(d * SR)].copy()
    body[:f] = body[:f] * np.linspace(0, 1, f) + x[int(d * SR):int(d * SR) + f] * np.linspace(1, 0, f)  # nối vòng không vết
    body = body / (np.sqrt(np.mean(body ** 2)) + 1e-9) * 0.25
    reps = int(np.ceil(n / len(body))) + 1; return np.tile(body, reps)[:n]


def main(tap, ra=None):
    sd = os.path.join(HERE, 'shot', tap)
    T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8')); G = json.load(open(os.path.join(sd, 'giong.json'), encoding='utf8'))
    dais = [G[m]['dai'] for m in T['shots']]; tong = sum(dais) + T.get('them_cuoi', 0); n = int(tong * SR) + 2 * SR
    VL, VR, XLb, XR, WL, WR = (np.zeros(n) for _ in range(6)); ML, MR = np.zeros(n), np.zeros(n)
    nen_g = {}  # loại nền → đường gain theo thời gian
    LG = []  # khoảng lặng cảnh đánh (am.lang, phim-canh-danh)
    tiet = TD.TietChe(); VA = []; tu_tay = False  # nhạc đang dùng do người viết shot đặt?
    cues = []; tung = []; off = 0.0; cue_cu = T.get('nhac_dau'); seed = 0
    for si, (ma, d) in enumerate(zip(T['shots'], dais)):
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8')); am = S.get('am', {}) or {}
        kg, chan, nen = TD.boi_canh(S); gui = np.zeros(int((d + 4) * SR))  # kênh gửi vang của shot
        uot = {'ngoai': 0.06, 'nui': 0.09, 'rung': 0.07, 'phong': 0.07, 'dai': 0.13, 'hang': 0.17, 'huyen': 0.16}.get(kg, 0.06)  # 03/01: vang nhẹ đi ~5 dB (đục chữ)
        # --- thoại ---
        for l in G[ma]['thoai']:
            x = doc(os.path.join(HERE, l['file'])); x = x[int(max(0, l.get('cat', 0) - 0.04) * SR):]
            if not len(x): print('LỖI THIẾU GIỌNG', ma, l['file'], '—', l['text'][:40]); continue  # tệp chưa đẩy lên git: báo to, không vỡ cả tập
            sl = next((q for q in S.get('thoai', []) if q.get('text') == l['text']), {}); cam = l.get('cam') or sl.get('cam') or 'thuong'
            g, r_, p_, v_, kf, mau = GVm.lay(l['vai'], V1_VAI)
            if '-v2-' not in l['file']:  # giọng cũ (chế độ "tron"): đổi âm sắc + đoán cảm xúc ngay lúc trộn — không đổi độ dài, không phải render lại hình
                if abs(kf - 1) > 1e-3 and os.environ.get('AM_FORMANT', '1') != '0': x = XL.doi_formant(x, kf)  # 03/01 chiều: bật lại bằng cepstrum (sạch, ±6 %); tắt: AM_FORMANT=0 (LPC cũ gây méo tập 52)
                if not (l.get('cam') or sl.get('cam')): cam = CX.doan({**sl, 'text': l['text'], 'nghi': l.get('nghi')})
            x = XL.eq(x, [('hp', 75), (320, -2.0, 1.2), (3500, 2.0, 1.0), ('hs', 10000, 1.5)] + GVm.MAU.get(mau, []))
            if cam == 'thi-tham': x = XL.thi_tham(x) * 1.2
            elif cam == 'het': x = XL.eq(x, [(2500, 2, 1.0)])  # 03/01: bỏ bão hoà tanh (méo) — chỉ nhấn dải sáng
            elif cam in ('so', 'nghen'): x = x * (1 + 0.04 * np.sin(2 * np.pi * 6.5 * XL.t_(len(x) / SR)))[:len(x)]
            x = XL.eq(x, [('hp', 80)]); x = XL.cong_nhieu(XL.nen(x, -24, 2.5)); x = chuan(x, -20 + 3 * (sl.get('to', 1.0) - 1))
            at = off + l['at'] - 0.04
            if cam in ('tho-doc', 'het', 'so'): b = XL.hoi_tho(0.42, 1, True); mix(VL, chuan(b, -34) , at - 0.5); mix(VR, chuan(b, -34), at - 0.5)
            if cam == 'tho-doc': b = XL.hoi_tho(0.5, 1, False); mix(VL, chuan(b, -33), at + len(x) / SR + 0.05); mix(VR, chuan(b, -33), at + len(x) / SR + 0.05)
            if l.get('nghi') or sl.get('vong'):  # độc thoại nội tâm / tiếng vọng: giữa, đài nội tâm
                y = XL.dai_noi_tam(x) if l.get('nghi') else XL.vang(x, 'huyen', 0.4)
                mix(VL, y, at); mix(VR, y, at); continue
            if l['vai'] == 'dan':  # dẫn truyện: khô, ấm, giữa
                y = XL.eq(x, [(160, 1.5, 1.0)]); mix(VL, y * 0.97, at); mix(VR, y * 0.97, at); continue
            p = TD.pan_nv(S, l.get('nv'), l['at'], 0.35); a, b = XL.pan(x, p); mix(VL, a * 1.2, at); mix(VR, b * 1.2, at)
            mix(gui, x * uot, at - off)
        # --- foley / fx tự động + khai báo tay ---
        S['_dai'] = d; ev = TD.su_kien(S, chan); phap = TD.la_phap(S)
        ev = TD.gon(ev)  # 03/01: hiệu ứng lặp (8 vệt sáng/ shot, nhiều người cưỡi ngựa) → mỗi tiếng ≤ 2 lần/ shot, cách ≥ 0,4 s; vó ngựa 1 vòng
        for s in am.get('sfx', []):
            ev.append((s[1], s[0], s[2] if len(s) > 2 else 0.5, {'d': s[3]} if len(s) > 3 else {}, None))
        for k, (t, ten, to, ts, nv) in enumerate(ev):
            if t > d + 0.5: continue
            if ten == 'buoc-chuoi':
                for j, (tb, sig) in enumerate(TG.chuoi_buoc(t, ts['t1'], ts['nhip'], ts['nen'], 1.0, seed + k)):
                    that = KH.lay('buoc-' + ts['nen'], seed + k * 31 + j)  # bước chân thu thật theo nền
                    if that is not None: sig = that * (0.8 + 0.2 * ((j * 7919) % 5) / 4)
                    p = TD.pan_nv(S, nv, tb, 0.55); sg = chuan(sig, -33) * min(1.0, to / 0.35); a, b = XL.pan(sg, p)
                    mix(XLb, a, off + tb); mix(XR, b, off + tb); mix(gui, sg * uot * 0.8, tb)
                continue
            if not tiet.cho(ten, off + t, phap): continue  # ≤ 1 tiếng ngân / 20 s (pháp thuật: / 4 s)
            x = tieng(ten, 1.0, seed + k, ts.get('d'))
            if x is None: continue
            x = chuan(x, -24 if ten in TD.CHINH else -32) * min(1.0, to / 0.45); p = TD.pan_nv(S, nv, t, 0.6) if nv else 0.0; a, b = XL.pan(x, p)  # chính −4 dB, phụ ≥ −12 dB so với thoại
            mix(XLb, a, off + t); mix(XR, b, off + t); mix(gui, x * uot * 1.2, t)
        wl, wr = XL.vang_uot(gui, kg); mix(WL, wl, off); mix(WR, wr, off)
        # --- nền ---
        cac = {}
        for loai, to in nen: cac[loai] = max(cac.get(loai, 0), to)
        for ten, to in am.get('nen', []):
            if ten in NEN_CU: cac[NEN_CU[ten]] = max(cac.get(NEN_CU[ten], 0), to)
        for e in S.get('hu') or []:
            if isinstance(e, dict) and e.get('loai') in ('xe-ngua',): cac['banh-xe'] = max(cac.get('banh-xe', 0), 0.1)
            if isinstance(e, dict) and e.get('loai') in ('dam-nguoi',): cac['dong'] = max(cac.get('dong', 0), 0.1)
            if isinstance(e, dict) and e.get('loai') == 'mua': cac['mua'] = max(cac.get('mua', 0), 0.12 * float(e.get('manh', 1) or 1))  # 03/01: cảnh mưa có tiếng mưa
        for loai, to in cac.items():
            if loai not in NEN_HAM: continue
            if loai in NHIEU_GIA and not KH.co('nen-' + loai): continue  # 03/01: lớp nhiễu tổng hợp (lá/ người/ đám đông) nghe như tạp âm → chỉ dùng khi có bản thu thật
            gg = nen_g.setdefault(loai, np.zeros(n)); a, b = int(off * SR), min(n, int((off + d) * SR)); gg[a:b] = np.maximum(gg[a:b], to)
        # --- nhạc theo cảm xúc ---
        for a_, b_ in am.get('lang', []): LG.append((off + a_, off + b_))
        if 'nhac' in am: cue_cu = TD.NHAC_CU.get(am['nhac'], am['nhac']); cue = cue_cu; tu_tay = True
        elif cue_cu is None: cue = TD.nhac_tu_chon(S); am = {**am, 'nhac_to': am.get('nhac_to', 0.35)}  # chưa ai đặt nhạc → tự chọn theo bối cảnh
        else: cue = cue_cu
        if 'nhac' not in am and not TD.la_danh(S):  # cảm xúc đoạn theo thoại: Tư Đồ Nam → chủ đề ngạo; câu buồn → bi; Vương Lâm nội tâm → chủ đề VL
            ls = G[ma]['thoai']; cs = [(l.get('cam') or CX.doan({'text': l['text'], 'nghi': l.get('nghi')})) for l in ls]
            if any(l['vai'] == 'tdn' for l in ls): cue = 'tu-do-nam'
            elif cs and sum(c_ in ('buon', 'nghen') for c_ in cs) * 2 >= len(cs): cue = 'buon'
            elif any(l['vai'] in ('vl', 'vl4') and l.get('nghi') for l in ls) and cue in ('em', 'lang', 'tram', 'huyen', 'tu-luyen', None): cue = 'vuong-lam'
            else:
                cc, nn = TD.cam_chu(S, ls)  # đọc chữ dẫn truyện/ thoại + hành động (tĩnh toạ → tu luyện)
                if cc and cue != 'im' and (nn >= 2 or not tu_tay): cue = cc  # nhạc do người viết shot đặt thì chỉ đổi khi chữ rõ (≥ 2 từ)
        for ti, *m_ in V1.va_shot(S, d): VA.append(off + ti)
        tung.append([off, off + d, cue, am.get('nhac_to'), TD.la_danh(S) and 'nhac' not in am, 'nhac' in am])
        off += d; seed += 101
    # cảnh đánh: từ đòn đầu tới đòn cuối (hở ≤ 12 s) giữ liền nhạc chiến đấu, rồi trả về nhạc cũ
    idx = [i for i, x in enumerate(tung) if x[4]]
    for a, b in zip(idx, idx[1:]):
        if tung[b][0] - tung[a][1] <= 12:
            for i in range(a + 1, b): tung[i][4] = True
    # nhạc không đổi theo từng shot: đoạn cảm xúc < 8 s (trừ chiến/ im/ đặt tay) nhập vào đoạn trước
    for i in range(1, len(tung)):
        if tung[i][4] or tung[i][2] in ('im', 'chien'): continue
        j = i; dai_ = 0
        while j < len(tung) and tung[j][2] == tung[i][2] and not tung[j][4]: dai_ += tung[j][1] - tung[j][0]; j += 1
        if dai_ < 8 and tung[i - 1][2] not in ('im',) and not tung[i - 1][4] and not tung[i][5]:
            for q in range(i, j): tung[q][2] = tung[i - 1][2]
    for a0, b0, cue, to, danh, _tay in tung:
        cue = 'chien' if danh else cue; to = to if to is not None else (0.55 if cue == 'chien' else 0.45)
        if cues and cues[-1][2] == cue and abs(cues[-1][3] - to) < 0.08: cues[-1][1] = b0
        else: cues.append([a0, b0, cue, to])
    # nền: gain mượt (0,6 s) nhân vòng lặp
    NL, NR = np.zeros(n), np.zeros(n); ker = np.hanning(61) / np.hanning(61).sum(); buoc = SR // 100  # làm mượt ở 100 Hz rồi nội suy
    for i, (loai, gg) in enumerate(nen_g.items()):
        th = np.convolve(gg[::buoc], ker, 'same'); th = np.concatenate([th[50:], np.full(50, th[-1])])  # J-cut: nền cảnh sau vào sớm 0,5 s
        gs = np.interp(np.arange(n), np.arange(len(th)) * buoc, th)
        NL += gs * vong_lap(loai, 50 + i, n); NR += gs * vong_lap(loai, 90 + i, n)
    # nhạc TỰ SOẠN (am/soan.py: MIDI ngũ cung → FluidSynth + GeneralUser GS); máy thiếu FluidSynth thì dùng nhạc tổng hợp cũ
    if SO.co_san() and not os.environ.get('NHAC_CU'):
        ds = [{'t0': a, 't1': b, 'cam': k, 'to': to, 'va': [v for v in VA if a <= v < b]} for a, b, k, to in cues if k != 'im']
        import hashlib as _h; mid = SO.soan(ds, tong, seed=int(_h.md5(tap.encode()).hexdigest()[:6], 16)); od_ = os.path.join(HERE, 'khung-' + tap); os.makedirs(od_, exist_ok=True)
        wv = os.path.join(od_, 'nhac-' + _h.md5(mid).hexdigest()[:10] + '.wav')
        if not os.path.exists(wv): SO.phoi(mid, wv)
        raw = subprocess.run([FF, '-v', 'error', '-i', wv, '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
        mm = np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float64) / 32768; k_ = min(n, len(mm))
        nz_ = np.abs(mm[:, 0]) > 1e-3; rr = np.sqrt(np.mean(mm[nz_] ** 2)) if nz_.any() else 1
        g_ = 10 ** (-29 / 20) / (rr + 1e-9); ML[:k_] += mm[:k_, 0] * g_; MR[:k_] += mm[:k_, 1] * g_
        for a, b, k, to in cues:  # 'im' = khoảng lặng có chủ đích: tắt hẳn nhạc
            if k == 'im':
                i0, i1 = int(a * SR), min(n, int(b * SR)); f_ = min(int(0.8 * SR), max(1, (i1 - i0) // 3)); e_ = np.zeros(i1 - i0); e_[:f_] = np.linspace(1, 0, f_)
                ML[i0:i1] *= e_; MR[i0:i1] *= e_
    else:
        for i, (a, b, k, to) in enumerate(cues):
            if k == 'im' or b - a < 1.0: continue
            L, R = NH.nhac(k, b - a + 1.5, seed=i, to=1.0); g = 10 ** ((-31 + 14 * np.log10(max(to, 0.05) / 0.45)) / 20)
            rl = np.sqrt(np.mean(L ** 2) + 1e-12); L, R = L / rl * g, R / rl * g
            wl, wr = XL.vang_uot(L * 0.5 + R * 0.5, 'dai')
            mix(ML, L, a - 0.5); mix(MR, R, a - 0.5); mix(ML, wl * 0.18, a - 0.5); mix(MR, wr * 0.18, a - 0.5)
    if LG:  # khoảng lặng trước đòn quyết định / trước khi đại chiêu bung: nhạc + nền xuống 8% (vào 0,06 s, ra 0,12 s)
        tt_ = np.arange(n) / SR; g_ = np.ones(n)
        for a_, b_ in LG: g_ = np.minimum(g_, 1 - 0.92 * np.clip(np.minimum((tt_ - a_ + 0.06) / 0.06, (b_ + 0.12 - tt_) / 0.12), 0, 1))
        ML *= g_; MR *= g_; NL *= g_; NR *= g_
    # nhường thoại (ducking): nhạc −9 dB, nền −4 dB dưới lời
    ve = XL.bao(VL + VR, 0.05); c = np.clip((20 * np.log10(ve + 1e-9) + 45) / 15, 0, 1); c = XL.muot(c, 0.06, 0.5)
    dm = 10 ** (-12 * c / 20); dn = 10 ** (-6 * c / 20); dx = 10 ** (-6 * c / 20)  # nhường thoại: nhạc −12 dB, nền −6, tiếng động −6
    # GAIN STAGING tự động (03/01, tập 52: nền/ nhạc to ngang thoại): đo thoại lúc có lời rồi ép từng lớp dưới ngưỡng
    sp = c > 0.5; tt_n = int(tong * SR); sp[tt_n:] = False; khong = ~sp; khong[tt_n:] = False
    def r_(a, m): return np.sqrt(np.mean(a[m] ** 2)) + 1e-12 if m.any() else 1e-12
    vt = r_(VL + VR, sp) / 2
    NL = XL.eq(NL, [('hp', 100), ('lp', 9000)]); NR = XL.eq(NR, [('hp', 100), ('lp', 9000)])  # nền: bỏ ù trầm + xì dải cao
    ML = XL.eq(ML, [('hp', 45)]); MR = XL.eq(MR, [('hp', 45)])
    def ep(Lx, Rx, d_, tr_db, ng_db):  # hệ số để lớp ≤ thoại + tr_db (lúc có lời) và ≤ thoại + ng_db (ngoài lời)
        a = r_((Lx + Rx) / 2 * d_, sp); b = r_((Lx + Rx) / 2, khong)
        return min(1.0, vt * 10 ** (tr_db / 20) / a, vt * 10 ** (ng_db / 20) / b)
    if sp.any(): kn = ep(NL, NR, dn, -18, -14); km = ep(ML, MR, dm, -12, -6); kx = ep(XLb, XR, dx, -12, +2); kw = min(1.0, vt * 10 ** (-20 / 20) / r_((WL + WR) / 2, sp))
    else: kn = km = kx = kw = 1.0  # đoạn KHÔNG có thoại (mẫu cảnh đánh…): giữ nguyên mức, không ép theo thoại (trước đây ra hệ số 0 → câm)
    NL, NR, ML, MR, XLb, XR, WL, WR = NL * kn, NR * kn, ML * km, MR * km, XLb * kx, XR * kx, WL * kw, WR * kw
    KIEM = {'thoai_db': 20 * np.log10(vt), 'nen_duoi_thoai': 20 * np.log10(vt / r_((NL + NR) / 2 * dn, sp)), 'nhac_duoi_thoai': 20 * np.log10(vt / r_((ML + MR) / 2 * dm, sp)),
            'tieng_dong_duoi_thoai': min(60.0, 20 * np.log10(vt / r_((XLb + XR) / 2 * dx, sp))), 'vang_duoi_thoai': 20 * np.log10(vt / r_((WL + WR) / 2, sp)), 'he_so': [kn, km, kx, kw]}
    L = VL + XLb * dx + WL + NL * dn + ML * dm; R = VR + XR * dx + WR + NR * dn + MR * dm
    L = XL.eq(L, [('hp', 30)]); R = XL.eq(R, [('hp', 30)])
    if os.environ.get('AM_DO'):  # đo từng lớp (RMS dBFS trước chuẩn hoá) để cân mix
        for ten, a in (('thoai', VL), ('foley', XLb), ('vang', WL), ('nen', NL * dn), ('nhac', ML * dm)): print(f'  {ten:6s} {rms_db(a[:int(tong * SR)]):6.1f} dB')
    st = np.stack([L, R], 1)[:int(tong * SR)]; st = st / max(1e-9, np.abs(st).max()) * 0.5  # đỉnh −6 dBFS trước loudnorm/ limiter (headroom)
    od = os.path.join(HERE, 'khung-' + tap); os.makedirs(od, exist_ok=True); tho = os.path.join(od, 'am_tho.wav'); ra = ra or os.path.join(od, 'am.wav')
    subprocess.run([FF, '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-y', tho], input=(st * 32767).astype(np.int16).tobytes(), check=True)
    LN = 'loudnorm=I=-14:TP=-1.5:LRA=11'
    r = subprocess.run([FF, '-hide_banner', '-i', tho, '-af', LN + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8', errors='ignore').stderr
    try:
        j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
        if 'inf' in str(j['input_i']): raise ValueError('lặng')  # đoạn im hoàn toàn → không chuẩn hoá (loudnorm lỗi với -inf)
        af = LN + f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    except Exception: af = LN
    giua_ = os.path.join(od, 'am_giua.wav'); subprocess.run([FF, '-v', 'error', '-i', tho, '-af', af, '-ar', '48000', '-ac', '2', '-y', giua_], check=True)  # hai bước: tránh lỗi 'reinitializing filters' (như am_tap.py)
    subprocess.run([FF, '-v', 'error', '-i', giua_, '-af', 'aresample=192000,aformat=sample_fmts=dbl:channel_layouts=stereo,alimiter=limit=0.84:attack=5:release=50:level=false', '-ar', '48000', '-ac', '2', '-y', ra], check=True); os.remove(tho); os.remove(giua_)
    if not sp.any(): KIEM = {'khong_thoai': 1.0, 'he_so': KIEM['he_so']}  # không có tỉ lệ dưới thoại để kiểm
    json.dump({k: (round(v, 2) if isinstance(v, float) else [round(float(q), 3) for q in v]) for k, v in KIEM.items()}, open(os.path.join(od, 'am-kiem.json'), 'w'), ensure_ascii=False)
    try:  # 03/01: nguồn âm cho thẻ ghi công + tóm tắt âm thanh cho phiên review (kiem/tap-NN-am.txt)
        json.dump({'nhac_tu_soan': bool(SO.co_san() and not os.environ.get('NHAC_CU')), 'tieng_that': bool(KH.ds('keng-va') or KH.ds('buoc-da'))}, open(os.path.join(od, 'am-nguon.json'), 'w'))
        kd = os.path.join(HERE, 'kiem'); os.makedirs(kd, exist_ok=True)
        tt = [f'ÂM {tap}: không có thoại' if 'khong_thoai' in KIEM else f'ÂM {tap}: không có thoại' if 'khong_thoai' in KIEM else f'ÂM {tap}: {round(tong, 1)} s · thoại {KIEM["thoai_db"]:.1f} dB · nền −{KIEM["nen_duoi_thoai"]:.1f} · nhạc −{KIEM["nhac_duoi_thoai"]:.1f} · tiếng động −{KIEM["tieng_dong_duoi_thoai"]:.1f} dB dưới thoại',
              'NHẠC: ' + ' · '.join(f'{int(a_ // 60)}:{int(a_ % 60):02d} {k}' for a_, _, k, _ in cues)]
        open(os.path.join(kd, tap + '-am.txt'), 'w', encoding='utf8').write(chr(10).join(tt) + chr(10))
    except Exception as e: print('tóm tắt âm bỏ qua:', e)
    print('ok am v2', ra, round(tong, 1), 's', 'nhạc:', ' → '.join(f'{k}' for _, _, k, _ in cues))


if __name__ == '__main__':
    a = sys.argv[1:]; ra = a[a.index('--ra') + 1] if '--ra' in a else None
    main(a[0], ra)
