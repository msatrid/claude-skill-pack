# Adopted techniques — skill hunt 2026-11-30 (approved install round)

Ideas re-implemented in our own words from the iart-ai motion-skills
index (MIT) reviewed in the 2026-11-30 skill hunt. Their paid MCP
route is ignored; no code or text copied.

## 1. Motion-design pack gaps vs our current skill

Our muse-motion-design covers timing, easing feel, and sequencing.
Missing pieces worth adopting:

- **Springs that never overshoot as a house rule**: pick one spring
  family per series and forbid bounce/pulse unless the beat is a
  joke. Consistency of the spring is what makes a series feel like
  one object.
- **Enter/exit symmetry**: an element leaves the way it entered
  (same direction family, shorter duration), so cuts feel motivated
  instead of arbitrary.
- **Camera as a character**: the camera chases what each beat
  frames — lagging slightly, leaning in, settling — instead of a
  fixed push. A still camera plus moving elements reads flat;
  a chasing camera sells the same animation.

## 2. Editorial map animation (Vox-style)

- Maps animate in reading order: outline draws, regions fill,
  labels land last; the camera moves to the region being named.
- Relevant to the trivia channel geography trivia (islands, continents,
  capitals) and the planned animated-map explainers for the
  Saturday long video.

## 3. Web-animation tier discipline

- Match the build tier to the deliverable: a single web scene ships
  as one standalone HTML file (no bundler); only reach for
  Remotion/a project when the deliverable is an MP4 with baked
  narration. Verify web scenes by freezing the timeline at chosen
  timestamps (`?t=N` seek harness) and screenshotting — the same
  stills-first loop our video judge already expects.
