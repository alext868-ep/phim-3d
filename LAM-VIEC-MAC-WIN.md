# Làm việc qua lại Mac ↔ Windows bằng git

Repo: github.com/alext868-ep/phim-3d. Nhánh: `main`. Hướng duy nhất: 3D toon — xem `.claude/skills/phim-3d/SKILL.md`.

## Quy tắc
1. Trước khi làm: **Pull**. Làm xong: **Commit + Push**. Commit nhỏ, thường xuyên.
2. Mỗi lúc chỉ một máy sửa một thư mục (ảnh/video/.vrm không gộp được khi xung đột).
3. Không đưa lên git: phiên đăng nhập Chrome (`tool-gemini/ho-so-chrome/`), token/khoá, `node_modules/`, thư mục khung render, log — đã chặn trong `.gitignore`.

## Phân vai
- **Máy chủ Windows** (Claude + phiên thợ): render, dựng, commit + push kết quả.
- **Mac** (chủ dự án): xem video, tạo nhân vật VRoid Studio → xuất `.vrm` vào `thu-3d/nhan-vat/` → commit + push.

## Mac cần gì
- **GitHub Desktop** (app, không cần dòng lệnh): Clone repo → Pull/Push bằng nút.
- **VRoid Studio** (miễn phí) khi tạo nhân vật.
- Chỉ xem: mở `thu-3d/thu-10s.mp4`, `thu-3d/thu-danh-nhau-10s.mp4`.

## Chạy thử render trên Mac (tuỳ chọn)
Cần Node.js (tải bộ cài .pkg ở nodejs.org, bản LTS). Trong Terminal:
```bash
cd <thư mục repo>/thu-3d
npm install                        # cài three, three-vrm, playwright vào thu-3d/node_modules (xoá thư mục là sạch)
npx playwright install chromium    # tải Chromium riêng cho Playwright (~150MB, ở ~/Library/Caches/ms-playwright)
node render.mjs --page danh.html --w 640 --h 360 --frames 240 --out khung-thu   # đoạn đánh nhau, ra ảnh JPG từng khung
```
Xem ảnh trong `thu-3d/khung-thu/`. Muốn ghép thành video cần thêm ffmpeg (tải bản dựng sẵn cho Mac ở evermeet.cx/ffmpeg, đặt cạnh repo): 
`ffmpeg -framerate 24 -i khung-thu/f%04d.jpg -i am-danh.wav -c:v libx264 -pix_fmt yuv420p -shortest thu.mp4`
Gỡ sạch: xoá `thu-3d/node_modules`, `thu-3d/khung-thu`, `~/Library/Caches/ms-playwright`.
