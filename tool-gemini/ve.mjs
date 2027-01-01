// Vẽ ảnh hàng loạt qua giao diện web Gemini (chạy ẩn).
//   node ve.mjs <tệp-việc.json> [--hien] [--chi id1,id2]
// Tệp việc: [{ "id": "c01", "prompt": "...", "refs": ["../nhan-vat/vuong-lam-15t-goc.jpg"], "out": "../canh/c01.png" }]
// Cảnh đã có tệp out thì bỏ qua (chạy lại được khi bị ngắt giữa chừng).
import fs from 'node:fs';
import path from 'node:path';
import { moChrome, GEMINI, ngu, ngauNhien } from './chung.mjs';

const args = process.argv.slice(2);
const tepViec = args.find((a) => !a.startsWith('--'));
if (!tepViec) { console.error('Thiếu tệp việc'); process.exit(1); }
const hien = args.includes('--hien');
const chiIdx = args.indexOf('--chi');
const chi = chiIdx >= 0 ? args[chiIdx + 1].split(',') : null;
const goc = path.dirname(path.resolve(tepViec));
// Tệp việc có thể là mảng, hoặc { "chung": "câu mở đầu dán trước mọi prompt", "viec": [...] }
const duLieu = JSON.parse(fs.readFileSync(tepViec, 'utf8'));
const chung = Array.isArray(duLieu) ? '' : (duLieu.chung ?? '');
const viec = (Array.isArray(duLieu) ? duLieu : duLieu.viec)
  .filter((v) => !chi || chi.includes(v.id))
  .map((v) => ({ ...v, prompt: chung ? `${chung}\n\n${v.prompt}` : v.prompt, out: path.resolve(goc, v.out), refs: (v.refs ?? []).map((r) => path.resolve(goc, r)) }));

const thuMucLoi = path.join(goc, 'loi');
const ctx = await moChrome({ an: !hien });
const page = ctx.pages()[0] ?? (await ctx.newPage());

async function dinhKem(files) {
  if (!files.length) return;
  // Cách 1: bấm nút tải lên rồi chọn "Tải tệp lên" -> hộp chọn tệp
  const nut = page.locator('button[aria-label*="tải lên" i], button[aria-label*="tải tệp" i], button[aria-label*="upload" i]').first();
  try {
    const [chooser] = await Promise.all([
      page.waitForEvent('filechooser', { timeout: 8000 }),
      (async () => {
        await nut.click();
        const muc = page.getByRole('menuitem', { name: /tải tệp|upload file|tệp|files/i }).first();
        if (await muc.isVisible({ timeout: 3000 }).catch(() => false)) await muc.click();
      })(),
    ]);
    await chooser.setFiles(files);
  } catch {
    // Cách 2: ô input file ẩn
    await page.locator('input[type=file]').first().setInputFiles(files);
  }
  // lần đầu tải ảnh lên, Gemini hiện hộp điều khoản "Tạo nội dung từ hình ảnh và tệp":
  // chủ tài khoản phải tự bấm Đồng ý (chạy dang-nhap.mjs, tải thử 1 ảnh) — tool không bấm thay.
  if (await page.locator('mat-dialog-actions').isVisible({ timeout: 3000 }).catch(() => false))
    throw new Error('Gemini đang hỏi đồng ý điều khoản tải ảnh — cần chủ tài khoản tự bấm (dang-nhap.mjs)');
  // chờ ảnh đính kèm tải xong
  await ngu(4000 + files.length * 1500);
}

async function soAnh() {
  return page.locator('model-response img, generated-image img, .generated-image img').count();
}

