#!/bin/bash
# final.sh in.mp4 out.mp4 : posting copy, CRF 18, voice level -13.5 LUFS with a peak limiter
L=$(ffmpeg -nostdin -hide_banner -i "$1" -vn -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}'); G=$(python3 -c "print(round(-13.5-($L),2))")
ffmpeg -nostdin -v error -y -i "$1" -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af "volume=${G}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$2"
echo "$2 in=$L gain=$G"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of csv=p=0 "$2"; ffmpeg -nostdin -hide_banner -i "$2" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E " I:| Peak:" | tail -2
