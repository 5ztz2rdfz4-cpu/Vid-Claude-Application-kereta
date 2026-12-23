#!/bin/bash
# lihat.sh <masa,masa,...> <nama> : bingkai komposisi -> satu helaian work/<nama>.jpg (HF = folder node_modules/.bin yang ada hyperframes)
cd "$(dirname "$0")/.."; O=$PWD/work/s_$2; rm -rf "$O"; mkdir -p work; (cd projek; ${HF:-npx --yes}${HF:+/}hyperframes${HF:+} snapshot --at "$1" --no-end --keep -o "$O" >"$O.log" 2>&1 || tail -5 "$O.log")
F=""; for t in ${1//,/ }; do F="$F $O/at-${t}s.png"; done; python3 tools/helai.py work/$2.jpg ${3:-6} ${4:-330} $F
