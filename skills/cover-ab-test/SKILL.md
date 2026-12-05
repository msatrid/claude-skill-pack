# Cover A/B Test — a trivia Shorts channel + an affiliate channel

Reusable playbook for making 2 cover (thumbnail) variants per video and
learning which style wins. Built 2026-11-28 (approved roadmap item).
Covers are composed locally with PIL from EXISTING assets only — zero
generation tokens, no new images, nothing posted by this skill.

Goal workspace: `<project>/`
Builder script: `project-files/build_covers.py` (extend it per video; keep
the layout helpers and safe zones below in sync with this file).
Brand source of truth: `your brand kit` (colors, fonts, accounts).

## What a cover is here

- One 1080×1920 PNG per variant: background + host/presenter cutout
  (+ product cutout for an affiliate channel) + bold readable text.
- Exactly 2 variants per video: **A** and **B**. A is the default/first
  choice, B is the challenger. One variant gets used at posting; the other
  stays on disk for the next similar video or a re-post.
- Covers are working assets, not deliverables: they live in
  `project-files/covers/`, never in `files/`.

## Naming + storage

- Pattern: `cover-<video-slug>-A.png` and `cover-<video-slug>-B.png`
  in `project-files/covers/`.
- Video slug = business + number + topic, e.g.
  `cover-shorts-04-ethiopia-13-months-A.png`,
  `cover-affiliate-11-rak-bumbu-3-susun-B.png`.
- Never overwrite a pair that was already used on a posted video; if a
  cover must be redone after posting, save as `-A2`/`-B2` and log why.

## Assets (existing only — never generate for a cover)

- a trivia Shorts channel: mascot is your mascot (official design picked
  2026-11-30; an earlier host was retired). your mascot pose
  images live in `your mascot pose folder/` but are RGB .webp, NOT
  transparent cutouts — they need a background-removal/cutout step
  before cover use. The old host RGBA cutouts in
  `project-files/poses/pose-*.png` and the current
  `project-files/build_covers.py` the trivia channel functions still point at
  them: do NOT build new the trivia channel covers with the retired host;
  migrate the builder to your mascot cutouts first (flagged 2026-12-02).
  Backgrounds `project-files/backgrounds/` (Ethiopia/Lalibela, Peru,
  Indonesia — pick the topic region).
- an affiliate channel: presenter cutouts `project-files/sales-presenter/poses/`
  (+ outfit sets in `outfits/casual|smart|sporty/`); product cutouts
  `project-files/sales-presenter/poses/product-*.png`; room backgrounds
  `project-files/sales-presenter/backgrounds/` (kitchen for kitchen
  products, etc.).
- Prefer presenter poses WITHOUT a placeholder box (`pose-cta`,
  `pose-wave`, `pose-surprise`, emotion poses) unless the product is
  composited into the hands with the erase step in
  `build_affiliate_presenter.py`. A blank white box on a cover reads as
  a mistake.
- If no cutout exists for a product/topic, stop and say so — do not
  generate one for a cover without user approval (token rule).

## Layout rules (1080×1920)

- Headline in the top third, starting at y≥70. Max 2 lines, max ~4 words
  per line. Auto-fit font to ≤980px wide; DejaVu Sans Bold
  (`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`), thick stroke
  + soft shadow so text survives busy backgrounds.
- Character bottom-anchored (feet at y=1920), height ~1150–1400px.
  Product (gang) large in the opposite half, height ~650–750px, with a
  soft contact shadow.
- Badges (price/rating) above y=1750; keep all text out of the bottom
  ~8% where platform UI sits.
- Add a top scrim (dark on trivia covers, light on gang covers) behind
  the headline when the background is busy or bright.
- Brand colors from `your brand kit`: trivia blue `#1464B3`, deep
  blue `#0F4897`, gold approx `#F9AE40` (trim only — brand-kit marks it
  TBD-verify); gang accent orange sampled from the signature blazer
  (`#F26722` in the builder — sampled, not an official hex).
- Gang covers carry the your page watermark at ~30% opacity
  (same rule as the videos
  was deactivated), bottom-right.

## What to vary between A and B (change 2–3 things, not everything)

Pick a clear test per pair so the result teaches something:

1. **Text hook:** statement vs question
   (e.g. trivia A "13 MONTHS?! / IN ONE YEAR" vs B "TRUE OR FALSE? /
   13 MONTHS A YEAR"; gang A product name + price vs B benefit
   question + rating).
