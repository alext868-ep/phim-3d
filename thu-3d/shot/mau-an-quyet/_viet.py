# ĐOẠN MẪU ẤN QUYẾT (phim-canh-danh 03/01/2027) — thư viện engine/anquyet.js. Chạy: python shot/mau-an-quyet/_viet.py
# 13 s: toạ thiền (thiền định ấn → tụ linh, khối cầu linh khí lớn dần) → đứng dậy kết liên hoa ấn (xung sáng) → kiếm quyết (cận tay)
#       → kiếm chỉ vạch quyết điều khiển phi kiếm bay cong rồi vút đi. Bối cảnh 'dinh-nui' hoàng hôn, tảng đá ngồi (0,0) cao 0.5.
# Mac: node dung_tap.mjs mau-an-quyet --w 854 --h 480 → soát: ngón tay đúng ấn (kiếm chỉ 2 ngón duỗi, sen xoè, ôm cầu cong mềm),
#      không tay nào "cương thi" (kiem/mau-an-quyet.txt không có dòng 'cương thi'), linh khí bám lòng tay/ đầu ngón.
import json, os, math
D = os.path.dirname(os.path.abspath(__file__))
VL = 'vuong-lam-27t-truc-co'; V0 = [0, 0]; H = 20; CAO = 0.5
NEN = dict(boicanh='dinh-nui', gio='hoang-hon', bc=dict(r=4.5))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)

# 1 — toạ thiền: thiền định ấn → tụ linh
shot('a1', dai=5.0, **NEN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=V0, huong=H, cao=CAO)],
        quyet=[[0, 'dinh-an'], [1.7, 'tu-linh', dict(mau='lam', tu_dai=3.0, chuyen=0.6)]])),
     hu=[dict(loai='hat-linh', tam=[0, CAO + 0.6, 0], r=3.2, n=90, mau='lam', cao=2.5)],
     may=[dict(t=0, kieu='toan-canh', nv='vl', goc=200, xa=9, cao=2.4, den=dict(xa=7.5), em='mem'),
          dict(t=1.75, kieu='can', nv='vl', ong=85, goc=25),
          dict(t=3.3, kieu='trung', nv='vl', goc=-35, ong=50, den=dict(ong=60), em='lin')],
     chu=[dict(text='Ấn quyết — tụ linh', kieu='goc', tu=0.3, den=2.8)], hk=dict(fade_vao=0.5),
     am=dict(nen=[['gio', 0.35]], nhac='huyen', nhac_to=0.4, sfx=[['huyen-ao', 1.7, 0.5, 3.0]]))

# 2 — đứng dậy, liên hoa ấn (xung sáng) → kiếm quyết, cận tay
shot('a2', dai=4.2, **NEN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='toa-thien', vi=V0, huong=H, cao=CAO), dict(hd='ngoi-xom', t0=0.3, vi=V0, huong=H, cao=CAO, tron=0.55), dict(hd='dung', t0=0.95, vi=V0, huong=H, cao=CAO, tron=0.6, trong_tam=0)],
        quyet=[[0, 'tu-linh', dict(mau='lam', tu_dai=0.1)], [1.5, 'ket-an', dict(mau='lam', chuyen=0.35)], [2.75, 'kiem-quyet', dict(mau='lam', chuyen=0.3)]])),
     hu=[dict(loai='hat-linh', tam=[0, CAO + 0.8, 0], r=3.0, n=70, mau='lam', cao=2.5)],
     may=[dict(t=0, kieu='toan-than', nv='vl', goc=40, ong=35, den=dict(cao=0.5), em='mem'),
          dict(t=1.45, kieu='can', nv='vl', goc=-30, ong=85),
          dict(t=2.7, kieu='dac-ta', nv='vl', bo='tayP', goc=20, ong=120)],
     am=dict(nen=[['gio', 0.35]], nhac='huyen', nhac_to=0.45, sfx=[['vut', 0.4, 0.3, 0.9], ['chuong-cao', 1.85, 0.4, 2.0], ['keng', 3.05, 0.35]]))

