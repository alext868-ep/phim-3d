# Sinh shot Tập 35 "Tức Mặc lão nhân" (giữa Chương 76 – 77) theo kich-ban/tap-35.md. Chạy: python shot/tap-35/_viet.py
# Bối cảnh: 'quan-dao' trai=True đêm mây đen (tiếp Tập 34). VL (1.9,·,9.7) TRÁI — Bạch Triển (4.6,·,12.4) PHẢI; máy cạnh trục đặt ở (−1,·,15.3) nhìn giữa (3.25,·,11.05).
# Kiếm lao PHẢI → TRÁI; ký hiệu vàng lao TRÁI → PHẢI. Pháp bảo: 'phi-kiem-la', 'tien-xa', 'khien-sang', 'ngoc-phu-9' (mới), 'ban-tay-khi', vỏ kiếm 'vo-kiem'.
import json, os, sys, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def tt(vi, huong, t0=None, **p):
    d = dict(hd='tu-the', vi=vi, huong=huong, p=p)
    if t0 is not None: d['t0'] = t0
    return d
def cam(nv='vl', bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def noi(vai, nv, at, text, **k): d = dict(vai=vai, text=text, **k); d.update({'at': at} if at is not None else {}); d.update({'nv': nv} if nv else {}); return d
def dan(at, text, **k): return noi('dan', None, at, text, **k)
def vl4(at, text, **k): return noi('vl4', 'vl', at, text, **k)
def tdn(at, text, **k): return noi('tdn', None, at, text, **k)
def bt(at, text, **k): return noi('bt', 'bt', at, text, **k)
VL4, BT, HZ, TS, HYN = 'vuong-lam-24t-toc-dai', 'bach-trien', 'truong-ho-28t', 'tieu-su', 'hac-y-nhan'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
TOI = dict(loc='brightness(0.7) saturate(0.85)')
TRAI = dict(boicanh='quan-dao', gio='dem', bc=dict(trai=True))
A = [-1.2, 8.0]; B = [1.6, 10.8]; MID = [0.2, 9.4]   # trong vòng xe (tâm lửa (0,·,9) r=5)
HUONG_AB = round(math.degrees(math.atan2(B[0] - A[0], B[1] - A[1])))   # VL nhìn BT
HUONG_BA = HUONG_AB - 180
def lerp2(p, q, u): return [round(p[0] + (q[0] - p[0]) * u, 2), round(p[1] + (q[1] - p[1]) * u, 2)]
def P3(p, y): return [p[0], y, p[1]]
HZ_B = [1.0, 10.0]; HZ_SAU = [-2.2, 7.4]
LUA = [dict(loai='vat', ten='lo-suoi', vi=[-1.8, 0, 10.8], co=0.6)]   # lửa trại đã rạp nhỏ, dời sang mép
XA = [dict(loai='dam-nguoi', tam=[-3.5, 7.0], n=14, r=2.2, dx=0.8, dz=1.0, huong=60)]
VLd = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung(A, HUONG_AB)], cam=CHAU_CO), **k)
BTd = lambda *hd, **k: dict(dict(ma=BT, hd=list(hd) or [dung(B, HUONG_BA)], bieucam_co=dict(happy=0.3, angry=0.4)), **k)
HZ_NGAT = lambda vi=HZ_SAU: dict(ma=HZ, hd=[dict(hd='ngoi-bet', vi=vi, huong=60)], bieucam_co=dict(sad=1, blink=0.8))
MAY_TRUC = [dict(t=0, vi=[-2.3, 1.8, 11.9], nhin=[0.2, 1.3, 9.4], fov=54)]
MAY_RONG = [dict(t=0, vi=[-3.0, 2.8, 12.8], nhin=[0.2, 1.1, 9.4], fov=62)]
TAY_VL = P3(lerp2(A, B, 0.12), 1.35); TAY_BT = P3(lerp2(B, A, 0.1), 1.45)
TREN_BT = P3(lerp2(B, A, 0.15), 2.0); VO_KIEM = P3(lerp2(B, A, 0.18), 1.6)
NGOC_PHU = P3(lerp2(A, B, 0.2), 1.7); LONG = P3(MID, 1.6)
def PK(duong, **k): return dict({'loai': 'phi-kiem-la', 'duong': duong}, **k)
VO = lambda **k: dict({'loai': 'vat', 'ten': 'vo-kiem', 'vi': VO_KIEM, 'rot': [0, math.radians(HUONG_BA), 0.4]}, **k)

# ĐOẠN A — MỞ
shot('s01', dai=3.2, **TRAI, hu=LUA, nv=dict(bt=BTd(), hz=dict(ma=HZ, hd=[tt(HZ_B, 40, spine=[0.4, 0, 0], handL=[0.15, 1.5, 0.15], handR=[-0.15, 1.5, 0.15], fingL='fist', fingR='fist')], bieucam_co=dict(sad=1, aa=0.5))),
     may=[dict(t=0, vi=[2.2, 1.6, 9.4], nhin=[4.3, 1.4, 12.0], fov=42)], hk=dict(TOI, loc='sepia(0.35) brightness(0.7)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Bạch Triển — sư phụ của Trương Hổ, Ngưng Khí tầng mười lăm đại viên mãn — hút máu người phàm, và muốn uống cả máu Vương Lâm.')])
