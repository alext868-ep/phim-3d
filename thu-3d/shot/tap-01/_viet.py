# Sinh các tệp mô tả shot Tập 1 (sNN.json) + tap.json. Sửa ở đây rồi chạy: python shot/tap-01/_viet.py
# Bám kich-ban/tap-01.md (bảng shot 3D) + DAN-CANH-TAP01.md. Toạ độ B03: bàn ăn (0, 0.6); ghế N-trái (-0.32,-0.05) N-phải (0.32,-0.05) T (-0.95,0.6) Đ (0.95,0.6); bàn bào (3.6,-0.9); cổng (8,1.5); đường làng x=10.6
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = []
def shot(ma, **k): k['ma'] = ma; S.append(k)
def ngoi(ghe, huong, tay='dui', **k): return dict(hd='ngoi', ghe=ghe, huong=huong, tay=tay, **k)
SEAT = 0.42
G_T, G_NT, G_NP, G_D, G_N = [-0.95, SEAT, 0.6], [-0.32, SEAT, -0.05], [0.32, SEAT, -0.05], [0.95, SEAT, 0.6], [0, SEAT, 1.25]
TIEN = dict(ma='truong-su-huynh', toi=0.12)

# ---------- S01 móc câu: đêm trăng, bóng tiên nhân ngự kiếm ----------
shot('s01a', dai=2.2, boicanh='dem-trang', gio='trang-dem', may=[dict(t=0, vi=[0, 0.4, 0], nhin=[-15, 18, -45], fov=42, den=dict(nhin=[-15, 20.5, -45]))],
     hk=dict(fade_vao=0.6, bars=0.06), am=dict(nen=[['gio', 0.12]], sfx=[['chuong', 0.3, 0.35, 3.5]], nhac='huyen', nhac_to=0.6))
P0, P1 = [0, -10.2, 4.6, -10.6], [3.4, 1.6, 5.2, -14.8]
shot('s01b', dai=1.6, du=0.3, boicanh='dem-trang', gio='trang-dem',
     nv=dict(tien=dict(**TIEN, hd=[dict(hd='dung-kiem', duong=[P0, P1], lech=70)])),
     hu=[dict(loai='phi-kiem', duong=[[0, -10.2, 4.55, -10.6], [3.4, 1.6, 5.15, -14.8]], mau='lam', nam=True, co=1.6)],
     may=[dict(t=0, vi=[0, 0.4, 0], nhin=[-4.5, 5.2, -13], fov=40)], hk=dict(rung=[[0.9, 0.25]]),
     thoai=[dict(vai='dan', at=0.15, text='Người ta nói… trên trời có những người biết bay.')],
     am=dict(nen=[['gio', 0.12]], sfx=[['vut', 0.5, 0.6, 1.2]], nhac='huyen', nhac_to=0.6))
shot('s01c', dai=0.8, boicanh='dem-trang', gio='trang-dem',
     hu=[dict(loai='vet-sang', a=[-6, 5, -12], b=[6, 6.5, -14], tu=0.0, den=0.6, co=1.4)],
     may=[dict(t=0, vi=[0, 0.6, 0], nhin=[-2, 5.5, -13], fov=30, den=dict(nhin=[2, 5.8, -13]))], hk=dict(loe=[[0.55, 0.9]], fade_ra=0.15),
     am=dict(sfx=[['vut-nhanh', 0.0, 0.5, 0.6]]))
# ---------- S02–S03 đường làng chiều ----------
shot('s02a', dai=2.6, boicanh='duong-lang', gio='chieu', may=[dict(t=0, vi=[6, 9, 14], nhin=[-6, -1, -22], fov=40, den=dict(vi=[6, 8.4, 14]))],
     hu=[dict(loai='la-bay', n=20, tam=[0, 1, 0], r=10)], chu=[dict(text='Triệu quốc — một ngôi làng nhỏ', kieu='goc', tu=0.3, den=2.6)],
     hk=dict(fade_vao=0.35), am=dict(nen=[['gio', 0.15], ['chim', 0.08]], nhac='lang', nhac_to=0.55))
shot('s02b', dai=3.2, boicanh='duong-lang', gio='chieu',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi([0, 0.42, 1.5], 25, 'sach-dui')], nhin=[[0, [7, 5, -8]]], cam=[['sach', 'leftHand', dict(pos=[0.06, -0.02, 0.05], rot=[0, 0, 1.5])]], gio_toc=[0.6, 0, 0.3])),
     may=[dict(t=0, vi=[3.2, 1.0, 5.6], nhin=[1.0, 0.9, 1.2], fov=34)], hu=[dict(loai='la-bay', n=16, tam=[0, 0.5, 1], r=5)],
     thoai=[dict(vai='dan', at=0.3, text='Vương Lâm, mười lăm tuổi. Cả làng gọi cậu là Thiết Trụ.')], am=dict(nen=[['gio', 0.15], ['chim', 0.08]]))
shot('s03a', dai=3.2, boicanh='duong-lang', gio='chieu',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi([0, 0.42, 1.5], 25, 'sach-dui')], nhin=[[0, [0.2, 0.5, 2.0]], [1.0, [9, 3.5, -12]]], cam=[['sach', 'leftHand', dict(pos=[0.06, -0.02, 0.05], rot=[0, 0, 1.5])]], gio_toc=[0.6, 0, 0.3])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-40, xa=0.85, cao=-0.02), nhin=dict(nv='vl', bo='dau'), fov=30)],
     thoai=[dict(vai='vl', at=0.9, nghi=True, text='Bên kia núi… là thế giới thế nào?')], am=dict(nen=[['gio', 0.12]]))
