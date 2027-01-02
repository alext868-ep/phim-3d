# BẢNG VAI → GIỌNG (v2) — nguồn duy nhất; tài liệu đọc-cho-người: kich-ban/GIONG-VAI.md (giữ khớp bảng này).
# Mỗi vai: giọng gốc edge-tts, tốc độ, cao độ, âm lượng, FORMANT (âm sắc: <1 dày/ già/ to con, >1 mỏng/ trẻ), MAU (màu EQ ở hậu kỳ).
# Chỉ có 2 giọng Việt gốc (NamMinh, HoaiMy) → phân vai bằng formant + cao độ + nhịp + màu EQ; khi Mac có TTS mới (VieNeu-TTS v3,
# xem VIEC-MAC.md "Giọng mới") thì cột `vieneu` là giọng có sẵn/ mẫu nhân bản tương ứng.
import os as _os
NM, HM = 'vi-VN-NamMinhNeural', 'vi-VN-HoaiMyNeural'

# vai: (giọng, tốc độ %, cao độ Hz, âm lượng %, formant, màu, mô tả)
GV = {
    'dan': (NM, +2, -10, 0, 0.93, 'am', 'Dẫn truyện: trầm ấm, chậm, kể chuyện cổ — đứng ngoài, không cảm xúc gắt'),
    'vl': (NM, +14, +16, 0, 1.08, 'trong', 'Vương Lâm 15 tuổi: thiếu niên, trong, nói ít, nội tâm; giận thì nén'),
    'vl4': (NM, +2, +2, 0, 1.02, 'lanh', 'Vương Lâm trưởng thành: trầm lạnh, chậm, dứt khoát'),
    'cha': (NM, +6, -16, 0, 0.90, 'day', 'Cha (Vương Thiên Thuỷ): nông dân, dày, thật, hơi khàn'),
    'me': (HM, +4, -6, 0, 0.97, 'am', 'Mẹ: hiền, ấm, hơi run khi lo'),
    'ct': (NM, +18, -2, +10, 0.96, 'sang', 'Chú Tư: sang sảng, nhanh, cởi mở'),
    'bc': (NM, +2, -12, 0, 0.92, 'mui', 'Bác Cả: kẻ cả, chậm, giọng mũi'),
    'vt': (NM, +12, +8, 0, 1.05, 'mong', 'Vương Trác: thiếu niên kiêu, mỏng, hơi mũi'),
    'vh': (NM, +22, +22, 0, 1.12, 'mong', 'Vương Hạo: trẻ, nhanh, lanh lảnh'),
    'tsh': (NM, +10, -4, 0, 0.98, 'lanh', 'Trương sư huynh: lạnh, ngắn'),
    'tam': (NM, +0, -10, 0, 0.95, 'lanh', 'Tam sư huynh áo đen: vô cảm, đều'),
    'nu': (HM, +8, +2, 0, 1.02, 'lanh', 'Nữ đệ tử: lạnh'),
    'gia': (NM, -4, -20, 0, 0.88, 'khan', 'Trưởng lão già: khàn, chậm'),
    'ton': (NM, +0, -18, +5, 0.89, 'khan', 'Tôn trưởng lão: già, gắt'),
    'tdn': (NM, -6, -28, +5, 0.86, 'day', 'Trưởng lão/ nhân vật uy: trầm, uy'),
    'th': (NM, +16, +10, 0, 1.06, 'trong', 'Trương Hổ: thật thà, nhanh'),
    'tgh': (NM, +4, +12, 0, 1.07, 'mui', 'Tống Hành: the thé, khinh người (tập 34 đang ghi nhầm vai "th" — đổi sang "tgh")'),
    'th28': (NM, +0, -16, 0, 0.94, 'am', 'Trương Hổ 28 tuổi: trầm hơn, từng trải'),
    'luu': (NM, +8, +6, 0, 1.03, 'mui', 'Lưu sư huynh "Hoàng Thử Lang": âm dương quái khí'),
    'by': (NM, +6, +0, -5, 1.0, 'mui', 'Đệ tử áo trắng: lười, kiêu'),
    'tl': (NM, +14, +10, 0, 1.06, 'sang', 'Tiểu Lục: trai làng vui vẻ'),
    'tp': (HM, +4, +6, 0, 1.0, 'trong', 'Từ Phi'),
    'tsd': (HM, +10, +28, 0, 1.12, 'trong', 'Tiểu sư đệ: trẻ con'),
    'lpn': (HM, -6, -20, +5, 0.92, 'lanh', 'Nữ uy nghiêm'),
    'nkd': (HM, +2, +12, 0, 1.04, 'trong', 'Nữ (kẻ địch)'),
    'dl1': (HM, +18, +6, 0, 1.0, 'am', 'Dân làng nữ'),
    'tm': (NM, -25, -44, 0, 0.82, 'ma', 'Thi mị: mờ đục'),
    'qn': (NM, -28, -28, 0, 0.88, 'ma', 'Quái nhân da lam: tiếng lạ, ngập ngừng'),
    'alg': (NM, -14, -34, +5, 0.86, 'huyen', 'Ảo ảnh lão giả: trầm, uy, vang'),
    'qt': (NM, -22, -56, 0, 0.80, 'ma', 'Giọng trong quan tài: khàn đục, lạnh'),
    'bd': (NM, -6, -36, 0, 0.84, 'khan', 'Giọng khàn méo sau hoá hình'),
}

