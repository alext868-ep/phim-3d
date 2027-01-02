# Sinh shot Tập 33 "Thiên Thuỷ thành" (cuối Chương 73 – Chương 74) theo kich-ban/tap-33.md. Chạy: python shot/tap-33/_viet.py
# Bối cảnh: 'quan-dao' (MỚI B58: đường đất dọc trục x, z −2.5…2.5, hàng cây z ±5, rừng ven đường x 6…18 z −7…−16) · trai=True (B59: tâm (0,·,9), 10 thùng xe vòng r=5, lều, lửa ở tâm)
# Trục: đoàn xe đi PHẢI → TRÁI (+x → −x, về Thiên Thuỷ thành); VL đứng giữa đường (0,·,0) nhìn PHẢI. Cưỡi ngựa: hd 'cuoi-ngua' + thú 'ngua' cùng đường.
import json, os, sys, math
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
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
def lt(at, text, **k): return noi('lt', 'lt', at, text, **k)
def ds(at, text, **k): return noi('ds', 'ds', at, text, **k)
def lln(at, text, **k): return noi('lln', 'lln', at, text, **k)
def vts(at, text, **k): return noi('vts', 'vts', at, text, **k)
VL4, LT, DS, LLN, VTS, TS = 'vuong-lam-24t-toc-dai', 'lieu-tam', 'duong-sam', 'luu-lao-ngu', 'vuong-tien-sinh', 'tieu-su'
CHAU_CO = [['hat-chau-la', 'upperChest', dict(pos=[0, 0.02, 0.1], scale=0.6)]]
VA = lambda **k: dict({'fade_vao': 0.25, 'fade_ra': 0.25, 'loc': 'sepia(0.6) brightness(0.9)'}, **k)
QD = lambda gio='trua', **bc: dict(boicanh='quan-dao', gio=gio, bc=bc)
TRAI = lambda gio='dem': dict(boicanh='quan-dao', gio=gio, bc=dict(trai=True))
VLd = lambda *hd, **k: dict(dict(ma=VL4, hd=list(hd) or [dung([0, 0], 90)], cam=CHAU_CO), **k)
# kỵ mã: (id, mẫu, đường [[t,x,z]...])
def KY(id_, ma, duong, **k):
    return dict(nv={id_: dict(dict(ma=ma, hd=[dict(hd='cuoi-ngua', duong=duong, huong=k.pop('huong', -90))]), **k)}, hu=[dict(loai='thu', ten='ngua', duong=[[t, x, 0, z] for t, x, z in duong], huong=None if len(duong) > 1 and duong[0][1:] != duong[-1][1:] else k.get('huong_ngua', -90), lich=[[0, 'di' if len(duong) > 1 else 'dung', {}]])])
def GOP(*ky):
    nv, hu = {}, []
    for x in ky: nv.update(x['nv']); hu += x['hu']
    return nv, hu
# đoàn: LT dẫn đầu ở x0, DS bên phải (z −1), LLN bên trái (z +1); xe nối đuôi sau
def DOAN(x0, x1, t1, xe=4, ky_sau=3, dai=None):
    nv, hu = GOP(KY('lt', LT, [[0, x0, 0.2], [t1, x1, 0.2]]), KY('ds', DS, [[0, x0 + 1.6, -1.2], [t1, x1 + 1.6, -1.2]]), KY('lln', LLN, [[0, x0 + 1.6, 1.4], [t1, x1 + 1.6, 1.4]]),
                 *[KY(f'k{i}', TS, [[0, x0 + 6 + i * 5, 2.2 * (1 if i % 2 else -1)], [t1, x1 + 6 + i * 5, 2.2 * (1 if i % 2 else -1)]]) for i in range(ky_sau)])
    for i in range(xe): hu.append(dict(loai='xe-ngua', ten=f'xe{i}', duong=[[0, x0 + 4 + i * 4.2, 0, -90], [t1, x1 + 4 + i * 4.2, 0, -90]]))
    return nv, hu

# ĐOẠN A — MỞ
shot('s01', dai=3.2, boicanh='tren-may', gio='chieu', nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0, -2, 4, 0], [3.2, 6, 3, 4]], lech=60)], cam=CHAU_CO)), may=[dict(t=0, vi=[-4, 5, 6], nhin=[0, 4, 0], fov=50)], hk=dict(loc='sepia(0.35)'), chu=[dict(text='Tập trước', kieu='goc', tu=0.2, den=3.0)],
     thoai=[dan(0.2, 'Sau bốn năm bế quan, Vương Lâm vẫn chưa Trúc Cơ được. Cậu đạp Cự Phú, bay về phía Thiên Thuỷ thành — thành lớn nhất phương bắc.')])
shot('s02', dai=2.6, **QD(), may=[dict(t=0, vi=[0, 1.5, 8], nhin=[0, 1.5, 0], fov=40)], hk=dict(loc='brightness(0)'), chu=[dict(text='TIÊN NGHỊCH', phu='Tập 33: Thiên Thuỷ thành', kieu='tieu-de', tu=0.2, den=2.4)], am=dict(sfx=[['trong', 0.2, 0.6], ['chuong', 0.3, 0.3, 2.5]], nhac='im'))
# ĐOẠN B — LẠC ĐƯỜNG
shot('s03', dai=3.6, **QD(), nv=dict(vl=VLd(dung([0, 0], 90), dung([0, 0], -90, t0=1.2, tu_huong=90, xoay=0.6), dung([0, 0], 90, t0=2.4, tu_huong=-90, xoay=0.6), bieucam_co=dict(angry=0.3))), may=[dict(t=0, vi=[0, 4, 12], nhin=[0, 1, 0], fov=44)],
     thoai=[dan(0.3, 'Mười ngày sau — Vương Lâm… hơi mơ hồ.')])
