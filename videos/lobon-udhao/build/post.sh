#!/bin/bash
# after render: redo blink frames, overlays (4 parts), brand, encode
set -e; R=/home/user/my-project; cd "$(dirname "$0")"
[ -n "$1" ] && { IFS=, read -ra F <<< "$1"; for k in 0 1 2 3; do L=""; for ((i=k;i<${#F[@]};i+=4)); do L="$L,${F[i]}"; done; [ -n "$L" ] && (LANG_VIDEO=bn node render.mjs frames "${L:1}" 1 0.95) & done; wait; }
[ "$(ls frames | wc -l)" = 2296 ]
rm -rf frames_ov frames_final; for r in 0-573 574-1147 1148-1721 1722-2295; do python3 overlays.py frames frames_ov $r & done; wait
python3 $R/tools/jr_brand/brand_short.py frames_ov frames_final 2296 73.0
sed 's#frames/f%04d#frames_final/f%04d#' finish.sh > finish_final.sh; bash finish_final.sh "lobon-udhao_v1"