shot('s02', dai=2.6, **TRAI, may=[dict(t=0, vi=[0, 1.5, 16], nhin=[0, 1.5, 9], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 35: Tức Mặc lão nhân', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — DẪN LỰC GẶP PHI KIẾM
shot('s03', dai=2.6, **TRAI, hu=LUA, nv=dict(vl=VLd(khong_chop=True, bieucam=[[0.6, dict(angry=0.4, surprised=0.2)]])), may=[cam(goc=-25, xa=0.6, fov=26)], hk=TOI)
shot('s04', dai=3.6, **TRAI, hu=LUA + [dict(loai='ban-tay-khi', nv='vl', dich='bt', tu=0.3)], nv=dict(vl=VLd(tt(A, HUONG_AB, t0=0.2, handR=[-0.1, 1.4, 0.5], fingR='palm')), bt=BTd()), cham=[[0.4, 2.6, 0.5]], may=MAY_TRUC, hk=TOI, am=dict(sfx=[['vut', 0.4, 0.6]]))
shot('s05', dai=3.0, **TRAI, hu=[dict(loai='loe-diem', vi=TAY_BT, tu=1.4, mau='lam', co=0.3)], nv=dict(bt=BTd(bieucam=[[0.6, dict(angry=0.6)], [1.3, dict(aa=0.8)]])), may=[cam('bt', goc=20, xa=0.7, fov=28)], hk=TOI)
KIEM_CHEM = [[0, *TAY_BT], [0.6, *P3(lerp2(B, A, 0.55), 1.5)], [1.2, *P3(lerp2(B, A, 0.6), 1.5)]]
shot('s06', dai=3.0, **TRAI, hu=LUA + [dict(loai='ban-tay-khi', nv='vl', dich='bt', tu=-3), PK(KIEM_CHEM + [[3, *P3(lerp2(B, A, 0.6), 1.5)]], tu=0)], nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.1, 1.4, 0.5], fingR='palm')), bt=BTd()), cham=[[0.4, 2.2, 0.5]], may=MAY_TRUC, hk=dict(TOI, va=[[0.6, 0.2]]), am=dict(sfx=[['keng', 0.6, 0.5]]))
KIEM_GIU = P3(lerp2(B, A, 0.6), 1.5)
shot('s07', dai=4.0, **TRAI, hu=LUA + [dict(loai='ban-tay-khi', nv='vl', dich='hz', tu=0.6, chop=1.0), PK([[0, *KIEM_GIU], [4, *KIEM_GIU]], run=[[0.8, 4]]), dict(loai='loe-diem', vi=KIEM_GIU, tu=0.8, mau='trang', co=0.5)],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.1, 1.4, 0.5], fingR='palm', handL=[0.2, 1.3, 0.45], fingL='fist')), bt=BTd(), hz=dict(ma=HZ, hd=[dung(HZ_B, 40), dict(hd='bi-day', t0=1.2, vi=HZ_B, huong=-140, den=HZ_SAU, bay=1.6, cao=0.8)])),
     cham=[[0.6, 3.2, 0.5]], may=MAY_RONG, hk=TOI, am=dict(sfx=[['vut', 0.6, 0.5], ['vut', 1.2, 0.5]]))
shot('s08', dai=3.0, **TRAI, hu=[PK([[0, *KIEM_GIU], [3, *KIEM_GIU]], run=[[0, 3]], mau=[[0, 'luc']]), dict(loai='hat-linh', tam=KIEM_GIU, r=0.5, cao=0.3, n=30, mau='xam2')],
     nv={}, may=[dict(t=0, vi=[KIEM_GIU[0] - 0.9, 1.6, KIEM_GIU[2] + 0.7], nhin=KIEM_GIU, fov=36)], hk=TOI, am=dict(sfx=[['huyen-ao', 0.2, 0.4, 2.6]]))
shot('s09', dai=3.6, **TRAI, hu=[dict(loai='vat-bay', ten='vo-kiem', duong=[[0.8, *TAY_BT], [1.6, *VO_KIEM], [3.6, *VO_KIEM]], co=1.2), dict(loai='loe-diem', vi=TAY_BT, tu=2.0, mau='do', co=0.3), dict(loai='loe-diem', vi=TAY_BT, tu=2.6, mau='do', co=0.3)],
     nv=dict(bt=BTd(dung(B, HUONG_BA), tt(B, HUONG_BA, t0=0.6, handR=[-0.2, 1.3, 0.45], fingR='palm'), tt(B, HUONG_BA, t0=1.8, handR=[-0.1, 1.35, 0.4], handL=[0.1, 1.35, 0.4], fingR='chi', fingL='chi'), bieucam_co=dict(surprised=0.3, angry=0.6))),
     may=[cam('bt', goc=-30, xa=1.2, fov=32)], hk=TOI, chu=[dict(text='vỏ kiếm đen', kieu='goc', tu=1.2, den=3.2)])
shot('s10', dai=3.6, **TRAI, hu=LUA + [VO(), PK([[0, *KIEM_GIU], [0.7, *KIEM_GIU], [0.7, *TREN_BT], [1.6, *VO_KIEM], [3.6, *VO_KIEM]], run=[[0, 0.7]]), dict(loai='ban-tay-khi', nv='vl', dich='bt', tu=-3, tan=0.8)],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handL=[0.2, 1.3, 0.45], fingL='fist')), bt=BTd(), hz=HZ_NGAT()), cham=[[0.4, 2.8, 0.5]], may=MAY_TRUC, hk=dict(TOI, va=[[0.7, 0.2]]))
shot('s11', dai=3.6, **TRAI, hu=LUA, nv=dict(vl=VLd(khong_chop=True, bieucam=[[0.4, dict(surprised=0.5)], [2.8, dict(angry=0.7)]])), may=[cam(goc=20, xa=0.6, fov=26)], hk=dict(TOI, loe=[[2.8, 0.12]]),
     thoai=[noi('vl4', 'vl', 0.6, 'Lần đầu tiên — dẫn lực thuật mất tác dụng.', nghi=True)])
# ĐOẠN C — TIÊN XÀ
XA_DAU = lambda t0, t1, u0=0.15, u1=0.95: [[t0, *P3(lerp2(A, B, u0), 1.4)], [t1, *P3(lerp2(A, B, u1), 1.5)]]
shot('s12', dai=3.6, **TRAI, hu=LUA + [dict(loai='tien-xa', nv='vl', duong=[[0, *P3(lerp2(A, B, 0.25), 1.6)], [3.6, *P3(lerp2(A, B, 0.28), 1.7)]], tu=0.6, ghep=[0.6, 2.6])], nv=dict(vl=VLd(tt(A, HUONG_AB, t0=0.2, handR=[-0.12, 1.2, 0.35], fingR='cam'))),
     cham=[[0.6, 2.8, 0.5]], may=[cam(goc=-45, xa=1.5, fov=34)], hk=TOI, am=dict(sfx=[['go', 1.0, 0.3], ['go', 1.4, 0.3], ['go', 1.8, 0.3]]))
