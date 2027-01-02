# Đoạn mẫu DIỄN XUẤT (phim-dien-xuat 02/01/2027): Tập 8 — Vương Lâm về nhà mừng thọ (truyện ch.~17, thoại đã duyệt của tap-08 s29–s35).
# Cảm xúc đổi chiều: họ hàng nịnh (vui) → VL "Hừ" lạnh → Cha ngạc nhiên lo → VL trấn an → Cha mừng gọi Mẹ → Mẹ xót con → VL nghẹn, ấm lòng.
# KHÔNG ghi nhin/ bieucam/ cử chỉ tay: toàn bộ diễn xuất do engine/dienxuat.js tự sinh theo thoại + cảm xúc + hồ sơ nhân vật (để so với bản cũ tap-08 s29–s35).
# Giọng dùng lại giong/tap-08 (cùng chữ, cùng vai) → không cần chạy giong.py. Chạy: python shot/mau-dien-xuat/_viet.py
import json, os
H = os.path.dirname(os.path.abspath(__file__)); G8 = json.load(open(os.path.join(H, '..', 'tap-08', 'giong.json'), encoding='utf8'))
def cau(s, i, at, cam, nghi=None):
    l = dict(G8[s]['thoai'][i]); l['at'] = at; l['cam'] = cam
    if nghi is not None: l['nghi'] = nghi
    return l
VL = 'vuong-lam-15t-ao-xam'
CHUNG = {'boicanh': 'nha-vuong', 'gio': 'trua', 'bc': {'tho': True}}
def nv(ma, hd, **k): return {'ma': ma, 'hd': hd, **k}
def dung(vi, huong, **k): return {'hd': 'dung', 'vi': vi, 'huong': huong, **k}
HO = lambda xa=0: {  # xa: lùi họ hàng ra sau (cảnh Cha–VL, Mẹ–VL) để không che trục máy
  # họ hàng đứng chéo nhau theo chiều sâu (không dàn hàng ngang)
    'c6': nv('chu-sau', [dung([10.5 + xa, 0.8 - xa], 'nv:vl')], cam=[['chen', 'rightHand']]),
    'nt': nv('ngu-thuc', [dung([11.0 + xa, 1.95 + 0.6 * xa], 'nv:vl', tay='chap')]),
    'tt': nv('tam-to', [dung([10.6 + xa, 2.85 + xa], 'nv:vl', tay='cam', lech_huong=15)], cam=[['gay', 'rightHand']]),
}
S = {}
# 1) họ hàng nịnh — VL lạnh nhạt; Cha từ cổng bước vào (tiếng bước chân: mọi người quay về phía ông)
S['d1'] = {**CHUNG, 'dai': 6.2, 'nv': {'vl': nv(VL, [dung([9.6, 1.5], 'nv:c6', lech_huong=-10)]), **HO(),
    'cha': nv('cha', [{'hd': 'di', 'tu': [6.4, 1.0], 'den': [8.9, 1.45], 't0': 3.4, 't1': 5.3}, dung([8.9, 1.45], 'nv:vl', t0=5.3)])},
  'tieng': [[3.6, 'nv:cha']],
  'may': [{'t': 0, 'kieu': 'hai-nguoi', 'nv': 'vl', 'doi': 'c6'}, {'t': 2.5, 'kieu': 'can', 'nv': 'vl', 'doi': 'c6'}, {'t': 4.0, 'kieu': 'ots', 'nv': 'cha', 'doi': 'vl'}],
  'thoai': [cau('s29', 1, 0.5, 'vui'), cau('s30', 0, 2.9, 'lanh')]}
# 2) Cha ngạc nhiên, lo con bỏ phái — VL bình thản trấn an; họ hàng nghe phía sau
S['d2'] = {**CHUNG, 'dai': 13.6, 'nv': {'vl': nv(VL, [dung([9.6, 1.5], 'nv:cha')]), 'cha': nv('cha', [dung([8.9, 1.45], 'nv:vl')]), **HO(1.1)},
  'may': [{'t': 0, 'kieu': 'hai-nguoi', 'nv': 'vl', 'doi': 'cha'}, {'t': 2.4, 'kieu': 'can', 'nv': 'cha', 'doi': 'vl'}, {'t': 4.6, 'kieu': 'can', 'nv': 'vl', 'doi': 'cha'},
          {'t': 6.8, 'kieu': 'trung', 'nv': 'vl', 'doi': 'cha'}, {'t': 10.2, 'kieu': 'can', 'nv': 'cha', 'doi': 'vl'}, {'t': 12.2, 'kieu': 'hai-nguoi', 'nv': 'cha', 'doi': 'vl'}],  # máy tay: không cú qua vai nào để lưng người che nửa khung (Mac soát nháp 1)
  'thoai': [cau('s31', 0, 0.3, 'ngac'), cau('s32', 0, 6.9, 'thuong')]}
