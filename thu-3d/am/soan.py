# TỰ SÁNG TÁC NHẠC (bản quyền của dự án) — soạn MIDI bằng code theo ngũ cung Trung Hoa, phối bằng SoundFont qua FluidSynth.
#   từ am_tap2: soan(cues, tong, seed) → bytes MIDI ; phoi(mid, ra_wav) → wav (FluidSynth + GeneralUser GS)
# cues: [{'t0','t1','cam','to','va':[giây...]}]  (cam = cảm xúc đoạn — xem CHU_DE/ PHOI dưới)
# Thời gian: MIDI để 60 nhịp/phút, 480 tick = 1 giây thật → nốt đặt đúng giây của phim (ăn cắt cảnh + cú va).
import os, struct, random, hashlib, subprocess, shutil

TPQ = 480  # tick / giây

# ---------- thang ngũ cung: cung – thương – giốc – chuỷ – vũ ----------
CUNG = [0, 2, 4, 7, 9]      # điệu Cung (sáng, hùng tráng)
VU = [0, 3, 5, 7, 10]       # điệu Vũ (buồn, cô độc) — gốc là âm vũ
THUONG = [0, 2, 5, 7, 10]   # điệu Thương (huyền, tu luyện)
CHUY = [0, 2, 5, 7, 9]      # điệu Chuỷ (ấm, gia đình)


def bac(thang, goc, k):
    o, i = divmod(k, 5); return goc + 12 * o + thang[i]


# ---------- nhạc cụ (GM — GeneralUser GS) ----------
NC = {
    'tranh': 107,   # Koto → cổ tranh
    'cam': 46,      # Harp (vùng trầm) → cổ cầm
    'nhi': 110,     # Fiddle → nhị
    'tieu': 77,     # Shakuhachi → tiêu
    'sao': 73,      # Flute → sáo trúc
    'tyba': 106,    # Shamisen → tỳ bà
    'day': 49,      # String Ensemble 2 (chậm) → dàn dây nền
    'day_tre': 44,  # Tremolo Strings → dây căng
    'tram': 42,     # Cello → dây trầm nền
    'hop_xuong': 52,  # Choir Aahs → hợp xướng "ah"
    'dong': 60,     # French Horn → kèn đồng (Tư Đồ Nam)
    'trong_lon': 116,  # Taiko Drum
    'timp': 47,     # Timpani
}
TRONG_KENH = 9  # kênh bộ gõ GM: 52 chũm chọe Trung Hoa (chiêng nhỏ), 49 crash, 41/43 tom trầm

# ---------- CHỦ ĐỀ (leitmotif): (bậc, số phách) ----------
CHU_DE = {
    'vuong-lam': [(4, 2), (5, 1), (7, 3), (6, 1), (5, 1), (4, 4), (2, 2), (4, 1), (5, 1), (3, 4)],   # cô độc, kiên định — tiêu trầm
    'tu-do-nam': [(5, 1), (5, .5), (8, .5), (7, 1), (5, 1), (9, 2), (8, 1), (7, 1), (5, 2)],         # ngạo nghễ — kèn đồng + trống
    'gia-dinh': [(0, 1), (2, 1), (3, 2), (2, 1), (1, 1), (0, 2), (1, 1), (2, 1), (4, 2), (3, 1), (2, 1), (2, 2)],  # tình thân — cổ tranh ấm
    'tu-luyen': [(5, 4), (7, 2), (6, 2), (5, 4), (3, 4)],                                          # tu luyện — thưa, lặng
    'chien': [(5, .5), (5, .25), (6, .25), (7, .5), (5, .5), (8, .5), (7, .25), (6, .25), (5, 1)],  # chiến đấu — nhị căng
    'bi': [(4, 2), (3, 1), (2, 1), (1, 3), (2, 1), (3, 2), (2, 2), (0, 4)],                        # bi thương — nhị độc tấu
    'hung': [(5, 1), (7, 1), (8, 2), (9, 1), (8, 1), (7, 2), (5, 1), (7, 1), (10, 4)],             # hùng tráng — dây + hợp xướng
}