# màu EQ hậu kỳ (dùng trong am_tap2): danh sách điểm cho xu_ly.eq
MAU = {
    'trong': [('hp', 110), (3200, 2.5, 1.0), (300, -2, 1.2)],
    'am': [('hp', 80), (180, 2, 1.0), (3000, 1.5, 1.0), ('hs', 8000, -2)],
    'day': [('hp', 70), (140, 3.5, 1.0), (2200, 1.5, 1.2)],
    'lanh': [('hp', 100), (250, -2, 1.0), (4500, 2.5, 1.0)],
    'sang': [('hp', 90), (1800, 3, 1.2), (3500, 2, 1.0)],
    'mong': [('hp', 140), (200, -3, 1.0), (2500, 3, 1.3)],
    'mui': [('hp', 110), (1000, 4, 2.5), (250, -2, 1.0)],
    'khan': [('hp', 90), (2800, 3, 1.5), ('hs', 7000, -4), (160, 2, 1.0)],
    'ma': [('hp', 90), ('lp', 5000), (400, 3, 1.0), (2000, -3, 1.0)],
    'huyen': [('hp', 80), (150, 2.5, 1.0), (3000, 1.5, 1.0)],
}


# GIỌNG MỚI (02/01/2027, chủ dự án cho dùng mọi bộ đọc miễn phí có giấy phép thương mại): vai → (bộ đọc:giọng, Δcao độ Hz, formant)
# VieNeu-TTS v3 Turbo (Apache-2.0, SDK vieneu 3.9.2: 25 giọng có sẵn — `Vieneu().list_preset_voices()`, thẻ mô hình cho phép nội dung kiếm tiền) · Piper vi_VN-vais1000-medium (dữ liệu CC BY 4.0)
# Máy không có bộ đọc (venv chưa cài) thì tự lùi về edge-tts ở bảng GV. Giữ nguyên tốc độ/ màu EQ/ cảm xúc của GV.
NGOAI = {
    'dan': ('vieneu:Thiện Minh', 0, 1.0),      # dẫn truyện: giọng kể chuyện Bắc
    'vl': ('vieneu:Xuân Vĩnh', +6, 1.04),     # Vương Lâm thiếu niên
    'vl4': ('vieneu:Hải Đăng', 0, 1.0),       # Vương Lâm trưởng thành
    'cha': ('vieneu:Quốc Tuấn', -6, 0.95),
    'me': ('vieneu:Ngọc Huyền', 0, 1.0),
    'ct': ('vieneu:Quang Sơn', 0, 1.0),        # chú Tư: giọng Trung sang sảng
    'bc': ('vieneu:Thanh Bình', -4, 0.95),
    'vt': ('vieneu:Adam', +4, 1.02),
    'vh': ('vieneu:Minh Triết', +10, 1.06),
    'tsh': ('vieneu:Minh Đức', -2, 0.98),      # lạnh, giọng đọc tin
    'tam': ('vieneu:Minh Đức', -10, 0.94),
    'gia': ('vieneu:Thiền Tâm Đức', -8, 0.92),  # trưởng lão Hằng Nhạc (giọng kể chuyện, trầm)
    'ton': ('vieneu:Thái Sơn', -10, 0.9),      # Tôn trưởng lão
    'tc': ('vieneu:Đức Trí', -6, 0.94),        # trưởng lão Huyền Đạo Tông
    'tdn': ('vieneu:Phạm Tuyên', -12, 0.9),     # Tư Đồ Nam
    'th': ('vieneu:Adam', +2, 1.0), 'th28': ('vieneu:Thái Sơn', 0, 0.97), 'tgh': ('vieneu:Minh Triết', +6, 1.04),
    'luu': ('vieneu:Quang Sơn', +6, 1.02), 'tl': ('vieneu:Xuân Vĩnh', +10, 1.06),
    'nu': ('piper:vi_VN-vais1000-medium', 0, 1.0), 'tp': ('vieneu:Đoan Trang', 0, 1.0), 'lpn': ('vieneu:Mai Anh', -10, 0.95),
    'nkd': ('vieneu:Quỳnh Anh', 0, 1.0), 'dl1': ('vieneu:Thùy Dung', 0, 1.0), 'tsd': ('vieneu:Ngọc Linh', +30, 1.1),
    'alg': ('vieneu:Phạm Tuyên', -20, 0.86),
    # tập 52–55 (03/01/2027): vai cùng cảnh luôn khác người đọc
    'vt24': ('vieneu:Thanh Bình', -4, 0.97), 'dhn': ('vieneu:Thiền Tâm Đức', -14, 0.9), 'na': ('vieneu:Thiền Tâm Đức', +10, 1.05),
    'km': ('vieneu:Phạm Tuyên', -4, 0.96), 'vd': ('vieneu:Minh Triết', +6, 1.03), 'evd': ('vieneu:Kim Thanh', +4, 1.02),
    'vhtt': ('vieneu:Quang Sơn', -6, 0.96), 'ttu': ('vieneu:Thái Sơn', -4, 0.95), 'cvt': ('vieneu:Đức Trí', -4, 0.95),
    'tdtk': ('vieneu:Đức Trí', -8, 0.94), 'tdna': ('vieneu:Adam', 0, 1.0), 'tdnu': ('vieneu:Mai Anh', 0, 1.0), 'tnk': ('vieneu:Minh Triết', +4, 1.02),
    'cq': ('vieneu:Quang Sơn', 0, 1.0), 'dtmt': ('vieneu:Xuân Vĩnh', +4, 1.03),
    'tnvp': ('vieneu:Thanh Bình', -8, 0.95), 'tvp': ('vieneu:Minh Đức', 0, 1.0), 'ngu': ('vieneu:Quang Sơn', +4, 1.0), 'lson': ('vieneu:Minh Triết', +4, 1.02), 'tat': ('vieneu:Đức Trí', 0, 1.0),
    'lgd': ('vieneu:Thiền Tâm Đức', -10, 0.92), 'hh': ('vieneu:Thục Đoan', 0, 1.0), 'lp': ('vieneu:Thanh Bình', 0, 1.0), 'msh': ('vieneu:Thái Sơn', -8, 0.94),
}


