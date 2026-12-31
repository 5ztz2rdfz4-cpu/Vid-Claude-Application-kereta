#!/bin/bash
# finish.sh in.mp4 out.mp4 — two-pass H.264 to ~6.3 MB (Drive connector limit ~7 MB), voice level set to -13.5 LUFS with a peak limiter
in="$1"; out="$2"; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
vb=$(python3 -c "print(int((6.3*8*1024*1024/$d - 128000)/1000))")
L=$(ffmpeg -nostdin -hide_banner -i "$in" -vn -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}')
G=$(python3 -c "print(round(-13.5-($L),2))")
cd "$(mktemp -d)" || exit 1
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -an -f mp4 /dev/null
ffmpeg -nostdin -v error -y -i "$in" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -pix_fmt yuv420p -af "volume=${G}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 128k -ar 48000 -movflags +faststart "$out" || exit 1
ls -la "$out"