shot('s03b', dai=1.6, boicanh='duong-lang', gio='chieu', may=[dict(t=0, vi=[1, 1.4, 2], nhin=[30, 3, -34], fov=36, den=dict(vi=[2.2, 1.45, 0.6]))], am=dict(nen=[['gio', 0.15], ['chim', 0.1]]))
# ---------- S04 sân chạng vạng: cha ở bàn bào, VL về ----------
CHA_BAO = dict(hd='tu-the', vi=[3.6, -1.45], huong=0, p=dict(handR=[-0.12, 1.0, 0.3], handL=[0.1, 0.92, 0.3], fingR='cam', fingL='cam', spine=[0.28, 0, 0], drop=0.04), dao=dict(handR=[0, 0.05, 0, 2.2]))
shot('s04a', dai=2.6, boicanh='nha-vuong', gio='chang-vang',
     nv=dict(cha=dict(ma='cha', hd=[CHA_BAO], nhin=[[0, [3.2, 0.9, -0.8]], [1.6, 'nv:vl']], cam=[['bua', 'rightHand']]),
             vl=dict(ma='vuong-lam-15t', hd=[dict(hd='di', tu=[9.2, 1.5], den=[5.3, 1.0], t0=0.0, t1=2.6, tay='om-sach')], cam=[['sach', 'leftHand', dict(pos=[0.02, 0.02, 0.06], rot=[1.4, 0, 0])]])),
     may=[dict(t=0, vi=[-0.8, 1.6, 3.6], nhin=[5.0, 0.9, -0.2], fov=38)],
     am=dict(nen=[['gio', 0.1], ['chim', 0.04]], sfx=[['go-duc', 0.3, 0.5], ['go-duc', 0.75, 0.45], ['go-duc', 1.2, 0.4]], nhac='lang', nhac_to=0.45))
shot('s04b', dai=4.6, boicanh='nha-vuong', gio='chang-vang',
     nv=dict(cha=dict(ma='cha', hd=[dict(hd='tu-the', vi=[3.6, -1.45], huong=0, p=dict(handR=[-0.1, 1.02, 0.32], handL=[0.08, 1.0, 0.34], fingR='cam', fingL='om', spine=[0.45, 0, 0], head=[0.2, 0, 0])),
                                      dict(hd='tu-the', t0=1.2, vi=[3.6, -1.45], huong=0, p=dict(handR=[-0.2, 0.92, 0.35], fingR='cam', spine=[0.1, 0, 0]), dao=dict(handR=[0, 0.05, 0, 3])),
                                      dict(hd='tu-the', t0=2.0, vi=[3.6, -1.45], huong=0, p=dict(handR=[-0.12, 1.2, 0.5], elbowR=[-0.5, -0.5, -0.2], fingR='cam', spine=[0.04, 0, 0]))],
                          nhin=[[0, [3.6, 0.95, -0.9]], [1.2, 'nv:vl']], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.25)]], bieucam=[[2.0, dict(angry=0.25)]]),
             vl=dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[4.1, 0.45], huong=200, tay='om-sach')], nhin=[[0, 'nv:cha']], gat=[[3.6, 0.15]], cam=[['sach', 'leftHand', dict(pos=[0.02, 0.02, 0.06], rot=[1.4, 0, 0])]])),
     may=[dict(t=0, vi=[5.05, 1.5, 1.3], nhin=dict(nv='cha', bo='nguc', lech=[0, 0.15, 0]), fov=30)],
     thoai=[dict(vai='cha', nv='cha', at=2.1, text='Thiết Trụ, sang năm thi huyện, con phải đỗ cho cha.')],
     am=dict(nen=[['gio', 0.08]], sfx=[['go-tau', 1.3, 0.5], ['go-tau', 1.55, 0.45]]))
# ---------- S05 bữa tối đèn dầu ----------
BAN = dict(ma='cha', hd=[ngoi(G_T, 90, 'tau-nghi')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.2)]])
shot('s05a', dai=4.2, boicanh='nha-vuong', gio='dem', hu=[dict(loai='vat', ten='bat', vi=[0.42, 0.8, 0.6], rot=[3.14, 0, 0])],
     nv=dict(cha=dict(**BAN, nhin=[[0, 'nv:vl']]),
             me=dict(ma='me', hd=[ngoi(G_NT, 0, 'an'), ngoi(G_NT, 0, 'gap', t0=0.5), ngoi(G_NT, 0, 'an', t0=2.2)], nhin=[[0, 'nv:vl'], [2.6, [0.95, 0.7, 0.6]], [3.4, 'nv:vl']], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]], bieucam=[[0, dict(happy=0.4)]]),
             vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'an')], nhin=[[0, [0.3, 0.8, 0.5]], [1.2, 'nv:me']], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]], bieucam=[[1.3, dict(happy=0.6)]])),
     may=[dict(t=0, vi=[0.1, 1.2, 3.0], nhin=[0, 0.85, 0.35], fov=36)],
     thoai=[dict(vai='me', nv='me', at=1.2, text='Ăn đi con. Chú Tư sắp tới rồi.')], am=dict(nen=[['de', 0.12], ['lua', 0.1]], sfx=[['bat-dua', 0.0, 0.35, 4.0]], nhac='em', nhac_to=0.4))
shot('s05b', dai=1.2, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'an')], nhin=[[0, [-0.6, 1.0, -0.05]], [0.6, [10, 1.2, 1.5]]], bieucam=[[0, dict(happy=0.7)], [0.6, dict(happy=0.1, surprised=0.3)]], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=20, xa=0.75), nhin=dict(nv='vl', bo='dau'), fov=30)],
     am=dict(nen=[['de', 0.1]], sfx=[['vo-ngua', 0.2, 0.2, 1.0]]))
# ---------- S06 cổng tối: xe ngựa, chú Tư nhảy xuống ----------
XE_DEN = [[0, 10.6, -14, 0], [1.6, 10.6, 0.8, 0], [10, 10.6, 0.8, 0]]
shot('s06', dai=3.4, boicanh='nha-vuong', gio='chang-vang', bc=dict(denLong=True),
     hu=[dict(loai='xe-ngua', ten='xe', duong=XE_DEN, hi=[1.5, 2.3])],
     nv=dict(ct=dict(ma='chu-tu', theo='xe', hd=[dict(hd='dung', vi=[-0.2, 0.2], cao=0.62, huong=-90, tay='buong'), dict(hd='nhay-xuong', t0=1.8, vi=[-0.35, 0.2], huong=-90, tu_cao=0.62, cat=True), dict(hd='dung', t0=2.6, vi=[-1.15, 0.2], huong=-90, tay='vay')], nhin=[[0, [8, 1.5, 1.5]]], bieucam=[[1.8, dict(happy=0.8)]])),
     may=[dict(t=0, vi=[13.4, 1.3, 5.0], nhin=[9.6, 1.3, 0.6], fov=42)], hk=dict(rung=[[1.62, 0.15]]),
     thoai=[dict(vai='ct', nv='ct', at=2.35, text='Nhị ca! Em tới rồi đây!')],
     am=dict(nen=[['de', 0.08]], sfx=[['vo-ngua', 0.0, 0.5, 1.6], ['banh-xe', 0, 0.3, 1.6], ['ngua-hi', 1.55, 0.35], ['cop', 2.25, 0.3]], nhac='lang', nhac_to=0.4))
