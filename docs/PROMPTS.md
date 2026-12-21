# Kickoff prompts (copy/paste into a new chat)

## A) Agent with repo access (Claude Code / Cursor / any agent)
```
Read AGENTS.md (or CLAUDE.md), STATE.md, brand/BRAND.md and docs/FEEDBACK_LOG.md. Run `python tools/cli.py doctor` and `check ep02_phishing`.
Task: <what you want, e.g. "make scene s3 rows 10% faster and show a frame at t=70 for me to review">.
Do not re-render the whole video; use frame/sheet/preview. Reply in Persian. Update STATE.md and CHANGELOG.md when done.
```

## B) Chat-only AI (no files)
```
You are helping with a reel-making repo. I will paste STATE.md, the brand rules and the function I want changed.
Return ONLY a unified diff for that function, plus a 3-line explanation in Persian. Do not rewrite the file.
[paste STATE.md] [paste brand/BRAND.md] [paste the function or file]
Task: ...
```

## C) New episode (script first)
```
Using brand/BRAND.md and the structure of episodes/ep02_phishing, propose the script for a new episode about <TOPIC>:
hook (first page), one real-world story, the technical terms (English), protection/takeaway, end page. Persian, scientific + friendly.
List on-screen text per scene (≤ 4 words for big text) and the narration text separately. Do not write code yet.
```

## D) Port an old episode
```
Port episodes/ep01_api/legacy into episodes/ep01_api/episode.py using the same API as ep02_phishing (SCENES, SEG, WARP, frame, cover, manual_sounds).
Keep its own teal/black theme. Verify with `check` and `sheet`.
```
