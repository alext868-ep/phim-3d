#!/bin/bash
# Mac tự render KHÔNG CẦN CLAUDE (tiết kiệm token). Chạy 1 lần trong Terminal:
#   cd <repo> && nohup bash thu-3d/mac_tu_chay.sh > /tmp/mac_tu_chay.log 2>&1 &
# Hàng đợi do máy chủ ghi: xuat/HANG-RENDER.txt — mỗi dòng: "tap-NN nhap" hoặc "tap-NN net".
# Render xong: upload Releases + ghi xuat/DA-RENDER.txt (tập, kiểu, mã engine, giờ).
set -u
cd "$(dirname "$0")/.."
export FFMPEG="${FFMPEG:-$HOME/bin/ffmpeg}"
REPO=alext868-ep/phim-3d
# Máy Mac của chủ dự án KHÔNG cài node/ gh/ ffmpeg trực tiếp: hình dựng bằng bộ node tạm (GPU), ghép + trộn âm + upload bằng Docker (OrbStack)
GOC="$(pwd)"; TAM="$GOC/../cong-cu-tam/env.sh"; DK=0; if ! command -v gh >/dev/null && [ -f "$TAM" ]; then . "$TAM"; DK=1; fi
# Âm thanh (phim-am-thanh 03/01/2027): image phim-render:am = phim-render:1 + FluidSynth + VieNeu + Piper (thu-3d/docker/Dockerfile.am).
IMG=phim-render:1; AMV=""
if [ $DK = 1 ] && docker image inspect phim-render:am >/dev/null 2>&1; then IMG=phim-render:am
  AMV="-v $HOME/tts-giong:/tts:ro -v phim-hf:/root/.cache/huggingface -e SOUNDFONT=/tts/sf2/GeneralUser-GS.sf2 -e FLUIDSYNTH=fluidsynth -e VIENEU_PY=python3 -e PIPER_PY=python3 -e PIPER_DIR=/tts/piper"; fi
