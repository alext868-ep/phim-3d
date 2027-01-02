// Nháp: --w 854 --h 480 → ../xuat/tap-NN-nhap.mp4 (không phóng to); nét: 1920x1080 → ../xuat/tap-NN.mp4
// Dựng cả tập: render từng shot (song song) -> mp4 từng shot -> ghép + âm thanh + thẻ ghi công -> ../xuat/tap-NN.mp4
//   node dung_tap.mjs tap-01 [--w 1920 --h 1080] [--chi s04,s05] [--lai] [--song 3] [--chi-ghep]
import fs from 'node:fs'; import path from 'node:path'; import { spawn, spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.dirname(fileURLToPath(import.meta.url)); const FF = process.env.FFMPEG || (process.platform === 'win32' ? 'C:/ProgramData/chocolatey/bin/ffmpeg.exe' : 'ffmpeg');
const tap = process.argv[2]; const A = Object.fromEntries(process.argv.slice(3).join(' ').split('--').filter(Boolean).map(s => { const [k, ...v] = s.trim().split(' '); return [k, v.join(' ') || true]; }));
const W = +(A.w || 1920), H = +(A.h || 1080), SONG = +(A.song || 3);
const SD = path.join(ROOT, 'shot', tap), KD = path.join(ROOT, 'khung-' + tap, `ra-${W}x${H}`), NHAP = H < 1080; /* cache tách theo độ phân giải; dưới 1080 = bản nháp */ fs.mkdirSync(KD, { recursive: true });
const T = JSON.parse(fs.readFileSync(path.join(SD, 'tap.json'), 'utf8')); const G = JSON.parse(fs.readFileSync(path.join(SD, 'giong.json'), 'utf8'));
const chi = A.chi ? String(A.chi).split(',') : null;
const mt = f => fs.existsSync(f) ? fs.statSync(f).mtimeMs : 0;
// công thức dựng (phim-dung-phim): MẶC ĐỊNH cho mọi tap-* được dựng từ nay (cuốn chiếu: tập cũ không dựng lại nên chỉ tập mới/ viết lại nhận); mau-* bật bằng tap.json "dung_v2": true; tắt: false
// → lập lại shot/tap-NN/dung.json khi shot/ giọng/ công thức đổi (rẻ, không render); ghi kiem/dung-tap-NN.txt = số cú cắt THẬT + lỗi nhịp (máy dò cảnh trên video bỏ sót cú trong cảnh tối → phim-review đếm theo tệp này)
const DV2 = T.dung_v2 ?? /^tap-/.test(tap), DJ = path.join(SD, 'dung.json');
if (DV2) { const moi = Math.max(mt(path.join(SD, 'tap.json')), mt(path.join(SD, 'giong.json')), mt(path.join(ROOT, 'engine', 'dungphim.js')), mt(path.join(ROOT, 'dungphim.mjs')), ...T.shots.map(m => mt(path.join(SD, m + '.json'))));
  const { catTap, bao, ghiKeHoach } = await import('./dungphim.mjs'); const R = catTap(tap);
  if (A['dung-lai'] || mt(DJ) < moi) console.log('kế hoạch dựng', ghiKeHoach(tap, R));
  const b = bao(tap, R); fs.mkdirSync(path.join(ROOT, 'kiem'), { recursive: true }); fs.writeFileSync(path.join(ROOT, 'kiem', 'dung-' + tap + '.txt'), b.text + '\n'); console.log(b.text.split('\n').slice(1, 2).join('')); }
const DP = DV2 && fs.existsSync(DJ) ? JSON.parse(fs.readFileSync(DJ, 'utf8')) : null;
const engineT = Math.max(...fs.readdirSync(path.join(ROOT, 'engine')).filter(f => DV2 || !['dungphim.js', 'package.json'].includes(f)).map(f => mt(path.join(ROOT, 'engine', f))), mt(path.join(ROOT, 'shot.html'))); // dungphim.js chỉ ảnh hưởng tập bật dung_v2
const can = T.shots.filter(m => (!chi || chi.includes(m)) && (A.lai || mt(path.join(KD, m + '.mp4')) < Math.max(mt(path.join(SD, m + '.json')), mt(path.join(SD, 'giong.json')), DP ? mt(DJ) : 0, A['ke-engine'] ? 0 : engineT)));
if (!chi && !A['chi-ghep'] && can.length === T.shots.length) fs.rmSync(path.join(ROOT, 'kiem', tap + '.txt'), { force: true }); // render cả tập: ghi lại nhật ký kiểm từ đầu
console.log('can render', can.join(' ') || '(không)');
function chay(ma, lan = 0) {
  return new Promise(res => {
    const out = path.join(KD, ma); fs.rmSync(out, { recursive: true, force: true });
    const t0 = Date.now(); const soKhung = Math.round((G[ma]?.dai || 5) * 24); const p = spawn('node', ['render.mjs', '--shot', `shot/${tap}/${ma}.json`, '--w', W, '--h', H, '--out', out], { cwd: ROOT, timeout: Math.max(600000, soKhung * 12000) });
    let log = ''; p.stdout.on('data', d => log += d); p.stderr.on('data', d => log += d);
    p.on('close', () => {
      const tam = (log.match(/"tam":\[(.*?)\]/) || [])[1] || '';
      const r = spawnSync(FF, ['-v', 'error', '-framerate', '24', '-i', path.join(out, 'f%04d.jpg'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-y', path.join(KD, ma + '.mp4')]);
      fs.writeFileSync(path.join(KD, ma + '.tam'), tam);
      const kt = (log.match(/KIEM .*$/mg) || []).map(x => x.replace(/^.*KIEM /, '')); if (kt.length) { fs.mkdirSync(path.join(ROOT, 'kiem'), { recursive: true }); fs.appendFileSync(path.join(ROOT, 'kiem', tap + '.txt'), kt.join('\n') + '\n'); } // báo lỗi lớp/ vị trí đã tự bù → máy chủ đọc để sửa shot
      { const xv = kt.filter(x => /xoay vòng|lỗi nặng/i.test(x)) /* cả dòng "XOAY VÒNG … LỖI NẶNG" của kiemDienXuat (phim-dien-xuat) */, dx = path.join(ROOT, 'kiem', 'xoay-' + tap), fx = path.join(dx, ma + '.txt'); if (xv.length) { fs.mkdirSync(dx, { recursive: true }); fs.writeFileSync(fx, xv.join('\n') + '\n'); } else fs.rmSync(fx, { force: true }); } // lỗi XOAY VÒNG theo từng shot (render lại shot đã sửa thì tự xoá) → cuối dung_tap chặn
      console.log(ma, 'xong', ((Date.now() - t0) / 1000).toFixed(0) + 's', r.status === 0 ? '' : 'LỖI MÃ HOÁ', (log.match(/lỗi trang.*$/m) || [''])[0]);
      fs.rmSync(out, { recursive: true, force: true });
      if (r.status !== 0 && lan < 1) { console.log(ma, 'thử lại'); return chay(ma, lan + 1).then(res); } res();
    });
  });
}
if (!A['chi-ghep']) { const q = [...can]; await Promise.all(Array.from({ length: SONG }, async () => { while (q.length) await chay(q.shift()); })); }
if (chi && !A.ghep) process.exit(0);
// âm thanh
spawnSync(process.platform === 'win32' ? 'python' : 'python3', [path.join(ROOT, 'am_tap.py'), tap], { stdio: 'inherit' });
// thẻ ghi công cuối
const tam = new Set(T.shots.flatMap(m => (fs.existsSync(path.join(KD, m + '.tam')) ? fs.readFileSync(path.join(KD, m + '.tam'), 'utf8') : '').split(',').map(s => s.replace(/"/g, '')).filter(Boolean)));
const credit = [T.tieu_de || tap, 'Dựng 3D: three.js + @pixiv/three-vrm' + (new Set(Object.values(G).flatMap(v => (v.thoai || []).filter(l => l.text).map(l => l.may || 'edge'))).has('edge') ? ' · Giọng: Microsoft Edge TTS' : '') + ' · Nhạc, tiếng động tự tạo']; // K16: chỉ ghi Edge khi có câu thật sự đọc bằng Edge (VieNeu/ Piper có dòng riêng bên dưới)
{ const may = new Set(Object.values(G).flatMap(v => (v.thoai || []).map(l => l.may || 'edge'))); if (may.has('vieneu')) credit.push('Giọng: VieNeu-TTS (Pham Nguyen Ngoc Bao, Apache-2.0)'); if (may.has('piper')) credit.push('Giọng nữ: Piper vi_VN-vais1000 (dữ liệu VAIS-1000, CC BY 4.0; nền Hi-Fi TTS, CC BY 4.0)'); } // giọng mới (phim-am-thanh)
{ const f = path.join(ROOT, 'khung-' + tap, 'am-nguon.json'); if (fs.existsSync(f)) { const N = JSON.parse(fs.readFileSync(f, 'utf8')); if (N.nhac_tu_soan) credit.push('Nhạc: tự sáng tác · phối GeneralUser GS (S. Christian Collins) + FluidSynth'); if (N.tieng_that) credit.push('Tiếng động thu thật: OpenGameArt.org + Wikimedia Commons (CC0/ phạm vi công cộng)'); } } // nguồn âm (phim-am-thanh)
credit.push('Nhân vật Vương Lâm: VRoid Studio (phim-3d)');
{ const hu = T.shots.flatMap(m => { try { return JSON.parse(fs.readFileSync(path.join(SD, m + '.json'), 'utf8')).hu || []; } catch { return []; } });
  if (hu.some(h => ['bach-ho', 'xe-ngua'].includes(h.loai) || (h.loai === 'thu' && h.ten !== 'chim'))) credit.push('Thú: Quaternius (CC0)');
  if (hu.some(h => h.loai === 'thu' && h.ten === 'chim')) credit.push('Hawk Lp Rigged by Sherkiz (CC BY 3.0, poly.pizza/m/RkN6MEbP6g) — đã chỉnh sửa'); }
if (tam.size) credit.push('Nhân vật tạm: Seed-san model by VirtualCast, Inc. (VRM Public License 1.0)', 'VRM1_Constraint_Twist_Sample (c) pixiv Inc. (VRM Public License 1.0)');
fs.writeFileSync(path.join(KD, 'credit.txt'), credit.join('\n'));
// phông chữ: Windows / Mac / Docker Linux
const FONT = ['C:/Windows/Fonts/arial.ttf', '/System/Library/Fonts/Supplemental/Arial.ttf', '/usr/share/fonts/truetype/freefont/FreeSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'].find(f => fs.existsSync(f)).replace(':', '\\:');
const card = path.join(KD, 'credit.mp4');
spawnSync(FF, ['-v', 'error', '-f', 'lavfi', '-i', `color=c=black:s=${W}x${H}:d=${DP ? Math.min(6, Math.max(T.them_cuoi || 3, 3 + 0.35 * credit.length)).toFixed(2) : (T.them_cuoi || 3)}:r=24`, '-vf', `drawtext=fontfile='${FONT}':textfile='${path.join(KD, 'credit.txt').replace(/\\/g, '/').replace(':', '\\:')}':fontsize=${Math.round(H * 0.042)}:fontcolor=white:line_spacing=${Math.round(H * 0.02)}:x=(w-tw)/2:y=(h-th)/2,fade=t=in:st=0:d=0.5`, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-y', card]); // dựng v2: thẻ ghi công dài theo số dòng (4–6 s) — review lấy khung mỗi 10 s từng không thấy thẻ 3 s (K16)
const list = path.join(KD, 'list.txt'); fs.writeFileSync(list, [...T.shots.map(m => `file '${path.join(KD, m + '.mp4').replace(/\\/g, '/')}'`), `file '${card.replace(/\\/g, '/')}'`].join('\n'));
const XD = path.join(ROOT, '..', 'xuat'); fs.mkdirSync(XD, { recursive: true });
const dst = path.join(XD, tap + (NHAP ? '-nhap' : '') + '.mp4');
let xong = false; if (DP) { const { ghepDung } = await import('./ghep_dung.mjs'); xong = ghepDung({ FF, FONT, W, H, KD, T, DP, am: path.join(ROOT, 'khung-' + tap, 'am.wav'), card, dst, crf: A.crf || (NHAP ? 26 : 21) }); if (!xong) console.log('GHÉP dựng v2 lỗi → ghép kiểu cũ'); }
const r = xong ? { status: 0 } : spawnSync(FF, ['-v', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-i', path.join(ROOT, 'khung-' + tap, 'am.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', String(A.crf || (NHAP ? 26 : 21)), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ac', '2', '-shortest', '-movflags', '+faststart', '-y', dst], { stdio: 'inherit' });
console.log('GHÉP', r.status === 0 ? 'xong' : 'lỗi', dst, (fs.statSync(dst).size / 1e6).toFixed(1) + 'MB');
// KIỂM XOAY VÒNG (chủ dự án 02/01/2027, lỗi nặng mau-dung T46): shot nào có nhân vật quay > 360°/2 s hoặc máy > 180°/1 s → thoát mã 3, mac_tu_chay không đưa lên
{ const dx = path.join(ROOT, 'kiem', 'xoay-' + tap); const ds = fs.existsSync(dx) ? fs.readdirSync(dx).filter(f => T.shots.includes(f.replace(/\.txt$/, ''))) : [];
  if (ds.length) { console.error('\n🛑 KIỂM XOAY VÒNG TRƯỢT — KHÔNG ĐƯA LÊN ' + tap + ':\n' + ds.map(f => '  ' + fs.readFileSync(path.join(dx, f), 'utf8').trim()).join('\n') + '\nSửa shot/ engine rồi render lại các shot trên (kiem/xoay-' + tap + '/).'); process.exit(3); } }
