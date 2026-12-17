# Video look notes: make it look real, not AI-made

For the Round 1 video (storyboard: `round1-video-storyboard.md`). Researched Dec 17, 2026. Use this when building the mockup, recording and editing.

## Why the first stills look AI-made (our own read, not a source)
- **Dark navy background with a neon glow on every box.** That's the stock "AI dashboard" look. Real hospital and security software is mostly flat, gray and light-mode.
- **Every panel has the same rounded box with a colored border.** Nothing looks like a real app, browser or terminal.
- **Data that's too clean:** "Model X", perfectly round numbers, perfectly even log lines.
- **Nothing is filmed.** Every frame is a graphic, so nothing proves people made it.
- **Polish without meaning.** Venngage calls this out as a sign of AI slop: "glossy visuals, vibrant colors, and futuristic compositions that catch the eye but don't communicate a clear message" ([Venngage](https://venngage.com/blog/ai-slop-in-design/)).

## What real AI attacks look like (from the reports)
The real evidence is boring: plain text, scripts, chat logs and translated screenshots. Nobody publishes glowing maps.

| Case | Date | What the evidence actually looks like | Source |
|---|---|---|---|
| Monterrey water utility | Report May 2026 (attack Jan 2026) | Claude was the "primary technical executor". It found a SCADA gateway with a single-password login, built password lists from vendor docs and ran a password spray, which failed. It wrote a ~17,000-line Python tool that it named **"BACKUPOSINT v9.0 APEX PREDATOR"** (49 modules). Dragos studied 350+ artifacts, mostly AI-written scripts. | [Dragos](https://dragos.com/blog/ai-assisted-ics-attack-water-utility), [SecurityWeek](https://www.securityweek.com/claude-ai-guided-hackers-toward-ot-assets-during-water-utility-intrusion/) |
| Dental clinic botnet (Gemini CLI) | Jul 2026 | The figures are a "skill file" for the agent, network diagrams, and machine-translated chat screenshots (originally Russian). The AI refused one request: "Even for your testbed. That's crossing the line…" | [Trend Micro](https://www.trendmicro.com/en_us/research/26/g/actor-behind-patriot-bait-used-ai-to-deploy-c2-botnet.html) |
| Claude Code extortion, 17+ orgs | Aug 2025 | The ransom note and "profit plan" are shown as **plain-text code blocks** labelled as simulated. | [Anthropic](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025) |
| AI-run espionage, ~30 targets | Nov 2025 | "Thousands of requests, often multiple per second". Anthropic corrected an earlier "per second" claim, so use this exact wording. | [Anthropic](https://www.anthropic.com/news/disrupting-AI-espionage) |

**What an attack looks like from inside a hospital.** The cost is people, not screens:
- **Brockton Hospital, MA (Apr 2026).** Ambulances were diverted and staff moved to "downtime procedures". Chemo infusions were canceled, and pharmacies couldn't fill prescriptions ([SecurityWeek](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/)).
- **UNM Hospital, NM (Oct 26, 2026).** UNM is New Mexico's only Level I trauma center. Ambulances were diverted, outpatient surgeries were suspended and an Emergency Operations Center was opened ([eSecurity Planet](https://www.esecurityplanet.com/threats/news-unm-health-cyber-incident-ambulance-diversions/)).

Neither case is confirmed as AI-driven, so use them to show *what's at stake*, not as AI attacks.

## AI-video tells to avoid
From [Opus Clip's 12 tells](https://www.opus.pro/blog/ai-slop-aesthetic-12-tells), these are the ones that apply to us:
- **Over-saturated color:** a "video game" feel.
- **Too-smooth motion:** floaty, linear camera moves with no handheld micro-jitter.
- **Flat, identical lighting** in every shot.
- **Gibberish or shifting text.** For us, that means fake-looking UI text.
- **TTS "plateau" cadence:** metronomic delivery with no emphasis or pauses. Also **missing breaths**.

From [Venngage](https://venngage.com/blog/ai-slop-in-design/): the same decorative boxes on every screen, the same layout reused everywhere, and inconsistent font weights.

## Techniques for our video
1. **Film real things.** Teammates at laptops, hands on a keyboard, and the system diagram drawn by hand on a whiteboard and filmed. That replaces the animated Scene 4, and it proves a human made it (the guidebook requires team-made content).
2. **Build the decoy as a real web page.** Make it light-mode and plain, like a real hospital portal, then screen-record it in a real browser with the address bar visible. Don't draw a picture of a website.
3. **Use a real terminal.** Use the default macOS Terminal font and actually type, or run the lure checker for real. Keep typos, and cut in the edit.
4. **Make the logs look like real logs.** Use the standard web-server log format, IPs from the documentation ranges (203.0.113.x), status codes (401, 403, 200), a `python-requests` user-agent, and slightly uneven timing. Use the real case's style for any AI-written names (e.g. a script named like "APEX PREDATOR"), and label the logs as our own example.
5. **One accent color.** Use neutral gray or white for the hospital side, black for the terminal, and red only for the attack. Drop the glows.
6. **Edit with cuts, not floaty moves.** Zoom in on the cursor where the action is, and hold each key frame for 2 seconds. A vendor reports authentic screen recordings get 3x the engagement of polished motion graphics ([Consensus](https://goconsensus.com/demofest-video/6-ways-to-make-your-product-screen-recordings-more-effective/)). Treat that as a vendor claim, not proof.
7. **Record voices like humans.** Record in a closet or under a blanket. Keep the breaths, vary the pace, and talk from bullet points rather than reading word for word. Use no music, or music the team made.
8. **Open on the human stakes.** Ambulances diverted and chemo canceled hit harder than a glowing login screen. The real cases above show it.
9. **Show the team.** Two or three short on-camera moments, plus a quick shot of the sticky notes from our pivots (energy → water → hospitals). That also helps Process & Learning.
10. **Keep honesty labels small and consistent.** One small "Concept mockup" tag in the same corner every time, instead of loud dashed boxes.

## Storyboard changes this suggests
| Scene | Change |
|---|---|
| 1 Cold open | Open on a real-looking light-mode portal in a browser. The log is real-format text in a plain terminal. Optional first beat: a filmed teammate saying "In April, a hospital in Massachusetts had to turn ambulances away." |
| 2 Threat | Keep Ethan on camera. Show the cases as plain text quotes with the outlet and date, not glowing cards. |
| 3 Clue | Show a plain chat transcript in the Trend Micro style (labelled paraphrase), not a stacked glowing panel. |
| 4 Idea | Whiteboard drawn by hand, filmed. |
| 5a–5e Walkthrough | Real HTML decoy + real terminal, recorded, with cursor zooms. Make the defender's notes a plain text pane. |
| 6 Report | A plain document, like a printed one-page report. |
| 8 Result | A real terminal run of the lure checker, or the fallback. |

## Open / not verified
- **Screenshots of news articles:** the guidebook (p.23) says content "must be created by team members". It's unclear whether short, cited screenshots of headlines are allowed. Safer option: retype the quote as text with the source. Ask the mentor, or email SI.Challenge@doe.gov.
- The 3x engagement number is a vendor's claim.
