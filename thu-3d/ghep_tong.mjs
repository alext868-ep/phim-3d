// Ghép tổng các tập -> ../xuat/tien-nghich-chuong-1-10.mp4 (1080p) + bản nén 720p. Chạy trên Mac sau khi đủ xuat/tap-01..06.mp4
//   node ghep_tong.mjs [tap-01 tap-02 ...]
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.dirname(fileURLToPath(import.meta.url)); const XD = path.join(ROOT, '..', 'xuat');
const FF = process.env.FFMPEG || (process.platform === 'win32' ? 'C:/ProgramData/chocolatey/bin/ffmpeg.exe' : 'ffmpeg');
const taps = process.argv.slice(2).length ? process.argv.slice(2) : ['tap-01', 'tap-02', 'tap-03', 'tap-04', 'tap-05', 'tap-06'];
const files = taps.map(t => path.join(XD, t + '.mp4')); const thieu = files.filter(f => !fs.existsSync(f));
if (thieu.length) { console.log('Thiếu:', thieu.map(f => path.basename(f)).join(', ')); process.exit(1); }
const dst = path.join(XD, 'tien-nghich-chuong-1-10.mp4');
// chuẩn hoá mọi tập về 1920x1080 24fps, aac 48k rồi nối (các tập có thể khác thông số mã hoá)
const inp = files.flatMap(f => ['-i', f]);
const fc = files.map((_, i) => `[${i}:v]scale=1920:1080:flags=lanczos,fps=24,setsar=1[v${i}];[${i}:a]aresample=48000[a${i}];`).join('') + files.map((_, i) => `[v${i}][a${i}]`).join('') + `concat=n=${files.length}:v=1:a=1[v][a]`;
let r = spawnSync(FF, ['-v', 'error', ...inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-y', dst], { stdio: 'inherit' });
if (r.status !== 0) process.exit(1);
spawnSync(FF, ['-v', 'error', '-i', dst, '-vf', 'scale=1280:720', '-c:v', 'libx264', '-crf', '28', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-y', path.join(XD, 'tien-nghich-chuong-1-10-nen.mp4')], { stdio: 'inherit' });
for (const f of [dst, path.join(XD, 'tien-nghich-chuong-1-10-nen.mp4')]) console.log(path.basename(f), (fs.statSync(f).size / 1e6).toFixed(1) + 'MB', fs.statSync(f).size > 90e6 ? '(>90MB: KHÔNG commit lên git, giữ trên máy + gửi bản nén)' : '');
