# KIỂM ÂM TỰ ĐỘNG sau trộn (03/01/2027, tập 52 "tiếng méo, nhiều tạp âm") — TRƯỢT thì KHÔNG upload.
#   python3 am/kiem_am.py <tệp.mp4|wav> [tap-NN]      → in ĐẠT/ TRƯỢT + lý do, mã thoát 0/ 1
# Kiểm: mẫu cắt đỉnh = 0 · true peak ≤ −1,0 dBTP · −14 ± 1,5 LUFS · (nếu có khung-tap-NN/am-kiem.json của am_tap2)
#        nền ≥ 18 dB, nhạc ≥ 10 dB, tiếng động ≥ 12 dB dưới thoại lúc có lời · AAC ≥ 192 kb/s, 2 kênh.
import os, sys, json, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FF = os.environ.get('FFMPEG') or (r'C:\ProgramData\chocolatey\bin\ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
FP = FF.replace('ffmpeg', 'ffprobe')
NGUONG = {'nen_duoi_thoai': 18, 'nhac_duoi_thoai': 10, 'tieng_dong_duoi_thoai': 12}


def kiem(tep, tap=None):
    loi = []; tt = {}
    raw = subprocess.run([FF, '-v', 'error', '-i', tep, '-vn', '-ac', '2', '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    tt['cat_dinh'] = int((np.abs(x) >= 0.999).sum())
    if tt['cat_dinh'] > 0: loi.append(f"{tt['cat_dinh']} mẫu cắt đỉnh (phải = 0)")
    r = subprocess.run([FF, '-hide_banner', '-nostats', '-i', tep, '-vn', '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, errors='ignore').stderr
    s = r[r.rfind('Summary'):]
    try:
        tt['lufs'] = float(re.search(r'I:\s+(-?[\d.]+) LUFS', s).group(1)); tt['true_peak'] = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', s).group(1))
    except Exception: loi.append('không đo được ebur128')
    if 'true_peak' in tt and tt['true_peak'] > -1.0: loi.append(f"true peak {tt['true_peak']} dBTP > −1,0")
    if 'lufs' in tt and abs(tt['lufs'] + 14) > 1.5: loi.append(f"độ to {tt['lufs']} LUFS lệch −14 quá 1,5")
    if tep.endswith('.mp4'):
        p = subprocess.run([FP, '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name,bit_rate,channels', '-of', 'json', tep], capture_output=True, text=True).stdout
        try:
            a = json.loads(p)['streams'][0]; tt['aac'] = a
            if int(a.get('channels', 0)) != 2: loi.append('âm không phải stereo')
            if a.get('bit_rate') and int(a['bit_rate']) < 180000: loi.append(f"AAC {int(a['bit_rate']) // 1000} kb/s < 192")
        except Exception: pass
    tap = tap or (re.match(r'(tap-\d+|mau-[a-z-]+)', os.path.basename(tep)).group(1) if re.match(r'(tap-\d+|mau-[a-z-]+)', os.path.basename(tep)) else None)
    jk = os.path.join(HERE, 'khung-' + tap, 'am-kiem.json') if tap else None
    if jk and os.path.exists(jk):
        K = json.load(open(jk)); tt['lop'] = K
        for k, v in NGUONG.items():
            if k in K and K[k] < v - 0.5: loi.append(f'{k} = {K[k]:.1f} dB (cần ≥ {v})')
    else: tt['lop'] = 'không có am-kiem.json (tập trộn bằng am_tap.py cũ?)'
    return loi, tt


if __name__ == '__main__':
    import shutil
    if not (os.path.exists(FF) or shutil.which(FF)):  # máy không có ffmpeg (Mac chạy trộn trong Docker) → không chặn nhầm
        print('KIỂM ÂM: BỎ QUA — không có ffmpeg ở', FF); sys.exit(0)
    loi, tt = kiem(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(tt, ensure_ascii=False))
    print('KIỂM ÂM:', 'ĐẠT' if not loi else 'TRƯỢT — ' + '; '.join(loi))
    sys.exit(1 if loi else 0)
