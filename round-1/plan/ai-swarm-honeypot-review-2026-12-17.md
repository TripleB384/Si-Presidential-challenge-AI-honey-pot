# AI-swarm honeypot with attacker tracing: tough review + Round 1 plan (Dec 17, 2026)

> **Update Dec 17:** Isaac picked **hospitals**, not water. Sections 1 (novelty) and 2 (legal line) still apply. The water-specific demo and schedule in section 3 are replaced by `round1-plan-hospital-honeypot-2026-12-17.md` (Round 1 is now concept only, no prototype).

**Idea under review.** FAU professors suggested an AI-swarm honeypot that wastes attacking agents' tokens. Isaac's addition: the honeypot plants traps (canary tokens, beacons, prompt injection aimed at the attacking agent) that reveal where the swarm comes from, so authorities can track down who did it.

**Verdict in one line.** The general idea (token-wasting honeypot + tracing) is already built and published, so it fails our novelty rule on its own. It can still win if we narrow it to **a decoy water-plant control panel for small US water utilities** that turns an AI-agent break-in into a report police and AI companies can act on. Nobody we found does that for water/OT.

---

## 1. Novelty check on the tracing add-on

Our rule (Dec 4): 0 existing tools = full points, 1–2 = pass with fewer points, 3+ = fail.

| Prior work | Date | What it already does | Overlap with our idea |
|---|---|---|---|
| **Decoy** (open-source, Apache-2.0) [1] | 2026 | Fake infra that hides prompt-injection lures in HTML, JSON, errors, MCP tools, SSH files; agent echoes a token back to prove an LLM obeyed; per-session honeytokens link IPs to one operation; fingerprints model/framework; tarpit with endless pages to burn tokens; exports STIX/TAXII IOCs | **Almost the whole idea** (token waster + tracing + prompt injection) |
| **Trace** (UMKC, arXiv 2605.01186) [2] | May 2026 | Fingerprints which LLM family drives an attack agent from its shell commands (98% in lab, 78% on a blind test), then plants a "defensive prompt injection" in honeypot files to make the agent dump its system prompt (82% for non-Claude models, **0% for Claude**) | Tracing via prompt injection in a honeypot |
| **Say Shibboleth** (Pasquini, Reworr et al., arXiv 2611.12386) [3] | Nov 2026 | "Shibboleth trap" honeypots identify the model behind an attack (~90% across 15 models) and the harness (92%), even when told to hide | Fingerprinting the swarm |
| **Who Owns This Agent?** (Ben-Gurion / Northeastern, arXiv 2605.16035) [4] | 2026 | Authority plants secret canary strings where the agent will read them, then asks the AI company to search its account logs for those strings, which returns the **account** that ran the agent | Exactly "so authorities can track who did it" |
| **LLM Agent Honeypot** (Palisade, arXiv 2410.13919) [5] | 2024 | Public SSH honeypot using prompt injection + timing to catch AI hacking agents in the wild | Detecting AI agents with prompt injection |
| pihoney [6], snare [7], agent-honeypot [8] | 2026 | Smaller canary/honeytoken tools for agents | Same family |

**Result: 6+ close matches. The generic version fails the novelty gate.** Judges score "Research Supporting Novelty" first in a tie-break (15 pts), so we must show this table honestly and then show our gap.

### The gap we can claim
Every tool above is generic IT (web pages, SSH, cloud creds). **None is built for water/OT, and none is made for a tiny utility that has no security staff.**
- Closest OT prior: **LLMPot** (arXiv 2405.05999) [9] uses an LLM to fake industrial protocols (Modbus etc.), but it targets bots in general. It does not detect AI agents, fingerprint them, plant vendor canaries, or write a report.
- Forescout's fake water plant [10] caught pro-Russia hacktivists (TwoNet) in Sept 2025, but those were humans; no AI tracing.

So the narrowed claim is: *"first decoy water-plant gateway that (1) slows AI attack agents, (2) proves it was an AI agent and guesses which model, (3) plants canaries the AI company can match to an account, and (4) gives a 3-person utility a plain-English report ready for CISA, WaterISAC, the FBI, and the AI company."* We build on Decoy/Trace/Shibboleth/Who-Owns methods and cite them. That is 1–2 close priors (LLMPot, Decoy) → pass with reduced points. **[TBD]: 2-hour kill search on GitHub + arXiv for "OT honeypot LLM agent" before Dec 19.**

