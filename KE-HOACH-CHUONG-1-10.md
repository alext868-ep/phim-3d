# Kế hoạch: Tiên Nghịch chương 1–10 (3D toon) — chủ dự án giao 01/01/2027

Hướng duy nhất: `.claude/skills/phim-3d/SKILL.md`. Làm liên tục đến khi xong, ghép thành video hoàn chỉnh.

## Chia tập (dự kiến, phiên kịch bản chốt lại)
- Mỗi tập ~2–3 phút, gộp 1–3 chương theo mạch truyện. Chương 1 = Tập 1 "Ly hương" (đã có kịch bản).
- Thành phẩm cuối: `xuat/tap-01.mp4` … và `xuat/tien-nghich-chuong-1-10.mp4` (ghép tất cả, có tiêu đề tập).

## Ai làm gì (tránh đè tệp nhau)
| Bên | Làm | Chỉ được ghi vào |
|---|---|---|
| **Mac** (Claude trên Mac + VRoid Studio) | tạo nhân vật `.vrm` theo hàng đợi `VIEC-MAC.md` | `thu-3d/nhan-vat/*.vrm`, `*.vroid`, ảnh xem thử `thu-3d/nhan-vat/*-xem.jpg`, đánh dấu trong `VIEC-MAC.md` |
| **Windows – phim-kich-ban** | đọc chương 2–10 (nguồn chính thức), tóm tắt, kịch bản + dàn cảnh từng tập, danh sách nhân vật/bối cảnh; thêm nhân vật mới vào `VIEC-MAC.md` | `truyen/`, `kich-ban/`, `VIEC-MAC.md` (chỉ THÊM dòng mới) |
| **Windows – phim-3d** | engine 3D, bối cảnh, hành động, hiệu ứng tiên hiệp, giọng, nhạc, dựng từng tập, ghép | `thu-3d/` (trừ `thu-3d/nhan-vat/`), `xuat/` |

## Hợp đồng tệp
- `VIEC-MAC.md`: mỗi nhân vật một mục `- [ ] ma-nv — mô tả ngắn — tờ mẫu/ghi chú`. Mac làm xong đổi `[ ]` → `[x]` + tên tệp. Không xoá dòng của người khác.
- Nhân vật: `thu-3d/nhan-vat/<ma-nv>.vrm` (mã: vuong-lam-15t, cha, me, chu-tu, bac-ca, vuong-trac, …). Chưa có `.vrm` thì phim-3d dùng tạm Seed-san đổi màu và ghi chú, khi có thì render lại shot đó.
- Kịch bản tập: `kich-ban/tap-NN.md` (mạch + thoại + dàn cảnh từng shot: bối cảnh, ai đứng đâu, làm gì, máy quay, hiệu ứng, âm thanh).

## Nhịp làm việc git
- Trước mỗi việc: `git pull --rebase`. Xong mỗi việc nhỏ: `git add <chỉ tệp của mình>` → `git commit` → `git push`. Bị từ chối thì pull --rebase rồi push lại.
- Không commit: `node_modules/`, thư mục khung render, log, phiên đăng nhập, token.
