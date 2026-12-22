#!/bin/bash
S=/tmp/claude-0/s/563555409349/scratchpad/w; IFS=, read f a d <<< "$1"; [ -f $S/sdr/$f.mp4 ] && exit
ffmpeg -v error -y -threads 2 -ss $a -t $d -i $S/raw/$f.MOV -an -vf "scale=1296:2304:flags=area:in_color_matrix=bt2020:in_range=tv,format=gbrp10le,lut3d=$S/hlg.cube,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -r 60 -c:v libx264 -preset veryfast -crf 12 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $S/sdr/.$f.mp4 && mv $S/sdr/.$f.mp4 $S/sdr/$f.mp4 && echo "$1" >> $S/sdr/offs.txt
