# Bộ đọc NGOÀI edge-tts (chạy cục bộ, miễn phí, giấy phép cho thương mại — xem thu-3d/GIAY-PHEP.md mục "Giọng"):
#   piper:<tên mô hình>   Piper (chương trình piper1-gpl, GPL-3.0 — chỉ dùng công cụ, âm thanh tạo ra không bị GPL ràng buộc)
#   vieneu:<tên giọng>    VieNeu-TTS v3 Turbo (Apache-2.0)
# Mỗi bộ đọc chạy trong venv riêng NGOÀI repo; một lô = một lần nạp mô hình cho cả tập.
# Biến môi trường (mặc định theo máy):
#   PIPER_PY   python có gói piper-tts   (Win: C:/Users/Administrator/tts-venv/Scripts/python.exe · Mac: ~/tts-venv/bin/python)
#   PIPER_DIR  thư mục mô hình .onnx     (Win: C:/Users/Administrator/tts-tai/piper · Mac: ~/tts-giong/piper)
#   VIENEU_PY  python có gói vieneu      (Win: C:/Users/Administrator/vieneu-venv/Scripts/python.exe · Mac: ~/vieneu-venv/bin/python)
import os, json, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WIN = os.name == 'nt'; NHA = os.path.expanduser('~')


def _dd(bien, win, mac):
    return os.environ.get(bien) or (win if WIN else os.path.join(NHA, mac))


PIPER_PY = _dd('PIPER_PY', 'C:/Users/Administrator/tts-venv/Scripts/python.exe', 'tts-venv/bin/python')
PIPER_DIR = _dd('PIPER_DIR', 'C:/Users/Administrator/tts-tai/piper', 'tts-giong/piper')
VIENEU_PY = _dd('VIENEU_PY', 'C:/Users/Administrator/vieneu-venv/Scripts/python.exe', 'vieneu-venv/bin/python')
F0 = {'piper:vi_VN-vais1000-medium': 270.0, **{'vieneu:' + n: 215.0 for n in ('Trúc Ly', 'Mai Anh', 'Thùy Dung', 'Ngọc Huyền', 'Ngọc Trân', 'Ngọc Linh', 'Đoan Trang', 'Thục Đoan', 'Mỹ Duyên', 'Quỳnh Anh', 'Kim Thanh')}}  # cao độ gốc (Hz) để đổi "±Hz" của bảng vai thành tỉ lệ


def tach(g):
    """'piper:vi_VN-vais1000-medium' → ('piper', 'vi_VN-vais1000-medium'); giọng edge-tts → (None, g)."""
    return tuple(g.split(':', 1)) if ':' in g else (None, g)


_CO = {}


def co_san(may):
    """máy này có bộ đọc chưa (venv + gói + mô hình) — kiểm bằng đường dẫn, không nạp mô hình."""
    if may not in _CO:
        import glob
        py = PIPER_PY if may == 'piper' else VIENEU_PY; goc = os.path.dirname(os.path.dirname(py)); goi = 'piper' if may == 'piper' else 'vieneu'
        if not os.path.isabs(py):  # python hệ thống (vd trong Docker phim-render:am): thử import
            ok = subprocess.run([py, '-c', f'import {goi}'], capture_output=True).returncode == 0
        else:
            ok = os.path.exists(py) and bool(glob.glob(os.path.join(goc, 'Lib', 'site-packages', goi)) + glob.glob(os.path.join(goc, 'lib', 'python*', 'site-packages', goi)))
        if may == 'piper': ok = ok and bool(glob.glob(os.path.join(PIPER_DIR, '*.onnx')))
        _CO[may] = ok
    return _CO[may]


def chay_lo(may, giong, viec):
    """viec = [{'text', 'toc' (length_scale), 'ra' (wav)}] — tạo hết trong một tiến trình. Trả về số tệp có sau khi chạy."""
    can = [v for v in viec if not (os.path.exists(v['ra']) and os.path.getsize(v['ra']) > 1000)]
    if can:
        f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf8'); json.dump({'giong': giong, 'viec': can}, f, ensure_ascii=False); f.close()
        py = PIPER_PY if may == 'piper' else VIENEU_PY
        r = subprocess.run([py, '-X', 'utf8', '-I', os.path.join(HERE, 'tts_tho.py'), may, f.name, PIPER_DIR], capture_output=True, text=True, encoding='utf8', errors='ignore'); os.remove(f.name)
        if r.returncode: print('LOI bộ đọc', may, r.stderr[-800:])
    return sum(os.path.exists(v['ra']) for v in viec)
