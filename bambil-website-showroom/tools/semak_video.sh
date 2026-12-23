#!/bin/bash
# semak_video.sh <video.mp4> : spesifikasi, bunyi, bingkai hitam/beku, helaian bingkai (serentak)
cd "$(dirname "$0")/.."; v="$1"; T=$(mktemp -d)
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt:format=duration,size -of compact "$v"
( ffmpeg -nostdin -hide_banner -i "$v" -vn -af ebur128=peak=true -f null - 2>&1 | awk '/I:/{i=$2} /Peak:/{p=$2} END{print "LUFS",i,"puncak",p}' ) &
( ffmpeg -nostdin -hide_banner -i "$v" -an -vf "scale=360:-2,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=-60dB:d=0.8" -f null - 2>&1 | grep -E "black_start|freeze_(start|duration)" || echo "tiada bingkai hitam/beku" ) &
( ffmpeg -nostdin -v error -y -i "$v" -vf "fps=1,scale=270:-2,tile=10x4" -frames:v 1 work/akhir.jpg ) &
wait
