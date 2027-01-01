#!/bin/bash
# sdrc.sh name crop(w:h:x:y in upright 2160x3840) : HLG -> SDR 30fps, cropped from the 4K source, full length + audio
cd "$(dirname "$0")"; W=1440
ffmpeg -v error -y -i $1.MOV -vf "fps=30,crop=$2,scale=$W:-2:flags=lanczos,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:param=0.5:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 14 -g 30 -c:a aac -b:a 192k sdr/$1.mp4 && echo ok $1
