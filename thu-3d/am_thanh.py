# Thư viện âm thanh tự tạo bằng numpy (không dùng tệp ngoài -> không vướng bản quyền)
import numpy as np

SR = 44100
rng = np.random.default_rng(7)
NGU = [0, 2, 4, 7, 9]  # ngũ cung


def t_(d): return np.arange(int(d * SR)) / SR


def env(n, a=0.01, r=0.1, sus=1.0):
    e = np.full(n, sus, dtype=np.float64); na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na: e[:na] = np.linspace(0, sus, na)
    if nr: e[n - nr:] *= np.linspace(1, 0, nr)
    return e


def mix_into(buf, sig, at):
    i = int(at * SR)
    if i >= len(buf) or i + len(sig) <= 0: return
    s0 = max(0, -i); i = max(0, i); n = min(len(buf) - i, len(sig) - s0)
    buf[i:i + n] += sig[s0:s0 + n]


def loc_pho(x, lo=0, hi=SR / 2):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def nhieu(d, lo=0, hi=SR / 2):
    x = loc_pho(rng.standard_normal(max(16, int(d * SR))), lo, hi); return x / (np.abs(x).max() + 1e-9)


def hz(n): return 440.0 * 2 ** (n / 12)


def sao(f, d, to=0.35):  # sáo trúc
    t = t_(d); vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / 0.4, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph) + 0.06 * nhieu(d, f * 0.8, f * 3)
    return to * s * env(len(t), 0.07, min(0.25, d * 0.4))


def dan_tranh(f, d=1.6, to=0.3):  # gảy dây
    t = t_(d); s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (2.5 + m)) for m, a in ((1, 1), (2, .45), (3, .25), (4, .12)))
    return to * s * env(len(t), 0.003, 0.2)


def nen(fs, d, to=0.12):  # đệm pad
    t = t_(d); s = np.zeros(len(t))
    for f in fs:
        for det in (-0.25, 0.25): s += np.sin(2 * np.pi * (f + det) * t) + 0.2 * np.sin(4 * np.pi * (f + det) * t)
    return to * s / max(1, len(fs)) * env(len(t), min(1.2, d / 3), min(1.2, d / 3))


def chuong(f=880, d=3.0, to=0.25):
    t = t_(d); s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dc) for m, a, dc in ((1, 1, 1.2), (2.76, .5, 2.2), (5.4, .3, 3.5), (8.93, .15, 5)))
    return to * s * env(len(t), 0.002, 0.3)


def trong(f0=110, f1=50, d=0.9, to=0.8):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 12)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) + 0.3 * nhieu(d, 50, 900) * np.exp(-t * 30)
    return to * s


def go(f=600, to=0.4):  # gõ gỗ / mõ
    t = t_(0.25); return to * (np.sin(2 * np.pi * f * t) * np.exp(-t * 40) + 0.4 * nhieu(0.25, 800, 5000) * np.exp(-t * 80))


def vut(d=1.2, to=0.6, lo=300, hi=5000):
    x = nhieu(d, lo, hi); n = len(x); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 3; return to * x * e


def gio(d, to=0.3):
    x = nhieu(d, 80, 900); t = t_(d); am = 0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * t + 1) * np.sin(2 * np.pi * 0.07 * t)
    return to * x * am * env(len(t), 0.5, 0.5)


def chim(d, to=0.2):
    out = np.zeros(int(d * SR)); at = 0.2
    while at < d - 0.5:
        for k in range(rng.integers(2, 5)):
            tt = t_(0.08); f = 3200 + 1200 * np.sin(np.pi * tt / 0.08) + rng.uniform(-300, 300)
            mix_into(out, to * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.08), at + k * 0.11)
        at += rng.uniform(0.8, 1.8)
    return out


def de(d, to=0.1):  # dế
    t = t_(d); car = np.sin(2 * np.pi * 4300 * t); gate = (np.sin(2 * np.pi * 28 * t) > 0.2) * (np.sin(2 * np.pi * 1.3 * t + rng.random()) > -0.3)
    return to * car * gate * env(len(t), 0.3, 0.3)


def ga_gay(to=0.35):
    out = np.zeros(int(1.6 * SR))
    for k, (f0, f1, d) in enumerate(((600, 900, 0.18), (900, 1100, 0.16), (1100, 750, 0.7))):
        t = t_(d); f = np.linspace(f0, f1, len(t)); ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * env(len(t), 0.02, 0.08)
        mix_into(out, to * s, [0, 0.2, 0.38][k])
    return out


def vo_ngua(d, nhip=0.5, to=0.45):
    out = np.zeros(int(d * SR)); b = 0.0
    while b < d - 0.1:
        for off in (0, 0.09, 0.2): mix_into(out, go(180 + rng.uniform(-20, 20), to * (0.6 + 0.4 * rng.random())), b + off)
        b += nhip
    return out


