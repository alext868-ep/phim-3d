# Giọng đọc theo vai (edge-tts) cho một tập: đọc shot/tap-NN/tap.json + sNN.json -> giong/tap-NN/*.mp3 + shot/tap-NN/giong.json
#   python giong.py tap-01
import sys, os, json, hashlib, subprocess, time, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FF = os.environ.get('FFMPEG') or (r'C:\ProgramData\chocolatey\bin\ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
FPS = 24
# vai: (giọng, tốc độ, cao độ, âm lượng) — tốc độ tăng ~20% cho nhịp thoại anime (áp cho cả 6 tập)
VAI = {
    'dan': ('vi-VN-NamMinhNeural', '+8%', '-12Hz', '+0%'),   # dẫn truyện: trầm, chậm
    'vl': ('vi-VN-NamMinhNeural', '+20%', '+14Hz', '+0%'),    # Vương Lâm 15 tuổi
    'cha': ('vi-VN-NamMinhNeural', '+12%', '-18Hz', '+0%'),   # cha: trầm, quê
    'me': ('vi-VN-HoaiMyNeural', '+10%', '-4Hz', '+0%'),      # mẹ: hiền
    'ct': ('vi-VN-NamMinhNeural', '+26%', '-4Hz', '+10%'),   # chú Tư: sang sảng
    'bc': ('vi-VN-NamMinhNeural', '+6%', '-14Hz', '+0%'),   # bác Cả: kẻ cả
    'vt': ('vi-VN-NamMinhNeural', '+16%', '+6Hz', '+0%'),     # Vương Trác: kiêu
    'vh': ('vi-VN-NamMinhNeural', '+30%', '+24Hz', '+0%'),   # Vương Hạo: nhanh, lanh lảnh
    'tsh': ('vi-VN-NamMinhNeural', '+16%', '-4Hz', '+0%'),    # Trương sư huynh: lạnh, ngắn
    'tam': ('vi-VN-NamMinhNeural', '+6%', '-10Hz', '+0%'),  # Tam sư huynh áo đen: vô cảm, đều
    'nu': ('vi-VN-HoaiMyNeural', '+14%', '+2Hz', '+0%'),      # nữ đệ tử, lạnh
    'gia': ('vi-VN-NamMinhNeural', '+2%', '-22Hz', '+0%'),  # trưởng lão già
    'dl1': ('vi-VN-HoaiMyNeural', '+26%', '+6Hz', '+0%'),    # dân làng nữ
    'dl2': ('vi-VN-NamMinhNeural', '+16%', '-8Hz', '-20%'),   # dân làng nam, xì xào
    'tm': ('vi-VN-NamMinhNeural', '-25%', '-48Hz', '+0%'),  # thi mị: giọng mờ đục
    'qn': ('vi-VN-NamMinhNeural', '-30%', '-30Hz', '+0%'),  # quái nhân da lam: tiếng lạ, ngập ngừng
    'alg': ('vi-VN-NamMinhNeural', '-14%', '-36Hz', '+5%'),  # ảo ảnh lão giả: trầm, uy
    'qt': ('vi-VN-NamMinhNeural', '-22%', '-60Hz', '+0%'),  # giọng trong quan tài: khàn đục, lạnh
    'tk': ('vi-VN-NamMinhNeural', '-24%', '-55Hz', '+0%'),  # thi khôi A Mộc: chậm rãi, khàn, âm u
    'nvu': ('vi-VN-NamMinhNeural', '-4%', '+16Hz', '-5%'),  # Ngô Vũ (nguyên anh tiểu nhân): giọng già trong thân đồng tử, yếu
    'tg': ('vi-VN-NamMinhNeural', '+0%', '-6Hz', '+0%'),  # đệ tử gác trận Thi Âm Tông: lạnh, nhạt
    'ldx': ('vi-VN-NamMinhNeural', '+12%', '+12Hz', '+0%'),  # Lâm Dịch (Lỗ quốc): thiếu niên, cung kính
    'tdd': ('vi-VN-NamMinhNeural', '+26%', '+8Hz', '+0%'),  # thanh niên dẫn đường: lắm lời, nhanh
    'mn': ('vi-VN-NamMinhNeural', '+4%', '-12Hz', '+0%'),  # Mộc Nhũng: tóc hạc mặt trẻ, lanh lợi
    'dtt': ('vi-VN-NamMinhNeural', '-20%', '-44Hz', '+5%'),  # Dạ Tự Tại (bóng khói): âm u, chậm, uy
    'dtt2': ('vi-VN-NamMinhNeural', '-8%', '-24Hz', '+0%'),  # Dạ Tự Tại hiện người: trầm, ưu hoài
    'ls': ('vi-VN-NamMinhNeural', '-6%', '+22Hz', '+0%'),  # La Sát: the thé, khàn như sắt cọ
    'lds': ('vi-VN-NamMinhNeural', '+4%', '-10Hz', '+5%'),  # Lâm Dịch sứ giả béo: sang sảng, khề khà
    'tho': ('vi-VN-NamMinhNeural', '+6%', '-4Hz', '+0%'),  # Trần Hoan (Hợp Hoan Tông): tà dị, mượt
    'tng': ('vi-VN-HoaiMyNeural', '-4%', '-6Hz', '+0%'),  # Trần Nghiên: thiếu phụ quyến rũ
    'lgt': ('vi-VN-NamMinhNeural', '-10%', '-20Hz', '+0%'),  # lão gầy Thiên Đạo Môn: lạnh, chậm
    'cmt': ('vi-VN-NamMinhNeural', '-14%', '-70Hz', '+10%'),  # Cự Ma tộc: vang như sấm, thô lỗ
    'tlb': ('vi-VN-NamMinhNeural', '-30%', '-40Hz', '-10%'),  # tiếng kêu dưới lòng đất: khàn, kéo dài, xa
    'tnah': ('vi-VN-NamMinhNeural', '+10%', '+8Hz', '+0%'),  # thanh niên áo hoa Thiên Đạo Môn: cợt nhả
    'tdm1': ('vi-VN-NamMinhNeural', '-4%', '-18Hz', '+5%'),  # sư huynh Thiên Đạo Môn: âm trầm
    'km': ('vi-VN-NamMinhNeural', '-8%', '-14Hz', '+0%'),  # Khải Minh: tiên phong đạo cốt, ôn tồn
    'vd': ('vi-VN-NamMinhNeural', '+14%', '+4Hz', '+0%'),  # Vương Đào gia nhân: nhanh nhảu
    'evd': ('vi-VN-HoaiMyNeural', '+10%', '+14Hz', '+0%'),  # em gái Vương Đào: tì nữ trẻ
    'vt24': ('vi-VN-NamMinhNeural', '-2%', '-8Hz', '+0%'),  # Vương Trác 24: trầm, tang thương
    'vhtt': ('vi-VN-NamMinhNeural', '+0%', '-16Hz', '+5%'),  # Vương Hạo trưởng thành: dày, u hoài
    'ttu': ('vi-VN-NamMinhNeural', '+4%', '-20Hz', '+5%'),  # Tứ thúc: giang hồ, gan góc
    'cvt': ('vi-VN-NamMinhNeural', '+2%', '-12Hz', '+0%'),  # cha Vương Trác: run rẩy
    'tdtk': ('vi-VN-NamMinhNeural', '-2%', '-24Hz', '+0%'),  # tập 53: trung niên Thiên Đạo Môn, tham, lạnh
    'tdna': ('vi-VN-NamMinhNeural', '+8%', '-8Hz', '+5%'),  # sư huynh Thiên Đạo Môn, hoảng
    'tdnu': ('vi-VN-HoaiMyNeural', '+4%', '-4Hz', '+0%'),  # sư tỷ Thiên Đạo Môn
    'tnk': ('vi-VN-NamMinhNeural', '+12%', '+0Hz', '+5%'),  # thanh niên kiếm quang, sợ
    'cq': ('vi-VN-NamMinhNeural', '+0%', '-4Hz', '+0%'),  # Chu Quyền, khách khí
    'dtmt': ('vi-VN-NamMinhNeural', '+6%', '+4Hz', '+0%'),  # đệ tử ma đạo trẻ, hằn học
    'lson': ('vi-VN-NamMinhNeural', '+14%', '+6Hz', '+5%'),  # tập 54: Lý Sơn, lanh chanh, hoảng
    'tnvp': ('vi-VN-NamMinhNeural', '-2%', '-14Hz', '+0%'),  # trung niên dẫn đầu, ôm quyền khách khí
    'tvp': ('vi-VN-NamMinhNeural', '+4%', '-2Hz', '+5%'),  # thanh niên Vô Phong Cốc, hừ lạnh
    'tat': ('vi-VN-NamMinhNeural', '-4%', '-6Hz', '+0%'),  # thanh niên áo trắng Phiêu Miểu Tông, thở dài
    'ngu': ('vi-VN-NamMinhNeural', '+10%', '-10Hz', '+5%'),  # quần chúng kêu khổ
    'hh': ('vi-VN-HoaiMyNeural', '+8%', '+6Hz', '+0%'),  # tập 55: nữ dẫn đầu Hợp Hoan Tông, run sợ
    'lgd': ('vi-VN-NamMinhNeural', '-6%', '-32Hz', '+0%'),  # lão giả đan Vô Phong Cốc, ngạo
    'lp': ('vi-VN-NamMinhNeural', '+0%', '-8Hz', '+0%'),  # Liễu Phong ~30
    'msh': ('vi-VN-NamMinhNeural', '-4%', '-26Hz', '+5%'),  # Mã sư huynh, âm trầm
    'tanh': ('vi-VN-NamMinhNeural', '-6%', '-24Hz', '+0%'),  # tập 57: Tân Hải lão tổ Phiêu Miểu, trầm giận
    'tqv': ('vi-VN-NamMinhNeural', '+2%', '-12Hz', '+5%'),  # Thượng Quan Vân: béo, cười cợt
    'pmd1': ('vi-VN-NamMinhNeural', '+6%', '-2Hz', '+0%'),  # đệ tử Phiêu Miểu quỳ
    'hmi': ('vi-VN-NamMinhNeural', '-8%', '-18Hz', '+0%'),  # Hư Mi chân nhân: điềm, cười
    'vps': ('vi-VN-NamMinhNeural', '+10%', '+2Hz', '+5%'),  # tập 58: đệ tử Vô Phong sống sót, run
    'lmd': ('vi-VN-NamMinhNeural', '-10%', '-30Hz', '+0%'),  # lão mặt đen Vô Phong Cốc, lạnh
    'vlg': ('vi-VN-NamMinhNeural', '-6%', '-20Hz', '+10%'),  # Vương Lâm giả (Thiên Huyễn Biến): tà, vang
    'tt1': ('vi-VN-NamMinhNeural', '+0%', '-8Hz', '+0%'), 'tt2': ('vi-VN-NamMinhNeural', '+6%', '+2Hz', '+5%'), 'tt3': ('vi-VN-NamMinhNeural', '+10%', '-4Hz', '+0%'), 'tt4': ('vi-VN-NamMinhNeural', '+4%', '-14Hz', '+0%'), 'tt5': ('vi-VN-NamMinhNeural', '+8%', '+6Hz', '+0%'), 'tt6': ('vi-VN-NamMinhNeural', '+12%', '-6Hz', '+5%'),  # tán tu
    'dhn': ('vi-VN-NamMinhNeural', '-10%', '-38Hz', '+5%'),  # Đằng Hoá Nguyên: lão tổ, trầm, uy, sát khí
    'na': ('vi-VN-NamMinhNeural', '-6%', '-30Hz', '+5%'),  # nguyên anh Đằng Hoá Nguyên: nhỏ, gắt
    'dl': ('vi-VN-NamMinhNeural', '+6%', '-2Hz', '+0%'), 'dga': ('vi-VN-NamMinhNeural', '-8%', '-28Hz', '+0%'), 'css': ('vi-VN-NamMinhNeural', '-10%', '-14Hz', '-5%'), 'ddg': ('vi-VN-NamMinhNeural', '+8%', '-6Hz', '+0%'),  # Đằng Lệ, Đằng Giáp/Ất, chủ sạp sách, đệ tử Đằng gia
    'th': ('vi-VN-NamMinhNeural', '+22%', '+10Hz', '+0%'),   # Trương Hổ: thật thà, nhanh
    'luu': ('vi-VN-NamMinhNeural', '+12%', '+4Hz', '+0%'),   # Lưu sư huynh 'Hoàng Thử Lang': âm dương quái khí
    'ton': ('vi-VN-NamMinhNeural', '+4%', '-20Hz', '+0%'),   # Tôn trưởng lão: già, gắt
    'by': ('vi-VN-NamMinhNeural', '+10%', '+0Hz', '-5%'),    # đệ tử áo trắng: lười, kiêu
    'kd': ('vi-VN-NamMinhNeural', '+18%', '-4Hz', '-10%'),
    'kd2': ('vi-VN-NamMinhNeural', '+24%', '+2Hz', '-5%'), 'kd3': ('vi-VN-NamMinhNeural', '+10%', '-12Hz', '+5%'), 'nkd': ('vi-VN-HoaiMyNeural', '+4%', '+12Hz', '+0%'),
    'th': ('vi-VN-NamMinhNeural', '-2%', '-4Hz', '-5%'), 'th28': ('vi-VN-NamMinhNeural', '+0%', '-18Hz', '+0%'), 'bt': ('vi-VN-NamMinhNeural', '-6%', '-24Hz', '+5%'),  # Tống Hành (the thé), Trương Hổ 28t, Bạch Triển
    'lt': ('vi-VN-NamMinhNeural', '+2%', '-20Hz', '+5%'), 'ds': ('vi-VN-NamMinhNeural', '+14%', '+4Hz', '+0%'), 'lln': ('vi-VN-NamMinhNeural', '+6%', '-26Hz', '+0%'), 'vts': ('vi-VN-NamMinhNeural', '-4%', '-10Hz', '+0%'),  # Liễu Tam, Dương Sâm, Lưu Lão Ngũ, Vương tiên sinh
    'vl4': ('vi-VN-NamMinhNeural', '-4%', '-6Hz', '+0%'), 'lh': ('vi-VN-NamMinhNeural', '+0%', '-14Hz', '+0%'), 'tp': ('vi-VN-HoaiMyNeural', '+6%', '+6Hz', '+0%'), 'tsd': ('vi-VN-HoaiMyNeural', '+12%', '+30Hz', '+0%'),  # Vương Lâm 24t, Lịch Hải, Từ Phi, tiểu sư đệ
    'tl': ('vi-VN-NamMinhNeural', '+18%', '+10Hz', '+0%'),  # Tiểu Lục: trai làng vui vẻ
    'pnt': ('vi-VN-NamMinhNeural', '-8%', '-34Hz', '+10%'), 'lvc': ('vi-VN-NamMinhNeural', '+0%', '-8Hz', '+5%'), 'lpn': ('vi-VN-HoaiMyNeural', '-6%', '-22Hz', '+5%'),
    'cbg': ('vi-VN-NamMinhNeural', '+8%', '-6Hz', '+5%'), 'tc': ('vi-VN-NamMinhNeural', '+0%', '-16Hz', '+0%'), 'tdn': ('vi-VN-NamMinhNeural', '-4%', '-30Hz', '+5%'), 'bd': ('vi-VN-NamMinhNeural', '-6%', '-38Hz', '+0%'), 'bd2': ('vi-VN-NamMinhNeural', '+4%', '-30Hz', '+0%'), 'bd3': ('vi-VN-NamMinhNeural', '-2%', '-45Hz', '+0%'), 'bdvh': ('vi-VN-NamMinhNeural', '+18%', '-16Hz', '+0%'), 'bdvl': ('vi-VN-NamMinhNeural', '+4%', '-26Hz', '+0%'),  # giọng khàn méo sau hoá hình hoá thanh đan   # ký danh quần chúng
}


def tts(text, vai, out):
    v, r, p, vol = VAI.get(vai, VAI['dan'])
    for i in range(6):
        subprocess.run([sys.executable, '-m', 'edge_tts', '--voice', v, f'--rate={r}', f'--pitch={p}', f'--volume={vol}', '--text', text, '--write-media', out], capture_output=True)
        if os.path.exists(out) and os.path.getsize(out) > 1000: return True
        time.sleep(8 + 6 * i)
    return False



# ---------- v2 (đạo diễn âm thanh 02/01/2027): bảng vai am/giong_vai.py + cảm xúc am/cam_xuc.py + đổi âm sắc formant ----------
# bật cho một tập: "am_v2": true trong tap.json (hoặc biến môi trường GIONG_V2=1). Tắt thì chạy như cũ.
sys.path.insert(0, HERE)


def tts_v2(text, vai, cam, out):
    from am import giong_vai as GVm, cam_xuc as CX, xu_ly as XL
    g, r, p, v, k, _ = GVm.lay(vai, VAI); dr, dp, dv, _, _ = CX.tham_so(cam)
    rs, ps, vs = GVm.fmt(r + dr, p + dp, v + dv); sr = 24000; parts = []
    from am import tts_ngoai as TN
    may, ten = TN.tach(g)
    for i, (menh, nghi) in enumerate(CX.chia_menh(text, cam)):
        if may:  # Piper/ VieNeu: tệp mệnh đã tạo theo lô (chuan_bi_ngoai); thiếu thì tạo lẻ
            w = out + f'.{i}.wav'; ti = cao_ti(g, p + dp)
            if not os.path.exists(w): TN.chay_lo(may, ten, [{'text': menh, 'toc': toc_ngoai(r + dr, ti), 'ra': w}])
            if not os.path.exists(w): return False
            a = pcm(w, sr); os.remove(w)
            if abs(ti - 1) > 1e-3: a = XL.doi_cao_do(a, ti, sr)
            a = a * 10 ** ((v + dv) / 100 * 0.5)
            nz = np.nonzero(np.abs(a) > 0.008)[0]
            if len(nz): a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
            parts += [a, np.zeros(int(nghi * sr))]; continue
        tmp = out + f'.{i}.mp3'
        for j in range(6):
            subprocess.run([sys.executable, '-m', 'edge_tts', '--voice', g, f'--rate={rs}', f'--pitch={ps}', f'--volume={vs}', '--text', menh, '--write-media', tmp], capture_output=True)
            if os.path.exists(tmp) and os.path.getsize(tmp) > 1000: break
            time.sleep(8 + 6 * j)
        else: return False
        a = pcm(tmp, sr); os.remove(tmp); nz = np.nonzero(np.abs(a) > 0.008)[0]
        if len(nz): a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        parts += [a, np.zeros(int(nghi * sr))]
    x = np.concatenate([np.zeros(int(0.05 * sr))] + parts + [np.zeros(int(0.1 * sr))])
    if abs(k - 1) > 1e-3: x = XL.doi_formant(x, k, sr)
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    subprocess.run([FF, '-v', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-q:a', '3', '-y', out], input=(x * 32767).astype(np.int16).tobytes(), check=True)
    return os.path.exists(out)


def cao_ti(g, hz):  # "±Hz" của bảng vai → tỉ lệ cao độ cho bộ đọc ngoài (không có tham số pitch)
    from am import tts_ngoai as TN
    return max(0.7, min(1.4, 1 + hz / TN.F0.get(g, 150.0)))


def toc_ngoai(r, ti=1.0):  # tốc độ % → length_scale (bù phần đổi cao độ làm đổi độ dài)
    return round(100 / (100 + r) * ti, 3)


def chuan_bi_ngoai(T, sd, gd, VAI_):
    """tạo trước theo LÔ mọi mệnh câu của vai dùng Piper/ VieNeu (một lần nạp mô hình cho cả tập)."""
    from am import giong_vai as GVm, cam_xuc as CX, tts_ngoai as TN
    lo = {}
    for ma in T['shots']:
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8'))
        for i, l in enumerate(S.get('thoai', [])):
            if not l.get('text'): continue
            vai = l.get('vai', 'dan'); say = l.get('doc', l['text']); cam = CX.doan(l); gv = GVm.lay(vai, VAI_)
            may, ten = TN.tach(gv[0])
            if not may: continue
            h = hashlib.md5(('v2|' + vai + '|' + say + '|' + cam + '|' + repr(gv)).encode()).hexdigest()[:10]
            out = os.path.join(gd, f'{ma}-{i}-v2-{h}.mp3')
            if os.path.exists(out): continue
            dr, dp = CX.tham_so(cam)[:2]; ti = cao_ti(gv[0], gv[2] + dp)
            for k, (menh, _) in enumerate(CX.chia_menh(say, cam)): lo.setdefault((may, ten), []).append({'text': menh, 'toc': toc_ngoai(gv[1] + dr, ti), 'ra': out + f'.{k}.wav'})
    for (may, ten), viec in lo.items():
        print('lô', may, ten, len(viec), 'mệnh'); TN.chay_lo(may, ten, viec)


def pcm(f, sr=24000):
    raw = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def main(tap):
    sd = os.path.join(HERE, 'shot', tap); gd = os.path.join(HERE, 'giong', tap); os.makedirs(gd, exist_ok=True)
    T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8'))
    v2 = T.get('am_v2') is True or bool(os.environ.get('GIONG_V2'))  # "tron" = chỉ trộn v2 với giọng cũ (không tạo lại giọng)
    if v2:
        from am import giong_vai as GVm, cam_xuc as CX
        chuan_bi_ngoai(T, sd, gd, VAI)
    old = {}
    gp = os.path.join(sd, 'giong.json')
    out = {}
    for ma in T['shots']:
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8'))
        lines = []; end = 0
        for i, l in enumerate(S.get('thoai', [])):
            if not l.get('text'): continue
            vai = l.get('vai', 'dan'); say = l.get('doc', l['text'])
            cam = CX.doan(l) if v2 else None
            if v2: h = hashlib.md5(('v2|' + vai + '|' + say + '|' + cam + '|' + repr(GVm.lay(vai, VAI))).encode()).hexdigest()[:10]
            else: h = hashlib.md5((vai + '|' + say + '|' + repr(VAI.get(vai))).encode()).hexdigest()[:10]
            f = os.path.join(gd, f'{ma}-{i}-{"v2-" if v2 else ""}{h}.mp3')
            if not os.path.exists(f) or os.path.getsize(f) < 1000:
                print('tts', ma, vai, cam or '', say); ok = tts_v2(say, vai, cam, f) if v2 else tts(say, vai, f)
                if not ok: print('LOI tts', ma, i); continue
            a = pcm(f); sr = 24000
            nz = np.nonzero(np.abs(a) > 0.01)[0]; s0 = nz[0] / sr if len(nz) else 0; s1 = nz[-1] / sr if len(nz) else len(a) / sr
            dur = s1 - s0
            per = sr // FPS; env = []
            for k in range(int(dur * FPS) + 1):
                seg = a[int(s0 * sr) + k * per: int(s0 * sr) + (k + 1) * per]
                env.append(float(np.sqrt((seg ** 2).mean())) if len(seg) else 0)
            mx = max(env) if env else 1
            env = [round(min(1, max(0, (e / mx - 0.06) * 1.4)), 3) for e in env]
            env = [round(0.25 * (env[j - 1] if j else e) + 0.5 * e + 0.25 * (env[j + 1] if j + 1 < len(env) else e), 3) for j, e in enumerate(env)]
            at = max(l.get('at', 0), end + 0.15 if lines else 0)
            lines.append({'at': round(at, 3), 'dur': round(dur, 3), 'cat': round(s0, 3), 'env': env, 'file': os.path.relpath(f, HERE).replace('\\', '/'), 'vai': vai, 'nv': l.get('nv'), 'text': l['text'], 'nghi': l.get('nghi', False), **({'cam': cam, 'may': (GVm.lay(vai, VAI)[0].split(':')[0] if ':' in GVm.lay(vai, VAI)[0] else 'edge')} if v2 else {})})
            end = at + dur
        dai = max(S.get('dai', 4), end + S.get('du', 0.6)); dai = int(-(-dai * FPS // 1)) / FPS
        out[ma] = {'dai': round(dai, 3), 'thoai': lines}
        print(ma, 'dai', round(dai, 2), 'thoai', len(lines))
    json.dump(out, open(gp, 'w', encoding='utf8'), ensure_ascii=False)
    print('tong', round(sum(v['dai'] for v in out.values()), 1), 's')
    try:  # nhép miệng theo âm tiết tiếng Việt → thêm 'vis' cho từng câu (engine tự dùng; phim-my-thuat lượt 31)
        import importlib.util as _iu; _sp = _iu.spec_from_file_location('viseme_vi', os.path.join(HERE, 'de-xuat', 'viseme_vi.py')); _vm = _iu.module_from_spec(_sp); _sp.loader.exec_module(_vm); _vm.main(tap, True)
    except Exception as e: print('viseme bỏ qua:', e)


if __name__ == '__main__':
    main(sys.argv[1])
