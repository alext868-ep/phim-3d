# CÔNG THỨC TRẬN ĐẤU (phim-canh-danh 02/01/2027) — sinh cả khối cảnh đánh có BIẾN NHỊP cho mọi tập.
# Luật: .claude/skills/phim-3d/canh-danh.md · engine: engine/trandau.js (toc_do, khựng, khớp đỉnh đòn, đổi màu khung)
#
#   import sys, os; sys.path.insert(0, os.path.join(D, '..')); from tran_dau import tran_dau, kiem_nhip
#   S += tran_dau('s30', a=dict(id='tl', ma=TL, vi=[-1.6, 0], mau='luc'), b=dict(id='lp', ma=LP, vi=[1.6, 0], mau='lam'),
#                 chieu_thuc=dict(a=['chi', 'can'], b=['chuong', 'can'], dai=dict(ai='a', loai='sen-kiem', dap='phan')),
#                 cuong_do=2, thoi_luong=26, nen=TT(), cao=0.6, thang='b', xem=dict(cm=..., ad=...), xem_phan_ung=['cm', 'ad'])
#
# Trả về danh sách shot (6 pha = 6 shot, mỗi shot nhiều cú cắt bên trong):
#   1 dạo đầu  (~18%)  đối mặt, linh áp xung nhịp tim, gió, gần lặng — cắt dài 1.2–1.8 s
#   2 thăm dò  (~16%)  đòn nhẹ từ xa, né/ đỡ — cắt 1–1.5 s
#   3 dồn dập  (~20%)  lao vào, chuỗi 4–8 đòn cận chiến, cắt 0.3–0.8 s ngay lúc trúng, nhiều góc, nhịp anime 2
#   4 khựng    (~9%)   lặng tiếng + hút khí → đòn quyết định: khựng 4 khung, quay chậm ~0.9 s, bật lùi trượt bụi
#   5 đại chiêu(~23%)  tụ lực (pháp trận, linh lực dâng, âm dâng, đổi màu khung, cận tay kết ấn) → bùng nổ, sóng xung kích, toàn cảnh quy mô
#   6 dư âm    (~14%)  bụi lắng, người ngã, người thắng thở dốc, người xem phản ứng
# Thời gian: mọi mốc lên kế hoạch theo GIÂY THẬT; hành động/ hiệu ứng/ máy quay được đổi sang thời gian cảnh bằng bang_tg (giống hệt trandau.js).
# Chiêu (chieu_thuc.a/.b): 'chi' kiếm chỉ phóng kiếm khí · 'chuong' chưởng khí · 'can' cận chiến chưởng/ chỉ · 'phi-kiem' phi kiếm bay cong.
# Đại chiêu (chieu_thuc.dai): loai 'kiem-khi' | 'chuong' | 'sen-kiem' | 'phi-kiem'; dap 'trung' (trúng người nhận) | 'do' (người nhận đỡ khiên, lùi) | 'phan' (thuỷ mạc/ khiên phản xạ, người ra chiêu trúng).
import math, random, sys

FPS = 24
CO = {'toan-canh': 'W', 'goc-cao': 'W', 'toan-than': 'F', 'hai-nguoi': 'F', 'goc-thap': 'F', 'quay-vong': 'F', 'theo-lung': 'M', 'trung': 'M', 'ots': 'M', 'can': 'C', 'dac-ta': 'E'}
HEX = {'lam': '#3a7bff', 'luc': '#2bd67a', 'vang': '#ffc23a', 'do': '#ff3b22', 'tim': '#9a4bff', 'trang': '#dfe8ff', 'bac': '#c8d4e8', 'lua': '#ff6a1a', 'den': '#301830'}


# ---------- thời gian: thật → cảnh (đúng như engine/trandau.js) ----------
def _noi(ks, x):
    if not ks: return 1.0
    if x <= ks[0][0]: return ks[0][1]
    for (a, ra), (b, rb) in zip(ks, ks[1:]):
        if x < b: return ra + (rb - ra) * (x - a) / max(1e-6, b - a)
    return ks[-1][1]


def bang_tg(S, dai):
    n = int(math.ceil(dai * FPS)) + 2; T = [0.0] * (n + 1)
    va = (S.get('hk') or {}).get('va', [])
    for f in range(n):
        tt = f / FPS; r = _noi(S.get('toc_do'), tt)
        for a, b, c in S.get('cham') or []:
            if a <= tt < b: r *= c
        for v in va:
            k = v[2] if len(v) > 2 else 0
            if k and v[0] - 1e-6 <= tt < v[0] + k / FPS - 1e-6: r *= 0.03
        T[f + 1] = T[f] + max(0.0, r) / FPS
    return T


def canh(T, tt):
    x = tt * FPS; f = max(0, min(len(T) - 2, int(math.floor(x)))); u = x - f; return T[f] + (T[f + 1] - T[f]) * u


def that(T, t):  # nghịch: thời gian cảnh → giây thật (gần đúng)
    for f in range(len(T) - 1):
        if T[f + 1] >= t: return (f + (t - T[f]) / max(1e-9, T[f + 1] - T[f])) / FPS
    return (len(T) - 1) / FPS


# ---------- tư thế dự phòng (khi máy không có clip OpenGame) — hệ nhân vật: x = trái nhân vật, z = trước mặt ----------
P = {
    'cho': dict(handR=[-0.2, 0.92, 0.38], handL=[0.16, 0.8, 0.2], elbowR=[-0.5, -0.6, -0.3], elbowL=[0.5, -0.6, -0.3], fingR='sword', fingL='palm', spine=[0.12, 0.15, 0], drop=0.1),
    'chuan_bi': dict(handR=[-0.46, 1.22, -0.22], handL=[0.24, 1.1, 0.42], fingR='sword', fingL='sword', spine=[0.05, 0.42, 0.06], head=[0, -0.25, 0], drop=0.16),
    'ra': dict(handR=[-0.12, 1.1, 0.44], handL=[0.17, 0.96, 0.08], fingR='sword', fingL='palm', spine=[0.2, -0.38, 0], head=[0, 0.2, 0], drop=0.13),
    'quan_tinh': dict(handR=[0.08, 1.05, 0.42], handL=[0.18, 0.95, 0.02], fingR='sword', fingL='palm', spine=[0.24, -0.5, -0.04], head=[0, 0.3, 0], drop=0.18),
    'chuong_bi': dict(handR=[-0.2, 0.98, 0.02], handL=[0.2, 0.98, 0.02], fingR='palm', fingL='palm', spine=[-0.05, 0.3, 0], drop=0.2),
    'chuong_ra': dict(handR=[-0.15, 1.08, 0.46], handL=[0.15, 1.08, 0.46], fingR='palm', fingL='palm', spine=[0.22, 0, 0], drop=0.15),
    'do': dict(handR=[-0.16, 1.2, 0.34], handL=[0.16, 1.14, 0.34], fingR='palm', fingL='palm', spine=[-0.12, 0, 0], head=[0.15, 0, 0], drop=0.14),
    'trung': dict(handR=[-0.2, 1.08, 0.26], handL=[0.19, 1.02, 0.22], fingR='palm', fingL='palm', spine=[-0.42, 0.1, 0.08], head=[-0.32, 0, 0], drop=0.1),
    'ket_an': dict(handR=[-0.03, 1.18, 0.3], handL=[0.03, 1.18, 0.3], fingR='sword', fingL='sword', spine=[0.02, 0, 0], drop=0.05),
    'tho': dict(handR=[-0.18, 0.92, 0.2], handL=[0.2, 0.95, 0.16], fingR='palm', fingL='palm', spine=[0.3, 0, 0], head=[0.15, 0, 0], drop=0.14),
    'ne': dict(handR=[-0.18, 1.08, 0.26], handL=[0.18, 1.02, 0.2], fingR='palm', fingL='palm', spine=[0.1, 0.5, 0.25], drop=0.25),
}
# Các số tay ở trên viết theo thân Seed-san cũ (vai 1,32, tầm tay 0,5). Mẫu nhân vật hiện dùng đo được vai ~1,12, tầm tay ~0,37 (hệ số tư thế,
# render dò 03/01/2027: au-duong, trieu-long, nam-thuy-linh-can, vuong-lam…) → giữ nguyên GÓC tay như thiết kế, đổi toạ độ quanh vai thật.
# Trước đây: thế thủ thành tay duỗi ngang vai ("cương thi"), thế đỡ/ né tay cao hơn đầu ("tay che mặt" 56 lần/ mẫu).
VAI_GOC, VAI_THAT, K_TAY = 1.32, 1.12, 0.74
def _than(h, s):
    x0, x1 = (-0.17, -0.12) if s == 'R' else (0.17, 0.12)
    return [round(x1 + (h[0] - x0) * K_TAY, 3), round(VAI_THAT + (h[1] - VAI_GOC) * K_TAY, 3), round(h[2] * K_TAY, 3)]
for _p in P.values():
    for _s in 'RL': _p['hand' + _s] = _than(_p['hand' + _s], _s)
P['cho']['handR'] = [-0.15, 0.82, 0.22]  # thủ: khuỷu gập rõ (tầm 0,8), kiếm chỉ trước bụng — không duỗi thẳng khi giữ lâu

CLIP = {'chi': 'chem-ra', 'chuong': 'chuong', 'can': ['dam-thang', 'chem-vao', 'cui-cho', 'da-vong', 'lien-quyen'], 'phi-kiem': 'chieu-len',
        'do': 'do-don', 'ne': 'ne-xoay', 'trung': 'trung-don', 'bay': 'nga-ngua', 'cho': None,  # thế chờ: tư thế thủ của engine (tay thấp, kiếm chỉ) — clip fight_idle là thủ thế quyền Anh tay ngang mặt, nhìn xa như gãi đầu, không hợp tiên hiệp (tự soát tran-t24 15:24Z)
        'ket_an': 'phap-the', 'tho': None, 'dai-kiem-khi': 'quet-chieu', 'dai-chuong': 'song-chuong'}


