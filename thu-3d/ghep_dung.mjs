// Ghép tập theo kế hoạch dựng (phim-dung-phim) — dung_tap.mjs gọi khi tap.json "dung_v2": true và có shot/tap-NN/dung.json.
// [móc câu 3–5 s trích từ đoạn căng nhất] → [thẻ tiêu đề tập] → [thân tập: cắt thẳng + chuyển cảnh có ý] → [thẻ "Tập sau"] → [ghi công]
// Chuyển cảnh KHÔNG đổi tổng thời lượng (giữ khớp am.wav): mỗi bên kéo dài khung biên d/2 rồi hoà (mo-cheo = fade, den = fadeblack, trang = fadewhite, lia = smoothleft).
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';
const XF = { 'mo-cheo': 'fade', den: 'fadeblack', trang: 'fadewhite', lia: 'smoothleft', khop: 'fade' };
const p = f => f.replace(/\\/g, '/'); const esc = f => p(f).replace(/:/g, '\\:').replace(/'/g, "\\'");
function daiVideo(FF, f) { const r = spawnSync(FF, ['-i', f, '-map', '0:v:0', '-c', 'copy', '-f', 'null', '-'], { encoding: 'utf8' }); const m = [...(r.stderr || '').matchAll(/frame=\s*(\d+)/g)].pop(); return m ? +m[1] / 24 : null; }

export function ghepDung({ FF, FONT, W, H, KD, T, DP, am, card, dst, crf }) {
  const shots = T.shots.map(ma => ({ ma, f: path.join(KD, ma + '.mp4') })); for (const s of shots) s.d = daiVideo(FF, s.f) ?? 4;
  const C = DP.chuyen || {};
  // đoạn liền (cắt thẳng) giữa các chuyển cảnh
  const seg = [[]]; shots.forEach((s, i) => { if (i && C[s.ma] && XF[C[s.ma].kieu]) seg.push([]); seg[seg.length - 1].push(s); });
  const args = ['-v', 'error']; const fl = [];
  seg.forEach((g, k) => { const lf = path.join(KD, `dung-seg-${k}.txt`); fs.writeFileSync(lf, g.map(s => `file '${p(s.f)}'`).join('\n')); args.push('-f', 'concat', '-safe', '0', '-i', lf); g.d = g.reduce((a, s) => a + s.d, 0); });
  const iA = seg.length; args.push('-i', am); const iC = iA + 1; args.push('-i', card);
  seg.forEach((g, k) => fl.push(`[${k}:v]fps=24,format=yuv420p,setsar=1,settb=AVTB,setpts=PTS-STARTPTS[s${k}]`));
  let acc = 's0', L = seg[0].d;
  for (let k = 1; k < seg.length; k++) { const c = C[seg[k][0].ma]; const d = Math.min(c.dai || 0.5, 1.2, seg[k - 1].d, seg[k].d), h = d / 2;
    fl.push(`[${acc}]tpad=stop_mode=clone:stop_duration=${h.toFixed(3)}[a${k}]`, `[s${k}]tpad=start_mode=clone:start_duration=${h.toFixed(3)}[b${k}]`,
      `[a${k}][b${k}]xfade=transition=${XF[c.kieu]}:duration=${d.toFixed(3)}:offset=${(L - h).toFixed(3)}[x${k}]`); acc = `x${k}`; L += seg[k].d; }
  // thân + âm
  fl.push(`[${iA}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:${L.toFixed(3)},asetpts=PTS-STARTPTS[ab]`);
  // móc câu + nền thẻ lấy bằng ĐẦU VÀO RIÊNG (tua tới chỗ cần), không split thân tập: split bắt ffmpeg giữ mọi khung tới chỗ móc câu trong RAM (tập 10 phút 1080p = hàng chục GB)
  let iN = iC + 1; const vao = (...a) => { args.push(...a); return iN++; };
  const parts = []; const tenF = (ten, txt) => { const f = path.join(KD, ten); fs.writeFileSync(f, txt); return esc(f); };
  const FB = (['C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'].find(f => fs.existsSync(f)) || '').replace(':', '\\:') || FONT;
  const the = (ten, dai, nen, dong) => { // thẻ chữ trên khung phim đứng yên, nhoè + tối (K10: chữ đậm sáng có viền, không xám mờ trên nền đen)
    const v = `[${nen}:v]fps=24,scale=${W}:${H},setsar=1,trim=end_frame=1,loop=loop=${Math.ceil(dai * 24) + 2}:size=1:start=0,setpts=N/24/TB,trim=duration=${dai},format=yuv420p,gblur=sigma=${Math.max(6, Math.round(H / 45))},eq=brightness=-0.2:saturation=0.6,vignette=PI/3.5,`
      + dong.map(([txt, co, y, mau, dam]) => `drawtext=fontfile='${dam ? FB : FONT}':textfile='${tenF(ten + '-' + y + '.txt', txt)}':fontsize=${Math.round(H * co)}:fontcolor=${mau}:borderw=${Math.max(1, Math.round(H * co / 18))}:bordercolor=black@0.55:shadowx=0:shadowy=${Math.max(1, Math.round(H / 360))}:shadowcolor=black@0.6:x=(w-tw)/2:y=h*${y}-th/2:alpha='min(1,min(t/0.35,(${dai}-t)/0.45))'`).join(',') + `,settb=AVTB[${ten}v]`;
    fl.push(v, `anullsrc=r=48000:cl=stereo,atrim=0:${dai}[${ten}a]`); parts.push(ten); };
  const M = DP.moc && DP.moc.dai >= 2 && DP.moc.tu + DP.moc.dai <= L ? DP.moc : null;
  if (M) { const lw = path.join(KD, 'dung-ca-tap.txt'); fs.writeFileSync(lw, shots.map(s => `file '${p(s.f)}'`).join('\n'));
    const iv = vao('-ss', String(M.tu), '-t', String(M.dai), '-f', 'concat', '-safe', '0', '-i', lw), ia = vao('-ss', String(M.tu), '-t', String(M.dai), '-i', am);
    fl.push(`[${iv}:v]fps=24,format=yuv420p,setsar=1,setpts=PTS-STARTPTS,trim=duration=${M.dai},fade=t=out:st=${(M.dai - 0.45).toFixed(2)}:d=0.45,settb=AVTB[mocv]`, `[${ia}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,atrim=0:${M.dai},afade=t=out:st=${(M.dai - 0.6).toFixed(2)}:d=0.6[moca]`);
    parts.push('moc'); }
  const m = (DP.tieu_de || '').match(/^(.*?)\s*[—-]\s*(Tập\s*\d+)\s*:?\s*(.*)$/); const phim = m ? m[1] : 'Tiên Nghịch', so = m ? m[2] : '', ten = m ? m[3] : (DP.tieu_de || '');
  const nenDau = vao('-t', '0.2', '-i', shots[0].f);
  the('td', 3.2, nenDau, [[phim.toUpperCase().split('').join(' '), 0.034, 0.35, '0xf0d890', 1], [so, 0.055, 0.47, 'white', 0], [ten, 0.1, 0.6, 'white', 1]]);
  fl.push(`[${acc}]null[thanv]`, `[ab]anull[thana]`); parts.push('than');
  if (DP.tap_sau) { const nenCuoi = vao('-sseof', '-0.3', '-i', shots[shots.length - 1].f); the('ts', 3.2, nenCuoi, [['TẬP SAU', 0.042, 0.4, '0xf0d890', 1], [DP.tap_sau, 0.085, 0.55, 'white', 1]]); }
  fl.push(`[${iC}:v]fps=24,format=yuv420p,setsar=1,settb=AVTB[cgv]`, `anullsrc=r=48000:cl=stereo,atrim=0:${T.them_cuoi || 3}[cga]`); parts.push('cg');
  const nm = x => x === 'moc' ? ['mocv', 'moca'] : x === 'than' ? ['thanv', 'thana'] : [x + 'v', x + 'a'];
  fl.push(parts.map(x => nm(x).map(y => `[${y}]`).join('')).join('') + `concat=n=${parts.length}:v=1:a=1[vo][ao]`);
  const fs1 = path.join(KD, 'dung-filter.txt'); fs.writeFileSync(fs1, fl.join(';\n'));
  args.push('-filter_complex', fl.join(';'), /* chuỗi trực tiếp: ffmpeg 7 bỏ -filter_complex_script, ffmpeg 5 chưa có -/filter_complex */ '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'medium', '-crf', String(crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-movflags', '+faststart', '-y', dst);
  const r = spawnSync(FF, args, { stdio: 'inherit' });
  console.log('GHÉP dựng v2:', seg.length - 1, 'chuyển cảnh', M ? `· móc câu ${M.shot} ${M.dai}s` : '', DP.tap_sau ? '· thẻ Tập sau' : '');
  return r.status === 0;
}
