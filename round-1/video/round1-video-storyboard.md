# Round 1 video storyboard v2: AI-run honeypot for hospitals (4:00 max)

Presidential SI Challenge, High School, Trailblazer track. v2 made Dec 18, 2026 (v1 Dec 17 is in git history). Video + PDF due **Wed Dec 23, 2026, 5:00 PM ET** (our target: 12 PM ET).

**Story:** night at a hospital → an AI slips through its systems → the attack hits (screens down, paper charts, ambulances turned away) → *what the problem is* → *our product, step by step* → *how a hospital would use it* → morning, the hospital is fine.

**Runtime: 3:53**, 7-second buffer (beat 6d+ added Dec 18; the Dec 18 draft edit runs 3:26, so there is room). About 370 spoken words (scene 1 has none). **Look:** follow `video-look-notes.md` (real footage, plain software, one red accent, no neon). **Stills:** `honeypot-storyboard-stills-v5.jpg` (filmed scenes previewed as Blender renders with realistic buildings and objects; see `previs-blender/`).

## What v1 was missing (reviewed against the rubric)
| Gap in v1 | Rubric line it costs | Fix in v2 |
|---|---|---|
| No human stakes. It opened on a login screen. | Video Quality (10), Challenge Definition (10) | New filmed opening: hospital at night, the attack hitting a nurse station (scenes 1–2) |
| No national numbers, only three anecdotes | Challenge Definition & National Relevance (10) | 697 health breaches / ~61M people in 2025; 6,100 US hospitals, 1,797 rural (scene 3) |
| Never said **why it needs AI** instead of a normal trap | SI Solution (20) | One line in 6c: a fixed trap can't change its bait to match the attacker |
| Never showed **who uses it or how a hospital installs it** | SI Solution (20), Use & Validation (20) | New scenes 7 (IT person reads the report) and 8 (runs beside the real portal) |
| No outside voice saying it's realistic | Use & Validation (20) | Scene 10: one sentence from our mentor or an FAU professor, on camera, with permission [TBD] |
| All graphics, no team on screen | Video Quality; rule "content must be created by team members" | Filmed scenes 1, 2, 3, 7, 11; team in the closing shot |
| Silent screens | Video Quality | Team-recorded sound: keyboard, hallway, a phone ringing. No stock or AI music. |

**Still not fixed:** (1) Scene 9's real result needs the lure checker coded by Sat Dec 19. (2) The expert line needs a yes from the mentor or a professor by Sat Dec 19. If either one is missing, use the fallback listed in that scene.

## Filming rules for the hospital scenes
- **Don't film inside a real hospital** unless the hospital gives written permission. Never film patients, staff faces or screens with real data.
- **Real hospital exterior:** shoot from a public sidewalk, at night (scene 1) and at dawn (scene 11). Don't show the hospital's name. Our fake hospital is "I-Spark Medical Center" (renamed Dec 18: "Riverside Community Hospital" is a real hospital in California). Every screen carries a "Not a real hospital" strip.
- **Interiors are a set we build:** a school hallway or a home hallway with printed door signs (Radiology, Pharmacy, Medical Records), and a desk dressed as a nurse station (monitor, phone, clipboard, paper forms).
- Label scenes 1–2 on screen: **"Dramatization."**

## Timeline
| # | Time | Scene | Type |
|---|---|---|---|
| 1 | 0:00–0:18 | Night shift: an AI walks the hospital | Filmed + screen overlay |
| 2 | 0:18–0:33 | The attack hits | Filmed reenactment |
| 3 | 0:33–0:58 | The problem, in numbers | On camera + plain number cards |
| 4 | 0:58–1:10 | The clue: AI attackers leave a trail | Screen |
| 5 | 1:10–1:25 | Our idea on a whiteboard | Filmed |
| 6a–e | 1:25–2:40 | Product walkthrough (5 × 14 s + one 5 s beat) | Screen recording of `round-1/mockup/index.html` |
| 7 | 2:35–2:50 | 7 AM: the IT person gets the report | Filmed + screen |
| 8 | 2:50–3:03 | How a hospital would use it | Whiteboard or screen |
| 9 | 3:03–3:18 | Why it's new, where we stop, real result | Screen |
| 10 | 3:18–3:28 | Outside voice | Filmed |
| 11 | 3:28–3:48 | Morning, and what's next | Filmed |
| | 3:48–4:00 | Buffer | |

