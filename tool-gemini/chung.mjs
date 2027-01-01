// Phần dùng chung: mở Chrome thật với hồ sơ riêng (giữ phiên đăng nhập tài khoản Google phụ).
import { chromium } from 'playwright';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const HO_SO = path.join(__dirname, 'ho-so-chrome'); // không chia sẻ, không đưa lên mạng
export const GEMINI = 'https://gemini.google.com/app';

export async function moChrome({ an = true } = {}) {
  return chromium.launchPersistentContext(HO_SO, {
    channel: 'chrome',
    headless: an,
    viewport: { width: 1366, height: 900 },
    locale: 'vi-VN',
    args: ['--disable-blink-features=AutomationControlled'],
  });
}

export const ngu = (ms) => new Promise((r) => setTimeout(r, ms));
export const ngauNhien = (a, b) => a + Math.floor(Math.random() * (b - a));
