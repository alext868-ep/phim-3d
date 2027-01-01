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
- Không cần cài node/python/ffmpeg — việc render do máy chủ làm. (Nếu sau này muốn render trên Mac: dùng Docker, sẽ có Dockerfile.)
