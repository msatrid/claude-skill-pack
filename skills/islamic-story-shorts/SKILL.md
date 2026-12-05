# Islamic Story Shorts — Production Skill

Create narrated Islamic story Shorts (1080x1920, ~45-60s, Bahasa Indonesia) with the local zero-token pipeline. Format modeled on viral Indonesian kisah Islami Shorts (e.g. QS Al-A'raf 163-165 fishing village): illustrated scenes + calm narration + moral + comment question.

## When to use
User asks for an Islamic/Quranic story Short, kisah nabi, or moral story video. NOT for a trivia Shorts channel (English trivia) or an affiliate channel (product videos) — separate format, separate channel identity unless user says otherwise.

## Hard rules (sensitivity + accuracy)
- NEVER depict prophets (faces/bodies). Refer to them by name in narration only.
- NEVER visualize divine punishment graphically (e.g. transformation into animals) — narrate it, show aftermath/empty scene instead.
- Every claim must be sourced: Quran verse (Kemenag RI translation) + named tafsir (Ibnu Katsir, Al-Muyassar, Al-Mukhtashar, etc.). Distinguish text vs interpretation in the description's accuracy notes.
- Flag simplifications honestly in the description (e.g. "sebelum hari Sabtu" simplified).
- Do not claim disputed points as settled (e.g. fate of silent groups where ulama differ).
- Clothing/settings: generic historical reconstruction, not claimed as exact.

## Script structure (5 beats, ~150 words for 60s)
1. **Hook** — one rule/situation in one line ("Ada satu desa nelayan yang punya satu aturan saja...")
2. **Tension** — the test/problem
3. **Turning point** — the trick, choice, or event
4. **Judgment/lesson** — what the source says (intention matters, etc.)
5. **Moral + comment question** — open question to drive comments ("Aturan apa yang paling sering orang akali zaman sekarang?")

## Production pipeline (local, zero generation tokens for assembly)
1. **Fact-check first**: verify verse + tafsir via web search; write accuracy notes before scripting.
2. **Scene images (5-7 stills)**: media.generate_image with ONE consistent style block across all scenes (e.g. "flat illustration, warm earthy colors, ancient Middle East coastal village, no text"). One scene per beat. Faces generic/turned away; no prophets.
3. **Narration (Bahasa Indonesia)**: calm male voice preferred. Options: Piper id_ID-news_tts-medium (native, flat) or Kokoro hf_alpha lang=id speed ~0.95 (warmer, slight accent). The user picks per series; default Piper for religious content.
4. **Assembly**: reuse `project-files/remotion-samples2/` KenBurns composition (props-driven) — slow zoom/pan per scene, headline per beat optional. Karaoke captions from faster-whisper word timings on FINAL VO (never character-interpolated). Loudnorm ~-14 LUFS.
5. **QC**: 2-3 frames — caption sync, image readability, no sensitive depictions. Fix in edit before regenerating images.

## Publishing package
- Title: hook-first (e.g. "Desa yang Mengakali Aturan Allah | QS Al-A'raf 163")
- Description: story summary bullets + **Catatan akurasi** (sources, interpretation flags, simplifications) + comment question + hashtags (#kisahislami #shortsislami #alquran + topic tags)
- AI label ON where the platform requires it.
- Expected build time: ~7 min/video steady state (Ken Burns renders are heavier than stickman).

## References in this workspace
- Ken Burns sample: `files/sample-kenburns-krakatau.mp4`, builder `project-files/build_samples2.py`, project `project-files/remotion-samples2/`
- Tools: `<tools>/` (Kokoro, Piper voices in piper-voices/, your subtitle builder)