async function layAnhMoi(truoc) {
  const han = Date.now() + 240_000;
  while (Date.now() < han) {
    await ngu(3000);
    const n = await soAnh();
    if (n > truoc) {
      await ngu(4000); // cho ảnh hiện đủ nét
      const img = page.locator('model-response img, generated-image img, .generated-image img').last();
      // Cách 1: nút "Tải xuống hình ảnh kích thước đầy đủ" (ảnh gốc, nét nhất)
      try {
        await img.hover();
        const nutTai = page.locator('model-response').last().locator('button[aria-label*="kích thước đầy đủ" i], button[aria-label*="full size" i], button[aria-label*="Download" i]').first();
        const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 90000 }), nutTai.click({ timeout: 10000, force: true })]);
        const tam = await dl.path();
        if (tam) return fs.readFileSync(tam);
      } catch (e) { console.log('  (không tải được bằng nút, dùng cách khác)', e.message.split('\n')[0]); }
      let src = await img.getAttribute('src');
      if (process.env.GO_LOI) {
        console.log('  src:', src?.slice(0, 200));
        console.log('  nut:', JSON.stringify(await page.locator('model-response').last().locator('button').evaluateAll((a) => a.map((x) => x.getAttribute('aria-label') || x.innerText.trim()))));
      }
      // Cách 2: tải theo đường dẫn ảnh bằng phiên đăng nhập; ảnh googleusercontent: đổi hậu tố cỡ thành =s0 (ảnh gốc)
      if (src && src.startsWith('http')) {
        if (/googleusercontent\.com/.test(src)) src = src.replace(/=[swh]\d[^/]*$/, '') + '=s0';
        const r = await page.request.get(src).catch(() => null);
        if (r && r.ok()) return await r.body();
      }
      const b64 = await page.evaluate(async (u) => {
        const r = await fetch(u);
        const b = await r.blob();
        return await new Promise((ok) => { const f = new FileReader(); f.onload = () => ok(f.result.split(',')[1]); f.readAsDataURL(b); });
      }, src).catch(() => null);
      if (b64) return Buffer.from(b64, 'base64');
      return await img.screenshot(); // dự phòng
    }
    const chan = await page.getByText(/không thể tạo|can't generate|giới hạn|limit|thử lại sau|try again later/i).last().isVisible().catch(() => false);
    if (chan) throw new Error('Gemini từ chối hoặc đã hết lượt');
  }
  throw new Error('Quá 4 phút chưa có ảnh');
}

let ok = 0, loi = 0;
for (const v of viec) {
  if (fs.existsSync(v.out)) { console.log(`[bỏ qua] ${v.id} đã có`); continue; }
  console.log(`[vẽ] ${v.id}`);
  try {
    await page.goto(GEMINI, { waitUntil: 'domcontentloaded' });
    if (page.url().includes('accounts.google.com')) throw new Error('Chưa đăng nhập — chạy dang-nhap.mjs');
    const o = page.locator('div[contenteditable="true"]').first();
    await o.waitFor({ timeout: 30000 });
    await dinhKem(v.refs);
    const truoc = await soAnh();
    // tắt khung gợi ý tính năng (tooltip) nếu đang che ô nhập
    if (await page.locator('.cdk-overlay-backdrop-showing').count()) {
      await page.keyboard.press('Escape');
      await ngu(800);
      if (await page.locator('.cdk-overlay-backdrop-showing').count()) await page.locator('.cdk-overlay-backdrop-showing').first().click({ force: true });
      await ngu(800);
    }
    await o.focus();
    await page.keyboard.insertText(v.prompt);
    await ngu(800);
    await page.keyboard.press('Enter');
    const buf = await layAnhMoi(truoc);
    fs.mkdirSync(path.dirname(v.out), { recursive: true });
    fs.writeFileSync(v.out, buf);
    console.log(`[xong] ${v.id} -> ${v.out}`);
    ok++;
  } catch (e) {
    loi++;
    console.log(`[lỗi] ${v.id}: ${e.message}`);
    fs.mkdirSync(thuMucLoi, { recursive: true });
    await page.screenshot({ path: path.join(thuMucLoi, `${v.id}.png`), fullPage: true }).catch(() => {});
    if (/hết lượt|đăng nhập|điều khoản/.test(e.message)) break;
  }
  await ngu(ngauNhien(45_000, 90_000)); // giãn cách cho giống người dùng
}
console.log(`Xong: ${ok} ảnh, ${loi} lỗi`);
await ctx.close();
