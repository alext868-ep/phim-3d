# Sinh shot Tập 8 "Dị biến" (Chương 13–14) theo kich-ban/tap-08.md. Chạy: python shot/tap-08/_viet.py
# Bối cảnh dùng lại tập 7 ('vuon-thuoc', 'hnp-khu', 'trong-nha') + 'rung' (đêm), 'cho-huyen', 'nha-vuong' bc.tho (cổng (8,·,1.5), bàn ăn (0,·,0.6)), 'dau-lang', 'duong-nui' (giông)
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from _chung import ten
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
def di(tu, den, t0, t1, **k): return dict(hd='di', tu=tu, den=den, t0=t0, t1=t1, **k)
def cam(nv, bo='dau', goc=20, xa=1.0, cao=0, fov=34, **k): return dict(t=0, vi=dict(nv=nv, bo=bo, goc=goc, xa=xa, cao=cao), nhin=dict(nv=nv, bo=bo, lech=[0, -0.04, 0]), fov=fov, **k)
def dan(at, text, **k): return dict(vai='dan', at=at, text=text, **k)
def nghi(at, text, vai='vl', nv='vl'): return dict(vai=vai, nv=nv, at=at, text=text, nghi=True)
VL, TH, LUU, TON, CHA, ME = 'vuong-lam-15t-ao-xam', 'truong-ho', 'hoang-thu-lang', 'ton-dai-tru', 'cha', 'me'
C6, NT, TT, NQ1, KH = 'chu-sau', 'ngu-thuc', 'tam-to', 'nu-quyen-1', 'dan-lang-3'
VUON = dict(boicanh='vuon-thuoc', gio='chang-vang', bc=dict(heo=True))
PHONG = lambda gio='dem', **bc: dict(boicanh='trong-nha', gio=gio, bc={'hai_giuong': True, 'cuaSang': '#2a3048', **bc})
HK = dict(boicanh='hnp-khu', gio='dem')
NHA = lambda gio='trua': dict(boicanh='nha-vuong', gio=gio, bc=dict(tho=True))
PHU = lambda tu=0, den=9: dict(loai='phu-chan', nv='vl', tu=tu, den=den)

# ---------- A ----------
shot('s01', dai=3.0, **VUON, nv=dict(ton=dict(ma=TON, hd=[dict(hd='quy', vi=[-3.0, 1.9], huong=0, quy=0.01, p=dict(handR=[-0.05, 0.4, 0.5], fingR='cam'))])), may=[dict(t=0, vi=[-3.6, 0.7, 3.0], nhin=[-3.2, 0.2, 2.4], fov=34)],
     hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)], thoai=[dan(0.2, 'Vương Lâm xin được tiên phù về mừng thọ cha. Cậu vừa đi… cỏ thuốc nơi cậu đứng đã héo khô.')])
shot('s02', dai=2.6, **VUON, may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 8: Dị biến', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ---------- B. trưởng lão tra ----------
shot('s03', dai=4.2, **VUON, nv=dict(ton=dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[-3.2, 0.3], huong=0), dict(hd='ngoi-xom', t0=1.8, vi=[-3.2, 0.3], huong=0, p=dict(handR=[-0.1, 0.75, 0.45], fingR='cam'))], bieucam_co=dict(angry=0.3))), hu=[dict(loai='den-long', vi=[4.5, 2.0, -4.9])],
     may=[cam('ton', goc=40, xa=1.6, cao=0.1, fov=36)], thoai=[nghi(0.4, 'Đất vẫn ẩm… mà cây mất sạch nước. Chiều nay chỉ có đứa ký danh tới… một ký danh sao làm nổi chuyện này?', vai='ton', nv='ton')])
shot('s04', dai=2.2, **VUON, nv=dict(ton=dict(ma=TON, hd=[dict(hd='ngoi-xom', vi=[-3.2, 0.3], huong=0), dung([-3.2, 0.3], 0, 'sau', t0=1.0)], bieucam_co=dict(angry=0.5))), hu=[dict(loai='loe-dau', nv='ton', tu=0.2, mau='vang')] if False else [],
     may=[cam('ton', goc=-20, xa=0.8, fov=30)], thoai=[dict(vai='ton', nv='ton', at=1.2, text='Phải tra cho ra.')])
shot('s05', dai=3.6, **VUON, nv=dict(ton=dict(ma=TON, hd=[dung([-3.2, 0.3], 0, 'sau'), dict(hd='dung-kiem', t0=0.6, duong=[[0.6, -3.2, 0.0, 0.3], [1.6, -3.0, 1.5, 0.0], [3.6, 6, 14, -8]], lech=0)], gio_toc=[[0.5, [1, 2, 0]]])),
     hu=[dict(loai='may-bay', nv='ton', tu=0.6, den=3.6, co=1.2), dict(loai='cuon-gio', tam=[-3.2, 0, 0.3], tu=0.6, den=1.8, r=1.4, cao=1.0), dict(loai='la-bay', n=40, tam=[-3.2, 0.3, 0.3], r=2.5, toc=5)], cham=[[0.6, 1.6, 0.4]],
     may=[dict(t=0, vi=[1.5, 1.2, 6.0], nhin=[-2.5, 1.6, 0], fov=46, den=dict(nhin=[0, 4, -3]))], hk=dict(rung=[[0.6, 0.15]]), am=dict(sfx=[['vut', 0.6, 0.6, 1.8], ['chuong-cao', 0.8, 0.2, 2.0]]))
shot('s06', dai=3.0, boicanh='hnp-khu', gio='dem', nv=dict(ton=dict(ma=TON, hd=[dict(hd='dung-kiem', duong=[[0, 18, 14, -6], [3.0, -5.5, 1.2, 0.8]], lech=0)])), hu=[dict(loai='may-bay', nv='ton', tu=0, den=3.0, co=1.4)],
     may=[dict(t=0, vi=[6, 3, 10], nhin=[4, 6, -2], fov=50, den=dict(nhin=[-4, 2, 0]))])
shot('s07', dai=3.4, **HK, nv=dict(ton=dict(ma=TON, hd=[dung([-4.5, 0.8], -60, 'sau')], bieucam_co=dict(angry=0.9, aa=0.6))), hu=[dict(loai='may-bay', nv='ton', tu=0, den=0.8, co=1.2), dict(loai='bui-no', vi=[-4.5, 0, 0.8], tu=0.0, co=1.2), dict(loai='song-khi', vi=[-4.5, 1.6, 0.8], tu=0.5)],
     may=[dict(t=0, vi=[-1.2, 1.0, 4.0], nhin=[-4.8, 1.6, 0.2], fov=42)], hk=dict(rung=[[0.5, 0.35]], va=[[0.5, 0.4]]), thoai=[dict(vai='ton', nv='ton', at=0.5, to=1.3, text='Ai quản nơi này?!')], am=dict(sfx=[['trong', 0.5, 0.8], ['no', 0.55, 0.3]]))
