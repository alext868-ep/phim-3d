# Thư viện TIẾNG ĐỘNG tự tổng hợp (v2) — foley, môi trường, tiên hiệp. Chỉ numpy, không tệp ngoài → không vướng bản quyền.
# Mọi hàm trả mảng mono float ở SR; `to` = biên độ; hạt ngẫu nhiên cố định theo `seed` để render lại ra y hệt.
import numpy as np
from .xu_ly import SR, eq, bp, hp, lp, t_

_R = {}


def R(seed):
    if seed not in _R: _R[seed] = np.random.default_rng(seed)
    return _R[seed]


def nz(n, r): return r.standard_normal(max(16, int(n)))


def dinh(x):
    m = np.abs(x).max(); return x / m if m > 1e-9 else x


def mix(buf, sig, at, sr=SR):
    i = int(at * sr)
    if i >= len(buf) or i + len(sig) <= 0: return
    s0 = max(0, -i); i = max(0, i); n = min(len(buf) - i, len(sig) - s0); buf[i:i + n] += sig[s0:s0 + n]


def bao_mu(n, tang, giam, sr=SR):
    t = np.arange(n) / sr; return (1 - np.exp(-t / max(tang, 1e-4))) * np.exp(-t / max(giam, 1e-4))


def modal(f0, tile, giam, d, r, lech=0.01):  # vật rắn rung (chén, kim loại, gỗ)
    t = t_(d); s = np.zeros(len(t))
    for k, (m, a) in enumerate(tile):
        f = f0 * m * (1 + r.uniform(-lech, lech)); s += a * np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * np.exp(-t * giam * (1 + 0.6 * k))
    return s


# ================= BƯỚC CHÂN theo nền =================
NEN_CHAN = {  # (lọc thấp thân, lọc cao hạt, độ dài, độ vang gỗ)
    'dat': (900, 3500, 0.12), 'da': (2500, 9000, 0.07), 'go': (1400, 5000, 0.09), 'co': (3000, 9000, 0.18),
    'tuyet': (2000, 7000, 0.22), 'cat': (1800, 8000, 0.16), 'nuoc': (1200, 6000, 0.3), 'la': (2500, 9000, 0.2),
}


def buoc(nen='dat', to=0.5, seed=0, nang=1.0):
    r = R(1000 + seed); lo, hi, d = NEN_CHAN.get(nen, NEN_CHAN['dat']); n = int((d + 0.12) * SR); out = np.zeros(n)
    for k, (tre, a) in enumerate(((0, 1.0), (r.uniform(0.045, 0.07), 0.6))):  # gót rồi mũi
        m = int(d * SR); e = bao_mu(m, 0.002, d / (3.5 if nen in ('da', 'go') else 2.2))
        than = lp(nz(m, r), lo) * e; than = dinh(than) * 0.8
        hat = bp(nz(m, r), hi * 0.3, hi) * e ** 1.5 * (0.5 if nen in ('dat', 'go') else 0.9)
        s = than + dinh(hat) * 0.5
        if nen == 'go': s += 0.5 * modal(r.uniform(160, 220), [(1, 1), (2.3, .4), (4.1, .2)], 35, d, r)
        if nen == 'da': s += 0.25 * dinh(bp(nz(m, r), 3000, 8000)) * bao_mu(m, 0.0005, 0.008)
        if nen in ('co', 'la', 'tuyet', 'cat'):  # hạt lạo xạo
            g = (r.random(m) < (0.02 if nen != 'tuyet' else 0.05)) * r.standard_normal(m); s += 0.9 * dinh(bp(g, 1500, 9000)) * e ** 0.7
        if nen == 'nuoc': s = 0.5 * s + 0.8 * dinh(bp(nz(m, r), 500, 4000)) * bao_mu(m, 0.01, 0.12)
        mix(out, a * s, tre)
    return to * nang * dinh(out) * r.uniform(0.75, 1.0)


def chuoi_buoc(t0, t1, nhip=0.52, nen='dat', to=0.35, seed=0):
    """các (thời điểm, tín hiệu) bước chân từ t0→t1; nhip = giây giữa hai bước (chạy ≈ 0.3)."""
    r = R(2000 + seed); ra = []; t = t0 + 0.08; k = 0
    while t < t1:
        ra.append((t, buoc(nen, to * (0.85 + 0.15 * (k % 2)), seed * 97 + k))); t += nhip * r.uniform(0.93, 1.07); k += 1
    return ra