2. **Host/presenter expression or pose:** shocked vs thinking,
   thumbs-up CTA vs wave. Match the pose to the text (question text →
   thinking/surprise pose; statement → shocked/pointing).
3. **Color treatment:** gold headline on natural bg vs white headline
   on blue-tinted bg; orange price badge vs dark rating badge.
4. **Background:** only when the topic allows more than one honest
   background (gang room choice). For trivia, keep the topic-region
   background in both variants and vary tint/crop instead — a wrong
   region background is a fact error, not a test.

Keep the same video, same facts, same character identity in both
variants. If A and B differ in everything, the winner teaches nothing.

## Honest-numbers rules (non-negotiable)

- Any price, rating, review count, or discount on a cover must match
  `files/product-bank.md` verified facts at build time. Recheck the
  live product page before reusing a cover on a later post — prices
  and flash sales change.
- Never invent sold counts, scarcity ("stok terbatas"), or discounts.
  If a number is not verified, leave it off the cover.
- Trivia covers: numbers in the headline must match the checked fact
  in the script file (e.g. "13 MONTHS" from `week-1-global-revision.md`).
- Gang covers for TikTok: never name the marketplace in cover text
  (standing TikTok wording rule) — use "keranjang" / "link di komentar"
  if a CTA is needed. No "Konten affiliate" text on covers.

## Build + QC steps

1. Add a function per variant in `project-files/build_covers.py` (copy
   the sample functions; reuse `cover_fit`, `paste_h`, `headline`,
   `badge`, `watermark`).
2. Run `python3 project-files/build_covers.py`; confirm both PNGs are
   exactly 1080×1920.
3. **View each cover once** before calling it done: text fully
   readable at phone size, nothing clipped at edges, character/product
   not covering the headline, badges not covering faces, watermark
   subtle. Fix in the builder and rebuild — do not ship a clipped cover.
   - **120px test** (from thumbnail-maker skill, installed 2026-12-03):
     also view a 120px-wide downscale — if the subject/text is muddy at
     feed size, simplify (fewer elements, bigger text, higher contrast).
   - **3-element rule** (same source): focal subject large (60%+ of
     frame) + emotion/intrigue + minimal text (3–5 words). Every extra
     element dilutes the click.
   - **Cover + title = one unit**: cover text should add intrigue the
     caption/title does not already say — never repeat the title
     verbatim on the cover.
4. Log the pair in the tracker (next section) the same day.

## Logging results (files/performance-tracker.md)

Append one row per video to the **"Cover A/B tests"** section of
`files/performance-tracker.md` when the pair is built:

| date | video | A (file + test) | B (file + test) | used | views |
|---|---|---|---|---|---|

- `used` = which variant was actually applied at posting (A/B), or
  "Not yet applied" until then. Fill it in when the video posts.
- `views` = "No data yet" until real platform numbers are read
  (YouTube Studio / TikTok / IG). Never estimate.

## Weekly review rule (Mondays, with the weekly report)

- During your Monday weekly report, read
  the actual views for videos with logged cover pairs and fill the
  `views` column from platform numbers only.
- Pick winners on actual numbers only: a variant style (question text,
  shocked pose, price badge…) that wins 2+ comparable videos becomes
  the default A for the next batch; the loser style is retired or
  reworked. One video is noise — judge on patterns.
- Until numbers exist, every row stays "No data yet" and no winner is
  declared. Say so plainly in the report.
- Note the decision in the tracker row (e.g. "B style → default from
  #16") so future builds follow it.

## Sample pairs (2026-11-28, reference builds)

- Shorts #4 "The Country With 13 Months" (Ethiopia) — historical,
  built with the now-retired host host:
  A = statement "13 MONTHS?! / IN ONE YEAR", shocked host, gold text;
  B = question "TRUE OR FALSE? / 13 MONTHS A YEAR", thinking host,
  white text on blue-tinted bg.
- Affiliate #11 Rak Bumbu Dapur 3 Susun (Rp68.900, 4.73/5, 10.161
  ulasan — verified in `product-bank.md` 2026-11-28):
  A = "RAK BUMBU 3 SUSUN" + orange price badge, CTA pose left, product
  right; B = "DAPUR RAPI TANPA RIBET?" + dark rating badge, wave pose
  right, product left (mirrored layout).

## Boundaries

- This skill never posts, schedules, or uploads anything. Applying a
  cover happens in the normal posting flow (and your pre-post ritual still
  comes before every post).
- No schedule is created by this skill; the Monday review rides the
  existing weekly report.
- Token guardrail still applies to the session, but cover builds
  themselves cost zero generation tokens.
