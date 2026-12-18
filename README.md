# TRIAGE: an AI-run honeypot for hospitals

**TRIAGE = Trap, Reveal, Identify, Attribute, Guard, Escalate.** Trap AI attack swarms in a fake hospital, Reveal what they want with lures, Identify that it's an AI and which model family, Attribute it with canaries the AI company can match to an account, Guard with a plain-code lure checker (no hack-back), Escalate a report to the FBI, CISA, Health-ISAC and the AI company.

Our team's entry for the **Presidential SI Challenge 2026–27** (High School, Trailblazer track).

An AI defender runs a fake hospital system. It watches AI attack swarms live, writes new lures to make them give themselves away, and gives a small hospital a plain-English report that the FBI, CISA, Health-ISAC and the AI company can act on. Everything is passive and stays inside our own decoy.

**Submission: Dec 23, 2026, 5:00 PM ET (our target: 12 PM ET).** Round 1 is a proof of concept (PDF + video, no prototype). Plan: [docs/plan/round1-plan-hospital-honeypot-2026-12-17.md](docs/plan/round1-plan-hospital-honeypot-2026-12-17.md). Rules and rubric: [docs/SPEC.md](docs/SPEC.md).

## Where things go

| Folder | What goes in it | Owner |
|---|---|---|
| [`docs/`](docs/) | Rules and rubric (`SPEC.md`), plan and reviews (`plan/`) | Ethan |
| [`decoy/`](decoy/) | The fake hospital (patient portal, imaging list, Synthea patients), in Docker | Marxrgo |
| [`agents/`](agents/) | The attacker swarm we run against our own decoy | Isaac |
| [`tracer/`](tracer/) | The AI defender (watches live, writes lures), the plain-code lure checker, and the report | Isaac |
| [`paper/`](paper/) | PDF draft, final PDF, video script | Ethan |

## Safety rules (short version)

- Synthetic patients only. No real patient data, ever.
- The decoy runs only on our own machines, in Docker. Only agents we launch ourselves attack it.
- Nothing we build runs on, scans, or reaches into an attacker's computer. Every AI-written lure passes the plain-code lure checker first.
- Full legal line: [docs/plan/ai-swarm-honeypot-review-2026-12-17.md](docs/plan/ai-swarm-honeypot-review-2026-12-17.md), section 2.

## How we work

Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first push. `main` is always clean; one short branch per task; open a small pull request.

## Earlier work

Earlier ideas and the retired Neighborhood Energy Agent live in the old repo, [`TripleB384/Si-Presidential-challenge-`](https://github.com/TripleB384/Si-Presidential-challenge-) (`archive/`). They are evidence for the PDF's "Process & Learning" section.

## AI use

We use AI tools (including Claude and Claude Code) to help write code and documents. Every tool is listed in the PDF with how we checked its output, as the rules require.