# ---------- cảm xúc → (thang, gốc MIDI, tempo nhịp/phút, chủ đề, nhạc cụ giai điệu, đệm) ----------
PHOI = {
    'vuong-lam': (VU, 57, 60, 'vuong-lam', 'tieu', 'day-nen'),
    'tu-do-nam': (CUNG, 50, 76, 'tu-do-nam', 'dong', 'trong-ngao'),
    'em': (CHUY, 55, 66, 'gia-dinh', 'tranh', 'tranh-rai'),
    'lang': (CHUY, 60, 80, 'gia-dinh', 'sao', 'tranh-rai'),
    'le-hoi': (CUNG, 62, 108, 'hung', 'sao', 'trong-vui'),
    'tu-luyen': (THUONG, 50, 48, 'tu-luyen', 'tieu', 'drone'),
    'huyen': (THUONG, 52, 44, 'tu-luyen', 'cam', 'drone'),
    'tram': (VU, 45, 50, None, None, 'drone'),
    'cang': (VU, 45, 72, None, None, 'cang'),
    'buon': (VU, 57, 52, 'bi', 'nhi', 'day-nen'),
    'dang': (CUNG, 55, 84, 'vuong-lam', 'sao', 'hung'),
    'hung-trang': (CUNG, 55, 88, 'hung', 'day', 'hung'),
    'chien': (VU, 57, 132, 'chien', 'nhi', 'chien'),
    'ket': (VU, 57, 96, 'vuong-lam', 'nhi', 'hung'),
}
BI_DANH = {'danh': 'chien', 'hung': 'hung-trang', 'tu': 'tu-luyen', 'vl': 'vuong-lam', 'gia-dinh': 'em', 'bi': 'buon', 'tdn': 'tu-do-nam'}


# ---------- MIDI tự viết (không cần thư viện) ----------
class Bai:
    def __init__(s): s.ev = []; s.kenh = {}; s.so = 0

    def nhac_cu(s, ten):
        if ten not in s.kenh:
            k = s.so if s.so < 9 else s.so + 1; s.so += 1
            if k > 15: k = 15
            s.kenh[ten] = k; s.ev.append((0, 0, bytes([0xC0 | k, NC[ten]]))); s.ev.append((0, 0, bytes([0xB0 | k, 7, 100])))
        return s.kenh[ten]

    def not_(s, ten, t, d, cao, luc=80):
        k = TRONG_KENH if ten == 'go' else s.nhac_cu(ten); a = int(max(0, t) * TPQ); b = int(max(t + 0.03, t + d) * TPQ)
        cao = max(0, min(127, int(cao))); luc = max(1, min(127, int(luc)))
        s.ev.append((a, 1, bytes([0x90 | k, cao, luc]))); s.ev.append((b, 0, bytes([0x80 | k, cao, 0])))

    def bieu_cam(s, ten, t0, t1, v0, v1, buoc=0.1):  # CC11 expression: vào/ ra mượt
        k = s.nhac_cu(ten); t = t0
        while t <= t1 + 1e-6:
            u = (t - t0) / max(1e-3, t1 - t0); s.ev.append((int(t * TPQ), 0, bytes([0xB0 | k, 11, int(v0 + (v1 - v0) * u)]))); t += buoc

    def bytes(s):
        tr = bytearray(); tr += b'\x00\xff\x51\x03' + (1000000).to_bytes(3, 'big')  # 60 nhịp/phút
        last = 0
        for t, _, m in sorted(s.ev, key=lambda e: (e[0], e[1])):
            dt = t - last; last = t; v = bytearray([dt & 0x7F]); dt >>= 7
            while dt: v.insert(0, 0x80 | (dt & 0x7F)); dt >>= 7
            tr += v + m
        tr += b'\x00\xff\x2f\x00'
        return b'MThd' + struct.pack('>IHHH', 6, 0, 1, TPQ) + b'MTrk' + struct.pack('>I', len(tr)) + bytes(tr)


