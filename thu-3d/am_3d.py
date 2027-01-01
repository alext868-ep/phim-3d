# Tiếng cho bản thử 3D: gió + chim + bước chân + ghế + nhạc nền nhẹ + thoại (tự tạo bằng numpy)
import sys, subprocess, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'dung', 'tap01'))
import am_thanh as A
from am_thanh import SR, mix_into, nhieu, env, t_

D = 10.0
FF = r'C:\ProgramData\chocolatey\bin\ffmpeg.exe'
out = np.zeros(int(D * SR))
out += A.gio(D, 0.06)
out += A.chim(D, 0.035)
out += 0.55 * A.nhac('lang', D)


def buoc(to=0.35):
    s = nhieu(0.09, 60, 1800) * env(int(0.09 * SR), 0.004, 0.07)
    s[:int(0.05 * SR)] += 0.5 * nhieu(0.05, 2000, 6000) * env(int(0.05 * SR), 0.002, 0.04)  # sỏi lạo xạo
    return to * s


# bước chân theo nhịp đi (chu kỳ 1 s, 2 bước) — xa máy nên nhỏ, gần thì to dần
for k in range(1, 8):
    t = k * 0.5
    if t < 3.7: mix_into(out, buoc(0.12 + 0.03 * k), t)
for t in (3.85, 4.15): mix_into(out, buoc(0.2), t)
# ngồi xuống ghế gỗ: cộc + kẽo kẹt
mix_into(out, A.go_mo(180, 0.25), 5.25)
cr = t_(0.35); f = 420 + 90 * np.sin(2 * np.pi * 7 * cr)
mix_into(out, 0.05 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(cr), 0.05, 0.2) * (0.5 + 0.5 * nhieu(0.35, 5, 40)), 5.3)

# thoại
raw = subprocess.run([FF, '-v', 'error', '-i', os.path.join(os.path.dirname(__file__), 'thoai.mp3'), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
# nhạc nhỏ lại khi nói
t = np.arange(len(out)) / SR
duck = 1 - 0.45 * np.clip((t - 6.3) / 0.3, 0, 1) * np.clip((9.6 - t) / 0.3, 0, 1)
out *= duck
mix_into(out, 0.95 * v, 6.55)
out *= np.clip(t / 0.3, 0, 1) * np.clip((D - t) / 0.5, 0, 1)
out = out / max(1.0, np.abs(out).max() / 0.95)
pcm = (out * 32767).astype(np.int16)
subprocess.run([FF, '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-y', os.path.join(os.path.dirname(__file__), 'am.wav')], input=pcm.tobytes(), check=True)
print('ok am.wav')