class Pha:
    """Một pha = một shot JSON; mọi thời gian đưa vào là GIÂY THẬT."""

    def __init__(self, tran, ten, dai):
        self.tr, self.ten, self.dai = tran, ten, dai
        self.hd = {k: [] for k in tran.nv}; self.hu = []; self.cat = []; self.va = []; self.toc = []
        self.sfx = []; self.hk = dict(rung=[], loe=[], doi_mau=[], song=[], tan_anh=[]); self.lang = []; self.bc = {}; self.nv_them = {}

    # hành động: tu-the + clip (clip khớp đỉnh đòn theo giây thật `khop_tt`)
    def the(self, id, tt, tu, clip=None, khop_tt=None, goc_tt=None, tron=0.12, **k):
        nv = self.tr.nv[id]; p = dict(P[tu]); p.update(k.pop('p', {}))
        h = dict(hd='tu-the', vi=list(nv['pos']), huong='nv:' + self.tr.doi(id), cao=self.tr.san_nv.get(id, self.tr.cao), p=p, tron=tron, _tt=tt)
        if clip: h['clip'] = dict(clip) if isinstance(clip, dict) else dict(id=clip)
        if khop_tt is not None: h['_khop'] = khop_tt; h['_goc'] = goc_tt if goc_tt is not None else tt
        h.update(k); self.hd[id].append(h); return h

    def hieu(self, d, **tt_keys):  # hiệu ứng: các khoá thời gian (tu/den/ban/phan/hut…) đưa vào giây thật
        d = dict(d); d['_tt'] = tt_keys; self.hu.append(d); return d

    def may(self, tt, khoa=False, **m): self.cat.append(dict(_tt=tt, _khoa=khoa, **m))

    def tieng(self, ten, tt, to=0.6, d=None): self.sfx.append([ten, round(tt, 3), to] + ([round(d, 3)] if d else []))

    def va_cham(self, tt, manh=1.0, khung=2, kieu='nang'): self.va.append([round(tt, 3), manh, khung, kieu])

    def xuat(self):
        tr = self.tr; S = dict(ma=self.ten, dai=round(self.dai, 3), **tr.nen_shot())
        hk = {k: v for k, v in self.hk.items() if v}; hk['va'] = sorted(self.va)
        S['hk'] = hk
        if self.toc: S['toc_do'] = sorted(self.toc)
        T = bang_tg(S, self.dai); c = lambda x: round(canh(T, x), 3)
        nv = {}
        for id, spec in tr.nv.items():
            L = sorted(self.hd[id], key=lambda h: h['_tt'])
            if not L: L = [dict(hd='tu-the', vi=list(spec['pos']), huong='nv:' + tr.doi(id), cao=tr.cao, p=dict(P['cho']), clip=dict(id=CLIP['cho']), _tt=0)]
            out = []
            for h in L:
                h = dict(h); t0 = c(h.pop('_tt')); h['t0'] = max(0.0, t0)
                if '_khop' in h:
                    g = c(h.pop('_goc')); h['clip']['khop'] = round(c(h.pop('_khop')) - g, 3); h['clip']['tu0'] = round(g - h['t0'], 3)
                for key in ('t1',):
                    if key in h: h[key] = c(h[key])
                if h.get('hd') == 'bi-day': h['bay'] = round(c(h.pop('_het')) - t0, 3)
                out.append(h)
            out[0]['t0'] = 0
            d = dict(ma=spec['ma'], hd=out, nhin=[[0, 'nv:' + tr.doi(id)]])  # võ sĩ: tư thế đánh do công thức lo
            if not getattr(self, 'thoai', None): d['dien_xuat'] = False  # nhịp đánh thuần: tắt diễn xuất tự động; nhịp có thoại giữ đầu/ mắt/ mặt/ thở (cử chỉ tay dienxuat.js chỉ chạy khi 'dung' nên không phá thế) — hết 'đứng đơ > 3 s lúc có thoại' (tran-t24 kb/kc/kd/kg)
            if spec.get('nhip_pha', {}).get(self.ten): d['nhip'] = 2
            for key in ('bieucam', 'gio_toc'):
                v = spec.get('_' + key, {}).get(self.ten)
                if v: d[key] = [[c(a), b] for a, b in sorted(v, key=lambda x: x[0])]
            v = spec.get('_an', {}).get(self.ten)  # ấn quyết (engine/anquyet.js)
            if v: d['quyet'] = [[c(a), ten, o] if o else [c(a), ten] for a, ten, o in sorted(v, key=lambda x: x[0])]
            if spec.get('bieucam_co'): d['bieucam_co'] = spec['bieucam_co']
            nv[id] = d
        nv.update(tr.xem); nv.update(self.nv_them); S['nv'] = nv
        hu = []
        for h in self.hu:
            h = dict(h); ks = h.pop('_tt')
            for k2, v in ks.items(): h[k2] = [c(v[0]), c(v[1])] if isinstance(v, (list, tuple)) else c(v)
            if isinstance(h.get('duong'), list) and h['duong'] and h['duong'][0][0] == '_t': h['duong'] = [[c(q[1])] + q[2:] for q in h['duong']]
            hu.append(h)
        S['hu'] = tr.hu_nen() + hu
        may = []
        for m in sorted(self.cat, key=lambda m: m['_tt']):
            m = dict(m); t = c(m.pop('_tt')); m.pop('_khoa', None); m.pop('_noi', None); m['t'] = t; may.append(m)
        S['may'] = may; S['_cat_that'] = [[round(m['_tt'], 3), m.get('kieu') or 'tay'] for m in sorted(self.cat, key=lambda m: m['_tt'])]
        if getattr(self, 'thoai', None): S['thoai'] = [dict(l) for l in self.thoai]  # thoại đè lên hình đánh (giây thật)
        am = dict(sfx=self.sfx, nhac=self.nhac[0], nhac_to=self.nhac[1]); am['nen'] = [['gio', 0.3]]
        if self.lang: am['lang'] = self.lang
        S['am'] = am
        if self.bc: S['bc'] = {**S.get('bc', {}), **self.bc}
        return S


