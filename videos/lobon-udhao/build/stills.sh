#!/bin/bash
# stills.sh <name> <cols> <f1,f2,...> : split over 3 processes, then a contact sheet
bash mk.sh; rm -rf stills/$1; IFS=, read -ra F <<< "$3"; for k in 0 1 2; do L=""; for ((i=k;i<${#F[@]};i+=3)); do L="$L,${F[i]}"; done; [ -n "$L" ] && (LANG_VIDEO=bn node render.mjs stills/$1 "${L:1}" 2>&1 | grep -v Driver) & done; wait; python3 sheet.py stills/$1 stills/$1.jpg $2