shot('s04', dai=4.0, **QD(), nv=dict(vl=VLd(bieucam_co=dict(angry=0.3))), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[tdn(0.3, 'Thấy ngươi bay mấy ngày liền, ta còn tưởng ngươi biết đường — hoá ra không biết à.')])
shot('s05', dai=4.6, **QD(), nv=dict(vl=VLd(bieucam_co=dict(angry=0.5))), may=[cam(goc=20, xa=0.65, fov=26)], thoai=[vl4(0.3, 'Nếu không phải ông cứ giữa đường thấy rừng là bắt ta vào, rẽ trái rẽ phải… ta nhất định đã tìm được Thiên Thuỷ thành.')])
shot('s05b', dai=1.2, boicanh='rung', gio='trua', nv=dict(vl=dict(ma=VL4, hd=[dict(hd='dung-kiem', duong=[[0, -6, 8, 0], [0.4, 0, 8, 4], [0.8, 6, 8, 0], [1.2, 0, 8, -4]], lech=90)], cam=CHAU_CO, bieucam_co=dict(angry=0.7))), may=[dict(t=0, vi=[0, 14, 14], nhin=[0, 8, 0], fov=54)], hk=VA(loc='sepia(0.3)'))
shot('s06', dai=4.0, **QD(), hu=[dict(loai='loe-diem', vi=[0, 1.18, 0.1], tu=0.3, mau='lam2', co=0.08)], nv=dict(vl=VLd()), may=[cam(bo='nguc', goc=15, xa=0.7, fov=30)], thoai=[tdn(0.3, 'Đường này rừng nhiều — biết đâu mọc ít thực vật thuộc tính mộc. Ta cũng vì ngươi thôi mà.')])
nv7, hu7 = DOAN(60, 52, 3.6, xe=4, ky_sau=2)
shot('s07', dai=3.6, **QD(), hu=hu7, nv=dict(vl=VLd(bieucam=[[0.6, dict(surprised=0.3)]]), **nv7), may=[dict(t=0, vi=[-2.0, 1.6, 1.4], nhin=[40, 1.2, 0], fov=36)], am=dict(sfx=[['vo-ngua', 0.2, 0.3, 3.4]]))
# ĐOẠN C — LIỄU TAM
nv8, hu8 = DOAN(40, 32, 5.0, xe=2, ky_sau=0)
shot('s08', dai=5.0, **QD('chieu'), hu=hu8, nv=nv8, may=[dict(t=0, vi=[34, 2.2, 4.2], nhin=[36, 1.8, 0.2], fov=36, den=dict(vi=[30, 2.2, 4.2], nhin=[32, 1.8, 0.2]))], chu=[dict(text='Liễu Tam — đại tiêu đầu Uy Vũ tiêu cục, Thiên Thuỷ thành', kieu='goc', tu=0.4, den=4.8)],
     thoai=[dan(0.4, 'Liễu Tam — một tay Khai Sơn chưởng đã luyện tới lô hoả thuần thanh, ở Thiên Thuỷ thành cũng hiếm có; đến chủ tiêu cục cũng kính nể, ít khi để ông đích thân áp tiêu.')])
nv9, hu9 = DOAN(44, 34, 5.0, xe=5, ky_sau=4)
shot('s09', dai=5.0, **QD('chieu'), hu=hu9, nv=nv9, may=[dict(t=0, vi=[40, 3.5, 12], nhin=[48, 1.2, 0], fov=50, den=dict(nhin=[44, 1.2, 0]))], thoai=[dan(0.3, 'Lần này, hàng đỏ quá gai góc, đường lại quá xa — chủ nhà mới mời ông ra tay.')])
nv10, hu10 = DOAN(30, 24, 6.0, xe=1, ky_sau=0)
shot('s10', dai=6.0, **QD('chieu'), hu=hu10, nv=dict(nv10, lt=dict(nv10['lt'], bieucam_co=dict(happy=0.4))), may=[cam('lt', goc=-20, xa=0.8, fov=28)],
     thoai=[dan(0.3, 'Ông hào sảng, thích kết giao — tiêu do ông áp, lục lâm các lộ đều nể vài phần. Dọc đường gặp vài tên trộm vặt, đều hữu kinh vô hiểm. Nguy nhất là gặp Lục Lâm Thập Minh — bày trận thế lớn, nhưng vừa thấy ông, đành phải rút.')])
shot('s10b', dai=1.2, boicanh='duong-nui', gio='chieu', nv={f'l{i}': dict(ma='hac-y-nhan', mau=[0.45, 0.35, 0.25], hd=[dung([-3 + i * 0.9, 3 + (i % 2)], 180), di([-3 + i * 0.9, 3 + (i % 2)], [-3 + i * 0.9, 6 + (i % 2)], 0.5, 1.2)]) for i in range(7)}, may=[dict(t=0, vi=[0, 2, -4], nhin=[0, 1, 4], fov=54)], hk=VA())
nv11, hu11 = DOAN(26, 21, 3.0, xe=1, ky_sau=0)
shot('s11', dai=3.0, **QD('chieu'), hu=hu11, nv=dict(nv11, lt=dict(nv11['lt'], bieucam_co=dict(relaxed=0.6, blink=0.4))), may=[cam('lt', goc=20, xa=0.65, fov=26)], thoai=[noi('lt', 'lt', 0.3, 'Sắp về tới Thiên Thuỷ thành rồi — chuyến này, coi như viên mãn.', nghi=True)])
nv12, hu12 = DOAN(22, 18, 4.0, xe=1, ky_sau=0)
shot('s12', dai=4.0, **QD('chieu'), hu=hu12, nv=dict(nv12, ds=dict(nv12['ds'], bieucam_co=dict(happy=0.7))), may=[cam('ds', goc=-25, xa=1.0, fov=30)], chu=[dict(text='Dương Sâm', kieu='goc', tu=0.4, den=3.6)],
     thoai=[ds(0.3, 'Đại tiêu đầu — lần này giao an toàn lô hàng ấy, về rồi chủ nhà chia cho mình mấy phần?')])