shot('s13', dai=2.6, **TRAI, hu=LUA + [VO(), PK([[0, *VO_KIEM]]), dict(loai='tien-xa', nv='vl', duong=XA_DAU(0.2, 1.4, 0.28, 0.7) + [[2.6, *P3(lerp2(A, B, 0.72), 1.5)]])], nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.12, 1.3, 0.45], fingR='cam')), bt=BTd()), may=MAY_TRUC, hk=TOI, am=dict(sfx=[['vut-nhanh', 0.2, 0.5]]))
shot('s14', dai=2.6, **TRAI, hu=[dict(loai='loe-diem', vi=[A[0], 1.2, A[1]], tu=0.2, mau='do', co=0.08)], nv=dict(vl=VLd()), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], hk=TOI, thoai=[tdn(0.2, 'Vương Lâm — phi kiếm này có điều lạ!', to=1.15)])
shot('s15', dai=4.0, **TRAI, hu=[VO(), PK([[0, *VO_KIEM]], mau=[[0, 'luc'], [2.4, 'lam']], run=[[0.4, 2.2]], co=0.9), dict(loai='loe-diem', vi=VO_KIEM, tu=2.4, mau='lam', co=0.4)], nv={}, cham=[[0.6, 3.2, 0.5]],
     may=[dict(t=0, vi=[VO_KIEM[0] - 0.9, VO_KIEM[1] + 0.2, VO_KIEM[2] + 0.5], nhin=VO_KIEM, fov=34)], hk=TOI, am=dict(sfx=[['huyen-ao', 0.4, 0.5, 2.2]]))
XA_GAP = P3(lerp2(A, B, 0.6), 1.5)
shot('s16', dai=3.0, **TRAI, hu=LUA + [VO(), PK([[0, *VO_KIEM], [0.5, *XA_GAP], [1.0, *P3(lerp2(A, B, 0.5), 1.8)], [3, *P3(lerp2(A, B, 0.55), 2.0)]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', duong=[[0, *XA_GAP], [3, *P3(lerp2(A, B, 0.55), 1.2)]]), dict(loai='va-cham', vi=XA_GAP, tu=0.5, co=0.4, mau='lam')],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.12, 1.3, 0.45], fingR='cam')), bt=BTd()), may=MAY_TRUC, hk=dict(TOI, va=[[0.5, 0.2]]), am=dict(sfx=[['keng', 0.5, 0.6]]))
shot('s17', dai=5.0, boicanh='hang', gio='dem', hu=[dict(loai='quang-do', vi=[0.4, 1.6, -1.0], r=0.5, tu=0), dict(loai='vat', ten='day', vi=[0, 0.05, 0])], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='toa-thien', vi=[-0.2, 0.2], huong=60, p=dict(handR=[-0.1, 0.8, 0.4], fingR='cam'))], cam=CHAU_CO)),
     may=[cam(goc=30, xa=1.4, fov=34)], hk=VA(), thoai=[dan(0.2, 'Tiên xà — là đồ Vương Lâm lấy được từ Tôn Đại Trụ. Trong bốn năm bế quan, cậu nghiên cứu nó, theo chỉ dẫn của Tư Đồ Nam mà tế luyện thành của mình. Tôn Đại Trụ tu vi không cao — nhưng dù sao cũng là trưởng bối Hằng Nhạc, túi trữ vật có không ít đồ.')])
shot('s18', dai=3.0, **TRAI, hu=LUA + [PK([[0, *P3(lerp2(A, B, 0.55), 2.0)], [3, *P3(lerp2(A, B, 0.6), 2.1)]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', duong=[[0, *P3(lerp2(A, B, 0.55), 1.2)], [0.8, *P3([MID[0] + 0.8, MID[1] - 1.2], 1.0)], [2.2, *P3(lerp2(A, B, 0.88), 1.4)], [3, *P3(lerp2(A, B, 0.9), 1.4)]])],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.12, 1.3, 0.45], fingR='cam')), bt=BTd()), may=MAY_RONG, hk=TOI, am=dict(sfx=[['vut', 0.4, 0.4]]))
shot('s19', dai=3.6, **TRAI, hu=[PK([[0, *P3(lerp2(A, B, 0.6), 2.1)]], mau=[[0, 'lam']])], nv=dict(bt=BTd(tt(B, HUONG_BA, t0=0.6, handR=[-0.1, 1.4, 0.5], fingR='chi'), bieucam=[[0.4, dict(happy=0.5, angry=0.5)]])), may=[cam('bt', goc=-25, xa=1.0, fov=30)], hk=TOI)
TRUOC_BT = P3(lerp2(B, A, 0.2), 1.6)
shot('s20', dai=3.0, **TRAI, hu=LUA + [PK([[0, *P3(lerp2(A, B, 0.6), 2.1)], [0.6, *P3(lerp2(A, B, 0.6), 2.1)], [0.6, *TRUOC_BT], [3, *TRUOC_BT]], mau=[[0, 'lam']]), dict(loai='tien-xa', nv='vl', duong=[[0, *P3(lerp2(A, B, 0.9), 1.4)], [3, *P3(lerp2(A, B, 0.82), 1.4)]])],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.12, 1.3, 0.45], fingR='cam')), bt=BTd(tt(B, HUONG_BA, handR=[-0.1, 1.4, 0.5], fingR='chi'))), cham=[[0.4, 2.2, 0.5]], may=MAY_TRUC, hk=dict(TOI, va=[[0.6, 0.15]]))
shot('s21', dai=3.6, **TRAI, hu=[PK([[0, *TRUOC_BT]], mau=[[0, 'lam']]), dict(loai='phun-khi', nv='bt', den_vi=TRUOC_BT, tu=0.8, den=3.0, mau=[1, 0.82, 0.3], mau2=[1, 0.95, 0.6], day=0.03, xoan=4)],
     nv=dict(bt=BTd(bieucam=[[0.6, dict(happy=0.6, aa=0.8)]])), cham=[[0.6, 2.8, 0.5]], may=[cam('bt', goc=40, xa=1.3, fov=32)], hk=TOI)
