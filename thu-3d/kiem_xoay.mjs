// KIỂM XOAY VÒNG (Mac): chạy hết khung của shot, đo góc hông + đầu từng người (thế giới) và góc máy, không lưu ảnh.
//   node kiem_xoay.mjs --shot shot/tap-46/s30.json [--dai 1] (--dai: in góc mỗi 6 khung)
// Báo: quay > 300 độ cộng dồn trong 3 s, > 540 độ/s giữa hai khung cùng cú máy (giật hướng), máy > 90° trong 1 s khi shot không ghi quay-vong/ duong/ xoay_may. Mã thoát 1 khi có lỗi
// gốc: node render.mjs --w 1920 --h 1080 --fps 24 --frames 240 [--only 0,60,130] --out khung
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const A = Object.fromEntries(process.argv.slice(2).join(' ').split('--').filter(Boolean).map(s => { const [k, ...v] = s.trim().split(' '); return [k, v.join(' ')]; }));
const W = 320, H = 180, FPS = +(A.fps || 24); let N = +(A.frames || 240);
if (A.shot) A.page = 'shot.html?shot=' + A.shot.split(String.fromCharCode(92)).join('/');
const OUT = path.resolve(A.out || 'khung');
const only = A.only ? A.only.split(',').map(Number) : null;
const ROOT = path.dirname(fileURLToPath(import.meta.url));


const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.vrm': 'application/octet-stream', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
  if (path.basename(p) === 'shot.html') { r.writeHead(200, { 'content-type': 'text/html' }); return r.end(fs.readFileSync(p, 'utf8').replace('window.ready = true;', 'window._NVdo = NV; window._kdo = k; window.ready = true;')); }
  r.writeHead(200, { 'content-type': MIME[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r);
}).listen(0);
const port = srv.address().port;