# ================= VẢI, CỬ ĐỘNG =================
def vai(d=0.45, to=0.18, seed=0, manh=1.0):  # vải sột soạt khi cử động
    r = R(3000 + seed); n = int(d * SR); t = np.arange(n) / n
    hat = r.random(n) < 0.004 * manh; x = bp(nz(n, r), 1200, 7000) * (0.35 + np.convolve(hat, np.hanning(300), 'same'))
    return to * dinh(x) * np.sin(np.pi * t) ** 0.7


def phat_ao(to=0.35, seed=0):  # phất tay áo rộng (tiên hiệp)
    r = R(3100 + seed); n = int(0.5 * SR); t = np.arange(n) / n; x = nz(n, r)
    x = bp(x, 200, 3000) * np.sin(np.pi * t) ** 2 + 0.3 * vai(0.5, 1, seed)[:n]
    return to * dinh(x)


def than_do(to=0.6, seed=0, nen='dat'):  # thân người ngã xuống đất
    r = R(3200 + seed); n = int(0.7 * SR); out = np.zeros(n)
    mix(out, 0.9 * dinh(lp(nz(0.3 * SR, r), 250)) * bao_mu(int(0.3 * SR), 0.003, 0.08), 0)
    mix(out, buoc(nen, 0.6, seed + 5), 0.02); mix(out, vai(0.5, 0.4, seed), 0.0); mix(out, 0.5 * buoc(nen, 0.5, seed + 9), 0.18)
    return to * dinh(out)


def quy_goi(to=0.45, seed=0, nen='go'):
    out = np.zeros(int(0.6 * SR)); mix(out, vai(0.35, 0.5, seed), 0); mix(out, buoc(nen, 0.7, seed + 3), 0.18); mix(out, buoc(nen, 0.55, seed + 4), 0.3)
    return to * dinh(out)


def ngoi_xuong(to=0.35, seed=0, ghe='go'):
    out = np.zeros(int(0.9 * SR)); mix(out, vai(0.6, 0.6, seed), 0)
    if ghe == 'go': mix(out, 0.6 * keo_ket(0.45, 0.6, seed), 0.25)
    mix(out, 0.5 * lp(buoc('dat', 0.6, seed + 7), 500), 0.3); return to * dinh(out)


def keo_ket(d=0.6, to=0.3, seed=0):  # gỗ kẽo kẹt (ghế, cửa, sàn)
    r = R(3300 + seed); n = int(d * SR); t = np.arange(n) / SR
    f = 180 + 90 * np.sin(2 * np.pi * r.uniform(0.8, 1.6) * t) + 40 * r.random()
    puls = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.93).astype(float)
    x = eq(puls, [('hp', 300), ('lp', 4000), (900, 8, 2), (1800, 5, 2)]) * np.sin(np.pi * t / d)
    return to * dinh(x)


# ================= ĐỒ VẬT =================
def go_vat(chat='go', to=0.4, seed=0):
    r = R(3400 + seed)
    if chat == 'su':  # bát/ chén sứ chạm
        s = modal(r.uniform(2100, 2900), [(1, 1), (2.32, .6), (4.25, .35), (6.6, .2)], 9, 0.9, r)
    elif chat == 'kim':
        s = modal(r.uniform(900, 1400), [(1, 1), (2.76, .7), (5.4, .45), (8.93, .3)], 3.5, 2.0, r)
    elif chat == 'da':
        s = dinh(bp(nz(0.2 * SR, r), 400, 5000)) * bao_mu(int(0.2 * SR), 0.001, 0.03)
    else:
        s = modal(r.uniform(400, 700), [(1, 1), (2.6, .5), (4.9, .25)], 28, 0.35, r)
    n = len(s); s = s + 0.4 * dinh(bp(nz(n, r), 2000, 9000)) * bao_mu(n, 0.0005, 0.006)
    return to * dinh(s)


def rot_nuoc(d=1.5, to=0.25, seed=0):  # rót trà/ nước
    r = R(3500 + seed); n = int(d * SR); out = np.zeros(n); t = 0.05
    while t < d - 0.05:
        g = int(0.03 * SR); tt = np.arange(g) / SR; f = r.uniform(600, 1400) * (1 + 3 * tt / 0.03)
        mix(out, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 90), t); t += r.exponential(0.012)
    out += 0.4 * dinh(bp(nz(n, r), 1500, 7000)); e = np.clip(np.minimum(np.arange(n) / (0.1 * SR), (n - np.arange(n)) / (0.2 * SR)), 0, 1)
    return to * dinh(out) * e