# 3 — kiếm chỉ vạch quyết, phi kiếm bay theo đường cong có quán tính rồi vút đi
hx, hz = math.sin(math.radians(H)), math.cos(math.radians(H))
def w(fwd, right, up): return [round(fwd * hx + right * hz, 3), round(CAO + up, 3), round(fwd * hz - right * hx, 3)]
DIEM = [(0.3, w(-0.5, 0.2, 1.7)), (0.9, w(-0.3, 0.4, 2.6)), (1.6, w(1.2, 1.4, 2.4)), (2.4, w(2.4, -0.6, 2.1)), (3.2, w(1.4, -1.8, 2.3)), (3.8, w(2.2, 0.0, 2.2)), (4.6, w(11, 1.5, 3.2))]
def muot(P, n=4):  # nội suy Catmull-Rom cho đường phi kiếm (nhiều điểm → không khựng ở từng điểm)
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n):
            u = j / n; t = p1[0] + (p2[0] - p1[0]) * u
            q = [0.5 * (2 * p1[1][k] + (-p0[1][k] + p2[1][k]) * u + (2 * p0[1][k] - 5 * p1[1][k] + 4 * p2[1][k] - p3[1][k]) * u * u + (-p0[1][k] + 3 * p1[1][k] - 3 * p2[1][k] + p3[1][k]) * u ** 3) for k in range(3)]
            out.append([round(t, 3)] + [round(x, 3) for x in q])
    out.append([P[-1][0]] + P[-1][1]); return out
VACH = [[0, 0, 0], [0.12, 0.08, 0.04], [0.2, 0.02, 0.06], [-0.14, 0.0, 0.05], [-0.18, 0.06, 0.02], [0.02, 0.02, 0.1], [0.08, 0.1, 0.16]]  # tay vạch theo hướng kiếm (lệch quanh tư thế ấn)
shot('a3', dai=5.2, **NEN, nv=dict(vl=dict(ma=VL, hd=[dict(hd='dung', vi=V0, huong=H, cao=CAO, trong_tam=0)], nhin=[[0, w(-0.3, 0.4, 2.6)], [1.5, w(1.2, 1.4, 2.4)], [2.3, w(2.4, -0.6, 2.1)], [3.1, w(1.4, -1.8, 2.3)], [3.8, w(6, 0.5, 2.6)]],
        quyet=[[0, 'kiem-quyet', dict(mau='lam')], [0.35, 'kiem-chi-chi', dict(mau='lam', vach=VACH, vach_dai=4.2, chuyen=0.3)]])),
     hu=[dict(loai='phi-kiem', mau='lam', co=1.3, duong=muot(DIEM), tu=0.3, den=5.2)],
     may=[dict(t=0, kieu='theo-lung', nv='vl', xa=2.8, cao=0.4, tay=0.2),
          dict(t=1.9, kieu='goc-thap', nv='vl', ong=26, tay=0.25),
          dict(t=3.55, kieu='toan-canh', nv='vl', goc=160, xa=8, cao=2.2, den=dict(xa=9), em='ra')],
     chu=[dict(text='Kiếm chỉ — ngự kiếm', kieu='goc', tu=0.3, den=2.6)], hk=dict(fade_ra=0.5),
     am=dict(nen=[['gio', 0.35]], nhac='dang', nhac_to=0.45, sfx=[['vut', 0.35, 0.5, 1.2], ['vut-nhanh', 1.5, 0.4, 0.7], ['vut-nhanh', 2.3, 0.4, 0.7], ['vut', 3.9, 0.7, 0.9], ['kiem-rung', 0.6, 0.35, 1.5]]))

for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='mau-an-quyet', tieu_de='Tiên Nghịch — Mẫu ấn quyết (anquyet.js)', shots=[s['ma'] for s in S]), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump({s['ma']: dict(dai=s['dai'], thoai=[]) for s in S}, open(os.path.join(D, 'giong.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('tổng', sum(s['dai'] for s in S), 's')