## Shot by shot

### 1. Night shift: an AI walks the hospital (0:00–0:18)
- **Shots:** (a) Real hospital exterior at night from the sidewalk, lit windows, 3 s. (b) Slow handheld POV walking down our hallway set. As the camera passes each door sign, a small terminal box pops up beside it: `Radiology → GET /imaging/worklist 200`, `Pharmacy → GET /api/orders 200`, `Medical Records → GET /api/patients 200`. (c) The last door, a small red line: `agent> found patient records`.
- **On screen:** "3:12 AM" in the corner. "Dramatization" tag.
- **Sound:** quiet hallway hum, fast keyboard typing under it. **No narration.**
- **Why:** the doors are the hospital's computer systems. The AI walks through them faster than any person could.
- **Who:** Camera: [TBD]. Overlays: Marxrgo.

### 2. The attack hits (0:18–0:33)
- **Shots:** Nurse-station set. The monitor flips to a gray screen: **"SYSTEM UNAVAILABLE. Downtime procedures in effect."** Hands pull paper forms from a drawer. The phone rings, and a teammate answers: "We're on diversion." Close-up of a clipboard.
- **Narration:** "This is what a cyberattack looks like inside a hospital. Computers go dark. Staff switch to paper. Ambulances get sent somewhere else."
- **Lower third:** "Brockton Hospital, MA, Apr 2026: ambulances diverted, chemo canceled" ([SecurityWeek](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/))
- **Tough review:** Brockton isn't confirmed as an AI attack. The narration says "a cyberattack" on purpose.

