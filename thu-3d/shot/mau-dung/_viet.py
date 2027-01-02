# Đoạn mẫu DỰNG v2 (phim-dung-phim 03/01/2027): trích Tập 46 s29–s35 (~59 s) — ngoài trung tâm → trong pho tượng, Ngô Vũ kể dài (15–17 s/câu),
# Vương Lâm hỏi vặn, xen cảnh phế tích, kết câu sốc. Shot GIỮ NGUYÊN như tập gốc; chỉ khác: tap.json "dung_v2": true → engine/dungphim.js dựng lại nhịp,
# dung_tap.mjs ghép có móc câu + thẻ tiêu đề + chuyển cảnh + thẻ "Tập sau". So sánh: cùng đoạn trong tap-46-nhap.mp4 (dựng cũ).
# Sinh lại: python shot/mau-dung/_viet.py  (chép shot + giọng từ tập gốc; không cần tạo giọng mới)
import json, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(HERE, '..', 'tap-46')
SHOTS = ['s29', 's30', 's31', 's32', 's33', 's34', 's34b', 's35']
G = json.load(open(os.path.join(GOC, 'giong.json'), encoding='utf8'))
for m in SHOTS: shutil.copyfile(os.path.join(GOC, m + '.json'), os.path.join(HERE, m + '.json'))
def ghi(p, o):
    with open(os.path.join(HERE, p), 'w', encoding='utf8', newline='\n') as f: json.dump(o, f, ensure_ascii=False, indent=1); f.write('\n')
ghi('giong.json', {m: G[m] for m in SHOTS if m in G})  # đường dẫn giọng trỏ thẳng giong/tap-46/… (không chép mp3)
ghi('tap.json', {'ma': 'mau-dung', 'tieu_de': 'Tiên Nghịch — Tập 46: Ngô Vũ', 'nguon': 'tap-46', 'them_cuoi': 3, 'shots': SHOTS,
                 'dung_v2': True, 'tap_sau': 'Thi Âm Tông'})
print('mau-dung:', len(SHOTS), 'shot')