# ---------- S07 quà sách ----------
shot('s07a', dai=2.6, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'dui'), ngoi(G_NP, 0, 'dui', t0=1.5, p=dict(handL=[0.05, 0.86, 0.34], handR=[-0.05, 0.86, 0.34], fingL='cam', fingR='cam'))], nhin=[[0, 'nv:ct']], bieucam=[[0.4, dict(happy=0.9, blink=0.5)], [1.4, dict(happy=0.8, blink=0)]],
                     cam=[['hai-sach', 'leftHand', dict(tu=1.9, pos=[-0.02, 0.02, 0.08], rot=[1.5, 0, 0])]]),
             ct=dict(ma='chu-tu', hd=[dict(hd='xoa-dau', vi=[0.95, -0.45], huong=-60, nv='vl')], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(happy=0.8)]],
                     cam=[['hai-sach', 'leftHand', dict(den=1.9, pos=[0.04, 0.0, 0.06], rot=[1.5, 0, 0])]])),
     may=[dict(t=0, vi=[0.9, 1.25, 1.9], nhin=[0.5, 1.15, -0.2], fov=34)],
     thoai=[dict(vai='ct', nv='ct', at=0.5, text='Thiết Trụ, quà của cháu đây.')], am=dict(nen=[['de', 0.08]]))
shot('s07b', dai=1.2, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'om-sach')], nhin=[[0, [0.32, 0.9, 0.6]]], bieucam=[[0, dict(happy=1.0, blink=0.6)]], cam=[['hai-sach', 'leftHand', dict(pos=[-0.04, 0.02, 0.07], rot=[0.2, 0, 1.5])]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='nguc', goc=10, xa=0.8, cao=0.05), nhin=dict(nv='vl', bo='nguc', lech=[0, 0.08, 0]), fov=32, den=dict(nhin=dict(nv='vl', bo='dau')))],
     am=dict(nen=[['de', 0.08]]))
# ---------- S08 chú Tư báo tin ----------
CT_NGOI = dict(ma='chu-tu', cam=[['chen', 'rightHand', dict(den=0.5)]])
shot('s08a', dai=2.2, boicanh='nha-vuong', gio='dem', hu=[dict(loai='vat', ten='chen', vi=[0.6, 0.78, 0.55])],
     nv=dict(ct=dict(**CT_NGOI, hd=[ngoi(G_D, -90, 'chen'), ngoi(G_D, -90, 'ban', t0=0.5)], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.6)], [0.7, dict(happy=0.0)]]),
             cha=dict(**BAN, nhin=[[0, 'nv:ct']]),
             me=dict(ma='me', hd=[ngoi(G_NT, 0, 'an')], nhin=[[0, 'nv:ct']], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]]),
             vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'an')], nhin=[[0, 'nv:ct']], cam=[['dua', 'rightHand'], ['bat', 'leftHand', dict(pos=[0.05, 0.02, 0.04])]])),
     may=[dict(t=0, vi=[-2.0, 1.32, 0.95], nhin=[0.9, 1.05, 0.5], fov=36)],
     thoai=[dict(vai='ct', nv='ct', at=0.8, text='Hằng Nhạc Phái thu đệ tử.')], am=dict(nen=[['de', 0.06]], nhac='im'))
shot('s08b', dai=3.2, boicanh='nha-vuong', gio='dem',
     nv=dict(ct=dict(**CT_NGOI, hd=[ngoi(G_D, -90, 'ban')], nhin=[[0, [0.5, 0.78, 0.6]], [1.2, 'nv:cha']], gat=[[2.4, 0.18]], bieucam=[[0, dict(sad=0.2)]]),
             cha=dict(**BAN, nhin=[[0, 'nv:ct']])),
     may=[dict(t=0, vi=dict(nv='ct', bo='dau', goc=-35, xa=1.05, cao=-0.05), nhin=dict(nv='ct', bo='dau', lech=[0, -0.05, 0]), fov=30), dict(t=1.3, vi=dict(nv='ct', bo='dau', goc=-35, xa=1.05, cao=-0.05), nhin=dict(nv='ct', bo='dau', lech=[0, -0.05, 0]), fov=30, den=dict(fov=28.2))],
     thoai=[dict(vai='ct', nv='ct', at=0.3, text='Suất tiến cử của em… nhường cho Thiết Trụ.')], am=dict(nen=[['de', 0.06]]))
shot('s09', dai=3.0, boicanh='nha-vuong', gio='dem',
     nv=dict(cha=dict(ma='cha', hd=[ngoi(G_T, 90, 'tau')], nhin=[[0, 'nv:ct']], bieucam_co=dict(surprised=0.9), khong_chop=True, cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.3, khoi_dung=[0.3, 3.0])]]),
             ct=dict(**CT_NGOI, hd=[ngoi(G_D, -90, 'ban')])),
     may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=30, xa=0.9), nhin=dict(nv='cha', bo='dau'), fov=30, den=dict(fov=27.6)), dict(t=0.18, vi=dict(nv='cha', bo='dau', goc=30, xa=0.9), nhin=dict(nv='cha', bo='dau'), fov=27.6)],
     thoai=[dict(vai='cha', nv='cha', at=0.9, text='Môn phái… của tiên nhân?!')], am=dict(sfx=[['tach', 0.6, 0.5]]))
# ---------- S10 tiên nhân là gì ----------
shot('s10a', dai=2.2, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'om-sach', p=dict(head=[0, 0, 0.07]))], nhin=[[0, [0.95, 1.2, 0.6]]], bieucam=[[0, dict(surprised=0.35)]], cam=[['hai-sach', 'leftHand', dict(pos=[-0.04, 0.02, 0.07], rot=[0.2, 0, 1.5])]])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-25, xa=0.75), nhin=dict(nv='vl', bo='dau'), fov=30)],
     thoai=[dict(vai='vl', nv='vl', at=0.4, text='Tiên nhân là gì ạ?')], am=dict(nen=[['de', 0.06]]))