class Tran:
    def __init__(self, a, b, chieu_thuc, cuong_do, nen, cao, thang, xem, xem_phan_ung, seed, ben):
        self.R = random.Random(seed); self.cao = cao; self.nen = nen or {}; self.xem = xem or {}; self.xem_pu = xem_phan_ung or list(self.xem)[:2]
        self.nv = {a['id']: dict(a, pos=list(a['vi']), vai='a'), b['id']: dict(b, pos=list(b['vi']), vai='b')}
        self.A, self.B = a['id'], b['id']; self.ct = chieu_thuc or {}; self.cd = max(1, min(3, cuong_do)); self.ben = ben
        self.thang = self.B if thang in ('b', b['id']) else self.A; self.thua = self.doi(self.thang)
        self.lastK = None; self.lastCo = None; self.lastDai = None; self.san_nv = {}; self.lo = []  # độ cao sàn riêng (người rơi khỏi đài); chỗ đám đông dạt ra

    def doi(self, id): return self.B if id == self.A else self.A

    def nen_shot(self):
        d = {k: v for k, v in self.nen.items() if k not in ('hu',)}; d.setdefault('dienanh', 'tran-dau'); return d

    def hu_nen(self):  # đám đông dạt ra chỗ người bị hất đáp (self.lo: [x, z, R])
        return [dict(h, tranh=(h.get('tranh') or []) + self.lo) if h.get('loai') == 'dam-nguoi' and self.lo else h for h in self.nen.get('hu', [])]

    # hình học
    def huong_uv(self, id):  # vector đơn vị từ id tới đối thủ
        p, q = self.nv[id]['pos'], self.nv[self.doi(id)]['pos']; dx, dz = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dz) or 1; return dx / L, dz / L

    def diem(self, id, y=1.15, toi=0.0):  # điểm trên người id (ngực), lệch về phía đối thủ `toi` m
        p = self.nv[id]['pos']; ux, uz = self.huong_uv(id); return [round(p[0] + ux * toi, 3), round(self.cao + y, 3), round(p[1] + uz * toi, 3)]

    def giua(self, y=1.0):
        p, q = self.nv[self.A]['pos'], self.nv[self.B]['pos']; return [round((p[0] + q[0]) / 2, 3), round(self.cao + y, 3), round((p[1] + q[1]) / 2, 3)]

    def goc_truc(self):  # góc (độ) của trục A→B trong mặt phẳng, để máy "ngang trục"
        p, q = self.nv[self.A]['pos'], self.nv[self.B]['pos']; return math.degrees(math.atan2(q[0] - p[0], q[1] - p[1]))

    # chọn kiểu máy không trùng kiểu/ cỡ với cú trước
    def chon(self, ung_vien):
        L = [m for m in ung_vien if m['kieu'] != self.lastK and CO.get(m['kieu']) != self.lastCo] or [m for m in ung_vien if m['kieu'] != self.lastK] or ung_vien
        m = dict(self.R.choice(L)); self.lastK = m['kieu']; self.lastCo = CO.get(m['kieu']); return m

    def dat(self, pha, tt, m, khoa=False):
        m = dict(m); self.lastK = m['kieu']; self.lastCo = CO.get(m['kieu'])
        m.setdefault('ben', self.ben); pha.may(tt, khoa, **m)

    # ----- một đòn: chuẩn bị → ra đòn → (bay) → va chạm → quán tính/ hồi -----
    def don(self, pha, atk, ti, loai='chi', pu='do', manh=1.0, chuan_bi=None, bay=None, lui=None):
        dfn = self.doi(atk); nvA = self.nv[atk]; mau = nvA.get('mau', 'lam'); ux, uz = self.huong_uv(atk)
        bay = bay if bay is not None else (0.0 if loai == 'can' else 0.16 if loai == 'chi' else 0.22)
        cb = chuan_bi if chuan_bi is not None else (0.22 if loai == 'can' else 0.34) * (1 + 0.5 * (manh - 1))
        tr_ = ti - bay; ts = tr_ - cb  # tr_ = lúc ra đòn (đỉnh đòn), ts = bắt đầu chuẩn bị
        ck = CLIP[loai] if loai != 'can' else self.R.choice(CLIP['can']); ck = ck if isinstance(ck, str) else ck[0]
        clip = dict(id=ck, lap=False, giu=0.28)  # giữ dáng ở đỉnh đòn ~7 khung (review v14)
        bi, ra = ('chuong_bi', 'chuong_ra') if loai == 'chuong' else ('chuan_bi', 'ra')
        self_ = pha.the(atk, ts, bi, clip=clip, khop_tt=tr_, goc_tt=ts, tron=0.1)
        pha.the(atk, tr_ - 0.05, ra, clip=dict(clip), khop_tt=tr_, goc_tt=ts, tron=0.05)
        pha.the(atk, tr_ + 0.3, 'quan_tinh' if loai != 'chuong' else 'chuong_ra', clip=dict(clip), khop_tt=tr_, goc_tt=ts, tron=0.12)
        pha.the(atk, ti + 0.55 + 0.2 * manh, 'cho', clip=dict(id=CLIP['cho']), tron=0.35)
        pha.tieng('whoosh', max(0, tr_ - 0.12 - 0.05 * manh), 0.5 + 0.3 * manh, 0.2 + 0.12 * manh + bay)
        A = self.diem(atk, 1.35, 0.45); B = self.diem(dfn, 1.15, -0.15)
        if loai == 'chi':
            pha.hieu(dict(loai='vet-tay', nv=atk, bo='tayP', mau=mau, rong=round(0.1 + 0.05 * manh, 3)), tu=tr_ - 0.08, den=tr_ + 0.3)
            pha.hieu(dict(loai='kiem-khi', a=A, b=B if pu != 'ne' else self.diem(dfn, 1.2, -2.5), mau=mau, rong=round(0.28 + 0.14 * manh, 3), cong=[0, 0.15 * self.R.choice([-1, 1]), 0]), tu=tr_, den=ti if pu != 'ne' else ti + 0.2)
        elif loai == 'chuong':
            pha.hieu(dict(loai='song-khi', vi=self.diem(atk, 1.25, 0.6), huong=[round(ux, 3), 0, round(uz, 3)], mau=mau, co=round(0.9 + 0.3 * manh, 2)), tu=tr_)
        elif loai == 'phi-kiem':
            S0 = self.diem(atk, 1.6, 0.3); M = self.giua(2.4 + 0.5 * manh); side = self.R.choice([-1, 1])
            M = [M[0] - uz * 1.2 * side, M[1], M[2] + ux * 1.2 * side]
            pha.hieu(dict(loai='phi-kiem', mau=mau, co=1.2, duong=duong_cong(S0, M, B, tr_, ti)), tu=tr_, den=ti + 0.05)
            pha.hieu(dict(loai='vet-sang', a=S0, b=B, mau=mau), tu=tr_, den=ti)
        else:  # cận chiến: vệt tay cong
            pha.hieu(dict(loai='vet-tay', nv=atk, bo='tayP', mau=mau, rong=0.08), tu=tr_ - 0.06, den=tr_ + 0.2)
        # phản ứng người nhận
        cham = self.diem(dfn, 1.2, 0.35 if loai == 'can' else 0.6)
        if pu == 'ne':
            p = self.nv[dfn]['pos']; side = self.R.choice([-1, 1]); moi = [round(p[0] - uz * 0.75 * side, 3), round(p[1] + ux * 0.75 * side, 3)]
            pha.the(dfn, ti - 0.2, 'ne', clip=dict(id=CLIP['ne'], lap=False), tron=0.08)
            pha.hd[dfn].append(dict(hd='di', tu=list(p), den=moi, t0=None, _tt=ti - 0.18, t1=ti + 0.12, huong='nv:' + atk, cao=self.cao, clip=dict(id=CLIP['ne'], lap=False, tu=0.15), tron=0.05))
            self.nv[dfn]['pos'] = moi; pha.the(dfn, ti + 0.35, 'cho', clip=dict(id=CLIP['cho']), tron=0.3)
            pha.tieng('whoosh', ti - 0.05, 0.4, 0.25)
            return ti
        if pu == 'do':
            pha.the(dfn, ti - 0.16, 'do', clip=dict(id=CLIP['do'], lap=False, tu=0.2), tron=0.08)
            pha.hieu(dict(loai='tia-lua', vi=cham, mau=mau if loai != 'can' else 'vang', n=int(40 + 30 * manh), co=round(0.4 + 0.3 * manh, 2)), tu=ti)
            if manh >= 1: pha.hieu(dict(loai='khien-sang', vi=self.diem(dfn, 1.25, 0.55), r=0.8, mau=self.nv[dfn].get('mau', 'lam'), huong=[round(-ux, 3), 0, round(-uz, 3)]), tu=ti - 0.15, den=ti + 0.4)
            self.truot(pha, dfn, ti, lui if lui is not None else 0.25 * manh, 0.25)
            pha.va_cham(ti, round(0.35 + 0.35 * manh, 2), 2, 'kiem' if loai in ('can', 'chi', 'phi-kiem') else 'nhe')
            pha.the(dfn, ti + 0.4, 'cho', clip=dict(id=CLIP['cho']), tron=0.3)
        else:  # trúng / bay
            nang = pu == 'bay'
            pha.hieu(dict(loai='va-cham', vi=cham, mau=mau, co=round(0.7 + 0.5 * manh, 2), n_da=10 if nang else 0, dat=0), tu=ti)
            pha.hieu(dict(loai='tia-lua', vi=cham, mau=mau, n=70, co=0.7), tu=ti)
            pha.va_cham(ti, round(0.6 + 0.4 * manh, 2), 4 if nang else 3, 'no' if nang and manh > 1.4 else 'nang')
            pha.hk['rung'].append([round(ti, 3), round(0.2 + 0.2 * manh, 2)])
            self.bieu(pha, dfn, ti, dict(angry=0.3, surprised=0.6, blink=0.4)); self.gio(pha, dfn, ti, 2.4 * manh, atk)
            if nang: self.bay(pha, dfn, ti, lui if lui is not None else 1.8 * manh, atk)
            else:
                pha.the(dfn, ti, 'trung', clip=dict(id=CLIP['trung'], lap=False), tron=0.04)
                self.truot(pha, dfn, ti, lui if lui is not None else 0.6 * manh, 0.35)
                pha.the(dfn, ti + 0.6, 'cho', clip=dict(id=CLIP['cho']), tron=0.35)
        return ti

    def truot(self, pha, id, tt, lui, dur):  # trượt lùi trên nền + vệt bụi
        if lui < 0.05: return
        p = self.nv[id]['pos']; ux, uz = self.huong_uv(id); moi = [round(p[0] - ux * lui, 3), round(p[1] - uz * lui, 3)]
        h = pha.hd[id][-1] if pha.hd[id] and pha.hd[id][-1]['_tt'] >= tt - 0.2 else None
        if h: h['vi'] = list(p)
        pha.hd[id].append(dict(hd='di', tu=list(p), den=moi, _tt=tt + 0.01, t1=tt + dur, huong='nv:' + self.doi(id), cao=self.cao, lui=True, clip=dict(id=CLIP['do'], lap=False, tu=0.4), tron=0.04))
        for i in range(3 if lui > 0.4 else 2):
            u = (i + 0.5) / 3; pha.hieu(dict(loai='bui-no', vi=[round(p[0] - ux * lui * u, 3), self.cao + 0.02, round(p[1] - uz * lui * u, 3)], co=round(0.25 + 0.15 * lui, 2)), tu=tt + dur * u)
        self.nv[id]['pos'] = moi

    def bay(self, pha, id, tt, lui, atk, den=None, san=None):  # bị hất văng: bay lùi, rơi, trượt, vệt bụi + vết nứt nơi trúng; den/ san: điểm đáp + độ cao sàn đáp (rơi khỏi đài: san 0)
        p = self.nv[id]['pos']; ux, uz = self.huong_uv(id); moi = [round(p[0] - ux * lui, 3), round(p[1] - uz * lui, 3)] if den is None else list(den); lui = math.dist(p, moi); het = tt + 0.45 + 0.12 * lui
        mep = {'thuong-tung': 4.1}.get(self.nen.get('boicanh'))  # nửa bề rộng đài: văng quá mép thì rơi xuống đất, không nằm lơ lửng ngang mặt đài (Mac)
        if san is None and mep and self.cao > 0 and max(abs(moi[0]), abs(moi[1])) > mep: san = 0.0
        sn = self.cao if san is None else san; hh = dict(nen=round(self.cao - sn, 3)) if sn < self.cao else {}; self.san_nv[id] = sn; self.lo.append([moi[0], moi[1], 1.6])
        pha.hd[id].append(dict(hd='bi-day', vi=list(p), den=moi, huong='nv:' + atk, cao=round(0.35 + 0.15 * lui, 2), san=sn, cat=True, _tt=tt, _het=het, clip=dict(id=CLIP['bay'], lap=False, dich=False), **hh))
        n = max(3, int(lui * 2))
        for i in range(n):
            u = 0.45 + 0.55 * (i + 1) / n; pha.hieu(dict(loai='bui-no', vi=[round(p[0] + (moi[0] - p[0]) * u, 3), sn + 0.02, round(p[1] + (moi[1] - p[1]) * u, 3)], co=round(0.35 + 0.25 * (i == n - 1), 2)), tu=tt + (het - tt) * u)
        pha.hieu(dict(loai='vet-nut', vi=[round(p[0] - ux * lui * 0.6, 3), sn + 0.01, round(p[1] - uz * lui * 0.6, 3)], dai=round(lui * 0.7, 2), huong=round(math.degrees(math.atan2(-uz, -ux)), 1)), tu=het - 0.1)
        pha.tieng('da-vo', het - 0.05, 0.5, 1.2)
        self.nv[id]['pos'] = moi

    def an(self, pha, id, tt, ten, **o): self.nv[id].setdefault('_an', {}).setdefault(pha.ten, []).append([tt, ten, o])  # ấn quyết theo giây thật

    def bieu(self, pha, id, tt, e): self.nv[id].setdefault('_bieucam', {}).setdefault(pha.ten, []).append([tt, e])

    def gio(self, pha, id, tt, manh, tu_id):  # tóc áo giật theo hướng đòn
        ux, uz = self.huong_uv(tu_id); L = self.nv[id].setdefault('_gio_toc', {}).setdefault(pha.ten, [])
        L.append([tt, [round(ux * manh, 2), 0.6, round(uz * manh, 2)]]); L.append([tt + 0.9, [0, 0.2, 0]])

    def lao(self, pha, id, t0, t1, cach=1.1):  # đạp không lao tới (tàn ảnh + vệt sáng + whoosh)
        p = self.nv[id]['pos']; q = self.nv[self.doi(id)]['pos']; dx, dz = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dz) or 1
        moi = [round(q[0] - dx / L * cach, 3), round(q[1] - dz / L * cach, 3)]
        pha.the(id, t0 - 0.2, 'chuan_bi', clip=dict(id='nhay-da', lap=False), tron=0.1)
        pha.hd[id].append(dict(hd='di', tu=list(p), den=moi, _tt=t0, t1=t1, huong='nv:' + self.doi(id), cao=self.cao, clip=dict(id='chay-nhanh'), tron=0.05))
        pha.hieu(dict(loai='vet-sang', a=[p[0], self.cao + 1.0, p[1]], b=[moi[0], self.cao + 1.0, moi[1]], mau=self.nv[id].get('mau', 'lam')), tu=t0, den=t1 + 0.2)
        pha.hieu(dict(loai='bui-no', vi=[p[0], self.cao + 0.02, p[1]], co=0.45), tu=t0)
        pha.hk['tan_anh'].append([round(t0, 3), round(t1, 3)]); pha.tieng('whoosh', t0 - 0.05, 0.7, t1 - t0 + 0.1)
        self.nv[id]['pos'] = moi


