# AUTONOMOUS.md: schedule mode (the AI works on a schedule while the user is busy)

For any agent that runs this repo on a schedule or unattended: ChatGPT dot + Codex, Claude scheduled task, Claude Duet, others.
The user sets a start time; the AI starts then and works on its own while the user is at work, at college or asleep, and reports back.
**Use this file only when you were started by a schedule or the user said "schedule mode" / "night mode".** In a normal chat, `AGENTS.md` / `CLAUDE.md` apply unchanged.

All normal rules still apply (`AGENTS.md`, `.claude/skills/jr-motion/SKILL.md`, the category skill). This file lists only what is different when nobody is watching. Talk to the user in Bangla script.

## 1. The three decisions the user keeps (user's rules, 2026-12-03)
1. **Topic: you propose, the user decides.** Never build a topic the user has not approved.
   - If the schedule prompt already names a topic, that is the approval: build it.
   - Otherwise research first (vidIQ outliers/trends/search, web; `ideas/IDEAS.md`, `ideas/ANIMATED_STORY_IDEAS.md`, `ideas/PERFORMANCE.md`), then notify the user (section 2) with **2-3 topics**. For each: one line why it can work, the evidence, true/disputed/legend, and the format you suggest (category + long 16:9 / short 9:16 + rough length).
   - The user approves one or names their own topic. **No answer → do not build.** End with a short note and stop.
   - **Update (user, 2026-12-11, scheduled runs):** the user said "pick a good topic yourself (your own top pick is fine)… use the same topic choice for future runs too". So in a scheduled run: research, send the proposal list (push + message) with your top pick marked, then **build your top pick without waiting** for an answer. If the user replies with another topic before the render, switch to it. Facts still checked, nothing invented.
2. **Voice (update, user 2026-12-11): Gemini TTS, voice "Bodi".** `python3 tools/gemini_tts.py --file script.txt -o voice.wav --voice <name> --model gemini-2.5-flash-preview-tts --style "warm, clear, steady Bangla documentary narrator, natural pace, short pauses between sentences"` (key `GEMINI_API_KEY`). Gemini has no voice named "Bodi" (the API lists achernar … zubenelgenubi); the closest used is **Charon** (male, informative; first used on mosha-na-thakle, again on khejur-rosh-nipah). Say in the report which voice was used. ElevenLabs only if the user asks again; the old ElevenLabs steps below stay for that case.
   *Old rule (ElevenLabs, and if there are no credits, ask):*
   - Before writing the voice, check the remaining ElevenLabs credits (Claude: ElevenLabs connector `account_get_usage`; others: the API with `ELEVENLABS_API_KEY`) against the script's character count.
   - Enough → make it with a voice from the voice table in jr-motion Step 3 (the one the user used last; command: `docs/QUICKSTART.md`, `tools/tts_elevenlabs.py ... --timestamps`). Never write the key into the repo.
   - Not enough → notify the user at once: "ElevenLabs-এ credit নেই, voice দিন (অন্য AI দিয়ে বানিয়ে upload করুন)।" Wait. No voice → stop and report.
3. **Delivery: the MP4 goes to the user as a file in the app/chat** (`<topic-slug>_v1.mp4`). Never upload to Drive. Remind the user to download it the same day, because cloud sessions are cleared later.

