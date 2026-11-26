#!/bin/bash
# cutsdr NAME SRC START END SPEED AUDIO OUTDIR
n=$1; s=$2; a=$3; b=$4; sp=$5; au=$6; out=$7
TM="zscale=w=1080:h=1920:filter=lanczos:tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=reinhard:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.05:saturation=1.1"
COL="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
if [ "$au" = 1 ]; then
  ffmpeg -v error -y -ss $a -to $b -i $s -vf "$TM,fps=30,setpts=PTS/$sp" -af "atempo=$sp" -c:v libx264 -preset medium -crf 16 -g 30 -pix_fmt yuv420p $COL -c:a aac -b:a 192k $out/$n.mp4
else
  ffmpeg -v error -y -ss $a -to $b -i $s -vf "$TM,fps=30,setpts=PTS/$sp" -an -c:v libx264 -preset medium -crf 16 -g 30 -pix_fmt yuv420p $COL $out/$n.mp4
fi
echo "$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $out/$n.mp4)"