def duong_cong(A, M, B, t0, t1, n=10):  # phi kiếm bay cong Bezier, tăng tốc dần (quán tính) — mốc thời gian giây thật, xuat() đổi sang cảnh
    out = []
    for i in range(n + 1):
        u = i / n; w = u ** 1.6; q = [(1 - w) ** 2 * a + 2 * (1 - w) * w * m + w * w * b for a, m, b in zip(A, M, B)]
        out.append(['_t', round(t0 + (t1 - t0) * u, 3)] + [round(x, 3) for x in q])
    return out


ALT = {'W': ['trung', 'can', 'toan-than'], 'F': ['trung', 'can', 'dac-ta'], 'M': ['toan-than', 'can', 'goc-thap'], 'C': ['toan-than', 'trung', 'goc-thap'], 'E': ['trung', 'toan-than']}


def _seq(phas):
    seq = []
    for p in phas:
        p.cat.sort(key=lambda m: m['_tt'])
        for i, m in enumerate(p.cat):
            t1 = p.cat[i + 1]['_tt'] if i + 1 < len(p.cat) else p.dai; seq.append(dict(p=p, i=i, m=m, d=t1 - m['_tt']))
    return seq


def _sua_nhip(phas, R):
    """Sửa cả khối: không cú < 0,28 s; không 2 cú liền cùng kiểu/ cỡ cảnh; không 2 cú liền lệch độ dài < 0,12 s."""
    for p in phas:  # 1. bỏ cú quá ngắn (giữ cú cắt đúng va chạm, bỏ cú trước nó)
        vat = {round(v[0], 2) for v in p.va}; doi = True
        while doi:
            doi = False; p.cat.sort(key=lambda m: m['_tt'])
            for i in range(1, len(p.cat)):
                t1 = p.cat[i + 1]['_tt'] if i + 1 < len(p.cat) else p.dai
                if t1 - p.cat[i]['_tt'] < 0.45:
                    k = i if (round(p.cat[i]['_tt'], 2) not in vat or i + 1 >= len(p.cat)) else i + 1
                    p.cat.pop(k if k < len(p.cat) else i); doi = True; break
    seq = _seq(phas)  # 2. kiểu/ cỡ: quét xuôi
    for j in range(1, len(seq)):
        k0, k1 = seq[j - 1]['m'].get('kieu'), seq[j]['m'].get('kieu')
        if k0 == k1 or CO.get(k0) == CO.get(k1):
            nxt = seq[j + 1]['m'].get('kieu') if j + 1 < len(seq) else None
            c = [k for k in ALT[CO[k1]] if CO[k] != CO.get(k0) and CO[k] != CO.get(nxt)] or [k for k in ALT[CO[k1]] if CO[k] != CO.get(k0)]
            m = seq[j]['m']; moi = dict(_tt=m['_tt'], _khoa=m['_khoa'], kieu=R.choice(c), nv=m.get('nv'), ben=m.get('ben', 1), tay=m.get('tay', 0.5))
            if m.get('doi'): moi['doi'] = m['doi']
            if moi['kieu'] in ('trung', 'can', 'dac-ta'): moi['goc'] = R.choice([-70, 70])  # góc ngang trục: máy không chui vào người đối diện
            if moi['kieu'] == 'toan-than': moi['goc'] = R.choice([-60, 60])
            seq[j]['p'].cat[seq[j]['i']] = moi; seq[j]['m'] = moi
    def so_loi():
        q = _seq(phas); return sum(1 for a, b in zip(q, q[1:]) if abs(a['d'] - b['d']) < 0.12) + 5 * sum(1 for a in q if a['d'] < 0.45)
    for _ in range(40):  # 3. độ dài: thử dời từng ranh cắt trong pha ±0,15–0,3 s, giữ phương án giảm lỗi nhiều nhất
        base = so_loi()
        if not base: break
        best = None
        for p in phas:
            for i in range(1, len(p.cat)):
                for dt in (0.15, -0.15, 0.22, -0.22, 0.3, -0.3):
                    p.cat[i]['_tt'] += dt; ok = all(p.cat[k]['_tt'] < p.cat[k + 1]['_tt'] for k in range(len(p.cat) - 1)) and p.cat[-1]['_tt'] < p.dai - 0.28
                    v = so_loi() if ok else 99; p.cat[i]['_tt'] -= dt
                    if v < base and (best is None or v < best[0]): best = (v, p, i, dt)
        if not best: break
        best[1].cat[best[2]]['_tt'] += best[3]


def duong_cong(A, M, B, t0, t1, n=10):  # phi kiếm bay cong Bezier, tăng tốc dần (quán tính) — mốc thời gian giây thật, xuat() đổi sang cảnh
    out = []
    for i in range(n + 1):
        u = i / n; w = u ** 1.6; q = [(1 - w) ** 2 * a + 2 * (1 - w) * w * m + w * w * b for a, m, b in zip(A, M, B)]
        out.append(['_t', round(t0 + (t1 - t0) * u, 3)] + [round(x, 3) for x in q])
    return out


ALT = {'W': ['trung', 'can', 'toan-than'], 'F': ['trung', 'can', 'dac-ta'], 'M': ['toan-than', 'can', 'goc-thap'], 'C': ['toan-than', 'trung', 'goc-thap'], 'E': ['trung', 'toan-than']}


def _chia(R, tong, n, lo, hi):  # chia `tong` thành n khoảng trong [lo, hi], hai khoảng liền nhau lệch ≥ 0.12 s
    for _ in range(400):
        xs = [R.uniform(lo, hi) for _ in range(n)]; s = sum(xs); xs = [x * tong / s for x in xs]
        if all(lo * 0.9 <= x <= hi * 1.1 for x in xs) and all(abs(a - b) >= 0.12 for a, b in zip(xs, xs[1:])): return xs
    return [tong / n + (0.14 if i % 2 else -0.14) for i in range(n)]