shot('s08', dai=3.0, **HK, nv=dict(luu=dict(ma=LUU, hd=[di([-6.0, -2.4], [-5.6, -0.6], 0, 0.9, chuky=0.6), dict(hd='quy', t0=0.9, vi=[-5.6, -0.6], huong=120, quy=0.2, lay=1.2, giu=0.3)], bieucam_co=dict(surprised=0.8, sad=0.5))),
     may=[dict(t=0, vi=[-3.6, 1.2, 1.6], nhin=[-5.8, 0.8, -1.0], fov=40)], am=dict(sfx=[['go', 0.0, 0.4], ['cop', 1.4, 0.3], ['cop', 1.9, 0.3], ['cop', 2.4, 0.3]]))
shot('s09', dai=3.2, **HK, nv=dict(ton=dict(ma=TON, hd=[dung([-4.5, 0.8], -60, 'sau')], nhin=[[0, 'nv:luu']], bieucam_co=dict(angry=0.4)), luu=dict(ma=LUU, hd=[dict(hd='quy', vi=[-5.6, -0.6], huong=120, quy=0.01, cat=True, p=dict(spine=[0.5, 0, 0]))])),
     may=[dict(t=0, vi=[-6.6, 0.6, -1.4], nhin=[-4.6, 1.6, 0.8], fov=38)], thoai=[dict(vai='ton', nv='ton', at=0.3, text='Chỗ ngươi có đăng ký đứa tên Vương Lâm không?')])
shot('s10', dai=4.6, **HK, nv=dict(luu=dict(ma=LUU, hd=[dict(hd='quy', vi=[-5.6, -0.6], huong=120, quy=0.01, cat=True, p=dict(spine=[0.2, 0, 0], handL=[0.05, 1.05, 0.25], handR=[-0.05, 1.05, 0.25], fingL='palm', fingR='palm'))], nhin=[[0, [-4.5, 1.7, 0.8]]], bieucam=[[0, dict(surprised=1)], [1.2, dict(happy=0.6, sad=0.3)]])),
     may=[cam('luu', goc=20, xa=0.8, fov=30)], thoai=[dict(vai='luu', nv='luu', at=0.4, text='Đệ… đệ tử… có… có đăng ký Vương sư đệ ạ! Vương sư đệ chăm chỉ hiếu học, việc gì cũng làm cẩn thận… đệ tử trong lòng vẫn coi đệ ấy là tấm gương… là mẫu mực…')])
shot('s11', dai=5.6, **HK, nv=dict(ton=dict(ma=TON, hd=[dung([-4.5, 0.8], -60, 'sau', p=dict(head=[-0.15, 0, 0]))], bieucam_co=dict(happy=0.5, angry=0.2))), may=[cam('ton', goc=-15, xa=1.1, cao=-0.15, fov=32)],
     thoai=[dan(0.2, 'Đối phương càng run sợ — càng chứng tỏ kính sợ lão. Thật ra trưởng lão ở Hằng Nhạc chẳng đáng giá gì: mọi đệ tử nhị đại, với ký danh đều là trưởng lão; nội môn phần lớn gọi là sư thúc. Tôn trưởng lão thực lực hạng bét, đến đệ tử tam đại cũng coi thường — nên mới bị giao việc xét phép về nhà của ký danh. Bị sợ hãi thế này — lão khoái lắm.')])
shot('s12', dai=3.0, **HK, nv=dict(ton=dict(ma=TON, hd=[dung([-4.5, 0.8], -60, 'sau'), dict(hd='dung-kiem', t0=1.8, duong=[[1.8, -4.5, 0, 0.8], [3.0, 8, 6, 2]], lech=0)], an=[[2.3, True]]),
     luu=dict(ma=LUU, hd=[dict(hd='quy', vi=[-5.6, -0.6], huong=120, quy=0.01, cat=True), dict(hd='ngoi-bet', t0=1.9, vi=[-5.7, -0.8], huong=120)], gio_toc=[[1.8, [3, 0.5, 0]]])),
     hu=[dict(loai='truong-hong', a=[-4.5, 1.2, 0.8], b=[12, 8, 2], tu=1.8, den=2.6, co=0.7)], may=[dict(t=0, vi=[-2.6, 1.3, 3.2], nhin=[-5.0, 1.0, 0], fov=42)],
     thoai=[dict(vai='ton', nv='ton', at=0.2, text='Vương Lâm ở viện nào?'), dict(vai='luu', nv='luu', text='Ở… ở Thổ tự phó viện góc bắc…')], am=dict(sfx=[['vut', 1.8, 0.5, 0.8]]))
shot('s13', dai=3.6, **HK, nv=dict(luu=dict(ma=LUU, hd=[dict(hd='ngoi-bet', vi=[-5.7, -0.8], huong=120, p=dict(handR=[-0.1, 1.3, 0.25], fingR='palm'))], bieucam_co=dict(sad=0.7, surprised=0.3))),
     may=[cam('luu', goc=25, xa=1.1, fov=32)], thoai=[nghi(0.3, 'Trưởng lão đích thân hỏi một đứa phế vật… Nó có chống lưng! Chết ta rồi… Từ nay gặp nó, phải hầu như hầu ông nội!', vai='luu', nv='luu')])
shot('s14', dai=4.2, **PHONG(), nv=dict(ton=dict(ma=TON, hd=[dung([0.2, 1.4], 0, 'sau')], bieucam_co=dict(blink=0.8)), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48)])),
     hu=[dict(loai='than-thuc', vi=[0.2, 0, 1.4], tu=0.5, r=4)], may=[dict(t=0, vi=[-0.6, 1.5, 2.6], nhin=[0.4, 0.9, -0.6], fov=46)], am=dict(sfx=[['huyen-ao', 0.5, 0.3, 1.8]]))
shot('s15', dai=2.8, **PHONG(), nv=dict(ton=dict(ma=TON, hd=[dung([0.2, 1.4], 0, 'sau'), dung([0.2, 1.4], 180, 'sau', t0=1.6, tu_huong=0)], an=[[2.3, True]], bieucam_co=dict(angry=0.3))), hu=[dict(loai='vet-sang', a=[0.2, 1.2, 1.4], b=[0.6, 1.4, 4], tu=2.2, den=2.6)],
     may=[cam('ton', goc=-25, xa=0.9, fov=30)], thoai=[dict(vai='ton', nv='ton', at=0.2, text='Đi nhanh thật. Đợi nó về — tra cũng chưa muộn.')])
