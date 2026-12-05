# Adopted techniques — skill hunt 2026-11-30 (approved install round)

Techniques re-implemented in our own words from Melvynx/video-agent-skills
(MIT, 236 stars) reviewed in the 2026-11-30 skill hunt. Their JS render
engine was NOT copied; only the workflow ideas below.

## 1. Transcript-first repurposing (long video → shorts)

- Get the transcript before cutting anything: YouTube captions via yt-dlp
  (`--write-subs --write-auto-subs`, prefer creator-uploaded over auto),
  or faster-whisper word timings for local files (we already run it).
- Flatten captions to one timestamped line per sentence, dropping the
  repeated lines auto-captions produce.
- Inventory the usable pieces first, with timestamps: claim, story,
  number, mistake, how-to, answer. Fewer than 4 pieces = too thin to
  repurpose; say so instead of forcing clips.
- A clip must stand alone: it starts on a line that works with no
  context (never on "so", "and", "like I said"), 20–60 s, one idea.
  Ideas too spread out to clip become new scripts instead.

Why it helps us: the Saturday long-video plan and any future
livestream/podcast repurposing get a repeatable selection method
instead of eyeballing timelines. (Standing rule still applies: our own
content only — never clip other creators' videos as our own.)

## 2. Scan-once B-roll / clip library index

- Scan each clip once with ffprobe (duration, orientation, date) and
  extract one 3x2 contact sheet per clip (6 frames, ffmpeg tile).
- Keep one grep-able index line per clip (id, length, orientation,
  tags, where used) so any edit finds "desk at night" with one grep
  instead of opening videos.
- Tag sheets in batches with a cheap model pass (title, mood,
  keywords); track "used in" per clip to avoid reusing the same
  opening clip on consecutive videos (already our AGENTS.md rule).

Why it helps us: our Flow/PixVerse motion library and presenter clips
grow daily; a scan-once index makes reuse deliberate instead of
memory-based.

## 3. One spec file per edit, layered style

- Drive an edit from a single spec (scenes, captions, music, cuts as
  data) instead of hand-built timelines; resolve settings as
  engine defaults < house style < per-video spec, so the spec only
  states what differs for this video.
- Finish to a fixed deliverable set every time: MP4 at -14 LUFS,
  word-timed captions burned in, plus an .srt and the post copy.

Why it helps us: matches our builder-script pattern; the style layer
is where the trivia channel vs an affiliate channel looks diverge without forking
builders.

## 4. Continue before you start (router discipline)

- When a request arrives mid-project, treat it as the next step of
  the project already in progress (same files, same skill), never a
  restart. Only route to a different skill when the request names a
  different job.

Why it helps us: daily production runs touch the same folders every
day; restarting state is where duplicate posts and lost captions
come from.