def tran_dau(ma, a, b, chieu_thuc=None, cuong_do=2, thoi_luong=25.0, nen=None, cao=0.0, thang='b', xem=None, xem_phan_ung=None, seed=1, ben=1, ti_le=None):
    """Sinh danh sách shot (6 pha) cho một trận. Xem đầu tệp."""
    tr = Tran(a, b, chieu_thuc, cuong_do, nen, cao, thang, xem, xem_phan_ung, seed, ben); R = tr.R; A, B = tr.A, tr.B
    W = ti_le or [0.17, 0.16, 0.19, 0.12, 0.22, 0.14]; L = max(19.0, thoi_luong); d = [round(max(L * w, m), 2) for w, m in zip(W, [3.6, 3.0, 3.2, 3.5, 4.5, 3.0])]
    ctA = (tr.ct.get('a') or ['chi', 'can']); ctB = (tr.ct.get('b') or ['chuong', 'can']); dai = tr.ct.get('dai') or dict(ai=tr.thang, loai='kiem-khi', dap='trung')
    mA, mB = a.get('mau', 'lam'), b.get('mau', 'lam'); phas = []
    xa0 = math.dist(a['vi'], b['vi'])

    # 1 ── DẠO ĐẦU: đối mặt, im lặng, gió, linh áp xung nhịp tim
    p1 = Pha(tr, f'{ma}a', d[0]); p1.nhac = ('tran-dao', 0.45)
    for id in (A, B): p1.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
    p1.hieu(dict(loai='hao-quang', nv=A, mau=mA, manh=0.7, xung=64), tu=0.2, den=d[0] + 1)
    p1.hieu(dict(loai='hao-quang', nv=B, mau=mB, manh=0.7, xung=70), tu=0.8, den=d[0] + 1)
    c0 = round(max(2.1, d[0] * 0.46), 2); c = [c0] + _chia(R, d[0] - c0, 2, 0.8, 1.7) + [0]
    tr.dat(p1, 0, dict(kieu='toan-canh', nv=A, tam=tr.giua(0.8), goc=tr.goc_truc() + 90 + 25, xa=max(9, xa0 * 2.6), cao=2.6, den=dict(xa=max(8, xa0 * 2.3)), em='mem', tien_canh={'loai': 'da', 'ben': 'trai'}))
    tr.dat(p1, c[0], dict(kieu='dac-ta', nv=A, doi=B, tay=0.15)); tr.an(p1, A, max(0.3, c[0] - 0.6), 'kiem-chi', mau=mA)
    tr.dat(p1, c[0] + c[1], dict(kieu='can', nv=B, doi=A, ong=95, den=dict(ong=120), em='lin'))
    p1.hieu(dict(loai='bui-no', vi=[tr.nv[B]['pos'][0], cao + 0.02, tr.nv[B]['pos'][1]], co=0.7), tu=c[0] + c[1] + 0.15)  # linh áp đè xuống nền
    tr.gio(p1, A, c[0] + c[1] + 0.15, 1.4, B); tr.gio(p1, B, 0.3, 0.8, A)
    p1.tieng('tim', 0.2, 0.55, d[0]); p1.tieng('kiem-rung', c[0] + 0.1, 0.35, 1.4)
    p1.lang.append([0.0, c[0] * 0.8])
    phas.append(p1)

    # 2 ── THĂM DÒ: đòn nhẹ từ xa, né/ đỡ, cắt 1–1.5 s
    p2 = Pha(tr, f'{ma}b', d[1]); p2.nhac = ('tran-dao', 0.55)
    for id in (A, B): p2.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
    n2 = 2 if d[1] < 4.2 else 3; ke = _chia(R, d[1] - 0.6, n2, 1.0, 1.6); t = 0.0; ai = A
    for i in range(n2):
        ti = t + ke[i] * 0.78; loai = (ctA if ai == A else ctB)[0] if (ctA if ai == A else ctB)[0] != 'can' else 'chi'
        pu = 'ne' if i == 0 else 'do'
        tr.dat(p2, t, tr.chon([dict(kieu='hai-nguoi', nv=ai, doi=tr.doi(ai), tay=0.4), dict(kieu='toan-than', nv=ai, goc=80, ong=30, tay=0.5), dict(kieu='theo-lung', nv=ai, xa=3.4, tay=0.5)]), True)  # cú rộng thấy cả hai: ai đánh ai
        tr.don(p2, ai, ti, loai, pu, manh=0.8)
        if i == n2 - 1: tr.dat(p2, ti - 0.02 if pu == 'do' else ti - 0.25, tr.chon([dict(kieu='toan-than', nv=tr.doi(ai), goc=55, tay=0.8), dict(kieu='goc-thap', nv=tr.doi(ai), ong=26, tay=0.7), dict(kieu='hai-nguoi', nv=ai, doi=tr.doi(ai), tay=0.5)]), True)
        t += ke[i]; ai = tr.doi(ai)
    phas.append(p2)

    # 3 ── DỒN DẬP: lao vào, chuỗi đòn cận chiến, mỗi đòn một góc, cắt ngay lúc trúng
    n3 = min({1: 4, 2: 6, 3: 8}[tr.cd], max(4, int(d[2] / 0.62))); p3 = Pha(tr, f'{ma}c', d[2]); p3.nhac = ('tran-don', 0.5)
    for id in (A, B): tr.nv[id].setdefault('nhip_pha', {})[p3.ten] = True; p3.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
    tr.dat(p3, 0, dict(kieu='goc-thap', nv=A, ong=22, tay=0.6))
    tr.lao(p3, A, 0.35, 0.62, cach=1.05)
    ke = _chia(R, d[2] - 1.15, n3, 0.4, 0.8); ti = 0.78; ai = A
    POOL = lambda atk: [dict(kieu='quay-vong', nv=atk, doi=tr.doi(atk), xa=3.2, cao=0.5, goc=R.choice([40, 140, 220]), tay=1.0),
                        dict(kieu='can', nv=tr.doi(atk), doi=atk, ong=70, goc=R.choice([-72, 72]), tay=1.0),
                        dict(kieu='goc-thap', nv=atk, ong=24, tay=0.9), dict(kieu='theo-lung', nv=atk, tay=1.0), dict(kieu='toan-than', nv=tr.doi(atk), goc=R.choice([-60, 60]), ong=28, tay=1.2),
                        dict(kieu='trung', nv=atk, doi=tr.doi(atk), goc=R.choice([-75, 75]), tay=1.0), dict(kieu='dac-ta', nv=atk, doi=tr.doi(atk), goc=R.choice([-70, 70]), tay=0.8)]
    tr.dat(p3, 0.62, dict(kieu='toan-than', nv=B, goc=70, ong=30, tay=1.2))
    for i in range(n3):
        ai = A if (i % 3 != 2) else B  # người chủ động ra 2/3 số đòn, người kia phản đòn
        pu = 'trung' if i == n3 - 1 else 'do'
        tr.don(p3, ai, ti, 'can', pu, manh=0.7 + 0.1 * (i % 3), chuan_bi=0.16 + 0.05 * (i % 2))
        if i % 2 == 1 and i != n3 - 1: p3.toc += [[round(ti - 0.02, 3), 1.0], [round(ti + 0.02, 3), 0.55], [round(ti + 0.14, 3), 1.08]]; ti += ke[i]; continue  # cắt cách 2 đòn: mắt kịp đọc ai đánh ai
        m = tr.chon(POOL(ai))
        if m['kieu'] == 'quay-vong': m['den'] = dict(goc=m['goc'] + R.choice([-75, 75])); m['em'] = 'vao'; p3.hk['toc'] = [round(ti, 3), round(ti + 0.25, 3), 0.5, 0.5]  # lia nhanh theo đòn
        tr.dat(p3, ti, m, True)
        p3.toc += [[round(ti - 0.02, 3), 1.0], [round(ti + 0.02, 3), 0.55], [round(ti + 0.14, 3), 1.08]] if i != n3 - 1 else [[round(ti - 0.02, 3), 1.0], [round(ti + 0.02, 3), 0.3], [round(ti + 0.5, 3), 0.3], [round(ti + 0.7, 3), 1.0]]  # ramp vi mô; đòn cuối chậm 0,3 nửa giây
        ti += ke[i]
    phas.append(p3)

    # 4 ── KHỰNG: lặng tiếng + hút khí → đòn quyết định, khựng 4 khung, quay chậm, bật lùi
    p4 = Pha(tr, f'{ma}d', d[3]); p4.nhac = ('im', 0.0); W_, L_ = tr.thang, tr.thua
    for id in (A, B): p4.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
    ti = round(min(0.75, d[3] * 0.32), 2)
    tr.dat(p4, 0, dict(kieu='dac-ta', nv=W_, doi=L_, goc=R.choice([-70, 70]), tay=0.1))
    p4.lang.append([0.0, ti]); p4.tieng('hut', max(0, ti - 0.5), 0.7, 0.5)
    tr.don(p4, W_, ti, 'can', 'bay', manh=1.4, chuan_bi=0.42, lui=2.2)  # trúng người rõ: bay lùi + vệt bụi + nứt (review v17)
    p4.toc += [[ti - 0.01, 1.0], [ti + 0.02, 0.15], [ti + 1.2, 0.17], [ti + 1.5, 1.0]]; p4.va = [[v[0], v[1], 8, v[3]] if abs(v[0] - ti) < 1e-3 else v for v in p4.va]  # khoảnh khắc đinh: đứng hình 6 khung rồi quay chậm rõ
    g4 = R.choice([-88, 88])  # góc ngang trục: thấy cả nắm tay lẫn thân người trúng
    tr.dat(p4, ti, dict(kieu='toan-than', nv=L_, goc=g4, ong=32, tay=0.3), True)
    tr.dat(p4, ti + 0.46, dict(kieu='can', nv=L_, goc=g4, ong=62, tay=0.6), True)  # zoom giật (snap zoom) ngay sau khựng 8 khung: mặt đau, tóc giật
    tr.dat(p4, ti + 1.05, dict(kieu='toan-canh', nv=L_, tam=tr.giua(0.7), goc=tr.goc_truc() + (90 if g4 > 0 else -90), xa=7, cao=1.4, ong=28, tay=0.5), True)  # bay lùi trên đài
    if ti + 1.95 < d[3] - 0.9: tr.dat(p4, ti + 1.95, dict(kieu='goc-thap', nv=W_, ong=26, tay=0.4), True)
    p4.hk['loe'].append([round(ti, 3), 0.5]); p4.hk['song'].append([round(ti, 3), tr.diem(L_, 1.2), 0.9]); p4.hk['rung'].append([round(ti + 8 / 24, 3), 0.5])  # méo không gian đúng điểm trúng; rung khi hết khựng
    phas.append(p4)

    # 5 ── ĐẠI CHIÊU: tụ lực dài có âm dâng → bùng nổ, sóng xung kích, toàn cảnh quy mô
    ai = dai.get('ai', tr.thang); ai = A if ai in ('a', A) else B if ai in ('b', B) else ai; nhan = tr.doi(ai); mau = tr.nv[ai].get('mau', 'lam'); loai = dai.get('loai', 'kiem-khi'); dap = dai.get('dap', 'trung')
    p5 = Pha(tr, f'{ma}e', d[4]); p5.nhac = ('tran-dai', 0.6)
    for id in (A, B): p5.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
    tu_luc = round(d[4] * 0.42, 2); tr_ = tu_luc + 0.35
    p5.the(ai, 0.1, 'ket_an', clip=dict(id=CLIP['ket_an']), tay='ket-an', tron=0.3)
    p5.hieu(dict(loai='phap-tran', nv=ai, co=1.5, mau=mau, xoay=1.4), tu=0.15, den=tr_ + 1.0)
    p5.hieu(dict(loai='hao-quang', nv=ai, mau=mau, manh=1.3, xung=110), tu=0.2, den=tr_ + 0.2)
    p5.hieu(dict(loai='hat-linh', tam=tr.diem(ai, 0.0), r=3.5, n=120, mau=mau, cao=3), tu=0.3, den=tr_)
    p5.tieng('tu-luc', 0.1, 0.8, tu_luc + 0.25); p5.hk['doi_mau'].append([0.35, round(tr_ + 0.5, 2), HEX.get(mau, '#3a7bff'), 0.28, 'overlay'])
    c5 = _chia(R, tu_luc, 2, 1.0, 2.2)
    tr.dat(p5, 0, dict(kieu='goc-thap', nv=ai, ong=24, xa=2.8, den=dict(xa=2.1), em='lin', tay=0.2), True)
    tr.dat(p5, c5[0], dict(kieu='dac-ta', nv=ai, bo='tayP', goc=25, tay=0.15), True)  # cận tay kết ấn
    tr.an(p5, ai, 0.1, 'tu-linh', mau=mau, tu_dai=c5[0]); tr.an(p5, ai, c5[0] - 0.1, 'kiem-quyet', mau=mau, chuyen=0.3); tr.an(p5, ai, tu_luc - 0.05, None)  # tụ linh → kết kiếm quyết (xung sáng) → nhả để ra chiêu
    p5.lang.append([round(tu_luc + 0.1, 2), round(tr_, 2)])
    # ra chiêu
    kc = CLIP['dai-chuong'] if loai == 'chuong' else CLIP['dai-kiem-khi']
    p5.the(ai, tu_luc, 'chuan_bi' if loai != 'chuong' else 'chuong_bi', clip=dict(id=kc, lap=False), khop_tt=tr_, goc_tt=tu_luc, tron=0.1)
    p5.the(ai, tr_ - 0.04, 'ra' if loai != 'chuong' else 'chuong_ra', clip=dict(id=kc, lap=False), khop_tt=tr_, goc_tt=tu_luc, tron=0.05)
    tr.dat(p5, tu_luc, dict(kieu='theo-lung', nv=ai, xa=3.4, tay=0.6), True)
    S0 = tr.diem(ai, 1.35, 0.5); Bp = tr.diem(nhan, 1.15, -0.1); ti = tr_ + 0.32
    if loai == 'sen-kiem': p5.hieu(dict(loai='sen-kiem', nv=ai, n=9, dich=nhan), tu=0.4, den=ti + 0.4, ban=[tr_, ti + 0.3])
    elif loai == 'chuong': p5.hieu(dict(loai='song-khi', vi=S0, huong=[round(x, 3) for x in (tr.huong_uv(ai)[0], 0, tr.huong_uv(ai)[1])], mau=mau, co=2.2), tu=tr_)
    elif loai == 'phi-kiem': p5.hieu(dict(loai='phi-kiem', mau=mau, co=1.8, duong=duong_cong(S0, tr.giua(3.6), Bp, tr_, ti)), tu=tr_, den=ti)
    else:
        for j in range(3 + tr.cd):
            lech = (j - (2 + tr.cd) / 2) * 0.35; p5.hieu(dict(loai='kiem-khi', a=[S0[0], S0[1] + lech * 0.4, S0[2]], b=[Bp[0], Bp[1] + lech * 0.25, Bp[2]], mau=mau, rong=0.55, cong=[0, 0.3 * (1 if j % 2 else -1), 0]), tu=tr_ + 0.04 * j, den=ti + 0.04 * j)
    p5.tieng('whoosh', tr_ - 0.1, 1.0, 0.6); p5.tieng('kiem-rung', tr_, 0.5, 1.2)
    nguoi_trung = nhan
    if dap == 'phan':  # màn nước/ khiên hứng rồi phản xạ về người ra chiêu
        mau2 = tr.nv[nhan].get('mau', 'lam'); ux, uz = tr.huong_uv(nhan)
        p5.hieu(dict(loai='thuy-mac', nv=nhan, huong=[round(ux, 3), round(uz, 3)], dich=ai), tu=tr_ - 1.2, den=ti + 0.85, hut=[ti - 0.1, ti + 0.35], phan=[ti + 0.35, ti + 0.75])
        tr.dat(p5, ti - 0.05, dict(kieu='ots', nv=ai, doi=nhan, tay=0.8), True)
        p5.va_cham(ti, 0.5, 2, 'kiem'); p5.tieng('kiem-rung', ti, 0.5, 1.0)
        ti = ti + 0.8; nguoi_trung = ai
    if dap == 'do':
        p5.hieu(dict(loai='khien-sang', vi=tr.diem(nhan, 1.25, 0.6), r=1.2, mau=tr.nv[nhan].get('mau', 'lam'), nut=0.6), tu=ti - 0.3, den=ti + 1.0)
        tr.don(p5, ai, ti, 'chuong' if loai == 'chuong' else 'chi', 'do', manh=1.8, chuan_bi=0.01, bay=0.0, lui=1.2); nguoi_trung = None
    # bùng nổ
    no_vi = tr.diem(nguoi_trung or nhan, 1.1)
    p5.hieu(dict(loai='va-cham', vi=no_vi, mau=mau, co=1.5, tang=True, n_da=28, dat=0), tu=ti)
    p5.hieu(dict(loai='bui-no', vi=[no_vi[0], cao + 0.02, no_vi[2]], co=1.8), tu=ti + 0.05)
    p5.hieu(dict(loai='vet-nut', vi=[no_vi[0], cao + 0.01, no_vi[2]], dai=3.6, huong=R.randint(0, 180)), tu=ti)
    p5.va_cham(ti, 1.2, 3, 'no'); p5.tieng('song-xung', ti + 0.02, 0.9); p5.hk['song'].append([round(ti, 3), no_vi, 1.0]); p5.hk['rung'].append([round(ti, 3), 0.6]); p5.hk['loe'].append([round(ti, 3), 0.45])
    p5.toc += [[ti - 0.01, 1.0], [ti + 0.03, 0.35], [ti + 0.7, 0.4], [ti + 1.0, 1.0]]
    if nguoi_trung:
        tr.bieu(p5, nguoi_trung, ti, dict(angry=0.2, sad=0.5, surprised=0.7)); tr.gio(p5, nguoi_trung, ti, 3.2, tr.doi(nguoi_trung))
        tr.bay(p5, nguoi_trung, ti, 2.8 + 0.4 * tr.cd, tr.doi(nguoi_trung))
    tr.dat(p5, ti, dict(kieu='toan-canh', nv=nguoi_trung or nhan, tam=no_vi, goc=tr.goc_truc() + 90 - 20, xa=max(11, xa0 * 3), cao=3.2, den=dict(xa=max(12, xa0 * 3.3)), em='ra', tay=0.5), True)
    if ti + 1.6 < d[4] - 0.5: tr.dat(p5, ti + 1.6, dict(kieu='goc-cao', nv=nguoi_trung or nhan, tay=0.3), True)
    phas.append(p5)

    # 6 ── DƯ ÂM: bụi lắng, người ngã, người thắng thở dốc, người xem phản ứng
    p6 = Pha(tr, f'{ma}f', d[5]); p6.nhac = ('tran-du', 0.45); W_ = tr.doi(nguoi_trung) if nguoi_trung else tr.thang; L_ = tr.doi(W_)
    p6.the(W_, 0, 'tho', clip=dict(id=CLIP['tho'])); tr.bieu(p6, W_, 0, dict(relaxed=0.3))  # không dùng ấn 'thu-cong': hai tay nâng quá đầu rồi ép xuống, cận mặt nhìn như ôm đầu (Mac)
    if nguoi_trung: p6.hd[L_].append(dict(hd='nam', vi=list(tr.nv[L_]['pos']), huong='nv:' + W_, cao=tr.san_nv.get(L_, cao), _tt=0))
    else: p6.the(L_, 0, 'tho', clip=dict(id=CLIP['tho']))
    p6.hieu(dict(loai='bui-no', vi=[tr.nv[L_]['pos'][0], tr.san_nv.get(L_, cao) + 0.02, tr.nv[L_]['pos'][1]], co=1.2, mau=[0.55, 0.5, 0.45]), tu=-1.4)
    c6 = [round(d[5] * 0.5, 2)] + _chia(R, d[5] * 0.5, 2, 0.6, 1.4)
    tr.dat(p6, 0, dict(kieu='toan-canh', nv=L_, tam=tr.giua(0.6), goc=tr.goc_truc() + 90 + 40, xa=max(10, xa0 * 2.8), cao=2.0, den=dict(xa=max(9, xa0 * 2.5)), em='mem'), True)
    tr.dat(p6, c6[0], dict(kieu='can', nv=W_, doi=L_, ong=85, tay=0.15), True)
    xem_id = next((x for x in tr.xem_pu if x in tr.xem), None)
    tr.dat(p6, c6[0] + c6[1], dict(kieu='trung', nv=xem_id, doi=W_, tay=0.15) if xem_id else dict(kieu='goc-thap', nv=W_, ong=28), True)
    p6.tieng('tho-doc', c6[0], 0.45, c6[1]); p6.tieng('da-vo', 0.1, 0.25, 1.2)
    phas.append(p6)
    for _ in range(12): _sua_nhip(phas, R)
    return [p.xuat() for p in phas]


