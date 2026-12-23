#!/bin/bash
cd "$(dirname "$0")/../$1" && npx --yes hyperframes@0.9.103 render -q high --fps 30 --workers 2 -o ../renders/2026-12-23_showroom-digital-${1/pc-/16x9-}.mp4 > ../work/render-$1.log 2>&1; echo "$1 keluar $?"; tail -3 ../work/render-$1.log
