# NHẠC CỔ PHONG tự tổng hợp (v2): nhạc cụ (tranh, cầm, nhị, sáo, tiêu, tỳ bà, trống, chiêng, chuông, dây nền)
# + CHỦ ĐỀ (leitmotif) + mỗi cảm xúc một cách phối. Trả về stereo (L, R). Không dùng tệp ngoài.
import hashlib
import numpy as np
from .xu_ly import SR, eq, lp, bp, hp, pan, t_
from .tieng import mix, dinh

# ---------- cao độ: thang ngũ cung (cung Vũ = thứ, cung Cung = trưởng) ----------
VU = [0, 3, 5, 7, 10]      # La vũ: buồn, trầm mặc (chủ đề Vương Lâm)
CUNG = [0, 2, 4, 7, 9]     # Cung: sáng, hùng tráng
THUONG = [0, 2, 5, 7, 10]  # Thương: huyền bí, tu luyện


def hz(m): return 440.0 * 2 ** ((m - 69) / 12)  # số MIDI → Hz


def bac(thang, goc, k):  # bậc k (âm/dương, vượt quãng tám) → MIDI
    o, i = divmod(k, 5); return goc + 12 * o + thang[i]


# ---------- nhạc cụ ----------
def _rg(*k): return np.random.default_rng(int(hashlib.md5(repr(k).encode()).hexdigest()[:8], 16))


def tranh(f, d=1.8, to=0.3, r=None):  # đàn tranh: gảy dây thép, bồi âm hơi lệch, tắt dần, có tiếng móng
    r = r or _rg('tr', f); t = t_(d); s = np.zeros(len(t))
    for m, a in ((1, 1), (2, .55), (3, .32), (4, .2), (5, .12), (6, .07)):
        fm = f * m * (1 + 0.0004 * m * m); s += a * np.sin(2 * np.pi * fm * t + r.uniform(0, 6)) * np.exp(-t * (1.6 + 0.9 * m))
    mong = r.standard_normal(int(0.006 * SR)); mix(s, 0.25 * hp(mong, 2000), 0)
    s *= np.clip(t / 0.002, 0, 1); n = int(0.15 * SR); s[-n:] *= np.linspace(1, 0, n); return to * s


def tranh_ve(f, d=1.6, to=0.25, nhanh=14):  # vê (tremolo) đàn tranh
    out = np.zeros(int(d * SR)); k = 0; dt = 1 / nhanh
    while k * dt < d - 0.1: mix(out, tranh(f, 0.4, to * (0.75 + 0.25 * (k % 2)), _rg('tv', f, k)) * np.clip(1 - k * dt / d * 0.4, 0.5, 1), k * dt); k += 1
    return out


def cam(f, d=3.0, to=0.35, boi=False):  # cổ cầm: trầm, dày, ngân dài; boi=True → phiếm âm (chuông trong)
    t = t_(d)
    if boi: s = np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 1.0) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 2)
    else: s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (0.8 + 0.7 * m)) for m, a in ((1, 1), (2, .7), (3, .4), (4, .25), (5, .1)))
    s = eq(s, [(180, 3, 1)]) * np.clip(t / 0.004, 0, 1); n = int(0.2 * SR); s[-n:] *= np.linspace(1, 0, n); return to * s


def _keo(fc, d, to, vib=5.5, sau=0.012, tho=0.0, than=None, luot=None):  # nhạc cụ hơi/ kéo vĩ chung
    t = t_(d); n = len(t); f = np.full(n, fc, dtype=float)
    if luot is not None: f = luot + (fc - luot) * np.clip(t / 0.12, 0, 1)  # vuốt (portamento) từ nốt trước
    f = f * (1 + sau * np.sin(2 * np.pi * vib * t) * np.clip((t - 0.15) / 0.4, 0, 1))
    return f, t, n


def nhi(fc, d=1.5, to=0.25, luot=None):  # nhị hồ: kéo vĩ, mũi giọng, rung, vuốt nốt
    f, t, n = _keo(fc, d, to, 5.8, 0.014, luot=luot); ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(np.sin(m * ph) / m ** 1.1 for m in range(1, 12)); s += 0.04 * np.random.default_rng(int(fc)).standard_normal(n)
    s = eq(s, [('hp', 250), ('lp', 6000), (900, 6, 1.5), (2200, 4, 2), (3500, -4, 1)])
    e = np.clip(t / 0.09, 0, 1) * np.clip((d - t) / 0.15, 0, 1) * (0.85 + 0.15 * np.sin(np.pi * t / d)); return to * dinh(s) * e