# ---------- KỊCH BẢN TRẬN THEO NHỊP (lượt 7): trận trong truyện có diễn biến riêng (đấu pháp, phản xạ, ném bùa…) ----------
# tran_kich_ban(ma, a, b, nhip=[...], nen, cao, xem, seed) → mỗi nhịp một shot. Loại nhịp:
#   {'loai': 'dao-dau', 'dai': 4}                                                        đối mặt, linh áp xung nhịp tim, gần lặng
#   {'loai': 'tu-luc', 'ai': 'a', 'quyet': 'kiem-quyet', 'dai': 4, 'hu': [...]}          tụ lực: pháp trận, hào quang xung, tụ linh → ấn; góc thấp → toàn thân thấy hiệu ứng → cận tay
#   {'loai': 'ban', 'ai': 'a', 'so_don': 5, 'dap': 'trung'|'do'|'hut', 'dai': 3.5}       bắn chiêu liên tiếp (kiếm chỉ vạch quyết), cắt theo va chạm cách 2 đòn
#   {'loai': 'phong', 'ai': 'b', 'quyet': 'ket-an', 'dai': 3, 'lui': 1.2, 'hu': [...]}   phòng/ thi pháp phòng (thuỷ mạc, khiên…)
#   {'loai': 'khung', 'ai': 'b', 'dai': 3.5, 'den': [x, z], 'san': 0}                    đòn quyết định: lặng + hút khí, khựng 8 khung, zoom giật, bay tới `den`, đáp sàn `san`
#   {'loai': 'du-am', 'dai': 3.5}                                                        bụi lắng, người thắng thu công, thở dốc
# Mọi nhịp: 'thoai': [{'vai','nv','text'[,'to','nghi']}] → lồng tiếng đè lên hình đánh, nối tiếp từ 0,4 s; nhịp tự dài ra vừa câu (~0,07 s/ký tự);
#   người nói là người xem/ võ sĩ → MỘT cú phản ứng (cận người nói) ≤ 2 s đầu câu rồi trở lại hình đánh ('khong_cat_noi': True để bỏ).
#   'hu': hiệu ứng riêng của truyện (khoá tu/den/ban/phan/hut theo giây thật trong nhịp); 'nhac': ('tran-don', 0.5); 'ma': mã shot riêng.
DOC = 0.07
NHAC_NHIP = {'dao-dau': ('tran-dao', 0.45), 'tu-luc': ('tran-dai', 0.5), 'ban': ('tran-don', 0.5), 'phong': ('tran-don', 0.45), 'khung': ('im', 0.0), 'du-am': ('tran-du', 0.45)}