shot('s22', dai=3.6, **TRAI, hu=[dict(loai='tien-xa', nv='vl', duong=[[0, *P3(lerp2(A, B, 0.82), 1.4)]])], nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.12, 1.3, 0.45], fingR='cam'), tt(A, HUONG_AB, t0=2.0, handR=[-0.1, 1.2, 0.3], fingR='chi'), bieucam=[[0.8, dict(angry=0.5)]])), may=[cam(goc=-20, xa=0.7, fov=28)], hk=TOI)
shot('s23', dai=3.6, **TRAI, hu=LUA + [PK([[0, *TRUOC_BT]], mau=[[0, 'lam']], hu_anh=[[0.4, 0.8]]), dict(loai='tien-xa', nv='vl', duong=[[0, *P3(lerp2(A, B, 0.82), 1.4)]], dut=0.75), dict(loai='loe-diem', vi=P3(lerp2(A, B, 0.6), 1.3), tu=0.75, mau='do', co=0.6)],
     nv=dict(vl=VLd(tt(A, HUONG_AB, handR=[-0.1, 1.2, 0.3], fingR='chi')), bt=BTd()), cham=[[0.4, 2.8, 0.5]], may=MAY_TRUC, hk=dict(TOI, va=[[0.75, 0.25]]), am=dict(sfx=[['keng', 0.75, 0.6], ['go', 1.2, 0.3, 1.2]]))
# ĐOẠN D — NGỌC GIẢN
QUE = [dict(loai='vat', ten='gay', vi=[lerp2(A, B, 0.5 + i * 0.05)[0] + (i % 3 - 1) * 0.3, 0.03, lerp2(A, B, 0.5 + i * 0.05)[1]], rot=[0, i * 0.9, 1.57], co=0.5) for i in range(6)]
shot('s24', dai=4.0, **TRAI, hu=QUE + [PK([[0, *TRUOC_BT], [1.6, *TRUOC_BT], [2.0, *P3(lerp2(B, A, 0.3), 1.6)], [4, *P3(lerp2(B, A, 0.5), 1.5)]], mau=[[0, 'lam']]), dict(loai='loe-diem', vi=TAY_BT, tu=0.8, mau='do', co=0.35)],
     nv=dict(bt=BTd(tt(B, HUONG_BA, t0=0.6, handR=[-0.2, 1.3, 0.45], fingR='palm'), tt(B, HUONG_BA, t0=1.4, handR=[-0.05, 1.5, 0.55], fingR='chi'), bieucam_co=dict(angry=1.0))), may=[cam('bt', goc=-35, xa=1.4, fov=34)], hk=TOI)
LUI = [A[0] - 0.9, A[1] - 0.9]
shot('s25', dai=3.0, **TRAI, hu=[PK([[0, *P3(lerp2(B, A, 0.5), 1.5)], [3, *P3(lerp2(B, A, 0.62), 1.5)]], mau=[[0, 'lam']])],
     nv=dict(vl=VLd(dung(A, HUONG_AB), di(A, LUI, 0.6, 1.4), dung(LUI, HUONG_AB, t0=1.4), bieucam_co=dict(angry=0.5)), hz=dict(ma=HZ, hd=[dict(hd='ngoi-bet', vi=[A[0] + 0.5, A[1] - 0.6], huong=60), dict(hd='bi-day', t0=0.3, vi=[A[0] + 0.5, A[1] - 0.6], huong=60, den=[A[0] - 1.6, A[1] - 2.0], bay=0.8, cao=0.6)])),
     may=[dict(t=0, vi=[A[0] + 3.5, 1.5, A[1] - 2.5], nhin=[A[0] - 0.4, 1.2, A[1] - 0.6], fov=46)], hk=TOI)
A2 = LUI; HZ_SAU2 = [A[0] - 1.6, A[1] - 2.0]
VL2 = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung(A2, HUONG_AB)], cam=CHAU_CO), **k)
NGUC_VL = P3(lerp2(A2, B, 0.1), 1.35)
shot('s26', dai=3.0, **TRAI, hu=LUA + [PK([[0, *P3(lerp2(B, A2, 0.62), 1.5)]], mau=[[0, 'lam']], hu_anh=[[0.4, 0.9]]), dict(loai='loe-diem', vi=P3(lerp2(B, A2, 0.62), 1.5), tu=0.3, mau='do', co=0.4)],
     nv=dict(vl=VL2(), bt=BTd(), hz=HZ_NGAT(HZ_SAU2)), cham=[[0.4, 2.4, 0.5]], may=MAY_TRUC, hk=dict(TOI, va=[[0.9, 0.2]]))
KHIEN = lambda **k: dict({'loai': 'khien-sang', 'vi': P3(lerp2(A2, B, 0.22), 1.35), 'huong': HUONG_AB, 'r': 0.9}, **k)
shot('s27', dai=3.6, **TRAI, hu=[KHIEN(tu=0.8), dict(loai='vat-bay', ten='ngoc-gian', duong=[[0.4, *P3(lerp2(A2, B, 0.08), 1.3)], [0.8, *P3(lerp2(A2, B, 0.22), 1.35)]], co=1.2)],
     nv=dict(vl=VL2(dung(A2, HUONG_AB), tt(A2, HUONG_AB, t0=0.3, handR=[-0.2, 1.3, 0.5], fingR='palm'), bieucam_co=dict(surprised=0.5, angry=0.5))), cham=[[0.4, 2.6, 0.5]], may=[cam(goc=-40, xa=1.4, fov=34)], hk=TOI)
