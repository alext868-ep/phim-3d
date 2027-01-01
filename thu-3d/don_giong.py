# Xoá mp3 giọng không còn được giong.json của tập tham chiếu (sau khi đổi giọng/thoại).  python don_giong.py tap-02 tap-03 ...
import os, sys, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
for tap in sys.argv[1:]:
    G = json.load(open(os.path.join(HERE, 'shot', tap, 'giong.json'), encoding='utf8'))
    dung = {os.path.normpath(os.path.join(HERE, l['file'])) for v in G.values() for l in v['thoai']}
    xoa = [f for f in glob.glob(os.path.join(HERE, 'giong', tap, '*.mp3')) if os.path.normpath(f) not in dung]
    for f in xoa: os.remove(f)
    print(tap, 'giữ', len(dung), 'xoá', len(xoa), 'dài', round(sum(v['dai'] for v in G.values()), 1), 's')
