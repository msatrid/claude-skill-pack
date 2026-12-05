---
name: hyperframes-motion
description: Hybrid video pipeline — HyperFrames (HTML→MP4, HeyGen open-source) for motion-graphic/data-card/promo/tutorial visuals, composited with our Kokoro VO, stable-phrase subtitles, music/SFX and the video judge. Use for data cards, diagrams, maps, ranking/countdown cards, promo cards, tutorial step cards and kinetic type. Remotion stays for stickman/presenter rigs; ffmpeg warps stay for drama stills.
---

# HyperFrames Motion — Hybrid Pipeline

Approved 2026-12-01 (test) / 2026-12-02 (hybrid upgrade). HyperFrames renders
plain HTML/CSS/GSAP to deterministic MP4 (seek a paused timeline frame by frame,
encode with FFmpeg). We use it for the **motion-graphic / explainer lane** and
composite its silent visual render with our own voice, subtitles, music and QC.
It does **not** replace Remotion (stickman/presenter) or ffmpeg warps (drama stills).

## Which stack for which video

| Video kind | Stack | Why |
|---|---|---|
| Data cards, charts, rankings, countdowns, size/depth/speed comparisons | **HyperFrames** | One HTML file, tabular counters, SVG silhouettes to scale; ~4 s render per 1 s video |
| Diagrams, maps, "how it works" explainers | **HyperFrames** | Progressive reveal (frame → reference → data → annotation) is native HTML/GSAP |
| Promo cards (price reveal, badge, CTA pill) | **HyperFrames** | Type + shapes animate cleanly; presenter photo composites in as `<img>` |
| Tutorial step cards (a tutorial series) | **HyperFrames** | Numbered cards + progress dots; steps land on VO anchor words |
| Kinetic typography, title cards, lower-thirds, intros | **HyperFrames** | Text is the medium; per-word reveals are one tween each |
| Stickman/your mascot quiz, presenter demos, character rigs | **Remotion** (existing) | Pose rigs + cutouts already built and proven |
| Drama stills (parallax, shake, rack focus, whip-pan) | **ffmpeg warps** (existing) | Depth-map parallax on generated frames; HyperFrames can't warp photos per-pixel |
| Photo slideshow + Ken Burns + captions | Either | HyperFrames slideshow sample scored tech 94; ffmpeg route also fine |

Rule of thumb: if the hero is **type, numbers, shapes or a diagram**, HyperFrames.
If the hero is a **character or a photograph**, Remotion/ffmpeg.

## The hybrid build pattern

```
1. SCRIPT first (hook-craft rules; first line ≤6 words or a bold claim)
2. VO:  python3 <tools>/your TTS script
        --lang en|id --text-file script.txt --out vo.wav
        (EN voice blend / ID voice blend blends; an affiliate channel = Gemini Kore, fallback hf_alpha)
3. WORD TIMINGS: faster-whisper (venv) on a 16 kHz mono copy; map SCRIPT words
   to whisper timings BY POSITION (never use whisper text for subtitles —
   standing rule 2026-12-01). Numbers spelled out in the script vs digits in
   whisper output will mismatch counts: fall back to proportional spread
   weighted by word length, and take anchor-word times from whisper directly.
4. COMPOSITION: one index.html, paused GSAP timeline on window.__timelines,
   data-* timing on every timed element. Time beats to VO ANCHOR WORDS
   (the voice is the clock): a label lands when the voice names it.
5. CHECK: npx hyperframes@0.9.70 check <proj> --json  → 0 errors before render.
   Snapshot key beats and LOOK at them (a passing check doesn't show how it looks).
6. RENDER: npx hyperframes@0.9.70 render <proj> -o visual.mp4 --quality delivery
7. SUBTITLES: <tools>/your subtitle builder words.json subs.ass
   (stable phrases, spoken word gold — never word-flash; text from the script)
8. COMPOSITE (ffmpeg): visual + VO + music bed (ducked, ~0.14 under voice)
   + sparse SFX on visible actions + burned ASS → loudnorm -14 LUFS, -1 dBTP.
9. JUDGE: python3 <tools>/your video judge <out.mp4> --ai --log
   Gates: tech ≥75, hook ≥8.5 (rework first line once if under, then report honestly).
```

## Environment recipe (proven on this VM — copy exactly)

