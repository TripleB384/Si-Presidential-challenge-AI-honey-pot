# TRIAGE: an AI-run honeypot for hospitals

**TRIAGE = Trap, Reveal, Identify, Attribute, Guard, Escalate.** An AI defender runs a fake hospital system. It watches AI attack swarms live, writes new lures to make them give themselves away, and gives a small hospital a plain-English report that the FBI, CISA, Health-ISAC and the AI company can act on. Everything is passive and stays inside our own decoy.

Our team's entry for the **Presidential SI Challenge 2026–27** (High School, Trailblazer track). Nova High School.

## Where we are

| Round | Status | Folder |
|---|---|---|
| **Round 1**: proposal PDF + video | ✅ Submitted Dec 18, 2026. Frozen, don't edit. | [`round-1/`](round-1/) |
| **Round 2**: Regionals (live online talk + judge Q&A, Mar 4 – Apr 8, 2027) | 🔨 Building now. State Champions announced Feb 11–15. | [`round-2/`](round-2/) |
| Round 3: Nationals (Washington DC, Jun 6–9, 2027) | Not started | (made when we get there) |

**New here? Read [`round-2/PLAN.md`](round-2/PLAN.md) first, then [`round-2/JOBS.md`](round-2/JOBS.md).**

## Find stuff fast

| I want… | Go to |
|---|---|
| The rules, deadlines and rubric | [`docs/SPEC.md`](docs/SPEC.md) |
| What we actually submitted in Round 1 | [`round-1/submitted/`](round-1/submitted/) |
| The Round 2 plan, schedule and test | [`round-2/PLAN.md`](round-2/PLAN.md) |
| Who does what | [`round-2/JOBS.md`](round-2/JOBS.md) |
| Which tools we use | [`round-2/STACK.md`](round-2/STACK.md) (project) and [`round-2/TEAM-TOOLS.md`](round-2/TEAM-TOOLS.md) (what each teammate sets up) |
| Sources and citations for the paper | [`docs/research/`](docs/research/) |
| The safety and legal line | [Safety rules](#safety-rules-short-version) below, full version in [`round-1/plan/ai-swarm-honeypot-review-2026-12-17.md`](round-1/plan/ai-swarm-honeypot-review-2026-12-17.md) §2 |
| The Round 1 video, storyboard and stills | [`round-1/video/`](round-1/video/) |
| The clickable Round 1 mockup | [`round-1/mockup/`](round-1/mockup/) |

## How the repo is laid out

```
README.md            ← you are here
CONTRIBUTING.md      how we use branches and pull requests
docs/                shared by every round: rules (SPEC.md) and research
decoy/               LIVE CODE: the fake hospital            (grows every round)
agents/              LIVE CODE: our own attacker bots        (grows every round)
tracer/              LIVE CODE: AI defender + lure checker + report (grows every round)
round-1/             FROZEN: everything from Round 1
  submitted/           the exact PDFs we turned in + video link
  plan/                Round 1 plans, novelty and legal review, checklist
  paper/  video/  mockup/
  code-snapshot/       copy of the code folders on the day we submitted
round-2/             Regionals: PLAN.md, JOBS.md, presentation, results
  code-snapshot/       filled the day we present at Regionals
```

**Two copies of the code, on purpose.** Work on the live code in `decoy/`, `agents/` and `tracer/` at the top. When a round is submitted, we copy those three folders into that round's `code-snapshot/` and never touch the copy again. That way judges (and we) can see exactly what existed at each round. Never edit a `code-snapshot/` folder.

## Safety rules (short version)

- Synthetic patients only. No real patient data, ever.
- The decoy runs only on our own machines, in Docker. Only agents we launch ourselves attack it.
- Nothing we build runs on, scans, or reaches into an attacker's computer. Every AI-written lure passes the plain-code lure checker first.
- Free open models only (decided Dec 18). No paid AI services.

## How we work

Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first push. `main` is always clean; one short branch per task; open a small pull request.

## Earlier work

Earlier ideas and the retired Neighborhood Energy Agent live in the old repo, [`TripleB384/Si-Presidential-challenge-`](https://github.com/TripleB384/Si-Presidential-challenge-) (`archive/`). They are evidence for the "Process & Learning" section.

## AI use

We use AI tools (including Claude and Claude Code) to help write code and documents. Every tool is listed in the PDF with how we checked its output, as the rules require.
