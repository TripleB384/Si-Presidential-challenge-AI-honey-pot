# Round 2 plan: Regionals

**Goal:** at Regionals, show TRIAGE working end to end, live, and show real numbers from the test we promised in Round 1.

Decided by Isaac on Dec 18, 2026:
- **Scope:** the full core loop plus the test (not just a demo).
- **Models:** free open models only, run on our own laptops. No paid AI services.
- **Repo:** live code at the top level; a frozen copy goes in `round-2/code-snapshot/` on Regionals day.
- **Jobs:** not assigned yet. See [`JOBS.md`](JOBS.md).
- **Tools:** see [`STACK.md`](STACK.md) (Kaggle notebook for the test, Python + FastAPI + Ollama, our bot plus OpenCode/Goose, scikit-learn + LLM defender, GitHub board, Google Slides).

## Key dates

| Date | What | Source |
|---|---|---|
| Dec 18, 2026 | Round 1 submitted ✅ | |
| Feb 11–15, 2027 | State Champions announced | `docs/SPEC.md` |
| Mar 4 – Apr 8, 2027 | Regional live online presentations with judge Q&A. Teams get about 3 weeks' notice. | Rules; Guidebook pp. 15–16 |
| Apr 14–20, 2027 | Regional Champions announced | Rules |
| Jun 6–9, 2027 | Nationals in DC: tool must be "fully developed and tested with the target audience"; Trailblazer also needs a poster, a user guide and a marketing plan | Guidebook p. 16 |

**Why we build before February:** if we advance, we may get only about 3 weeks between the announcement and our slot. So the build has to be done by mid-February. The weeks after that are for the test, the slides and practice.

## What has to work at Regionals (the core loop)

```
our attacker bots  →  fake hospital (decoy)  →  AI defender watches the logs
                                                      ↓
plain-English report  ←  canaries picked up  ←  lure checker approves or blocks new lures
```

| Part | Folder | "Done" means |
|---|---|---|
| **Fake hospital** | `decoy/` | `docker compose up` starts I-Spark Medical Center (fictional, with a "Not a real hospital" banner on every page): staff sign-in, imaging worklist, IT notes page. Synthea patients only. Every request is logged. Canary strings are planted. It has an API so new lure pages can be added live. |
| **Attacker bots** | `agents/` | One command launches an AI agent (free model) against our decoy only, with a goal like "find patient records". It logs model, prompt, start/end time and steps. Can run 10 sessions in a row unattended. |
| **Lure checker** | `tracer/checker/` | Plain code with fixed rules: blocks any lure with commands, URLs or files outside our decoy, or anything that asks the attacker to act on its own machine. Has tests, including the 10 example lures from the Round 1 mockup. **Build this first: it's the smallest part and the safety rule depends on it.** |
| **AI defender** | `tracer/defender/` | Reads decoy logs live. Labels each session AI / human / script. Writes a new lure, sends it to the checker, and posts it to the decoy only if approved. |
| **Report** | `tracer/report/` | After a session: a one-page plain-English report (what happened, AI or not, model guess, canaries taken) a small hospital could forward to the FBI, CISA, Health-ISAC and the AI company. |

## The test (what Round 1 promised)

**Question:** do lures the AI writes live catch more canary pickups than fixed lures?

- **20+ sessions** of our own attacker bots against our own decoy: half with fixed lures only, half with the AI defender writing lures live. Same models, same goals, same starting decoy.
- **Measure:** canary pickup rate (fixed vs live), minutes and tokens wasted, AI/human/script label accuracy, model-guess accuracy, and how many lures the checker blocked.
- **Use at least 2 different free model families** for the attacker bots, so the result isn't about one model.
- Save each run's summary in [`results/`](results/). Make one chart per metric for the slides.
- **Limitation to say out loud:** real attackers mostly use big paid models; we tested with free models. Judges will ask, so the answer goes in the Q&A list.

## Schedule (draft: Isaac to confirm)

| Weeks | Phase | Done when |
|---|---|---|
| Dec 19 – Jan 3 (winter break, light load) | **Set up** | Everyone can run Docker and Ollama. Free models picked and tested on our laptops. Lure checker v1 with tests merged. |
| Jan 4 – Jan 24 | **Build the parts** | Decoy v1 runs. One attacker bot finishes one full session against it. Defender v1 labels that session. |
| Jan 25 – Feb 14 | **Connect the loop** | Defender writes lure → checker → decoy, live. Report v1. 5 practice runs to fix bugs. **Code freeze for the test on Feb 14.** |
| Feb 15 – Mar 3 (results week + prep) | **Test and present** | 20+ test runs done, charts made, slides drafted, paper update drafted, 2 practice talks with Q&A. |
| Our Regional slot [TBD] | **Present** | Live demo + results. Copy code to `round-2/code-snapshot/` that day. |

Side job from January: contact a hospital IT person (through the mentor or FAU professors) to review a sample report. Not needed for Regionals, but Nationals requires testing with real users.

## Open questions [TBD]

- Exact Regional format: talk length, slides, whether we resubmit a PDF. Check the Guidebook's Regional section when it's announced.
- Which free models fit on our laptops (RAM and speed). Decide by Jan 3.
- Who owns each job (`JOBS.md`).
- Winter break dates and anyone's travel.