def giay(d=0.5, to=0.2, seed=0):  # lật sách/ giấy
    r = R(3600 + seed); n = int(d * SR); t = np.arange(n) / n
    x = bp(nz(n, r), 2500, 11000) * (np.sin(np.pi * t) ** 2) * (0.5 + 0.5 * (r.random(n) < 0.02))
    return to * dinh(x)


def kiem_ra_vo(to=0.5, seed=0):  # rút kiếm khỏi vỏ: cạ kim loại → ngân
    r = R(3700 + seed); d = 0.55; n = int(d * SR); t = np.arange(n) / SR
    cao = bp(nz(n, r), 3000, 12000) * np.sin(np.pi * t / d) ** 0.5
    vong = sum(a * np.sin(2 * np.pi * f * (1 + 0.15 * t / d) * t) for f, a in ((2400, 1), (3310, .6), (5180, .4))) * np.sin(np.pi * t / d)
    out = np.zeros(int(2.2 * SR)); mix(out, 0.6 * dinh(cao) + 0.3 * dinh(vong), 0)
    mix(out, 0.5 * modal(2600, [(1, 1), (2.76, .5), (5.4, .3)], 2.2, 1.6, r), d - 0.02)
    return to * dinh(out)


def keng(to=0.6, seed=0):  # kiếm chạm kiếm
    r = R(3800 + seed); s = modal(r.uniform(900, 1300), [(1, 1), (1.47, .8), (2.76, .5), (4.1, .3)], 8, 0.9, r, 0.03)  # 02/01: trầm hơn, tắt nhanh — chạm kiếm, không 'ting'
    n = len(s); s += 0.8 * dinh(bp(nz(n, r), 1500, 6000)) * bao_mu(n, 0.0003, 0.012)
    return to * dinh(lp(s, 6000))


def chem(d=0.35, to=0.5, seed=0, cao=1.0):  # vút chém: nhiễu dải, tâm dải quét lên rồi xuống theo cú vung
    r = R(3900 + seed); n = int(d * SR); u = np.arange(n) / n; x = nz(n, r); out = np.zeros(n); K = 8
    for k in range(K):  # chia 8 đoạn chồng nhau, mỗi đoạn lọc quanh tâm riêng
        a, b = int(n * k / K), int(n * (k + 1) / K); tam = 500 * cao * (1 + 3 * np.sin(np.pi * (k + 0.5) / K))
        seg = bp(x, tam * 0.6, tam * 1.8); w = np.clip(1 - np.abs(np.arange(n) - (a + b) / 2) / (n / K), 0, 1); out += seg * w
    return to * dinh(out * np.sin(np.pi * u) ** 3)


# ================= TIÊN HIỆP =================
def phi_kiem_rit(d=1.4, to=0.45, seed=0, gan=0.55):
    """phi kiếm lao qua: rít kim loại + xé gió, cao độ hạ (doppler) khi qua điểm gần nhất `gan` (tỉ lệ d)."""
    r = R(4000 + seed); n = int(d * SR); t = np.arange(n) / SR; u = t / d
    k = np.tanh((u - gan) * 9); f = 1900 * (1 - 0.22 * k); ph = 2 * np.pi * np.cumsum(f) / SR
    to_ = 1 / (0.08 + ((u - gan) * 4) ** 2)
    x = (np.sin(ph) + 0.4 * np.sin(2.01 * ph) + 0.25 * np.sin(3.03 * ph)) * 0.3 + dinh(bp(nz(n, r), 1500, 8000)) * 0.8
    x = x * to_ / to_.max(); e = np.clip(np.minimum(u / 0.05, (1 - u) / 0.15), 0, 1)
    return to * dinh(x * e)