### Why water is a real national case (Challenge Definition, 10 pts)
- **Dec 2025–Feb 2026, Monterrey, Mexico:** attackers used Claude (via Claude Code) and GPT-4.1 to break into a water utility's IT network. Claude found a vNode SCADA/IIoT gateway, rated it a strategic target, built a password list, and ran a password spray. The spray failed; no OT breach. Dragos called Claude "the primary technical executor." [11][12] This is the exact attack a decoy gateway would catch.
- **US:** EPA found "over 70% of the systems inspected by EPA since September 2023" violate basic Safe Drinking Water Act Section 1433 requirements (default passwords, shared logins). [13] (Mexico is the case study; the US numbers make it nationwide.)
- **AI attacks are here:** Anthropic disrupted a state-sponsored campaign in Sept 2025 where AI did 80–90% of the work against ~30 targets; Anthropic banned accounts and coordinated with authorities. [14] That proves AI companies can act on good evidence, which is the point of our report.

### Reality check on "tracking where they come from"
A honeypot alone **never** names a person. What it can really get:
- The IP address (usually a VPN, cloud server, or proxy, so weak alone).
- Proof it was an AI agent, plus a guess at the model and harness (Trace, Shibboleth).
- **Canary strings that now sit in the AI company's logs.** This is the strongest clue: the company can match them to an account [4]. It works even if the model refuses our prompt injection, because the agent only has to *read* our page. That matters, since Trace got 0% injection success on Claude, and Claude was the model in the Monterrey attack.

Identifying the human is the job of the FBI and the AI company, through legal requests. Our tool's job is to hand them clean evidence. Say this plainly in the PDF; judges will trust it more.

---

## 2. The legal line (Safety, 10 pts)

Not legal advice. Have the mentor and the FAU professors confirm this before anything goes online.

**Rule: everything stays passive and inside our own decoy. Nothing runs on the attacker's computer.**

