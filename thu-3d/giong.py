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


def pcm(f, sr=24000):
    raw = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def main(tap):
    sd = os.path.join(HERE, 'shot', tap); gd = os.path.join(HERE, 'giong', tap); os.makedirs(gd, exist_ok=True)
    T = json.load(open(os.path.join(sd, 'tap.json'), encoding='utf8'))
    old = {}
    gp = os.path.join(sd, 'giong.json')
    out = {}
    for ma in T['shots']:
        S = json.load(open(os.path.join(sd, ma + '.json'), encoding='utf8'))
        lines = []; end = 0
        for i, l in enumerate(S.get('thoai', [])):
            if not l.get('text'): continue
            vai = l.get('vai', 'dan'); say = l.get('doc', l['text'])
            h = hashlib.md5((vai + '|' + say + '|' + repr(VAI.get(vai))).encode()).hexdigest()[:10]
            f = os.path.join(gd, f'{ma}-{i}-{h}.mp3')
            if not os.path.exists(f) or os.path.getsize(f) < 1000:
                print('tts', ma, vai, say); ok = tts(say, vai, f)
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
            lines.append({'at': round(at, 3), 'dur': round(dur, 3), 'cat': round(s0, 3), 'env': env, 'file': os.path.relpath(f, HERE).replace('\\', '/'), 'vai': vai, 'nv': l.get('nv'), 'text': l['text'], 'nghi': l.get('nghi', False)})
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
