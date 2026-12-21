# Changelog
## 0.1.0 — initial repo
- engine (core drawing/animation, icons, per-element sound), CLI (doctor, check, frame, sheet, cover, audio, render with scene cache).
- Episode 2 (phishing) ported from the chat prototype; Episode 1 old code kept in legacy/.
- Brand guide, tokens, workflow docs, prompts, feedback log.

## 0.2.0 — style vs theme
- `engine/layout.py`: shared style (first page, cover, header/footer, end page, cut flash) driven by a `Theme`; episode 2 refactored to use it (frames verified pixel-identical).
- `episodes/_template` + `cli new`: start a new episode with its own colors; `docs/THEMES.md` tracks themes.
- Fix: ep02 cover phone no longer overlaps the footer. Long titles auto-shrink inside the safe width.

## 0.3.0 — narration-aware timing
- `cli timing`: per-scene duration, on-screen words, gaps between content beats, narration pace from script.md.
- script.md rewritten as condensed narration (narrator does not read screen text; humans record voice).
- docs/GITHUB_SETUP.md: how to put the project on GitHub.
