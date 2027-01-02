# MẪU CẬN ĐẦU RỒNG (phim-canh-danh 03/01/2027 — chủ dự án: "QUAN TRỌNG ĐẦU RỒNG"). Chạy: python shot/mau-dau-rong/_viet.py
# Rồng tím (linh-long, đầu = mô hình rồng Trung Hoa CC0, tai-ve/sinh-vat/GIAY-PHEP.md) lượn chậm ngang trời; 4 góc cận đầu: chính diện, 3/4, nghiêng, há miệng gầm.
# Mac: node dung_tap.mjs mau-dau-rong --w 854 --h 480 (cần python3 thu-3d/tai_sinh_vat.py trước — mac_tu_chay tự chạy).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
NEN = dict(boicanh='ngoai-coc', gio='sang', bc=dict(pho=False))
DUONG = [[-4.0, -16.0, 6.0, 2.0], [-2.0, -8.0, 5.4, 0.6], [0.0, -1.0, 5.0, 0.0], [4.0, 1.4, 5.1, 0.0]]  # đầu lướt chậm theo +x (có lịch sử bay → thân nằm sau đầu)
RONG = lambda **k: dict(loai='linh-long', mau=[0.62, 0.28, 1.0], co=1.6, dai=15, r=0.75, tu=-5, hien=0.01, duong=DUONG, den=True, **k)
H = [1.2, 5.6, 0.0]  # giữa đầu (gáy ≈ x 0, mõm ≈ x 4,5)
S = []
def shot(ma, dai, may, **k): S.append(dict(ma=ma, dai=dai, **NEN, nv={}, hu=[RONG(**k.pop('r', {}))], may=may, am=dict(nen=[['gio', 0.4]], sfx=k.pop('sfx', [])), **k))
shot('d1', 2.0, [dict(t=0, vi=[H[0] + 13, H[1] + 0.6, 0.3], nhin=H, fov=38)])                       # chính diện: hai mắt, sừng xoè, râu hai bên
shot('d2', 2.0, [dict(t=0, vi=[H[0] + 9, H[1] + 1.6, 8.5], nhin=H, fov=38)])                        # 3/4 trên: mõm dài, sừng phân nhánh, bờm
shot('d3', 2.0, [dict(t=0, vi=[H[0] + 0.5, H[1] + 0.2, 12.5], nhin=H, fov=38)])                     # nghiêng: dáng đầu lạc đà/ cá sấu
shot('d4', 2.4, [dict(t=0, vi=[H[0] + 10, H[1] - 2.4, -6.5], nhin=[H[0] + 1.5, H[1], 0], fov=40)], r=dict(gam=[0.5]),  # há miệng gầm, góc thấp
     sfx=[['gam-rong', 0.5, 0.8, 1.8]], hk=dict(rung=[[0.55, 0.3]]))
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='mau-dau-rong', tieu_de='Tiên Nghịch — Mẫu cận đầu rồng', shots=[s['ma'] for s in S]), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump({s['ma']: dict(dai=s['dai'], thoai=[]) for s in S}, open(os.path.join(D, 'giong.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('tổng', round(sum(s['dai'] for s in S), 1), 's')
