# Cảm xúc câu thoại: đọc trường `cam` của câu (shot.thoai[i].cam) hoặc tự đoán từ chữ.
# Dùng chung cho giong.py (tốc độ/ cao độ/ âm lượng edge-tts + ngắt nghỉ) và am_tap2.py (hậu kỳ: thì thầm, hét, thở).
import re

# cam → (Δ tốc độ %, Δ cao độ Hz, Δ âm lượng %, nghỉ sau dấu phẩy s, nghỉ sau dấu câu s)
CAM = {
    'thuong': (0, 0, 0, 0.0, 0.0),
    'gian': (+8, +6, +15, 0.0, 0.05),        # giận: nhanh, gắt, to
    'het': (+4, +14, +30, 0.0, 0.05),        # hét/ quát
    'buon': (-12, -6, -10, 0.18, 0.35),      # buồn: chậm, nhỏ, ngắt dài
    'nghen': (-16, -4, -15, 0.25, 0.45),     # nghẹn ngào
    'thi-tham': (-6, -2, -25, 0.08, 0.2),    # thì thầm (hậu kỳ đổi sang tiếng hơi)
    'so': (+6, +8, -5, 0.05, 0.12),          # sợ, run
    'tho-doc': (-4, +2, 0, 0.22, 0.3),       # thở dốc (hậu kỳ chèn hơi thở)
    'lanh': (-6, -6, -5, 0.05, 0.15),        # lạnh lùng, chậm, đều
    'kieu': (-2, +4, +5, 0.05, 0.15),        # kiêu ngạo
    'vui': (+6, +8, +5, 0.0, 0.08),
    'ngac': (+4, +12, +10, 0.0, 0.1),        # ngạc nhiên
    'tram-tu': (-10, -4, -8, 0.15, 0.3),     # trầm tư, độc thoại
    'uy': (-8, -8, +10, 0.1, 0.25),          # uy nghiêm (trưởng lão)
}

_GIAN = r'\b(cút|câm|dám|láo|hỗn|giết|đồ khốn|súc sinh|to gan|muốn chết|hừ|ngươi dám|quỳ xuống|đáng chết)\b'
_BUON = r'\b(chết rồi|khóc|thương|nhớ|xin lỗi|con bất hiếu|cha ơi|mẹ ơi|vĩnh biệt|đừng đi|tội nghiệp|hu hu)\b'
_SO = r'\b(cứu|tha cho|đừng giết|xin tha|ma|quỷ|chạy mau|chạy đi)\b'
_HOANG = r'\b(xong rồi|chết cả rồi|nguy rồi|hết rồi|toi rồi)\b'
_NGAC = r'^(cái gì|sao|hả|gì|thật ư|không thể nào|lẽ nào)\b'


def doan(l):
    """trả về tên cảm xúc cho một câu thoại (dict shot.thoai)."""
    if l.get('cam'): return l['cam']
    s = (l.get('doc') or l.get('text') or '').strip().lower()
    if not s: return 'thuong'
    if l.get('thi_tham'): return 'thi-tham'
    if re.search(_HOANG, s) or (re.search(_SO, s) and '!' in s): return 'so'
    if re.search(_GIAN, s): return 'het' if s.count('!') >= 2 else 'gian'
    if re.search(_BUON, s): return 'nghen' if '...' in s or '…' in s else 'buon'
    if re.search(_NGAC, s) and ('?' in s or '!' in s): return 'ngac'
    if s.count('!') >= 2: return 'het'
    if l.get('nghi'): return 'tram-tu'
    if s.endswith('!'): return 'gian' if len(s) < 40 else 'thuong'
    if '...' in s or '…' in s: return 'tram-tu'
    return 'thuong'


def tham_so(cam):
    return CAM.get(cam, CAM['thuong'])


def chia_menh(text, cam):
    """chia câu thành các mệnh (kèm thời gian nghỉ sau) khi cảm xúc cần ngắt nghỉ rõ; câu thường giữ nguyên."""
    _, _, _, nghi_phay, nghi_cau = tham_so(cam)
    if nghi_phay <= 0 and nghi_cau <= 0.06: return [(text, 0.0)]
    parts = re.split(r'(?<=[,;:])\s+|(?<=[.!?…])\s+', text.strip())
    ra = []
    for p in parts:
        if not p: continue
        ra.append((p, nghi_cau if re.search(r'[.!?…]$', p) else nghi_phay))
    if ra: ra[-1] = (ra[-1][0], 0.0)
    return ra or [(text, 0.0)]
