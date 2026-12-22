#!/bin/bash
# tonemap HLG 4K60 -> SDR 1080x1920 60fps (sikit lebih besar utk ruang gerak kamera)
f=$1; S=/tmp/claude-0/s/008106940502/scratchpad
ffmpeg -v error -y -threads 2 -i $S/raw/$f.MOV -an -vf "scale=1296:2304:flags=area,zscale=t=linear:npl=270:p=bt2020:m=gbr:r=full,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.5:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 12 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $S/sdr/$f.mp4 && echo done $f
