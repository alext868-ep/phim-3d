// node render.mjs --w 1920 --h 1080 --fps 24 --frames 240 [--only 0,60,130] --out khung
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const A = Object.fromEntries(process.argv.slice(2).join(' ').split('--').filter(Boolean).map(s => { const [k, ...v] = s.trim().split(' '); return [k, v.join(' ')]; }));
const W = +(A.w || 1920), H = +(A.h || 1080), FPS = +(A.fps || 24); let N = +(A.frames || 240);
if (A.shot) A.page = 'shot.html?shot=' + A.shot.split(String.fromCharCode(92)).join('/');
const OUT = path.resolve(A.out || 'khung');
const only = A.only ? A.only.split(',').map(Number) : null;
const ROOT = path.dirname(fileURLToPath(import.meta.url));
fs.mkdirSync(OUT, { recursive: true });

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.vrm': 'application/octet-stream', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); }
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
page.on('console', m => console.log('[trang]', m.text()));
page.on('requestfailed', q => console.log('[fail]', q.url())); page.on('response', r => { if (r.status() >= 400) console.log('[404]', r.url()); });
page.on('pageerror', e => console.log('[lỗi trang]', e.message));
await page.goto(`http://localhost:${port}/${A.page || 'scene.html'}${(A.page || '').includes('?') ? '&' : '?'}w=${W}&h=${H}&fps=${FPS}`);
await page.waitForFunction(() => window.ready, null, { timeout: 60000 });
console.log('rig', JSON.stringify(await page.evaluate(() => window._rig)));
if (A.info) console.log(await page.evaluate(() => window._meshInfo.join('\n')));
if (!A.page && fs.existsSync(path.join(ROOT, 'env.json'))) await page.evaluate(a => window.setEnv(a), JSON.parse(fs.readFileSync(path.join(ROOT, 'env.json'))));

if (A.shot && !A.frames) N = await page.evaluate(() => window._frames);
const t0 = Date.now();
const list = only || [...Array(N).keys()];
// lò xo tóc cần chạy tuần tự: với --only vẫn chạy mọi khung trước đó nhưng chỉ lưu khung được chọn
const last = Math.max(...list);
for (let f = 0; f <= last; f++) {
  const want = list.includes(f);
  const url = await page.evaluate(([f, want]) => { const u = window.renderFrame(f); return want ? u : null; }, [f, want]);
  if (want) fs.writeFileSync(path.join(OUT, `f${String(f).padStart(4, '0')}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
  if (f % 24 === 0) console.log(`khung ${f}/${last}  ${((Date.now() - t0) / (f + 1) / 1000).toFixed(2)} s/khung`);
}
console.log(`XONG ${last + 1} khung trong ${((Date.now() - t0) / 1000).toFixed(1)} s = ${((Date.now() - t0) / (last + 1) / 1000).toFixed(2)} s/khung`);
await browser.close(); srv.close();