# ---------- C. chạy bằng tiên phù ----------
RUNG = dict(boicanh='rung', gio='dem')
shot('s16', dai=3.6, **RUNG, nv=dict(vl=dict(ma=VL, hd=[dict(hd='ngoi-xom', vi=[0, 1.0], huong=-90, p=dict(handR=[-0.12, 0.35, 0.3], fingR='palm')), dung([0, 1.0], -90, t0=2.4)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]])),
     may=[dict(t=0, vi=[1.6, 0.6, 2.6], nhin=[0, 0.5, 1.0], fov=40)], am=dict(sfx=[['cop', 1.6, 0.3]], nen=[['de', 0.12]]))
shot('s17', dai=3.4, **RUNG, nv=dict(vl=dict(ma=VL, hd=[dung([0, 1.0], -90)])), hu=[PHU(0.8, 3.4), dict(loai='loe-diem', vi=[0.05, 0.3, 1.0], tu=0.4, mau='vang', co=0.4)], cham=[[0.8, 2.4, 0.4]],
     may=[dict(t=0, vi=[0.6, 0.35, 1.9], nhin=[0, 0.25, 1.0], fov=34)], am=dict(sfx=[['chuong-cao', 0.5, 0.25, 2.0], ['vut', 0.9, 0.3, 1.2]]))
shot('s18', dai=2.4, **RUNG, nv=dict(vl=dict(ma=VL, hd=[dung([0, 1.0], -90, p=dict(head=[0.35, 0, 0]))], bieucam=[[0, dict(surprised=0.6)], [1.0, dict(happy=0.9)]])), hu=[PHU()], may=[cam('vl', goc=20, xa=0.75, cao=-0.15, fov=30)],
     thoai=[nghi(0.8, 'Đây là… tiên thuật!')])
shot('s19', dai=2.6, **RUNG, nv=dict(vl=dict(ma=VL, hd=[dung([2, 1.0], -90), di([2, 1.0], [-12, 1.2], 0.6, 1.4, chuky=0.35)])), hu=[PHU(), dict(loai='la-bay', n=40, tam=[0, 0.3, 1], r=2.5, toc=5)],
     may=[dict(t=0, vi=[2.5, 1.0, 4.0], nhin=[1.5, 0.8, 1.0], fov=44, den=dict(nhin=[-8, 0.8, 1.0]))], hk=dict(tan_anh=[[0.6, 1.6]], toc=[0.6, 1.6, 0.5, 0.5]), am=dict(sfx=[['vut-nhanh', 0.6, 0.6, 0.5]]))
shot('s20', dai=3.4, **RUNG, nv=dict(vl=dict(ma=VL, hd=[di([12, -3], [-12, 3], 0, 3.4, chuky=0.35)])), hu=[PHU(), dict(loai='la-bay', n=60, tam=[0, 1.5, 0], r=6, toc=3)],
     may=[dict(t=0, vi=[0, 2.2, 8], nhin=[0, 1.0, 0], fov=52)], hk=dict(tan_anh=[[0, 3.4]]), am=dict(sfx=[['vut-nhanh', 0.8, 0.5, 0.5], ['vut-nhanh', 1.9, 0.5, 0.5]]))
SOI = [dict(loai='thu', ten='soi', vi=[x, 0, z], huong=h, lich=[[0, 'rinh', {}], [1.2, 'chay', dict(toc=1.2)]], duong=[[0, x, 0, z], [1.2, x, 0, z], [3.2, x + dx, 0, z + dz]]) for x, z, h, dx, dz in [(-1.5, -0.8, 90, -3, -4), (-0.8, -1.4, 80, 2, -5), (0.6, -1.0, 100, 4, -4), (-2.2, -1.6, 60, -5, -3)]]
shot('s21', dai=3.2, **RUNG, nv=dict(vl=dict(ma=VL, hd=[di([10, 0.8], [-10, 0.8], 0.6, 1.6, chuky=0.35)])), hu=SOI + [PHU()], may=[dict(t=0, vi=[0, 2.4, 2.2], nhin=[-0.6, 0.3, -1.2], fov=48)], hk=dict(tan_anh=[[0.8, 1.5]]),
     thoai=[dan(1.6, 'Thú rừng thấy ánh sáng trắng — con nào cũng tránh xa.')], am=dict(sfx=[['vut-nhanh', 1.0, 0.5, 0.5]]))
shot('s22', dai=3.0, **RUNG, nv=dict(vl=dict(ma=VL, hd=[di([20, 1.0], [-20, 1.0], 0, 3.0, chuky=0.33)], gio_toc=[3, 0.3, 0], bieucam_co=dict(happy=0.7))), hu=[PHU()],
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-60, xa=1.4, cao=0.1), nhin=dict(nv='vl', bo='dau'), fov=36)], hk=dict(toc=[0, 3.0, 0.5, 0.5]), am=dict(sfx=[['gio-manh', 0, 0.4, 3.0]], nhac='lang', nhac_to=0.4))
shot('s23', dai=3.4, boicanh='dau-lang', gio='chang-vang', nv=dict(vl=dict(ma=VL, hd=[di([-2, -14], [0, -8], 0, 0.5, chuky=0.35), dung([0, -8], 180, t0=0.5), dung([0, -8], 180, t0=1.8, p=dict(handR=[-0.05, 1.5, 0.15], fingR='cam', head=[-0.25, 0, 0]))], cam=[['ho-lo', 'rightHand', dict(pos=[0, 0.02, 0.02])]])),
     hu=[PHU(0, 1.6), dict(loai='bui-no', vi=[0, 0, -8], tu=0.5, co=0.8)], may=[dict(t=0, vi=[2.5, 1.3, -11], nhin=[0, 1.0, -7], fov=42)], thoai=[dan(1.6, 'Một đêm đã ra khỏi rừng núi.')])
CHO = dict(boicanh='cho-huyen', gio='sang')
shot('s24', dai=4.4, **CHO, nv=dict(vl=dict(ma=VL, hd=[di([-8, 0.3], [-5.0, 1.4], 0, 1.6), dung([-5.0, 1.4], 20, 'trao', t0=1.6), di([-5.0, 1.4], [0, 0.6], 3.0, 4.4)], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]])),
     may=[dict(t=0, vi=[-2, 1.6, -2.4], nhin=[-5, 1.1, 1.2], fov=46)], am=dict(nen=[['dam-dong', 0.3]]))