// Chrome: biến môi trường CHROME nếu có, không thì Chromium của Playwright (Mac/Win: npx playwright install chromium)
function timChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  try { if (fs.existsSync(chromium.executablePath())) return undefined; } catch {}
  // bản Playwright đã cài khác phiên bản: lấy bản chrome-headless-shell/chromium mới nhất có sẵn
  const goc = process.platform === 'win32' ? path.join(process.env.LOCALAPPDATA || '', 'ms-playwright')
    : process.platform === 'darwin' ? path.join(process.env.HOME || '', 'Library/Caches/ms-playwright') : path.join(process.env.HOME || '', '.cache/ms-playwright');
  const ung = fs.existsSync(goc) ? fs.readdirSync(goc).filter(d => /^chromium/.test(d)).sort().reverse() : [];
  for (const d of ung) {
    for (const p of ['chrome-headless-shell-win64/chrome-headless-shell.exe', 'chrome-win/chrome.exe', 'chrome-headless-shell-mac-arm64/chrome-headless-shell', 'chrome-headless-shell-mac-x64/chrome-headless-shell', 'chrome-headless-shell-linux64/chrome-headless-shell']) {
      const f = path.join(goc, d, p); if (fs.existsSync(f)) return f;
    }
  }
  return undefined; // để Playwright tự báo: chạy npx playwright install chromium
}
const chromeExe = timChrome();
const browser = await chromium.launch({ ...(chromeExe ? { executablePath: chromeExe } : {}), args: [...(process.platform === 'darwin' && !process.env.CPU ? ['--use-angle=metal', '--enable-gpu-rasterization'] : ['--use-gl=angle', '--use-angle=swiftshader']), '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: W, height: H } });

page.on('requestfailed', q => console.log('[fail]', q.url())); page.on('response', r => { if (r.status() >= 400) console.log('[404]', r.url()); });
page.on('pageerror', e => console.log('[lỗi trang]', e.message));
await page.goto(`http://localhost:${port}/${A.page || 'scene.html'}${(A.page || '').includes('?') ? '&' : '?'}w=${W}&h=${H}&fps=${FPS}`);
await page.waitForFunction(() => window.ready, null, { timeout: 60000 });
console.log('rig', JSON.stringify(await page.evaluate(() => window._rig)));
if (A.info) console.log(await page.evaluate(() => window._meshInfo.join('\n')));
if (!A.page && fs.existsSync(path.join(ROOT, 'env.json'))) await page.evaluate(a => window.setEnv(a), JSON.parse(fs.readFileSync(path.join(ROOT, 'env.json'))));

if (A.shot && !A.frames) N = await page.evaluate(() => window._frames);
let MAY_XOAY = false; try { const SJ = JSON.parse(fs.readFileSync(path.join(ROOT, A.shot), 'utf8')); MAY_XOAY = !!SJ.xoay_may || [].concat(SJ.may || []).some(m => m && (m.kieu === 'quay-vong' || m.duong)); } catch {}
const D = []; for (let f = 0; f < N; f++) D.push(await page.evaluate(f => { window.renderFrame(f); const o = {}; const yaw = b => { const e = b.matrixWorld.elements; if (b !== window._kdo.camera && e[5] / Math.hypot(e[4], e[5], e[6]) < 0.5) return null; /* đang ngã/ nằm/ cúi gập: góc quay quanh trục đứng vô nghĩa */ return Math.atan2(e[8], e[10]) * 57.2958; };
  for (const [id, nv] of Object.entries(window._NVdo)) { if (!nv.vrm?.scene?.visible) continue; o[id] = [yaw(nv.root), yaw(nv.B('hips')), yaw(nv.B('head'))]; } const c = window._kdo.camera; c.updateMatrixWorld(); return { o, cam: yaw(c), p: c.position.toArray() }; }, f));
await browser.close(); srv.close(); const q = (a, b) => { const d = ((a - b + 540) % 360 + 360) % 360 - 180; return d; }; let loi = 0;
const ids = new Set(D.flatMap(x => Object.keys(x.o))); ids.add('MÁY');
for (const id of ids) for (const [j, ten] of (id === 'MÁY' ? [[0, 'máy']] : [[1, 'hông'], [2, 'đầu']])) { const v = D.map(x => id === 'MÁY' ? x.cam : x.o[id]?.[j]); const d = v.map((a, i) => i && a != null && v[i - 1] != null ? q(a, v[i - 1]) : 0);
  const cat = D.map((x, i) => i > 0 && Math.hypot(...x.p.map((a, r) => a - D[i - 1].p[r])) > 0.35); let tong = 0, mx = 0, mxf = 0, c3 = 0, c3f = 0, giat = []; // cat = mốc cắt máy
  for (let i = 1; i < d.length; i++) { const a = Math.abs(d[i]); if (id === 'MÁY' && cat[i]) { d[i] = 0; continue; } tong += a; if (a > mx) { mx = a; mxf = i; } if (a > 22) giat.push(`${(i / FPS).toFixed(2)}s ${d[i].toFixed(0)}°${cat[i] ? '(đúng mốc cắt)' : ''}`); let s = 0; for (let k = Math.max(1, i - 3 * FPS); k <= i; k++) s += Math.abs(d[k]); if (s > c3) { c3 = s; c3f = i; } }
  let c1 = 0, c1f = 0; if (id === 'MÁY' && !MAY_XOAY) for (let i = 1; i < d.length; i++) { let s1 = 0; for (let k = Math.max(1, i - FPS + 1); k <= i; k++) s1 += Math.abs(d[k]); if (s1 > c1) { c1 = s1; c1f = i; } } // (phim-my-thuat) máy quay > 90° trong 1 s mà shot không ghi quay-vong/ duong/ xoay_may
  if (c1 > 90) console.log(`${A.shot} MÁY: quay ${c1.toFixed(0)}° trong 1 s (tới ${(c1f / FPS).toFixed(1)}s) mà shot không ghi máy xoay`);
  const xau = c3 > 300 || giat.length || c1 > 90; if (xau) loi++; if (xau || A.dai) console.log(`${A.shot} ${id}/${ten}: cộng dồn ${tong.toFixed(0)}° · nặng nhất 3 s ${c3.toFixed(0)}° (tới ${(c3f / FPS).toFixed(1)}s) · giật ${giat.slice(0, 8).join(', ') || 'không'}`);
  if (A.dai) console.log('   ' + v.filter((_, i) => i % 6 === 0).map(a => a == null ? '-' : Math.round(a)).join(' ')); }
process.exitCode = loi ? 1 : 0; // mã thoát 1 = có lỗi → dung_tap/ mac_tu_chay không upload
console.log(`${A.shot}: ${loi ? loi + ' chỗ XOAY/ GIẬT' : 'ổn'} (${N} khung)`);
