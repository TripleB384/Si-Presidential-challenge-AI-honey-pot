# Round 1 plan: AI-run honeypot for hospitals (locked Dec 17, 2026)

**Project.** An AI defender runs a fake hospital system. It watches AI attack swarms live, writes new lures to make them give themselves away, and hands a small hospital a report that the FBI, CISA, Health-ISAC and the AI company can act on. Everything is passive and stays inside our decoy.

**Why hospitals (decided Dec 17 on the sector card):** no AI-run honeypot aimed at AI agents found for healthcare; a real case (Anthropic, Aug 2025: Claude Code used to extort at least 17 organizations including healthcare and emergency services, ransoms sometimes over $500,000); easiest build; fake patients are free (Synthea). Evidence and sources: `sector-check-hospitals-vs-grid-2026-12-17.md`. Legal line: `ai-swarm-honeypot-review-2026-12-17.md`, section 2.

**Round 1 = PDF proposal (≤10 pages) + feasibility video (≤4:00), due Wed Dec 23, 5 PM ET. Our target: submit by 12 PM ET.**

## The four parts

| Part | What | Owner |
|---|---|---|
| **Decoy** (`decoy/`) | Fake "Riverside Community Hospital": patient-portal login, staff portal, fake imaging (DICOM) list, "IT admin notes" page. Filled with Synthea synthetic patients. Logs every request. Tarpit delays. Docker only | Marxrgo |
| **Swarm** (`agents/`) | AI attack agents **we** launch against our own decoy. Local open-weight models first (free). Hosted only if the team agrees on a budget | Isaac |
| **AI defender** (`tracer/`) | Watches each session live: AI / human / script label, model-family guess, what the swarm is hunting. Writes new lures with fresh canaries tuned to that hunt | Isaac |
| **Lure checker** (`tracer/`) | Plain code, no AI. Blocks any lure that asks the agent to run commands, open URLs or read files outside our decoy, or asks about its own host (IP, hostname, keys, system prompt). AI suggests, code has the final say | Isaac (Marxrgo reviews) |

Output per session: one-page plain-English report (what they wanted, how long they were stuck, model guess, canary IDs to send the AI company, IOCs for CISA / Health-ISAC / FBI IC3).

## The experiment (Use & Validation, 20 pts)
Main question: **do lures written live by the AI defender get more canary pickups than fixed lures?**
- 20+ swarm runs: half against fixed lures, half with the AI defender on.
- Also report: minutes and tokens wasted, AI-vs-human accuracy (teammates do the "human" sessions), model-guess accuracy, lures blocked by the checker.
- Small sample: say so plainly. Freeze numbers Sunday night.

## Days

| Day | Marxrgo | Isaac | Ethan | All / 4th teammate |
|---|---|---|---|---|
| **Thu 17** | Docker + web stack picked; generate Synthea patients | Pick local models for the swarm; send legal line to mentor + FAU profs | Novelty table (water review §1 + sector check) | Read this plan |
| **Fri 18** | Decoy v0: portal login + patient pages + logging | Swarm runs end-to-end against v0 | National case: Anthropic Aug 2025, HHS OCR breach portal numbers [TBD] | **Check registration title before 5 PM ET [TBD]** |
| **Sat 19** | Imaging list, IT notes page, tarpit | AI defender v0 + lure checker; first 10 runs | PDF outline + Safety section | "Human" sessions |
| **Sun 20** | Bug fixes | 20+ runs (fixed vs adaptive), scores, report generator. **Freeze numbers** | Full PDF draft | Video script |
| **Mon 21** | Screen-record demo | Check every number in the PDF | Process & Learning (energy → water → hospitals story), AI-use disclosure | **Record video, real voices** |
| **Tue 22** | Help edit | Final AI-claims review | Final PDF + references | Edit video ≤4:00 |
| **Wed 23** | — | — | — | **Submit by 12 PM ET** |

**Cut list if behind:** hosted models → local only; imaging list → portal only; model-family guess → AI-vs-human only. Never cut the lure checker, the safety section, or the novelty table.

## Safety rules (Safety, 10 pts)
- Synthetic patients only. No real patient data, ever.
- Decoy runs only on our machines/cloud in Docker; no public exposure in Round 1.
- Only agents we launch ourselves attack it. Never point them at anything we don't own.
- No lure may make the swarm act on its own computer. The lure checker enforces this and the demo shows it blocking one.
- Mentor + FAU professors confirm the legal line before Round 2 goes public.

## Round 2 (regionals, Mar–Apr 2027)
Public decoy with mentor sign-off; feedback from a real small/rural hospital or Health-ISAC [TBD contact]; test the canary-to-AI-company handoff with a real vendor; agents told to hide.

## Open [TBD]
- Does registration lock the project title?
- HHS OCR breach numbers for 2025–26 (Ethan).
- Synthea license check before committing generated data.
- API budget (default: local free models only).
