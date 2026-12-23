#!/usr/bin/env bash
# Rebuild the uploadable skill zips (claude.ai → Settings → Capabilities → Skills → Upload).
# Each zip holds one top-level folder named like the skill.
set -e; cd "$(dirname "$0")/../account-skills"
for s in 2d-animation 3d-animation; do
  [ -d "$s" ] || continue
  rm -f "$s.zip"; zip -qr "$s.zip" "$s" -x "*/__pycache__/*" "*.pyc" "*/.DS_Store"
  echo "$s.zip $(du -h "$s.zip" | cut -f1)"
done
bash ../tools/build_studio.sh
