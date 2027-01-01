# BẢN DÀI (5–6 phút): shot bổ sung Tập 2 — giải thích gia tộc, linh căn, tu chân; cảnh thở trong khảo hạch.
VL, CT, BC, VT, VH, TSH, TAM = 'vuong-lam-15t', 'chu-tu', 'bac-ca', 'vuong-trac', 'vuong-hao', 'truong-su-huynh', 'tam-su-huynh'
def dung(vi, huong, tay='buong', **k): return dict(hd='dung', vi=vi, huong=huong, tay=tay, **k)
B14 = dict(boicanh='bai-khao-hach', gio='sang')
DT = dict(boicanh='dai-trach', gio='sang')
DAM_CHO = dict(loai='dam-nguoi', tam=[-0.5, -8.5], n=26, r=3.2, dx=1.4, dz=0.7, huong=180)
HANG_TRAI = dict(loai='nguoi', vi=[[-9 + i * 0.55, -1.6 + (i % 2) * 0.5, 10] for i in range(10)])

def them(S):
    L = []
    def chen(sau, ma, **k): k['ma'] = ma; L.append((sau, k))
    XE_DEM = dict(loai='xe-ngua', ten='xe', duong=[[0, -12, 0, 90], [9, 14, 0, 90]])
    CT_XE = dict(ma=CT, theo='xe', hd=[dict(hd='ngoi', ghe=[0, 0.98, 1.0], huong=0, tay='ban', p=dict(head=[0, -0.5, 0]))], nhin=[[0, 'nv:vl']])
    VL_XE = dict(ma=VL, theo='xe', hd=[dict(hd='ngoi', ghe=[0.2, 0.9, -0.5], huong=0, tay='om-sach')], cam=[['tay-nai', 'leftHand', dict(pos=[-0.05, 0.02, 0.08])]], nhin=[[0, 'nv:ct']])
    chen('s07', 's07b', dai=9.0, boicanh='duong-lang', gio='dem', hu=[XE_DEM], nv=dict(ct=CT_XE, vl={**VL_XE, 'bieucam': [[0, dict(blink=0.5)], [1.0, dict(blink=0)]]}),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-60, xa=1.8, cao=0.1), nhin=dict(nv='ct', bo='dau'), fov=42, lac=0.3)],
         thoai=[dict(vai='ct', nv='ct', at=0.4, text='Đại trạch họ Vương ở huyện thành — ông nội cháu ngày xưa giàu nhất vùng. Ông mất, bác Cả nắm hết gia sản; cha cháu… bị gạt ra ngoài.'), dict(vai='vl', nv='vl', text='Thảo nào cha chẳng bao giờ nhắc tới họ hàng.')],
         am=dict(nen=[['de', 0.1]], sfx=[['vo-ngua', 0, 0.3, 9], ['banh-xe', 0, 0.25, 9]], nhac='em', nhac_to=0.3))
    chen('s12', 's12b', dai=8.0, **DT, nv=dict(ct=dict(ma=CT, hd=[dung([-9.2, 0.8], 80)], nhin=[[0, 'nv:vl']]), vl=dict(ma=VL, hd=[dung([-8.5, 0.6], -100, 'cam')], nhin=[[0, 'nv:ct']], cam=[['tay-nai', 'leftHand', dict(pos=[-0.02, -0.08, 0.05])]], bieucam=[[4.0, dict(surprised=0.3)]])),
         may=[dict(t=0, vi=[-8.0, 1.4, 2.6], nhin=[-8.85, 1.3, 0.7], fov=36)],
         thoai=[dict(vai='ct', nv='ct', at=0.3, text='Tiên nhân chọn người là xem linh căn — cái gốc trời sinh để tu tiên. Có hay không, chỉ tiên nhân đặt tay lên là biết. Phàm nhân mình… không nhìn ra được.')], am=dict(nen=[['chim', 0.06]]))
    chen('s27', 's27b', dai=6.0, **DT, nv=dict(bc=dict(ma=BC, hd=[dung([-1.2, -0.4], 60, 'sau')], nhin=[[0, [30, 40, -40]], [2.4, 'nv:ct']], bieucam=[[2.4, dict(happy=0.5)]]), ct=dict(ma=CT, hd=[dung([-3.2, 1.4], 70, 'nam-tay')], nhin=[[0, [30, 40, -40]]])),
         may=[dict(t=0, vi=[-2.0, 1.4, 4.6], nhin=[-2.2, 1.35, 0.5], fov=38)],
         thoai=[dict(vai='bc', nv='bc', at=2.4, text='Lão Tứ, con ta thì chắc rồi. Còn thằng Thiết Trụ… chú đừng trông mong quá.')], am=dict(nen=[['chim', 0.05]]))
    chen('s32', 's32b', dai=8.0, **B14, hu=[dict(loai='bay-mau', vi=[38, 75, -70], r=4, co=14)], may=[dict(t=0, vi=[20, 30, 10], nhin=[38, 60, -70], fov=44, den=dict(vi=[24, 36, 0]))],
         thoai=[dict(vai='dan', at=0.3, text='Người tu chân hút linh khí trời đất vào thân, sống hàng trăm năm, cưỡi kiếm bay lượn. Mỗi phàm nhân chỉ có một cơ hội gõ cửa — và phần lớn, cửa không mở.')], am=dict(nen=[['gio', 0.1]], nhac='huyen', nhac_to=0.45))
    chen('s37', 's37b', dai=6.5, **B14, hu=[DAM_CHO], nv=dict(vl=dict(ma=VL, hd=[dung([-0.3, -7.2], 170, 'nam-tay')], nhin=[[0, [-3, 1.2, -9]], [2.0, [0, 1.2, -9]], [4.0, [3, 1.2, -9]]], bieucam=[[0, dict(surprised=0.2)]])),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.85), nhin=dict(nv='vl', bo='dau'), fov=30)],
         thoai=[dict(vai='vl', at=0.5, nghi=True, text='…bốn mươi sáu, bốn mươi bảy… bốn mươi tám người.'), dict(vai='vl', nghi=True, text='Không biết bao nhiêu người được ở lại.')], am=dict(nen=[['gio', 0.1]]))
    chen('s39', 's39b', dai=6.5, **B14, hu=[HANG_TRAI, DAM_CHO, dict(loai='nguoi', vi=[[-9 + i * 0.55, -0.6 + (i % 2) * 0.5, 10] for i in range(6)])], nv=dict(tam=dict(ma=TAM, hd=[dung([0, -1], 15, 'sau')], bieucam_co=dict(neutral=1))),
         may=[dict(t=0, vi=[0.8, 2.2, 10.5], nhin=[0.5, 1.2, -3], fov=40)],
         thoai=[dict(vai='dan', at=0.4, text='Hơn mười người liền — không hợp lệ. Hàng bên trái dài mãi ra. Bên phải… vẫn trống trơn.')], am=dict(nen=[['gio', 0.12]], nhac='cang', nhac_to=0.3))
    chen('s52', 's52b', dai=7.0, **B14, hu=[HANG_TRAI], nv=dict(vl=dict(ma=VL, hd=[dung([-4.2, -1.0], 30, 'nam-tay')], nhin=[[0, [0, 0.5, 2]]], khong_chop=True, bieucam_co=dict(sad=0.7))),
         may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=10, xa=0.8), nhin=dict(nv='vl', bo='dau'), fov=30)], hk=dict(loc='saturate(0.6)'),
         thoai=[dict(vai='cha', at=0.4, nghi=True, to=0.6, text='…không được chọn thì cứ về.'), dict(vai='vl', nghi=True, text='Cha… mẹ… con không về như thế được.')], am=dict(nen=[['gio', 0.15]], nhac='buon', nhac_to=0.35))
    chen('s55', 's55b', dai=6.0, **B14, nv=dict(a=dict(ma='thi-sinh-1', hd=[dung([12.6, -11.0], -140)], nhin=[[0, [30, 30, -60]]], bieucam_co=dict(sad=0.5)), b=dict(ma='thi-sinh-2', hd=[dung([13.2, -10.4], -150, 'nam-tay')], nhin=[[0, 'nv:a']], bieucam_co=dict(sad=0.3, angry=0.2))),
         hu=[dict(loai='dam-nguoi', tam=[11.5, -10.5], n=14, r=2.2, huong=-140)], may=[dict(t=0, vi=[10.6, 1.5, -8.4], nhin=[13.0, 1.3, -10.8], fov=38)],
         thoai=[dict(vai='dl2', nv='a', at=0.3, to=1.3, text='Ba ngày… leo tới đỉnh mây kia sao nổi?'), dict(vai='dl2', nv='b', to=1.3, text='Không leo thì về nhà. Mày chọn đi.')])

    for sau, k in L:
        i = [s['ma'] for s in S].index(sau); j = i + 1
        while j < len(S) and S[j].get('_them_sau') == sau: j += 1
        k['_them_sau'] = sau; S.insert(j, k)
    for s in S: s.pop('_them_sau', None)