nv13, hu13 = DOAN(18, 15, 3.0, xe=1, ky_sau=0)
shot('s13', dai=3.0, **QD('chieu'), hu=hu13, nv=dict(nv13, lln=dict(nv13['lln'], bieucam_co=dict(happy=0.8))), may=[cam('lln', goc=25, xa=1.0, fov=30)], thoai=[lln(0.3, 'Hàng quý thế — ít ra cũng phải một phần mười chứ!')])
nv14, hu14 = DOAN(15, 11.4, 3.6, xe=1, ky_sau=0)
shot('s14', dai=3.6, **QD('chieu'), hu=hu14, nv=dict(nv14, lt=dict(nv14['lt'], bieucam_co=dict(angry=0.6))), may=[cam('lt', goc=-20, xa=0.7, fov=26)], thoai=[lt(0.3, 'Chủ nhà bao giờ bạc đãi chúng ta? Lo mấy chuyện đó làm gì — cứ chờ là được.')])
nv15, hu15 = DOAN(11.4, 8.4, 3.0, xe=1, ky_sau=0)
shot('s15', dai=3.0, **QD('chieu'), hu=hu15, nv=dict(nv15, ds=dict(nv15['ds'], bieucam_co=dict(happy=0.9))), may=[cam('ds', goc=25, xa=1.0, fov=30)], thoai=[ds(0.3, 'Được! Có câu này của đại tiêu đầu — Dương Sâm tôi yên tâm rồi.')])
# ĐOẠN C2 — thấy người (đoàn dừng ở x≈30 cách VL; để mặt bằng rõ, VL ở (0,0), đoàn ở x 28…)
DX = 26
def DUNG_DOAN(xe=3, **k):
    nv, hu = GOP(KY('lt', LT, [[0, DX, 0.2]]), KY('ds', DS, [[0, DX + 1.6, -1.2]]), KY('lln', LLN, [[0, DX + 1.6, 1.4]]), *[KY(f'k{i}', TS, [[0, DX + 6 + i * 5, 2.2 * (1 if i % 2 else -1)]]) for i in range(2)])
    for i in range(xe): hu.append(dict(loai='xe-ngua', ten=f'xe{i}', duong=[[0, DX + 4 + i * 4.2, 0, -90], [1, DX + 4 + i * 4.2, 0, -90]]))
    return nv, hu
nvD, huD = DUNG_DOAN()
shot('s16', dai=3.6, **QD('chieu'), hu=huD, nv=dict(nvD, lln=dict(nvD['lln'], hd=[dict(hd='cuoi-ngua', vi=[DX + 1.6, 1.4], huong=-90, p=None), dict(hd='cuoi-ngua', vi=[DX + 1.6, 1.4], huong=-90, t0=1.6, p=dict(handR=[-0.2, 1.75, 0.5], fingR='chi'))], bieucam=[[1.4, dict(surprised=0.5, angry=0.3)]])),
     may=[cam('lln', goc=-25, xa=0.9, fov=30)], thoai=[lln(1.6, 'Đại tiêu đầu — ông xem, đằng kia có phải có người đứng?')])
shot('s17', dai=3.0, **QD('chieu'), hu=huD, nv=dict(nvD, vl=VLd()), may=[dict(t=0, vi=[DX + 2.5, 2.6, 0.5], nhin=[0, 1.2, 0], fov=30)])
shot('s18', dai=4.6, **QD('chieu'), hu=huD, nv=dict(nvD, lt=dict(nvD['lt'], bieucam_co=dict(angry=0.3))), may=[cam('lt', goc=-20, xa=0.8, fov=28)], thoai=[lt(0.3, 'Dương Sâm — lên hỏi xem chuyện gì. Nếu thiếu lộ phí thì cho ít; ra đường ai chẳng có lúc khó.')])
nv19, hu19 = GOP(KY('ds', DS, [[0, DX + 1.6, -1.2], [0.8, DX + 1.6, -1.2], [3.0, DX - 8, -0.6]], bieucam_co=dict(happy=0.5)))
shot('s19', dai=3.0, **QD('chieu'), hu=hu19, nv=nv19, may=[cam('ds', goc=-30, xa=1.2, fov=32)], am=dict(sfx=[['ngua-hi', 0.6, 0.6], ['vo-ngua-gap', 0.8, 0.5, 2.2]]))
nv20, hu20 = GOP(KY('ds', DS, [[0, DX - 8, -0.6], [3.6, 6, -0.4]]))
shot('s20', dai=3.6, **QD('chieu'), hu=hu20, nv=nv20, may=[dict(t=0, vi=[DX - 10, 1.8, 6], nhin=[DX - 8, 1.4, -0.6], fov=44, den=dict(nhin=[8, 1.4, -0.4]))], am=dict(sfx=[['vo-ngua-gap', 0.1, 0.6, 3.5]]))
shot('s21', dai=4.6, **QD('chieu'), hu=huD, nv=dict({k: v for k, v in nvD.items() if k != 'ds'}, lt=dict(nvD['lt'], bieucam_co=dict(angry=0.4))), may=[dict(t=0, vi=[DX - 2.2, 2.2, 2.6], nhin=[DX + 0.8, 2.0, 0.8], fov=38)],
     thoai=[noi('lt', 'lt', 0.2, 'Thằng Dương Sâm cái gì cũng tốt — chỉ có cái nóng nảy; chẳng hỏi trắng đen, đã muốn ra oai phủ đầu người ta.', nghi=True), lln(None, 'Thằng này — không sợ doạ người ta. Nhưng tay cưỡi ngựa của nó giỏi thật.')])
