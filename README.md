# Muse Skill Pack

A curated pack of Muse skills for people who make videos with an AI agent — short-form video production, animation, subtitles, hooks, thumbnails, and the operating discipline that keeps an agent useful instead of expensive.

## Introduction

We run a small AI-operated content studio: an agent produces short videos every day (trivia, explainers, drama shorts, product demos) with local tools first — Remotion, ffmpeg, Kokoro/Piper TTS, PIL — and cloud generation only where it earns its cost. Over months of daily production we collected, adapted, and wrote dozens of skills. Most of them turned out to be specific to our own channels. This pack is the subset that is genuinely reusable by anyone: the craft skills (how to write a hook, judge a video, direct a drama short, animate a diagram) and the operating skills (how to hunt for new skills safely, keep token spend down, and keep an account safe).

Every skill here is a plain `SKILL.md` (plus a `skill.yaml` where the original had one). No skill in this pack needs our accounts, our files, or our schedules — business-specific details were scrubbed to generic placeholders, and anything that only made sense inside our studio was left out.

Some skills are adaptations of community work, re-implemented in our own words. Those keep their attribution in the skill file and in the Attribution section below. Skills that were straight copies of upstream projects are **not** re-hosted here; they are listed under "Upstream skills we use" with links to their real homes.

## Who this is for

- Muse users who produce video (Shorts, Reels, TikTok, explainers) with an agent.
- Anyone running an agent on a budget who wants the token-efficiency and skill-vetting habits.
- Learners who want a Socratic tutor instead of an answer machine.

## How to install

Copy any skill folder into your Muse custom-skills directory:

```bash
cp -r skills/<skill-name> ~/workspace/custom-skills/
```

Restart or start a new conversation so the skill list refreshes. Each skill's `SKILL.md` says when it triggers and what it needs (most need only tools you probably already have: ffmpeg, Python, Node/Remotion). The one bundled script is `skills/skill-hunter/scripts/skill_hunt.py` (read-only GitHub public API, no key needed).

## Included skills

### Video craft

| Skill | What it does |
|---|---|
| `animation-styles-10` | Ten code-drawn animation styles (clay, flat cartoon, blueprint, riso, pixel, ink, rubber hose, ASCII, cardboard, low-poly) as local PIL/numpy treatments of any transparent cutout — zero generation quota. |
| `cover-ab-test` | Make 2 cover/thumbnail variants per video from existing assets, log pairs, and learn which style wins. |
| `drama-shorts-story-judge` | Write and judge 30–60s drama shorts: beat sheet, hook gate, 9-dimension rubric, rewrite rules. (Bahasa Indonesia) |
| `drama-video-generate` | Assemble a finished vertical drama short from a judged script + still frames: parallax, Ken Burns, multi-speaker VO, script-exact subtitles. (Bahasa Indonesia) |
| `hook-craft` | First-3-seconds hook mastery: formulas, checklist, and how to fix a weak hook. |
| `hyperframes-motion` | Hybrid pipeline: HyperFrames (HTML→MP4) for motion-graphic/data-card visuals composited with your own VO, subtitles, and QC. |
| `islamic-story-shorts` | Narrated Islamic story Shorts with strict accuracy/sensitivity rules (sourced verses + tafsir, no depiction of prophets). (Bahasa Indonesia) |
| `muse-anatomy-reveal` | Product teardown intros: build a product part-by-part from real dimensions, interactive page + vertical film. (Bahasa Indonesia) |
| `muse-blender-3d` | Plan, model, animate, and render consistent 3D scenes in Blender. (Bahasa Indonesia) |
| `muse-cartoon-shorts` | Short cartoon videos with one consistent character, ~10s scenes, narration, and music. (Bahasa Indonesia) |
| `muse-character-consistency` | Keep a video character identical across scenes: character sheet, reference scene, ~10s segments. (Bahasa Indonesia) |
| `muse-ffmpeg-editing` | Cut, join, resize, and add audio/text with ffmpeg — checked output. Includes adopted repurposing techniques. (Bahasa Indonesia) |
| `muse-lottie-animation` | Prepare and play lightweight Lottie animations with controlled playback and segments. (Bahasa Indonesia) |
| `muse-motion-design` | Motion design planning: timing, easing, sequence, emotion. (Bahasa Indonesia) |
| `muse-motion-graphic` | 30-second motion graphics with duration-fitted narration and consistent motion. (Bahasa Indonesia) |
| `muse-opuscar-film` | Code-drawn short films: storyboard, narration, music — no live footage or video models. (Bahasa Indonesia) |
| `muse-remotion` | Code-driven video with Remotion: compositions, scenes, captions, reusable renders. (Bahasa Indonesia) |
| `muse-threejs-3d` | Web 3D scenes with motion, physics, effects, and particles, checked in a real browser. (Bahasa Indonesia) |
| `muse-video-clipper` | Turn your own long recordings into vertical 30–60s clips with readable subtitles. (Bahasa Indonesia) |
| `muse-video-prompts` | Write clear, complete video-generation prompts: subject, camera, sound, duration, restrictions — six-part structure. (Bahasa Indonesia) |
| `muse-web-animation` | Smooth, consistent web animation: on-load, on-touch, on-scroll. (Bahasa Indonesia) |
| `muse-whisperx-transcription` | Timed transcripts from your own recordings, turned into phone-readable subtitles. (Bahasa Indonesia) |
| `video-judge` | QC/QA for finished videos: local technical score + optional AI judge per genre (drama judged as drama, affiliate as affiliate). |

