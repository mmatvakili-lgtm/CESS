# AGENTS.md — instructions for any AI agent (same content as CLAUDE.md)

You are helping the computer-engineering association of the University of Kashan (Instagram: cess_uk) produce vertical educational
reels (series "به زبون آدمیزاد", Persian). **Always answer the user in Persian.** Code, commit messages and this file are English.

## First 3 things to do in every new session
1. Read `STATE.md` (what is done / what is next), then `brand/BRAND.md` and `docs/FEEDBACK_LOG.md` (rules learned from the team's feedback).
2. Run `python tools/cli.py doctor` (environment) and `python tools/cli.py check <episode>` (layout safety).
3. Never restart or redesign something that already exists. Edit the current episode code in `episodes/<ep>/episode.py`.

## Rules
- **STYLE vs THEME.** Style (sizes/order/placement of first page, cover, header/footer, end page; fonts; tone; pacing; sound) is shared and lives in `engine/layout.py`. Theme (colors, background, characters, icons, visual metaphor) is chosen fresh for every episode and must clearly differ from the last two (see `docs/THEMES.md`). Start new episodes with `python tools/cli.py new epNN_topic`; never copy an old episode's palette.
- Brand = typography, sizes, layout, tone, pacing, sound (see `brand/`). **Colors/backgrounds/elements differ per episode** — do not copy the previous episode's theme.
- Keep English technical terms in English. Tone: scientific but friendly.
- Persian text goes through Pillow+Raqm (`engine/core.py: T()`); Latin words inside Persian text need no special handling, Latin-only strings use `d='ltr'`.
- Layout: content between y=300 and y=1700; header pill y=215; footer pill y=1810. Use `TF()` for long strings.
- Timing: internal timeline in `SEG`; real time = internal × `WARP`. Do not change one scene's timing without checking its neighbours.
- Every visible element must be drawn with `el(im, group, sprite, cx, cy, t, t0, t1, ...)` so the layout check and per-element sound see it.
- No robot mascot, no SG Kara font, no real bank names/logos, no operational detail for attacks (awareness level only).

## Narration
Voice-over is done by humans. Never record or fake voice. `episodes/<ep>/script.md` holds a CONDENSED narration (not the screen text) per time window; keep it under ~2 words/s and run `python tools/cli.py timing <ep>`. The code only makes sound effects for elements/animations.

## Quality bar (applies to reels, covers and slide posts)
See `brand/BRAND.md` §8. In short: supersampled shapes only (`sprite()`), one focal point per screen, high contrast, eased motion, detailed characters, zoomed 100% review of faces/text before delivery, peak audio ≤ −3 dB. If code cannot reach the needed quality, say so and propose vector assets or a pro editing tool instead of shipping something weaker.

## Cheap workflow (do NOT render the full video for every change)
1. Edit code. 2. `python tools/cli.py frame <ep> --t <seconds>` or `sheet <ep> --times a,b,c` to look at the changed moment only.
3. `python tools/cli.py check <ep>`. 4. `python tools/cli.py render <ep> --preview` (only changed scenes re-render, cached).
5. Final `render <ep>` only when the user approves. 6. Update `STATE.md`, `CHANGELOG.md`, and add new user feedback to `docs/FEEDBACK_LOG.md`.
7. Commit with a message that says what changed and why. Never commit `outputs/` or `.cache/`.

## When something is ambiguous
Ask ONE short question, or choose the option that matches `brand/BRAND.md` and say what you chose.

## Honesty
You cannot hear audio. Say so, and ask the user to listen. Do not claim a check you did not run.