# ---------- D. về làng ----------
KHACH = dict(c6=dict(ma=C6, hd=[dung([10.2, 0.6], -100, 'chen')], cam=[['chen', 'rightHand']]), nt=dict(ma=NT, hd=[dung([10.6, 1.6], -100, 'chap')]), tt=dict(ma=TT, hd=[dung([10.4, 2.6], -110, 'cam')], cam=[['gay', 'rightHand']]),
             nq=dict(ma=NQ1, hd=[dung([11.2, 0.2], -100)], cam=[['quat', 'rightHand']]), kh=dict(ma=KH, hd=[dung([11.4, 2.2], -100, 'khoanh')]))
shot('s25', dai=4.0, **NHA(), nv={k: v for k, v in KHACH.items() if k in ('kh', 'c6')}, may=[dict(t=0, vi=[12.5, 1.7, -1.6], nhin=[8.2, 2.0, 1.5], fov=46)], chu=[dict(text='Làng cũ — ngày mừng thọ cha Vương Lâm', kieu='goc', tu=0.3, den=4.0)],
     hu=[dict(loai='xe-ngua', duong=[[0, 13, 5, -90], [4, 13, 5, -90]])], am=dict(sfx=[['trong', 0.3, 0.4]], nen=[['dam-dong', 0.25]]))
shot('s26', dai=2.0, **NHA(), nv=dict(vl=dict(ma=VL, hd=[di([24, 1.5], [9.6, 1.5], 0, 0.5, chuky=0.35), dung([9.6, 1.5], -90, t0=0.5)], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]])), hu=[PHU(0, 0.6), dict(loai='bui-no', vi=[9.6, 0, 1.5], tu=0.5, co=1.0)],
     may=[dict(t=0, vi=[12, 1.3, 5.5], nhin=[9.6, 1.0, 1.5], fov=44)], hk=dict(va=[[0.5, 0.4]], tan_anh=[[0, 0.5]]), am=dict(sfx=[['vut-nhanh', 0.0, 0.5, 0.5]]))
shot('s27', dai=3.4, **NHA(), nv={**{k: dict(v, bieucam=[[0, dict(surprised=1, aa=0.6)], [1.2, dict(happy=0.8)]], nhin=[[0, 'nv:vl']]) for k, v in KHACH.items()}, 'vl': dict(ma=VL, hd=[dung([9.6, 1.5], -90)])},
     may=[dict(t=0, vi=[8.4, 1.6, -1.4], nhin=[10.8, 1.3, 1.4], fov=44)], am=dict(sfx=[['cuoi-xa', 1.2, 0.5, 2.0]]))
shot('s27b', dai=4.6, **NHA(), nv=dict(c6={**KHACH['c6'], 'hd': [dung([10.2, 0.6], -100, 'chen'), dict(hd='tu-the', t0=0.4, vi=[10.0, 0.7], huong=-100, p=dict(handL=[0.35, 1.35, 0.35], fingL='chi'))], 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(happy=1, aa=0.3)},
     kh={**KHACH['kh'], 'nhin': [[0, 'nv:vl']], 'bieucam': [[2.4, dict(happy=0.8)]]}, vl=dict(ma=VL, hd=[dung([9.6, 1.5], -90)])), may=[dict(t=0, vi=[8.7, 1.55, -0.9], nhin=[10.7, 1.4, 1.2], fov=38)],
     thoai=[dict(vai='bc', nv='c6', at=0.3, text='Nhị ca! Vương Lâm về rồi kìa! Nhìn thằng bé xem — nhất biểu nhân tài, trông là biết cốt cách tiên nhân!'), dict(vai='dl2', nv='kh', text='Chứ sao! Hồi đó tiên nhân nhìn nhầm, về sau chẳng phải hối hận rồi nhận nó làm đệ tử đấy thôi! Vương gia ta sau này trông cả vào ba đứa nó đấy!')])
shot('s28', dai=4.8, **NHA(), nv=dict(tt={**KHACH['tt'], 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(happy=0.9, blink=0.5)}, vl=dict(ma=VL, hd=[dung([9.6, 1.5], -90)])), may=[cam('tt', goc=-30, xa=1.2, fov=34)],
     thoai=[dict(vai='gia', nv='tt', at=0.3, text='Là ta già mắt kém, không nhìn ra đứa cháu này! Giờ nhìn lại — Vương Lâm nó thua Vương Trác, Vương Hạo chỗ nào? Rõ là rồng giữa loài người! Tốt, tốt, tốt!')])
shot('s29', dai=4.0, **NHA(), nv=dict(nt={**KHACH['nt'], 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(happy=0.6, sad=0.3)}, c6={**KHACH['c6'], 'nhin': [[0, 'nv:vl']], 'bieucam_co': dict(happy=0.9)}, vl=dict(ma=VL, hd=[dung([9.6, 1.5], -90)])),
     may=[dict(t=0, vi=[8.6, 1.5, -0.4], nhin=[10.4, 1.4, 1.1], fov=38)], thoai=[dict(vai='gia', nv='nt', at=0.2, text='Thằng bé từ nhỏ đã thông minh, ta nói mãi là nó sẽ được tiên nhân nhận — lần trước chỉ là sơ suất! Vương Lâm à, đừng oán ngũ thúc nhé, ngũ thúc xin lỗi cháu.'), dict(vai='bc', nv='c6', text='Tiên nhân còn nhìn nhầm nữa là phàm nhân!')])
shot('s30', dai=2.6, **NHA(), nv=dict(vl=dict(ma=VL, hd=[dung([9.6, 1.5], 80)], nhin=[[0, 'nv:c6'], [0.9, 'nv:nt'], [1.7, 'nv:tt']], bieucam_co=dict(happy=0.15, angry=0.3)), **KHACH), may=[cam('vl', goc=-30, xa=0.8, fov=30)], thoai=[nghi(1.6, 'Hừ.')])
shot('s31', dai=4.2, **NHA(), nv=dict(cha=dict(ma=CHA, hd=[di([6.0, 1.0], [9.0, 1.5], 0, 1.2), dict(hd='tu-the', t0=1.2, vi=[9.0, 1.5], huong=90, p=dict(handR=[-0.05, 1.0, 0.4], handL=[0.05, 1.0, 0.4], fingL='cam', fingR='cam'))], nhin=[[1.2, 'nv:vl']], bieucam_co=dict(happy=0.9)), vl=dict(ma=VL, hd=[dung([9.7, 1.5], -90)])),
     may=[dict(t=0, vi=[9.4, 1.55, -0.6], nhin=[9.3, 1.4, 1.5], fov=38)], thoai=[dict(vai='cha', nv='cha', at=1.3, text='Thiết Trụ! Sao con lại về? Cha dặn rồi — cứ yên tâm ở trong phái, đừng nhớ nhà!')])