S[-1]['hu'] = [h for h in huD if not (h.get('loai') == 'thu' and h['duong'][0][1] == DX + 1.6 and h['duong'][0][3] == -1.2)]
# ĐOẠN D — GIỮA QUAN ĐẠO
nv22, hu22 = GOP(KY('ds', DS, [[0, 16, -0.4], [3.0, 5, -0.4]]))
shot('s22', dai=3.0, **QD('chieu'), hu=hu22, nv=dict(nv22, vl=VLd(khong_chop=True, bieucam_co=dict(relaxed=0.3))), may=[dict(t=0, vi=[-1.6, 1.6, 1.0], nhin=[6, 1.5, -0.2], fov=40)], am=dict(sfx=[['vo-ngua-gap', 0, 0.6, 3.0]]))
shot('s23', dai=3.0, **QD('chieu'), hu=GOP(KY('ds', DS, [[0, 8, -0.4], [3.0, 4.5, -0.4]]))[1], nv=dict(GOP(KY('ds', DS, [[0, 8, -0.4], [3.0, 4.5, -0.4]], bieucam=[[1.2, dict(surprised=0.3, happy=0.3)]]))[0]), may=[cam('ds', goc=-20, xa=0.8, fov=28)], am=dict(sfx=[['vo-ngua-gap', 0, 0.5, 3.0]]))
NHAY = [[0, 4.5, -0.4], [0.9, 1.6, -0.4], [1.5, 0.2, -1.1], [2.2, -2.2, -1.0], [3.6, -4.2, -0.6]]
nv24, hu24 = GOP(KY('ds', DS, NHAY))
shot('s24', dai=3.6, **QD('chieu'), hu=hu24, nv=dict(nv24, vl=VLd(khong_chop=True)), cham=[[0.6, 2.8, 0.5]], may=[dict(t=0, vi=[-1.8, 1.4, 3.2], nhin=[0.6, 1.4, -0.4], fov=44)], am=dict(sfx=[['ngua-hi', 0.8, 0.7], ['vo-ngua', 1.2, 0.6]]))
DS_Q = [-4.2, -0.6]
nv25, hu25 = GOP(KY('ds', DS, [[0, -4.2, -0.6]], huong=90, huong_ngua=90))
nv25['ds']['hd'][0]['p'] = dict(handL=[0.1, 1.45, 0.36], handR=[-0.05, 1.5, 0.3], fingL='palm', fingR='fist')
shot('s25', dai=4.0, **QD('chieu'), hu=hu25, nv=dict(nv25, vl=VLd(dung([0, 0], -90))), may=[cam('ds', goc=-25, xa=1.3, fov=32)], thoai=[ds(0.3, 'Tại hạ Dương Sâm, Uy Vũ tiêu cục Thiên Thuỷ thành. Bằng hữu — có cần giúp gì không?')])
HAI = lambda **k: dict(GOP(KY('ds', DS, [[0, -4.2, -0.6]], huong=90, huong_ngua=90))[0], vl=VLd(dung([0, 0], -90), **k))
HU_DS = hu25
shot('s26', dai=3.6, **QD('chieu'), hu=HU_DS, nv=HAI(hd=[dung([0, 0], -90), tt([0, 0], -90, t0=1.0, tay='om-quyen')], bieucam_co=dict(happy=0.3)), may=[cam(goc=-25, xa=0.75, fov=28)], thoai=[vl4(1.0, 'Tại hạ muốn hỏi hướng đi Thiên Thuỷ thành — nếu có quấy rầy, mong lượng thứ.')])
shot('s27', dai=4.0, **QD('chieu'), hu=HU_DS, nv=HAI(), may=[cam('ds', goc=20, xa=0.6, fov=26)], thoai=[ds(1.0, 'Dễ thôi — Thiên Thuỷ thành không xa nữa. Không biết huynh đệ tới Thiên Thuỷ thành làm gì?')])
S[-1]['nv']['ds']['nhin'] = [[0, 'nv:vl:tayP'], [0.6, 'nv:vl']]
nv28, hu28 = DOAN(14, 6, 3.0, xe=3, ky_sau=2)
nv28.pop('ds'); hu28 = [h for h in hu28 if not (h.get('loai') == 'thu' and h['duong'][0][3] == -1.2)]
shot('s28', dai=3.0, **QD('chieu'), hu=hu28 + HU_DS, nv=dict(nv28, **HAI()), may=[dict(t=0, vi=[-6, 2.6, 6], nhin=[5, 1.4, 0], fov=50)], thoai=[lt(1.6, 'Dương Sâm — chuyện gì vậy?', to=1.15)])
LT_G = [3.4, 0.3]
nvG, huG = GOP(KY('lt', LT, [[0, LT_G[0], LT_G[1]]]), KY('lln', LLN, [[0, 5.0, 1.6]]))
HUG = huG + HU_DS + [dict(loai='xe-ngua', ten=f'xe{i}', duong=[[0, 7.5 + i * 4.2, 0, -90], [1, 7.5 + i * 4.2, 0, -90]]) for i in range(3)]
BA = lambda **k: dict(nvG, **HAI(**k))
shot('s29', dai=3.0, **QD('chieu'), hu=HUG, nv=BA(), may=[cam('ds', goc=-30, xa=1.2, fov=32)], thoai=[ds(0.3, 'Đại tiêu đầu — một thằng nhóc không biết võ công, hỏi đường đi Thiên Thuỷ thành.', to=1.1)])
S[-1]['nv']['ds']['hd'][0]['huong'] = 60
shot('s30', dai=3.6, **QD('chieu'), hu=HUG, nv=BA(), may=[cam('lt', goc=-20, xa=0.8, fov=28)], hk=dict(loe=[[0.4, 0.1]]), thoai=[lt(0.6, 'Bằng hữu — cao danh quý tánh?')])
S[-1]['nv']['lt']['nhin'] = [[0, 'nv:vl']]
shot('s31', dai=4.6, **QD('chieu'), hu=HUG, nv=BA(hd=[tt([0, 0], 80, tay='om-quyen')]), may=[cam(goc=-30, xa=0.8, fov=28)], thoai=[vl4(0.3, 'Vị tiêu đầu này — tiểu khả Vương Lâm, lần đầu ra khỏi nhà, giờ lạc đường, không biết đâu là hướng Thiên Thuỷ thành — mong tiêu đầu chỉ giúp một hai.')])
# ĐOẠN E — LÊN XE
shot('s32', dai=2.6, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80)]), may=[cam('lt', goc=20, xa=0.65, fov=26)], thoai=[lt(0.4, 'Ngươi là thư sinh đi thi phải không?')])
shot('s33', dai=3.6, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80)], bieucam_co=dict(relaxed=0.3)), may=[cam(goc=-25, xa=0.7, fov=28)], thoai=[vl4(0.5, 'Tại hạ không đi thi — chỉ có chút tay nghề, định tới Thiên Thuỷ thành kiếm sống.')])
shot('s34', dai=6.0, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80)]), may=[cam('lt', goc=-25, xa=1.0, fov=30)],
     thoai=[dan(0.3, 'Câu hỏi ấy có thâm ý. Sắp tới kỳ thi lớn — thí sinh các làng kéo về Thiên Thuỷ thành thường đeo rương sách. Người này trông không biết võ — nhưng nếu nhận mình là thí sinh, thì phải để ý.')])