# ---------- soạn từng đoạn ----------
def _giai_dieu(B, c, r, thang, goc, bpm, cd, cu, to):
    ph = 60 / bpm; t0, t1 = c['t0'], c['t1']; motif = CHU_DE[cd]; at = t0 + ph * (2 if cd != 'chien' else 1); lan = 0
    while at < t1 - 1.2:
        dich = [0, 0, 2, -1, 1, -2][lan % 6] if lan else 0; nhanh = 1.0 if lan % 3 != 2 else 0.75  # biến tấu: dịch bậc, nén nhịp
        for b, p in motif:
            L = p * ph * nhanh
            if at + L > t1 - 0.6: break
            if r.random() < 0.07 and p <= 1: at += L; continue  # chừa hơi thở
            cao = bac(thang, goc, b + dich) + (12 if cu in ('sao',) else 0) - (12 if cu in ('dong', 'cam') else 0)
            if cu in ('nhi', 'tieu', 'sao') and r.random() < 0.25 and p >= 1:  # láy (hoa âm) trước nốt dài
                B.not_(cu, at, min(0.09, L * 0.2), cao + (2 if thang[(b + dich) % 5] != 0 else 3), 50 * to + 30); at2 = at + min(0.09, L * 0.2)
            else: at2 = at
            B.not_(cu, at2, L * 1.02 - (at2 - at), cao, (58 + 40 * to) * (1.08 if p >= 2 else 1) * r.uniform(0.9, 1.05)); at += L
        at += ph * (4 if cd in ('vuong-lam', 'tu-luyen', 'bi') else 2); lan += 1  # khoảng lặng giữa các câu nhạc


