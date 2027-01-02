# ĐOẠN MẪU THÚ TRIỆU HỒI (phim-canh-danh 03/01/2027) — engine/linhthu.js. Chạy: python shot/mau-trieu-hoi/_viet.py
# Theo Tập 58 S58-67…79 + Tập 59 S59-55: Vương Lâm giả (Thiên Huyễn Biến) giữa không vung hai tay — rồng tím khổng lồ chui ra từ thân → gầm, sóng âm
# → lộn mình lao như chớp về Đằng Hoá Nguyên → lão phất hồn phiên, ba vạn du hồn bủa kín rồng, chui xuyên qua như chui vào khoảng không → rồng chạm thân lão, tan thành bụi tím (huyễn thuật).
# Bối cảnh 'ngoai-coc' (B86): đồi trống z −18…18, |x| < 30. Nghi thức triệu hồi: tụ linh → kết ấn (pháp trận) → linh khí xoáy → thú thành hình từ hạt → gầm (sóng âm, rung, đổi màu cảnh) → lao (thân là vệt quỹ đạo) → tan thành hạt.
# Mac: node dung_tap.mjs mau-trieu-hoi --w 854 --h 480 → soát: thân rồng trong mờ phát sáng (không khối đặc), mắt rực, râu/ bờm hạt, gầm có vòng sóng, không cháy trắng khung.
import json, os, math
D = os.path.dirname(os.path.abspath(__file__))
VLG, DHN, LD, PNT = 'vuong-lam-27t-ao-den', 'dang-hoa-nguyen', 'lam-dich-su-gia', 'phac-nam-tu'
NEN = dict(boicanh='ngoai-coc', gio='sang', bc=dict(pho=False))
VG = [-4.0, 0.0]; CAO_VG = 3.2; DH = [6.0, -2.0]
XEM = lambda: dict(ld=dict(ma=LD, hd=[dict(hd='dung', vi=[-8.5, 8.0], huong=150, tay='sau')]), pnt=dict(ma=PNT, hd=[dict(hd='dung', vi=[-10.0, 7.0], huong=140, tay='sau')]))
VLGD = lambda **k: dict(ma=VLG, hd=[dict(hd='dung', vi=VG, huong=100, cao=CAO_VG, trong_tam=0, tay='buong')], bieucam_co=dict(angry=0.3), dien_xuat=False, **k)
DHND = lambda hd=None, **k: dict(ma=DHN, hd=hd or [dict(hd='dung', vi=DH, huong=-80, tay='buong')], dien_xuat=False, **k)
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def vong(tam, r, y0, y1, t0, t1, n=10, pha=0):  # đường xoắn ốc cho đầu rồng
    return [[round(t0 + (t1 - t0) * i / n, 3), round(tam[0] + r * math.cos(pha + i * 0.75), 3), round(y0 + (y1 - y0) * i / n, 3), round(tam[1] + r * math.sin(pha + i * 0.75), 3)] for i in range(n + 1)]
RONG = lambda **k: dict(loai='linh-long', mau=[0.62, 0.28, 1.0], co=1.6, dai=15, r=0.75, **k)

# 1 — nghi thức: tụ linh → kết ấn trên pháp trận tím → vung hai tay, rồng chui ra từ thân (4.6 s)
shot('r1', dai=4.6, **NEN, nv=dict(vlg=VLGD(quyet=[[0.1, 'tu-linh', dict(mau='tim', tu_dai=1.4)], [1.5, 'ket-an', dict(mau='tim')], [2.9, 'song-chuong', dict(mau='tim', chuyen=0.2)]]), dhn=DHND(), **XEM()),
     hu=[dict(loai='phap-tran', nv='vlg', co=1.8, mau='tim', tu=0.2, xoay=1.0), dict(loai='hao-quang', nv='vlg', mau='tim', manh=1.2, xung=96, tu=0.2),
         dict(loai='hat-linh', tam=[VG[0], CAO_VG, VG[1]], r=4, n=140, mau='tim', cao=4),
         RONG(tu=2.95, hien=1.3, tu_nv='vlg', duong=vong([VG[0], VG[1]], 2.2, CAO_VG + 1.2, CAO_VG + 6.5, 2.95, 4.6, 8, 0.0))],
     may=[dict(t=0, kieu='goc-thap', nv='vlg', ong=24, tay=0.2), dict(t=1.45, kieu='trung', nv='vlg', bo='tayP', goc=30, ong=70, tay=0.15),
          dict(t=2.85, vi=[VG[0] + 9, 1.2, VG[1] + 11], nhin=[VG[0], CAO_VG + 3.5, VG[1]], fov=50)],  # toàn cảnh góc thấp ngước lên: rồng ra khỏi thân
     hk=dict(doi_mau=[[2.9, 4.6, '#8a4dff', 0.22, 'overlay']], loe=[[2.95, 0.35]], fade_vao=0.4), chu=[dict(text='Thú triệu hồi — rồng tím', kieu='goc', tu=0.3, den=2.6)],
     am=dict(nen=[['gio', 0.3]], nhac='tran-dai', nhac_to=0.45, sfx=[['tu-luc', 0.1, 0.6, 2.8], ['linh-ngan', 1.55, 0.35, 1.6], ['whoosh', 2.85, 0.9, 0.9]]))

