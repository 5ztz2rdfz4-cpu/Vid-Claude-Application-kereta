#!/bin/bash
# queue.sh <project_dir>... : render built projects one at a time, then make the posting copy <project>/<slug>.mp4 (log: <project>/renders/log.txt)
R=$(cd "$(dirname "$0")/../.." && pwd)
for p in "$@"; do P=$(realpath "$p"); s=$(basename "$P"); mkdir -p "$P/renders"
  (cd "$P" && npx --yes hyperframes@0.9.103 render -q delivery -w 4 -o "$P/renders/$s.mp4" --quiet >"$P/renders/log.txt" 2>&1) || { echo "RENDER FAILED $s"; tail -5 "$P/renders/log.txt"; continue; }
  bash "$R/ama02/final.sh" "$P/renders/$s.mp4" "$P/$s.mp4"; done
