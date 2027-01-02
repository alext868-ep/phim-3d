# Cảnh đánh (phim-canh-danh 03/01/2027): khối NỔ tập 55 — sóng băng cực cảnh (engine/hoabang.js song-bang). _viet.py gọi sau _mac.py nên chạy lại bộ sinh không mất.
#   s24: thay chuỗi vòng man-sang giả sóng bằng song-bang thật — vòng sóng lam thẫm lan trên đất, đệ tử Vô Phong Cốc đóng băng đúng lúc sóng chạm tới (xa thì muộn).
#   s25: "gió hoá tinh thể lam rơi từ trời" — mưa tinh thể + đất phủ băng lấp lánh.
def danh(S):
    s = {x['ma']: x for x in S}
    if 's24' in s:
        x = s['s24']; vs = [h for h in x.get('hu', []) if h.get('loai') == 'man-sang']
        if len(vs) >= 2:
            a, b = vs[0], vs[-1]; toc = (b['r'] - a['r']) / max(0.1, b['tu'] - a['tu']); r0 = a['r'] - toc * a['tu']
            x['hu'] = [h for h in x['hu'] if h.get('loai') != 'man-sang'] + [dict(loai='song-bang', tam=a['vi'], tu=round(max(0, -r0 / toc), 3), toc=round(toc, 2), r=max(45, b['r']), mau=[0.32, 0.52, 1.0])]
    if 's25' in s:
        x = s['s25']; x.setdefault('hu', []).append(dict(loai='song-bang', tam=[0, 0, 0], tu=-20, toc=14, r=40, mua=[0, x.get('dai', 5)]))