def ngua_hi(to=0.4):
    t = t_(1.1); f = 700 + 250 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 1.5) - 250 * t
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * nhieu(1.1, 800, 4000)
    return to * s * env(len(t), 0.05, 0.4) * 0.6


def banh_xe(d, to=0.15): return to * nhieu(d, 60, 400) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t_(d)))


def bat_dua(d=2.5, to=0.25):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 2.5)):
        tt = t_(0.15); f = rng.uniform(2200, 4200); mix_into(out, to * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 45), rng.random() * (d - 0.2))
    return out


def tach(to=0.5): t = t_(0.08); return to * nhieu(0.08, 1500, 9000) * np.exp(-t * 90)


def cop(to=0.6): t = t_(0.3); return to * (np.sin(2 * np.pi * 95 * t) * np.exp(-t * 25) + 0.5 * nhieu(0.3, 100, 1500) * np.exp(-t * 40))


def tim(d, to=0.8):
    out = np.zeros(int(d * SR)); b = 0.1
    while b < d - 0.3:
        for off, a in ((0, 1), (0.16, 0.7)): t = t_(0.2); mix_into(out, to * a * np.sin(2 * np.pi * 55 * t) * np.exp(-t * 22), b + off)
        b += 0.82
    return out


def dam_dong(d, to=0.25): x = nhieu(d, 250, 2500) * (0.6 + 0.4 * nhieu(d, 1, 8)); return to * x * env(len(x), 0.5, 0.5)


def cuoi_xa(d=2.0, to=0.15):
    out = np.zeros(int(d * SR))
    for k in range(6):
        t = t_(0.12); f = 260 + 40 * rng.random(); mix_into(out, to * np.sin(2 * np.pi * f * t) * np.sin(np.pi * t / 0.12) * (1 + 0.3 * nhieu(0.12, 300, 2000)), 0.2 + k * 0.17)
    return loc_pho(out, 100, 1800)


def huyen_ao(d=3.0, to=0.2):
    t = t_(d); s = nen([hz(-9), hz(-2), hz(3), hz(10)], d, 1.0) * 0.5
    s += 0.4 * nhieu(d, 3000, 9000) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)) * 0.2
    return to * s