```bash
cd <tools>/hyperframes
export HYPERFRAMES_CACHE_DIR=/opt/hf-test-cache
export PUPPETEER_CACHE_DIR=/opt/hf-test-cache
export TMPDIR="$HOME/tools/hyperframes/tmp"
export HYPERFRAMES_EXTRACT_CACHE_DIR="$HOME/tools/hyperframes/extract-cache"
npx --yes hyperframes@0.9.70 check  <proj> --json
npx --yes hyperframes@0.9.70 render <proj> -o <out.mp4> --quality delivery
```

- **ALWAYS `--skip-skills`** on any `init` — otherwise it installs agent skills
  globally without asking (caught and killed in the 2026-12-01 test). We hand-write
  `index.html` and never install third-party skills.
- Cache dirs must be private (not group-writable) or Chrome refuses to run;
  `/opt/hf-test-cache` works. `/tmp` is 512 MB — renders die there; keep TMPDIR
  on the workspace disk.
- This VM renders in **screenshot capture** mode (software GL); budget
  **~4 s render per 1 s of video** at 1080×1920/30 fps.
- `--quality delivery` (= high) for finals. Default `looks` is CRF 16, which
  fails the judge's bitrate floor on flat graphics. `draft` only for iteration.

## Composition contract (the parts that bite)

- Root: `data-composition-id`, `data-start="0"`, `data-duration`, `data-width/height/fps`.
  Video length = root `data-duration`; overrun is cut, early end holds last frame.
- Every timed element: `class="clip"` + `data-start` + `data-duration` (seconds).
  `data-track-index` is a Studio lane only; paint order is `z-index`.
- One paused timeline per composition, registered AFTER its tweens:
  `window.__timelines["<id>"] = tl`.
- Determinism: no `Date.now()`, unseeded `Math.random()`, network fetches or
  timers. `repeat: -1` only under a finite root `data-duration`.
- Never tween `display`/`visibility`/`autoAlpha` on a `.clip` — animate a child.
  Animate transforms, not `left`/`top`/`width`/`height` (except deliberate
  reveal-height tricks like the Mariana silhouettes).
- No CSS `transform` on an element GSAP transforms.
- Fonts: only bundled families resolve by name; anything else needs `@font-face`
  to a file in `assets/fonts/`. We use DejaVu Sans / Montserrat ExtraBold locally.
