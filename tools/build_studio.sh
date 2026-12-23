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

# ---- other AIs, from the same files
# Codex + Antigravity: both read <project>/.agents/skills/<skill>/SKILL.md
A="$T/agents/.agents/skills"; mkdir -p "$A"; cp -r "$S" "$A/"; cat account-skills/jr-video-studio/other-ai/agents_note.md >> "$A/jr-video-studio/SKILL.md"
OUT2="$PWD/account-skills/jr-video-studio-codex-antigravity.zip"; rm -f "$OUT2"; (cd "$T/agents" && zip -qrD "$OUT2" .agents)
echo "$(basename "$OUT2") $(du -h "$OUT2" | cut -f1)"
# ChatGPT Project: one rules file (knowledge) + instructions (other-ai/chatgpt_project_instructions.txt)
RULES="$PWD/account-skills/jr-video-studio/other-ai/JR_Video_Studio_Rules.md"
{ echo "# JR Video Studio: all rules in one file"; echo; echo "Built by tools/build_studio.sh; do not edit by hand. Paths in the text point to files of the GitHub repo or the installed skill."
  for g in SKILL.md jr-motion/GUIDE.md categories/2d-animation/README.md account-skills/2d-animation/GUIDE.md account-skills/2d-animation/references/story-format.md \
      categories/3d-animation/README.md account-skills/3d-animation/GUIDE.md categories/stickman-motivation/README.md categories/documentary/README.md ideas/PERFORMANCE.md; do
    printf '\n\n==================== PART: %s ====================\n\n' "$g"; awk 'NR==1&&/^---$/{f=1;next} f&&/^---$/{f=0;next} !f' "$S/$g"
  done; } > "$RULES"
echo "$(basename "$RULES") $(du -h "$RULES" | cut -f1)"