def linh_khi(d=3.0, to=0.22, seed=0, cao=0):
    """linh khí (02/01 bỏ 'ting'): luồng khí ấm dâng lên rồi lặng — nhiễu dải trung lọc chậm + nền trầm, KHÔNG sóng sin cao, KHÔNG hạt lấp lánh."""
    r = R(4100 + seed); n = int(d * SR); t = np.arange(n) / SR
    x = nz(n, r); k = 6; out = np.zeros(n)
    for j in range(k):  # tâm dải trôi chậm 500→1400 Hz
        tam = 500 * 2 ** (1.5 * (0.5 + 0.5 * np.sin(2 * np.pi * (j + 0.5) / k))); w = np.clip(1 - np.abs(t / d * k - j - 0.5), 0, 1)
        out += bp(x, tam * 0.7, tam * 1.4) * w
    than = np.sin(2 * np.pi * 110 * 2 ** (cao / 12) * t) * 0.15 + np.sin(2 * np.pi * 165 * 2 ** (cao / 12) * t) * 0.08
    e = np.clip(np.minimum(t / min(0.9, d / 2.5), (d - t) / min(1.2, d / 2.5)), 0, 1) ** 1.5
    return to * dinh(lp(dinh(out) * 0.8 + than, 3000)) * e


def phap_tran(d=4.0, to=0.35, seed=0):  # pháp trận ù: trầm đập phách + vòng quay
    r = R(4200 + seed); t = t_(d); n = len(t)
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((55, 1), (55.7, .8), (110.4, .5), (165, .3), (220.9, .2)))
    quay = 0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * t); s = s * quay + 0.3 * dinh(bp(nz(n, r), 200, 1200)) * quay
    e = np.clip(np.minimum(t / 0.6, (d - t) / 0.8), 0, 1); return to * dinh(s) * e


def bua_chay(to=0.4, seed=0):  # bùa giấy bốc cháy
    r = R(4300 + seed); out = np.zeros(int(1.6 * SR)); mix(out, 0.7 * chem(0.5, 1, seed, 0.4), 0); mix(out, 0.6 * lua(1.5, 1, seed), 0.1)
    return to * dinh(out)


def loe(to=0.3, seed=0):  # loé sáng lớn (02/01 bỏ 'ting'): phồng khí trầm + gió quét ngắn, không tiếng kim loại
    r = R(4400 + seed); n = int(0.9 * SR); t = np.arange(n) / SR; out = np.zeros(n)
    mix(out, 0.5 * lp(chem(0.5, 1, seed + 1, 0.6), 2500), 0.0)
    mix(out, 0.5 * np.sin(2 * np.pi * (60 + 30 * np.exp(-t * 6)) * t) * np.exp(-t * 4), 0.05)
    return to * dinh(out)


def tu_khi(d=1.2, to=0.4, seed=0):  # tụ linh lực trước khi ra chiêu: hút vào, cao dần
    r = R(4500 + seed); n = int(d * SR); u = np.arange(n) / n; t = u * d
    f = 120 * 2 ** (2.5 * u ** 2); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + dinh(bp(nz(n, r), 300, 5000)) * u ** 2
    return to * dinh(s) * u ** 1.5


def no_lon(to=0.8, seed=0, co=1.0):  # va chạm/ nổ linh lực: trầm + nứt + mảnh vụn
    r = R(4600 + seed); d = 2.4; n = int(d * SR); t = np.arange(n) / SR; out = np.zeros(n)
    f = 40 + 70 * np.exp(-t * 8); sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2 / co)
    nut = dinh(bp(nz(n, r), 600, 9000)) * bao_mu(n, 0.0005, 0.05)
    am = dinh(lp(nz(n, r), 1200)) * bao_mu(n, 0.01, 0.6 * co)
    out += 0.9 * sub + 0.6 * nut + 0.5 * am
    for k in range(int(8 * co)): mix(out, 0.25 * go_vat('da', 1, seed * 31 + k), 0.2 + r.exponential(0.35))
    return to * dinh(out)


def va_dap(to=0.6, seed=0):  # đòn trúng người / khiên
    r = R(4700 + seed); n = int(0.5 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (70 + 80 * np.exp(-t * 30)) * t) * np.exp(-t * 14) + 0.7 * dinh(bp(nz(n, r), 300, 4000)) * bao_mu(n, 0.0005, 0.04)
    return to * dinh(s)


def sam_set(to=0.8, seed=0):
    r = R(4800 + seed); d = 3.5; n = int(d * SR); t = np.arange(n) / SR
    nut = dinh(hp(nz(n, r), 1500)) * bao_mu(n, 0.0005, 0.08); lan = dinh(lp(nz(n, r), 300)) * bao_mu(n, 0.05, 1.2) * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t))
    return to * dinh(0.5 * nut + lan)


def tim_dap(d=3.0, to=0.5, bpm=70):
    out = np.zeros(int(d * SR)); b = 0.05
    while b < d - 0.3:
        for off, a in ((0, 1), (0.14, 0.65)): tt = t_(0.18); mix(out, a * np.sin(2 * np.pi * 50 * tt) * np.exp(-tt * 20), b + off)
        b += 60 / bpm
    return to * out