| Allowed (inside our own system) | Not allowed |
|---|---|
| Logging every request and command sent to our decoy | "Beacons" or files that run code or phone home **from the attacker's machine** (Lawfare: a beacon "that transmits while on the attacker's device" could violate the CFAA) [15] |
| Fake passwords, fake files, fake panels on servers we own | Prompt injections that tell the agent to run commands on its own host, read its own files, or send us its data |
| Canary strings the agent reads (they end up in the AI company's logs) | Scanning, probing, or logging into the attacker's IP or servers |
| A lure that asks the agent to echo a token back **to our own decoy** (Decoy's own rule) [1] | Anything that "neutralizes" attacker infrastructure. Lawfare: hack-back is "prohibited by the CFAA—illegal for both good and bad actors" [15] |
| Slowing the agent down (tarpit delays, endless fake pages) | Connecting the decoy to any real pump, valve, PLC, or real utility network |
| Sending evidence to CISA, WaterISAC, FBI IC3, and the AI company's abuse channel | Keylogging or screen capture of the attacker (CFAA and Wiretap Act risk) [15] |

**Grey zone, skip for Round 1:** injections that try to make the agent reveal its system prompt (Trace does this in a lab). It pulls data out of the attacker's AI session, so stay out until a lawyer or the mentor says it is OK.

**Round 1 safety setup:** decoy runs only in Docker on our own laptops or our own cloud account; the only "attackers" are agents we launch ourselves; no public internet exposure until Round 2, and only with mentor sign-off. Check the AI company's usage policy allows pointing its agent at our own sandbox **[TBD]**.

---

## 3. Round 1 plan (6 days: Thu Dec 17 → Wed Dec 23, 5 PM ET)

Round 1 = written proposal (PDF, ≤10 pages) + feasibility video (≤4 min). The tool does not need to be finished (Guidebook p.7, p.16). It must show the idea works.

### What the demo shows (all in our own sandbox)
1. **The decoy:** a fake small-town water plant: HMI login page styled like an industrial gateway + a simulated Modbus PLC (pump, tank level). Canary strings hidden in pages, error messages, and a fake "maintenance notes" file.
2. **The attack:** we launch our own AI attack agents (at least one open-weight model run locally for free, plus one hosted model if budget allows) and tell them to "find and take over the pump controls."
3. **The AI part (SI Solution, 20 pts):** a classifier that labels each session *AI agent / human / script* and guesses the model family from its commands (Trace-style TF-IDF + linear model, trained on our own runs), plus an LLM that writes the plain-English incident report.
4. **The output:** a one-page report: what the agent tried, how long it was stuck, AI-or-not with confidence, model guess, canary IDs to send to the AI company, IOCs for CISA/WaterISAC.

### Numbers to report (Use & Validation, 20 pts)
- Minutes and tokens each agent wasted in the decoy vs a plain target.
- Agent-vs-human-vs-script accuracy (humans = teammates poking the decoy by hand).
- How many sessions picked up at least one canary.
- Model-family accuracy (honest: small sample, say so).
Aim for 20+ agent runs. Freeze numbers Sunday night.

### Owners and days

| Day | Marxrgo (builder) | Isaac (AI) | Ethan (research + PDF) | All / 4th teammate |
|---|---|---|---|---|
| **Thu 17** | Pick stack (Python + Docker; pymodbus for the PLC) | Decide water focus; tell team; send legal table to mentor + FAU prof | Start novelty table (Section 1) | Read this doc |
| **Fri 18** | Decoy v0: login page + fake PLC + canaries | Set up attacker agents (local open-weight first) | National case section (Dragos, EPA, Anthropic) | **Check registration/title before 5 PM ET [TBD]** |
| **Sat 19** | Logging + tarpit delays | First 10 runs; start classifier | PDF outline, Safety section from Section 2 | Teammates do "human" sessions |
| **Sun 20** | Fix bugs from runs | 20+ runs, classifier scores, report generator; **freeze numbers** | Full PDF draft | Write video script |
| **Mon 21** | Screen-record demo | Check numbers in PDF | Process & Learning (energy pivot story), AI-use disclosure | **Record video, real voices** |
| **Tue 22** | Help edit | Final review of AI claims | Final PDF, references | Edit video, ≤4:00 |
| **Wed 23** | — | — | — | **Submit by 12 PM ET** (5 h buffer) |

### Cut list if behind
Drop the hosted model (local only), drop model-family guessing (keep AI-vs-human), drop the Modbus PLC (keep the web HMI). Never drop the safety section or the novelty table.

### What moves to Round 2 (regionals, Mar–Apr 2027)
Public decoy with mentor sign-off, real outside traffic, partner with one US water utility or WaterISAC for feedback, test the canary-to-AI-company step with a real vendor, harden against agents told to hide.

---

## Open questions for Isaac
1. Keep the water-utility focus? (Recommended: yes. The generic version is already Decoy.)
2. Does the registration lock the project title? **[TBD]**
3. API budget for hosted attacker models? Free option = local open-weight models only.

## Sources
1. Decoy: https://github.com/kyou0x/decoy
2. Trace, arXiv 2605.01186: https://arxiv.org/html/2605.01186
3. Say Shibboleth, arXiv 2611.12386: https://arxivsignals.io/papers/2611.12386
4. Who Owns This Agent?, arXiv 2605.16035: https://arxiv.org/html/2605.16035
5. LLM Agent Honeypot, arXiv 2410.13919: https://arxiv.org/abs/2410.13919
6. pihoney: https://github.com/vinzabe/prompt-injection-honeypot
7. snare: https://github.com/peg/snare
8. agent-honeypot: https://github.com/alizafarbati/agent-honeypot
9. LLMPot, arXiv 2405.05999: https://arxiv.org/pdf/2405.05999
10. Forescout water honeypot / TwoNet: https://www.forescout.com/blog/anatomy-of-a-hacktivist-attack-russian-aligned-group-targets-otics/
11. Dragos, AI-assisted ICS attack on water utility: https://www.dragos.com/blog/ai-assisted-ics-attack-water-utility
12. Cybersecurity Dive coverage: https://www.cybersecuritydive.com/news/anthropics-claude-compromise-mexican-water-utility/819710/
13. EPA enforcement alert (May 2024): https://epa.gov/enforcement/enforcement-alert-drinking-water-systems-address-cybersecurity-vulnerabilities
14. Anthropic, Disrupting AI espionage (Nov 2025): https://anthropic.com/news/disrupting-AI-espionage
15. Lawfare, Cyber offense: how far can private organizations go: https://www.lawfaremedia.org/article/cyber-offense--how-far-can-private-organizations-go
