# THƯ VIỆN TIẾNG THU THẬT (CC0) — thu-3d/am/kho/<tên>/*.wav|ogg|flac (không commit; am/tai_am.py tải theo am/kho_nguon.json)
# Bộ trộn hỏi `lay(ten, seed)`: có thư mục kho/<tên>/ thì trả một BIẾN THỂ (đổi theo seed, không lặp tệp liền nhau),
# không có thì None → dùng tiếng tự tổng hợp như cũ. Tên trùng với am/tieng.tieu_vat + 'buoc-<nền>' + 'nen-<loại>'.
import os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); KHO = os.environ.get('AM_KHO') or os.path.join(HERE, 'kho')
FF = os.environ.get('FFMPEG') or (r'C:\ProgramData\chocolatey\bin\ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
DUOI = ('.wav', '.ogg', '.flac', '.mp3')
_DS, _AM, _CUOI = {}, {}, {}


def ds(ten):
    if ten not in _DS:
        d = os.path.join(KHO, ten)
        _DS[ten] = sorted(os.path.join(d, f) for f in os.listdir(d) if f.lower().endswith(DUOI)) if os.path.isdir(d) else []
    return _DS[ten]


def co(ten): return bool(ds(ten))


def doc(f, sr=44100):
    if f not in _AM:
        raw = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True).stdout
        x = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
        nz = np.nonzero(np.abs(x) > 0.004)[0]  # bỏ lặng đầu/ cuối
        if len(nz): x = x[max(0, nz[0] - int(0.005 * sr)): nz[-1] + int(0.05 * sr)]
        n = min(len(x), int(0.004 * sr));
        if n: x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
        _AM[f] = x
    return _AM[f]


def lay(ten, seed=0, dai=None, sr=44100):
    """một biến thể của tiếng `ten` (mono, đỉnh 1). dai: cắt/ mờ dần về độ dài mong muốn (giây)."""
    L = ds(ten)
    if not L: return None
    i = seed % len(L)
    if len(L) > 1 and _CUOI.get(ten) == i: i = (i + 1) % len(L)  # không lặp lại đúng tệp vừa dùng
    _CUOI[ten] = i; x = doc(L[i], sr)
    if dai and len(x) > int(dai * sr):
        n = int(dai * sr); x = x[:n].copy(); m = min(n // 3, int(0.3 * sr)); x[-m:] *= np.linspace(1, 0, m)
    return x / (np.abs(x).max() + 1e-9)


def nen(loai, n, seed=0, sr=44100):
    """lớp nền thu thật dài n mẫu: nối các tệp kho/nen-<loại>/ (chồng mờ 2 s), RMS chuẩn 0,25 như vòng tổng hợp."""
    L = ds('nen-' + loai)
    if not L: return None
    out = np.zeros(n); at = 0; k = seed; f = int(2 * sr)
    while at < n:
        x = doc(L[k % len(L)], sr); k += 1
        if len(x) < 3 * f: x = np.tile(x, int(np.ceil(3 * f / max(1, len(x)))) + 1)
        x = x.copy(); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        m = min(len(x), n - at); out[at:at + m] += x[:m]; at += len(x) - f
    return out / (np.sqrt(np.mean(out ** 2)) + 1e-9) * 0.25