shot('s10b', dai=3.5, boicanh='bien-may', gio='chieu',
     nv=dict(tien=dict(**TIEN, hd=[dict(hd='dung-kiem', duong=[[0, -8, 1.5, -12], [4.5, 8, 9, -20]], lech=60)])),
     hu=[dict(loai='phi-kiem', duong=[[0, -8, 1.45, -12], [4.5, 8, 8.95, -20]], mau='vang', nam=True, co=1.5)],
     may=[dict(t=0, vi=[0, 2.0, 6], nhin=[-4, 3, -14], fov=44, den=dict(nhin=[3, 6, -17]))], hk=dict(fade_vao=0.5, fade_ra=0.4, loc='sepia(0.25) brightness(1.08)', vignette=0.2),
     thoai=[dict(vai='ct', at=0.4, text='Là người bay lượn trên trời, thần thông quảng đại.')], am=dict(sfx=[['huyen-ao', 0, 0.35, 3.5]], nhac='huyen', nhac_to=0.5))
shot('s10c', dai=1.0, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[ngoi(G_NP, 0, 'om-sach')], nhin=[[0, [4, 4, 0.6]]], bieucam_co=dict(surprised=0.5), khong_chop=True)),
     hu=[dict(loai='vet-sang', a=[0.0, 1.27, 0.16], b=[0.5, 1.33, 0.14], tu=0.15, den=0.75, co=0.01)],
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-8, xa=0.32, cao=-0.03), nhin=dict(nv='vl', bo='dau', lech=[0.02, -0.04, 0]), fov=16)],
     am=dict(sfx=[['huyen-ao', 0, 0.3, 1.5]]))
# ---------- S11 quỳ lạy chú Tư ----------
shot('s11', dai=4.2, boicanh='nha-vuong', gio='dem',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='quy', vi=[1.4, 2.6], huong=90, quy=0.6, lay=1.5, giu=2.0)], nhin=[[0, 'nv:ct']]),
             ct=dict(ma='chu-tu', hd=[dict(hd='dung', vi=[2.75, 2.6], huong=-90), dict(hd='tu-the', t0=1.4, vi=[2.75, 2.6], huong=-90, p=dict(handR=[-0.12, 1.0, 0.42], handL=[0.12, 1.0, 0.42], fingR='palm', fingL='palm', spine=[0.15, 0, 0])), dict(hd='tu-the', t0=2.2, vi=[2.75, 2.6], huong=-90, p=dict(handR=[-0.14, 0.95, 0.3], handL=[0.14, 0.95, 0.3], spine=[0.08, 0, 0]))], nhin=[[0, 'nv:vl:hong']], bieucam=[[1.4, dict(surprised=0.5)]]),
             cha=dict(ma='cha', hd=[dict(hd='dung', vi=[0.2, 3.2], huong=80)], nhin=[[0, 'nv:vl']])),
     may=[dict(t=0, vi=[2.05, 0.55, 5.6], nhin=[2.05, 0.6, 2.6], fov=36)],
     thoai=[dict(vai='cha', at=0.5, text='Thiết Trụ, đời này không được quên ơn chú Tư!')], am=dict(nen=[['de', 0.08]], sfx=[['cop', 2.15, 0.35]], nhac='em', nhac_to=0.35))
# ---------- S12 đêm nằm nhìn cửa sổ ----------
shot('s12', dai=3.6, boicanh='trong-nha', gio='dem', bc=dict(bong=True),
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='nam', vi=[-0.95, -0.3], huong=90, cao=0.48, nghieng=True)], nhin=[[0, [2.4, 1.5, -0.9]]])),
     may=[dict(t=0, vi=[-2.3, 1.05, -0.55], nhin=[1.6, 1.15, -1.3], fov=44)], hk=dict(fade_vao=0.3),
     thoai=[dict(vai='vl', at=0.4, nghi=True, text='Thế giới bên ngoài… mình sắp được thấy rồi.')], am=dict(nen=[['de', 0.15]], sfx=[['cuoi-xa', 2.0, 0.3, 1.6]], nhac='em', nhac_to=0.3))
# ---------- S13 sáng hôm sau, dân làng mang quà ----------
DL = [('d1', 'dan-lang-1', [11.0, -9], [8.9, 0.7], 0.0), ('d2', 'dan-lang-2', [10.2, -10.5], [8.9, 1.5], 0.3), ('d3', 'dan-lang-3', [11.2, -12], [9.4, 2.3], 0.5), ('d4', 'dan-lang-4', [10.4, -13.5], [10.0, 0.2], 0.2), ('d5', 'dan-lang-1', [11.4, -15], [10.2, 1.2], 0.7)]
nv13 = {i: dict(ma=m, hd=[dict(hd='di', tu=a, den=b, t0=t, t1=t + 2.4, tay='cam'), dict(hd='dung', t0=t + 2.4, vi=b, huong=-90, tay='cam')], cam=[['qua', 'rightHand']], bieucam=[[0, dict(happy=0.5)]]) for i, m, a, b, t in DL}
nv13['me'] = dict(ma='me', hd=[dict(hd='dung', vi=[7.6, 1.5], huong=90, tay='chap'), dict(hd='dung', t0=1.6, vi=[7.6, 1.5], huong=90, tay='chap', cui=0.35)], nhin=[[0, 'nv:d1']], bieucam=[[0, dict(happy=0.7)]])
shot('s13a', dai=2.6, boicanh='nha-vuong', gio='sang', nv=nv13, may=[dict(t=0, vi=[15.5, 1.7, 5.5], nhin=[9.5, 1.0, -0.5], fov=44)],
     thoai=[dict(vai='dl1', nv='d2', at=0.5, text='Nhà họ Vương có phúc rồi!')], am=dict(nen=[['chim', 0.1], ['dam-dong', 0.12]], sfx=[['ga-gay', 0.1, 0.2]], nhac='lang', nhac_to=0.45))
