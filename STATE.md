# STATE (update this after every working session)

## Project
Series «به زبون آدمیزاد» for Instagram page `cess_uk` (computer-engineering association, University of Kashan).
The page's media manager approves topics/formats; the person who works with you produces content. Posts: 2 per week, reels + slide posts.

## Episodes
| # | Topic | Status | Where |
|---|-------|--------|-------|
| 1 | API (restaurant analogy) | Finished and posted-ready (teal/black theme, ~58 s) | `episodes/ep01_api/legacy/` (old code, not yet ported to engine) |
| 2 | Phishing (bank employee, fake SMS, 5 steps, 5 types, protection, Social Engineering) | Finished v2 (navy/purple, ~129 s at WARP 0.9) | `episodes/ep02_phishing/` |

## Open items
- [ ] Port episode 1 to the new engine (copy the ep02 structure; keep its own teal theme).
- [ ] Team records the voice-over from the CONDENSED narration in `episodes/ep02_phishing/script.md` (narrator does not read screen text). Check pace with `cli timing`.
- [ ] Ep 2 length is long for a reel: option to split in two parts at the end of scene s3 ("how phishing works").
- [ ] Add instagram icons to `brand/assets/` locally (see its README) before the final render.
- [ ] Next episode topics: DNS, Cache, TCP/UDP, Hallucination in AI, Git. Needs approval from the media manager.

- [ ] **Slide posts (1080×1350)**: add `engine/post.py` using the same style/theme system; confirm size and slide count with the media manager.
- [ ] **Quality backlog** (do in this order): contrast checker in `cli check`; soft shadows/depth on cards; motion blur by sub-frame averaging on fast moves; SVG asset pipeline (designer or AI-made vector characters rasterized at 3×); voice-over mixing (record → ducking → loudness −16 LUFS); optional 60 fps for hero scenes.
- [ ] Known weak spots today: code-drawn characters are flat; sound is synthesized (simple); no motion blur; no automatic text-contrast check.

## Recent decisions
- STYLE (layout/typography/tone/pacing/sound) is shared; THEME (colors/background/elements) is per episode. See brand/BRAND.md §0 and docs/THEMES.md.
- Rendering happens on the user's own machine; AI chats only edit code/docs. (see docs/WORKFLOW.md)
- Theme per episode is free; typography/layout/tone/pacing/sound are fixed by `brand/`.
- Robot mascot removed from everything. SG Kara font not used.