shot('s28', dai=3.0, **TRAI, hu=[KHIEN(tu=-3, nut=0.4), PK([[0, *P3(lerp2(A2, B, 0.35), 1.5)], [3, *P3(lerp2(A2, B, 0.33), 1.5)]], mau=[[0, 'lam']], hu_anh=[[0, 0.4]], run=[[0.4, 3]]), dict(loai='va-cham', vi=P3(lerp2(A2, B, 0.22), 1.35), tu=0.4, co=0.5, mau='do')],
     nv={}, may=[dict(t=0, vi=[A2[0] + 0.4, 1.5, A2[1] + 2.0], nhin=P3(lerp2(A2, B, 0.24), 1.35), fov=40)], hk=dict(TOI, va=[[0.4, 0.2]]), am=dict(sfx=[['keng', 0.4, 0.6, 1.4]]))
shot('s29', dai=3.6, **TRAI, hu=[KHIEN(tu=-3, nut=-2, va=1.2), dict(loai='phun-khi', nv='vl', den_vi=P3(lerp2(A2, B, 0.22), 1.35), tu=0.8, den=2.6, mau=[0.5, 0.9, 0.7], day=0.06)], nv=dict(vl=VL2(bieucam=[[0.4, dict(blink=0.5)], [0.9, dict(aa=0.8)]])), cham=[[0.4, 2.8, 0.5]], may=[cam(goc=-50, xa=1.3, fov=34)], hk=TOI)
shot('s30', dai=2.4, **TRAI, hu=[dict(loai='vat', ten='ngoc-gian', vi=P3(lerp2(A2, B, 0.22), 1.1), co=1.6), dict(loai='loe-diem', vi=P3(lerp2(A2, B, 0.22), 1.1), tu=0.6, mau='trang', co=0.05)], nv={}, may=[dict(t=0, vi=[A2[0] + 0.5, 1.2, A2[1] + 0.9], nhin=P3(lerp2(A2, B, 0.22), 1.1), fov=28)], hk=TOI, am=dict(sfx=[['tach', 0.6, 0.5]]))
shot('s31', dai=5.0, **TRAI, hu=[PK([[0, *P3(lerp2(B, A2, 0.5), 1.8)]], mau=[[0, 'lam']])], nv=dict(bt=BTd(bieucam_co=dict(angry=0.5, happy=0.3))), may=[cam('bt', goc=25, xa=0.8, fov=28)], hk=TOI,
     thoai=[bt(0.4, 'Ồ? Xem ra — ngươi không phải tầng tám. Nhưng dù ngươi có là Trúc Cơ — dưới phi kiếm của ta, cũng đừng hòng chạy thoát.')])
shot('s32', dai=4.6, **TRAI, hu=[VO(), PK([[0, *P3(lerp2(B, A2, 0.5), 1.8)], [1.2, *VO_KIEM], [3.0, *VO_KIEM], [3.6, *P3(lerp2(B, A2, 0.4), 1.8)], [4.6, *P3(lerp2(B, A2, 0.42), 1.8)]], mau=[[0, 'lam'], [2.6, 'den']], run=[[1.2, 3.0]]), dict(loai='loe-diem', vi=VO_KIEM, tu=2.6, mau='tim', co=0.45)],
     nv=dict(bt=BTd(tt(B, HUONG_BA, handR=[-0.1, 1.4, 0.5], fingR='chi'), bieucam_co=dict(angry=0.7))), cham=[[0.6, 3.6, 0.5]], may=[dict(t=0, vi=[VO_KIEM[0] - 1.6, VO_KIEM[1] + 0.3, VO_KIEM[2] + 1.4], nhin=VO_KIEM, fov=40)], hk=TOI, am=dict(sfx=[['huyen-ao', 1.2, 0.6, 1.8], ['keng', 3.0, 0.4]]))
# ĐOẠN E — ĐAN BẢO
KIEM_DEN = P3(lerp2(B, A2, 0.42), 1.8)
shot('s33', dai=6.0, **TRAI, hu=[PK([[0, *KIEM_DEN]], mau=[[0, 'den']])], nv=dict(vl=VL2(khong_chop=True, bieucam_co=dict(angry=0.6))), may=[cam(goc=-20, xa=0.65, fov=26)], hk=TOI,
     thoai=[dan(0.3, 'Đây là trận chiến đầu tiên kể từ khi Vương Lâm tu tiên. Đối phương cùng tu vi — mà pháp bảo quá quỷ dị; đánh chưa bao lâu, cậu đã rơi vào thế dưới, lúc nào cũng có thể mất mạng. Kiếm đã đen — uy lực còn tăng; ngọc giản phòng ngự lấy được từ Chu Bằng — chắc không chống nổi nữa.')])
NP = P3(lerp2(A2, B, 0.2), 1.7)
NPd = lambda **k: dict({'loai': 'ngoc-phu-9', 'vi': NP}, **k)
shot('s34', dai=4.0, **TRAI, hu=[NPd(tu=9), dict(loai='hat-linh', tam=NP, r=0.6, cao=0.6, n=40, mau='vang')],
     nv=dict(vl=VL2(tt(A2, HUONG_AB, t0=0.3, handR=[-0.15, 1.0, 0.1], fingR='palm'))), cham=[[0.6, 3.2, 0.5]], may=[cam(goc=-45, xa=1.6, fov=36)], hk=TOI, am=dict(sfx=[['gam', 0.8, 0.4, 3.0]]))
S[-1]['hu'][0]['tu'] = 0.8
shot('s35', dai=6.0, boicanh='hang', gio='dem', hu=[dict(loai='quang-do', vi=[0.4, 1.6, -1.0], r=0.5, tu=0), dict(loai='ngoc-phu-9', vi=[0.1, 1.0, 0.7], tu=0.6)], nv=dict(vl=dict(ma=VL4, hd=[dict(hd='toa-thien', vi=[-0.2, 0.2], huong=30, p=dict(handR=[-0.1, 0.9, 0.4], fingR='chi'))], cam=CHAU_CO)),
     may=[cam(goc=40, xa=1.6, fov=36)], hk=VA(), thoai=[dan(0.2, 'Ngọc phù này là vật uy lực nhất trong túi trữ vật của Tôn Đại Trụ. Hồi ở tay Tôn, nó chẳng có gì nổi bật. Nhưng theo chỉ dẫn của Tư Đồ Nam, Vương Lâm đã tế luyện thành công — và biết: đây là một đan bảo, mang một đòn của tu sĩ Kết Đan.')])