shot('s13b', dai=2.4, boicanh='nha-vuong', gio='sang',
     nv=dict(g1=dict(ma='dan-lang-3', hd=[dict(hd='dung', vi=[12.0, 3.6], huong=-130, tay='khoanh')], nhin=[[0, [8, 1.2, 1.5]]], bieucam=[[0, dict(angry=0.3)]]),
             g2=dict(ma='dan-lang-1', hd=[dict(hd='tu-the', vi=[11.6, 3.2], huong=-140, tay='sau', p=dict(spine=[0.12, 0.2, 0.1]))], nhin=[[0, 'nv:g1'], [1.4, [8, 1.2, 1.5]]], bieucam=[[0, dict(angry=0.4, happy=0.2)]])),
     may=[dict(t=0, vi=[10.2, 1.55, 5.0], nhin=[11.8, 1.3, 3.4], fov=36)],
     thoai=[dict(vai='dl2', nv='g2', at=0.4, text='Hừ, gặp may thôi.')], am=dict(nen=[['chim', 0.08], ['dam-dong', 0.08]]))
# ---------- S14 quảng trường tiệc ----------
shot('s14', dai=5.4, boicanh='quang-truong', gio='chieu',
     nv=dict(tt=dict(ma='tam-to', hd=[dict(hd='di', tu=[7, 3.5], den=[3.5, 3.0], t0=0, t1=5.4, tay='cam', chuky=1.6)], cam=[['gay', 'rightHand', dict(rot=[0, 0, 0])]]),
             k1=dict(ma='dan-lang-2', hd=[dict(hd='dung', vi=[2.4, 3.6], huong=100, tay='chap', cui=0.4)], nhin=[[0, 'nv:tt']]),
             k2=dict(ma='dan-lang-3', hd=[dict(hd='dung', vi=[2.0, 2.4], huong=80, tay='chap', cui=0.3)], nhin=[[0, 'nv:tt']])),
     may=[dict(t=0, vi=[0, 16, 18], nhin=[0, 0, 0], fov=40, den=dict(vi=[-1.0, 3.0, 9.5], nhin=[3.0, 1.0, 2.5]))],
     thoai=[dict(vai='dan', at=0.6, text='Họ hàng từng khinh rẻ, đuổi cha cậu khỏi gia tộc… nay cũng kéo đến.')], am=dict(nen=[['dam-dong', 0.3]], nhac='le-hoi', nhac_to=0.5))
# ---------- S15–S18 đầu làng: Bác Cả, Vương Trác ----------
XE_SANG = [[0, 4.6, 4.2, 0], [10, 4.6, 4.2, 0]]
DL_BC = dict(hu=[dict(loai='xe-ngua', ten='xe', duong=XE_SANG, sang=True, mauNgua=0xe8e0d0)])
BC0 = dict(ma='bac-ca', hd=[dict(hd='di', tu=[3.6, 4.8], den=[2.6, 4.8], t0=0, t1=0.9, tay='sau'), dict(hd='dung', t0=0.9, vi=[2.6, 4.8], huong=-90, tay='chap', p=dict()), dict(hd='dung', t0=1.9, vi=[2.6, 4.8], huong=-90, tay='sau', p=dict(head=[-0.15, 0, 0]))], nhin=[[0, 'nv:cha']], bieucam=[[0, dict(happy=0.3, angry=0.2)]])
CHA_DL = dict(ma='cha', hd=[dict(hd='dung', vi=[0.6, 4.8], huong=90, tay='chap')], nhin=[[0, 'nv:bc']], bieucam=[[0, dict(happy=0.3, sad=0.2)]])
VL_DL = dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[-0.3, 5.6], huong=80)], nhin=[[0, 'nv:bc']])
shot('s15a', dai=2.8, boicanh='dau-lang', gio='chieu', **DL_BC, nv=dict(bc=BC0, cha=CHA_DL),
     may=[dict(t=0, vi=[1.9, 0.8, 8.6], nhin=[2.9, 1.5, 4.8], fov=34, den=dict(nhin=[2.6, 1.5, 4.8]))],
     thoai=[dict(vai='bc', nv='bc', at=1.0, text='Nhị đệ, chúc mừng.')], am=dict(nen=[['dam-dong', 0.15], ['gio', 0.1]], nhac='le-hoi', nhac_to=0.3))
shot('s15b', dai=2.4, boicanh='dau-lang', gio='chieu', **DL_BC,
     nv=dict(cha=dict(ma='cha', hd=[dict(hd='dung', vi=[0.6, 4.8], huong=90, tay='chap'), dict(hd='tu-the', t0=0.9, vi=[0.6, 4.8], huong=90, p=dict(handR=[-0.35, 0.95, 0.3], fingR='palm', elbowR=[-0.7, -0.3, 0], wristR=[0, 0, -0.5]))], nhin=[[0, 'nv:bc']], bieucam=[[0, dict(happy=0.35, sad=0.25)]]),
             bc=dict(ma='bac-ca', hd=[dict(hd='dung', vi=[2.6, 4.8], huong=-90, tay='sau')]), vl=VL_DL),
     may=[dict(t=0, vi=[2.9, 1.5, 5.35], nhin=dict(nv='cha', bo='dau', lech=[0, -0.08, 0]), fov=30)],
     thoai=[dict(vai='cha', nv='cha', at=0.4, text='Đại ca… mời vào.')], am=dict(nen=[['dam-dong', 0.12]]))
VT_XE = dict(ma='vuong-trac', hd=[dict(hd='tu-the', vi=[3.75, 4.0], cao=0.32, huong=-90, p=dict(handL=[0.3, 1.0, -0.1], fingL='cam', elbowL=[0.6, 0, -0.3]))])
shot('s16a', dai=0.8, boicanh='dau-lang', gio='chieu', **DL_BC,
     nv=dict(vt=dict(ma='vuong-trac', hd=[dict(hd='tu-the', vi=[3.95, 4.0], cao=0.32, huong=-90, p=dict(footR=[-0.1, 0.2, 0.18]), dao=dict()), dict(hd='tu-the', t0=0.3, vi=[3.95, 4.0], cao=0.32, huong=-90, p=dict(footR=[-0.1, 0.076, 0.25]))])),
     may=[dict(t=0, vi=[3.0, 0.38, 4.55], nhin=[3.75, 0.36, 4.0], fov=30)], hk=dict(rung=[[0.32, 0.15]]), am=dict(sfx=[['cop', 0.3, 0.4]], nhac='cang', nhac_to=0.35))
