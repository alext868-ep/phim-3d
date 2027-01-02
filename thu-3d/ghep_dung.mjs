// Ghép tập theo kế hoạch dựng (phim-dung-phim) — dung_tap.mjs gọi khi tap.json "dung_v2": true và có shot/tap-NN/dung.json.
// [móc câu 3–5 s trích từ đoạn căng nhất] → [thẻ tiêu đề tập] → [thân tập: cắt thẳng + chuyển cảnh có ý] → [thẻ "Tập sau"] → [ghi công]
// Ghép theo ĐOẠN NHỎ (Mac 02/01/2027): mỗi chỗ chuyển cảnh/ móc câu/ thẻ dựng thành mp4 ngắn rồi nối bằng concat — chuỗi xfade + split cả tập làm ffmpeg 5.1 mất hình cuối tập và ăn > 11 GB RAM (SIGKILL).
// Chuyển cảnh KHÔNG đổi tổng thời lượng (giữ khớp am.wav): mỗi bên kéo dài khung biên d/2 rồi hoà (mo-cheo = fade, den = fadeblack, trang = fadewhite, lia = smoothleft).
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';
const XF = { 'mo-cheo': 'fade', den: 'fadeblack', trang: 'fadewhite', lia: 'smoothleft', khop: 'fade' };
const p = f => f.replace(/\\/g, '/'); const esc = f => p(f).replace(/:/g, '\\:').replace(/'/g, "\\'");
function daiVideo(FF, f) { const r = spawnSync(FF, ['-i', f, '-map', '0:v:0', '-c', 'copy', '-f', 'null', '-'], { encoding: 'utf8' }); const m = [...(r.stderr || '').matchAll(/frame=\s*(\d+)/g)].pop(); return m ? +m[1] / 24 : null; }

export function ghepDung({ FF, FONT, W, H, KD, T, DP, am, card, dst, crf }) {
  const shots = T.shots.map(ma => ({ ma, f: path.join(KD, ma + '.mp4') })); for (const s of shots) { s.d = daiVideo(FF, s.f) ?? 4; s.n = Math.round(s.d * 24); s.dau = 0; s.cuoi = s.n; } // [dau, cuoi) = khung giữ nguyên
  const C = DP.chuyen || {}; let loi = 0;
  const run = (a, ten) => { const r = spawnSync(FF, ['-v', 'error', ...a], { stdio: 'inherit' }); if (r.status !== 0) { loi++; console.log('ghép v2 lỗi ở', ten, '— mã', r.status, 'tín hiệu', r.signal); } return r.status === 0; };
  const MA = ['-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', '-video_track_timescale', '12288', '-y'];
  const N = 'fps=24,format=yuv420p,setsar=1'; const manh = ten => path.join(KD, `dung-${ten}.mp4`);
  const doan = (ten, a, vf, n) => { const f = manh(ten); if (!run([...a, '-vf', vf, '-frames:v', String(n), ...MA, f], ten)) return f; // dựng một đoạn ngắn, kiểm đủ khung
    const c = Math.round((daiVideo(FF, f) ?? 0) * 24); if (c !== n) { loi++; console.log('ghép v2: đoạn', ten, 'có', c, 'khung, cần', n); } return f; };
  const tong = shots.reduce((a, s) => a + s.n, 0), L = tong / 24;
  // chuyển cảnh: 2·hf khung quanh chỗ cắt = hf khung cuối shot trước (+ giữ khung biên) hoà với hf khung đầu shot sau
  let soCh = 0; const noi = {};
  for (let k = 1; k < shots.length; k++) { const s = shots[k], q = shots[k - 1], c = C[s.ma]; if (!c || !XF[c.kieu]) continue;
    const hf = Math.min(Math.round(Math.min(c.dai || 0.5, 1.2) * 12), Math.floor(q.n / 2), Math.floor(s.n / 2)); if (hf < 1) continue;
    const f = manh(`ch-${s.ma}`), h = (hf / 24).toFixed(5);
    if (run(['-i', q.f, '-i', s.f, '-filter_complex', `[0:v]${N},trim=start_frame=${q.n - hf}:end_frame=${q.n},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=${h}[a];[1:v]${N},trim=end_frame=${hf},setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration=${h}[b];[a][b]xfade=transition=${XF[c.kieu]}:duration=${(2 * hf / 24).toFixed(5)}:offset=0,tpad=stop_mode=clone:stop_duration=1[v]`, '-map', '[v]', '-frames:v', String(2 * hf), ...MA, f], 'chuyển ' + s.ma)) { noi[s.ma] = f; q.cuoi = q.n - hf; s.dau = hf; soCh++; } }
  const ds = [], tieng = []; // ds = danh sách mp4 nối; tieng = [loại, từ, dài]
  const FB = (['C:/Windows/Fonts/arialbd.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'].find(f => fs.existsSync(f)) || '').replace(':', '\\:') || FONT;
  const theF = (ten, n, nen, dong) => { // thẻ chữ trên khung phim đứng yên, nhoè + tối (K10: chữ đậm sáng có viền, không xám mờ trên nền đen) → mp4 n khung
    const dai = n / 24; const tenF = (y, txt) => { const f = path.join(KD, `${ten}-${y}.txt`); fs.writeFileSync(f, txt); return esc(f); };
    return doan(ten, nen, `fps=24,scale=${W}:${H},setsar=1,trim=end_frame=1,loop=loop=${n + 2}:size=1:start=0,setpts=N/24/TB,format=yuv420p,gblur=sigma=${Math.max(6, Math.round(H / 45))},eq=brightness=-0.2:saturation=0.6,vignette=PI/3.5,`
      + dong.map(([txt, co, y, mau, dam]) => `drawtext=fontfile='${dam ? FB : FONT}':textfile='${tenF(y, txt)}':fontsize=${Math.round(H * co)}:fontcolor=${mau}:borderw=${Math.max(1, Math.round(H * co / 18))}:bordercolor=black@0.55:shadowx=0:shadowy=${Math.max(1, Math.round(H / 360))}:shadowcolor=black@0.6:x=(w-tw)/2:y=h*${y}-th/2:alpha='min(1,min(t/0.35,(${dai}-t)/0.45))'`).join(','), n); };
  const the = (ten, dai, nen, dong) => { const n = Math.round(dai * 24); ds.push(theF(ten, n, nen, dong)); tieng.push(['im', 0, n / 24]); };
  // nền thẻ: khung giữa một shot sáng có người (dung.json nen_td/ nen_ts) — khung đầu tập thường đen vì fade_vao (Mac soát T52)
  const nen = (x, du) => { const s = x && shots.find(q => q.ma === x.shot) || du; const t = x ? Math.min(x.t ?? 0, Math.max(0, s.d - 0.3)) : Math.max(0, Math.min(1.5, s.d / 2)); return ['-ss', t.toFixed(2), '-t', '0.2', '-i', s.f]; };
  // móc câu: thử lần lượt DP.moc rồi DP.moc_ung; đo độ sáng thật của đoạn đã dựng (K6 tái phát ở T54: đoán theo shot chưa đủ), tối quá thì bỏ qua ứng viên
  const sangTB = f => { const r = spawnSync(FF, ['-v', 'error', '-i', f, '-vf', 'fps=4,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-', '-f', 'null', '-'], { encoding: 'utf8', maxBuffer: 1e8 }); const v = [...(r.stdout || '').matchAll(/YAVG=([\d.]+)/g)].map(x => +x[1]); return v.length ? v.reduce((a, x) => a + x, 0) / v.length : 255; };
  let M = null;
  for (const [k, X] of [DP.moc, ...(DP.moc_ung || [])].entries()) { if (!X || X.dai < 2 || X.tu + X.dai > L) continue;
    let t0 = 0, i0 = 0; while (i0 < shots.length - 1 && t0 + shots[i0].n / 24 <= X.tu) t0 += shots[i0++].n / 24;
    let i1 = i0, t1 = t0; while (i1 < shots.length && t1 < X.tu + X.dai) t1 += shots[i1++].n / 24;
    const lf = path.join(KD, `dung-moc${k}.txt`); fs.writeFileSync(lf, shots.slice(i0, i1).map(s => `file '${p(s.f)}'`).join('\n'));
    const n = Math.round(X.dai * 24), d0 = Math.round((X.tu - t0) * 24), l0 = loi;
    const f = doan('moc' + k, ['-f', 'concat', '-safe', '0', '-i', lf], `${N},trim=start_frame=${d0},setpts=PTS-STARTPTS,fade=t=out:st=${(X.dai - 0.45).toFixed(2)}:d=0.45`, n);
    if (loi > l0) { loi = l0; continue; } const y = sangTB(f); // YAVG 0–255 (dải 16–235): < 45 ≈ dưới 13% độ sáng
    if (y < 45) { console.log(`ghép v2: móc câu ${X.shot} tối (YAVG ${y.toFixed(0)}) → thử ứng viên khác`); continue; }
    ds.push(f); tieng.push(['moc', t0 + d0 / 24, n / 24]); M = X; break; }
  if (!M && DP.moc) console.log('ghép v2: không có móc câu đủ sáng → mở thẳng vào tập');
  const m = (DP.tieu_de || '').match(/^(.*?)\s*[—-]\s*(Tập\s*\d+)\s*:?\s*(.*)$/); const phim = m ? m[1] : 'Tiên Nghịch', so = m ? m[2] : '', ten = m ? m[3] : (DP.tieu_de || '');
  const chuTD = [[phim.toUpperCase().split('').join(' '), 0.034, 0.35, '0xf0d890', 1], [so, 0.055, 0.47, 'white', 0], [ten, 0.1, 0.6, 'white', 1]];
  // thẻ tiêu đề THAY đúng chỗ shot tiêu đề cũ của tập (dung.json the_td, vd s02 đen 2,6 s) → không còn hai thẻ, giữ nguyên thời lượng nên âm vẫn khớp; tập không có shot tiêu đề thì thẻ chen trước thân
  const sTD = DP.the_td && shots.find(s => s.ma === DP.the_td && !noi[s.ma] && s.dau === 0 && s.cuoi === s.n);
  if (!sTD) the('td', 3.25, nen(DP.nen_td, shots[0]), chuTD);
  // J/L-cut qua biên shot (dung.json jl): mượn khung đứng yên, tổng khung giữ nguyên → tiếng trộn sẵn vẫn khớp
  const truocJL = {}, sauJL = {}; const dungYen = (ten, vao, k) => doan(ten, vao, `${N},trim=end_frame=1,loop=loop=${k + 2}:size=1:start=0,setpts=N/24/TB`, k);
  shots.forEach((s, i) => { const j = (DP.jl || {})[s.ma], q = shots[i - 1]; if (!j || !q || noi[s.ma] || s === sTD || q === sTD) return; const k = Math.round(j.k || 8);
    if (j.kieu === 'J' && s.cuoi - s.dau > k + 12) { truocJL[s.ma] = dungYen('j-' + s.ma, ['-sseof', '-0.15', '-i', q.f], k); s.dau += k; }
    else if (j.kieu === 'L' && q.cuoi - q.dau > k + 12) { sauJL[q.ma] = dungYen('l-' + s.ma, ['-i', s.f], k); q.cuoi -= k; } });
  for (const s of shots) { if (noi[s.ma]) ds.push(noi[s.ma]); if (truocJL[s.ma]) ds.push(truocJL[s.ma]); if (s.cuoi <= s.dau) continue;
    if (s === sTD) { ds.push(theF('td', s.n, nen(DP.nen_td, shots[Math.min(shots.length - 1, shots.indexOf(s) + 1)]), chuTD)); continue; }
    ds.push(s.dau === 0 && s.cuoi === s.n ? s.f : doan('cat-' + s.ma, ['-i', s.f], `${N},trim=start_frame=${s.dau}:end_frame=${s.cuoi},setpts=PTS-STARTPTS`, s.cuoi - s.dau)); if (sauJL[s.ma]) ds.push(sauJL[s.ma]); }
  tieng.push(['than', 0, L]);
  if (DP.tap_sau) the('ts', 3.25, nen(DP.nen_ts, shots[shots.length - 1]), [['TẬP SAU', 0.042, 0.4, '0xf0d890', 1], [DP.tap_sau, 0.085, 0.55, 'white', 1]]);
  // ghi công (K16): dựng NGAY trong luồng ghép (cùng định dạng/ phông với thẻ khác, kiểm số khung) thay vì credit.mp4 dựng ngoài — T55 lượt 2 không thấy khung ghi công sau thẻ "Tập sau"
  const cgTxt = path.join(KD, 'credit.txt'); const dongCG = fs.existsSync(cgTxt) ? fs.readFileSync(cgTxt, 'utf8').split('\n').map(x => x.trim()).filter(Boolean) : [];
  if (dongCG.length) { const dai = Math.min(6, Math.max(4, 3 + 0.35 * dongCG.length)), n = Math.round(dai * 24); const dm = Math.max(...dongCG.map(x => x.length));
    const co = Math.min(0.036, 0.92 * W / H / (dm * 0.52)); const buoc = co * 1.55, y0 = 0.5 - buoc * (dongCG.length - 1) / 2; const tenF = (i, txt) => { const f = path.join(KD, `cg-${i}.txt`); fs.writeFileSync(f, txt); return esc(f); };
    ds.push(doan('cg', nen(null, shots[shots.length - 1]), `fps=24,scale=${W}:${H},setsar=1,trim=end_frame=1,loop=loop=${n + 2}:size=1:start=0,setpts=N/24/TB,format=yuv420p,gblur=sigma=${Math.max(8, Math.round(H / 30))},eq=brightness=-0.42:saturation=0.3,`
      + dongCG.map((txt, i) => `drawtext=fontfile='${i === 0 ? FB : FONT}':textfile='${tenF(i, txt)}':fontsize=${Math.round(H * co * (i === 0 ? 1.25 : 1))}:fontcolor=${i === 0 ? '0xf0d890' : 'white'}:borderw=1:bordercolor=black@0.5:x=(w-tw)/2:y=h*${(y0 + i * buoc).toFixed(4)}-th/2:alpha='min(1,min(t/0.4,(${dai.toFixed(2)}-t)/0.4))'`).join(','), n));
    tieng.push(['im', 0, n / 24]); }
  else { ds.push(card); tieng.push(['im', 0, daiVideo(FF, card) ?? 3]); }
  if (loi) return false;
  const lf = path.join(KD, 'dung-list.txt'); fs.writeFileSync(lf, ds.map(f => `file '${p(f)}'`).join('\n'));
  const A0 = 'aformat=sample_rates=48000:channel_layouts=stereo'; const so2 = x => x.toFixed(5);
  const fl = [`[0:v]fps=24,format=yuv420p,setsar=1[vo]`, ...tieng.map(([k, tu, d], i) => k === 'im' ? `anullsrc=r=48000:cl=stereo,atrim=0:${so2(d)}[t${i}]`
    : k === 'moc' ? `[2:a]${A0},apad,atrim=0:${so2(d)},asetpts=PTS-STARTPTS,afade=t=out:st=${(d - 0.6).toFixed(2)}:d=0.6[t${i}]` : `[1:a]${A0},apad,atrim=0:${so2(d)},asetpts=PTS-STARTPTS[t${i}]`),
    tieng.map((_, i) => `[t${i}]`).join('') + `concat=n=${tieng.length}:v=0:a=1[ao]`];
  const mt = tieng.find(x => x[0] === 'moc');
  const ok = run(['-f', 'concat', '-safe', '0', '-i', lf, '-i', am, ...(mt ? ['-ss', so2(mt[1]), '-i', am] : []), '-filter_complex', fl.join(';'), '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'medium', '-crf', String(crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ac', '2', '-movflags', '+faststart', '-y', dst], 'nối cuối');
  const can = Math.round(tieng.reduce((a, x) => a + x[2], 0) * 24), co = ok ? Math.round((daiVideo(FF, dst) ?? 0) * 24) : 0;
  console.log('GHÉP dựng v2:', soCh, 'chuyển cảnh', M ? `· móc câu ${M.shot} ${M.dai}s` : '', DP.tap_sau ? '· thẻ Tập sau' : '', `· ${co}/${can} khung`);
  return ok && Math.abs(co - can) <= 2;
}
