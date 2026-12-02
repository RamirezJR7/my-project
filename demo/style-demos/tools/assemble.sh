#!/usr/bin/env bash
# Per-style silent MP4s (out/NN_key.mp4) + one comparison reel (out/style_compare_v1.mp4, 1920x1080).
set -e; mkdir -p out work
enc="-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -an"
i=0
for k in kagoj chalk rong khata stickman documentary animated-story reachmora cartoon-short; do
  i=$((i+1)); n=$(printf %02d $i); o=out/${n}_${k}.mp4
  case $k in
    reachmora) ffmpeg -v error -y -i reachmora/work/video.mp4 -i panels/badge_reachmora.png -filter_complex "[0:v][1:v]overlay=14:14" $enc $o ;;
    cartoon-short) ffmpeg -v error -y -framerate 30 -i frames/$k/f%04d.jpg -i panels/badge_cartoon-short.png -filter_complex "[0:v][1:v]overlay=30:30" $enc $o ;;
    *) ffmpeg -v error -y -framerate 30 -i frames/$k/f%04d.jpg $enc $o ;;
  esac
  # reel segment: clip inside the panel hole
  if [ $k = animated-story ] || [ $k = reachmora ]; then sc="scale=1280:720"; xy="60:60"; else sc="scale=540:960"; xy="90:60"; fi
  ffmpeg -v error -y -loop 1 -framerate 30 -i panels/$k.png -i $o -filter_complex "[1:v]$sc,setsar=1[c];[0:v][c]overlay=$xy:shortest=1,fade=t=in:st=0:d=0.25,format=yuv420p" $enc work/seg_$n.mp4
  echo "file '../work/seg_$n.mp4'" >> work/list.tmp
  printf '%s %s\n' "$o" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 $o)"
done
mv work/list.tmp work/list.txt
ffmpeg -v error -y -f concat -safe 0 -i work/list.txt -c copy out/style_compare_v1.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out/style_compare_v1.mp4
ffmpeg -v error -y -i out/style_compare_v1.mp4 -vf "fps=1/2,scale=384:-1,tile=6x6" -frames:v 1 out/compare_sheet.jpg