# 2 — gầm: rồng cuộn trên không, cận mắt → gầm, sóng âm, rung, cảnh nhuốm tím; toàn cảnh so với người (4.2 s)
TAM2 = [VG[0] + 1.0, VG[1] - 1.0]; Y2 = CAO_VG + 7.0  # đầu rồng bay chậm theo vòng cung lớn (có lịch sử bay từ trước → thân bám đường bay, không tự cuộn quanh máy)
HEAD2 = [[round(-8 + i * 0.8, 3), round(TAM2[0] + 5.5 * math.cos(0.3 * i), 3), round(Y2 + 0.6 * math.sin(0.5 * i), 3), round(TAM2[1] + 5.5 * math.sin(0.3 * i), 3)] for i in range(17)]
def dau_luc(t):  # vị trí đầu rồng tại t (nội suy tuyến tính)
    for a, b in zip(HEAD2, HEAD2[1:]):
        if a[0] <= t <= b[0]: u = (t - a[0]) / (b[0] - a[0]); return [a[k] + (b[k] - a[k]) * u for k in (1, 2, 3)]
    return HEAD2[-1][1:]
h0 = [0] + dau_luc(0.9); h2 = dau_luc(2.0)
shot('r2', dai=4.2, **NEN, nv=dict(vlg=VLGD(quyet=[[0, 'song-chuong', dict(mau='tim')]]), dhn=DHND(), **XEM()),
     hu=[RONG(tu=-1, hien=0.01, gam=[0.9], duong=HEAD2), dict(loai='phap-tran', nv='vlg', co=1.8, mau='tim', tu=-1, xoay=1.0)],
     may=[dict(t=0, vi=[h0[1] + (h0[1] - TAM2[0]) * 1.9, h0[2] + 1.6, h0[3] + (h0[3] - TAM2[1]) * 1.9], nhin=[h0[1], h0[2], h0[3]], fov=36, den=dict(nhin=h2), em='lin'),  # cận mặt rồng (ống dài, máy xa 9 m — không chui vào thân)
          dict(t=1.9, vi=[DH[0] + 5, 0.9, DH[1] + 9], nhin=[VG[0], CAO_VG + 5.5, VG[1]], fov=58)],  # toàn cảnh thấp: rồng khổng lồ so với người
     hk=dict(rung=[[0.95, 0.55]], song=[[0.95, [h0[1], h0[2], h0[3]], 0.9]], doi_mau=[[0.9, 3.2, '#7a3dff', 0.26, 'overlay']]),
     am=dict(nen=[['gio', 0.4]], nhac='tran-dai', nhac_to=0.5, sfx=[['gam-rong', 0.85, 1.0, 2.6]]))

