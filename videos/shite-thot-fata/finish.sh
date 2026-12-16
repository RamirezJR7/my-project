#!/bin/bash
# 4K render -> 1440x2560 + corner-logo intro/idents (TV-style) + mix.wav -> out MP4
set -e
IN=${1:-work/render_4k.mp4}; OUT=${2:-shite-thot-fata_v1.mp4}
read -r W0 W1 W2 W3 <<< "$(python3 -c "import json;print(*[w[0] for w in json.load(open('brand_windows.json'))['wm']])")"
S=1.3333333
ffmpeg -hide_banner -loglevel error -y -i "$IN" -i brand/wm_intro.mov -i brand/wm_ident.mov -i brand/wm_ident.mov -i brand/wm_ident.mov -i mix.wav \
 -filter_complex "[0:v]scale=1440:2560:flags=lanczos,format=yuv420p[b];
 [1:v]scale=960:320,setpts=PTS-STARTPTS+$W0/TB[i0];[2:v]scale=960:320,setpts=PTS-STARTPTS+$W1/TB[i1];
 [3:v]scale=960:320,setpts=PTS-STARTPTS+$W2/TB[i2];[4:v]scale=960:320,setpts=PTS-STARTPTS+$W3/TB[i3];
 [b][i0]overlay=0:261:eof_action=pass[v0];[v0][i1]overlay=0:261:eof_action=pass[v1];[v1][i2]overlay=0:261:eof_action=pass[v2];[v2][i3]overlay=0:261:eof_action=pass,format=yuv420p[v]" \
 -map "[v]" -map 5:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
echo "ok $OUT"