shot('s32', dai=3.4, **NHA(), nv=dict(vl=dict(ma=VL, hd=[dung([9.7, 1.5], -90)], nhin=[[0, 'nv:cha']], bieucam_co=dict(happy=0.6)), cha=dict(ma=CHA, hd=[dung([9.0, 1.5], 90)])), may=[cam('vl', goc=-30, xa=0.85, fov=30)],
     thoai=[dict(vai='vl', nv='vl', at=0.3, text='Cha yên tâm. Mỗi năm đệ tử được về thăm nhà ba lần. Mừng thọ cha xong, con về ngay.')])
shot('s33', dai=3.6, **NHA(), nv=dict(cha=dict(ma=CHA, hd=[dung([9.0, 1.5], 90), di([9.0, 1.5], [6.0, 1.0], 1.4, 3.6)], nhin=[[0, 'nv:tt']], bieucam_co=dict(happy=1)), vl=dict(ma=VL, hd=[dung([9.7, 1.5], -90), di([9.7, 1.5], [6.8, 1.6], 1.6, 3.6)]), tt=KHACH['tt'], nt=KHACH['nt']),
     may=[dict(t=0, vi=[7.0, 1.5, 4.6], nhin=[8.5, 1.2, 1.4], fov=44)], thoai=[dict(vai='cha', nv='cha', at=1.5, to=1.2, text='Mẹ nó ơi! Xem ai về này!')])
shot('s34', dai=3.8, **NHA(), nv=dict(me=dict(ma=ME, hd=[di([0.2, 1.4], [4.6, 1.2], 0.4, 1.8, chuky=0.6), dict(hd='tu-the', t0=1.8, vi=[4.6, 1.2], huong=90, p=dict(handR=[-0.1, 1.0, 0.4], handL=[0.1, 1.0, 0.4], fingL='cam', fingR='cam'))], nhin=[[1.8, 'nv:vl']], bieucam_co=dict(happy=0.8, sad=0.3)),
     vl=dict(ma=VL, hd=[dung([5.3, 1.3], -90, 'trao')]), nq=dict(ma='nu-quyen-2', hd=[ngoi([-0.6, 0.45, 1.6], 90)])), may=[dict(t=0, vi=[4.4, 1.5, 4.4], nhin=[4.0, 1.2, 1.2], fov=42)],
     thoai=[dict(vai='me', nv='me', at=1.9, text='Thiết Trụ! Con gầy đi rồi… ăn có no không? Ở đó có ai bắt nạt con không?')])
shot('s35', dai=3.4, **NHA(), nv=dict(vl=dict(ma=VL, hd=[dung([5.3, 1.3], -90)], nhin=[[0, 'nv:me']], bieucam=[[0.3, dict(sad=0.4)], [1.2, dict(happy=0.6)]], gat=[[1.2, -0.1], [1.6, 0.1]]), me=dict(ma=ME, hd=[dung([4.6, 1.2], 90)])),
     may=[cam('vl', goc=-30, xa=0.85, fov=30)], thoai=[nghi(0.6, 'Một tháng nay toàn lời khinh rẻ… về tới nhà mới thấy ấm.')])
BAN = [dict(loai='ban-tron', vi=[[0, 0.6], [-3.0, 3.0], [3.0, 3.2]])]
shot('s36', dai=4.6, **NHA('chieu'), hu=BAN, nv=dict(c6=dict(ma=C6, hd=[dung([0.9, 1.5], -120, 'chen')], cam=[['chen', 'rightHand']], nhin=[[0, 'nv:cha']], bieucam_co=dict(happy=0.5, sad=0.3)), cha=dict(ma=CHA, hd=[ngoi([-0.9, 0.45, 0.6], 90, 'tau')], cam=[['tau', 'rightHand']]),
     vl=dict(ma=VL, hd=[ngoi([-0.5, 0.45, -0.3], 30)])), hu_=None, may=[dict(t=0, vi=[2.6, 1.6, 3.6], nhin=[0, 1.1, 0.6], fov=40)],
     thoai=[dict(vai='bc', nv='c6', at=0.3, text='Nhị ca, hồi đó đệ mù mắt, nói mấy câu khó nghe, huynh đừng để bụng! Đệ là người miệng dao lòng đậu phụ, cũng chỉ muốn tốt cho Vương Lâm thôi mà!')])
S[-1].pop('hu_')
shot('s37', dai=3.6, **NHA('chieu'), hu=BAN, nv=dict(nq=dict(ma=NQ1, hd=[ngoi([-3.0, 0.45, 2.1], 0, 'dui', p=dict(handR=[-0.2, 1.1, 0.3], fingR='palm'))], cam=[['quat', 'rightHand']], nhin=[[0, 'nv:me']], bieucam_co=dict(happy=0.8)),
     me=dict(ma=ME, hd=[ngoi([-2.2, 0.45, 2.6], -60)], nhin=[[0, 'nv:nq']], bieucam_co=dict(happy=0.3, sad=0.3))), may=[dict(t=0, vi=[-1.0, 1.4, 4.6], nhin=[-2.6, 1.0, 2.4], fov=40)],
     thoai=[dict(vai='dl1', nv='nq', at=0.2, text='Nhị tẩu, con gái em nghe nói em chưa hứa gả nó cho ai là giận em ngay — nó một mực đòi lấy Thiết Trụ! Chuyện hai nhà mình, định luôn nhé?')])
shot('s38', dai=4.2, **NHA('chieu'), hu=BAN, nv=dict(kh=dict(ma=KH, hd=[ngoi([3.0, 0.45, 2.1], 0), dict(hd='tu-the', t0=0.6, vi=[3.0, 2.0], huong=-30, p=dict(handR=[-0.2, 1.6, 0.3], fingR='cam'))], cam=[['chen', 'rightHand']], bieucam_co=dict(angry=0.4, happy=0.5)),
     k2=dict(ma='dan-lang-1', mau=[0.4, 0.5, 0.6], hd=[ngoi([3.8, 0.45, 3.2], -90, 'chen')], cam=[['chen', 'rightHand']], bieucam_co=dict(happy=0.6))), may=[dict(t=0, vi=[1.0, 1.5, 5.6], nhin=[3.2, 1.2, 2.6], fov=40)], hk=dict(rung=[[0.6, 0.08]]),
     thoai=[dict(vai='dl2', nv='kh', at=0.7, text='Chuyện gia sản năm xưa của nhị ca — thiệt thòi quá! Anh em ta hợp sức, đòi lại phần cho nhị ca!'), dict(vai='kd', nv='k2', text='Phải! Phải!')], am=dict(sfx=[['go-duc', 0.6, 0.4]]))