def _dem(B, c, r, thang, goc, bpm, dem, to):
    ph = 60 / bpm; t0, t1 = c['t0'], c['t1']; d = t1 - t0
    hop = [[0, 2, 4], [-2, 0, 3], [1, 3, 5], [-1, 2, 4]]
    def ke(ten, a, b, nots, luc):  # nốt ngân dài (dây/ hợp xướng) — đổi hoà âm mỗi ~4 phách
        for n in nots: B.not_(ten, a, b - a, n, luc)
    if dem in ('day-nen', 'drone', 'cang', 'hung', 'tranh-rai'):
        at, k = t0, 0; buoc = max(2.0, ph * 8)
        while at < t1 - 0.3:
            h = hop[k % 4]; b = min(t1, at + buoc)
            if dem == 'drone': ke('tram', at, b, [bac(thang, goc, 0) - 24, bac(thang, goc, 3) - 12], 48 + 20 * to)
            elif dem == 'cang': ke('day_tre', at, b, [bac(thang, goc, 0) - 12, bac(thang, goc, 0) - 11], 44 + 30 * to)
            else: ke('day', at, b, [bac(thang, goc, x) - 12 for x in h], 46 + 24 * to)
            if dem == 'hung': ke('hop_xuong', at, b, [bac(thang, goc, x) for x in h], 40 + 35 * to)
            at = b; k += 1
    if dem == 'tranh-rai':
        at, k = t0 + 0.05, 0
        while at < t1 - 0.4:
            h = hop[(k // 8) % 4]; B.not_('tranh', at, 1.6, bac(thang, goc, h[k % 3] + (5 if k % 8 >= 4 else 0) - 5), 52 + 25 * to * r.uniform(0.85, 1))
            at += ph; k += 1
            if k % 8 == 0: at += ph * 2
    if dem in ('drone',) and c.get('cam') in ('huyen', 'tu-luyen'):
        at = t0 + r.uniform(1.5, 3.0)
        while at < t1 - 2:  # cổ cầm thưa (không chuông)
            B.not_('cam', at, 3.0, bac(thang, goc, int(r.integers(0, 5)) if hasattr(r, 'integers') else r.randrange(0, 5)) - 12, 45 + 20 * to); at += r.uniform(4, 7)
    if dem == 'cang':
        at = t0 + 0.4
        while at < t1 - 0.3: B.not_('timp', at, 0.5, bac(thang, goc, 0) - 24, 50 + 30 * to); B.not_('timp', at + 0.3, 0.4, bac(thang, goc, 0) - 24, 35 + 20 * to); at += ph * 4
    if dem in ('chien', 'trong-vui', 'trong-ngao', 'hung'):
        n = int(d / (ph / 2)); tang = c.get('tang', 0.35)  # chiến: tăng tốc theo nhịp công thức trận (dồn dần)
        at = t0; i = 0
        while at < t1 - 0.05:
            u = (at - t0) / max(1, d)
            if dem == 'chien':
                B.not_('trong_lon', at, 0.3, 48 if i % 4 == 0 else 52, (70 if i % 4 == 0 else 48) + 45 * to * (0.6 + 0.4 * u))
                if i % 2 == 1: B.not_('go', at, 0.1, 41, 40 + 30 * to)
                if i % 4 == 0: B.not_('tyba', at, 0.25, bac(thang, goc, [0, 0, 2, 1][(i // 4) % 4]), 55 + 30 * to)
                if i % 8 == 0: B.not_('day_tre', at, ph * 4, bac(thang, goc, [0, 1, 2, 0][(i // 8) % 4]) - 12, 55 + 35 * to)
                at += (ph / 2) * (1 - tang * u)
            elif dem == 'trong-ngao':  # Tư Đồ Nam: trống lớn thưa, nặng, ngạo
                if i % 4 == 0: B.not_('trong_lon', at, 0.6, 45, 80 + 30 * to)
                if i % 8 == 6: B.not_('trong_lon', at, 0.4, 48, 60 + 20 * to)
                if i % 16 == 0: B.not_('go', at, 2.0, 52, 50 + 20 * to)  # chiêng nhỏ (chũm chọe Trung Hoa)
                at += ph / 2
            elif dem == 'hung':
                if i % 4 == 0: B.not_('timp', at, 0.6, bac(thang, goc, 0) - 24, 55 + 40 * to * (0.5 + 0.5 * u))
                if i % 16 == 0 and u > 0.3: B.not_('go', at, 2.0, 52, 45 + 25 * to)
                at += ph / 2
            else:  # lễ hội
                if i % 2 == 0: B.not_('trong_lon', at, 0.25, 52, 50 + 20 * to)
                else: B.not_('go', at, 0.1, 76, 35)  # mõ gỗ (woodblock)
                at += ph / 2
            i += 1
    for tv in c.get('va', []):  # ăn nhịp cú va chạm: trống lớn + chũm chọe đúng giây đó
        if t0 <= tv < t1: B.not_('trong_lon', tv, 0.6, 45, 110); B.not_('go', tv, 1.2, 52 if (hash(tv) % 3) else 49, 70)


def soan(cues, tong, seed=0):
    B = Bai()
    for i, c in enumerate(cues):
        cam = BI_DANH.get(c['cam'], c['cam'])
        if cam not in PHOI or c['t1'] - c['t0'] < 1.0: continue
        thang, goc, bpm, cd, cu, dem = PHOI[cam]; to = max(0.1, min(1.0, c.get('to', 0.5) / 0.6))
        r = random.Random(int(hashlib.md5(f'{seed}|{i}|{cam}|{c["t0"]:.1f}'.encode()).hexdigest()[:8], 16))
        r.integers = lambda a, b: r.randrange(a, b)
        c2 = dict(c, cam=cam, t0=max(0, c['t0'] - 0.3), t1=c['t1'] + 1.2)  # vào sớm 0,3 s, đuôi 1,2 s chồng đoạn sau
        _dem(B, c2, r, thang, goc, bpm, dem, to)
        if cd and cu: _giai_dieu(B, c2, r, thang, goc, bpm, cd, cu, to)
    return B.bytes()


# ---------- phối: FluidSynth + SoundFont ----------
def _tim(bien, ds):
    v = os.environ.get(bien)
    if v: return v
    for p in ds:
        p = os.path.expanduser(p)
        if os.path.exists(p): return p
    return None


FLUID = _tim('FLUIDSYNTH', ['C:/Users/Administrator/tts-tai/fluidsynth/fluidsynth-v2.6.4-win10-x64-cpp11/bin/fluidsynth.exe', '/opt/homebrew/bin/fluidsynth', '/usr/local/bin/fluidsynth', '~/bin/fluidsynth']) or shutil.which('fluidsynth')
SF2 = _tim('SOUNDFONT', ['C:/Users/Administrator/tts-tai/sf2/GeneralUser-GS.sf2', '~/tts-giong/sf2/GeneralUser-GS.sf2'])


def co_san(): return bool(FLUID and SF2)


def phoi(mid, ra, sr=48000):
    tm = ra + '.mid'; open(tm, 'wb').write(mid)
    r = subprocess.run([FLUID, '-ni', '-q', '-g', '0.5', '-r', str(sr), '-o', 'synth.reverb.active=1', '-o', 'synth.chorus.active=0', '-F', ra, SF2, tm], capture_output=True, text=True)
    os.remove(tm)
    if r.returncode or not os.path.exists(ra): raise RuntimeError('fluidsynth: ' + r.stderr[-400:])
    return ra