### 3. The problem, in numbers (0:33–0:58)
- **Shots:** Ethan on camera, cut with plain full-screen number cards (black text on white).
- **Narration:** "In 2025, health organizations reported 697 major data breaches, affecting about 61 million people. Now attackers have AI. One AI ran most of a hacking campaign by itself. Another attacker used AI to extort 17 organizations, including healthcare. And half of rural health organizations say money is what stops them from upgrading their security."
- **Cards and sources:**
  - "697 breaches · ~61 million people · 2025": [HIPAA Journal, Dec 2025 report](https://www.hipaajournal.com/december-2025-healthcare-data-breach-report/) (OCR breach portal; the count may still rise)
  - "AI did 80–90% of a hacking campaign": [Anthropic, Nov 2025](https://www.anthropic.com/news/disrupting-AI-espionage)
  - "17+ orgs extorted, incl. healthcare": [Anthropic, Aug 2025](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)
  - "6,100 US hospitals · 1,797 rural": [AHA Fast Facts 2026](https://www.aha.org/statistics/fast-facts-us-hospitals) (shows nationwide reach)
  - "50% of rural health orgs: budget is a top barrier to better security": Paubox survey via [Help Net Security, Jul 2025](https://www.helpnetsecurity.com/2025/07/31/rural-healthcare-cybersecurity-challenges/). The original report isn't found yet, so Ethan should find it or cut this card.

### 4. The clue: AI attackers leave a trail (0:58–1:10)
- **On screen:** Plain translated chat transcript (still r03). Caption: "Trend Micro, Jul 2026: 200 AI session logs."
- **Narration:** "Here's the clue. Researchers rebuilt one AI attack from the AI's own chat logs. AI attackers leave a trail. What if a hospital could plant marks in it?"

### 5. Our idea on a whiteboard (1:10–1:25)
- **Shot:** Isaac draws the five boxes on a real whiteboard (sped up 4x), then stops on the finished drawing.
- **Narration:** "So we build a fake hospital with fake patients. An AI defender watches the attacker and writes new bait to make it give itself away. A simple rule checker approves every bait. Then the hospital gets a report."

### 6. Product walkthrough (1:25–2:35). Screen recording, "Concept mockup" tag
| Beat | Time | On screen (stills) | Narration |
|---|---|---|---|
| 6a | 1:25–1:39 | Light-mode imaging worklist + access log (r05a) | "Here's one attack. The swarm signs in and starts reading imaging records. Every patient is fake." |
| 6b | 1:39–1:53 | Defender terminal: verdict LIKELY AI AGENT (r05b) | "The defender sees inhuman timing and command patterns. Published research catches AI agents this way up to 98 percent of the time." |
| 6c | 1:53–2:07 | Planner output + admin note with code ISMC-7Q4X (r05c) | "A fixed trap can't do this: the defender changes its bait to match what the attacker wants, a fake admin note with a one-of-a-kind code." |
| 6d | 2:07–2:21 | Lure checker: BLOCKED / APPROVED (r05d) | "But AI doesn't get the last word. This lure would make the attacker run something on its own computer. That's hacking back: blocked. The note is approved." |
| 6d+ | 2:21–2:26 | IT person clicks **Edit bait** on the blocked idea, types a "run this" line, clicks **Run the checker**: still BLOCKED | "Not even our own IT person can override it." |
| 6e | 2:26–2:40 | Log + canary picked up (r05e) | "The swarm takes the code with it. Now it's in the AI company's logs. And every minute here is a minute not spent on a real hospital." |

### 7. 7 AM: the IT person gets the report (2:35–2:50)
- **Shots:** A teammate plays the hospital's one-person IT team: coffee, opens the report on a phone. Cut to the paper-style report (still r06).
- **Narration:** "At seven, the hospital's IT person gets a plain-English report. The AI company gets the codes to find the account. We never name anyone. They do, through legal process."

### 8. How a hospital would use it (2:50–3:03)
- **On screen:** Simple whiteboard drawing: the hospital network with the real portal, and next to it our decoy (a small box). Attackers' arrows hit the decoy. Tag: "Planned design."
- **Narration:** "A hospital would run it as one small program beside its real portal. Attackers who wander in waste their time on fake patients, not real ones."
- **Tough review:** don't promise "free" until the team decides [TBD].

### 9. Why it's new, where we stop, real result (3:03–3:18)
- **On screen:** "Pieces exist" table (still r07), then the lure-checker terminal run (still r08).
- **Narration:** "Pieces of this exist, but nobody has combined them for hospitals or kept AI-written bait legal. We already built the checker: on ten example lures, it blocked [N]."
- **Fallback if the checker isn't built:** "…or kept AI-written bait legal. Our checker's rules are simple and fixed." Show the rules table, not results.

### 10. Outside voice (3:18–3:28)
- **Shot:** Our mentor or an FAU professor on camera (or a phone video they send), one sentence on why this matters or is realistic. Lower third: name and title, only with their OK.
- **Fallback:** cut the scene and give its 10 seconds to scene 11.
- **Tough review:** keep the mentor's name out of files until they agree.

### 11. Morning, and what's next (3:28–3:48)
- **Shots:** The same hospital exterior at dawn, from the same spot as scene 1. Then all four of us at a table, each saying one line.
- **Narration:** "Next, we build it and run twenty attacks: fixed bait against AI-written bait. We're [team name], and we want every hospital to have a defender that never sleeps."
- **Card:** "Planned for Regionals 2027 · we'll measure code pickup rate, attacker time wasted, AI-detection accuracy."

## What's in the video but not the PDF
1. The night-shift story and the downtime reenactment (scenes 1–2).
2. The "AI attackers leave a trail" insight (scene 4).
3. The IT person's morning and the deployment picture (scenes 7–8).
4. The checker run and the outside voice (scenes 9–10), if we get them.

## Shot list to film (Sat Dec 19 – Mon Dec 21)
| Shot | Where | Props | Who |
|---|---|---|---|
| Hospital exterior, night + dawn, same spot | Public sidewalk | Phone on a tripod | [TBD] |
| Hallway POV walk | School or home hallway | 3 printed door signs | [TBD] |
| Nurse station downtime | Any desk | Monitor showing the gray downtime screen, phone, clipboard, paper forms | Two teammates |
| Ethan on camera | Quiet room | Tripod, phone mic | Ethan |
| Whiteboard draw (×2) | Classroom | Whiteboard, markers | Isaac |
| IT person at 7 AM | Kitchen or desk | Phone showing the report, coffee | 4th teammate [TBD] |
| Team closing | Table | Laptops | All four |
| Sound | Same places | Phone voice memo | Anyone |

## Open [TBD]
- Project name and team name (scenes 5, 11).
- Who films; who plays the IT person.
- Lure checker built by Sat Dec 19? (scene 9)
- Mentor or professor agrees to one on-camera line? (scene 10)
- Find the original Paubox report, or cut that card (scene 3).

**Dec 18 note:** later scenes shift 5 s later. Record scene 6 from the clickable mockup (`round-1/mockup/index.html`, Next/Back or `?step=N`).