S[-1]['nv']['lt']['bieucam_co'] = dict(relaxed=0.5)
shot('s34b', dai=1.0, boicanh='duong-lang', gio='chieu', nv={f't{i}': dict(ma=['dan-lang-1', 'dan-lang-3'][i % 2], hd=[di([-3 + i * 1.2, 0.2 * i], [0 + i * 1.2, 0.2 * i], 0, 1.0)], cam=[['bao-tai', 'upperChest', dict(pos=[0, 0, -0.2])]]) for i in range(3)}, may=[dict(t=0, vi=[0, 1.4, 5], nhin=[0, 1.0, 0], fov=44)], hk=VA())
shot('s35', dai=4.6, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80), tt([0, 0], 80, t0=3.0, spine=[0.35, 0, 0], tay='om-quyen')], bieucam=[[3.0, dict(happy=0.6)]]), may=[cam('lt', goc=25, xa=1.1, fov=30)],
     thoai=[lt(0.3, 'Vừa khéo — chúng ta cũng đang về Thiên Thuỷ thành. Gặp nhau là duyên — bằng hữu, đi cùng chúng ta.'), vl4(None, 'Đa tạ đại tiêu đầu.')])
S[-1]['nv']['lt']['bieucam_co'] = dict(happy=0.7)
shot('s36', dai=2.6, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80)]), may=[cam('lln', goc=-20, xa=0.7, fov=26)], thoai=[lln(0.3, 'Nhóc — biết cưỡi ngựa không?')])
S[-1]['nv']['lln']['bieucam_co'] = dict(happy=0.6)
shot('s37', dai=4.0, **QD('chieu'), hu=HUG, nv=BA(hd=[dung([0, 0], 80)]), may=[cam('lt', goc=-25, xa=1.0, fov=30)], thoai=[lt(0.3, 'Cảm ơn cái gì — ra đường ai chẳng có lúc khó. Tiểu tử, lên xe đi. Còn bốn ngày đường nữa là tới Thiên Thuỷ thành.')])
S[-1]['nv']['lt']['hd'][0]['p'] = dict(handR=[-0.45, 1.6, 0.3], fingR='chi')
# xe VL ngồi: xe0 ở (7.5,·,0); mặt thùng cao ~1.1
XE_VL = [7.5, 0.0]
shot('s38', dai=3.6, **QD('chieu'), hu=HUG, nv=dict(nvG, vl=VLd(di([0, 0], [6.6, 0.6], 0, 1.6), dict(hd='toa-thien', vi=XE_VL, cao=1.1, huong=60, t0=1.9), nhin=[[2.4, [20, 1, 0]]])), may=[dict(t=0, vi=[3.2, 2.0, 6], nhin=[8, 1.2, 0], fov=50)])
shot('s39', dai=3.0, **QD('chieu'), hu=HUG + [dict(loai='than-thuc', nv='vl', tu=0.4)], nv=dict(vl=VLd(dict(hd='toa-thien', vi=XE_VL, cao=1.1, huong=60))), may=[dict(t=0, vi=[10.5, 2.2, 3], nhin=[9, 1.0, 0], fov=44)])
# đoàn đi (xe VL chạy): VL ngồi trên xe0 — cho VL đi cùng đường xe
def XE_DI(x0, x1, t1, n=3):
    return [dict(loai='xe-ngua', ten=f'xe{i}', duong=[[0, x0 + i * 4.2, 0, -90], [t1, x1 + i * 4.2, 0, -90]]) for i in range(n)]
