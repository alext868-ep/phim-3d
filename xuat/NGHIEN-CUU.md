# Nghiên cứu skill/ công cụ ngoài (phim-nghien-cuu, 02/01/2027)

Chấm: Hợp = hợp dự án (1–5), GP = giấy phép, Tin = độ tin cậy (sao GitHub, người duy trì, cập nhật), Công = công sức tích hợp.

## Đã áp dụng
| Nguồn | GP | Tin | Hợp | Công | Áp dụng thế nào |
|---|---|---|---|---|---|
| CloudAI-X/threejs-skills | MIT | ~6k sao, cập nhật 12/2026, đối chiếu three r188 | 5 | thấp | chắt lọc → `.claude/skills/phim-3d/anh-sang.md` (bóng, thứ tự hậu kỳ, AO, hiệu năng) |
| digitalsamba/agent-video-toolkit | MIT | ~3.2k sao | 4 | thấp | skill ffmpeg/ video-story → `hau-ky.md`, một phần `dien-anh.md` |
| N8python/n8ao (+ pmndrs/postprocessing) | CC0 / Zlib | 550 / 3.4k sao, cập nhật 12/2026–01/2027 | 5 | vừa | cài vào `thu-3d`; thử 1 khung `de-xuat/thu-n8ao.html` — AO thấy rõ; đề xuất gắn vào `dienanh.js` |
| Tự viết: viseme tiếng Việt (ý từ met4citizen/TalkingHead, MIT, 1.8k sao) | — | — | 5 | thấp | `thu-3d/de-xuat/viseme_vi.py` — nhép miệng theo âm tiết thay sóng sin |
| pixiv/three-vrm (+ issue #1404), spec MToon 1.0 | MIT | 2.5k sao, pixiv | 5 | thấp | bảng tham số MToon tường minh → `vrm.md` |
| Kỹ thuật "animate on 2s" (Guilty Gear Xrd, GDC 2015) | kiến thức | — | 4 | thấp | `tu-the.md` §3 + mẫu code `nhip: 2` |
| CMU mocap + vrm-c/bvh2vrma + @pixiv/three-vrm-animation | CMU: thương mại được, cấm bán lại; MIT | bvh2vrma của VRM Consortium | 4 | vừa (Mac) | hướng dẫn `VIEC-MAC.md` "Công cụ mới" mục 1 |
| @mediapipe/tasks-vision + kalidokit | Apache-2.0 / MIT | 38k / 5.8k sao | 3 | cao (Mac) | hướng dẫn `VIEC-MAC.md` mục 2 (chỉ video tự quay) |
| Ngữ pháp điện ảnh + 12 nguyên lý hoạt hình | kiến thức chung | — | 5 | thấp | `dien-anh.md`, `tu-the.md` |

## Đã loại
| Nguồn | Lý do |
|---|---|
| kajisho5/ffmpeg-skill (20k sao) | giấy phép NOASSERTION (không rõ) |
| mrgoonie/claudekit-skills, emalorenzo/three-agent-skills | không có giấy phép |
| sickn33/agentic-awesome-skills | tổng hợp lại từ nguồn khác, trùng threejs-skills |
| Bandai Namco Research Motion Dataset | CC BY-NC-ND — cấm thương mại |
| XR Animator / SystemAnimator | CC BY-NC-SA |
| Gói VRMA miễn phí trên BOOTH (VRoid, Mananeko…) | điều khoản "sở thích"/ không rõ thương mại; cấm phân phối bản sửa |
| Bản CMU đóng gói lại trên 4TU | gắn CC BY-NC mâu thuẫn điều khoản gốc — chỉ lấy bản gốc |
| wawa-lipsync, wLipSync (MIT) | nhép miệng realtime bằng Web Audio; engine render theo khung offline → tự viết theo chữ hợp hơn |
| Skill AI video (Higgsfield, LTX, ElevenLabs, Remotion-shotcraft…) | trả phí/ ngoài hướng 3D toon |
| Mixamo | cần tài khoản |

## Việc tiếp theo
1. phim-my-thuat: tích hợp viseme (rẻ nhất, thấy ngay) → N8AO → `nhip: 2`; thử `--only` 640×360 ưu tiên thấp.
2. Mac: CMU → .vrma cho đi/ chạy/ ngồi/ ngã.
