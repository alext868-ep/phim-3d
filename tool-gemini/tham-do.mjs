// Thăm dò giao diện Gemini (gỡ lỗi): liệt kê nút, bấm nút "+" và liệt kê menu.
import { moChrome, GEMINI, ngu } from './chung.mjs';

const c = await moChrome();
const p = c.pages()[0] ?? (await c.newPage());
await p.goto(GEMINI, { waitUntil: 'domcontentloaded' });
await ngu(5000);
const labs = await p.locator('button').evaluateAll((a) => a.map((x) => x.getAttribute('aria-label')).filter(Boolean));
console.log('BTN', JSON.stringify(labs));
const o = p.locator('div[contenteditable="true"]').first();
const box = await o.boundingBox();
console.log('o nhap', box);
// nút "+" nằm bên trái ô nhập
const plus = p.locator('button').filter({ has: p.locator('mat-icon[fonticon="add_2"], mat-icon[data-mat-icon-name="add_2"]') }).first();
let ok = await plus.count();
console.log('plus by icon', ok);
if (!ok && box) await p.mouse.click(box.x - 25, box.y + box.height / 2);
else await plus.click();
await ngu(2000);
const items = await p.locator('[role=menuitem], [role=menu] button, .mat-mdc-menu-content button').evaluateAll((a) => a.map((x) => (x.getAttribute('aria-label') || x.innerText || '').trim()));
console.log('MENU', JSON.stringify(items));
await p.screenshot({ path: 'tham-do2.png' });
await c.close();