# ================= MÔI TRƯỜNG (lớp nền liên tục) =================
def gio(d, to=0.2, seed=0, cao=1.0):  # gió núi: dải trầm + giật + hú nhẹ
    r = R(5000 + seed); n = int(d * SR); t = np.arange(n) / SR
    giat = 0.55 + 0.45 * np.clip(np.sin(2 * np.pi * 0.09 * t + r.uniform(0, 6)) * np.sin(2 * np.pi * 0.041 * t + 1) * 1.6, -1, 1)
    x = dinh(bp(nz(n, r), 60, 700 * cao)) * giat
    hu = np.sin(2 * np.pi * np.cumsum(420 * cao + 90 * np.sin(2 * np.pi * 0.07 * t)) / SR) * np.clip(giat - 0.7, 0, 1) * 0.25
    return to * (x + hu)


def chim(d, to=0.12, seed=0, loai=(0, 1, 2)):
    r = R(5100 + seed); out = np.zeros(int(d * SR)); at = r.uniform(0.2, 1.0)
    while at < d - 0.6:
        l = r.choice(loai)
        if l == 0:  # chích choè: chuỗi líu lo
            for k in range(r.integers(3, 7)):
                tt = t_(0.07); f = 3300 + 1500 * np.sin(np.pi * tt / 0.07) + r.uniform(-400, 400)
                mix(out, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.07), at + k * 0.09)
        elif l == 1:  # chim gọi hai nốt xa
            for k, f0 in enumerate((2400, 1900)):
                tt = t_(0.25); mix(out, 0.6 * np.sin(2 * np.pi * (f0 + 150 * np.sin(2 * np.pi * 14 * tt)) * tt) * np.sin(np.pi * tt / 0.25), at + k * 0.32)
        else:  # cu gáy trầm
            for k in range(2):
                tt = t_(0.35); mix(out, 0.5 * np.sin(2 * np.pi * (620 - 80 * tt) * tt) * np.sin(np.pi * tt / 0.35) ** 2, at + k * 0.45)
        at += r.uniform(1.2, 4.0)
    return to * lp(out, 8000)


def con_trung(d, to=0.08, seed=0):  # đêm: dế nhiều con + ếch xa
    r = R(5200 + seed); n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k in range(4):
        f = r.uniform(3800, 5200); nh = r.uniform(18, 32); ch = r.uniform(0.9, 2.0)
        g = (np.sin(2 * np.pi * nh * t + k) > 0.3) * (np.sin(2 * np.pi * ch * t + r.uniform(0, 6)) > -0.2)
        s += r.uniform(0.4, 1) * np.sin(2 * np.pi * f * t) * np.convolve(g.astype(float), np.hanning(60) / 30, 'same')
    ech = np.zeros(n); at = r.uniform(0, 2)
    while at < d - 0.3: tt = t_(0.12); mix(ech, np.sign(np.sin(2 * np.pi * 180 * tt)) * np.sin(np.pi * tt / 0.12) * 0.3, at); at += r.uniform(0.6, 3)
    return to * (dinh(s) + lp(ech, 900))


def lua(d, to=0.2, seed=0):  # lửa: ù + lách tách
    r = R(5300 + seed); n = int(d * SR); s = dinh(lp(nz(n, r), 500)) * 0.5
    i = 0
    while True:
        i += int(r.exponential(0.07) * SR)
        if i >= n: break
        m = min(n - i, int(0.01 * SR)); s[i:i + m] += r.uniform(0.3, 1) * bp(nz(m, r), 1500, 9000)[:m] * np.exp(-np.arange(m) / (0.002 * SR))
    return to * dinh(s)


def suoi(d, to=0.2, seed=0, lon=1.0):  # suối/ thác: nền ồn + bọt tăm (chirp nhỏ)
    r = R(5400 + seed); n = int(d * SR); s = dinh(bp(nz(n, r), 300 / lon, 6000)) * 0.6; b = np.zeros(n); at = 0
    while at < d - 0.05:
        g = t_(0.025); f = r.uniform(500, 2000) / lon * (1 + 2 * g / 0.025); mix(b, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-g * 120) * r.uniform(0.2, 1), at); at += r.exponential(0.02)
    return to * dinh(s + 0.7 * b)