# 3) Cha mừng rỡ quay vào nhà gọi — Mẹ chạy ra (chạy 2 m/s: thử bước không trượt)
S['d3'] = {**CHUNG, 'dai': 5.4, 'nv': {
    'cha': nv('cha', [dung([8.9, 1.45], [0.5, 1.4], tu_huong='nv:vl', xoay=0.6), {'hd': 'di', 'tu': [8.9, 1.45], 'den': [7.3, 0.65], 't0': 2.4, 't1': 4.2}, dung([7.3, 0.65], 'nv:me', t0=4.2)]),
    'vl': nv(VL, [dung([9.6, 1.5], 'nv:cha'), {'hd': 'di', 'tu': [9.6, 1.5], 'den': [6.95, 1.5], 't0': 2.6, 't1': 4.8}, dung([6.95, 1.5], 'nv:me', t0=4.8)]),
    'me': nv('me', [{'hd': 'di', 'tu': [0.6, 1.35], 'den': [6.38, 1.29], 't0': 1.5, 't1': 4.6}, dung([6.38, 1.29], 'nv:vl', t0=4.6)]), **HO()},
  'may': [{'t': 0, 'kieu': 'trung', 'nv': 'cha'}, {'t': 2.0, 'vi': [3.6, 1.6, 5.2], 'nhin': [4.8, 1.1, 1.2], 'fov': 50}, {'t': 4.4, 'kieu': 'hai-nguoi', 'nv': 'vl', 'doi': 'me'}],
  'thoai': [cau('s33', 0, 0.4, 'vui')]}
# 4) Mẹ đặt tay lên vai con, xót xa — VL nghẹn lòng (độc thoại), Cha đứng cạnh mỉm cười
S['d4'] = {**CHUNG, 'dai': 10.2, 'nv': {'me': nv('me', [{'hd': 'om', 'vi': [6.38, 1.29], 'nv': 'vl', 'huong': 'nv:vl'}]), 'vl': nv(VL, [dung([6.95, 1.5], 'nv:me')]),
    'cha': nv('cha', [dung([7.3, 0.65], 'nv:vl', lech_huong=20)]), **HO(1.1)},
  'may': [{'t': 0, 'kieu': 'hai-nguoi', 'nv': 'vl', 'doi': 'me'}, {'t': 2.6, 'kieu': 'ots', 'nv': 'me', 'doi': 'vl'}, {'t': 4.4, 'kieu': 'can', 'nv': 'me', 'doi': 'vl'}, {'t': 6.1, 'kieu': 'trung', 'nv': 'vl', 'doi': 'me'}, {'t': 8.7, 'kieu': 'hai-nguoi', 'nv': 'me', 'doi': 'vl'}],  # hai người đứng sát (đặt tay vai) → máy tay, tránh cận quá gần
  'thoai': [cau('s34', 0, 0.5, 'buon'), cau('s35', 0, 6.4, 'nghen')]}
G = {}
for ma, s in S.items():
    s['ma'] = ma; G[ma] = {'dai': s['dai'], 'thoai': [dict(l) for l in s['thoai']]}
    s['thoai'] = [{k: v for k, v in l.items() if k in ('vai', 'nv', 'text', 'at', 'cam', 'nghi')} for l in s['thoai']]
    json.dump(s, open(os.path.join(H, ma + '.json'), 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
json.dump(G, open(os.path.join(H, 'giong.json'), 'w', encoding='utf8', newline='\n'), ensure_ascii=False)
json.dump({'ma': 'mau-dien-xuat', 'tieu_de': 'Mẫu diễn xuất — Vương Lâm về nhà', 'shots': list(S)}, open(os.path.join(H, 'tap.json'), 'w', encoding='utf8', newline='\n'), ensure_ascii=False, indent=1)
print('ok', sum(s['dai'] for s in S.values()), 's')
