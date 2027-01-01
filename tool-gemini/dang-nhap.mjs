// Chạy 1 lần, có cửa sổ: đăng nhập tài khoản Google PHỤ vào Gemini, xong thì đóng cửa sổ Chrome.
//   node dang-nhap.mjs
import { moChrome, GEMINI } from './chung.mjs';

const ctx = await moChrome({ an: false });
const page = ctx.pages()[0] ?? (await ctx.newPage());
await page.goto(GEMINI);
console.log('Đăng nhập tài khoản Google phụ trong cửa sổ Chrome, vào được Gemini rồi thì đóng cửa sổ.');
await new Promise((r) => ctx.on('close', r));
console.log('Đã lưu phiên đăng nhập.');
