# PDF outline for the writers (Round 1)

**Who writes:** Ethan leads; everyone writes their own Learning Achievements paragraph. This is a map, not the paper: write it in your own words. The rules say content must be created by team members, and every AI tool used must be disclosed.

**Limits:** ≤10 pages + title page, 12-pt font or larger, ≤30 MB, one PDF. Sections must be in this order (Guidebook pp. 19–20). Full rules: `round-1/plan/round1-submission-checklist.md`.
**Sources:** `docs/research/sources-by-section.md` (findings + status), `docs/research/references.md` (citations R1–R44), `docs/research/datasets.md`.
**Design:** `round-1/plan/round1-plan-hospital-honeypot-2026-12-17.md`, `round-1/plan/ai-swarm-honeypot-review-2026-12-17.md` (legal line, §2), `round-1/plan/sector-check-hospitals-vs-grid-2026-12-17.md` (AI-run design, lure checker).

**Golden rule:** Round 1 is a concept. Never say we built or tested it. Every number is either cited (with page) or clearly labelled as a planned Round 2 target.

---

## Title page (doesn't count toward 10)
- Project title: **TRIAGE: [subtitle TBD, e.g. "An AI-run honeypot that traps and traces AI attack swarms targeting U.S. hospitals"]**. TRIAGE = Trap, Reveal, Identify, Attribute, Guard, Escalate
- Each student: name, school or homeschool, grade. Team Leader: school or community group.
- Video link that opens **without a password** (test it logged out).

## 1. Summary (1 page max) — ~1 page
Guidebook asks: goal and why it matters; who's affected; how SI helps; specific SI methods/tools; how it's a novel approach to a national challenge; how the SI would be used; what we learned about responsible SI use.
- Hook number: R1 (mortality +34–38%) or R3 (healthcare #1 target)
- One sentence on the idea, one on the novelty combination, one on the lure checker (responsible AI)

## 2. The Objective — ~1 page
Asks: motivation; who's impacted and could benefit; evidence the need is real.
- National harm: R1, R2, R3, R4
- AI attackers are real: R9 (healthcare case), R10, R7, R8, R11
- Small/rural hospitals can't keep up: R5, R6, R14
- Who benefits: small and rural hospitals; also FBI/CISA/Health-ISAC and AI companies (evidence)

## 3. The Solution — ~2.5 pages
Asks: why it's the best solution; what's been tried and why it fell short; why it's novel; which SI tools/methods; how SI makes it better; how SI will be used; what's creative.
- **System diagram:** fake hospital (Synthea patients) → AI defender (spots AI vs human, guesses model family, writes lures) → **lure checker** (plain code, final say) → report (FBI IC3, CISA, Health-ISAC, AI vendor)
- **One attack, step by step** (same story as the video walkthrough)
- **Curiosity lures, not obedience:** R37 shows 2026 models follow injected text only 1.4–5.7% of the time, so we use fake credentials, fake records, dead ends, canary strings
- What's been tried: firewalls/SOCs that small hospitals can't staff (R5, R6); generic AI honeypots (R25, R23); none for hospitals
- What honeypot tracing can and can't do: it never names a person by itself; it hands the AI vendor canaries to match to an account (R22) and gives the FBI clean evidence

## 4. Safety — ~1 page
Asks: users' physical/emotional safety and data security.
- Legal line table (review doc §2): passive only, own sandbox; no beacons on attacker machines, no injections that act on their host, no scanning back, no pulling attacker keys (contrast R16 Mantis, R19 AgentTrap, R45 ArtexPot). Sources R39–R42
- Lure checker rules (what it blocks)
- Synthetic patients only (R43, R44); never connected to a real hospital
- False positives: allow-list the hospital's own AI tools (gap 6)
- Mentor + FAU professors review before anything goes public

## 5. Research Supporting the Novel Approach — ~1.5 pages
Asks: existing tools for similar problems; evidence our method is original.
- Table of closest work: R15 CHeaT, R16 Mantis, R17 patent, R18, R19, R20–R26, R45 ArtexPot, R46 DECEIVE
- Columns: what it does / what it doesn't do vs ours
- End with the combination claim (sources-by-section §2, top)
- Be honest: "every piece exists; the combination for hospitals does not"

## 6. Use & Validation evidence (inside Solution or its own heading) — ~1.5 pages
Rubric: "SI concepts are sound, well-reasoned, and justified; methods and tools relevant and realistic."
- Feasibility table: one row per piece, (a)–(f), from sources-by-section §3
- Limitations named: R31 Rouxii (97% detection by deception-aware agents), R33 (fingerprinting drops to ~74% in the wild)
- Round 2 test plan with target metrics (plan doc)

## 7. Learning Achievements — ~0.75 page
Asks: **each member's** role and what they learned; challenges and how we handled them; how the Team Leader helped; **how we tested SI outputs and how accurate they were**; research done.
- One short paragraph per student (all 4) [each teammate writes their own]
- Pivot story: malware idea → energy agent → water honeypot → hospitals, and why each failed novelty (old repo `archive/`)
- How we checked AI output: arXiv ID checks, opening sources, numbers that conflicted (IC3 460 vs 278) and how we resolved it

## 8. Next Steps — ~0.75 page
Asks: 3 more weeks; changes if we reach Regionals; what's needed for a deployable tool; what work shows full viability.
- Build the decoy + AI defender + lure checker (Docker, synthetic data)
- Run 20+ attacker-agent sessions: adaptive vs fixed lures
- Gaps 1–9 from sources-by-section §5 become tests
- Partner hospital or Health-ISAC feedback [TBD contact]; ask one AI vendor about canary matching

## 9. References and Acknowledgements
- All of `references.md`, one citation style
- **AI-use disclosure table** (bottom of references.md): every tool, what for, how checked
- Thanks: mentor, FAU professors, Team Leader [names: team decides; don't put private contact details in the repo]

---

## Before submitting: check against the SPEC
| Check | Done |
|---|---|
| ≤10 pages + title, 12-pt, ≤30 MB, sections in order | ☐ |
| Every number has a source + page; IC3 and HHS numbers from the primary source | ☐ |
| PDF and video use the same numbers | ☐ |
| Each of the 4 students has a role + learning paragraph | ☐ |
| AI tools disclosed with how we checked them | ☐ |
| Nothing claims the tool is built or tested | ☐ |
| Video link works without a password | ☐ |