shot('s39', dai=3.0, **NHA('chieu'), hu=BAN, nv=dict(cha=dict(ma=CHA, hd=[ngoi([-0.9, 0.45, 0.6], 90, 'tau')], cam=[['tau', 'rightHand']], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.5)), vl=dict(ma=VL, hd=[ngoi([-0.5, 0.45, -0.3], 30)])),
     may=[cam('cha', goc=-30, xa=0.9, fov=30)], thoai=[nghi(0.3, 'Cha hiểu họ hàng rồi. Giờ cha chẳng cần gia sản nữa… chỉ mong con ngày một tốt.', vai='cha', nv='cha')])
shot('s40', dai=4.0, **NHA('hoang-hon'), nv=dict(vl=dict(ma=VL, hd=[dung([3.4, -1.2], 60)], nhin=[[0, [4.8, 0.3, -1.8]]]), k1=dict(ma=KH, hd=[di([6, 1.2], [12, 1.5], 0, 4.0)]), k2=dict(ma=NQ1, hd=[di([5, 2.2], [11, 2.6], 0.5, 4.0)])),
     may=[dict(t=0, vi=[1.0, 1.6, 2.6], nhin=[4.5, 0.6, -1.6], fov=44)], thoai=[nghi(0.4, "Sách vẫn nói 'một người đắc đạo, gà chó lên trời'. Giờ ta mới hiểu.")])
# ---------- E. lời nói dối đầu tiên ----------
BUONG = dict(boicanh='trong-nha', gio='dem', bc=dict(cuaSang='#2a3048'), hu=[dict(loai='ban', vi=[0.3, 0, 0.4], w=1.2, d=0.8, h=0.72)])
GIA = dict(cha=dict(ma=CHA, hd=[ngoi([-0.5, 0.45, 0.4], 90)]), me=dict(ma=ME, hd=[ngoi([0.3, 0.45, -0.3], 0)]), vl=dict(ma=VL, hd=[ngoi([1.1, 0.45, 0.4], -90)]))
shot('s41', dai=4.4, **BUONG, nv={**GIA, 'cha': dict(GIA['cha'], hd=[ngoi([-0.5, 0.45, 0.4], 90, p=dict(spine=[0.3, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6)), 'me': dict(GIA['me'], hd=[ngoi([0.3, 0.45, -0.3], 0, p=dict(spine=[0.3, 0, 0]))], nhin=[[0, 'nv:vl']], bieucam_co=dict(happy=0.6))},
     may=[dict(t=0, vi=[0.3, 1.4, 2.4], nhin=[0.3, 1.0, 0.2], fov=42)], thoai=[dict(vai='me', nv='me', at=0.3, text='Kể cho cha mẹ nghe đi — ở trong phái con sống thế nào?')])
shot('s42', dai=3.2, **BUONG, nv={**GIA, 'vl': dict(GIA['vl'], nhin=[[0, [0.3, 0.75, 0.4]], [0.8, 'nv:me']], bieucam=[[0, dict(sad=0.3)], [1.0, dict(happy=0.6)]])}, may=[cam('vl', goc=-25, xa=0.85, fov=30)], thoai=[dan(0.5, 'Lần đầu tiên trong đời… Vương Lâm nói dối cha mẹ.')])
shot('s43', dai=4.6, **BUONG, nv={'cha': dict(GIA['cha'], bieucam_co=dict(happy=1)), 'me': dict(GIA['me'], hd=[ngoi([0.3, 0.45, -0.3], 0, p=dict(handR=[-0.05, 1.35, 0.15], fingR='cam'))], bieucam_co=dict(happy=0.8, sad=0.2)), 'vl': dict(GIA['vl'], hd=[ngoi([1.1, 0.45, 0.4], -90, p=dict(handR=[-0.12, 0.5, 0.2], fingR='fist'))], bieucam_co=dict(happy=0.5))},
     may=[dict(t=0, vi=[0.3, 1.4, 2.4], nhin=[0.3, 1.0, 0.2], fov=42)], thoai=[dict(vai='vl', nv='vl', at=0.2, text='Trong phái ai cũng quý con lắm. Sư huynh chỉ con tu luyện, có phòng riêng, ngày ba bữa no đủ… Trưởng lão còn gọi con tới tận nơi hỏi han đấy ạ.')], am=dict(sfx=[['cuoi-xa', 3.0, 0.3, 1.5]]))
shot('s44', dai=3.6, **BUONG, nv={'vl': dict(GIA['vl'], bieucam_co=dict(happy=0.3, sad=0.4))}, may=[cam('vl', goc=-15, xa=0.7, fov=28)], thoai=[nghi(0.3, 'Cả đời cha mẹ chưa từng vui thế này. Gánh nước, bị khinh, bị chửi… chẳng qua mười năm — ta nhịn!')])
shot('s45', dai=3.8, **BUONG, nv={'me': dict(GIA['me'], hd=[ngoi([0.3, 0.45, -0.3], 0, p=dict(handL=[0.08, 0.95, 0.35], handR=[-0.05, 0.98, 0.32], fingL='cam', fingR='cam', spine=[0.35, 0, 0]))], cam=[['ao-xam', 'leftHand', dict(pos=[0.05, 0.02, 0.1])]])},
     may=[cam('me', bo='tayT', goc=0, xa=0.55, cao=0.2, fov=32)], thoai=[dan(0.3, 'Cậu nhờ mẹ khâu một túi nhỏ trong áo.')])
shot('s46', dai=4.4, boicanh='dau-lang', gio='sang', nv=dict(vl=dict(ma=VL, hd=[dung([1.5, 0], -90, 'chap', cui=0.4), dung([1.5, 0], 180, t0=1.6, tu_huong=-90), di([1.5, 0], [1.2, -14], 2.6, 3.4, chuky=0.35)], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, 0.1, 0.0])]]),
     cha=dict(ma=CHA, hd=[dung([-1.0, 0.2], 90)]), me=dict(ma=ME, hd=[dung([-1.0, 1.0], 90, 'lau-mat')])), hu=[PHU(2.2, 4.4)], may=[dict(t=0, vi=[0.2, 1.5, 5.2], nhin=[0.5, 1.2, 0], fov=44)], chu=[dict(text='Ngày thứ ba', kieu='goc', tu=0.3, den=4.4)],
     hk=dict(tan_anh=[[2.6, 3.4]]), am=dict(sfx=[['vut-nhanh', 2.6, 0.5, 0.5], ['cuoi-xa', 2.8, 0.3, 1.6]]))