shot('s16b', dai=3.4, boicanh='dau-lang', gio='chieu', **DL_BC,
     nv=dict(vt={**VT_XE, 'nhin': [[0, [0, 1.3, 7]], [0.8, [-0.5, 1.3, 6.2]], [1.5, 'nv:vl']], 'bieucam': [[0, dict(angry=0.2)], [1.6, dict(happy=0.35, angry=0.35)]], 'gio_toc': [0.6, 0, 0.5]}, vl=VL_DL),
     may=[dict(t=0, vi=[2.4, 0.55, 5.6], nhin=dict(nv='vt', bo='dau', lech=[0, -0.15, 0]), fov=36), dict(t=1.5, vi=[2.4, 0.55, 5.6], nhin=dict(nv='vt', bo='dau', lech=[0, -0.15, 0]), fov=36, den=dict(fov=33.8))],
     thoai=[dict(vai='vt', nv='vt', at=1.55, text='Thằng ngốc này đi cũng chỉ phí công.')], am=dict(nen=[['gio', 0.12]]))
shot('s17', dai=4.0, boicanh='dau-lang', gio='chieu', **DL_BC,
     nv=dict(vt=dict(ma='vuong-trac', hd=[dict(hd='di', tu=[3.6, 5.9], den=[2.6, 5.4], t0=0, t1=0.9), dict(hd='dung', t0=0.9, vi=[2.6, 5.4], huong=-105, tay='sau', p=dict())], nhin=[[0, 'nv:vl:hong']], gat=[[2.6, -0.2]], bieucam=[[0, dict(happy=0.3, angry=0.3)]]),
             bc=dict(ma='bac-ca', hd=[dict(hd='dung', vi=[2.6, 4.8], huong=-100, tay='sau'), dict(hd='tay-vai', t0=1.0, vi=[2.6, 4.8], huong=-100, nv='vt', vai='phai', tay=None)], nhin=[[0, 'nv:vl:hong']], bieucam=[[0, dict(happy=0.5)]])),
     may=[dict(t=0, vi=[0.9, 1.3, 7.6], nhin=[2.6, 1.35, 5.1], fov=34)],
     thoai=[dict(vai='bc', nv='bc', at=1.3, text='Con ta đã được Đạo Hư thượng tiên để mắt tới.')], am=dict(nen=[['dam-dong', 0.1]]))
shot('s18', dai=3.4, boicanh='dau-lang', gio='chieu',
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[-0.3, 5.6], huong=150)], mat='may', nhin=[[0, 'may']], khong_chop=True, gio_toc=[0.5, 0, 0.3])),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=0, xa=0.9, cao=-0.02), nhin=dict(nv='vl', bo='dau', lech=[0, -0.02, 0]), fov=28, den=dict(fov=24.8), tuyen=True)],
     hk=dict(loc='saturate(0.6)'), am=dict(sfx=[['tim', 0.0, 0.7, 3.4]], nhac='im'))
# ---------- S19 lời thề ở góc sau quảng trường ----------
shot('s19a', dai=1.0, boicanh='quang-truong', gio='chang-vang', bc=dict(vang=True),
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='tu-the', vi=[10.3, -5.5], huong=90, p=dict(handR=[-0.2, 0.86, 0.12]))], dao={})),
     may=[dict(t=0, vi=[10.55, 0.95, -4.9], nhin=dict(nv='vl', bo='tayP'), fov=24)],
     am=dict(sfx=[['tim', 0.0, 0.4, 1.0]], nhac='dang', nhac_to=0.35))
S19 = json.loads(json.dumps(S[-1]['nv']))
S[-1]['nv']['vl']['hd'] = [dict(hd='tu-the', vi=[10.3, -5.5], huong=90, p=dict(handR=[-0.2, 0.86, 0.12], fingR='relax')), dict(hd='tu-the', t0=0.35, vi=[10.3, -5.5], huong=90, p=dict(handR=[-0.2, 0.86, 0.12], fingR='fist'), dao=dict(handR=[0.004, 0.004, 0, 9]))]
VL19 = dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[10.3, -5.5], huong=90, tay='nam-tay')], nhin=[[0, [11.3, 0.8, -5.5]], [1.0, 'nv:cha']], gat=[[2.55, 0.3]], bieucam=[[1.0, dict(angry=0.35)]])
CHA19 = dict(ma='cha', hd=[dict(hd='dung', vi=[11.35, -5.5], huong=-90, tay='cam')], nhin=[[0, 'nv:vl']], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.15)]])
shot('s19b', dai=4.2, boicanh='quang-truong', gio='chang-vang', bc=dict(vang=True), nv=dict(vl=VL19, cha=CHA19),
     may=[dict(t=0, vi=[12.05, 1.5, -5.05], nhin=dict(nv='vl', bo='dau', lech=[0, -0.08, 0]), fov=30), dict(t=1.9, vi=[12.05, 1.5, -5.05], nhin=dict(nv='vl', bo='dau', lech=[0, -0.08, 0]), fov=30, den=dict(fov=28.2))],
     thoai=[dict(vai='vl', nv='vl', at=1.1, text='Cha yên tâm. Con nhất định sẽ được chọn!')], am=dict(nhac='dang', nhac_to=0.45))
shot('s19c', dai=1.4, boicanh='quang-truong', gio='chang-vang', bc=dict(vang=True),
     nv=dict(cha={**CHA19, 'gat': [[0.3, 0.2]], 'bieucam': [[0, dict(sad=0.45, happy=0.25)]]}, vl=dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[10.3, -5.5], huong=90, tay='nam-tay')])),
     may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=-30, xa=0.85), nhin=dict(nv='cha', bo='dau'), fov=30)], am=dict(nhac='dang', nhac_to=0.45))