shot('s36', dai=3.6, **TRAI, hu=[NPd(tu=0.9), dict(loai='phun-khi', nv='vl', den_vi=NP, tu=0.3, den=1.2, mau=[0.6, 0.9, 1.0], day=0.05)], nv=dict(vl=VL2(tt(A2, HUONG_AB, t0=1.2, handR=[-0.1, 1.35, 0.4], handL=[0.1, 1.35, 0.4], fingR='chi', fingL='chi'), bieucam=[[1.6, dict(angry=0.8)]])), may=[cam(goc=-35, xa=1.2, fov=32)], hk=TOI)
shot('s37', dai=3.6, **TRAI, hu=[PK([[0, *KIEM_DEN]], mau=[[0, 'den']]), dict(loai='phun-khi', nv='bt', den_vi=KIEM_DEN, tu=1.2, den=3.2, mau=[1, 0.82, 0.3], day=0.04, xoan=4)], nv=dict(bt=BTd(bieucam=[[0, dict(surprised=0.7)], [0.9, dict(angry=1.0, aa=0.7)]])), may=[cam('bt', goc=-20, xa=0.7, fov=28)], hk=TOI)
LAO = [[0, *KIEM_DEN], [1.2, *P3(MID, 3.2)], [2.2, *P3(lerp2(B, A2, 0.2), 2.4)], [3.2, *LONG]]
shot('s38', dai=4.0, **TRAI, hu=[NPd(tu=-3), PK(LAO + [[4, *LONG]], mau=[[0, 'den']], diem_vang=0)], nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.35, 0.4], handL=[0.1, 1.35, 0.4], fingR='chi', fingL='chi')), bt=BTd()), cham=[[0.6, 3.2, 0.5]], may=MAY_RONG, hk=TOI, am=dict(sfx=[['gio-manh', 0.4, 0.6, 3.4]]))
shot('s39', dai=3.6, **TRAI, hu=[NPd(tu=-3, hang=0.6)], nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.5, 0.5], fingR='chi'))), may=[dict(t=0, vi=[NP[0] - 0.6, NP[1] + 0.3, NP[2] + 2.0], nhin=[NP[0], NP[1] + 0.35, NP[2]], fov=40)], hk=TOI, am=dict(sfx=[['chuong-cao', 0.6, 0.3, 2.4]]))
shot('s40', dai=4.0, **TRAI, hu=[NPd(tu=-3, hang=-2, long=[0.8, *LONG]), PK([[0, *P3(lerp2(B, A2, 0.3), 2.2)], [0.8, *LONG], [4, *LONG]], mau=[[0, 'den']], diem_vang=0, run=[[0.8, 4]])], nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.4, 0.5], fingR='chi')), bt=BTd()), cham=[[0.4, 3.2, 0.5]], may=MAY_TRUC, hk=dict(TOI, loe=[[0.9, 0.2]]), am=dict(sfx=[['tach', 0.9, 0.6, 3.0]]))
LONG_HU = lambda **k: [NPd(tu=-3, hang=-2, long=[-1, *LONG], **k), PK(duong=[[0, LONG[0] - 0.4, LONG[1], LONG[2]], [0.5, LONG[0] + 0.4, LONG[1] + 0.2, LONG[2]], [1.0, LONG[0] - 0.3, LONG[1] - 0.2, LONG[2] + 0.2], [1.5, LONG[0] + 0.3, LONG[1], LONG[2] - 0.2], [2.0, LONG[0] - 0.4, LONG[1] + 0.1, LONG[2]], [2.5, LONG[0] + 0.4, LONG[1], LONG[2]], [3.0, LONG[0], LONG[1], LONG[2]], [9, LONG[0], LONG[1], LONG[2]]], mau=[[0, 'den']], diem_vang=-5)]
shot('s41', dai=4.0, **TRAI, hu=LONG_HU(), nv={}, may=[dict(t=0, vi=[LONG[0] - 1.6, LONG[1] + 0.2, LONG[2] + 1.6], nhin=LONG, fov=44)], hk=dict(TOI, loe=[[0.5, 0.1], [1.5, 0.1], [2.5, 0.1]]), am=dict(sfx=[['keng', 0.5, 0.4], ['keng', 1.5, 0.4], ['keng', 2.5, 0.4]]))
shot('s42', dai=3.6, **TRAI, hu=LONG_HU(), nv=dict(bt=BTd(khong_chop=True, bieucam_co=dict(surprised=1, sad=0.4))), may=[cam('bt', goc=20, xa=0.6, fov=26)], hk=TOI, chu=[dict(text='Đan bảo — pháp bảo do cao thủ Kết Đan chế tạo', kieu='goc', tu=1.2, den=3.4)],
     thoai=[bt(0.4, 'Đây… đây là đan bảo?', to=1.1)])
