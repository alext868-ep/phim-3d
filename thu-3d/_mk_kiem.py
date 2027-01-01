# Tạo tệp .cmd chụp vài khung thử (640x360, chạy ưu tiên thấp bằng start /low). Dùng: python _mk_kiem.py out.cmd tap:shot:khung ...
import sys
BS = chr(92)
out = ['@echo off', 'cd /d C:' + BS + BS.join(['Users', 'Administrator', 'Documents', 'hung-tx', 'phim-addons', 'thu-3d'])]
for a in sys.argv[2:]:
    t, m, f = a.split(':')
    out += [f'echo == {t} {m}', f'node render.mjs --w 640 --h 360 --shot shot/tap-{t}/{m}.json --only {f} --out %TEMP%{BS}kt{BS}{t}{m}']
open(sys.argv[1], 'w').write('\r\n'.join(out) + '\r\n')
