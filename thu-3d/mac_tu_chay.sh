#!/bin/bash
# Mac tự render KHÔNG CẦN CLAUDE (tiết kiệm token). Chạy 1 lần trong Terminal:
#   cd <repo> && nohup bash thu-3d/mac_tu_chay.sh > /tmp/mac_tu_chay.log 2>&1 &
# Hàng đợi do máy chủ ghi: xuat/HANG-RENDER.txt — mỗi dòng: "tap-NN nhap" hoặc "tap-NN net".
# Render xong: upload Releases + ghi xuat/DA-RENDER.txt (tập, kiểu, mã engine, giờ).
set -u
cd "$(dirname "$0")/.."
export FFMPEG="${FFMPEG:-$HOME/bin/ffmpeg}"
REPO=alext868-ep/phim-3d
while true; do
  if ! git pull --rebase -q; then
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
  if [ "$KIEU" = "net" ]; then KT="--w 1920 --h 1080"; RA="xuat/$TAP.mp4"; else KT="--w 854 --h 480"; RA="xuat/$TAP-nhap.mp4"; fi
  if ( cd thu-3d && node dung_tap.mjs "$TAP" $KT --song 3 ); then
    gh release upload phim-moi-nhat "$RA" --clobber -R "$REPO" && \
      echo "$TAP $KIEU $MA_ENGINE $(date '+%d/%m %H:%M')" >> xuat/DA-RENDER.txt
  else
    echo "$TAP $KIEU LOI $(date '+%d/%m %H:%M')" >> xuat/DA-RENDER.txt
  fi
  git add xuat/DA-RENDER.txt && git commit -qm "Mac tu chay: $TAP $KIEU" && { git push -q || { git pull --rebase -q && git push -q; }; }
done