- `* { box-sizing: border-box; }` once in the root (Remotion's render-page rule).

## Motion craft (adopted — see credits)

- **Ease by role**: arrivals land on a long tail (`expo.out`, `power4.out`);
  camera moves and colour floods ease both ways (`power2.inOut`); exits
  accelerate (`power3.in`). The same `power2.out` at 0.5 s on everything is
  the flat "generated" default.
- **Exits 40–50% shorter than entrances.** Next element starts when the
  previous is 30–50% done (fully sequential = robotic, all-at-once = cheap).
- **Stagger**: words 60–120 ms apart, list items 40–80 ms, letters ~1 frame.
- **Holds**: a line the viewer must read holds ~0.5 s + 0.3 s per word; the
  film's last line ≥2 s. A landed title is dead still — motion moves on.
- **Springs**: `back.out(1.4)` ≈ Remotion `spring({damping:12, stiffness:100})`
  over ~0.7 s; damping ratio 0.7–0.85 reads premium, 0.4–0.6 playful.
  Position/size may bounce; opacity and colour never do.
- **One hero move per shot**; secondary moves travel 50–70% as far, start
  100–200 ms later. Something new every 2–4 s.
- **Transitions with a cause** (3–5 kinds per film): whip (0.13–0.3 s smear),
  morph (container widens into the next), zoom-through, dip cut (darken ~40%
  for 3 frames before a hard cut), blur swap. Hard cuts belong inside a scene
  (punch-ins); worlds never crossfade into each other.
- **Punch-in / Ken Burns**: tween `scale` + `x`/`y` on a wrapper inside the
  clip, never on the timed media element.
- **Beat grid** (music-led pieces): frames per beat = fps × 60 / BPM; compute
  each beat from its index and round — never accumulate a rounded beat.
  `npx hyperframes beats <file> --json` extracts BPM + beat times.

## Data-card rules

- **One number at a time**, biggest thing on screen, `font-variant-numeric:
  tabular-nums` so count-ups don't jitter. Count-up runs 1.2–1.6 s, then holds.
- Real data only, rounded the same way everywhere, small source line on screen.
  One data module drives every figure (numbers must agree with each other).
- Build charts in reading order: frame/axis → reference line → data draws in →
  one annotation on the point that matters. Highlight one series, grey the rest.
  No legends, no KPI grids, no pie charts.
- Silhouettes/shapes to true scale when comparing sizes (Mariana gauge:
  1000 px = 10,935 m; Eiffel 30 px, Burj 76 px, Everest 809 px).

## Vertical (9:16) rules

- **Frame 0 is the thumbnail and the hook**: a face, the result, or one bold
  line already on screen. Never black, never a logo.
- **Safe zone** (1080×1920, all three apps clear): x 120–888, y 288–1248;
  below y 840 the band narrows to x ≤780 (TikTok action rail). Key text and
  the product stay inside; outside is texture/decoration only. `check` warns
  `outside_safe_zone` — weigh every warning; a depth gauge descending into
  the caption zone is a known, accepted trade-off only when the label is
  decoration-adjacent (the Mariana bottom labels).
- One subject, centred, stacked vertically. Titles ~×1.35 landscape size;
  nothing meant to be read under 28 px; ~5 English words per claim line —
  cut words, never shrink type.
- Pacing: shots 1–2 s, a new beat every 2–4 s, payoff before the swipe.
- Burned-in captions: bottom edge ≥672 px from the bottom (y ≤1248), inside
  the 80% title-safe box, never over the speaker's face. Our ASS subtitles
  (your subtitle builder) already sit in this band.

## Sound (composite step)

- **Narrated: the voice is the clock.** Time each beat's start to its anchor
  word; text lands on the word that says it. Music-only: the music is the clock.
- Music under voice ≈ **0.14 volume**; end on a bar line with a short fade.
  A bed with most energy under 150 Hz plays as nothing on a phone speaker.
- SFX few and exact, each with a visible cause: whoosh on a cut or fast card,
  pop on a badge/number landing, riser→impact once at the payoff. Place the
  peak **one frame after** its picture. Hits sit 3–6 dB over the bed.
  Rotate 2–3 takes of a repeated sound. No synthesised chimes/dings.
- Levels: mix ≈ −14 LUFS (our standard), true peak ≤ −1 dBTP. Measure, don't
  guess — the judge reports loudness; say "measured, not heard" in notes.

## Per-lane recipes

### a trivia Shorts channel — data-card Shorts (English)
- Script: hook first line ≤6 words or a bold claim (hook-craft), facts in
  visual order, end "Did you get this one right?" — never engagement bait.
- VO: EN voice blend blend. Subtitles: stable phrases from script text.
- Visual: one number at a time; silhouettes to scale; payoff line on screen
  as it's spoken. Reference: `mariana-hybrid/` (this skill's proof build).

### a tutorial series — tutorial step cards (Bahasa Indonesia)
- VO: ID voice blend blend. Steps reveal one per VO sentence; progress dots;
  a subtle idle animation per card (static holds get flagged as frozen).
- Claims live-verified before script lock (lane rule); official links in
  caption + first comment at post time (not in the video).

### an affiliate channel — promo cards (Bahasa Indonesia)
- Verified prices ONLY; never invent a strikethrough original price, discount
  % or scarcity. CTA pill "Link di bio" (+ tracked link at post time).
- Presenter cutout may composite in as `<img>`; product visual on the card.
- Same anti-repetition rule as all affiliate video: vary hook wording,
  colours, layout order per post.

## Known gotchas (all hit on this VM)

1. **`init` auto-installs agent skills globally** — always `--skip-skills`.
2. **Whitespace between inline-block spans collapses** — use explicit margins
   for word spacing (bit us on "a long unspaced word" in the countdown sample).
3. **Cards positioned with `right:` inside 0-size containers don't paint** —
   use explicit point anchors + left offsets (timeline sample).
4. **CRF 16 flat-graphic bitrate FAIL** — render finals with `--quality delivery`.
5. **Static holds flagged as frozen** (`sweep_static` / judge freeze check) —
   spread reveals across the timeline or give holds a living element
   (drifting bubbles, slow push). Don't bolt on a loop just to appease it.
6. **Chrome cache permissions** — group-writable cache dirs are refused;
   use `/opt/hf-test-cache` via the env recipe above.
7. **`/tmp` is 512 MB** — TMPDIR and extract cache on the workspace disk.
8. **Title wraps taller when narrowed** — a 3-line title can collide with
   labels below it (`text_occluded`/`content_overlap` errors). Run `check`
   after every layout change; snapshot the beats you touched.
