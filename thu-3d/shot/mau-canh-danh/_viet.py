# ĐOẠN MẪU CẢNH ĐÁNH (phim-canh-danh 02/01/2027) — sinh bằng công thức shot/tran_dau.py. Chạy: python shot/mau-canh-danh/_viet.py
# Trận trong truyện: Tập 24 (chương 48) Triệu Long (Hằng Nhạc, tầng 6, Liên hoa kiếm khí) vs Liễu Phong (Huyền Đạo Tông, Thuỷ mạc phản xạ kiếm khí).
# Thạch đài Thương Tùng phong cao 0.6; Hằng Nhạc bên TRÁI (−x), Huyền Đạo Tông bên PHẢI (+x); máy phía nam (+z) → ben 1.
# Mac: node dung_tap.mjs mau-canh-danh --w 854 --h 480 (nháp) → xem → soát theo .claude/skills/phim-3d/canh-danh.md (mặt 11).
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from tran_dau import tran_dau, kiem_nhip

TL, LP, CM, AD = 'trieu-long', 'nam-thuy-linh-can', 'chuong-mon', 'au-duong'
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
HD = dict(loai='dam-nguoi', tam=[6.2, 1.0], n=30, r=2.2, dx=0.8, dz=1.6, huong=-90)
NEN = dict(boicanh='thuong-tung', gio='sang', bc={}, hu=[HN, HD], quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]],
           dienanh=dict(tm='agx', tp=1.22, bh=1.3, fill=1.2, mat_max=0.72, den=0.018, bloom=dict(manh=0.45)))
XEM = dict(cm=dict(ma=CM, hd=[dict(hd='dung', vi=[-5.2, -1.6], huong=80, tay='sau')]), ad=dict(ma=AD, hd=[dict(hd='dung', vi=[5.2, -1.6], huong=-90, tay='sau')], bieucam_co=dict(happy=0.3)))

S = tran_dau('k', a=dict(id='tl', ma=TL, vi=[-1.8, 0.0], mau='luc'), b=dict(id='lp', ma=LP, vi=[1.8, 0.0], mau='lam'),
             chieu_thuc=dict(a=['chi', 'can'], b=['chuong', 'can'], dai=dict(ai='a', loai='sen-kiem', dap='phan')),
             cuong_do=2, thoi_luong=26, nen=NEN, cao=0.6, thang='b', xem=XEM, xem_phan_ung=['cm', 'ad'], seed=24, ben=1)
# Mac: toàn cảnh mặc định (trục +25/+40/−20) rơi vào bia đá góc đài → xoay về giữa hai bia, bỏ đá tiền cảnh
for s in S:
    for m in s['may']:
        if m.get('kieu') == 'toan-canh': m['goc'] = dict(ka=176, ke=168, kf=186).get(s['ma'], m['goc']); m.pop('tien_canh', None)
S[0].setdefault('chu', []).append(dict(text='Triệu Long — Liễu Phong', kieu='goc', tu=0.3, den=2.6))
S[0]['hk']['fade_vao'] = 0.4; S[-1]['hk']['fade_ra'] = 0.6

for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='mau-canh-danh', tieu_de='Tiên Nghịch — Mẫu cảnh đánh (công thức tran_dau)', shots=[s['ma'] for s in S]), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump({s['ma']: dict(dai=s['dai'], thoai=[]) for s in S}, open(os.path.join(D, 'giong.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)  # không thoại
loi, so = kiem_nhip(S)
print('tổng', round(sum(s['dai'] for s in S), 2), 's ·', so, '· lỗi nhịp:', loi or 'không')