def sao(fc, d=1.0, to=0.22, luot=None):  # sáo trúc (địch): trong, có màng rè nhẹ + hơi
    f, t, n = _keo(fc, d, to, 5.2, 0.007, luot=luot); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph) + 0.05 * np.sin(5 * ph)
    hoi = bp(np.random.default_rng(int(fc * 3)).standard_normal(n), fc * 0.9, fc * 4) * 0.12
    e = np.clip(t / 0.05, 0, 1) * np.clip((d - t) / 0.12, 0, 1); return to * (s + dinh(hoi) * 0.3) * e


def tieu(fc, d=2.0, to=0.22, luot=None):  # tiêu: trầm, nhiều hơi, u hoài
    f, t, n = _keo(fc, d, to, 4.6, 0.005, luot=luot); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.12 * np.sin(2 * ph); hoi = bp(np.random.default_rng(int(fc * 5)).standard_normal(n), fc * 0.8, fc * 3)
    e = np.clip(t / 0.18, 0, 1) * np.clip((d - t) / 0.25, 0, 1); return to * (s * 0.85 + dinh(hoi) * 0.35) * e


def ty_ba(f, d=0.5, to=0.2):  # tỳ bà: gảy gắt, tắt nhanh
    t = t_(d); s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (6 + 3 * m)) for m, a in ((1, 1), (2, .7), (3, .5), (4, .3)))
    return to * s * np.clip(t / 0.001, 0, 1)


def trong_lon(to=0.6, f0=95, f1=48, d=1.4):  # đại cổ
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 14); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    s += 0.35 * lp(np.random.default_rng(int(f0)).standard_normal(len(t)), 900) * np.exp(-t * 25); return to * s


def trong_nho(to=0.3): return trong_lon(to, 320, 190, 0.25)


def go_mo(to=0.25, f=700): t = t_(0.2); return to * np.sin(2 * np.pi * f * t) * np.exp(-t * 45)


def chieng(to=0.5, f=110, d=5.0):  # chiêng/ đại la: quét cao độ, ngân dài
    t = t_(d); s = np.zeros(len(t))
    for m, a in ((1, 1), (1.52, .6), (2.03, .5), (2.61, .35), (3.4, .25), (4.1, .2)):
        s += a * np.sin(2 * np.pi * f * m * (1 - 0.03 * np.exp(-t * 2)) * t) * np.exp(-t * (0.5 + 0.2 * m)) * np.clip(t / (0.02 * m), 0, 1)
    return to * s


def chuong(f=880, to=0.2, d=3.0):
    t = t_(d); return to * sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dc) for m, a, dc in ((1, 1, 1.0), (2.76, .5, 2), (5.4, .3, 3.2)))


def day_nen(nots, d, to=0.1):  # dây/ hợp xướng nền (pad): nhiều lớp lệch, lên xuống chậm
    t = t_(d); s = np.zeros(len(t))
    for m in nots:
        for det in (-0.12, 0, 0.13):
            f = hz(m + det); ph = 2 * np.pi * f * t + det * 9; s += sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 6))
    s = lp(s, 2500); e = np.clip(np.minimum(t / min(1.5, d / 3), (d - t) / min(1.5, d / 3)), 0, 1)
    return to * s / max(1, len(nots) * 3) * e


# ---------- CHỦ ĐỀ (leitmotif): (bậc, số phách) — bậc theo thang của cảnh ----------
CHU_DE = {
    'vuong-lam': [(2, 1), (3, .5), (4, 1.5), (3, 1), (2, .5), (1, .5), (2, 3),  # 'ý chí lặng lẽ' — cung Vũ, đi lên rồi lùi
                  (4, 1), (5, 1), (6, 1.5), (5, .5), (4, 1), (3, 1), (4, 3)],
    'gia-dinh': [(0, 1), (2, 1), (3, 2), (2, 1), (1, 1), (0, 2), (1, 1), (2, 1), (4, 2), (3, 1), (2, 1), (2, 2)],
    'tu-luyen': [(5, 3), (7, 1), (6, 2), (5, 2), (3, 4), (4, 2), (5, 2), (2, 4)],
    'hung-trang': [(5, 1), (5, .5), (6, .5), (7, 2), (6, 1), (5, 1), (7, 1), (8, 1), (9, 3), (8, .5), (7, .5), (6, 1), (5, 1), (7, 4)],
    'chien': [(5, .5), (5, .25), (6, .25), (7, .5), (5, .5), (8, .5), (7, .25), (6, .25), (5, 1)],
}