9. **Low-memory screenshot capture** on this VM (7.9 GB RAM) — BeginFrame
   path fails here; screenshot capture is the realistic mode. Heavy
   compositions can stall on software GL.
10. **Final-encode bitrate floor** (proven 2026-12-02, hybrid sample) —
    flat graphics at CRF 18 encode to ~0.6 Mbps and FAIL the judge's
    ≥2 Mbps floor. Encode the composite at fixed `-b:v 4M -bufsize 8M`
    (x264 still undershoots to ~2.1 Mbps on flat content — enough).
11. **Silent tail gap** (proven 2026-12-02) — VO ends ~1.5 s before the
    composition does; a quiet pad under the end card reads as a >0.7 s
    silent gap and tanks pacing. Trim total duration to last-word + ~1.4 s
    and keep the pad audible (fade 26.5→28 on a 28 s cut).
12. **Hook ceiling for faceless data cards** (proven 2026-12-02) — a
    result-first number + bold-claim first line lifted the judge hook
    6→7, still under the 8.5 gate; the judge's winning pattern wants an
    expressive face in frame 1. If a data-card Short must clear 8.5, put
    your mascot (pose cutout) in the hook frame or open on a Remotion/Flow beat
    and cut to the card.

## QC gates (unchanged house rules)

- `hyperframes check` → 0 errors before any render.
- `your video judge --ai --log` on the composite: **tech ≥75, hook ≥8.5**.
  Hook under gate → rework the first line/frame once, re-judge, report honestly.
- AI judge outage never blocks (technical-only stands, note "hook unverified").

## Techniques adopted from the hunt (2026-12-02, read-only — nothing installed)

From **heygen-com/hyperframes** official skills (Apache 2.0):
- Render contract + determinism rules (`skills/hyperframes/SKILL.md`)
- Ease-by-role, overlap/stagger timings, title holds, transitions-with-a-cause,
  beat-grid math, motion assertions (`references/motion.md`)
- Voice-is-the-clock, SFX placement (peak 1 frame after picture), 0.14 bed
  level (`references/sound.md`)
- Caption grouping + portrait caption band + hard-kill exits
  (`references/captions.md`) — adapted: we keep our stable-phrase rule and
  render subtitles in the ffmpeg composite, not in the composition
- Spec-as-numbers + BANNED-defaults list (`references/spec.md`)
- One-number-at-a-time, chart build order, tabular-nums (`references/types/data.md`)
- Vertical safe zone + frame-0 hook (`references/types/vertical.md`)
- Remotion↔GSAP mapping: frame/fps→seconds, spring→`back.out`, easing table,
  count-up via counter object, Sequence→sub-composition flattening
  (`skills/remotion-to-hyperframes/references/timing.md`, `sequencing.md`)
- Render quality tiers (draft/looks/delivery) + `beats` utility
  (`skills/hyperframes-cli/references/preview-render.md`, `beats.md`)

From **Tejashmakwana/motionmaxxing** (community, Apache 2.0):
- "Every beat buys one belief" — write what each beat makes the viewer
  believe, or cut it; proof is the largest share
- Cut on motion, never on rest; land decelerates, leave accelerates
- No dead frame (one living thing per hold); emphasis spent, not spread
  (≤25% of beats are "the point"); end card ≤1.4 s
- Anti-slop gates: no page chrome/HUD, no invented stats, no slogan copy;
  scripted gates over self-certification (our judge fills this role)

From **feicaiclub/video-spec-builder** (community):
- Spec-first workflow: pin the video to a second-accurate storyboard/spec
  before rendering; no empty frames — every shot carries information

Explicitly NOT adopted: HyperFrames Pro style templates (paid; also our
content-sourcing rule — never another creator's face/voice/logo), the
slideshow/deck skill (live decks, not rendered video), `npx skills add`
installs of any kind, HeyGen cloud render/credits.

## Reference implementations

`<tools>/hyperframes/`:
- `mariana-trench/` — depth gauge + to-scale silhouettes (v2, silent card)
- `mariana-hybrid/` — this skill's proof build (VO-synced re-time + composite);
  final: `a sample render`
  (28 s, tech 97, hook 7 — see gotcha 12)
- `speed-race/`, `size-compare/`, `timeline-24h/` — data-card formats
- `style-promo/`, `style-typography/`, `style-tutorial/`, `style-ranking/`,
  `style-countdown/`, `style-slideshow/` — per-lane style samples
- `render-six.sh` — batch render with the env recipe
