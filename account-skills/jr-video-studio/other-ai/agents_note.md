
## 7. Notes for Codex, Antigravity and other agents

- Where a guide says "Claude", it means you. The skill was written in Claude Code, so some named tools may be missing. Use what you have:
  - `SendUserFile`: save the file in the project folder and tell the user its full path.
  - `AskUserQuestion`: ask in chat.
  - vidIQ sound search or ideas: use the vidIQ connector if it is set up. Otherwise list the sounds needed so the user can supply them, or leave the moment silent.
  - HyperFrames skill: `npx skills add heygen-com/hyperframes`.
- Set up the machine once with `docs/QUICKSTART.md` section 0. The commands are for Linux or macOS. On Windows, run them inside WSL.
- `GEMINI_API_KEY` must be an environment variable on that machine. Never write it in a file of this skill or print it.
