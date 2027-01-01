# Tiếng cho bản thử đánh nhau tiên hiệp 10s (tự tạo bằng numpy, thêm 1 tiếng hét edge-tts)
import sys, subprocess, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'dung', 'tap01'))
import am_thanh as A
from am_thanh import SR, mix_into, nhieu, env, t_

D = 10.0
FF = r'C:\ProgramData\chocolatey\bin\ffmpeg.exe'
L = np.zeros(int(D * SR))
rng = np.random.default_rng(3)


def keng(f=1800, d=1.4, to=0.5):  # kim loại va: bồi âm lệch + tiếng tách
    t = t_(d); s = np.zeros(len(t))
    for k, (r, a, dc) in enumerate([(1, 1, 3), (2.76, 0.6, 4), (5.4, 0.4, 6), (8.9, 0.25, 9), (1.5, 0.3, 5)]):
        s += a * np.sin(2 * np.pi * f * r * t + k) * np.exp(-t * dc)
    s += 1.5 * nhieu(d, 2000, 12000) * np.exp(-t * 40)
    return to * s / 2.5


def bum(d=1.8, to=0.9, f0=70):  # nổ trầm
    t = t_(d)
    s = np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-t * 2.5) + 28) / SR) * np.exp(-t * 2.2)
    s += 0.7 * nhieu(d, 30, 600) * np.exp(-t * 3)
    s += 0.4 * nhieu(d, 600, 6000) * np.exp(-t * 14)
    return to * s


def vut_nhanh(d=0.45, to=0.5, lo=300, hi=4000):
    x = nhieu(d, lo, hi); n = len(x); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 3
    return to * x * e


def dang(d, f0, f1, to=0.2):  # âm lên dần (tụ linh)
    t = t_(d); f = f0 * (f1 / f0) ** (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.5 * np.sin(2.01 * ph) + 0.3 * np.sin(3.02 * ph)
    s += 0.5 * nhieu(d, 2000, 9000) * (t / d)
    return to * s * (t / d) ** 1.5


# nền: gió + lá
L += A.gio(D, 0.16)
# trống dồn (taiko) — dồn dập ở trao đổi đòn, ngừng khi tụ linh, dội lại lúc tung chưởng
for b in np.arange(0.0, 1.5, 0.75): mix_into(L, A.trong(90, 45, 0.9, 0.35), b)
for b in np.arange(1.5, 5.0, 0.25): mix_into(L, A.trong(120, 60, 0.5, 0.22 + 0.1 * ((b * 4) % 2 == 0)), b)
mix_into(L, A.trong(70, 35, 1.5, 0.7), 5.0)
for b in (7.5, 8.12): mix_into(L, A.trong(60, 30, 2.0, 0.9), b)
for b in np.arange(8.5, 9.4, 0.3): mix_into(L, A.trong(110, 55, 0.5, 0.15), b)
# nhạc đệm căng
L += 0.6 * A.nhac('cang', D) * np.clip((9.8 - np.arange(len(L)) / SR) / 0.5, 0, 1)

# kiếm vàng rời lưng, phóng, sượt qua
mix_into(L, dang(0.35, 600, 1400, 0.12), 1.55)
mix_into(L, vut_nhanh(0.35, 0.45, 400, 5000), 1.92)
mix_into(L, vut_nhanh(0.3, 0.8, 300, 6000), 2.27)
# kiếm lam xuất vỏ
mix_into(L, keng(2600, 1.0, 0.25), 2.62); mix_into(L, vut_nhanh(0.3, 0.4), 2.65)
# ba lần phi kiếm va nhau
for tc, s, f in ((3.15, 0.55, 1700), (3.55, 0.65, 1500), (4.15, 0.9, 1300)):
    mix_into(L, vut_nhanh(0.22, 0.35), tc - 0.2)
    mix_into(L, keng(f, 1.5, s), tc); mix_into(L, bum(1.5, s * 0.8), tc)
mix_into(L, vut_nhanh(0.5, 0.3, 200, 2500), 4.2)
# tụ linh: âm lên + nhịp tim
mix_into(L, dang(2.4, 90, 420, 0.25), 5.05)
mix_into(L, A.tim(2.2, 0.5), 5.2)
mix_into(L, A.chuong(A.hz(10), 2.5, 0.12), 5.05)
# khiên vàng dựng lên
mix_into(L, dang(0.4, 800, 1600, 0.1), 6.9); mix_into(L, A.chuong(A.hz(15), 1.2, 0.08), 7.0)
# tung chưởng
mix_into(L, bum(2.0, 0.9, 90), 7.5); mix_into(L, vut_nhanh(0.6, 0.7, 150, 3000), 7.5)
# va khiên, vỡ, trượt lùi
mix_into(L, bum(2.2, 1.0, 60), 8.12); mix_into(L, keng(900, 1.2, 0.45), 8.12)
gl = np.zeros(int(0.8 * SR))
for k in range(40): mix_into(gl, keng(3000 + 3000 * rng.random(), 0.3, 0.05), rng.random() * 0.5)
mix_into(L, gl, 8.14)
sc = nhieu(0.85, 100, 3000) * (0.6 + 0.4 * nhieu(0.85, 5, 60)); sc *= np.linspace(1, 0, len(sc)) ** 0.7
mix_into(L, 0.35 * sc, 8.14)
# tiếng hét
if os.path.exists(os.path.join(HERE, 'het.mp3')):
    raw = subprocess.run([FF, '-v', 'error', '-i', os.path.join(HERE, 'het.mp3'), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    nz = np.nonzero(np.abs(v) > 0.02)[0]; v = v[max(0, nz[0] - 200):]
    mix_into(L, 1.1 * v, 7.38)
# vang cuối + lắng
mix_into(L, A.chuong(A.hz(3), 2.0, 0.1), 9.0)

t = np.arange(len(L)) / SR
L *= np.clip(t / 0.2, 0, 1) * np.clip((D - t) / 0.45, 0, 1)
L = np.tanh(L * 1.2) / np.tanh(1.2)
L = L / max(1e-9, np.abs(L).max()) * 0.95
subprocess.run([FF, '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-y', os.path.join(HERE, 'am-danh.wav')], input=(L * 32767).astype(np.int16).tobytes(), check=True)
print('ok am-danh.wav')
