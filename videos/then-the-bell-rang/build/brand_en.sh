#!/bin/bash
# English follow card + follow pill for this all-English video (the shared tools write Bangla). BRAND=<dir> bash brand_en.sh
set -e; export JR_YT="${JR_YT:-@AR_RAMIREZ7}"; cd "$(dirname "$0")/../../.."; T=tools/jr_brand/_en_tmp.py; P=videos/baba-261/build/_en_pill.py; trap 'rm -f $T $P' EXIT; mkdir -p $BRAND/wmanim/wm_intro $BRAND/wmanim/wm_ident
sed 's/✓ ফলো করা হলো/Following/; s/+ ফলো করো/+ Follow/g' tools/jr_brand/make_overlays_short.py > $T; python3 -B $T $BRAND "${Q:-Who laughed|at you?}"
sed 's/+ ফলো/+ Follow/; s/114, 60, 40/114, 59, 38/' videos/baba-261/build/pill.py > $P; python3 -B $P
[ -f $BRAND/wmanim/wm_intro/001.png ] || { JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 python3 -B tools/jr_brand/anim_cards.py $BRAND/wmanim; for n in wm_intro wm_ident; do ffmpeg -v error -i $BRAND/wmanim/$n.mov $BRAND/wmanim/$n/%03d.png; done; }
