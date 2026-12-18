# Clickable UI mockup (Round 1 concept, not a working tool)

Open `index.html` in any browser. Use **Next / Back** (or the arrow keys) to walk through one attack, matching storyboard scenes 6a–6e and 7.

Three views:
- **What the attacker sees:** the decoy "Riverside Community Hospital" portal. Plain, dated, light-mode hospital software on purpose. Every patient is made up.
- **What the hospital sees:** the defender console. Left: the session "chart" and the defender's read. Middle: live activity and marked codes. Right: bait ideas from the AI, each stamped BLOCKED or APPROVED by the plain-code checker.
- **Morning report:** the plain-English report the IT person reads at 7 AM, and who gets what (AI company, FBI/CISA, Health-ISAC).

Deep links for screen recording: `index.html?step=4` (steps 1–6), add `&view=decoy`, `console` or `report`.

Rules followed (`docs/video/video-look-notes.md`): light mode, no neon, one red accent, one small "Concept mockup" tag. All times and counts are **example data**; the only real numbers are cited (Trace, arXiv 2605.01186).

Fonts: Public Sans (used by the U.S. Web Design System) and IBM Plex Mono for log lines. Both load from Google Fonts; without internet the page falls back to system fonts.
