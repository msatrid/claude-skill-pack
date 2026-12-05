# Token Efficiency — the agent's operating rules

Consolidated + improved 2026-12-03 (user request). Muse reports usage as
% of allowance, not per-task counts; prose ≈ words × 1.3 tokens, code/mixed
≈ chars / 4 (rough heuristic only).

## Rules (in priority order)

1. **Zero-token routes first.** Local scripts, local models (Kokoro/Piper),
   and free-quota helpers (Gemini, Groq, OpenRouter free models) before
   spending Muse tokens. Delegate text/TTS/image drafts to helpers; the agent
   orchestrates and verifies.
2. **Scripts-first for anything recurring.** A saved script in
   `<tools>/` or a goal's `project-files/` does the work; cron
   agents only orchestrate, verify, and report exceptions. Never re-derive
   a workflow in prose when a script exists.
3. **Batch tool calls.** Independent calls go in one block. One combined
   `exec` beats several small ones. Bound output (`head`, `tail`, `grep -n`,
   `offset`/`limit` on reads) — never dump a whole large file into context
   when an excerpt answers the question.
4. **Don't re-read what's in context.** Reuse files, search results, and
   decisions from this session. Cache research in files (product bank,
   learnings files, logs) and read the cache next time instead of
   re-researching.
5. **Silent on success.** Routine scheduled jobs report only failures, blocks, and
   decisions. Weekly reports (Monday) carry the summaries; no daily noise.
6. **Media: verify cheap before regenerating.** Check 1–2 frames per clip;
   fix in the edit before spending another generation. One generation
   attempt, judge, then decide — no blind retries.
7. **Keep replies short.** Answer first, detail on request. No restating
   what the user just said, no filler.
8. **Skill/file hygiene.** Keep SKILL.md files lean; heavy reference
   material goes in separate files loaded only when needed. Audit with
   `<tools>/a skill-size audit script` (zero-token) during the
   weekly self-optimization pass; flag custom skills >10KB for trimming.
   Baseline 2026-12-03: 64 custom skills ≈ 97k est. tokens of file weight,
   13 oversized; AGENTS.md ≈ 5.7k, MEMORY.md ≈ 6.1k est. tokens.
9. **Context awareness.** When a conversation grows long, prefer
   `memory_search` + targeted reads over re-reading whole files; let
   compaction do its job instead of repeating history in replies.
10. **Quality guardrail (standing rule):** efficiency never lowers quality.
    If the cheap route fails QC, fall back to the better route and log why.

## Weekly check

- Run `a skill-size audit script`; trim or split the worst offenders.
- Check token status via `<tools>/your token usage report`; log to
  `a token usage log` (weekly report Mondays).
- Review scheduled job bodies for redundant prose; shorten instructions that repeat
  standing rules already in AGENTS.md/MEMORY.md.
