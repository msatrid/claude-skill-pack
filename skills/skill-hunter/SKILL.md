# Skill Hunter — our own skill discovery + risk review

Find Muse skills and skill repos on GitHub (and the web) WITHOUT paid
subscriptions (no X Premium / SuperGrok / API keys needed), review them for
execution risk, and present candidates to the user. **Never auto-install.**
Installing any third-party skill requires the user's explicit approval after
a full read of its files (see muse-account-safety skill).

## Tool

`scripts/skill_hunt.py` in this skill folder (read-only, GitHub public API):

- `skill_hunt.py search "<query>" --limit 8` — repos by stars: name, stars,
  updated, description, URL.
- `skill_hunt.py inspect user/repo` — file tree, SKILL.md/skill.yaml files,
  code files, and heuristic risk signals (credential access, env access, shell
  exec, network calls, install hooks, home-dir access).

The risk scan is a heuristic first pass only. Before recommending an install,
read the actual SKILL.md and every script the skill would run.

Rate-limit note: the tool uses the unauthenticated
GitHub API (60 requests/hour). Each `search` is 1 request; each `inspect`
is several (repo + tree + one per scanned file). Keep a run lean (2–3
searches, ≤3 inspects). If GitHub returns 403 "rate limit exceeded", stop
all GitHub requests for that run — log the candidates as identified but
uninspected and retry them on the next run; never judge or adopt from
search metadata alone.

## Watch sources

- GitHub search via `skill_hunt.py` (primary).
- **mcpservers.org** : MCP server directory
  (https://mcpservers.org/id/ for the Indonesian locale). Discovery only —
  entries are third-party servers typically run via `npx`; treat every
  candidate as unvetted code execution. Same rules as skills: full read +
  risk review + user approval before anything is installed or run.
- **mdskills.ai + openskills.cc** :
  SKILL.md marketplaces, discovery only. openskills.cc has a Content
  Creation category closest to our lanes; mdskills.ai shows installs +
  ratings as a quality signal. Same vetting rules; never use any
  curl|sh installer (skillvault.md pushes one — browse-only at most).

## Context-cost audit

A skill-size audit script (read-only, zero-token) ranks
our custom + system SKILL.md files by size (chars/4 estimate), flags
custom files over 10KB, and reports AGENTS.md/MEMORY.md sizes. Idea
adopted from iops-leo/claude-slim (skill hunt 2026-12-03, NOT installed
— it targets Claude Code CLI's ~/.claude, not this Muse runtime).
Honest limit: Muse injects skill names/descriptions, not full SKILL.md
bodies, so the audit ranks file weight for trimming decisions; it does
not measure actual startup prompt cost. Run it during the weekly
self-optimization pass; trimming/disabling anything still needs user
approval — the script never moves files.

## Reference-video dissection (video study template)

When the user drops a reference video to study (animation style, script,
hook, pacing), dissect it shot-by-shot instead of summarizing from memory.
Method adapted from LuoJiangYong/muse-video-skill (MIT; analysis in
`analysis-muse-video-skills-2026-12-04.md` in this folder).

1. Download/extract the video locally (yt-dlp) and pull frames per shot
   change; transcribe audio (faster-whisper) when script matters.
2. Fill one row per shot:

   | # | Timecode | Shot size | Camera move | Action | Audio | Craft note |
   |---|---|---|---|---|---|---|
   | 1 | 0:00–0:03 | close-up | static | … | … | … |

   Craft note = the transferable technique (pose-swap timing, punch-in on
   the emotional beat, caption style, cut rhythm), not a description of
   the content.
3. Close with a short "techniques to steal" list mapped to our stack
   (Remotion rig, Manim, Flow/PixVerse, karaoke captions) + effort S/M/L
   per technique, and save the study under this folder as
   `analysis-<topic>-<date>.md`.
4. Techniques only — never copy the reference's script, characters, or
   assets into production. A study is analysis, not adoption; building
   anything from it still needs the user's word.

## Workflow

1. **Hunt** — run 2–3 search queries (e.g. `muse skill`, `claude skill
   animation`, `SKILL.md video`). Prefer repos with stars, a license, and
   recent updates.
2. **Inspect** — for the top candidates, run `inspect`. Note: does it ship
   executable code, or is it markdown-only? Markdown-only = low risk. Code =
   read it fully before any recommendation.
3. **Judge fit** — does it beat what we already have (check
   `<skills>/` and `/opt/muse/skills/` first)? Does it need
   paid APIs/subscriptions the user doesn't have? Does it run on this VM
   (CPU-only, no GPU)?
4. **Report** — present candidates to the user with: what it does, stars/
   license/freshness, risk signals found, cost (free/paid), and a clear
   recommendation. The user picks.
5. **Install (only on user approval)** — download to a staging folder, read
   every file, then copy into `<skills>/`. Never run install
   scripts from the repo. Log the source URL + date in the skill's folder.

## Hard rules

- Never install from a search result without reading the files.
- Never run a repo's install.sh / postinstall / setup scripts.
- A skill that asks for session cookies, full account access, or bypassing
  platform limits = reject (same verdict as GemuseAPI, 2026-11-28).
- Paid-only skills (X Premium, API keys with billing) get flagged as such —
  user has no card; free routes only unless he says otherwise.
- When the same vetting/adoption mistake repeats (e.g. judging a candidate
  from search metadata alone), convert the lesson into a structural check
  (an inspect step, script, or gate) instead of another prose reminder —
  adapted from pstack `correct` (MIT), 2026-12-05.