# ---------- S20 tiệc tan, Vương Trác thì thầm ----------
shot('s20a', dai=3.4, boicanh='quang-truong', gio='dem', bc=dict(vang=True), tat_den=[0.2, 3.2],
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[0, -3.4], huong=10, tay='nam-tay')], nhin=[[0, [0, 1.3, 2]]], bieucam=[[2.2, dict(blink=1)], [2.6, dict(blink=0, angry=0.2)]]),
             vt=dict(ma='vuong-trac', hd=[dict(hd='di', tu=[2.4, -2.6], den=[0.55, -3.25], t0=0, t1=1.3, tay='sau'), dict(hd='tu-the', t0=1.3, vi=[0.55, -3.25], huong=-80, tay='sau', p=dict(spine=[0.15, 0, -0.12]))], nhin=[[0, 'nv:vl']], bieucam=[[1.3, dict(happy=0.35, angry=0.3)]])),
     may=[dict(t=0, vi=[0.35, 1.45, -1.3], nhin=[0.25, 1.3, -3.3], fov=36)],
     thoai=[dict(vai='vt', nv='vt', at=1.45, to=0.8, text='Mày không có cái số đó đâu.')], am=dict(nen=[['de', 0.1]], nhac='tram', nhac_to=0.5))
shot('s20b', dai=2.0, boicanh='quang-truong', gio='dem', bc=dict(vang=True), tat_den=[-3.0, 1.6],
     nv=dict(vl=dict(ma='vuong-lam-15t', hd=[dict(hd='dung', vi=[0, -3.4], huong=10, tay='nam-tay')]),
             vt=dict(ma='vuong-trac', hd=[dict(hd='di', tu=[0.8, -3.6], den=[4.5, -8.5], t0=0, t1=2.0, tay='sau')])),
     may=[dict(t=0, vi=[-0.6, 1.5, -1.2], nhin=[2.5, 1.0, -7], fov=40)], am=dict(nen=[['de', 0.1]], nhac='tram', nhac_to=0.5))
# ---------- S21–S22 nửa tháng sau, lên đường ----------
shot('s21a', dai=1.2, boicanh='nha-vuong', gio='sang-suong', may=[dict(t=0, vi=[15.5, 1.6, 5.5], nhin=[8.5, 1.2, 1.2], fov=42)], hk=dict(fade_vao=0.8),
     chu=[dict(text='Nửa tháng sau', kieu='giua', tu=0.1, den=1.2)], am=dict(sfx=[['ga-gay', 0.2, 0.3]], nhac='im'))
shot('s21b', dai=4.4, boicanh='nha-vuong', gio='sang-suong', hu=[dict(loai='xe-ngua', ten='xe', duong=[[0, 10.6, -12, 0], [1.8, 10.6, 0.6, 0], [10, 10.6, 0.6, 0]], hi=[1.7, 2.3])],
     nv=dict(ct=dict(ma='chu-tu', theo='xe', hd=[dict(hd='tu-the', vi=[0.0, 1.1], cao=0.6, huong=0, p=dict(handL=[0.12, 1.0, 0.4], handR=[-0.12, 1.0, 0.4], fingL='fist', fingR='fist')), dict(hd='dung', t0=2.2, vi=[0.0, 1.1], cao=0.6, huong=-40, tay='vay')], nhin=[[0, [10.6, 1.5, 6]], [2.0, [8, 1.5, 1.5]]])),
     may=[dict(t=0, vi=[14.2, 1.5, 6.8], nhin=[9.8, 1.5, 0.6], fov=40)], hk=dict(rung=[[1.82, 0.12]]),
     thoai=[dict(vai='ct', nv='ct', at=2.3, text='Sáng mai Hằng Nhạc Phái tới nhận người. Đi ngay thôi!')], am=dict(sfx=[['vo-ngua-gap', 0.0, 0.5, 1.8], ['banh-xe', 0, 0.3, 1.8], ['ngua-hi', 1.75, 0.3]], nhac='lang', nhac_to=0.35))
ME_TRAO = dict(ma='me', hd=[dict(hd='tu-the', vi=[7.35, 1.5], huong=90, p=dict(handR=[-0.05, 1.0, 0.34], handL=[0.08, 1.0, 0.36], fingR='cam', fingL='cam'))], nhin=[[0, 'nv:vl']], bieucam=[[0, dict(sad=0.6, happy=0.2)]])
VL_NHAN = dict(ma='vuong-lam-15t', hd=[dict(hd='tu-the', vi=[7.95, 1.5], huong=-90, p=dict(handR=[-0.05, 0.98, 0.3], handL=[0.05, 0.98, 0.3], fingR='cam', fingL='cam'))], nhin=[[0, 'nv:me']], bieucam=[[0, dict(sad=0.4)]], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, -0.08, 0.05])]])
shot('s22a', dai=2.0, boicanh='nha-vuong', gio='sang-suong', nv=dict(me=ME_TRAO, vl=VL_NHAN),
     may=[dict(t=0, vi=[7.65, 1.5, 2.75], nhin=[7.65, 0.95, 1.5], fov=34)], am=dict(nhac='buon', nhac_to=0.45))
shot('s22b', dai=1.8, boicanh='nha-vuong', gio='sang-suong', nv=dict(me={**ME_TRAO, 'hd': [dict(hd='dung', vi=[7.35, 1.5], huong=90, tay='lau-mat')], 'bieucam': [[0, dict(sad=0.7, happy=0.3)]]}, vl=VL_NHAN),
     may=[dict(t=0, vi=dict(nv='me', bo='dau', goc=30, xa=0.9), nhin=dict(nv='me', bo='dau'), fov=30)],
     thoai=[dict(vai='me', nv='me', at=0.2, text='Áo mới, khoai nướng… con nhớ ăn.')], am=dict(nhac='buon', nhac_to=0.45))
shot('s22c', dai=2.8, boicanh='nha-vuong', gio='sang-suong',
     nv=dict(cha=dict(ma='cha', hd=[dict(hd='dung', vi=[7.1, 2.4], huong=70, tay='tau'), dict(hd='dung', t0=1.0, vi=[7.1, 2.4], huong=70, tay='cam')], nhin=[[0, 'nv:vl'], [2.1, [5, 1.5, 4]]], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.3)]], bieucam=[[0, dict(sad=0.3, angry=0.2)]]), vl={**VL_NHAN, 'nhin': [[0, 'nv:cha']]}),
     may=[dict(t=0, vi=[8.55, 1.5, 1.2], nhin=dict(nv='cha', bo='dau', lech=[0, -0.15, 0]), fov=32)],
     thoai=[dict(vai='cha', nv='cha', at=1.2, text='Không được chọn thì cứ về.')], am=dict(nhac='buon', nhac_to=0.45))
