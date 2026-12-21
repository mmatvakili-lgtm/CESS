# Workflow for several AI chats / accounts

**Single source of truth = this Git repository.** Chats are disposable; the repo is not.

## Roles
- *Ideation chat* (any AI): topics, scripts, analogies. Output goes into `episodes/<ep>/script.md` and `STATE.md`.
- *Coding agent* (Claude Code in the Claude desktop app or terminal, or any agent that reads AGENTS.md): edits `episodes/<ep>/episode.py`, runs the CLI, commits.
- *Chat-only AI* (no file access): works with a pasted `STATE.md` + the relevant file; returns a **patch** (unified diff) or the whole changed function; you apply and commit it.
- *You*: run renders locally, listen to audio, decide.

## Daily loop
1. `git pull`  2. Start the agent with the kickoff prompt from `docs/PROMPTS.md`.
3. Agent edits → you check with `frame`/`sheet`/`check` → `render --preview`.  4. Approve → `render` (final).
5. `git add -A && git commit -m "ep02: slower s3 rows"`  `git push`.

## Branches / history
- `main` = approved state. One branch per episode (`ep03-dns`) or per big change. Merge when the manager approves.
- Tag released versions: `git tag ep02-v2 && git push --tags`. Upload the mp4 to GitHub *Releases*, not into the repo.
- `CHANGELOG.md` = one line per change; `docs/FEEDBACK_LOG.md` = rules extracted from feedback.

## Several accounts / limits
- Any account can continue: clone the repo, read `CLAUDE.md`. No chat history is needed.
- Rendering is local and free; AI limits are spent only on small code edits and review of single frames.
- Pace/time knobs live in the episode file (SEG, WARP), so re-timing is a 1-line change, not a rebuild.

## Optional later
- GitHub Actions to run `check` on every push.
- Move to a data-driven script (YAML) or Remotion if live preview becomes important.