# 3 — Đằng Hoá Nguyên biến sắc, lùi; rồng lộn mình lao như chớp (3.8 s)
HEAD3 = [[0.0, VG[0] + 2, CAO_VG + 7.0, VG[1] + 1], [0.5, VG[0] + 3, CAO_VG + 8.2, VG[1] - 1], [0.85, -3.5, CAO_VG + 3.0, -1.6], [1.2, -1.0, 3.2, -1.7], [1.6, DH[0] - 4.6, 2.7, DH[1] + 0.3], [3.8, DH[0] - 3.4, 2.5, DH[1] + 0.2]]  # bổ xuống rồi lao NGANG tầm ngực (đầu rồng bán kính ~1,7 m: y ≥ 2,4 kẻo cắm vào đất)
shot('r3', dai=3.8, **NEN, nv=dict(vlg=VLGD(), dhn=DHND(hd=[dict(hd='dung', vi=DH, huong=-80), dict(hd='di', t0=0.8, tu=DH, den=[DH[0] + 1.6, DH[1] - 0.4], t1=1.7, lui=True, huong=-80), dict(hd='dung', t0=1.7, vi=[DH[0] + 1.6, DH[1] - 0.4], huong=-80)], bieucam=[[0.2, dict(surprised=0.9, angry=0.3)]]), **XEM()),
     hu=[RONG(tu=-1, hien=0.01, duong=HEAD3, gam=[1.2]),  # S58-71: lão lùi, cắn lưỡi phun búng máu → một con muỗi to lớn (mô hình muỗi CC0, engine/linhthu.js muoi-mau) bay ra chặn đà rồng
         dict(loai='muoi-mau', tu=1.72, tu_nv='dhn', co=5.0, hien=0.6, tan=3.3, tan_dai=0.5,
              duong=[[1.72, DH[0] + 1.2, 1.7, DH[1] - 0.3], [2.3, DH[0] - 0.6, 2.4, DH[1] - 0.1], [2.9, DH[0] - 2.4, 2.7, DH[1] + 0.1], [3.4, DH[0] - 3.2, 2.7, DH[1] + 0.2]])],
     may=[dict(t=0, kieu='can', nv='dhn', goc=-30, ong=80, tay=0.2), dict(t=0.9, vi=[DH[0] + 2, 1.1, DH[1] + 7], nhin=[DH[0] - 3, 2.5, DH[1]], fov=54, tay=0.8)],
     hk=dict(rung=[[1.6, 0.4]], toc=[0.9, 1.6, 0.5, 0.5], tan_anh=[[0.9, 1.6]]), toc_do=[[0, 1], [1.5, 1], [1.6, 0.35], [2.4, 0.4], [2.8, 1]],
     am=dict(nen=[['gio', 0.4]], nhac='tran-don', nhac_to=0.5, sfx=[['whoosh', 0.85, 1.0, 0.8], ['gam-rong', 1.15, 0.6, 1.8], ['hut', 1.7, 0.5, 0.5], ['whoosh', 2.0, 0.5, 0.9]]))

# 4 — hồn phiên: ba vạn du hồn bủa kín rồng, chui xuyên qua; rồng chạm thân lão — tan thành bụi tím (5.6 s)
DHP = [DH[0] + 1.6, DH[1] - 0.4]; CO = [DHP[0] - 0.6, 2.4, DHP[1]]
HEAD4 = [[-3.0, -12.0, 8.5, -4.5], [-1.8, -5.0, 4.0, -1.2], [0.0, DH[0] - 3.4, 2.5, DH[1] + 0.2], [3.2, DH[0] - 2.6, 2.5, DH[1]], [4.4, DHP[0] - 1.2, 2.3, DHP[1]]]  # có lịch sử bay → thân nằm ngang sau đầu
shot('r4', dai=5.6, **NEN, nv=dict(vlg=VLGD(), dhn=DHND(hd=[dict(hd='dung', vi=DHP, huong=-80, tay='chi')], bieucam=[[3.8, dict(surprised=1.0)]]), **XEM()),
     hu=[RONG(tu=-1, hien=0.01, duong=HEAD4, xuyen=[0.6, 4.0], tan=4.45, tan_dai=1.0), dict(loai='dam-hon', tu=0.4, den=3.6, tu_vi=CO, dich=[DH[0] - 6, 3.5, DH[1] + 0.5], n=320, toc=1.1, xuyen=True, r=2.2)],
     may=[dict(t=0, vi=[DHP[0] + 3.5, 1.6, DHP[1] + 4.5], nhin=[DH[0] - 3, 2.4, DH[1]], fov=52, tay=0.3), dict(t=1.8, vi=[DH[0] - 5.0, 2.6, DH[1] + 10.5], nhin=[DH[0] - 5.0, 3.0, DH[1]], fov=34),  # cận thân rồng: hồn chui vào — đầu này vào, đầu kia ra
          dict(t=3.9, vi=[DHP[0] - 1.0, 1.7, DHP[1] + 9.5], nhin=[DHP[0] - 1.6, 1.9, DHP[1]], fov=42, tay=0.4)],
     hk=dict(loe=[[4.45, 0.4]], rung=[[4.45, 0.3]], fade_ra=0.6),
     am=dict(nen=[['gio', 0.5]], nhac='tran-du', nhac_to=0.45, sfx=[['whoosh', 0.4, 0.5, 2.5], ['linh-ngan', 4.45, 0.4, 2.0]]))

for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='mau-trieu-hoi', tieu_de='Tiên Nghịch — Mẫu thú triệu hồi (linhthu.js)', shots=[s['ma'] for s in S]), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump({s['ma']: dict(dai=s['dai'], thoai=[]) for s in S}, open(os.path.join(D, 'giong.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('tổng', round(sum(s['dai'] for s in S), 1), 's')
