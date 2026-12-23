#!/usr/bin/env bash
# render.sh <projek>... : render penuh + versi kecil ke video/
cd "$(dirname "$0")"
for d in "$@"; do
  (cd "$d" && npx --yes hyperframes@0.9.103 render --quality looks -o "renders/$d.mp4" > renders/render.log 2>&1) && bash ../_kit/tools/shrink.sh "$PWD/$d/renders/$d.mp4" "$PWD/video/$d.mp4" > "$d/renders/shrink.log" 2>&1
  echo "$d exit=$?"; ls -la "$d/renders/$d.mp4" "video/$d.mp4"
done
