#!/bin/bash
# shrink.sh in.mp4 out.mp4 — two-pass H.264 to ~6.3 MB (Drive connector limit ~7 MB)
in="$1"; out="$2"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
vb=$(python3 -c "print(int((6.3*8*1024*1024/$d - 128000)/1000))")
cd "$(mktemp -d)"
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -an -f mp4 /dev/null
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$out"
ls -la "$out"
