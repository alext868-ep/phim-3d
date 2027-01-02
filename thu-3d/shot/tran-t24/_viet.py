# (03/01/2027: thoại theo kịch bản BẢN CŨ của tác giả — kich-ban/tap-24.md sau khi viết lại tập 22–31)
# KHỐI ĐÁNH TẬP 24 VIẾT LẠI BẰNG CÔNG THỨC (phim-canh-danh lượt 7) — Triệu Long (Liên hoa kiếm khí) vs Liễu Phong (Thuỷ mạc phản xạ), chương 48.
# Thay cho s26–s43 của shot/tap-24 (bản cũ: 18 shot ~88 s, mỗi shot một góc tĩnh, quay chậm tràn lan). Giữ ĐỦ thoại + thứ tự biến cố nguyên tác:
#   Triệu Long tụ liên hoa kiếm khí → chưởng môn/ Mã trưởng lão/ Đạo Hư/ Vương Trác bình luận → 'cẩn thận!' → mưa kiếm khí → 'Thuỷ mạc!' (lùi, màn nước)
#   → Âu Dương bình luận trong lúc kiếm khí chìm vào màn nước → 'có đi có lại…' → phản xạ; Triệu Long ném bùa thành sương đen → vẫn bị xuyên thủng, văng khỏi đài → dẫn chuyện.
# Chạy: python shot/tran-t24/_viet.py && python giong.py tran-t24 · Mac: node dung_tap.mjs tran-t24 --w 854 --h 480 → so với T24 cũ (108–200 s).
# Đạt → phim-3d thay s26–s43 trong shot/tap-24 bằng khối này (import S từ tệp này), sửa _mac.py (s43 không còn) rồi tạo giọng lại.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..'))
from tran_dau import tran_kich_ban, kiem_nhip

TL, LP = 'trieu-long', 'nam-thuy-linh-can'
HN = dict(loai='dam-nguoi', tam=[-6.2, 1.0], n=36, r=2.2, dx=0.8, dz=1.6, huong=90)
HD = dict(loai='dam-nguoi', tam=[6.2, 1.0], n=30, r=2.2, dx=0.8, dz=1.6, huong=-90)
NEN = dict(boicanh='thuong-tung', gio='sang', bc={}, hu=[HN, HD], quan_chung=10, quan_chung_mau=[[0.1, 0.1, 0.12], [0.95, 0.95, 0.97], [0.75, 0.18, 0.14], [0.5, 0.2, 0.62]],
           dienanh=dict(tm='agx', tp=1.22, bh=1.3, fill=1.2, mat_max=0.72, den=0.018, bloom=dict(manh=0.45)))
def dung(ma, vi, h, tay='sau', **k): return dict(ma=ma, hd=[dict(hd='dung', vi=vi, huong=h, tay=tay)], **k)
XEM = dict(cm=dung('chuong-mon', [-5.2, -1.6], 80), ma=dung('ma-truong-lao', [-5.4, -0.8], 80), dh=dung('dao-hu', [-5.6, -2.4], 80), vt=dung('vuong-trac-21t', [-6.2, -1.8], 80, 'buong'),
           th2=dung('ton-hao', [-6.6, -1.2], 80, 'buong'), ad=dung('au-duong', [5.2, -1.6], -90, bieucam_co=dict(happy=0.3)), tnb=dung('trung-nien-huyen-dao', [6.8, 3.0], -100),
           vl=dict(ma='vuong-lam-20t-ao-do', hd=[dict(hd='dung', vi=[-5.2, 3.2], huong=80, tay='buong')], cam=[['cu-phu', 'upperChest', dict(pos=[0, 0.1, -0.16], rot=[0, 0, 0.5])]]),
           ton=dung('ton-dai-tru', [-5.0, 2.4], 80))
