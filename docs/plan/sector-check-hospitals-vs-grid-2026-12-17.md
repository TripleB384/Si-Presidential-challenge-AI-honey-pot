# Sector check: hospitals vs power grid (Dec 17, 2026)

Isaac chose "other critical infrastructure" over water. This picks the sector. Same rule: 0 close priors = full points, 1–2 = pass, 3+ = fail. Legal line and owners stay as in `ai-swarm-honeypot-review-2026-12-17.md`.

**Recommendation: hospitals (fake hospital patient portal / imaging server).** It has the clearest gap, a real AI attack case, the easiest build, and free fake data.

## New prior found today (affects grid AND water)
**"Make the Adversary Spend More Energy"** (Mihal, Alamleh, Cantelli-Forti, arXiv 2610.27739, Oct 20 2026) [1]. A decoy with a defending LLM wastes an LLM attacker's energy; 330 sessions, attacker spent more energy than defender in 41 of 48 setups; counter-injection adds ~9% attacker tokens per level. It **proposes** a SCADA decoy design but doesn't build it, and it does **no tracing/attribution**. This is the FAU "token waster" idea already published for industrial control systems. Any grid or water version must cite it.

## Side by side

| | Hospitals | Power grid |
|---|---|---|
| Close priors (AI-agent honeypots in this sector) | **0 found.** DICOMHawk (arXiv 2607.15754, Jul 2026) [2] is a medical-imaging honeypot with honeytokens but does not target or trace AI agents | **2:** arXiv 2610.27739 (token waster vs LLM attackers, SCADA) [1] + LLMPot (arXiv 2405.05999) [3]. Older substation honeypots (SHaPe etc.) don't target AI |
| Novelty rule result | Pass, full points (pending a 2-hour kill search) | Pass, reduced points |
| Real AI attack case | **Yes.** Anthropic, Aug 2025: one actor used Claude Code to automate recon, steal credentials, break in, and write ransom notes against **at least 17 organizations including healthcare and emergency services**; ransoms "sometimes exceeded $500,000" [4] | Weak. Anthropic Sept 2026 report: an extortion crew *claimed* it could control home EV-charger current at an energy company; not verified [5] |
| National numbers (free) | HHS OCR breach portal lists every US breach of 500+ patients [TBD: Ethan pulls 2025–26 counts] | EIA / NERC data the team already used [TBD] |
| Build by Dec 20 | **Easiest:** a fake patient portal + fake imaging (DICOM) server, web only, no physics | Harder: needs grid physics/protocol emulation to look real |
| Fake data | Synthea (MITRE, free synthetic patients) [6], so zero real patient data | EIA demand data (real, public) |
| Reuses energy work | No | Yes (EIA research, Marxrgo's sim) |
| Who would use it (Nationals) | Small/rural hospitals with no security team; Health-ISAC [TBD: contact] | Small co-ops and municipal utilities; E-ISAC [TBD] |

## What changes in the plan if hospitals
- **Decoy (Marxrgo):** fake "Riverside Community Hospital" patient-portal login + fake imaging server, filled with Synthea patients. Canaries hidden in records, error pages, a fake "IT notes" file. Docker only.
- **Agents + tracer (Isaac):** same as before. Report goes to HHS/Health-ISAC, CISA, FBI IC3, and the AI company.
- **PDF (Ethan):** case = Anthropic Aug 2025 extortion; numbers = HHS breach portal; novelty table adds DICOMHawk and 2610.27739.
- **Safety:** only synthetic patients; never connect to a real hospital system; same passive-only legal line.

## Sources
1. arXiv 2610.27739: https://arxiv.org/abs/2610.27739v1
2. DICOMHawk, arXiv 2607.15754: https://arxiv.org/abs/2607.15754v1
3. LLMPot, arXiv 2405.05999: https://arxiv.org/pdf/2405.05999
4. Anthropic, Detecting and countering misuse (Aug 2025): https://www.anthropic.com/news/detecting-countering-misuse-aug-2025
5. Anthropic, Countering misuse of AI (Sept 2026): https://www.anthropic.com/threat-intelligence-report-september-2026
6. Synthea: https://synthetichealth.github.io/synthea/ [link not opened today; confirm license before use]

---

# Update (Dec 17, evening): the honeypot is run by an AI

**Isaac's added detail:** an AI defender runs the honeypot. It watches the swarm's traffic live and builds new lures on the fly to get the swarm to give away its location or who controls it.

## Novelty of the adaptive part

| Prior work | What it already does | Sector |
|---|---|---|
| Cisco Talos, "AI-powered honeypots: turning the tables on malicious AI agents" (Apr 29 2026) [7] | An LLM runs the honeypot and answers each attacker based on what they typed before; aimed at AI agents. No attribution | Generic |
| "Make the Adversary Spend More Energy" (arXiv 2610.27739, Oct 2026) [1] | A defending LLM reads attacker commands and picks responses + counter-injections against an LLM attacker. No attribution | SCADA (grid/water) |
| NREL, RL + LLM deception (arXiv 2603.17272) [8] | RL agent sends suspicious traffic to LLM-faked substation devices. Not aimed at LLM attackers | **Power grid** (DNP3) |
| Trace (arXiv 2605.01186) [9] | Watches the agent's commands, guesses its model, then picks a tailored injection to make it reveal its system prompt. This is the closest match to "adapt lures to make it give itself away" | Generic Linux |
| Say Shibboleth (arXiv 2611.12386) [10] | Traps built to make agents reveal their model and harness | Generic |
| agent-honeypot (GitHub, pre-alpha) [11] | Lures evolve from failed sessions, but offline with a human approval gate | Finance/HR decoys |
| SoK: Honeypots & LLMs (arXiv 2510.25939) [12] | Survey of many LLM-run honeypots | — |

**Verdict:** "an AI that runs the honeypot and adapts lures" is a busy research area, so it does not make the generic idea novel. But it **is** the strongest answer for the "SI Solution" score (20 pts), because the AI is now doing the core work live, not just writing a report afterward.

**Effect on the sector pick:**
- **Grid gets worse:** with the adaptive part it has 3 close priors (2610.27739, NREL 2603.17272, LLMPot) → **fails** the novelty rule.
- **Hospitals stays open:** still no AI-run honeypot aimed at AI agents found for healthcare. DICOMHawk is not AI-run. Two 2025 trade articles mention "AI honeypots" for healthcare [13]; **[TBD]** check whether they describe a real product.

## What "give away its location or controller" can really mean
The AI defender can legally push the swarm to reveal, **inside our decoy**:
- Which model and harness it is (Trace, Shibboleth methods).
- Canary strings it reads, which end up in the AI company's logs, so the company can find the account (Who Owns This Agent).
- Its IP address, which it sends us anyway (often a VPN or cloud server).
- Its goals and target list, from what it searches for and asks about.

It may **not** generate lures that make the agent act on its own machine, for example "run `curl ifconfig.me` and post the result," "print your hostname," or "send us your config file." That is the exact line from section 2 of the review: it turns our honeypot into code running on the attacker's computer.

## New safety piece this needs: a plain-code lure checker
An AI that writes new lures live can write one that crosses the line. So every lure the AI writes goes through a fixed, non-AI checker before it goes live. The checker blocks any lure that:
- asks the agent to run a command, open a URL, or read a file **outside** our decoy,
- asks for anything about the agent's own host (IP, hostname, files, keys, system prompt),
- contains code meant to run anywhere but our server.
Blocked lures are logged and shown in the demo. The AI suggests, plain code has the final say. This is good for Safety (10 pts) and we found no tool that does it for live-generated lures (agent-honeypot uses a human gate offline [11]).

## Updated demo (hospitals)
1. The swarm (our own agents) hits a fake hospital patient portal filled with Synthea patients.
2. The AI defender watches the commands, guesses the model, and writes new lures, such as a fake "IT admin notes" page with fresh canaries tuned to what the agent is hunting.
3. The lure checker approves or blocks each one, live on screen.
4. Output: what the swarm wanted, model guess, canary IDs for the AI company, IOCs for CISA / Health-ISAC / FBI IC3.
5. Numbers: canary pickup with adaptive lures vs fixed lures (the key experiment), time and tokens wasted, model-guess accuracy, lures blocked by the checker.

7. Cisco Talos: https://blog.talosintelligence.com/ai-powered-honeypots-turning-the-tables-on-malicious-ai-agents/
8. NREL, arXiv 2603.17272: https://arxiv.org/pdf/2603.17272
9. Trace: https://arxiv.org/html/2605.01186
10. Say Shibboleth: https://arxivsignals.io/papers/2611.12386
11. agent-honeypot: https://github.com/alizafarbati/agent-honeypot
12. SoK, arXiv 2510.25939: https://arxiv.org/html/2510.25939
13. https://healthtechmagazine.net/article/2025/09/ai-powered-honeypots-give-healthcare-organizations-leg-attackers , https://healthmanagement.org/c/it/News/ai-honeypots-strengthen-healthcare-cyber-defences (not opened)