# ---------- S23 cha mẹ nhìn theo ở đầu làng ----------
XE_DI = dict(loai='xe-ngua', ten='xe', duong=[[0, 0.8, -6, 180], [4.4, 3.5, -30, 190], [6, 4, -36, 190]])
shot('s23a', dai=4.4, boicanh='dau-lang', gio='sang-suong', hu=[XE_DI],
     nv=dict(cha=dict(ma='cha', hd=[dict(hd='dung', vi=[-0.9, 4.2], huong=175, tay='cam')], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.3)]]),
             me=dict(ma='me', hd=[dict(hd='dung', vi=[0.7, 4.3], huong=180, tay='chap'), dict(hd='di', t0=1.6, tu=[0.7, 4.3], den=[0.75, 3.95], t1=2.3), dict(hd='dung', t0=2.3, vi=[0.75, 3.95], huong=180, tay='lau-mat')])),
     may=[dict(t=0, vi=[0.1, 1.55, 6.9], nhin=[0.6, 1.5, -6], fov=34, den=dict(fov=38))], am=dict(sfx=[['vo-ngua', 0, 0.2, 4.4]], nhac='buon', nhac_to=0.5))
shot('s23b', dai=2.6, boicanh='dau-lang', gio='sang-suong',
     nv=dict(cha=dict(ma='cha', hd=[dict(hd='dung', vi=[-0.9, 4.2], huong=175, tay='tau')], nhin=[[0, [2, 2, -30]]], cam=[['tau', 'rightHand', dict(rot=[1.5, 0, 0], khoi=0.45, lua=1.0)]], bieucam=[[0, dict(sad=0.5)]])),
     may=[dict(t=0, vi=dict(nv='cha', bo='dau', goc=90, xa=0.8), nhin=dict(nv='cha', bo='dau'), fov=30)], am=dict(nhac='buon', nhac_to=0.5))
# ---------- S24 trên xe, tiêu đề ----------
XE_NUI = dict(loai='xe-ngua', ten='xe', duong=[[0, -4, 20, 90], [8, 30, 20, 90]])
VL_XE = dict(ma='vuong-lam-15t', theo='xe', hd=[ngoi([0.25, 0.9, -0.2], -90, 'dui', p=dict(handL=[0.12, 0.9, 0.35], fingL='fist'))], cam=[['tay-nai', 'leftHand', dict(pos=[0.02, -0.08, 0.05])]], gio_toc=[-1.2, 0, 0])
shot('s24a', dai=2.6, boicanh='duong-lang', gio='sang', hu=[XE_NUI], nv=dict(vl={**VL_XE, 'nhin': [[0, [-30, 1.5, 24]]], 'bieucam': [[0, dict(sad=0.3)]]}),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-50, xa=1.2, cao=-0.1), nhin=dict(nv='vl', bo='dau', lech=[0, -0.1, 0]), fov=34)],
     thoai=[dict(vai='vt', at=0.5, vong=True, to=0.75, text='…không có cái số đó đâu.')], am=dict(sfx=[['vo-ngua', 0, 0.25, 2.6], ['banh-xe', 0, 0.25, 2.6]], nhac='tram', nhac_to=0.45))
shot('s24b', dai=2.4, boicanh='duong-lang', gio='sang', hu=[XE_NUI], nv=dict(vl={**VL_XE, 'nhin': [[0, [-30, 1.5, 24]], [0.7, [40, 3, 20]]], 'bieucam': [[0.9, dict(angry=0.45)]]}),
     may=[dict(t=0, vi=dict(nv='vl', bo='dau', goc=-20, xa=0.7, cao=-0.03), nhin=dict(nv='vl', bo='dau'), fov=30, den=dict(fov=26.4))], am=dict(sfx=[['vo-ngua', 0, 0.2, 2.4]], nhac='ket', nhac_to=0.55))
shot('s24c', dai=3.6, boicanh='duong-lang', gio='sang', hu=[dict(loai='xe-ngua', ten='xe', duong=[[0, -8, -6, 100], [3.6, 2, -8, 100]]), dict(loai='vet-sang', a=[20, 14, -40], b=[60, 22, -60], tu=0.8, den=1.6, co=2.5)],
     may=[dict(t=0, vi=[-4, 3.5, 12], nhin=[4, 2, -14], fov=40)], chu=[dict(text='TIÊN NGHỊCH', phu='Tập 1: Ly hương', kieu='tieu-de', tu=1.4, den=3.6)],
     am=dict(sfx=[['vut', 0.8, 0.4, 1.0], ['trong', 1.4, 0.6]], nhac='ket', nhac_to=0.6), hk=dict(fade_ra=0.3))
# ---------- S25 nhá tập sau ----------
shot('s25a', dai=4.4, boicanh='cong-nui', gio='sang-suong', may=[dict(t=0, vi=[0, 1.0, 6], nhin=[2, 8, -30], fov=40, den=dict(vi=[0.6, 2.4, 2.0]))], hk=dict(fade_vao=0.4),
     thoai=[dict(vai='dan', at=0.5, text='Thiết Trụ… liệu có được chọn?')], chu=[dict(text='Tập sau: Tiên nhân', kieu='nho', y=0.82, tu=2.2, den=4.4)],
     am=dict(nen=[['gio', 0.12]], sfx=[['trong-nho', 0.3, 0.3], ['trong-nho', 1.3, 0.3], ['chuong-cao', 2.2, 0.3, 2.5]], nhac='huyen', nhac_to=0.5))
shot('s25b', dai=0.8, boicanh='cong-nui', gio='sang-suong', may=[dict(t=0, vi=[0.6, 2.4, 2.0], nhin=[2, 8, -30], fov=40)], hk=dict(fade_vao=0.01, loc='brightness(0)'), am=dict(sfx=[['chuong', 0.0, 0.25, 2.0]], nhac='im'))

import sys; sys.path.insert(0, D); from _them import them; them(S)  # bản dài 5–6 phút
from _sua import sua_tap; sua_tap(S); from _loi import sua_loi; sua_loi(S)  # lỗi Mac báo sau render  # rà soát: dễ hiểu + hành động
from _mac import mac; mac(S)  # Mac sửa sau khi tự xem
for s in S:
    json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(dict(ma='tap-01', tieu_de='Tiên Nghịch — Tập 1: Ly hương', shots=[s['ma'] for s in S], them_cuoi=3), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's (trước khi khớp giọng)')