def lay(vai, VAI_CU=None):
    """trả về (giọng, tốc độ, cao độ Hz, âm lượng, formant, màu). Vai không có trong GV: suy từ bảng cũ.
    Vai có trong NGOAI và máy có bộ đọc đó → giọng = 'vieneu:...'/'piper:...' (cao độ/ formant theo NGOAI)."""
    g, r, p, v, k, m = _lay_edge(vai, VAI_CU)
    if vai in NGOAI and not _os.environ.get('CHI_EDGE'):
        from . import tts_ngoai as TN
        gn, pn, kn = NGOAI[vai]
        if TN.co_san(TN.tach(gn)[0]): return gn, r, pn, v, kn, m
    return g, r, p, v, k, m


def _lay_edge(vai, VAI_CU=None):
    if vai in GV:
        g, r, p, v, k, m, _ = GV[vai]
    elif VAI_CU and vai in VAI_CU:
        g, rs, ps, vs = VAI_CU[vai]; r = int(rs.rstrip('%')) - 6; p = int(ps.rstrip('Hz')); v = int(vs.rstrip('%'))
        k = 1.0 if g == HM else round(min(1.1, max(0.86, 1 + p / 300)), 3); m = 'khan' if p < -25 else 'trong' if p > 8 else 'am'
    else:
        g, r, p, v, k, m = NM, 0, 0, 0, 1.0, 'am'
    return g, r, p, v, k, m


def fmt(r, p, v): return f'{r:+d}%', f'{p:+d}Hz', f'{v:+d}%'