# ---------- F. dị biến ----------
shot('s47', dai=3.4, boicanh='duong-nui', gio='may-xam', nv=dict(vl=dict(ma=VL, hd=[di([-14, 0.1], [14, 0.1], 0, 3.4, chuky=0.35)])), hu=[PHU(), dict(loai='la-bay', n=50, tam=[0, 2, 0], r=8, toc=4)], may=[dict(t=0, vi=[0, 2.0, 8], nhin=[0, 2.0, 0], fov=50)],
     hk=dict(loc='brightness(0.7) saturate(0.6)', loe=[[1.6, 0.8]]), am=dict(sfx=[['trong', 1.6, 0.9], ['no', 1.7, 0.3]], nen=[['gio', 0.3]]))
PH = PHONG('dem')
shot('s48', dai=4.2, **PH, nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.8], 90, 'dui', p=dict(handR=[-0.05, 1.15, 0.3], handL=[0.05, 1.15, 0.32], fingR='cam', fingL='sword'))], nhin=[[0, 'nv:vl:tayP']], bieucam=[[2.4, dict(surprised=0.6)]]), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48)])),
     hu=[dict(loai='vat', ten='hat-chau-6', vi=[-0.75, 1.1, -0.55])], may=[cam('vl', bo='tayP', goc=30, xa=0.55, cao=0.1, fov=30)], thoai=[dict(vai='vl', nv='vl', at=2.6, text='Lần trước… năm đám. Sao giờ thành sáu?')])
S[-1]['hu'] = []; S[-1]['nv']['vl']['cam'] = [['hat-chau-6', 'rightHand', dict(pos=[0, 0.03, 0.02])]]
shot('s49', dai=3.0, **PH, nv=dict(vl=dict(ma=VL, hd=[ngoi([-0.9, 0.48, -0.8], 90), dict(hd='nam', t0=1.4, vi=[-0.9, -0.3], huong=180, cao=0.48)]), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48)])),
     may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)], hk=dict(loe=[[1.8, 0.6]]), am=dict(sfx=[['trong', 1.8, 0.5]], nen=[['gio', 0.25]]))
DONG = dict(hk=dict(loe=[[0.3, 0.7], [1.6, 0.5], [2.8, 0.8]], loc='saturate(0.7)'), am=dict(sfx=[['trong', 0.3, 0.6], ['trong', 2.8, 0.7]], nen=[['gio', 0.35]]))
SUONG_P = dict(loai='suong-phong')
shot('s50', dai=3.6, **PH, nv=dict(vl=dict(ma=VL, hd=[dict(hd='nam', vi=[-0.9, -0.3], huong=180, cao=0.48), ngoi([-0.9, 0.48, -0.8], 90, t0=0.6)], nhin=[[1.0, [0, 1, 0]], [1.8, [1.4, 0.6, -0.5]]], bieucam=[[0.8, dict(surprised=0.8)]]), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48)])),
     hu=[dict(loai='hut-nuoc', vi=[-0.75, 0.9, -0.6], tu=99, den=100, vung=[-2, 2, 0.2, 2.2, -2, 1.5])], may=[dict(t=0, vi=[0.25, 1.35, 1.6], nhin=[0.25, 0.9, -0.8], fov=44)], **DONG)
shot('s51', dai=3.4, **PH, nv=dict(th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48, nghieng=True)], bieucam_co=dict(sad=0.8, blink=1), khong_chop=True)), hu=[dict(loai='suong-gia', nv='th', tu=0, den=3.4)],
     may=[cam('th', goc=60, xa=1.0, cao=0.3, fov=34)], hk=dict(loe=[[0.4, 0.8], [2.2, 0.5]], loc='saturate(0.6) hue-rotate(-10deg)'), am=dict(sfx=[['trong', 0.4, 0.5]], nen=[['gio', 0.3]]))
shot('s52', dai=3.0, **PH, nv=dict(vl=dict(ma=VL, hd=[dict(hd='tay-vai', vi=[0.9, -0.5], huong=90, nv='th', vai='trai'), di([0.9, -0.5], [0.4, 1.4], 2.0, 3.0, chuky=0.6)], bieucam_co=dict(surprised=0.5, sad=0.5)), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48, nghieng=True)])),
     hu=[dict(loai='suong-gia', nv='th', tu=0, den=3.0)], may=[dict(t=0, vi=[-0.6, 1.4, 1.4], nhin=[1.0, 0.8, -0.6], fov=42)], hk=dict(loe=[[1.2, 0.5]]), thoai=[dict(vai='vl', nv='vl', at=0.3, to=1.2, text='Trương Hổ! Trương Hổ!')])
shot('s53', dai=3.6, **PH, nv=dict(vl=dict(ma=VL, hd=[dung([0.4, 1.4], 30), dict(hd='tu-the', t0=1.0, vi=[0.4, 1.4], huong=30, p=dict(handR=[-0.05, 1.25, 0.2], handL=[0.05, 1.2, 0.2], fingR='palm', fingL='palm', head=[0.3, 0, 0]))], bieucam=[[1.0, dict(surprised=0.6)]])),
     may=[cam('vl', goc=20, xa=1.0, fov=34)], thoai=[nghi(1.4, 'Cả phòng ướt sũng… sao mình chỉ ướt mỗi chỗ ngực?')])
shot('s54', dai=5.6, **PH, nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[0.4, 1.4], huong=-20, p=dict(handR=[-0.1, 1.5, 0.4], fingR='cam', spine=[-0.1, 0, 0]))], cam=[['hat-chau-6', 'rightHand', dict(pos=[0, 0.03, 0.02])]], bieucam_co=dict(surprised=0.9)), th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48, nghieng=True)])),
     hu=[dict(loai='hut-nuoc', vi=[0.35, 1.45, 1.75], tu=0.4, den=5.4, vung=[-2.2, 2.2, 0.1, 2.3, -2.3, 1.8]), dict(loai='suong-gia', nv='th', tu=0, den=2.6)], cham=[[1.0, 4.6, 0.45]],
     may=[dict(t=0, vi=[-1.9, 1.7, 2.4], nhin=[0.4, 1.1, 0.2], fov=52)], hk=dict(loe=[[1.6, 0.9]], loc='saturate(0.8)'), am=dict(sfx=[['trong', 1.6, 0.7], ['huyen-ao', 1.0, 0.4, 3.6], ['chuong-cao', 2.0, 0.2, 3.0]], nen=[['gio', 0.3]]))