giong_moi() { # tập có "giong_moi": true mà giọng còn edge cũ → tạo giọng VieNeu/ Piper trong Docker, commit rồi mới render
  grep -q '"giong_moi": true' "thu-3d/shot/$1/tap.json" 2>/dev/null || return 0
  grep -q '"may": "vieneu"' "thu-3d/shot/$1/giong.json" 2>/dev/null && return 0
  if [ "$IMG" != phim-render:am ]; then echo "giong_moi $1: chưa có image phim-render:am (VIEC-MAC mục Âm thanh Docker) — dùng giọng cũ"; return 0; fi
  docker run --rm $AMV -e GIONG_V2=1 -v "$GOC":/p -w /p/thu-3d $IMG python3 giong.py "$1" || return 1
  python3 - "$1" <<'PY'
import json, os, sys
t = sys.argv[1]; G = json.load(open(f"thu-3d/shot/{t}/giong.json", encoding="utf8")); dung = {os.path.basename(l["file"]) for v in G.values() for l in v["thoai"]}
d = f"thu-3d/giong/{t}"
for f in os.listdir(d):
    if f.endswith(".mp3") and f not in dung: os.remove(os.path.join(d, f))
PY
  git add -A "thu-3d/giong/$1" "thu-3d/shot/$1/giong.json" && git commit -qm "Mac: giọng mới (VieNeu/ Piper) $1" && { git push -q || { git pull --rebase -q && git push -q; }; }
}
kiem_am() { if [ $DK = 0 ]; then python3 thu-3d/am/kiem_am.py "$1"; else docker run --rm -v "$GOC":/p -w /p $IMG python3 thu-3d/am/kiem_am.py "$1"; fi; }
dung() { # dung <tap> <w> <h>
  if [ $DK = 0 ]; then ( cd thu-3d && node dung_tap.mjs "$1" --w $2 --h $3 --song 3 ); return; fi
  local DS; DS=$(python3 -c "import json;print(','.join(json.load(open('thu-3d/shot/$1/tap.json'))['shots']))") || return 1
  ( cd thu-3d && node dung_tap.mjs "$1" --w $2 --h $3 --chi "$DS" --song 3 ) || return 1
  docker run --rm --init --ipc=host -e CPU=1 -v "$GOC":/p -v /p/thu-3d/node_modules -v /System/Library/Fonts/Supplemental/Arial.ttf:/System/Library/Fonts/Supplemental/Arial.ttf:ro -v "/System/Library/Fonts/Supplemental/Arial Bold.ttf:/System/Library/Fonts/Supplemental/Arial Bold.ttf:ro" -w /p/thu-3d $AMV $IMG node dung_tap.mjs "$1" --w $2 --h $3 --chi-ghep
}
tai_len() { if [ "${1%.mp4}" != "$1" ] && [ -f thu-3d/am/kiem_am.py ] && ! kiem_am "$1"; then echo "KIỂM ÂM TRƯỢT — không upload $1 (xem am-thanh.md)"; return 1; fi; if [ $DK = 0 ]; then gh release upload phim-moi-nhat "$1" --clobber -R "$REPO"; else docker run --rm -v phim-gh:/root/.config/gh -v "$GOC/xuat":/u:ro phim-gh:1 gh release upload phim-moi-nhat "/u/$(basename "$1")" --clobber -R "$REPO"; fi; }
[ thu-3d/am/kho/NGUON.txt -nt thu-3d/am/kho_nguon.json ] || python3 thu-3d/am/tai_am.py || echo "tải thư viện tiếng thật lỗi — dùng tiếng tổng hợp"  # tiếng thu thật CC0 (am-thanh.md)
[ -f thu-3d/tai-ve/sinh-vat/dau-rong.glb ] || python3 thu-3d/tai_sinh_vat.py || { python3 -m pip install --user numpy -q && python3 thu-3d/tai_sinh_vat.py; } || echo "tải mô hình sinh vật lỗi — rồng dùng đầu khối tạm (KHÔNG quay cận đầu)"  # đầu rồng thật CC0 (sinh-vat.md)
while true; do
  if ! git pull --rebase --autostash -q; then
    git rebase --abort 2>/dev/null
    echo "$(date '+%d/%m %H:%M') git pull loi, thu lai sau"; sleep 300; continue
  fi
  touch xuat/DA-RENDER.txt
  MA_ENGINE=$(git log -1 --format=%h -- thu-3d/engine thu-3d/*.mjs thu-3d/*.html thu-3d/*.py 2>/dev/null)
  VIEC=""
  while read -r TAP KIEU; do
    [ -z "${TAP:-}" ] && continue
    case "$TAP" in \#*) continue;; esac
    grep -q "^$TAP $KIEU $MA_ENGINE " xuat/DA-RENDER.txt && continue
    VIEC="$TAP $KIEU"; break
  done < xuat/HANG-RENDER.txt
  if [ -z "$VIEC" ]; then sleep 600; continue; fi
  set -- $VIEC; TAP=$1; KIEU=$2
  echo "$(date '+%d/%m %H:%M') render $TAP $KIEU (engine $MA_ENGINE)"
  if [ "$KIEU" = "net" ]; then W=1920; H=1080; RA="xuat/$TAP.mp4"; else W=854; H=480; RA="xuat/$TAP-nhap.mp4"; fi
  giong_moi "$TAP" || echo "$(date '+%d/%m %H:%M') giong_moi $TAP lỗi — render bằng giọng cũ"
  MOC=$(mktemp); if dung "$TAP" $W $H && [ "$RA" -nt "$MOC" ]; then # tệp ra phải MỚI hơn lúc bắt đầu, tránh đưa lại bản cũ
    tai_len "$RA" && \
      echo "$TAP $KIEU $MA_ENGINE $(date '+%d/%m %H:%M')" >> xuat/DA-RENDER.txt
  else
    echo "$TAP $KIEU LOI $(date '+%d/%m %H:%M')" >> xuat/DA-RENDER.txt; sleep 900 # lỗi thì nghỉ, khỏi thử lại liên tục
  fi
  git add xuat/DA-RENDER.txt thu-3d/kiem && git commit -qm "Mac tu chay: $TAP $KIEU" && { git push -q || { git pull --rebase -q && git push -q; }; }
done