B2 = [B[0] + 1.0, B[1] + 1.0]
shot('s43', dai=3.0, **TRAI, hu=LONG_HU() + [dict(loai='vat-bay', ten='vo-kiem', duong=[[0.3, *VO_KIEM], [0.8, *P3(lerp2(B, A2, 0.05), 1.3)]], co=1.2)], nv=dict(bt=BTd(tt(B, HUONG_BA, handR=[-0.2, 1.3, 0.6], fingR='palm'), di(B, B2, 0.9, 2.2), bieucam_co=dict(surprised=0.8, sad=0.5))), may=[cam('bt', goc=-35, xa=1.4, fov=34)], hk=TOI)
BT2 = lambda *hd, **k: BTd(*(hd or [dung(B2, HUONG_BA)]), **k)
VO_TAY_BT = [['vo-kiem', 'leftHand', dict(pos=[0, 0, 0.1], scale=1.2)]]
shot('s44', dai=3.0, **TRAI, hu=LONG_HU(), nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.4, 0.5], handL=[0.1, 1.35, 0.4], fingR='chi', fingL='chi'), bieucam=[[0.6, dict(angry=0.6, happy=0.2)]])), may=[cam(goc=-25, xa=0.7, fov=28)], hk=TOI)
shot('s45', dai=3.6, **TRAI, hu=[NPd(tu=-3, hang=-2, long=[-1, *LONG], ban=[0.4, 'bt'])], nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.4, 0.55], fingR='chi')), bt=BT2(cam=VO_TAY_BT)), cham=[[0.4, 2.8, 0.5]], may=MAY_RONG, hk=dict(TOI, va=[[0.4, 0.15]]))
S[-1]['hu'][0]['cham_t'] = [9, 9, 9]   # chưa in lên người trong shot này
PHU_BT = [dict(loai='va-cham', vi=P3(lerp2(B2, A2, 0.25), 1.5 + (i % 2) * 0.3), tu=0.6 + i * 0.9, co=0.5, mau='vang') for i in range(3)]
shot('s46', dai=4.0, **TRAI, hu=PHU_BT + [dict(loai='vat-bay', ten='ngoc-phu', duong=[[0.3 + i * 0.9, *P3(B2, 1.3)], [0.6 + i * 0.9, *P3(lerp2(B2, A2, 0.25), 1.5 + (i % 2) * 0.3)]], co=1.2) for i in range(3)],
     nv=dict(bt=BT2(di(B2, [B2[0] + 1.2, B2[1] + 1.2], 0, 4), tt([B2[0] + 1.2, B2[1] + 1.2], HUONG_BA, t0=0.2, handR=[-0.2, 1.3, 0.55], fingR='palm'), cam=VO_TAY_BT, bieucam_co=dict(surprised=0.8, sad=0.7))), may=MAY_TRUC, hk=dict(TOI, va=[[0.6, 0.15], [1.5, 0.15], [2.4, 0.15]]), am=dict(sfx=[['cop', 0.6, 0.5], ['cop', 1.5, 0.5], ['cop', 2.4, 0.5]]))
B3 = [B2[0] + 1.2, B2[1] + 1.2]
shot('s47', dai=4.0, **TRAI, nv=dict(bt=BTd(dung(B3, HUONG_BA), cam=VO_TAY_BT, khong_chop=True, bieucam_co=dict(sad=1, surprised=0.8))), may=[cam('bt', goc=-20, xa=0.65, fov=26)], hk=TOI, chu=[dict(text='Tức Mặc lão nhân', kieu='goc', tu=1.6, den=3.8)],
     thoai=[bt(0.3, 'Đạo hữu — tại hạ là đệ tử dưới trướng Tức Mặc lão nhân——', to=1.15)])
BAN3 = lambda t0, ht: [NPd(tu=-3, hang=-2, long=[-1, *LONG], ban=[t0, 'bt'], cham_t=ht)]
shot('s48', dai=2.6, **TRAI, hu=BAN3(-0.5, [0.4, 9, 9]), nv=dict(bt=BTd(dung(B3, HUONG_BA), tt(B3, HUONG_BA, t0=0.45, spine=[0.5, 0, 0], head=[0.3, 0, 0]), cam=VO_TAY_BT, bieucam=[[0.45, dict(aa=1, sad=0.8)]])), cham=[[0.4, 2.0, 0.5]], may=[cam('bt', bo='nguc', goc=-25, xa=1.5, fov=34)], hk=dict(TOI, va=[[0.4, 0.2]]))
shot('s49', dai=2.6, **TRAI, hu=BAN3(-2, [-1, 0.2, 9]) + [dict(loai='loe-diem', vi=P3(B3, 1.3), tu=0.1, mau='vang', co=0.3), dict(loai='loe-diem', vi=P3(B3, 1.62), tu=0.2, mau='do', co=0.05)], nv=dict(bt=BTd(tt(B3, HUONG_BA, spine=[0.3, 0, 0]), cam=VO_TAY_BT, khong_chop=True, bieucam_co=dict(sad=1, blink=0.7))), may=[cam('bt', goc=25, xa=1.0, fov=30)], hk=dict(TOI, va=[[0.1, 0.2]]))
shot('s50', dai=3.6, **TRAI, hu=BAN3(-3, [-2, -1, 0.4]) + [dict(loai='vat-bay', ten='vo-kiem', duong=[[0.4, *P3(B3, 1.3)], [1.4, B3[0] - 0.3, 0.05, B3[1] - 0.3], [3.6, B3[0] - 0.3, 0.05, B3[1] - 0.3]], co=1.2, xoay=1.5)], nv=dict(bt=BTd(tt(B3, HUONG_BA, spine=[0.3, 0, 0]))), cham=[[0.4, 2.8, 0.5]], may=MAY_RONG, hk=dict(TOI, rung=[[0.4, 0.4]], loe=[[0.4, 0.3]]), am=dict(sfx=[['no', 0.4, 0.8]]))
# ĐOẠN F — SAU TRẬN
VO_DAT = [dict(loai='vat', ten='vo-kiem', vi=[B3[0] - 0.3, 0.05, B3[1] - 0.3], rot=[0, 0.8, 0])]
shot('s51', dai=3.6, **TRAI, hu=[NPd(tu=-3, hang=-2, long=[-1, *LONG], ve=0.6)] + VO_DAT, nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.4, 0.5], fingR='chi'))), may=[cam(goc=-40, xa=1.6, fov=36)], hk=TOI)
LONG_CHAM = [dict(loai='phi-kiem-la', duong=[[0, LONG[0] - 0.3, LONG[1], LONG[2]], [1.0, LONG[0] + 0.2, LONG[1], LONG[2]], [2.2, LONG[0], LONG[1] - 0.1, LONG[2]], [9, LONG[0], LONG[1] - 0.1, LONG[2]]], mau=[[0, 'den']])]
shot('s52', dai=3.0, **TRAI, hu=[NPd(tu=-3, hang=-2, long=[-1, *LONG])] + LONG_CHAM, nv={}, may=[dict(t=0, vi=[LONG[0] - 1.4, LONG[1] + 0.1, LONG[2] + 1.4], nhin=LONG, fov=42)], hk=TOI)
shot('s53', dai=4.0, **TRAI, hu=[NPd(tu=-3, hang=-2, long=[-1, *LONG], thu=0.8)] + [dict(loai='phi-kiem-la', duong=[[0, LONG[0], LONG[1] - 0.1, LONG[2]], [1.2, LONG[0], LONG[1] - 0.1, LONG[2]], [1.8, LONG[0] + 0.2, 0.05, LONG[2]], [4, LONG[0] + 0.2, 0.05, LONG[2]]], mau=[[0, 'den']])],
     nv={}, may=[dict(t=0, vi=[LONG[0] - 1.5, LONG[1] + 0.2, LONG[2] + 1.8], nhin=[LONG[0] - 0.4, LONG[1], LONG[2] - 0.4], fov=48)], hk=TOI)