def mua(d, to=0.2, seed=0):
    r = R(5500 + seed); n = int(d * SR); s = dinh(bp(nz(n, r), 800, 10000)) * 0.5; g = (r.random(n) < 0.003) * r.standard_normal(n)
    return to * dinh(s + dinh(hp(g, 2000)))


def dam_dong(d, to=0.18, seed=0, dong=1.0):  # chợ/ đám đông: nhiều 'giọng' nhiễu có formant + tiếng vật
    r = R(5600 + seed); n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k in range(int(8 * dong)):
        f1, f2 = r.uniform(400, 800), r.uniform(1000, 2200); am = np.clip(np.sin(2 * np.pi * r.uniform(2, 5) * t + r.uniform(0, 6)), 0, 1) * np.clip(np.sin(2 * np.pi * r.uniform(0.1, 0.3) * t + r.uniform(0, 6)) + 0.3, 0, 1)
        s += eq(nz(n, r), [('hp', 150), ('lp', 3500), (f1, 12, 2.5), (f2, 9, 2.5)]) * am
    s = dinh(s); at = 0.3
    while at < d - 0.5: mix(s, 0.25 * go_vat(r.choice(['go', 'su', 'kim']), 1, int(at * 100)), at); at += r.exponential(1.2 / dong)
    return to * s


def phong_nen(d, to=0.04, seed=0, lon=1.0):  # room tone: trong nhà / đại điện (ù thấp, xa)
    r = R(5700 + seed); n = int(d * SR); return to * dinh(eq(nz(n, r), [('hp', 40), ('lp', 900 / lon), (120, 4, 1)]))


def hang_nen(d, to=0.12, seed=0):  # hang: ù trầm + giọt nước rơi
    r = R(5800 + seed); n = int(d * SR); s = phong_nen(d, 0.5, seed, 1.5); at = r.uniform(0.3, 1.5)
    while at < d - 0.3:
        tt = t_(0.08); f = r.uniform(1200, 2200) * (1 + 1.5 * tt / 0.08); mix(s, 0.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 60), at); at += r.uniform(0.8, 3.5)
    return to * s


def tieu_vat(ten, to=0.4, seed=0, d=None):
    """tra nhanh theo tên (dùng trong am.sfx của shot + tự động)."""
    F = {
        'buoc-dat': lambda: buoc('dat', 1, seed), 'buoc-da': lambda: buoc('da', 1, seed), 'buoc-go': lambda: buoc('go', 1, seed), 'buoc-co': lambda: buoc('co', 1, seed),
        'vai': lambda: vai(d or 0.45, 1, seed), 'phat-ao': lambda: phat_ao(1, seed), 'nga': lambda: than_do(1, seed), 'quy-goi': lambda: quy_goi(1, seed), 'ngoi': lambda: ngoi_xuong(1, seed),
        'keo-ket': lambda: keo_ket(d or 0.6, 1, seed), 'cua': lambda: keo_ket(d or 1.1, 1, seed), 'chen': lambda: go_vat('su', 1, seed), 'bat': lambda: go_vat('su', 1, seed), 'kim-loai': lambda: go_vat('kim', 1, seed),
        'go-ban': lambda: go_vat('go', 1, seed), 'da-lan': lambda: go_vat('da', 1, seed), 'rot-nuoc': lambda: rot_nuoc(d or 1.5, 1, seed), 'giay': lambda: giay(d or 0.5, 1, seed), 'sach': lambda: giay(d or 0.5, 1, seed),
        'kiem-ra-vo': lambda: kiem_ra_vo(1, seed), 'keng2': lambda: keng(1, seed), 'keng-va': lambda: keng(1, seed), 'chem': lambda: chem(d or 0.35, 1, seed), 'phi-kiem': lambda: phi_kiem_rit(d or 1.4, 1, seed),
        'linh-khi': lambda: linh_khi(d or 3, 1, seed), 'phap-tran': lambda: phap_tran(d or 4, 1, seed), 'bua-chay': lambda: bua_chay(1, seed), 'loe': lambda: loe(1, seed), 'tu-khi': lambda: tu_khi(d or 1.2, 1, seed),
        'no-lon': lambda: no_lon(1, seed), 'va-dap': lambda: va_dap(1, seed), 'sam': lambda: sam_set(1, seed), 'tim-dap': lambda: tim_dap(d or 3, 1),
        'lua-bung': lambda: lua(d or 2, 1, seed),
    }
    f = F.get(ten); return None if f is None else to * f()