### Agent operations

| Skill | What it does |
|---|---|
| `muse-account-safety` | Use your Muse account via official routes, protect credentials, and vet third-party skills/files before use. (Bahasa Indonesia) |
| `muse-openverse-media` | Find openly licensed images/audio, check licenses and attribution, use them safely in videos. (Bahasa Indonesia) |
| `skill-hunter` | Discover Muse skills on GitHub and skill directories, risk-review them, and never auto-install. Bundled `skill_hunt.py` search/inspect tool. |
| `token-efficiency` | Operating rules for doing more with fewer tokens: zero-token routes first, scripts-first, batching, silent-on-success. |

### Learning

| Skill | What it does |
|---|---|
| `socratic-tutor` | Structured Socratic tutoring to mastery: diagnostic placement, skill map (levels 0–5), spaced review, final assessment. |

## Attribution

Adapted techniques are credited in the skill files themselves. In summary:

- `socratic-tutor` — adapted from [janestreet/agent_skills](https://github.com/janestreet/agent_skills) (MIT).
- `muse-video-prompts` — six-part prompt structure adapted from [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill) (MIT).
- `muse-ffmpeg-editing`, `muse-motion-design`, `muse-motion-graphic` — workflow techniques re-implemented in our own words from community skills reviewed in our skill hunts (sources named in each `references/adopted-techniques-2026-11-30.md`, e.g. Melvynx/video-agent-skills, MIT). No third-party code copied.
- `skill-hunter` — context-cost audit idea adopted from iops-leo/claude-slim (not installed).

## Upstream skills we use (install from source)

These are excellent and we run them locally, but they are other people's work — get them from their real homes instead of from us:

- Remotion official skills — https://github.com/remotion-dev/skills
- Papercut explainer suite (9 skills + library) — https://github.com/0xS4N4TG/papercut-explainer
- explainroo — https://github.com/vincentsch/explainroo
- Explainer/diagram/isometric/whiteboard/wrapped video skills — https://github.com/iart-ai/explainer-video-skills
- AI video prompts collection, subtitle-pro, thumbnail-maker — https://github.com/aicodedecode/awesome-muse-skills
- Stickman Video Director — https://github.com/kaomei/stickman-video-director

## License

Our original skills in this pack are MIT-licensed (see `LICENSE`). Adapted skills keep their upstream terms as noted above; when in doubt, the attribution inside the skill file wins.
