# Video Judge — QC/QA for the trivia channel + an affiliate channel

Approved 2026-11-30. Grades every finished video before it is published:
a local technical score (0-100) plus an optional Gemini AI score (0-10 per
dimension). Results accumulate in a quality log so trends are visible over time.

## Tool

`<tools>/your video judge` — run with system python3; it re-execs into
`python3` automatically (faster-whisper lives there).

```bash
python3 <tools>/your video judge <video.mp4>            # technical only
python3 <tools>/your video judge <video.mp4> --ai       # + Gemini AI judge (affiliate rubric)
python3 <tools>/your video judge <video.mp4> --ai --genre drama  # drama rubric (story/payoff, NO CTA)
python3 <tools>/your video judge <video.mp4> --ai --log # + append to quality log
python3 <tools>/your video judge <video.mp4> --json     # JSON to stdout
```

**Genre matters (standing rule 2026-12-02):** always pass `--genre drama` for drama
shorts. The default affiliate rubric expects a sales CTA and product clarity —
applied to a drama it misreads the genre and drags hook/pacing scores down
(seen on a past production + a past production). Drama mode scores hook (conflict in
frame 1, first line ≤6 words or bold claim, curiosity gap), clarity (one
conflict, who suffers vs who pressures), pacing (dialogue escalation, no dead
moments), **payoff** (hook question answered with visible proof/justice —
replaces CTA), and visual (character consistency across frames, subtitle
readability, cinematic polish). In the quality log, drama rows are flagged
`genre=drama` and the CTA column holds the payoff score.

Output: readable summary + `<video>.judge.json` written next to the video
(checks, transcript, AI scores). Runtime ~60-90s per video (whisper CPU).

## Technical checks (local, free)

| Check | Tool | Pass target |
|---|---|---|
| Resolution | ffprobe | 1080x1920 |
| FPS | ffprobe | 24-60 |
| Duration | ffprobe | 15-65s |
| Codecs | ffprobe | h264/hevc + aac |
| Video bitrate | ffprobe | >= 2 Mbps |
| Loudness | ffmpeg loudnorm | -14 LUFS ±1.5 |
| True peak | ffmpeg loudnorm | <= -1 dBTP |
| Silent gaps >0.7s | silencedetect | none >1.5s |
| Black segments | blackdetect | none |
| Frozen segments | freezedetect | none >4s (warn-level: static animation holds frames legitimately) |
| Sharpness | Laplacian variance, 6 frames | median >= 100 |
| Speech coverage | faster-whisper (base, int8) | >= 60% of runtime has speech |
| Speech pace | faster-whisper | 1.2-3.8 words/sec |

Each check is pass / warn / fail / **unverified**. Unverified (tool error,
missing data) is excluded from the score and weights renormalize — the judge
never fails a video on a flaky check (quality guardrail).

## AI judge (`--ai`)

Sends Gemini (gemini-3-flash-preview via the custom.gemini-api connector
credential; gemini-2.5-flash is retired for this key) a 6-frame contact sheet
+ the whisper transcript + technical summary. Scores 0-10 with one-line
reasons: **hook** (first 3s), **clarity**, **pacing**, **cta**, **visual**,
plus an overall and a single "top fix". If Gemini errors or rate-limits, the
run reports technical-only and says so — never blocks.

Note: the AI judge sees stills + transcript, not motion or audio. Treat its
pacing/visual reads as informed opinion, not ground truth.

## Visual-cause discipline (added 2026-12-04)

Technique adapted from LuoJiangYong/muse-video-skill (MIT; analysis in
`the skill-hunter analysis notes`):
**every emotion/expression label must name its visual cause** — what the
character SEES or DOES on screen that produces that emotion.

- In scripts/storyboards: an emotion beat written as "your mascot looks scared"
  is incomplete; "your mascot sees the shadow grow on the wall → scared" is
  judgeable. The cause must be something renderable (an object, an
  action, a reveal), not an abstract mood word.
- In judging: when a beat's emotion has no visible cause in the frames
  (expression changes but nothing on screen motivates it), flag it as a
  **weak beat** in the top-fix/notes — it reads as random to viewers.
  This is a judging note, NOT a new hard gate: it never overrides the
  tech score or the hook gate, and a video is never failed on this alone.
- Applies to all genres; drama benefits most (emotion beats carry the
  story), trivia/affiliate mostly at reveal/CTA beats.

## Explain the number (added 2026-12-05)

Technique adapted from pstack `benchmark-checklist` / `principle-explain-the-number`
(michael-denyer/pstack-claude, MIT; audit in
`<skills>/skill-hunter/audit-pstack-2026-12-05.md`):
**a score is only as good as the evidence that travels with it.**

- When reporting any score (tech, AI dimension, hook) to the user or the
  board, attach what produced it: which checks passed/warned/failed/
  unverified, the tool or model that measured it, and the run date. The
  `<video>.judge.json` and the quality-log row are the evidence — cite
  them, don't restate a bare number.
- A score from a single judge run is a single run: say so. When a call is
  close (e.g. hook near the 8.5 gate), re-judge once and report both runs
  rather than picking the better number.
- Name what else the number could be measuring before trusting it: AI
  scores read stills + transcript, not motion or audio, so pacing/visual
  numbers are informed opinion; a tech score with unverified checks is
  renormalized, so say which checks were excluded.
- If a number cannot be explained — no evidence, flaky tool, or a run
  that errored — report it as **unverified/inconclusive** and name the
  gap. Never argue a ship/fix decision from an unexplained number.
- Relaying a score another agent or cron produced: cite its judge.json or
  log row; if you can't, label it unvetted.

## Quality log

`--log` appends one row (date WIB, file, tech score, AI scores, warn/fail
flags) to:
`<project>/video-quality-log.md`

## How production should use it

1. Judge every finished video **before** marking it Published — `--ai --log`.
2. **Fix in the edit first**: a fail (missing VO, loudness way off, black
   frames, wrong resolution) means fix and re-render, then re-judge. Never
   post a failed video hoping the platform forgives it.
3. Warns are judgment calls: note them on the board production entry; fix if
   cheap (e.g. bitrate — re-encode), ship if cosmetic.
4. Always `--log`, even for shipped warns — the trend is the point. The
   Monday weekly report reads the log and correlates scores with real
   views/retention.
5. AI "top fix" feeds the next video's script/edit notes, not a re-render of
   an already-good video.

## Score meanings (starting calibration, 2026-11-30)

- Tech 90-100: ship. 75-89: ship after fixing cheap warns. <75: fix first.
- **HOOK GATE (standing rule 2026-11-30): AI hook score must be >= 8.5.** The hook is what makes people stay. Below 8.5 → rework the hook (new opening line/visual, see hook-craft skill) and re-judge before posting. No exceptions for "good enough" hooks.
- AI overall >= 7: solid. 5-6.9: usable, apply top fix next time. <5: rework.
- Baseline from first tests: you-decide-pilot-01 = tech 100, AI 6.0;
  affiliate-SAMPLE-v2 = tech 99, AI 7.6.
