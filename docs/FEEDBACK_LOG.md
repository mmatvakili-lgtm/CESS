# Feedback log (what the team asked for, newest rules at the bottom of each theme)
Use it as rules, not as history. Add new items when the user or manager gives feedback.

## Content
- Needs: explain common-but-misunderstood terms from zero; first page must have a hook that stops viewers from skipping.
- Audience is both non-CS people and CS students: use a simple story first, then the technical term with a real example; keep terms in English.
- Tone: scientific + friendly, not too casual. Do not translate terms (Trojan, OTP...).
- Every part of the script must connect to the rest: one world/metaphor per story; no jumping between examples.
- Narration will be read from on-screen text, so on-screen text must be self-explanatory.
- No closing "terms chart" slide (removed on request).
- End with a sharing line: «اگه خوشت اومد، با دوستات به اشتراک بذار» (not "family").

## Visual
- First ideas looked childish/generic → need rich visuals, many elements, strong contrast, little text.
- Characters need high detail; a bank employee must look like one (suit, tie, badge, clipboard).
- Colors/themes differ per episode; fonts, text sizes, cover style and the end logo page stay the same.
- Robot mascot: remove. Logo page: white background, original-color logo, IG icon + handle, silent.
- Series name must be clearly visible (header pill) and IG handle at the bottom.

## Pacing (most repeated complaint — read carefully)
- Too fast = viewers (and a voice-over reader) cannot follow. Too slow = viewers leave.
- The element's own animation should be quick; the *gap before the next element/box* must stay short (≈1–1.8 s).
- Lists/rows: 3.4–3.8 s per row. Carousels (types): ≈6 s each. Reading text: ≈2.2 words/second.
- Current global pace knob: WARP = 0.9 (slightly faster than the 0.92 version that felt a little slow).

## Sound
- Remove any constant background tick/beat.
- Each element gets its own soft sound; different elements → different pitch/timbre; lists climb in pitch.
- Logo page silent. Peak ≤ −3 dB (a delivered version peaked at 0 dB — avoid).

## Process
- Every full render costs time/tokens. Use frame/sheet/check before rendering; render the whole video only after approval.
- Do not rebuild from scratch in a new chat; continue from the repo.

## Narration (important)
- Voice-over is recorded by the team, not generated. The narrator gives a condensed explanation; viewers read the screen text themselves. Do not write narration that repeats the screen word for word.
- Layout must leave room: not long dead gaps (narrator has too much silence) and not tiny gaps (narrator must rush). Use `cli timing`.
- Only sound effects (elements, boxes, text entrances, animations) come from the code.