def _dai_thoai(L): return sum(len(l['text']) * DOC + 0.55 for l in L)


def _cu_danh(p, t):  # cú hình đánh đang chạy tại t (để trở lại sau cú phản ứng người nói)
    L = sorted([m for m in p.cat if m['_tt'] <= t and not m.get('_noi')], key=lambda m: m['_tt']); m = dict(L[-1] if L else p.cat[0])
    for k in ('_tt', '_khoa', '_noi'): m.pop(k, None)
    return m


def tran_kich_ban(ma, a, b, nhip, nen=None, cao=0.0, xem=None, seed=1, ben=1):
    tr = Tran(a, b, {}, 2, nen, cao, 'b', xem, None, seed, ben); R = tr.R; A, B = tr.A, tr.B; phas = []
    def ai_(x): return A if x in ('a', A) else B if x in ('b', B) else x
    for k, nb in enumerate(nhip):
        L = nb.get('thoai') or []; dai = round(max(nb.get('dai', 3.5), 0.4 + _dai_thoai(L) + 0.5), 2); lo = nb['loai']
        p = Pha(tr, nb.get('ma') or f'{ma}{chr(97 + k)}', dai); p.nhac = tuple(nb.get('nhac') or NHAC_NHIP[lo])
        for id in (A, B): p.the(id, 0, 'cho', clip=dict(id=CLIP['cho']))
        X = ai_(nb.get('ai', 'a')); Y = tr.doi(X); mau = tr.nv[X].get('mau', 'lam')
        if lo == 'dao-dau':
            c0 = round(max(2.0, dai * 0.45), 2)
            tr.dat(p, 0, dict(kieu='toan-canh', nv=A, tam=tr.giua(0.8), goc=tr.goc_truc() + 115, xa=9, cao=2.6, den=dict(xa=8), em='mem'))
            tr.dat(p, c0, dict(kieu='dac-ta', nv=A, doi=B, tay=0.15)); tr.dat(p, c0 + (dai - c0) * 0.5, dict(kieu='can', nv=B, doi=A, ong=95))
            for id, bpm in ((A, 64), (B, 70)): p.hieu(dict(loai='hao-quang', nv=id, mau=tr.nv[id].get('mau', 'lam'), manh=0.7, xung=bpm), tu=0.2, den=dai + 1)
            p.tieng('tim', 0.2, 0.5, dai); p.lang.append([0.0, min(2.0, c0 * 0.8)])
        elif lo == 'tu-luc':
            c = _chia(R, dai, 3, 0.9, 2.2); q = nb.get('quyet', 'kiem-quyet')
            tr.an(p, X, 0.05, 'tu-linh', mau=mau, tu_dai=c[0] + c[1]); tr.an(p, X, c[0] + c[1] - 0.15, q, mau=mau, chuyen=0.3)
            p.hieu(dict(loai='phap-tran', nv=X, co=1.4, mau=mau, xoay=1.2), tu=0.1, den=dai + 0.5); p.hieu(dict(loai='hao-quang', nv=X, mau=mau, manh=1.2, xung=100), tu=0.1, den=dai + 0.5)
            p.tieng('tu-luc', 0.1, 0.7, dai); p.hk['doi_mau'].append([0.4, dai, HEX.get(mau, '#3a7bff'), 0.2, 'overlay'])
            tr.dat(p, 0, dict(kieu='goc-thap', nv=X, ong=24, xa=2.8, den=dict(xa=2.2), em='lin', tay=0.2))
            tr.dat(p, c[0], dict(kieu='toan-than', nv=X, goc=R.choice([-60, 60]), ong=30, tay=0.3))  # thấy hiệu ứng đã thành hình quanh người
            tr.dat(p, c[0] + c[1], dict(kieu='trung', nv=X, bo='tayP', goc=R.choice([-35, 35]), ong=70, tay=0.15))  # cận tay kết ấn: cỡ trung nhắm vào tay, góc chéo — thấy tay + mặt (tele đặc tả hay chỉ thấy tay áo)
        elif lo == 'ban':
            n = nb.get('so_don', 5); dap = nb.get('dap', 'trung'); ke = _chia(R, max(1.2, dai - 0.9), n, 0.32, 0.7); ti = 0.55
            tr.an(p, X, 0.0, 'kiem-chi-chi', mau=mau, vach=[[0, 0, 0], [0.1, 0.06, 0.04], [-0.08, 0.02, 0.06], [0.06, 0.08, 0.05]], vach_dai=dai)
            tr.dat(p, 0, dict(kieu='theo-lung', nv=X, xa=3.2, tay=0.5))
            POOL = [dict(kieu='toan-than', nv=Y, goc=R.choice([-65, 65]), ong=30, tay=1.0), dict(kieu='goc-thap', nv=X, ong=24, tay=0.8), dict(kieu='can', nv=Y, doi=X, goc=R.choice([-70, 70]), ong=70, tay=0.8), dict(kieu='trung', nv=X, doi=Y, goc=R.choice([-75, 75]), tay=0.7)]
            for i in range(n):
                diem = tr.diem(Y, 1.15 + 0.2 * (R.random() - 0.5), 0.9 if dap == 'hut' else 0.1)
                if not nb.get('khong_kiem_khi'): p.hieu(dict(loai='kiem-khi', a=tr.diem(X, 1.35, 0.5), b=diem, mau=mau, rong=0.3, cong=[0, 0.25 * (1 if i % 2 else -1), 0]), tu=ti - 0.18, den=ti)
                p.hieu(dict(loai='tia-lua', vi=diem, mau=mau, n=40, co=0.5), tu=ti); p.va_cham(ti, 0.55, 2, 'kiem' if dap != 'trung' else 'nang'); p.tieng('whoosh', max(0, ti - 0.22), 0.45, 0.25)
                if dap == 'trung': tr.bieu(p, Y, ti, dict(surprised=0.6, angry=0.3)); tr.gio(p, Y, ti, 1.6, X)
                if i % 2 == 0 and ti < dai - 0.5: tr.dat(p, ti, tr.chon(POOL), True)
                p.toc += [[round(ti - 0.02, 3), 1.0], [round(ti + 0.02, 3), 0.6], [round(ti + 0.14, 3), 1.05]]
                ti += ke[i]
        elif lo == 'phong':
            tr.an(p, X, 0.1, nb.get('quyet', 'ket-an'), mau=mau)
            if nb.get('lui'): tr.truot(p, X, 0.3, nb['lui'], 0.5)
            c = _chia(R, dai, 3, 0.8, 1.8)
            tr.dat(p, 0, dict(kieu='can', nv=X, doi=Y, goc=R.choice([-40, 40]), ong=80, tay=0.2)); tr.dat(p, c[0], dict(kieu='toan-than', nv=X, goc=R.choice([-70, 70]), ong=30, tay=0.3)); tr.dat(p, c[0] + c[1], dict(kieu='goc-thap', nv=X, ong=26, tay=0.3))
        elif lo == 'khung':
            ti = round(min(0.8, dai * 0.25), 2); p.lang.append([0.0, ti]); p.tieng('hut', max(0, ti - 0.5), 0.7, 0.5)
            tr.dat(p, 0, dict(kieu='dac-ta', nv=Y, doi=X, goc=R.choice([-60, 60]), tay=0.1))  # người sắp trúng nhận ra — lặng
            diem = tr.diem(Y, 1.2); p.hieu(dict(loai='va-cham', vi=diem, mau=mau, co=1.4, n_da=12, dat=0), tu=ti); p.hieu(dict(loai='tia-lua', vi=diem, mau=mau, n=80, co=0.8), tu=ti)
            p.va_cham(ti, 1.2, 8, 'nang'); p.hk['rung'].append([round(ti + 8 / 24, 3), 0.5]); p.hk['loe'].append([round(ti, 3), 0.45]); p.hk['song'].append([round(ti, 3), diem, 0.9])
            tr.bieu(p, Y, ti, dict(sad=0.6, surprised=0.7, angry=0.2)); tr.gio(p, Y, ti, 3.0, X); tr.bay(p, Y, ti, 2.5, X, den=nb.get('den'), san=nb.get('san'))
            p.toc += [[ti - 0.01, 1.0], [ti + 0.02, 0.15], [ti + 1.2, 0.17], [ti + 1.5, 1.0]]
            g = R.choice([-88, 88]); tr.dat(p, ti, dict(kieu='toan-than', nv=Y, goc=g, ong=32, tay=0.3), True); tr.dat(p, ti + 0.46, dict(kieu='can', nv=Y, goc=g, ong=62, tay=0.6), True)
            if ti + 1.05 < dai - 0.6: tr.dat(p, ti + 1.05, dict(kieu='toan-canh', nv=Y, tam=tr.giua(0.7), goc=tr.goc_truc() + (90 if g > 0 else -90), xa=9, cao=1.8, ong=28, tay=0.5), True)
        elif lo == 'du-am':
            if Y in tr.san_nv: p.hd[Y] = [dict(hd='nam', vi=list(tr.nv[Y]['pos']), huong=90, cao=tr.san_nv[Y], _tt=0)]; tr.bieu(p, Y, 0, dict(sad=0.7, blink=0.6))  # người bị hất nằm trên sàn đáp
            c = _chia(R, dai, 2, 1.0, 2.6); tr.dat(p, 0, dict(kieu='toan-canh', nv=Y, tam=tr.giua(0.6), goc=tr.goc_truc() + 130, xa=10, cao=2.0, den=dict(xa=9), em='mem'), True)
            tr.dat(p, c[0], dict(kieu='can', nv=X, doi=Y, ong=85, tay=0.15), True); p.tieng('tho-doc', c[0], 0.4, c[1]); tr.an(p, X, c[0], 'thu-cong', mau=mau, chuyen=0.5)
        for h in nb.get('hu', []):  # hiệu ứng riêng của truyện
            h = dict(h); ks = {k2: h.pop(k2) for k2 in ('tu', 'den', 'ban', 'phan', 'hut') if k2 in h}; p.hieu(h, **ks)
        t = 0.4; p.thoai = []
        for l in L:  # thoại đè lên hình đánh + một cú phản ứng người nói
            dd = len(l['text']) * DOC; x = dict(vai=l['vai'], at=round(t, 2), text=l['text']); x.update({k2: l[k2] for k2 in ('nv', 'to', 'nghi') if k2 in l}); p.thoai.append(x)
            nv = l.get('nv')
            if nv and (nv in tr.xem or nv in tr.nv) and not nb.get('khong_cat_noi'):
                tc = max(t - 0.05, 1.2); ve = _cu_danh(p, tc); p.may(tc, True, _noi=True, kieu='can', nv=nv, ong=80, goc=R.choice([-30, 30]), tay=0.15, ben=ben); p.may(tc + min(2.0, max(1.0, dd * 0.5)), True, **ve)
            t += dd + 0.55
        _lap_cu_dai(p, tr, X, Y, R, nb)
        phas.append(p)
    for _ in range(12): _sua_nhip(phas, R)
    return [x.xuat() for x in phas]