shot('s55', dai=2.2, **PH, nv=dict(vl=dict(ma=VL, hd=[dict(hd='tu-the', vi=[0.4, 1.4], huong=-20, p=dict(handR=[-0.2, 1.7, 0.1], fingR='palm')), dict(hd='nam-ngat', t0=0.5, vi=[0.4, 1.6], huong=-20)], bieucam_co=dict(surprised=1, blink=0.6))),
     hu=[dict(loai='thu', ten='ga', vi=[30, 0, 30], an=[[0, True]]), dict(loai='hut-nuoc', vi=[-1.2, 0.05, -0.4], tu=0.0, den=2.2, vung=[-2, 2, 0.1, 1.6, -2, 1.5])], may=[dict(t=0, vi=[1.8, 1.2, 2.6], nhin=[-0.2, 0.4, 0.2], fov=46)], hk=dict(va=[[0.9, 0.5]]),
     am=dict(sfx=[['vut', 0.5, 0.4, 0.4], ['cop', 0.9, 0.6]]))
S[-1]['hu'] = [dict(loai='vat', ten='hat-chau-6', vi=[-1.2, 0.03, -0.4], tu=0.9), dict(loai='hut-nuoc', vi=[-1.2, 0.05, -0.4], tu=0.0, den=2.2, vung=[-2, 2, 0.1, 1.6, -2, 1.5])]
shot('s56', dai=4.2, **PH, nv=dict(th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48, nghieng=True), dict(hd='nam', t0=2.4, vi=[1.4, -0.3], huong=180, cao=0.48)], bieucam=[[2.4, dict(relaxed=0.6, blink=1)]]), vl=dict(ma=VL, hd=[dict(hd='nam-ngat', vi=[0.4, 1.6], huong=-20)])),
     hu=[dict(loai='vat', ten='hat-chau-7', vi=[-1.2, 0.03, -0.4]), dict(loai='hut-nuoc', vi=[-1.2, 0.05, -0.4], tu=0.0, den=2.0, vung=[-1.8, 0.6, 0.02, 0.12, -1.6, 1.2]), dict(loai='suong-gia', nv='th', tu=0, den=1.6)],
     may=[dict(t=0, vi=[0.25, 1.5, 2.2], nhin=[0.25, 0.6, -0.5], fov=48)], am=dict(nen=[['gio', 0.12]]))
shot('s57', dai=4.6, **PHONG('dem', bong=False), nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[-0.9, 0.2], huong=200, quy=0.01, p=dict(handR=[-0.05, 1.2, 0.3], handL=[0.05, 1.15, 0.3], fingR='cam', fingL='palm'))], cam=[['hat-chau-7', 'rightHand', dict(pos=[0, 0.03, 0.02])]], bieucam_co=dict(surprised=0.4, sad=0.4))),
     may=[cam('vl', bo='tayP', goc=20, xa=0.45, cao=0.1, fov=30, den=dict(fov=27.6))], thoai=[nghi(0.3, 'Bảy… Nếu mình không tỉnh dậy kịp — Trương Hổ đã chết cóng.'), nghi(2.4, 'Mình không sao… có lẽ vì mình uống nước ngâm châu mỗi ngày. Mỗi đám mây… là gì?')], am=dict(nhac='huyen', nhac_to=0.35))
shot('s57b', dai=3.6, **PHONG('dem', bong=False), nv=dict(vl=dict(ma=VL, hd=[dict(hd='quy', vi=[-0.9, 0.2], huong=200, quy=0.01, p=dict(handR=[-0.05, 0.95, 0.3], fingR='cam', head=[0, 0.5, 0])), dict(hd='quy', t0=2.2, vi=[-0.9, 0.2], huong=200, quy=0.01, p=dict(handR=[-0.05, 0.95, 0.3], fingR='cam', spine=[0.2, 0, 0]))],
     cam=[['hat-chau-7', 'rightHand', dict(pos=[0, 0.03, 0.02])]], nhin=[[0, [2.4, 1.5, -0.9]], [1.4, 'nv:vl:tayP']], bieucam=[[1.4, dict(sad=0.4)], [2.2, dict(angry=0.3)]])),
     may=[cam('vl', goc=-35, xa=1.0, fov=32)], thoai=[nghi(0.3, 'Muốn biết các đám mây có tác dụng gì… đem ra ngoài cho nó hút mưa là biết ngay. Không được. Dị tượng lớn thế — người khác mà để ý thì xong.')], am=dict(nen=[['gio', 0.3]]))
shot('s58', dai=4.0, **PHONG('sang-suong', cuaSang='#c8ccd4'), nv=dict(th=dict(ma=TH, hd=[dict(hd='nam', vi=[1.4, -0.3], huong=180, cao=0.48), di([1.4, -0.3], [0.5, -1.5], 0.3, 1.2, chuky=0.5), dict(hd='tu-the', t0=1.2, vi=[0.5, -1.5], huong=180, p=dict(handR=[-0.05, 1.5, 0.35], fingR='cam', head=[-0.3, 0, 0]))], bieucam_co=dict(surprised=0.8, aa=0.5)),
     vl=dict(ma=VL, hd=[dung([-0.2, 1.8], 160)], nhin=[[0, 'nv:th'], [2.6, [-2, 1.4, 2]]], bieucam=[[2.6, dict(happy=0.6)]])), hu=[dict(loai='vat', ten='bat', vi=[0.3, 0.66, -2.0])],
     may=[dict(t=0, vi=[1.6, 1.5, 1.6], nhin=[0.3, 1.0, -0.8], fov=44)], thoai=[dict(vai='th', nv='th', at=1.3, text='Nước! Nước! Khát chết mất!… Nhà mình… bị hạn quỷ à?')], chu=[dict(text='Tập sau: Sư phụ', kieu='giua', tu=3.0, den=4.0)], hk=dict(fade_ra=0.5))

ten(S, 's28', 'Tam tổ phụ', tu=0.3)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-08', tieu_de='Tiên Nghịch — Tập 8: Dị biến', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