def SEN(**k): return dict(loai='sen-kiem', nv='tl', n=9, **k)
def TM(**k): return dict(loai='thuy-mac', nv='lp', huong=[-1, 0], dich='tl', **k)
BUA = [dict(loai='vat-bay', ten='bua-vang', duong=[[0.3, -2.8, 1.4, 0], [0.8, -2.0 + i * 0.1, 1.2 + (i % 3) * 0.3, -0.6 + i * 0.12]], cung=0.3, xoay=5, co=1.6) for i in range(10)]
NHIP = [
    dict(loai='dao-dau', dai=3.6),
    dict(loai='tu-luc', ai='a', quyet='kiem-quyet', dai=4.0, hu=[SEN(tu=0.6)],
         thoai=[dict(vai='gia', nv='cm', text='Liên hoa kiếm ý của Triệu Long — đã có uy lực trung phẩm. Không tệ.')]),
    dict(loai='dao-dau', dai=4.0, hu=[SEN(tu=-5)],
         thoai=[dict(vai='bc', nv='ma', text='Ha ha! Chưởng môn sư huynh — Triệu Long là đệ tử đắc ý nhất của ta! Thiên tư vốn không tệ, quý hơn là khổ luyện. Môn liên hoa kiếm khí này nó tự chọn ở Tàng Kinh Các — luyện năm năm, cuối cùng tới cảnh giới trung phẩm!')]),
    dict(loai='dao-dau', dai=4.0, hu=[SEN(tu=-5)],
         thoai=[dict(vai='gia', nv='dh', text='Liên hoa kiếm khí vốn nổi tiếng về công kích — các ngươi xem cho kỹ, học hỏi nhiều vào. Cơ hội thế này hiếm lắm!'),
                dict(vai='vt', nv='vt', nghi=True, text='Liên hoa kiếm khí? Hừ — tiểu gia cũng biết. Đợi ta luyện năm năm — nhất định hơn hắn.'),
                dict(vai='kd3', nv='th2', nghi=True, text='Triệu sư huynh ngày thường chẳng nói mấy câu… không ngờ liên hoa kiếm khí đã luyện tới mức này.')]),  # S24-29a
    dict(loai='ban', ai='a', so_don=4, dap='do', dai=3.4, khong_kiem_khi=True, hu=[SEN(tu=-5, ban=[0.4, 3.4], dich='lp')],
         thoai=[dict(vai='kd3', nv='tl', text='Liễu sư đệ — liên hoa kiếm khí của ta uy lực rất lớn, cẩn thận!')]),
    dict(loai='phong', ai='b', quyet='ket-an', lui=1.2, dai=3.2, hu=[TM(tu=0.2), SEN(tu=-5, ban=[0, 3.2], dich=[2.0, 1.6, 0.0])],
         thoai=[dict(vai='tsh', nv='lp', text='Thuỷ mạc!')]),
    dict(loai='ban', ai='a', so_don=5, dap='hut', dai=4.0, khong_kiem_khi=True, hu=[TM(tu=-5, hut=[0, 20]), SEN(tu=-5, ban=[0, 20], dich=[2.0, 1.6, 0.0])],
         thoai=[dict(vai='bc', nv='ad', text='Liên hoa kiếm khí của Hằng Nhạc rất khó luyện — vậy mà Triệu Long luyện tới cảnh giới này, uy lực rất mạnh. Sau này các ngươi gặp phải — nhớ kỹ: không địch nổi thì lui ngay. Còn muốn thắng — trừ phi các ngươi có thuỷ linh căn như Liễu Phong; khi ấy thuộc tính thuỷ trong trời đất tuỳ các ngươi điều động.')]),
    dict(loai='tu-luc', ai='b', quyet='kiem-chi', dai=3.2, hu=[TM(tu=-5)],
         thoai=[dict(vai='tsh', nv='lp', text='Triệu sư huynh — có đi có lại mới toại lòng nhau. Liên hoa kiếm khí này — huynh đỡ thử xem!')]),
    dict(loai='phong', ai='a', quyet='chuong', dai=3.6, hu=[TM(tu=-5, phan=[0.3, 3.6])] + BUA + [dict(loai='suong-den', nv='tl', tu=1.0, an=99)]),
    dict(loai='khung', ai='b', dai=3.6, den=[-6.0, 0.3], san=0, hu=[TM(tu=-5, phan=[0, 0.9]), dict(loai='suong-den', nv='tl', tu=-5, an=99)]),
    dict(loai='du-am', ai='b', dai=4.0, khong_cat_noi=True,
         thoai=[dict(vai='dan', text='Trên người một lỗ nhỏ xuyên qua — may không trúng chỗ hiểm, không nguy tới tính mạng.')]),
]
S = tran_kich_ban('k', a=dict(id='tl', ma=TL, vi=[-1.6, 0.0], mau='luc'), b=dict(id='lp', ma=LP, vi=[1.6, 0.0], mau='lam'), nhip=NHIP, nen=NEN, cao=0.6, xem=XEM, seed=48, ben=1)

for _s in S:  # Mac 02/01 23:24: cận Âu Dương ở kg bị lan can che mặt → góc bên kia (giữ khi dựng lại)
    if _s['ma'] == 'kg':
        for _m in _s.get('may', []):
            if _m.get('kieu') == 'can' and _m.get('nv') == 'ad' and _m.get('goc') == -30: _m.update(ong=70, goc=35)

if __name__ == '__main__':
    for s in S: json.dump(s, open(os.path.join(D, s['ma'] + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(dict(ma='tran-t24', tieu_de='Tiên Nghịch — Tập 24: khối đánh viết lại (tran_kich_ban)', shots=[s['ma'] for s in S]), open(os.path.join(D, 'tap.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    loi, so = kiem_nhip(S)
    print(len(S), 'shot', round(sum(s['dai'] for s in S), 1), 's ·', so, '· lỗi:', loi or 'không')
