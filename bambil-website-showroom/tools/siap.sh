#!/bin/bash
# siap.sh : work/out/penuh.mp4 -> video.mp4 (~6.3 MB, 2 laluan, -13.5 LUFS, had puncak)
cd "$(dirname "$0")/.."; in="$PWD/work/out/penuh.mp4"; out="$PWD/video.mp4"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in"); vb=$(python3 -c "print(int((6.3*8*1024*1024/$d - 128000)/1000))")
L=$(ffmpeg -nostdin -hide_banner -i "$in" -vn -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}'); G=$(python3 -c "print(round(-13.5-($L),2))")
T=$(mktemp -d); cd "$T" || exit 1
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -an -f mp4 /dev/null &&
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -pix_fmt yuv420p -af "volume=${G}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 128k -ar 48000 -movflags +faststart "$out" && ls -la "$out"