# ---------- CẢM XÚC → phối khí ----------
# thang, gốc MIDI, tempo (phách/phút), chủ đề, nhạc cụ giai điệu, đệm
KIEU = {
    'vuong-lam': (VU, 57, 64, 'vuong-lam', 'nhi', 'tranh-rai'),
    'buon': (VU, 57, 54, 'gia-dinh', 'nhi', 'cam-tram'),
    'em': (CUNG, 55, 68, 'gia-dinh', 'tieu', 'tranh-rai'),
    'lang': (CUNG, 60, 84, 'gia-dinh', 'sao', 'tranh-nhip'),
    'le-hoi': (CUNG, 62, 112, 'hung-trang', 'sao', 'trong-vui'),
    'tu-luyen': (THUONG, 50, 50, 'tu-luyen', 'tieu', 'cam-tram'),
    'huyen': (THUONG, 52, 46, 'tu-luyen', 'tieu', 'nen-huyen'),
    'cang': (VU, 45, 72, None, None, 'cang'),
    'tram': (VU, 45, 50, None, None, 'nen-tram'),
    'dang': (CUNG, 57, 88, 'vuong-lam', 'sao', 'trong-dang'),
    'hung-trang': (CUNG, 55, 92, 'hung-trang', 'sao', 'trong-dang'),
    'chien': (VU, 57, 132, 'chien', 'nhi', 'trong-chien'),
    'ket': (VU, 57, 96, 'vuong-lam', 'nhi', 'trong-dang'),
}
BI_DANH = {'danh': 'chien', 'tran': 'chien', 'hung': 'hung-trang', 'tu': 'tu-luyen', 'vl': 'vuong-lam'}


def _giai_dieu(out_L, out_R, kieu, d, r, to):
    thang, goc, bpm, cd, cu, _ = KIEU[kieu]
    if not cd or not cu: return
    ph = 60 / bpm; at = ph * (2 if kieu not in ('chien',) else 1); motif = CHU_DE[cd]; lan = 0; truoc = None
    while at < d - 1.0:
        dich = [0, 0, 1, -1, 2][lan % 5] if lan else 0  # lần sau biến tấu: dịch bậc
        for k, (b, p) in enumerate(motif):
            if at >= d - 0.8: break
            L = p * ph; m = bac(thang, goc, b + dich); f = hz(m)
            if r.random() < 0.08 and p <= 1: at += L; continue  # chừa hơi thở
            if cu == 'nhi': s = nhi(f, L * 1.02 + 0.08, to * 0.9, luot=(hz(truoc) if truoc and abs(truoc - m) <= 5 and r.random() < 0.5 else None)); p_ = 0.25
            elif cu == 'sao': s = sao(f * 2 if m < 60 else f, L * 1.0 + 0.05, to * 0.8); p_ = -0.2
            elif cu == 'tieu': s = tieu(f, L * 1.05 + 0.1, to * 0.9); p_ = -0.15
            else: s = chuong(f * 2, to * 0.5, min(3, L * 2)); p_ = 0.3
            l, rr = pan(s, p_); mix(out_L, l, at); mix(out_R, rr, at); truoc = m; at += L
        at += ph * (4 if kieu in ('buon', 'tu-luyen', 'huyen', 'vuong-lam') else 2); lan += 1  # khoảng lặng giữa các lần chủ đề