def _lap_cu_dai(p, tr, X, Y, R, nb, gh=3.2):
    """Cú > gh giây (thường do thoại bình luận dài) → chèn cú hình đánh/ phản ứng mỗi ~2,2–3 s; cú đặc tả/ cận không giữ quá 2,2 s."""
    nguoi_xem = [k for k in tr.xem if k not in [l.get('nv') for l in nb.get('thoai') or []]]
    vl = 'vl' if 'vl' in tr.xem else (nguoi_xem[0] if nguoi_xem else None)
    POOL = [dict(kieu='toan-than', nv=X, goc=R.choice([-60, 60]), ong=30, tay=0.3), dict(kieu='goc-thap', nv=X, ong=26, tay=0.3), dict(kieu='can', nv=Y, doi=X, goc=R.choice([-50, 50]), ong=80, tay=0.2),
            dict(kieu='toan-canh', nv=X, tam=tr.giua(0.8), goc=tr.goc_truc() + R.choice([100, 130, 60]), xa=9, cao=2.4, tay=0.2), dict(kieu='theo-lung', nv=Y, xa=3.4, tay=0.3)]
    if vl: POOL.append(dict(kieu='trung', nv=vl, goc=R.choice([-35, 35]), ong=55, tay=0.15))  # nhân vật chính đứng xem
    for _ in range(12):
        p.cat.sort(key=lambda m: m['_tt']); them = None
        for i, m in enumerate(p.cat):
            t1 = p.cat[i + 1]['_tt'] if i + 1 < len(p.cat) else p.dai; d = t1 - m['_tt']; han = 2.2 if m.get('kieu') in ('dac-ta', 'can') else gh
            if d > han + 0.3 and t1 - m['_tt'] > 1.4:
                them = (m['_tt'] + min(han, max(1.4, d * R.uniform(0.42, 0.58))), m.get('kieu')); break
        if not them: return
        c = [x for x in POOL if x['kieu'] != them[1] and CO.get(x['kieu']) != CO.get(them[1])] or POOL
        m2 = dict(R.choice(c)); m2.setdefault('ben', tr.ben); p.may(round(them[0], 3), False, **m2)

# ---------- KIỂM NHỊP: dùng cho cả shot viết tay của mọi tập (review mặt 11) ----------
def _cat(S):
    dai = S.get('dai', 4); T = bang_tg(S, dai); m = S.get('may')
    if isinstance(m, dict): return [[0.0, 'tu_dong:' + m.get('tu_dong', '?')]], dai
    if S.get('_cat_that'): return S['_cat_that'], dai
    return [[round(that(T, x.get('t', 0)), 3), x.get('kieu') or 'tay'] for x in (m or [{'t': 0}])], dai


def kiem_nhip(shots, giong=None):
    """Trả (danh sách lỗi, số đo). shots: các shot của một khối đánh (liền nhau)."""
    seg = []
    for S in shots:
        cs, dai = _cat(S); dai = (giong or {}).get(S['ma'], {}).get('dai', dai)
        for i, (t0, k) in enumerate(cs):
            t1 = cs[i + 1][0] if i + 1 < len(cs) else dai
            if t1 - t0 > 0.05: seg.append(dict(ma=S['ma'], t=t0, dai=round(t1 - t0, 2), kieu=k))
    loi = []
    for x, y in zip(seg, seg[1:]):
        if abs(x['dai'] - y['dai']) < 0.1: loi.append(f"{y['ma']}@{y['t']}: 2 cú liền cùng độ dài ({x['dai']}/{y['dai']} s)")
        if x['kieu'] == y['kieu'] and x['kieu'] != 'tay': loi.append(f"{y['ma']}@{y['t']}: 2 cú liền cùng kiểu máy {x['kieu']}")
        elif CO.get(x['kieu']) and CO.get(x['kieu']) == CO.get(y['kieu']): loi.append(f"{y['ma']}@{y['t']}: 2 cú liền cùng cỡ cảnh ({x['kieu']}/{y['kieu']})")
    ds = [s['dai'] for s in seg]; tong = sum(ds) or 1
    if ds and min(ds) > 0.9: loi.append('không có cú nào < 0.9 s — thiếu dồn dập')
    if ds and max(ds) < 2.0: loi.append('không có cú nào ≥ 2 s — thiếu nghỉ/ dạo đầu/ dư âm')
    if any(d > 5.0 for d in ds): loi.append('có cú > 5 s trong khối đánh — lê thê')
    if len(ds) >= 6 and tong / len(ds) < 1.0: loi.append(f'cắt quá nhanh: TB {tong / len(ds):.2f} s/cú (< 1,0 — mắt không kịp đọc ai đánh ai; review v14 muốn ≈ 1,2)')
    if ds and min(ds) < 0.4: loi.append(f'có cú {min(ds):.2f} s < 0,4 s')
    cham = sum(sum(min(b, S.get('dai', 4)) - a for a, b, r in S.get('cham') or [] if r < 0.9) for S in shots)
    if cham / tong > 0.2: loi.append(f'quay chậm chiếm {cham / tong:.0%} (> 20%) — chậm mất tác dụng khựng')
    va = [v for S in shots for v in (S.get('hk') or {}).get('va', [])]
    if va and not any(len(v) > 2 and v[2] for v in va): loi.append('va chạm không có khựng (hit-stop) — thêm khung_khựng 2–4')
    if len(va) >= 3 and len({(v[3] if len(v) > 3 else 'mac-dinh') for v in va}) < 2: loi.append('mọi va chạm cùng một loại tiếng — phân nhẹ/ nặng/ kiếm/ nổ')
    so = dict(so_cu=len(seg), tb=round(tong / max(1, len(seg)), 2), ngan_nhat=min(ds) if ds else 0, dai_nhat=max(ds) if ds else 0, cu_duoi_1s=sum(1 for d in ds if d < 1.0))
    return loi, so


FX_DANH = {'kiem-khi', 'va-cham', 'vong-chem', 'song-khi', 'sen-kiem', 'cu-kiem', 'phi-kiem-la', 'tan-cong', 'vet-chem'}


def soat(tap, goc=None):
    """Soát nhịp mọi khối đánh của một tập (review mặt 11): python shot/tran_dau.py soat tap-24"""
    import json, os
    d = os.path.join(goc or os.path.dirname(os.path.abspath(__file__)), tap); T = json.load(open(os.path.join(d, 'tap.json'), encoding='utf8'))
    G = json.load(open(os.path.join(d, 'giong.json'), encoding='utf8')) if os.path.exists(os.path.join(d, 'giong.json')) else {}
    khoi, cur = [], []
    for ma in T['shots']:
        S = json.load(open(os.path.join(d, ma + '.json'), encoding='utf8')); S['dai'] = G.get(ma, {}).get('dai', S.get('dai', 4))
        danh = bool((S.get('hk') or {}).get('va')) or bool(S.get('dau')) or bool({h.get('loai') for h in S.get('hu', [])} & FX_DANH)
        if danh: cur.append(S)
        elif cur: khoi.append(cur); cur = []
    if cur: khoi.append(cur)
    for k in khoi:
        loi, so = kiem_nhip(k, G); tc = any(s.get('_cat_that') for s in k)
        print(f"{tap} {k[0]['ma']}–{k[-1]['ma']} ({len(k)} shot{', tran_dau' if tc else ''}): {so}")
        for l in loi[:8]: print('   -', l)
    return khoi


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'soat':
    for t in sys.argv[2:]: soat(t)
    sys.exit()
if __name__ == '__main__':  # thử nhanh: python shot/tran_dau.py
    S = tran_dau('t', dict(id='a', ma='x', vi=[-1.6, 0], mau='luc'), dict(id='b', ma='y', vi=[1.6, 0], mau='lam'), thoi_luong=25)
    for s in S: print(s['ma'], s['dai'], len(s['may']), [m.get('kieu') for m in s['may']])
    print(kiem_nhip(S))