shot('s54', dai=5.0, **TRAI, hu=[dict(loai='vat', ten='ngoc-phu', vi=P3(lerp2(A2, B, 0.08), 1.15), co=1.2)], nv=dict(vl=VL2(tt(A2, HUONG_AB, handR=[-0.1, 1.15, 0.4], fingR='cam', head=[0.3, 0, 0]))), may=[cam(goc=-30, xa=0.9, fov=30)], hk=TOI,
     thoai=[dan(0.3, 'Ngọc phù vốn chỉ đánh được một lần. Bốn năm bế quan, theo chỉ dẫn của Tư Đồ Nam, Vương Lâm đã chia một đòn ấy thành chín — uy lực kém trước, nhưng dùng được nhiều lần.')])
shot('s54b', dai=1.4, boicanh='mong-canh', gio='dem', bc=dict(tat=-10, tat_het=True), hu=[dict(loai='ngoc-phu-9', vi=[0, 1.4, 0], tu=0, hang=0.2)], nv={}, may=[dict(t=0, vi=[0, 1.6, 3.4], nhin=[0, 1.7, 0], fov=44)], hk=VA(loc='brightness(1)'))
shot('s55', dai=4.0, **TRAI, hu=LUA, nv=dict(vl=VL2(tt(A2, HUONG_AB, spine=[-0.05, 0, 0]), bieucam=[[0.4, dict(blink=1)], [1.2, dict(relaxed=0.5, sad=0.2)]])), may=[cam(goc=25, xa=0.7, fov=28)], hk=TOI,
     thoai=[dan(0.4, 'Trận ác đấu này — là trận gian nan nhất kể từ khi Vương Lâm tu tiên.')])
KIEM_NHAT = [dict(loai='vat-bay', ten='vo-kiem', duong=[[0.6, B3[0] - 0.3, 0.05, B3[1] - 0.3], [2.0, *P3(lerp2(A2, B, 0.1), 1.2)]], co=1.2), dict(loai='phi-kiem-la', duong=[[0.6, LONG[0] + 0.2, 0.05, LONG[2]], [2.0, *P3(lerp2(A2, B, 0.12), 1.35)], [3.6, *P3(lerp2(A2, B, 0.12), 1.35)]], mau=[[0, 'den'], [2.0, 'luc']], co=0.8)]
shot('s56', dai=3.6, **TRAI, hu=KIEM_NHAT, nv=dict(vl=VL2(tt(A2, HUONG_AB, t0=0.3, handR=[-0.15, 1.3, 0.5], fingR='palm'), tt(A2, HUONG_AB, t0=2.0, handR=[-0.1, 1.15, 0.38], fingR='cam', handL=[0.1, 1.15, 0.38], fingL='cam'))), may=MAY_TRUC, hk=TOI)
TAY_BV = CHAU_CO + [['vo-kiem', 'leftHand', dict(pos=[0, 0, 0.05], scale=1.2)]]
shot('s57', dai=6.0, **TRAI, hu=[dict(loai='loe-diem', vi=P3(A2, 1.2), tu=0.2, mau='do', co=0.08)], nv=dict(vl=VL2(tt(A2, HUONG_AB, handL=[0.1, 1.15, 0.38], fingL='cam', head=[0.3, 0, 0]), cam=TAY_BV, bieucam=[[4.8, dict(relaxed=0.4)]])), may=[cam(bo='nguc', goc=20, xa=0.9, fov=30)], hk=TOI,
     thoai=[tdn(0.2, 'Vương Lâm — vừa rồi không phải lão phu không ra tay. Mà là nguyên anh tinh hoa có hạn, không thể tuỳ ý phí. Hơn nữa — sau này ngươi rốt cuộc phải tự mình lớn lên. Thêm vài trận sinh tử — với ngươi chỉ có lợi, không có hại.')])
VO_TAY = [A2[0] + 0.18, 1.15, A2[1] + 0.35]
shot('s58', dai=5.0, **TRAI, hu=[dict(loai='hat-linh', tam=VO_TAY, r=0.2, cao=0.2, n=10, mau='tim', ) , dict(loai='loe-diem', vi=VO_TAY, tu=3.4, mau='do', co=0.12)], nv=dict(vl=VL2(tt(A2, HUONG_AB, handL=[0.1, 1.15, 0.38], fingL='cam', head=[0.35, 0, 0]), cam=TAY_BV)),
     may=[dict(t=0, vi=[A2[0] + 0.9, 1.4, A2[1] + 0.2], nhin=[A2[0] + 0.15, 1.15, A2[1] + 0.35], fov=30, den=dict(fov=28.2))], hk=dict(TOI, fade_ra=0.5), chu=[dict(text='Tập sau: Khoai nướng', kieu='giua', tu=3.8, den=5.0)],
     thoai=[tdn(0.2, 'Phi kiếm này khá kỳ lạ — tiểu oa nhi kia căn bản chưa phát huy được tác dụng thật của nó. Nhưng so với phi kiếm — bảo vật thật sự, là cái vỏ kiếm kia.')], am=dict(nhac='tram', nhac_to=0.35))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-35', tieu_de='Tiên Nghịch — Tập 35: Tức Mặc lão nhân', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