def giai_dieu(d, goc, nhip=(0.5, 1.5), quang=(0, 9), to=0.3, nghi=0.2, nhac_cu=sao):
    out = np.zeros(int(d * SR)); at = 0.3; i = 4
    while at < d - 0.6:
        L = float(rng.choice(np.arange(nhip[0], nhip[1] + 1e-6, 0.25))); L = min(L, d - at - 0.2)
        i = int(np.clip(i + rng.integers(-2, 3), quang[0], quang[1]))
        if rng.random() > nghi: mix_into(out, nhac_cu(hz(goc + NGU[i % 5] + 12 * (i // 5)), L * 1.05, to), at)
        at += L
    return out


def hop_am(d, cac, to=0.12, moi=4.0):
    out = np.zeros(int(d * SR)); at = 0.0; k = 0
    while at < d:
        L = min(moi + 1.0, d - at)
        if L < 0.3: break
        mix_into(out, nen([hz(n) for n in cac[k % len(cac)]], L, to), at); at += moi; k += 1
    return out


AM = [(-24, -12, -9, -5), (-28, -16, -12, -9), (-21, -9, -5, -2), (-26, -14, -10, -7)]


def nhac(kieu, d):
    n = int(d * SR); out = np.zeros(n)
    if kieu.startswith('tran-'): return nhac_tran(kieu, d)
    if kieu == 'huyen':
        out += nen([hz(-33), hz(-26)], d, 0.18)  # 02/01: bỏ chuông 'ting' đầu đoạn
    elif kieu == 'em':
        out += hop_am(d, AM, 0.09); out += giai_dieu(d, 0, (0.75, 1.5), to=0.2)
    elif kieu == 'lang':
        out += nen([hz(-24), hz(-17), hz(-12)], d, 0.09); out += giai_dieu(d, 5, (0.5, 1.0), (2, 9), 0.1, 0.35, dan_tranh)
    elif kieu == 'le-hoi':
        out += hop_am(d, [(-21, -9, -5, -2), (-26, -14, -10, -7)], 0.08, 2.0); out += giai_dieu(d, 3, (0.25, 0.5), (2, 10), 0.18, 0.1)
        b = 0.0
        while b < d - 0.2: mix_into(out, trong(330, 180, 0.25, 0.2), b); mix_into(out, go(800, 0.12), b + 0.25); b += 0.5
    elif kieu == 'cang':
        t = t_(d); out += 0.14 * (np.sin(2 * np.pi * hz(-36) * t) + 0.5 * np.sin(2 * np.pi * hz(-29) * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t)) * env(n, 0.5, 0.5)
        out += nen([hz(-11), hz(-10)], d, 0.03); b = 0.3
        while b < d: mix_into(out, trong(90, 45, 0.9, 0.3), b); b += 2.0
    elif kieu == 'buon':
        out += hop_am(d, [(-24, -17, -12), (-29, -17, -12), (-26, -19, -14)], 0.08, 3.0); out += giai_dieu(d, -3, (1.0, 2.0), (3, 8), 0.2, 0.15)
    elif kieu == 'dang':  # nhạc dâng (quyết tâm)
        out += hop_am(d, [(-24, -12, -5), (-22, -10, -3), (-19, -7, 0)], 0.1, max(1.0, d / 3)); out += giai_dieu(d, 0, (0.5, 0.75), (4, 11), 0.2, 0.05)
        b = 0.0
        while b < d: mix_into(out, trong(100, 50, 0.7, 0.25 * (0.5 + b / d)), b); b += 0.5
    elif kieu == 'ket':  # trống dồn kết tập
        out += nen([hz(-24), hz(-17), hz(-12), hz(-5)], d, 0.12); b = 0.0; step = 0.5
        while b < d - 0.3: mix_into(out, trong(110, 50, 0.6, 0.35 + 0.4 * b / d), b); b += step; step = max(0.12, step * 0.88)
        out += giai_dieu(d, 7, (0.25, 0.5), (4, 11), 0.18, 0.05)
    elif kieu == 'tram':
        t = t_(d); out += nen([hz(-31), hz(-24), hz(-19)], d, 0.12) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.3 * t))
    return out


# ---------- CẢNH ĐÁNH (phim-canh-danh 02/01/2027) — dùng với shot/tran_dau.py ----------
def whoosh(d=0.35, to=0.8):  # vút theo tốc độ: đòn nhanh → ngắn, sắc, cao; đòn chậm/ nặng → dài, trầm, dày
    d = max(0.08, d); k = min(1.0, 0.35 / d); x = nhieu(d, 120 + 700 * k, 2500 + 5000 * k); n = len(x); u = np.linspace(0, 1, n)
    e = (u ** 1.6) * np.exp(-((u - 0.7) / 0.25) ** 2) + 0.05; return to * x * e / e.max()


def kiem_rung(d=1.6, to=0.5):  # tiếng kiếm ngân (kim loại rung, hơi lệch tần → rung)
    t = t_(d); s = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, a, dc in ((hz(26), 1, 1.8), (hz(26) * 1.006, .7, 1.9), (hz(33) * 2.41, .35, 3.2), (hz(38) * 3.9, .2, 5)))
    return to * s * (0.75 + 0.25 * np.sin(2 * np.pi * 7 * t)) * env(len(t), 0.004, 0.2)


def tu_luc(d=2.5, to=0.6):  # tụ lực: âm dâng (cao dần + dày dần), kết bằng hụt hơi ngắn
    t = t_(d); u = t / d; f = hz(-30) * (1 + 3 * u ** 2); s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    s = s * (0.2 + 0.8 * u ** 1.5) + 0.6 * nhieu(d, 800, 8000) * u ** 3; return to * s * env(len(t), 0.2, 0.05)


def hut(d=0.5, to=0.6):  # hút khí ngược trước đòn quyết định (nhiễu phồng rồi tắt phụt)
    u = np.linspace(0, 1, int(d * SR)); return to * nhieu(d, 300, 6000) * u ** 3


def song_xung(to=1.0):  # sóng xung kích: ầm trầm + gió quét
    d = 2.2; return to * (trong(48, 22, d, 1) + 0.7 * vut(d, 1, 40, 900) + 0.35 * vut(d, 1, 900, 5000))


def da_vo(d=1.4, to=0.5):  # đá vụn rơi lộp độp
    out = np.zeros(int(d * SR)); r = np.random.default_rng(7)
    for i in range(int(14 * d)): at = r.uniform(0, d - 0.1) ** 1.3 / max(d, 0.1) ** 0.3; mix_into(out, cong(tach(0.3 + 0.5 * r.random()), 0.4 * cop(0.3 * r.random())), at)
    return to * out


def tho_doc(d=2.0, to=0.35):  # thở dốc (nhịp hơi ngắn)
    out = np.zeros(int(d * SR)); b = 0.0
    while b < d - 0.3: x = nhieu(0.28, 300, 2600); mix_into(out, x * env(len(x), 0.05, 0.18), b); b += 0.42
    return to * out


def cong(*xs):  # cộng các tín hiệu dài ngắn khác nhau (căn đầu)
    out = np.zeros(max(len(x) for x in xs))
    for x in xs: out[:len(x)] += x
    return out


def va(kieu='nang', m=1.0):  # tiếng va chạm theo loại đòn (hk.va[3]): nhẹ gọn · nặng trầm dày · kiếm chạm ngân · nổ lớn kèm đá vụn
    if kieu == 'nhe': return m * cong(0.45 * cop(1), 0.5 * tach(1), 0.25 * vut(0.12, 1, 1500, 7000))
    if kieu == 'kiem': return m * cong(0.55 * chuong(hz(22), 1.1, 1), 0.3 * chuong(hz(27) * 1.03, 0.8, 1), 0.6 * tach(1), 0.25 * cop(1))
    if kieu == 'no': return m * cong(trong(55, 24, 2.6, 1), 0.7 * vut(2.2, 1, 50, 1400), da_vo(1.6, 0.5))
    return m * cong(trong(72, 30, 1.3, 1), 0.6 * cop(1), 0.5 * nhieu(0.25, 30, 500) * np.exp(-t_(0.25) * 14), tach(0.6))


def nhac_tran(kieu, d):  # nhạc trận theo pha: dao (dạo đầu) · don (dồn dập) · dai (đại chiêu dâng) · du (dư âm)
    n = int(d * SR); out = np.zeros(n); t = t_(d)
    if kieu == 'tran-dao':  # trầm căng + trống nhịp tim thưa
        out += 0.12 * (np.sin(2 * np.pi * hz(-38) * t) + 0.4 * np.sin(2 * np.pi * hz(-31) * t)) * env(n, 0.8, 0.4); out += nen([hz(-14), hz(-13)], d, 0.025)
        b = 0.4
        while b < d - 0.2: mix_into(out, trong(70, 38, 0.6, 0.35), b); mix_into(out, trong(70, 38, 0.5, 0.22), b + 0.24); b += 1.5
    elif kieu == 'tran-don':  # trống dồn 150 nhịp/ phút + dây gảy ngũ cung gấp
        st = 0.2; b = 0.0; i = 0
        while b < d - 0.05:
            mix_into(out, trong(120 if i % 4 else 90, 55, 0.35, 0.5 if i % 4 == 0 else 0.28), b)
            if i % 2: mix_into(out, go(1100, 0.07), b)
            b += st; i += 1
        out += giai_dieu(d, 5, (0.2, 0.4), (2, 11), 0.13, 0.02, dan_tranh) + 0.05 * np.sin(2 * np.pi * hz(-29) * t)
    elif kieu == 'tran-dai':  # dâng: trống dày dần, hợp âm lên cao
        out += hop_am(d, [(-26, -14, -7), (-24, -12, -5), (-21, -9, -2)], 0.1, max(0.8, d / 3)); b = 0.0; st = 0.5
        while b < d - 0.1: mix_into(out, trong(100, 45, 0.5, 0.25 + 0.45 * b / d), b); b += st; st = max(0.1, st * 0.86)
    elif kieu == 'tran-du':  # dư âm: nền thấp, một tiếng chuông xa
        out += nen([hz(-31), hz(-24), hz(-19)], d, 0.09)  # 02/01: bỏ chuông xa
    return out


# ---------- THÚ TRIỆU HỒI (phim-canh-danh 03/01/2027) ----------
def gam_rong(d=2.4, to=0.9):  # rồng gầm: gằn trầm (sóng cưa lọc + rung biên độ), cao độ lên rồi xuống, vang dài
    t = t_(d); f = 55 + 35 * np.sin(np.pi * np.clip(t / (d * 0.7), 0, 1)); ph = 2 * np.pi * np.cumsum(f) / SR
    saw = 2 * ((ph / (2 * np.pi)) % 1) - 1; gru = saw * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) + 0.5 * np.sin(ph * 0.5)
    x = loc_pho(gru, 30, 1400) * env(len(t), 0.15, 0.6) + 0.35 * nhieu(d, 80, 900) * env(len(t), 0.05, 0.8)
    y = np.concatenate([x, np.zeros(int(1.2 * SR))])
    for k, tre in enumerate((0.11, 0.23, 0.37, 0.55)): y[int(tre * SR):int(tre * SR) + len(x)] += x * 0.42 ** (k + 1)  # vang núi
    return to * y / (np.abs(y).max() + 1e-9)


def linh_ngan(d=1.8, to=0.35):  # linh khí ngân có chủ đích: hợp âm mềm vào chậm, không 'ting' chói
    t = t_(d); s = sum(a * np.sin(2 * np.pi * hz(n) * t + 0.3 * np.sin(2 * np.pi * 4.5 * t)) for n, a in ((-5, 1), (2, 0.7), (7, 0.45), (14, 0.2)))
    return to * s * env(len(t), 0.35, 0.7) / 2.4