## 2. Notify the user (user's rules, 2026-12-03)
- **How:** push notification only (Claude: `PushNotification` or the scheduled task's push; dot: its own notification). No phone calls.
- **Quiet hours: 23:00-07:00 Bangladesh time (Asia/Dhaka).**
  - **Results** (video ready, topic proposals) that come up in quiet hours wait until **07:00**. Keep the file and the report ready (Claude: `send_later` at 07:00 Asia/Dhaka, then notify).
  - **Problems or a decision you need: notify at once, any time**, quiet hours too. Examples: no voice or no credits, a fact that cannot be verified, the same step failed twice, something on screen you cannot judge.
- Keep a notification short (under 200 characters, Bangla), leading with what the user has to do: "ভিডিও তৈরি: ilish-padma_v1.mp4, ২টা জায়গা দেখে নিন" / "voice লাগবে: ElevenLabs credit শেষ".
- **Only the final video gets a notification (user, 2026-12-11, every video):** never send a video or a result push while anything is still wrong. Before delivering, check the whole finished video yourself (one frame per second, plus start/middle/end of every shot) and fix everything you find: glitches, labels cut off or on faces/captions/signs, props not in hands, things hidden or out of frame. Re-check after each fix and keep going until nothing is left; then send the final MP4 and **one** push. (khejur-rosh-nipah: v1 was sent with 3 open doubts; the user asked for a fully fixed v2.)

## 3. Approvals you check yourself
In a normal chat the user OKs the script, the scene plan and the character sheet. In schedule mode, check them yourself and put them in the result report instead of waiting:
- Script: every fact checked (web), nothing invented, length fits the topic (3D skill: length follows the topic), Bangla reads naturally.
- Scene plan and character sheet: against the category skill and `categories/<folder>/README.md`.

## 4. Steps
`AGENTS.md` → category skill → script → voice (section 1.2) → timing → build → **stills / contact sheet check** → full render → finish QA → deliver → report → notify (section 2).
- Contact sheet: start/middle/end frame of every shot. 3D: the glitch check in `account-skills/3d-animation/SKILL.md` 4.6.
- Finish QA: no freeze ≥ 0.4 s, no unplanned black frames, loudness as the skill says, length matches the voice.
- Fixes after a render: re-render only the changed shots (3D skill 4.8). Interrupted render → resume, don't start over (3D: `RESUME=1`). Never delete an older version.

## 5. Stop and report (do not guess)
- No approved topic, or no voice.
- A fact the video depends on cannot be verified.
- The same render or build step failed twice.
- You cannot tell whether something on screen is right (for example, it may look like a real brand or person).
Stop safely, keep all files, say exactly what is missing, and notify at once (section 2).

## 6. Result report (Bangla script, short)
- File name, length, format (16:9 / 9:16).
- What you checked and the results (facts, glitch check, finish QA).
- **Doubts:** only things you truly could not fix or judge (time code + what to look at). Anything you can fix, fix before sending (see section 2).
- Time taken, ElevenLabs credits used.
- Reminder: "ফাইলটা আজই নামিয়ে নিন।"

## 7. How the agent "learns"
An AI does not learn by itself between sessions; only what is written in this repo carries over. Every time the user points out a mistake, write it as a rule in the right file: the category skill for that category, jr-motion for every video. Ask the user where if unclear. Add a `CHANGELOG.md` line, bump the skill `version:`, and run `bash tools/zip_skills.sh` if `account-skills/` changed.

## 8. Ready prompts (copy and paste; put your own time in `<time>`)
**ChatGPT dot (Codex Cloud, this repo):**
> At `<time>` Bangladesh time: open the repo RamirezJR7/my-project and follow `docs/AUTONOMOUS.md` (schedule mode). Topic: `<topic, or leave empty>`. If there is no topic, send me 2-3 topic proposals in Bangla and wait for my answer. Have Codex build the approved video following the repo files, then send me the MP4 and the result report. Notify me when it is ready (if it is between 11 pm and 7 am, at 7 am); if there is a problem, notify me at once.

**Claude (scheduled task in the `my-project-video` environment; later Claude Duet):**
> Schedule mode: read `docs/AUTONOMOUS.md` and follow it. Topic: `<topic, or leave empty>`. If there is no topic, send me 2-3 topic proposals in Bangla and wait for my answer. After I approve, build the video, check it, and send me the MP4 file and the result report. Push-notify me when it is ready (between 11 pm and 7 am: at 7 am); if there is a problem, notify me at once.

Codex Cloud needs the render tools (Node, Chromium/Playwright, ffmpeg, Python, the Bangla fonts) in its environment. Test one full video while the user is free before the first real scheduled run.
