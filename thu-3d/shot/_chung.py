# Công cụ rà soát dùng chung cho các tập (gọi trong shot/tap-NN/_sua.py)
def _vi(S, ma): return [s['ma'] for s in S].index(ma)

def chen(S, sau, ma, **k):
    """Chèn shot mới ngay sau shot `sau` (và sau các shot đã chèn trước đó cho cùng `sau`)."""
    k['ma'] = ma; i = _vi(S, sau) + 1
    while i < len(S) and S[i].get('_sau') == sau: i += 1
    k['_sau'] = sau; S.insert(i, k); return k

def cat(S, *mas):
    for ma in mas: S.pop(_vi(S, ma))

def ten(S, ma, text, tu=0.3, den=None):
    """Chú thích tên/quan hệ nhân vật lần đầu xuất hiện (chữ góc trên-trái)."""
    s = S[_vi(S, ma)]; s.setdefault('chu', []).append(dict(text=text, kieu='goc', tu=tu, den=den if den is not None else tu + 3.2))

def sua(S, ma, va=None, cham=None, hu=None, rung=None, loe=None, toc=None, tan_anh=None, sfx=None, nhac=None, **k):
    """Thêm khung va chạm / quay chậm / hiệu ứng / tiếng vào shot có sẵn."""
    s = S[_vi(S, ma)]; hk = s.setdefault('hk', {})
    if va: hk.setdefault('va', []).extend(va)
    if rung: hk.setdefault('rung', []).extend(rung)
    if loe: hk.setdefault('loe', []).extend(loe)
    if toc: hk['toc'] = toc
    if tan_anh: hk.setdefault('tan_anh', []).extend(tan_anh)
    if cham: s['cham'] = cham
    if hu: s.setdefault('hu', []).extend(hu)
    if sfx: s.setdefault('am', {}).setdefault('sfx', []).extend(sfx)
    if nhac: s.setdefault('am', {}).update(nhac)
    s.update(k); return s

def xong(S):
    for s in S: s.pop('_sau', None)

def lay(S, ma): return S[_vi(S, ma)]

def doi_sau(S, ma, sau):
    """Chuyển shot `ma` xuống ngay sau shot `sau` (sửa thứ tự thời gian)."""
    s = S.pop(_vi(S, ma)); S.insert(_vi(S, sau) + 1, s)