DI40 = dict(hd='dung-kiem', duong=[[0, 7.5, 1.1, 0], [4.0, 1.5, 1.1, 0]], lech=150)
nv40, hu40 = GOP(KY('ds', DS, [[0, 7.5, -1.5], [4.0, 1.5, -1.5]]))
shot('s40', dai=4.0, **QD('chieu'), hu=hu40 + XE_DI(7.5, 1.5, 4.0), nv=dict(nv40, vl=VLd(dict(hd='toa-thien', vi=XE_VL, cao=1.1, huong=-150))), may=[dict(t=0, vi=[7, 2.0, -4.6], nhin=[6.5, 1.4, -0.6], fov=42, den=dict(vi=[1, 2.0, -4.6], nhin=[0.5, 1.4, -0.6]))],
     thoai=[ds(0.3, 'Bằng hữu — ra đường sao không mang hành lý?'), vl4(None, 'Gặp phải cướp — một lời khó nói hết.')])
S[-1]['nv']['vl']['hd'] = [dict(hd='toa-thien', vi=XE_VL, cao=1.1, huong=-150)]
shot('s41', dai=3.6, **QD('chieu'), hu=GOP(KY('ds', DS, [[0, 1.5, -1.5]], huong=-90))[1], nv=dict(GOP(KY('ds', DS, [[0, 1.5, -1.5]], huong=-90))[0]), may=[cam('ds', goc=30, xa=0.8, fov=28)], thoai=[ds(0.4, 'Giữ được mạng là tốt rồi. Thời buổi này — không yên ổn đâu.')])
S[-1]['nv']['ds']['bieucam_co'] = dict(sad=0.3)
shot('s42', dai=4.0, **QD('chieu'), hu=[dict(loai='than-thuc', vi=[10, 1.2, -9], r=3, tu=0.6), dict(loai='hao-quang', nv='a', tu=1.2, mau='xam'), dict(loai='hao-quang', nv='b', tu=1.2, mau='xam')],
     nv=dict(a=dict(ma='hac-y-nhan', hd=[tt([10, -9], 0, drop=0.35, head=[0.1, 0, 0])]), b=dict(ma='hac-y-nhan', hd=[dung([11.2, -9.6], 10)])), may=[dict(t=0, vi=[6, 1.8, 0.5], nhin=[10.5, 1.0, -9.2], fov=30)], hk=dict(loc='brightness(0.8)'))
shot('s43', dai=3.6, **QD('chieu'), hu=XE_DI(14, 4, 3.6, n=4), nv=dict(vl=VLd(dict(hd='dung-kiem', duong=[[0, 14, 1.1, 0], [3.6, 4, 1.1, 0]], lech=150)), a=dict(ma='hac-y-nhan', hd=[tt([10, -9], 0, drop=0.35)]), b=dict(ma='hac-y-nhan', hd=[dung([11.2, -9.6], 10)])),
     may=[dict(t=0, vi=[10, 3.5, 9], nhin=[12, 1.2, -3], fov=52, den=dict(nhin=[6, 1.2, -2]))])
S[-1]['nv']['vl']['hd'] = [dict(hd='toa-thien', vi=[14, 0], cao=1.1, huong=-150)]
# ĐOẠN F — CẮM TRẠI
nv44, hu44 = GOP(KY('lt', LT, [[0, 2, 0.2]], huong=90, huong_ngua=-90))
nv44['lt']['hd'][0]['p'] = dict(handR=[-0.3, 1.9, 0.2], fingR='palm', spine=[-0.1, 0.5, 0])
shot('s44', dai=6.0, **QD('hoang-hon'), hu=hu44 + XE_DI(5, 5.01, 1, n=3), nv=dict(nv44, lt=dict(nv44['lt'], bieucam_co=dict(happy=0.8))), may=[cam('lt', goc=-20, xa=1.2, fov=32)],
     thoai=[lt(0.3, 'Các tiểu tử! Mai vào địa phận Thiên Thuỷ thành — chủ nhà sẽ cho người ra đón. Hôm nay không tìm được chỗ trọ — nghỉ ở đây một đêm, sáng mai lên đường. Về tới thành, lão tử dẫn các ngươi tới Tân Hồng lâu — tìm mấy cô nương chơi cho đã!', to=1.15)], am=dict(sfx=[['cuoi-xa', 5.0, 0.6]]))
LUA = dict(loai='vat', ten='lo-suoi', vi=[0, 0, 9], co=1.4)
NGUA_BUOC = [dict(loai='thu', ten='ngua', vi=[8.2 + i * 0.9, 0, 6.6], huong=180, lich=[[0, 'dung', {}]]) for i in range(4)]
DOI = [dict(ma=TS, hd=[di([7, 6], [-7, 14], 0, 5.0)]), dict(ma=TS, hd=[di([-7, 4], [7, 14.5], 0.5, 5.0)])]
TS_TRAI = {f's{i}': dict(ma=TS, hd=[ngoi([math.cos(i * 1.3) * 3.0, 0.3, 9 + math.sin(i * 1.3) * 3.0], round(math.degrees(math.atan2(-math.cos(i * 1.3), -math.sin(i * 1.3)))), 'an')]) for i in range(4)}
shot('s45', dai=5.0, **TRAI('chang-vang'), hu=[LUA] + NGUA_BUOC, nv=dict(**TS_TRAI, d0=DOI[0], d1=DOI[1]), may=[dict(t=0, vi=[12, 7, 22], nhin=[0, 0.5, 9], fov=50)], am=dict(nen=[['cuoi-xa', 0.3], ['lua', 0.3]]))
DS_L = [1.6, 7.6]; VL_L = [2.4, 8.0]
shot('s46', dai=4.6, **TRAI('chang-vang'), hu=[LUA], nv=dict(ds=dict(ma=DS, hd=[di([5, 11], DS_L, 0, 2.6)], bieucam_co=dict(happy=0.8)), vl=VLd(di([5.6, 11.4], VL_L, 0, 2.6))), may=[dict(t=0, vi=[-1, 1.8, 13], nhin=[3, 1.2, 9], fov=46)],
     thoai=[dan(0.3, 'Một ngày đi cùng, Dương Sâm thấy Vương Lâm rất hợp ý — cứ khoe chuyện áp tiêu. Vương Lâm nghe say sưa; cậu càng nghe, Dương Sâm càng kể hăng.')])
