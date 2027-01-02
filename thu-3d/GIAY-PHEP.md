# Giấy phép tư liệu — bản thử 3D (thu-10s.mp4)

## Nhân vật: Seed-san (VRM mẫu của VRM Consortium)
- Tệp: `tai-ve/Seed-san.vrm`, tải ngày 01/01/2027 từ
  https://github.com/vrm-c/vrm-specification/tree/master/samples/Seed-san (không cần đăng nhập).
- README gốc (nguyên văn):
  > ## License Information
  > [VRM Public License 1.0](https://vrm.dev/en/licenses/1.0/index)
  > Seed-san model by VirtualCast, Inc.
- Thiết lập giấy phép nằm trong tệp VRM (meta, nguyên văn):
  ```
  "authors": ["VirtualCast, Inc."], "copyrightInformation": "VirtualCast, Inc.",
  "licenseUrl": "https://vrm.dev/licenses/1.0/",
  "avatarPermission": "everyone",
  "commercialUsage": "corporation",
  "creditNotation": "required",
  "allowRedistribution": true,
  "modification": "allowModificationRedistribution",
  "allowExcessivelyViolentUsage": true, "allowPoliticalOrReligiousUsage": true,
  "allowAntisocialOrHateUsage": true, "allowExcessivelySexualUsage": true
  ```
- Trích VRM Public License 1.0, Section 2(a)(1) (nguyên văn):
  > Subject to the terms and conditions of this Public License, the Licensor hereby grants You a worldwide, royalty-free, non-sublicensable, non-exclusive, irrevocable license to make Model Use of the Licensed Work Data, and to perform any of the following acts that the Licensor specifies in the License Settings ... Redistribute the Licensed Work Data, in whole or in part; make Avatar Use of the Licensed Work Data; create or reproduce Adapted Work Data; Redistribute any Adapted Work Data ...

  > "Model Use" means publicly transmitting, making available for transmission, or showing of a series of images obtained by Manipulating the 3D avatar pertaining to a specific VRM file for the purpose of having a third party view it, excluding Avatar Use.
- Hiểu ngắn: được dùng làm video đăng công khai, **kể cả thương mại cho công ty** (`commercialUsage: corporation`), được sửa (đổi màu áo/tóc, ẩn tay máy robot, ba lô). **BẮT BUỘC ghi công**: ghi trong mô tả/cuối video: `Seed-san model by VirtualCast, Inc. (VRM Public License 1.0)`.
- Đã sửa khi dựng (chỉ trong lúc chạy, không sửa tệp gốc): ẩn tay máy + ba lô + mặt robot, đổi áo trắng → xám nâu, tóc đen nhạt, găng xanh → nâu.

## Phần khác
- Bối cảnh (sân, bàn, ghế, hàng rào, nhà, bụi cây, đá, bụi nắng): tự dựng bằng code three.js.
- Phông xa `nen.jpg`: cắt từ ảnh nhà `canh/tap01/c02.png` (ảnh AI tạo trước đó của dự án).
- Thư viện: three.js (MIT), @pixiv/three-vrm (MIT), Playwright (Apache-2.0).
- Tiếng động + nhạc: tự tạo bằng numpy (`am_3d.py`, dùng lại `dung/tap01/am_thanh.py`).
- Giọng: edge-tts `vi-VN-NamMinhNeural` (+6% tốc độ, +14Hz) — dịch vụ đọc của Edge, không phải API thương mại chính thức; xem lại điều khoản Microsoft trước khi đăng kiếm tiền.

## Bản thử đánh nhau (thu-danh-nhau-10s.mp4)
- Hai nhân vật đều là Seed-san (VirtualCast, VRM Public License 1.0 — bắt buộc ghi công), đổi màu áo/tóc trong lúc chạy.
- Bối cảnh, phi kiếm, pháp trận (chữ Hán vẽ bằng phông Microsoft YaHei có sẵn của Windows), hạt, khiên, kiếm khí: tự dựng bằng code (`danh.html`).
- Âm thanh tự tạo bằng numpy (`am_danh.py`); tiếng hét "Phá!" bằng edge-tts.

## Nhân vật: Vương Lâm 15 tuổi
- Tệp: `nhan-vat/vuong-lam-15t.vrm` (VRM 1.0), tệp nguồn để sửa tiếp: `nhan-vat/vuong-lam-15t.vroid`.
- Tự tạo bằng VRoid Studio 2.18.1 theo tờ mẫu `../nhan-vat/vuong-lam-15t-goc.jpg`, dùng mẫu tóc/áo/giày có sẵn của VRoid; hoạ tiết áo, đai, quần, giày đã sửa lại.
- Dùng trong `scene.html` (`vl-doi-thuong-10s.mp4`) và vai Vương Lâm trong `danh.html` (`vl-danh-nhau-10s.mp4`).
- Vai Vương Trác trong `danh.html` vẫn là Seed-san: video đánh nhau **vẫn phải ghi công** "Seed-san model by VirtualCast, Inc.".

## Nhân vật Vương Lâm 15 tuổi — bản Blender (nhan-vat/vuong-lam-15t-blender.vrm)
- **Tác phẩm phái sinh từ Seed-san** (VirtualCast, Inc., VRM Public License 1.0; meta gốc cho `modification: allowModificationRedistribution`, `commercialUsage: corporation`, `creditNotation: required`). Giữ nguyên điều khoản đó; **bắt buộc ghi công**: `Seed-san model by VirtualCast, Inc. (VRM Public License 1.0), modified`. Dòng ghi công cũng đã ghi vào meta của tệp .vrm.
- Sửa bằng script `blender/tao_vuong_lam.py`: bỏ tay máy, ba lô, kính, logo; nhuộm áo/quần/tóc/mắt; nới tay áo rộng; thêm cổ chéo, thắt lưng vải, dải lưng, giày vải, dây buộc tóc; đuôi tóc dài, dày hơn, rủ xuống lưng.
- Công cụ: Blender 4.5.18 LTS (GPL, tải từ download.blender.org, để ngoài repo tại `..\cong-cu\blender\`); VRM Add-on for Blender v4.10.8 (saturday06, tải từ GitHub releases) — giấy phép: "MIT License / Copyright (c) 2018 iCyP / Copyright (c) 2022 saturday06" (tệp `LICENSE_(OPTION1)_MIT.txt`). Công cụ chỉ dùng để dựng, không kèm theo sản phẩm.

## Phim Tập 1–… (engine `engine/`, `shot.html`)
- Nhân vật tạm khi chưa có .vrm của Mac: **Seed-san** (VirtualCast, VRM Public License 1.0, cho thương mại, **bắt buộc ghi công**) và **VRM1_Constraint_Twist_Sample** (`tai-ve/`, tải 01/01/2027 từ https://github.com/vrm-c/vrm-specification/tree/master/samples/VRM1_Constraint_Twist_Sample — README gốc: "[VRM Public License 1.0](https://vrm.dev/licenses/1.0/) (c) 2022 pixiv Inc."; meta: `commercialUsage: corporation`, `modification: allowModificationRedistribution`, `creditNotation: unnecessary`, `allowAntisocialOrHateUsage: false`). Dùng cho vai Mẹ và dân làng nữ (đổi màu áo/tóc).
- Vương Lâm: `nhan-vat/vuong-lam-15t.vrm` của Mac (VRoid). **Lưu ý: meta hiện để `commercialUsage: personalNonProfit`** → trước khi đăng kiếm tiền phải xuất lại cho phép thương mại (đã ghi vào `VIEC-MAC.md`).
- Bối cảnh, nhà, mái ngói, xe ngựa, ngựa, đạo cụ, hiệu ứng: tự dựng bằng code (không tải tư liệu ngoài). Chữ Hán pháp trận/phông tiêu đề dùng phông có sẵn của Windows (Microsoft YaHei, Arial).
- Âm thanh: tự tạo bằng numpy (`am_thanh.py`); giọng: edge-tts (xem lưu ý ở trên).
- Video có dùng nhân vật tạm thì thẻ cuối tự ghi công Seed-san + pixiv (`dung_tap.mjs`).

## Thú có xương + animation (tải 01/01/2027 từ Poly Pizza, không cần đăng nhập) — `tai-ve/thu/`
Đã tối ưu: bỏ clip không dùng (đổi tên clip gọn), prune/dedup/resize ≤1024 bằng gltf-transform (MIT). Chỉnh sửa khi dùng: tô toon + viền, đổi màu/ sọc, đổi tỉ lệ xương.

| Tệp | Gốc | Tác giả | Trang | Giấy phép (ghi trên trang, nguyên văn) |
|---|---|---|---|---|
| `ho.glb` (bạch hổ) | "Wolf" (Ultimate Animated Animals) — đổi lông trắng sọc đen, tỉ lệ mèo lớn | Quaternius | https://poly.pizza/m/P1gU3Qkr9r | `CC0 1.0` |
| `ngua.glb` | "Horse" | Quaternius | https://poly.pizza/m/qvTrSG9pZF | `CC0 1.0` |
| `ga.glb` | "Chicken" | Quaternius | https://poly.pizza/m/Z3RCoCYss4 | `CC0 1.0` |
| `chim.glb` | "Hawk Lp Rigged" — thu nhỏ làm chim núi | Sherkiz | https://poly.pizza/m/RkN6MEbP6g | `CC-BY 3.0` — **bắt buộc ghi công** (đã thêm vào thẻ ghi công cuối tập có chim) |

CC0 1.0 (trích nguyên văn trang https://creativecommons.org/publicdomain/zero/1.0/):
> No Copyright
> The person who associated a work with this deed has dedicated the work to the public domain by waiving all of his or her rights to the work worldwide under copyright law, including all related and neighboring rights, to the extent allowed by law.
> You can copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission.

CC BY 3.0 (trích nguyên văn trang https://creativecommons.org/licenses/by/3.0/):
> You are free to: Share — copy and redistribute the material in any medium or format for any purpose, even commercially. Adapt — remix, transform, and build upon the material for any purpose, even commercially. The licensor cannot revoke these freedoms as long as you follow the license terms.
> Under the following terms: Attribution — You must give appropriate credit, provide a link to the license, and indicate if changes were made. You may do so in any reasonable manner, but not in any way that suggests the licensor endorses you or your use.

Dòng ghi công dùng trong phim: `Hawk Lp Rigged by Sherkiz (CC BY 3.0, poly.pizza/m/RkN6MEbP6g) — đã chỉnh sửa` · `Thú: Quaternius (CC0)`.

## Thư viện thêm 02/01/2027 (phim-nghien-cuu) — npm, cài cục bộ trong thu-3d
- `n8ao` 2.1.2 — N8python, **CC0-1.0** (npm `license: CC0-1.0`, GitHub N8python/n8ao). Che khuất môi trường (AO) cho three.js.
- `postprocessing` 6.39.7 — pmndrs, **Zlib** (gói ngang hàng bắt buộc của n8ao). Zlib: dùng thương mại tự do, không được mạo nhận là tác giả.
- Đã có sẵn: `@pixiv/three-vrm-animation` (MIT) — nạp `.vrma`.
- Dự kiến (Mac, chưa cài): `vrm-c/bvh2vrma` (MIT, công cụ chuyển đổi, không kèm sản phẩm); dữ liệu CMU mocap (cho thương mại trong sản phẩm, cấm bán lại dữ liệu, ghi "motion data from mocap.cs.cmu.edu"); `@mediapipe/tasks-vision` (Apache-2.0); `kalidokit` (MIT).
- Nhép miệng `de-xuat/viseme_vi.py`: tự viết (ý tưởng từ met4citizen/TalkingHead, MIT — không chép mã).

## Âm thanh v2 (phim-am-thanh 02/01/2027)
- Tiếng động, nền môi trường, nhạc cổ phong (`thu-3d/am/tieng.py`, `nhac.py`): **tự tổng hợp bằng numpy**, không dùng mẫu ngoài. Tác phẩm của dự án, không phải ghi công, không vướng Content ID.
- Giọng: Microsoft Edge TTS (edge-tts, vi-VN-NamMinhNeural / HoaiMyNeural), hậu kỳ đổi âm sắc (formant LPC) do dự án viết.
- Thư viện tuỳ chọn `am/kho/` (không commit): VCSL, **CC0 1.0** (https://github.com/sgossner/VCSL). Không cần ghi công.
- Nguồn đã kiểm, chỉ được dùng theo điều kiện: OpenGameArt (chỉ lấy tệp CC0, kiểm từng trang); Kevin MacLeod incompetech (CC-BY 4.0: ghi `"<tên bài>" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0 License`; có thể bị Content ID claim → dispute); Wikimedia Commons (chỉ CC0/PD/CC-BY, tránh CC-BY-SA).
- ĐÃ LOẠI khỏi repo: BBC Sound Effects (RemArc, chỉ phi thương mại); Pixabay, Mixkit, Sonniss (cấm phân phối lại tệp gốc, Pixabay có bài dính Content ID); Freesound bản gốc (cần tài khoản).
- TTS dự kiến (Mac): VieNeu-TTS v3 Turbo (Apache-2.0 code + trọng số; thẻ HF cho phép dùng giọng có sẵn trong nội dung kiếm tiền), VoxCPM2 (Apache-2.0), OpenVoice V2 (MIT). ĐÃ LOẠI vì NC: F5-TTS (trọng số CC-BY-NC), các bản finetune F5 tiếng Việt, XTTS-v2/viXTTS (Coqui CPML), MMS-TTS (CC-BY-NC), Piper vivos (CC BY-NC-SA), VieNeu v1/v2 (dữ liệu CC-BY-NC), fish-speech, Spark-TTS.

## Texture bề mặt kiến trúc — ambientCG (CC0 1.0) · phim-kien-truc 02/01/2027
Tệp trong `thu-3d/tai-ve/tex/` (bản 1K-JPG, nén lại 1024 px; chỉ giữ ảnh Color + NormalGL). Nguồn: https://ambientcg.com (Lennart Demes), giấy phép **CC0 1.0 Universal** (trang https://docs.ambientcg.com/license/: không bắt buộc ghi công; câu ghi công tác giả gợi ý: "Created using <asset name> from ambientCG.com, licensed under the Creative Commons CC0 1.0 Universal License."). Mô tả video có thể thêm: `Texture: ambientCG.com (CC0)`.
| Tệp | Tài nguyên gốc | Dùng cho |
|---|---|---|
| `roofingtiles013a_*` | https://ambientcg.com/view?id=RoofingTiles013A | gờ ngói (normal) cho mọi mái `KT.maiCong`/ `maiChop` |
| `pavingstones128_*` | https://ambientcg.com/view?id=PavingStones128 | sân lát đá sáng ngoài trời (`KT.texLat`) |
| `plaster001_*` | https://ambientcg.com/view?id=Plaster001 | tường vôi, tường son, nền đài, bậc, lan can bạch ngọc |
| `bricks105_*` | https://ambientcg.com/view?id=Bricks105 | chân tường gạch, gạch phế tích |
| `wood098_*` | https://ambientcg.com/view?id=Wood098 | thớ gỗ (normal) cột son |
| `rock063_*` | https://ambientcg.com/view?id=Rock063 | vân đá (normal) `KT.nuiDa` |

## Giọng đọc mới (phim-am-thanh 02/01/2027; chủ dự án đồng ý dùng mọi bộ đọc miễn phí có giấy phép thương mại)
Chỉ dùng CHƯƠNG TRÌNH và MÔ HÌNH để tạo âm thanh. Mô hình không commit (để trong venv/ thư mục ngoài repo).

**VieNeu-TTS v3 Turbo** — https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo · https://github.com/pnnbao97/VieNeu-TTS · gói pip `vieneu`
- Giấy phép: `license: apache-2.0` (thẻ HF). NOTICE: "VieNeu-TTS Copyright 2025-2026 Pham Nguyen Ngoc Bao".
- Trích nguyên văn thẻ mô hình (mục Usage Rights & Licensing FAQ):
  > The license applies to **all** artifacts shipped here — `model.safetensors`, the ONNX exports, configs and tokenizers, and the bundled **preset-voice assets** (speaker embeddings + reference codes in `voices_v3_turbo.json`).
  > The bundled preset voices are distributed under the same Apache-2.0 license as the rest of the repository, and audio generated with them **may be used in commercial and monetized content** (voice-over, videos, products, services) — no additional license or fee.
  > The speakers (or rightsholders) behind the shipped preset-voice assets granted appropriate rights and consent for their voice data to be used in **AI training and synthetic speech generation**
- Thành phần kèm: MOSS-Audio-Tokenizer-Nano (OpenMOSS-Team, Apache-2.0); sea-g2p (cùng tác giả).
- Chỉ dùng **giọng có sẵn**. KHÔNG nhân bản giọng người thật (thẻ mô hình: "Do not clone real people without their permission").
- Ghi công cuối tập: `Giọng: VieNeu-TTS (Pham Nguyen Ngoc Bao, Apache-2.0)`.

**Piper** — chương trình `piper-tts` 1.9.3 (OHF-Voice/piper1-gpl, **GPL-3.0-or-later**: chỉ chạy công cụ, không phân phối/ sửa mã, âm thanh tạo ra không thuộc phạm vi GPL) · kho giọng https://huggingface.co/rhasspy/piper-voices (`license: mit`).
Kiểm TỪNG giọng tiếng Việt (MODEL_CARD, trích nguyên văn):
| Giọng | Dữ liệu (nguyên văn) | Kết luận |
|---|---|---|
| `vi_VN-vais1000-medium` | "Dataset · URL: https://ieee-dataport.org/documents/vais-1000-vietnamese-speech-synthesis-corpus · License: https://creativecommons.org/licenses/by/4.0/" · "Finetuned from the U.S. English hifi_tts_92 base model (medium quality; the voice of Cori Samuel, Hi-Fi TTS reader 92)" (Hi-Fi TTS: CC BY 4.0) | **DÙNG** (CC BY 4.0 → ghi công) — giọng nữ |
| `vi_VN-25hours_single-low` | "Name: InfoRe Technology 1 … License: Unknown" | LOẠI (không rõ giấy phép) |
| `vi_VN-vivos-x_low` | "URL: https://ailab.hcmus.edu.vn/vivos/ · License: CC BY-NC-SA 4.0" | LOẠI (NC) |
- Ghi công cuối tập khi có vai dùng Piper: `Giọng nữ: Piper vi_VN-vais1000 (dữ liệu VAIS-1000, CC BY 4.0; nền Hi-Fi TTS, CC BY 4.0)`.

## Nhạc tự sáng tác (phim-am-thanh 02/01/2027)
- Giai điệu, hoà âm, tiết tấu: **do dự án tự soạn bằng code** (`thu-3d/am/soan.py`), bản quyền của dự án.
- SoundFont phối âm: **GeneralUser GS v2.0.3** (S. Christian Collins) — https://github.com/mrbumpy409/GeneralUser-GS — không commit (Mac/ máy chủ giữ ở `~/tts-giong/sf2/`). Trích nguyên văn `documentation/LICENSE.txt` (License v2.0):
  > You may use GeneralUser GS without restriction for your own music creation, private or commercial. This SoundFont bank is provided to the community free of charge.
  > GeneralUser GS inherits the usage rights of the samples contained within, all of which allow full use in music production, including the ability to make profit from musical recordings created with GeneralUser GS.
- Chương trình phối: **FluidSynth 2.6.4** (LGPL-2.1). Chỉ chạy công cụ, không phân phối lại; âm thanh tạo ra không bị ràng buộc.
- Ghi công (không bắt buộc, nên có): `Nhạc: tự sáng tác · phối bằng GeneralUser GS (S. Christian Collins) + FluidSynth`.

## Tiếng thu thật CC0/ phạm vi công cộng (phim-am-thanh 03/01/2027) — `thu-3d/am/kho_nguon.json`, tải bằng `am/tai_am.py`, KHÔNG commit tệp
Đã đọc từng trang nguồn (OpenGameArt ghi "License(s): CC0"; Wikimedia Commons ghi "Public domain" — PD-author, từ pdsounds.org). CC0/ PD: không bắt buộc ghi công; vẫn ghi để minh bạch. Loại: mọi tệp CC-BY/ OGA-BY (chỉ lấy giấy phép CC0 khi trang cho chọn nhiều giấy phép), Pixabay/ Mixkit/ Sonniss/ BBC, bản âm tổng hợp (sfxr).

| Gói | Tác giả | Giấy phép | Trang |
|---|---|---|---|
| Different steps on wood, stone, leaves, gravel and mud | TinyWorlds | CC0 | https://opengameart.org/content/different-steps-on-wood-stone-leaves-gravel-and-mud |
| 100 CC0 SFX #2 | rubberduck | CC0 | https://opengameart.org/content/100-cc0-sfx-2 |
| 50 RPG sound effects (Kenney) | Kenney | CC0 | https://opengameart.org/content/50-rpg-sound-effects |
| Walking on snow sound | IgnasD | CC0 | https://opengameart.org/content/walking-on-snow-sound |
| Footsteps Leather, Cloth, Armor (chọn giấy phép CC0) | HaelDB | CC0 | https://opengameart.org/content/footsteps-leather-cloth-armor |
| 202 More Sound Effects | OwlishMedia | CC0 | https://opengameart.org/content/202-more-sound-effects |
| RPG Sound Pack | artisticdude | CC0 | https://opengameart.org/content/rpg-sound-pack |
| Fantasy Sound Effects (Tinysized SFX) | Vehicle (Jan Schupke) | CC0 | https://opengameart.org/content/fantasy-sound-effects-tinysized-sfx |
| Fantasy Weapons and Apparel SFX Library | Vehicle (Jan Schupke) | CC0 | https://opengameart.org/content/fantasy-weapons-and-apparel-sfx-library |
| 20 Sword Sound Effects — Clashes | StarNinjas | CC0 | https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes |
| 20 Sword Sound Effects — Attacks | StarNinjas | CC0 | https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes |
| Swishes Sound Pack | artisticdude | CC0 | https://opengameart.org/content/swishes-sound-pack |
| 75 CC0 breaking / falling / hit sfx | rubberduck | CC0 | https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx |
| 25 CC0 bang / firework SFX | rubberduck | CC0 | https://opengameart.org/content/25-cc0-bang-firework-sfx |
| 100 CC0 SFX | rubberduck | CC0 | https://opengameart.org/content/100-cc0-sfx |
| Book Flip Sounds | Voltiment555 | CC0 | https://opengameart.org/content/book-flip-sounds |
| CC0 Nature, Rain & Water Ambiences (AustralWaves) | yorgen (AustralWaves) | CC0 | https://opengameart.org/content/cc0-nature-rain-water-ambiences-11-long-field-recordings-%C2%B7-52-min |
| Rain (loopable) | Ylmir | CC0 | https://opengameart.org/content/rain-loopable |
| Fire Crackling | AntumDeluge | CC0 | https://opengameart.org/content/fire-crackling |
| Ambient Bird Sounds | isaiah658 | CC0 | https://opengameart.org/content/ambient-bird-sounds |
| AMB Morning Sounds (Perfect Loop) | Kresiek The Furry | CC0 | https://opengameart.org/content/amb-morning-sounds-perfect-loop |
| Crickets Ambient Noise — loopable | Wolfgang_ | CC0 | https://opengameart.org/content/crickets-ambient-noise-loopable |
| Shallow small river with stony riverbed | stephan (pdsounds.org) | PD | https://commons.wikimedia.org/wiki/File:Shallow_small_river_with_stony_riverbed.ogg |
| Birdsong mild sunny day | stephan (pdsounds.org) | PD | https://commons.wikimedia.org/wiki/File:Birdsong_mild_sunny_day.ogg |
| Pouring water in mug in sink | earthcalling (pdsounds.org) | PD | https://commons.wikimedia.org/wiki/File:Pouring_water_in_mug_in_sink.ogg |
| Squeaky door | leonmire (pdsounds.org) | PD | https://commons.wikimedia.org/wiki/File:Squeaky_door.ogg |
| Park ambiences — wind | Thimras | CC0 | https://opengameart.org/content/park-ambiences |
| Crowd Shouting/Speaking Ambience | StarNinjas | CC0 | https://opengameart.org/content/crowd-shoutingspeaking-ambience |
