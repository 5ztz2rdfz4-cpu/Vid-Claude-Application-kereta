#!/bin/bash
# render.sh : projek/ -> work/out/penuh.mp4 (1080x1920, 30 fps)
cd "$(dirname "$0")/../projek"; mkdir -p ../work/out; ${HF:+$HF/}hyperframes render -q high --fps 30 --workers ${1:-3} -o ../work/out/penuh.mp4 > ../work/render.log 2>&1; echo "keluar $?" >> ../work/render.log
