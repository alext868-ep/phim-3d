# Xử lý âm thanh chỉ bằng numpy (Mac chỉ có numpy): lọc, EQ, nén, vang không gian, pan, thì thầm, đài nội tâm.
import numpy as np

SR = 44100
_rng = np.random.default_rng(11)


def t_(d, sr=SR): return np.arange(int(d * sr)) / sr


# ---------- lọc theo phổ (FFT, không pha) ----------
def _bang(n, sr): return np.fft.rfftfreq(n, 1 / sr)


def eq(x, diem, sr=SR):
    """diem: [(f, dB, q)] chuông; ('hp', f) / ('lp', f) cắt mềm; ('ls'|'hs', f, dB) kệ thấp/cao."""
    if len(x) < 32: return x
    n = len(x); X = np.fft.rfft(x); f = _bang(n, sr); g = np.ones_like(f)
    lf = np.log2(np.maximum(f, 1))
    for d in diem:
        if d[0] == 'hp': g *= 1 / np.sqrt(1 + (d[1] / np.maximum(f, 1)) ** 4)
        elif d[0] == 'lp': g *= 1 / np.sqrt(1 + (f / d[1]) ** 4)
        elif d[0] in ('ls', 'hs'):
            s = 1 / (1 + np.exp(-(lf - np.log2(d[1])) * 4)); s = 1 - s if d[0] == 'ls' else s
            g *= 10 ** (d[2] * s / 20)
        else:
            fc, db, q = d; bw = 1 / max(q, 0.1); g *= 10 ** (db * np.exp(-((lf - np.log2(fc)) / bw) ** 2 * 2) / 20)
    return np.fft.irfft(X * g, n)


def hp(x, f, sr=SR): return eq(x, [('hp', f)], sr)
def lp(x, f, sr=SR): return eq(x, [('lp', f)], sr)
def bp(x, lo, hi, sr=SR): return eq(x, [('hp', lo), ('lp', hi)], sr)