# ĐOẠN G — TƯỚNG SỐ: vòng lửa LT trái, VTS giữa-trái, LLN giữa-phải, DS + VL phải (máy phía nam z>9 nhìn bắc)
C = [0, 9]
def S_(a, r=1.6): return [round(C[0] + math.cos(math.radians(a)) * r, 2), 0.32, round(C[1] + math.sin(math.radians(a)) * r, 2)]
def H_(a): return round(math.degrees(math.atan2(-math.cos(math.radians(a)), -math.sin(math.radians(a)))))
A_LT, A_VTS, A_LLN, A_DS, A_VL = 200, 240, 300, 340, 20
VONG = lambda **k: {**{nm: dict(ma=ma, hd=[ngoi(S_(a), H_(a), 'dui')]) for nm, ma, a in [('lt', LT, A_LT), ('vts', VTS, A_VTS), ('lln', LLN, A_LLN), ('ds', DS, A_DS)]}, 'vl': dict(ma=VL4, hd=[ngoi(S_(A_VL), H_(A_VL), 'dui')], cam=CHAU_CO)}
LUA2 = [dict(loai='vat', ten='lo-suoi', vi=[0, 0, 9], co=1.0)]
def GHE(): return [dict(loai='ghe', vi=[S_(a)[0], 0, S_(a)[2]], cao=0.32) for a in (A_LT, A_VTS, A_LLN, A_DS, A_VL)]
MAY_LUA = [dict(t=0, vi=[0.4, 1.9, 13.4], nhin=[0, 0.7, 8.4], fov=46)]
def sh(ma, dai, may, thoai=None, **k):
    nv = VONG()
    for nm, kk in k.pop('nvk', {}).items(): nv[nm] = dict(nv[nm], **kk)
    shot(ma, dai=dai, **TRAI('dem'), hu=LUA2 + GHE() + k.pop('hu', []), nv=nv, may=may, thoai=thoai or [], **k)
sh('s47', 4.6, MAY_LUA)
sh('s48', 7.0, [cam('lt', goc=-25, xa=1.1, fov=30)], [lt(0.3, 'Tiên sinh — đây là tiểu huynh đệ tôi kể đấy, lên Thiên Thuỷ thành kiếm sống. Tiểu huynh đệ, đây là Vương tiên sinh của Uy Vũ tiêu cục. Ngươi cũng họ Vương — vậy là bản gia, nói chuyện cho thoả. Vương tiên sinh học rộng biết nhiều lắm đấy.')],
   chu=[dict(text='Vương tiên sinh', kieu='goc', tu=3.0, den=6.6)], nvk=dict(lt=dict(bieucam_co=dict(happy=0.7))))
sh('s49', 2.6, [cam('vts', goc=20, xa=0.9, fov=28)], [vts(0.3, 'Lão Liễu đừng dát vàng cho ta — chút bản lĩnh vặt, có đáng gì.')], nvk=dict(vts=dict(bieucam_co=dict(happy=0.5))))
sh('s50', 5.0, [cam('lt', goc=20, xa=1.0, fov=30)], [lt(0.3, 'Ai bảo! Bản lĩnh tiên sinh mà nhỏ — thì Liễu Tam này chẳng là gì cả! Tiểu huynh đệ, Vương tiên sinh là hoạt thần tiên — trên thông thiên văn, dưới tường địa lý; nhất là thuật xem tướng — ghê gớm lắm.')], nvk=dict(lt=dict(bieucam_co=dict(angry=0.3, happy=0.5))))
sh('s51', 5.0, [cam(goc=-25, xa=0.75, fov=28)], [vl4(0.5, 'Tiên sinh thần đình đầy đặn, hai mắt mang tuệ — rõ là người cực kỳ thông minh. Cổ nhân nói xem thần mà biết vận — quả không sai.')], nvk=dict(vl=dict(nhin=[[0, 'nv:vts']], bieucam_co=dict(happy=0.3))))
sh('s52', 5.0, [cam('vts', goc=-20, xa=0.9, fov=28)], [vts(0.3, 'Tiểu huynh đệ cũng là người đồng đạo? Ta thấy tiểu huynh đệ một thân khí chất thư sinh — mà ẩn thế rồng. Tiền đồ không thể lường!'), vl4(None, 'Thầy đồ ở quê có nghiên cứu tướng số — xem lâu, tự nhiên cũng biết vài câu.')],
   nvk=dict(vts=dict(nhin=[[0, 'nv:vl']], bieucam=[[0, dict(surprised=0.4)], [1.2, dict(happy=0.5)]])))
