# BẢNG VAI → GIỌNG (v2) — nguồn duy nhất; tài liệu đọc-cho-người: kich-ban/GIONG-VAI.md (giữ khớp bảng này).
# Mỗi vai: giọng gốc edge-tts, tốc độ, cao độ, âm lượng, FORMANT (âm sắc: <1 dày/ già/ to con, >1 mỏng/ trẻ), MAU (màu EQ ở hậu kỳ).
# Chỉ có 2 giọng Việt gốc (NamMinh, HoaiMy) → phân vai bằng formant + cao độ + nhịp + màu EQ; khi Mac có TTS mới (VieNeu-TTS v3,
# xem VIEC-MAC.md "Giọng mới") thì cột `vieneu` là giọng có sẵn/ mẫu nhân bản tương ứng.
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


def lay(vai, VAI_CU=None):
    """trả về (giọng, tốc độ str, cao độ str, âm lượng str, formant, màu). Vai không có trong GV: suy từ bảng cũ."""
    if vai in GV:
        g, r, p, v, k, m, _ = GV[vai]
    elif VAI_CU and vai in VAI_CU:
        g, rs, ps, vs = VAI_CU[vai]; r = int(rs.rstrip('%')) - 6; p = int(ps.rstrip('Hz')); v = int(vs.rstrip('%'))
        k = 1.0 if g == HM else round(min(1.1, max(0.86, 1 + p / 300)), 3); m = 'khan' if p < -25 else 'trong' if p > 8 else 'am'
    else:
        g, r, p, v, k, m = NM, 0, 0, 0, 1.0, 'am'
    return g, r, p, v, k, m


def fmt(r, p, v): return f'{r:+d}%', f'{p:+d}Hz', f'{v:+d}%'
