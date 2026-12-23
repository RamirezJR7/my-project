#!/bin/bash
# usage: bash finish.sh <render4k.mp4> <wmanim_dir> <out.mp4>
# 4K render -> 1440x2560, corner-logo intro + 3 idents overlaid at wm_windows.json, mix.wav (-16 LUFS) muxed.
set -e
R="$1"; WA="$2"; OUT="$3"; cd "$(dirname "$0")"
read -r T1 T2 T3 <<< "$(python3 -c "import json;w=json.load(open('wm_windows.json'));print(*[a for a,_ in w[1:]])")"
S=1.3333333
ffmpeg -hide_banner -loglevel error -y -i "$R" \
  -i "$WA/wm_intro.mov" -itsoffset $T1 -i "$WA/wm_ident.mov" -itsoffset $T2 -i "$WA/wm_ident.mov" -itsoffset $T3 -i "$WA/wm_ident.mov" -i mix.wav \
  -filter_complex "[0:v]scale=1440:2560:flags=lanczos,format=yuv420p[b];\
[1:v]scale=960:320[w0];[2:v]scale=960:320[w1];[3:v]scale=960:320[w2];[4:v]scale=960:320[w3];\
[b][w0]overlay=0:261:eof_action=pass[v0];[v0][w1]overlay=0:261:eof_action=pass[v1];[v1][w2]overlay=0:261:eof_action=pass[v2];[v2][w3]overlay=0:261:eof_action=pass,format=yuv420p[v];\
[5:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 17 -r 30 -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
echo "done $OUT"
