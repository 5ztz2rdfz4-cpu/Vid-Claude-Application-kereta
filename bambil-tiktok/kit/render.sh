#!/bin/bash
# render.sh <slug>... : build, render 1080x1920 30fps, then shrink to ~6.3 MB as bambil/videos/<slug>/<slug>.mp4
R=$(cd "$(dirname "$0")/.." && pwd)
for s in "$@"; do
  P=$R/videos/$s; python3 "$R/kit/bb.py" "$P" || exit 1
  (cd "$P" && npx --yes hyperframes@0.9.103 render -q delivery -w 4 -o "$P/renders/$s.mp4" --quiet >"$P/renders/log.txt" 2>&1) || { echo "RENDER FAILED $s"; tail -5 "$P/renders/log.txt"; exit 1; }
  "$R/kit/finish.sh" "$P/renders/$s.mp4" "$P/$s.mp4"
done
