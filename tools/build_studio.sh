#!/usr/bin/env bash
# Build account-skills/jr-video-studio.zip: one skill with every rule and tool of this repo, in the same folder layout.
# Nothing is copied by hand: edit the normal repo files, then run this again.
# Upload limits: keep it under 200 files and 30 MB. The explainer example is shite-thot-fata (current rules), not cricket-ball-swing (old rules).
# Guides inside the skill are named GUIDE.md so that the zip has exactly one SKILL.md.
set -euo pipefail; cd "$(dirname "$0")/.."
T=$(mktemp -d); S="$T/jr-video-studio"; mkdir -p "$S"
git ls-files -co --exclude-standard -- AGENTS.md assets categories docs ideas references tools \
    account-skills/2d-animation account-skills/3d-animation videos/shite-thot-fata videos/baba-261 videos/internet-7-din/REPORT.md \
  | grep -vE '\.pyc$|/original-aivxer/|^tools/(zip_skills|build_studio)\.sh$' \
  | while IFS= read -r f; do [ -f "$f" ] || continue; mkdir -p "$S/$(dirname "$f")"; cp -p "$f" "$S/$f"; done
mkdir -p "$S/jr-motion"; cp .claude/skills/jr-motion/SKILL.md "$S/jr-motion/GUIDE.md"
find "$S" -name SKILL.md | while IFS= read -r f; do mv "$f" "$(dirname "$f")/GUIDE.md"; done
grep -rlIE 'SKILL\.md|\.claude/skills/' "$S" | while IFS= read -r f; do sed -i.bak -e 's#\.claude/skills/##g' -e 's#SKILL\.md#GUIDE.md#g' -e 's#videos/cricket-ball-swing#videos/shite-thot-fata#g' "$f"; rm -f "$f.bak"; done
cp account-skills/jr-video-studio/SKILL.md "$S/SKILL.md"
[ "$(find "$S" -name SKILL.md | wc -l)" -eq 1 ]
[ "$(find "$S" -type f | wc -l)" -lt 200 ]
OUT="$PWD/account-skills/jr-video-studio.zip"; rm -f "$OUT"; (cd "$T" && zip -qrD "$OUT" jr-video-studio)
echo "jr-video-studio.zip $(du -h "$OUT" | cut -f1), $(find "$S" -type f | wc -l) files"
