# Adopted techniques — skill hunt 2026-11-30 (approved install round)

Ideas re-implemented in our own words from repos reviewed in the
2026-11-30 skill hunt. No code or text copied.

## 1. Deterministic canvas render(t) → MP4 (Felipeex/motion-skill)

Repo has NO license — ideas only, nothing copied.

- One HTML file holds the whole film: a `render(t)` function draws
  the frame for time t on a canvas; the same t always yields the same
  frame. Randomness only from a seeded generator; no Math.random()
  or Date inside the drawing.
- Sound is built from the same timing constants the picture reads
  (Web Audio events list), so picture and sound cannot drift apart.
- Export: headless Chrome renders each frame, ffmpeg encodes the MP4.
  A stills mode (render only chosen timestamps) gives cheap review
  frames before a full render.
- Frame 0 is already the cover: something visible at t=0 (entrances
  may start at negative times), never a blank opening frame.
- No scene sits still longer than ~0.5 s: background light, slow
  camera push, or grain keeps it alive.
- Word timings come from local whisper (whisper.cpp there;
  faster-whisper here) run on the already-trimmed voice file.

Why it helps us: a zero-dependency alternative to Remotion for
kinetic-text promos and intros when a full Remotion project is
overkill; the seeded-determinism rule also fits our QC gates.

## 2. Single-take carry (feitangyuan/onetake) — IDEA ONLY, LICENSE FLAG

onetake is PolyForm Noncommercial — we monetize (YPP + affiliate),
so its code/text must never be used. One idea is noted here in our
own words only:

- Beats should grow out of each other instead of replacing each
  other: an element from beat N becomes the stage or subject of
  beat N+1 (a card grows into the page, a character lands on the
  headline). A sequence where every beat swaps in fresh elements
  reads as a slideshow even when the rhythm is right.
- Hard cuts only where they mean something; elsewhere, carry.

Why it helps us: applies directly to your mascot Shorts and UGC beats —
carry one prop/character across scene changes instead of resetting
the stage every 3 seconds.

## 3. Format ideas from the iart-ai motion-skills index (MIT)

Their paid MCP route is ignored; these are format/technique notes
only, against what our muse-motion-* skills already cover:

- Kinetic typography as its own discipline: words enter on the
  stressed syllable, one easing curve per film (we partially have
  this via karaoke captions; the gap is type-only promos with no
  character on screen).
- Data animation grammar: bars grow, lines draw, numbers count up
  in reading order — useful for trivia stat reveals ("17,000
  islands") instead of static text cards.
- Transparent lower thirds rendered as alpha video for reuse across
  editors — a reusable "your mascot" name-label / CTA strip asset idea.
- Zero-asset canvas films with code-made music: everything drawn
  and scored in code, no stock assets — matches our license-clean
  SFX library approach.
- Text-message story format: a whole short told as a chat thread
  appearing message by message — a cheap format candidate for
  an affiliate channel entertainment slots (needs user sample approval
  before any schedule use, per standing rule).
