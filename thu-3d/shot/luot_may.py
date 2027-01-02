# Trong engine, mỗi mốc `may` là một CÚ CẮT; muốn máy lướt phải ghi `den`. luot(S): nối mốc toạ độ liền nhau (cách > 0,3 s) thành lướt.
# Muốn cắt thật giữa hai góc: ghi hai mốc t và t+0.001.
def luot(S):
    for x in S:
        M = x.get('may')
        if not isinstance(M, list): continue
        for a, b in zip(M, M[1:]):
            if 'den' in a or 'kieu' in a or 'kieu' in b or 'vi' not in b or b['t'] - a.get('t', 0) <= 0.3: continue
            if type(a['vi']) != type(b['vi']): continue
            if isinstance(a['vi'], dict) and a['vi'].get('nv') != b['vi'].get('nv'): continue  # hai người khác nhau: cắt, không bay máy từ người này sang người kia
            a['den'] = {k: b[k] for k in ('vi', 'nhin', 'fov') if k in b}
            if isinstance(a['vi'], list) and sum((p - q) ** 2 for p, q in zip(a['vi'], b['vi'])) > 0.6: a['tuyen'] = True
