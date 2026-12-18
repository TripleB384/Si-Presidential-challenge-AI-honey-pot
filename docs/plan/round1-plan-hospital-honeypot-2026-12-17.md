# Round 1 plan: TRIAGE, an AI-run honeypot for hospitals (concept only, updated Dec 17, 2026)

**Project.** TRIAGE (Trap, Reveal, Identify, Attribute, Guard, Escalate). An AI defender runs a fake hospital system. It watches AI attack swarms live, writes new lures to make them give themselves away, and hands a small hospital a report that the FBI, CISA, Health-ISAC and the AI company can act on. Everything is passive and stays inside our decoy.

**Round 1 scope (Isaac, Dec 17): proof of concept only. No prototype.** The PDF and video *explain and show* how it works. The rules allow this: Round 1 is a proposal + a video showing "feasibility and potential" (Guidebook p.7, p.16); "fully developed and tested" is only required at Nationals (p.16). Building starts after Dec 23 and must show progress at Regionals (Mar 4 – Apr 8, 2027).

**Due Wed Dec 23, 5 PM ET. Our target: submit by 12 PM ET.**

Background: novelty + legal line in `ai-swarm-honeypot-review-2026-12-17.md`; why hospitals + the AI-run design in `sector-check-hospitals-vs-grid-2026-12-17.md`.

## Risk to manage: points that usually need evidence
Judges use the same rubric in Round 1. (Checked Dec 17: the Use & Validation descriptor asks for concepts that are "sound, well-reasoned, and justified" with "relevant and realistic" methods, not test results, so concept-only fits. See `../round1-submission-checklist.md`.) Without a prototype we must still earn:
- **Use & Validation of SI Concepts (20):** we answer with (a) published results that prove each piece works (table below), (b) a clear test plan with the exact numbers we will report at Regionals, and (c) our own hand-worked example of one attack session.
- **Video (10):** the rules say "a video demonstration of the technology solution" [Challenge page]. We show a **clickable mockup** of the defender dashboard and an **animated walkthrough** of one attack, labelled honestly as a concept, not a working tool.
- Never call it built or tested. "Students must not fabricate data" [Rules]. Every number we show is either cited from a paper or labelled as a planned target.

### Evidence that each piece is feasible (cite in the PDF)
| Piece of our design | Already shown to work by | Result to cite |
|---|---|---|
| Spot an AI agent and guess its model from its commands | Trace, arXiv 2605.01186 | 98% in lab, 78% on a blind test |
| Traps that make agents reveal model and harness | Say Shibboleth, arXiv 2611.12386 | ~90% model, 92% harness |
| Canaries the AI company can match to an account | Who Owns This Agent?, arXiv 2605.16035 | Vendor-log matching protocol, tested on CTF tasks |
| An LLM defender that wastes an LLM attacker's resources | arXiv 2610.27739 | Attacker spent more energy in 41 of 48 setups |
| LLM-run honeypots fool attackers | Cisco Talos (Apr 2026); SoK arXiv 2510.25939 | Working prototypes, survey |
| AI swarms really attack healthcare | Anthropic, Aug 2025 | Claude Code used against 17+ orgs incl. healthcare |
| Hospital decoys draw real attacks | DICOMHawk, arXiv 2607.15754 | 67 medical-related attacks captured |

**What is new (ours):** putting these together in one AI-run defender for hospitals, plus the plain-code **lure checker** that keeps AI-written lures legal. Nobody we found has done either.

## What goes in the PDF (≤10 pages + title) — Ethan leads
| Section | Content | Pages |
|---|---|---|
| Summary | Problem, idea, why it's new, in one page | 1 |
| Objective | AI swarms vs small hospitals; Anthropic Aug 2025 case; HHS OCR breach numbers [TBD] | 1 |
| Solution | System diagram (decoy → AI defender → lure checker → report); one attack walked step by step | 2.5 |
| Safety | Legal line table; lure checker rules; synthetic patients only | 1 |
| Research Supporting the Novel Approach | Novelty table (Decoy, Trace, Shibboleth, Who Owns, Talos, 2610.27739, DICOMHawk) and our gap | 1.5 |
| Use & Validation | Feasibility evidence table above + Round 2 test plan with target metrics + our hand-worked example | 1.5 |
| Learning Achievements | Energy → water → hospitals pivot story, what failed and why | 0.75 |
| Next Steps | Build timeline to Regionals and Nationals; partner hospital / Health-ISAC [TBD] | 0.75 |
| References & AI-use disclosure | Every source; every AI tool and how we checked it | — |

## What goes in the video (≤4:00) — all, real voices
1. **0:00–0:30** The threat: AI did 80–90% of a real hacking campaign (Anthropic, Nov 2025); AI used to extort healthcare orgs (Aug 2025).
2. **0:30–1:00** The idea in one picture: fake hospital + AI defender + lure checker + report.
3. **1:00–2:45** Animated walkthrough of one attack on the clickable mockup: swarm logs in → defender spots it's an AI → writes a new lure → checker blocks a lure that would cross the line, approves a safe one → swarm grabs a canary → report shows model guess and canary IDs for the AI company and FBI.
4. **2:45–3:20** Why it's new + safety rules.
5. **3:20–3:50** Plan: build and test for Regionals; target numbers.

## Round 2 test plan (goes in the PDF as "what we will measure")
- 20+ swarm runs against our own decoy: half fixed lures, half AI-written lures.
- Metrics: canary pickup rate (adaptive vs fixed), minutes/tokens wasted, AI-vs-human accuracy, model-guess accuracy, lures blocked by the checker.
- Synthetic patients (Synthea), Docker only, only agents we launch.

## Owners and days
| Day | Marxrgo | Isaac | Ethan | All / 4th teammate |
|---|---|---|---|---|
| **Thu 17** | Sketch the system diagram | Send legal line to mentor + FAU profs; write the AI defender + lure-checker design (how it decides, what it blocks) | Novelty table | Read this plan |
| **Fri 18** | Clickable dashboard mockup (Figma, Canva or plain HTML) | Write the hand-worked attack example | Objective section + HHS numbers | **Check registration title before 5 PM ET [TBD]** |
| **Sat 19** | Mockup screens for each walkthrough step | Lure-checker rules table; Round 2 test plan | Solution + Safety sections | Video script |
| **Sun 20** | Animate the walkthrough | Check every claim against its source | Full PDF draft | Review draft |
| **Mon 21** | Screen-record mockup | Final AI-claims check | Process & Learning, AI-use disclosure | **Record voices** |
| **Tue 22** | Help edit | Review | Final PDF + references | Edit video ≤4:00 |
| **Wed 23** | — | — | — | **Submit by 12 PM ET** |

## Optional (only if someone has a spare afternoon)
The lure checker is plain code with fixed rules, so a tiny working version is a few hours of Python. Running it on 10 example lures and showing which it blocks would give the video one real result instead of zero, which helps Use & Validation. Skip it if time is short.

## Open [TBD]
- Does registration lock the project title?
- HHS OCR breach numbers for 2025–26 (Ethan).
- Partner hospital or Health-ISAC contact for Round 2.
