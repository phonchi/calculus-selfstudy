#!/usr/bin/env bash
# 循序下載（不並行，避免 YouTube 依 IP 封鎖）；已存在就略過。fetch_video.sh <id>...
cd "$(dirname "$0")/../sources/video"; Y=../../.venv/bin/yt-dlp
for v in "$@"; do
  ls "$v".v.* "$v".a.* >/dev/null 2>&1 && { echo "$v cached"; continue; }
  $Y -q --no-warnings --js-runtimes node -f 'bv*[height<=720][ext=mp4]' -o '%(id)s.v.%(ext)s' "https://www.youtube.com/watch?v=$v" && \
  $Y -q --no-warnings --js-runtimes node -f 'ba[ext=m4a]/ba' -o '%(id)s.a.%(ext)s' "https://www.youtube.com/watch?v=$v" && echo "$v ok" || { echo "$v FAIL"; }
  sleep 2
done