# ---------- đường bao & nén ----------
def bao(x, cua=0.01, sr=SR):
    w = max(1, int(cua * sr)); cs = np.concatenate([[0], np.cumsum(x * x)]); i = np.arange(len(x))
    lo = np.clip(i - w // 2, 0, len(x)); hi = np.clip(i + w // 2 + 1, 0, len(x))
    return np.sqrt((cs[hi] - cs[lo]) / np.maximum(1, hi - lo))


def muot(e, tang=0.005, giam=0.12, sr=SR):
    """làm mượt đường bao gain: lên nhanh (tang), xuống chậm (giam) — xấp xỉ bằng hai lần trung bình trượt."""
    def tb(v, s):
        w = max(1, int(s * sr)); cs = np.concatenate([[0], np.cumsum(v)]); i = np.arange(len(v))
        lo = np.clip(i - w, 0, len(v)); return (cs[i + 1] - cs[lo]) / np.maximum(1, i + 1 - lo)
    return np.maximum(tb(e, tang), tb(e, giam) * 0.98)


def nen(x, nguong_db=-22, ti_le=2.5, sr=SR, bu=True):
    """nén nhẹ cho giọng (03/01: sửa méo) — đo RMS 30 ms, attack 10 ms, release 150 ms, tỉ lệ ≤ 3:1, bù tối đa +4 dB.
    Bản cũ đo 10 ms/ attack 3 ms → gain dao động trong từng chu kỳ giọng = rè, méo."""
    ti_le = min(ti_le, 3.0); e = bao(x, 0.03, sr) + 1e-9; db = 20 * np.log10(e)
    giam = np.where(db > nguong_db, (db - nguong_db) * (1 - 1 / ti_le), 0)
    g = 10 ** (-muot(giam, 0.010, 0.15, sr) / 20); y = x * g
    if bu: y *= 10 ** (min(4, np.mean(giam[e > 1e-4]) if np.any(e > 1e-4) else 0) / 20 * 0.7)
    return y


def cong_nhieu(x, nguong_db=-55, sr=SR):
    """giãn nhẹ (03/01): chỉ hạ ồn nền giữa câu tối đa 6 dB, chậm — không cắt đuôi chữ (bản cũ hạ 20 dB, attack 2 ms)."""
    e = bao(x, 0.04, sr) + 1e-9; db = 20 * np.log10(e)
    g = np.clip((db - nguong_db) / 12, 0, 1) * 0.5 + 0.5; return x * muot(g, 0.02, 0.30, sr)


def bao_hoa(x, muc=1.5): return np.tanh(x * muc) / np.tanh(muc)


# ---------- vang theo không gian (xung đáp ứng tự tổng hợp) ----------
KHONG_GIAN = {  # (RT60 s, trễ sớm ms, độ ướt, lọc cao Hz, mật độ phản xạ sớm)
    'kho': (0.0, 0, 0.0, 0, 0),
    'ngoai': (0.35, 18, 0.05, 5000, 3),     # ngoài trời khô
    'nui': (1.6, 60, 0.10, 4500, 2),        # núi/ vực: vọng xa
    'rung': (0.7, 25, 0.08, 4000, 6),
    'phong': (0.45, 7, 0.11, 7000, 10),     # trong nhà gỗ nhỏ
    'dai': (2.6, 30, 0.22, 6000, 8),        # đại điện rộng đá
    'hang': (3.2, 22, 0.30, 3500, 12),      # hang đá vang
    'huyen': (4.5, 40, 0.35, 5500, 6),      # ảo cảnh/ mộng
}


def xung_vang(rt, tre_ms, lc, mat, sr=SR, seed=3):
    if rt <= 0: return None
    r = np.random.default_rng(seed); n = int(sr * min(rt * 1.2, 6)); t = np.arange(n) / sr
    duoi = r.standard_normal(n) * np.exp(-6.9 * t / rt)
    duoi = lp(duoi, lc, sr); duoi[:int(tre_ms / 1000 * sr)] *= 0.2
    for k in range(mat):  # phản xạ sớm
        i = int((tre_ms * (0.5 + k * 0.6) + r.uniform(0, 4)) / 1000 * sr)
        if i < n: duoi[i] += r.choice([-1, 1]) * 0.6 * 0.82 ** k
    return duoi / np.sqrt((duoi ** 2).sum() + 1e-9)


def chap(x, h):
    n = len(x) + len(h); N = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[:n]


_IR = {}


def vang(x, khong='phong', uot=None, sr=SR, stereo=False):
    """trả về (khô + ướt) mono, hoặc (L, R) nếu stereo — đuôi vang hai kênh khác hạt để rộng."""
    rt, tre, w, lc, mat = KHONG_GIAN.get(khong, KHONG_GIAN['phong']); w = w if uot is None else uot
    if rt <= 0 or w <= 0: return (x, x) if stereo else x
    ks = (khong, sr)
    if ks not in _IR: _IR[ks] = (xung_vang(rt, tre, lc, mat, sr, 3), xung_vang(rt, tre * 1.13, lc, mat, sr, 5))
    hL, hR = _IR[ks]; pad = np.concatenate([x, np.zeros(len(hL))])
    wL = chap(x, hL)[:len(pad)]; dry = pad * (1 - w * 0.5)
    if not stereo: return dry + w * wL * 3.0
    wR = chap(x, hR)[:len(pad)]; return dry + w * wL * 3.0, dry + w * wR * 3.0


# ---------- pan (luật công suất đều) ----------
def pan(x, p):
    p = float(np.clip(p, -1, 1)); a = (p + 1) * np.pi / 4; return x * np.cos(a), x * np.sin(a)


# ---------- thì thầm: LPC, thay nguồn kích bằng tiếng hơi ----------
def _lpc(fr, p=18):
    r = np.correlate(fr, fr, 'full')[len(fr) - 1:len(fr) + p]
    if r[0] <= 1e-9: return np.r_[1, np.zeros(p)]
    a = np.zeros(p + 1); a[0] = 1; e = r[0]
    for i in range(1, p + 1):
        k = -(r[i] + a[1:i] @ r[i - 1:0:-1]) / e; a[1:i + 1] = a[1:i + 1] + k * np.r_[a[i - 1:0:-1], 1]; e *= 1 - k * k
        if e <= 0: break
    return a


def thi_tham(x, sr=SR, tron=0.15):
    """biến giọng thường thành thì thầm: giữ đường bao phổ (LPC) từng khung 20 ms, kích bằng nhiễu trắng."""
    N = int(0.02 * sr); H = N // 2; w = np.hanning(N); y = np.zeros(len(x) + N)
    for i in range(0, len(x) - N, H):
        fr = x[i:i + N] * w; g = np.sqrt((fr ** 2).mean())
        if g < 1e-5: continue
        a = _lpc(fr); ex = _rng.standard_normal(N)
        A = np.fft.rfft(a, 2 * N); E = np.fft.rfft(ex, 2 * N); out = np.fft.irfft(E / (A + 1e-6), 2 * N)[:N]
        out *= g / (np.sqrt((out ** 2).mean()) + 1e-9); y[i:i + N] += out * w
    y = hp(y[:len(x)], 400, sr) * 0.8 + tron * x
    return y


# ---------- hơi thở tổng hợp ----------
def hoi_tho(d=0.45, to=0.25, vao=True, sr=SR):
    n = int(d * sr); t = np.arange(n) / n; x = _rng.standard_normal(n)
    x = eq(x, [('hp', 300), ('lp', 5000), (1300, 6, 1.2), (2600, 3, 1.5)], sr)
    e = np.sin(np.pi * t) ** (1.5 if vao else 0.8) * (1 - 0.4 * t if vao else 1)
    return to * x / (np.abs(x).max() + 1e-9) * e


def dai_noi_tam(x, sr=SR):
    """độc thoại nội tâm: gần tai, ấm, cắt hai đầu dải, vọng ngắn kiểu 'trong đầu'."""
    y = eq(x, [('hp', 140), ('lp', 7500), (250, 2.5, 1.0), (3000, -2, 1.0)], sr)
    L = vang(y, 'huyen', 0.12, sr); return L[:len(x) + int(0.6 * sr)]


# ---------- đổi âm sắc (dời formant, giữ cao độ): k > 1 → giọng nhỏ/ trẻ/ mỏng; k < 1 → to con/ già/ dày ----------
def doi_formant(x, k, sr=SR, p=None, kep=True):
    """đổi âm sắc (dời formant, giữ cao độ) — 03/01: đường bao CEPSTRUM (lifter 1,2 ms) thay LPC, hệ số sửa kẹp 0,25–4.
    Đo khứ hồi (đổi k rồi 1/k) trên giọng tập 52: LPC 10–23 dB, cepstrum 28–35 dB → hết rè/ méo. k kẹp ±6 %."""
    k = float(np.clip(k, 0.94, 1.06)) if kep else float(k)
    if abs(k - 1) < 1e-3 or len(x) < 4096: return x
    N = 2048 if sr > 30000 else 1024; H = N // 4; w = np.hanning(N); y = np.zeros(len(x) + N); ws = np.zeros(len(x) + N)
    fq = np.arange(N // 2 + 1); src = np.clip(fq / k, 0, N // 2); lif = int(sr * 0.0012)
    for i in range(0, len(x) - N, H):
        fr = x[i:i + N] * w; X = np.fft.rfft(fr); m = np.abs(X) + 1e-9
        c = np.fft.irfft(np.log(m)); c[lif:-lif] = 0; env = np.exp(np.fft.rfft(c).real)
        g = np.clip(np.interp(src, fq, env) / env, 0.25, 4.0)
        y[i:i + N] += np.fft.irfft(X * g, N) * w; ws[i:i + N] += w * w
    y = y[:len(x)] / np.maximum(ws[:len(x)], 1e-3)
    return y * (np.sqrt((x ** 2).mean()) / (np.sqrt((y ** 2).mean()) + 1e-9))


def vang_uot(x, khong='phong', sr=SR):
    """chỉ phần ướt (L, R), cùng độ dài x + đuôi; dùng cho kênh gửi (send) của cả shot."""
    rt, tre, w, lc, mat = KHONG_GIAN.get(khong, KHONG_GIAN['phong'])
    if rt <= 0: z = np.zeros(len(x)); return z, z
    ks = (khong, sr)
    if ks not in _IR: _IR[ks] = (xung_vang(rt, tre, lc, mat, sr, 3), xung_vang(rt, tre * 1.13, lc, mat, sr, 5))
    hL, hR = _IR[ks]; return chap(x, hL), chap(x, hR)


def doi_cao_do(x, ti, sr=SR):
    """đổi cao độ theo tỉ lệ ti, giữ âm sắc: đọc lại nhanh/chậm (cao độ + formant + độ dài cùng đổi) rồi trả formant về.
    Độ dài thành len/ti — bộ đọc ngoài đã bù bằng length_scale (giong.toc_ngoai)."""
    if abs(ti - 1) < 1e-3: return x
    n = int(len(x) / ti); y = np.interp(np.arange(n) * ti, np.arange(len(x)), x)
    return doi_formant(y, 1 / ti, sr, kep=False)