sh('s53', 4.0, [cam('lln', goc=-25, xa=1.0, fov=30)], [lln(0.3, 'Vương tiên sinh — xem cho tôi với! Tôi cũng không còn nhỏ nữa — xem tôi có vận nhân duyên không?')], nvk=dict(lln=dict(bieucam_co=dict(happy=0.8))))
sh('s54', 4.0, [cam('lt', goc=-20, xa=0.9, fov=30)], [lt(0.3, 'Cả đường mày xin bao nhiêu lần rồi! Mỗi lần xem tướng, Vương tiên sinh tốn tinh lực — mày bớt đi!')], nvk=dict(lt=dict(nhin=[[0, 'nv:lln']], bieucam_co=dict(angry=0.4, happy=0.4))))
sh('s55', 4.0, [cam('vts', goc=25, xa=1.0, fov=30)], [vts(0.8, 'Thôi được — hôm nay xem cho ngươi. Dương Sâm, chẳng phải ngươi cũng xin ta mấy lần sao — lần này xem luôn một thể.')], nvk=dict(vts=dict(bieucam_co=dict(happy=0.4))))
sh('s56', 4.6, [cam('vts', goc=-15, xa=0.65, fov=26)], hu=[dict(loai='gan-xanh', nv='vts', tu=1.4, chi=2.0, mau=[0.55, 0.75, 1.0]), dict(loai='loe-diem', vi=[S_(A_VTS)[0], 1.42, S_(A_VTS)[2]], tu=3.4, mau='lam2', co=0.08)],
   nvk=dict(vts=dict(bieucam=[[0.3, dict(blink=1)], [1.2, dict(angry=0.4)]], khong_chop=True)), hk=dict(loe=[[3.4, 0.15]]))
sh('s57', 7.0, [cam('vts', goc=25, xa=1.0, fov=30)], [vts(0.6, 'Lưu Lão Ngũ — mây đen che thiên đình, ẩn hiện huyết quang chi tai. Gần đây sẽ gặp một kiếp. Qua được — thì trong ba tháng ắt có nhân duyên.'), lln(None, 'Một kiếp? Không sao — dân áp tiêu là lăn trên mũi dao, có huyết quang cũng khó tránh.')],
   chu=[dict(text='Lưu Lão Ngũ', kieu='goc', tu=0.6, den=3.0)], nvk=dict(vts=dict(hd=[ngoi(S_(A_VTS), H_(A_VTS), 'dui', p=dict(handR=[-0.1, 0.95, 0.35], fingR='chi')), ngoi(S_(A_VTS), H_(A_VTS), 'dui', t0=0.4, p=dict(handR=[-0.1, 0.95, 0.35], fingR='fist'))], nhin=[[0, 'nv:lln']], bieucam_co=dict(angry=0.3))))
sh('s58', 5.0, [cam('vts', goc=-20, xa=0.7, fov=26)], [vts(0.5, 'Lạ thật — sao ngươi cũng có huyết quang?'), vts(None, 'Không đúng. Tướng thuật gia truyền của ta chưa từng sai. Lão Liễu — ông cũng có huyết quang.')],
   nvk=dict(vts=dict(nhin=[[0, 'nv:ds'], [2.4, 'nv:lt']], bieucam=[[0, dict(surprised=0.4)], [2.4, dict(angry=0.6, sad=0.4)]])))
S_VTS_D = [S_(A_VTS)[0], S_(A_VTS)[2]]
sh('s59', 7.0, [dict(t=0, vi=[3.4, 1.8, 12.6], nhin=[-0.8, 1.2, 8.2], fov=46, den=dict(vi=[-3.4, 1.8, 12.6]))], [vts(0.8, 'Lão Liễu — e là không ổn. Ta xem tất cả — ai cũng mang sắc huyết quang. Tuyệt đối không phải trùng hợp!'), lt(None, 'Ý tiên sinh là — tất cả chúng ta sắp gặp một kiếp đổ máu?')],
   nvk=dict(vts=dict(hd=[ngoi(S_(A_VTS), H_(A_VTS), 'dui'), dung([S_VTS_D[0] * 1.15, S_VTS_D[1] - 0.2], 60, t0=0.6), dung([S_VTS_D[0] * 1.15, S_VTS_D[1] - 0.2], -60, t0=2.0, tu_huong=60, xoay=2.4)], bieucam_co=dict(angry=0.5, sad=0.5)), lt=dict(bieucam_co=dict(angry=0.5))))
VTS_D = [S_VTS_D[0] * 1.15, S_VTS_D[1] - 0.2]
sh('s60', 6.0, [cam('vts', goc=-25, xa=0.8, fov=28)], [vts(4.6, 'Ngươi……', to=1.1)], hu=[dict(loai='loe-diem', vi=[VTS_D[0] + 0.15, 1.45, VTS_D[1] + 0.15], tu=3.6, mau='do', co=0.12)],
   nvk=dict(vts=dict(hd=[dung(VTS_D, 20), tt(VTS_D, 20, t0=1.4, handR=[-0.05, 1.55, 0.15], fingR='fist'), tt(VTS_D, 20, t0=2.4), tt(VTS_D, 40, t0=3.4, spine=[0.45, 0.3, 0], head=[0.3, 0, 0]), tt(VTS_D, 20, t0=4.2, handR=[-0.2, 1.45, 0.55], fingR='chi')],
                    nhin=[[0, 'nv:vl']], khong_chop=True, bieucam=[[0.6, dict(surprised=0.6)], [2.4, dict(surprised=1, angry=0.6)], [3.4, dict(aa=1, sad=0.6)], [4.2, dict(surprised=1, sad=0.8)]])),
   cham=[[2.0, 4.6, 0.5]], chu=[dict(text='Tập sau: Gặp lại cố nhân', kieu='giua', tu=5.0, den=6.0)], hk=dict(fade_ra=0.4, loe=[[3.6, 0.2]], loc='sepia(0.1) saturate(1.2) hue-rotate(-8deg)'), am=dict(sfx=[['lua', 3.6, 0.8]], nhac='cang', nhac_to=0.4))

for s in S:
    for l in s.get('thoai', []):
        if l.get('at') is None: l.pop('at', None)
try:
    from _mac import mac; mac(S)
except ImportError: pass
for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-33', tieu_de='Tiên Nghịch — Tập 33: Thiên Thuỷ thành', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's')