def _dem(out_L, out_R, kieu, d, r, to):
    thang, goc, bpm, cd, cu, dem = KIEU[kieu]; ph = 60 / bpm; n = len(out_L)
    def vao(s, at, p=0.0): l, rr = pan(s, p); mix(out_L, l, at); mix(out_R, rr, at)
    hop = [[0, 2, 4], [-2, 0, 3], [1, 3, 5], [-1, 2, 4]]  # vòng hoà âm theo bậc
    if dem in ('tranh-rai', 'tranh-nhip'):
        at = 0.0; k = 0
        while at < d - 0.3:
            h = hop[(k // 8) % 4]; b = h[k % 3] + (5 if k % 8 >= 4 else 0) - 5
            vao(tranh(hz(bac(thang, goc, b)), 1.8 if dem == 'tranh-rai' else 0.9, to * 0.5, _rg(kieu, k)), at, -0.35 + 0.1 * (k % 3))
            at += ph * (1 if dem == 'tranh-rai' else 0.5); k += 1
            if dem == 'tranh-rai' and k % 8 == 0: at += ph * 2
        vao(day_nen([bac(thang, goc, 0) - 12, bac(thang, goc, 3) - 12], d, to * 0.35), 0)
    elif dem == 'cam-tram':
        at = 0.0; k = 0
        while at < d - 0.5:
            b = [0, -2, 1, -1][k % 4]; vao(cam(hz(bac(thang, goc, b) - 12), min(4.5, ph * 4 + 0.6), to * 0.6), at, 0.1)
            if k % 2 == 1: vao(cam(hz(bac(thang, goc, b + 5) - 12), 3, to * 0.25, boi=True), at + ph * 2, 0.2)
            at += ph * 4; k += 1
        vao(day_nen([bac(thang, goc, 0) - 12, bac(thang, goc, 2) - 12, bac(thang, goc, 4) - 12], d, to * 0.3), 0)
    elif dem in ('nen-huyen', 'nen-tram'):
        vao(day_nen([bac(thang, goc, 0) - 12, bac(thang, goc, 2), bac(thang, goc, 4)], d, to * 0.5), 0)
        at = 1.0
        while at < d - 1:
            vao(cam(hz(bac(thang, goc, int(r.integers(0, 5))) - 12), 3.0, to * 0.2), at, float(r.uniform(-0.4, 0.4))); at += float(r.uniform(5, 9))  # 02/01: cổ cầm trầm thay chuông
        if dem == 'nen-tram': vao(chieng(to * 0.3, 55, min(d, 6)), 0.2)
    elif dem == 'cang':
        t = t_(d); dr = 0.5 * (np.sin(2 * np.pi * hz(goc - 12) * t) + 0.5 * np.sin(2 * np.pi * hz(goc - 5) * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t))
        vao(to * 0.35 * dr * np.clip(np.minimum(t / 1, (d - t) / 1), 0, 1), 0)
        at = 0.5; k = 0
        while at < d - 0.3:
            vao(trong_lon(to * 0.35, 80, 42, 1.0), at); vao(trong_lon(to * 0.22, 80, 42, 1.0), at + 0.32)
            if k % 2: vao(ty_ba(hz(goc + [1, 0][k % 2]), 0.4, to * 0.18), at + ph * 2, 0.4)
            at += ph * 4; k += 1
    else:  # trống: vui/ dâng/ chiến
        at = 0.0; k = 0; n_ph = int(d / ph)
        for k in range(n_ph):
            a = k * ph; u = a / max(d, 1)
            if dem == 'trong-vui':
                vao(trong_nho(to * 0.35), a, -0.1) if k % 2 == 0 else vao(go_mo(to * 0.25), a, 0.3)
                if k % 4 == 0: vao(trong_lon(to * 0.35), a)
            elif dem == 'trong-dang':
                if k % 2 == 0: vao(trong_lon(to * (0.35 + 0.35 * u)), a)
                if k % 4 == 3: vao(trong_nho(to * 0.25), a + ph * 0.5, 0.2)
            else:  # chiến: nhịp dồn + tỳ bà ostinato
                vao(trong_lon(to * (0.55 if k % 4 == 0 else 0.3)), a)
                vao(trong_nho(to * 0.22), a + ph * 0.5, 0.25)
                vao(ty_ba(hz(bac(thang, goc, [0, 0, 2, 1][k % 4])), 0.3, to * 0.2), a, -0.35)
                if k % 16 == 0: vao(chieng(to * 0.35, 98, 4), a)
        hh = [bac(thang, goc, 0) - 12, bac(thang, goc, 2) - 12, bac(thang, goc, 4)]
        vao(day_nen(hh, d, to * (0.25 if dem != 'trong-chien' else 0.3)), 0)
        if dem == 'trong-dang' and kieu == 'ket':
            b = d - 4; s = 0.5
            while b < d - 0.2 and b > 0: vao(trong_lon(to * 0.5), b); b += s; s = max(0.12, s * 0.85)


def nhac(kieu, d, seed=0, to=1.0):
    """một đoạn nhạc theo cảm xúc `kieu`, dài d giây → (L, R)."""
    kieu = BI_DANH.get(kieu, kieu)
    n = int(d * SR) + 1; L = np.zeros(n); R_ = np.zeros(n)
    if kieu not in KIEU or d < 0.5: return L, R_
    r = _rg(kieu, seed, round(d, 1)); _dem(L, R_, kieu, d, r, 0.5); _giai_dieu(L, R_, kieu, d, r, 0.5)
    m = max(np.abs(L).max(), np.abs(R_).max(), 1e-9); g = to * 0.5 / m
    f = min(int(0.8 * SR), n // 3); e = np.ones(n); e[:f] = np.linspace(0, 1, f) ** 1.5; e[-f:] = np.linspace(1, 0, f) ** 1.5
    return L * g * e, R_ * g * e
