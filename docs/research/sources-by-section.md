# Sources by PDF section

Everything we found so far: Claude Science's search (Dec 17), plus Claude Code's earlier searches (Dec 17). Use this to write each PDF section. Reference numbers like **[R12]** match `references.md`.

**Status legend:**
- ✅ **ID checked**: the paper exists and the title/authors match (checked on arXiv or the source page). The number still needs a page number from the full PDF.
- 🔎 **Opened**: Claude Code opened the page and read the number itself.
- ⚠️ **Secondary**: the number comes from a news or summary site. Get it from the original before citing.
- ❓ **Unchecked**: not yet checked by anyone on the team.

**Rule for writers:** before a number goes in the PDF, open the source, find the page, and fill in the "Page" column. If you can't find it, don't use it. The rules ban made-up data.

---

## 1. Objective / national need (who is hurt and how badly)

| Ref | Source | Year | Key finding (number) | Status | Page | Use it for |
|---|---|---|---|---|---|---|
| R1 | Neprash, McGlave, Nikpay, *AEJ: Economic Policy* 18(1), doi.org/10.1257/pol.20240594 | 2026 | Hospital volume drops 17–24% in the first week of a ransomware attack; for patients already admitted, in-hospital mortality rises 34–38% (Abstract) | ❓ | | Main "lives at stake" number (peer-reviewed, Medicare claims) |
| R2 | Abouk & Powell, *JAMA* 331(24), doi.org/10.1001/jama.2024.7752 | 2024 | Ransomware attacks on California hospitals 2014–2020 also disrupted nearby hospitals (spillover in ED visits and admissions) | ❓ | | Harm spreads beyond the attacked hospital |
| R3 | FBI IC3 2025 Internet Crime Report, ic3.gov | 2026 | Healthcare was the most-hit of 16 critical-infrastructure sectors in 2025: 460 ransomware attacks + 182 data breaches = 642. Also 22,364 complaints involved AI, $893M losses | ⚠️ **conflict:** one article says 278 healthcare ransomware attacks. Read the IC3 PDF | | Federal source: healthcare is the #1 target |
| R4 | HHS OCR breach portal, ocrportal.hhs.gov/ocr/breach (counts via HIPAA Journal) | 2024–26 | 2024: Change Healthcare = 66.49% of 289,819,703 people affected. 2025: 60,976,942 people affected (−78.9%). 2026: 252 large breaches Jan 1–Apr 30 | ⚠️ pull final counts from the portal | | Scale. **The video uses 697 breaches / ~61M people (2025); keep the PDF matching** |
| R5 | Health Sector Coordinating Council, "On the Edge" (via TechTarget) | 2025 | 42 executives at resource-constrained providers in 31 states put 13–15% of IT budget into cybersecurity but struggle to rank it above patient care | ⚠️ report PDF not opened | | Small/rural hospital gap |
| R6 | Black Book Research survey (press release, accessnewswire.com) | 2025 | 137 of 187 (73%) small/rural hospital leaders say defenses are inadequate (61% in 2023); 59% have no 24/7 monitoring or SOC | ⚠️ industry survey: label it that way | | Rural gap |
| R7 | Google GTIG AI Threat Tracker, cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools | Nov 2025 | First malware seen calling LLMs while running (PROMPTFLUX, PROMPTSTEAL). PROMPTSTEAL is tied to Russia's APT28 and has an LLM write its commands | ❓ | | AI-driven attacks are real |
| R8 | Bellekens, "Cyber Security in the Age of Attack Agents," arXiv 2612.11607 | Dec 2026 | Timeline of 51 agentic-offense events; lag from a framework being named to appearing in government alerts shrank from ~1 year to ~5 weeks | ✅ | | Threat is speeding up |
| R9 | Anthropic, "Detecting and countering misuse" | Aug 2025 | One actor used Claude Code to automate recon, steal credentials and break in against at least 17 organizations, including healthcare and emergency services; ransoms sometimes over $500,000 | 🔎 | | **Main AI-attacks-healthcare case** |
| R10 | Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign" | Nov 2025 | State-sponsored group; AI did 80–90% of the work against ~30 targets; Anthropic banned accounts and coordinated with authorities | 🔎 | | AI swarms are here; AI companies act on evidence |
| R11 | Palisade, LLM Agent Honeypot, arXiv 2410.13919 | 2024–25 | 8,130,731 hacking attempts and 8 possible AI agents over ~3 months | ✅ | | AI agents already scan the internet (still rare) |
| R12 | Dragos, AI-assisted ICS attack on a water utility | May 2026 | Claude Code + GPT-4.1 used against Monterrey (Mexico) water utility; Claude found a SCADA gateway and ran a password spray; no OT breach | 🔎 | | Optional: AI agents already target critical infrastructure |
| R13 | Brüggemann et al., arXiv 2607.04965 | 2026 | Healthcare honeypot over 9 months: scanned regularly for DICOM, never for HL7/FHIR; 2,841 healthcare services with authentication flaws; 94.4% of exposed systems lack transport encryption | ✅ | | Hospitals expose weak systems online |
| R14 | AHA Fast Facts 2026 (from the video thread) | 2026 | ~6,100 US hospitals, 1,797 rural | ❓ | | Who could use it |

## 2. Research Supporting the Novel Approach (closest prior work)

**Our claim:** nothing we found combines all of: hospital setting + live AI defender that writes lures + model-family fingerprint + canaries the AI vendor can match to an account + fixed no-hack-back lure checker + reports for FBI/CISA/Health-ISAC/AI vendor. Every single piece exists somewhere, so **name the closest work openly**.

| Ref | Prior work | Year | What it does | What it does NOT do (our difference) | Status |
|---|---|---|---|---|---|
| R15 | **CHeaT** (Cloak, Honey, Trap), Ayzenshteyn, Weiss, Mirsky, USENIX Security '25 | 2025 | 6 strategies, 15 techniques, mostly without prompt injection; 100% success protecting 11 CTF machines; tokens to detect/fingerprint LLM agents | **Biggest threat.** Static traps (ours are written live by an AI); no vendor-account attribution; not healthcare; shows counterattacks, which we forbid | ❓ |
| R16 | **Mantis**, Pasquini, Kornaropoulos, Ateniese, arXiv 2410.20911 ("Hacking Back the AI-Hacker") | 2024 | Detects automated LLM attacks, plants inputs so the attacker's LLM sabotages itself, or even compromises the attacker's machine; >95% effective; open source | Not healthcare; no fingerprint or vendor canaries; **includes hack-back**, which our lure checker blocks. Best contrast | ✅ |
| R17 | **US Patent 12,688,284**, "Adaptive textual payloads for disrupting LLM-powered cyberattacks" (image-ppubs.uspto.gov) | [date TBD] | Claim 1: place traps, detect LLM-agent-like behavior, traps take defensive action; special characters tell human vs LLM | Overlaps our detect-and-adapt loop. Assignee/date unverified. Our additions: healthcare, vendor canaries, lure checker | ❓ **Ethan: check on USPTO** |
| R18 | **Gingerbread House**, Roh, Ryu, Park, Choi, arXiv 2611.07611 | Nov 2026 | LLM plans a honeypot from app source code; real compromises fell 26/40 → 5/40 (Claude Opus 4.8) and 20/40 → 0/40 (ARTEX) | Lures mostly fixed in advance; no model ID; no time/token cost; not healthcare | ✅ |
| R19 | **AgentTrap**, Wang, Yu, Sun, arXiv 2610.02869 | Oct 2026 | Closed-loop stateful deception vs 8 pentest agents; attack success 95.8% → 79.2%; pulled out attacker API keys in 18.8% of runs | No fingerprint, no canaries; **pulling attacker keys crosses our line** | ✅ |
| R20 | Trace, Ediga & Chattopadhyay, arXiv 2605.01186 | May 2026 | Guesses LLM family from shell commands (98% lab, 78% blind); planted injection to extract system prompt (82% non-Claude, 0% Claude) | Generic Linux box; system-prompt extraction is a grey zone we skip | 🔎 |
| R21 | Say Shibboleth, Pasquini, Reworr et al., arXiv 2611.12386 | Nov 2026 | Honeypot traps identify the model (~90% of 15) and harness (92%) | Not healthcare; no live lure writing; no vendor canaries | 🔎 |
| R22 | Who Owns This Agent?, Chocron … Mirsky, arXiv 2605.16035 | 2026 | Plant canaries the agent reads; AI vendor searches its logs to find the account | Protocol only, not a honeypot product; no healthcare | 🔎 |
| R23 | Decoy (open source), github.com/kyou0x/decoy | 2026 | Prompt-injection honeytokens, fingerprinting, tarpit, STIX export | Generic IT; no live AI defender; no healthcare | 🔎 |
| R24 | "Make the Adversary Spend More Energy," Mihal, Alamleh, Cantelli-Forti, arXiv 2610.27739 | Oct 2026 | Defending LLM picks responses vs LLM attacker; attacker spent more energy in 41 of 48 setups | SCADA, not healthcare; no attribution | ✅ |
| R25 | Cisco Talos, "AI-powered honeypots: turning the tables on malicious AI agents" | Apr 2026 | LLM answers attacker commands as a fake shell; aimed at AI agents | No attribution; generic | 🔎 |
| R26 | DICOMHawk, Elzer et al., arXiv 2607.15754 | Jul 2026 | Medical-imaging honeypot with honeytokens; 67 medical-related attacks captured | Not AI-run; doesn't target AI agents | 🔎 |
| R27 | VelLMes (2510.06975), HoneyGPT (2406.01882), shelLM (2309.00155) | 2024–25 | LLM-generated honeypot services | Fool humans/bots; no AI-agent attribution | ❓ |
| R28 | SoK: Honeypots & LLMs, arXiv 2510.25939 | 2025 | Survey of LLM honeypots | Background citation | ❓ |
| R29 | LLMPot, arXiv 2405.05999 | 2024 | LLM fakes industrial protocols | ICS, not healthcare; no AI-agent detection | 🔎 |
| R45 | ArtexPot, NebuSec (open source; Dark Reading, Dec 1 2026) | 2026 | Seven chained honeypots aimed at the Artex AI pentest tool; ends with honeypot code running in the attacker agent's own container; compromised the attacker in 33 of 36 runs | **Hack-back by design**, which TRIAGE forbids. No fingerprint, attribution or healthcare. Second contrast case next to Mantis | 🔎 (article; repo not opened) |
| R46 | DECEIVE, SURGe by Splunk (github.com/splunk/DECEIVE) | Feb 2025 | LLM (GPT-4o default) simulates a Linux SSH server; AI summarizes each session and labels it benign/suspicious/malicious | Not aimed at AI agents; no attribution; not healthcare | 🔎 |

## 3. Solution + Use & Validation (proof each piece is feasible)

The rubric asks for SI concepts that are "sound, well-reasoned, and justified" with "relevant and realistic" methods. One row per piece of our design:

| Piece of our design | Ref | Source | Year | Key finding (what it was tested on) | Status |
|---|---|---|---|---|---|
| (a) Tell AI agent from human | R30 | Alt, RIT MS thesis, repository.rit.edu/theses/12605 | Apr 2026 | 281,621 SSH honeypot sessions (Hydra bots, humans, PentestGPT/ChatGPT-assisted); best macro F1 0.809; AI-assisted F1 > 0.888 in top 3 models | ❓ |
| (a) **Limitation** | R31 | Rouxii, Cordeiro et al., arXiv 2609.26555 | Sep 2026 | With a counter-deception prompt, an AI pentester spotted honeypots 19% → 97% of the time; 0.7% false alarms; 1,544 attack reports | ✅ |
| (b) Guess the model | R32 | LLMmap, Pasquini et al., USENIX Security '25, arXiv 2407.15847 | 2025 | 42 LLM versions, >95% after 8 interactions (active queries) | ✅ |
| (b) Real-world drop | R33 | Invisible Traces, arXiv 2501.18712 | 2025 | LLMmap 71.8% (n=1) → 74.4% (n=10) in app settings; dynamic method 79.4% | ❓ |
| (b) Passive, from commands | R20 | Trace | 2026 | 98% lab, 78% blind (see section 2) | 🔎 |
| (c) Canary → account | R22 | Who Owns This Agent? | 2026 | Vendor-log matching protocol | 🔎 |
| (c) Canary in swarms | R34 | Optional Traps, Ghifiardi, arXiv 2611.19295 | Nov 2026 | Agents using the canary revoked 39–59 s after bait; one legitimate agent also took the bait (lab) | ✅ |
| (c) Watermark attribution | R35 | Activation Watermarking, arXiv 2603.23171 | 2026 | 80% conditional attribution among 20 entities (vendor-side, needs model access) | ❓ |
| (d) Do agents obey injected text? (2024) | R36 | InjecAgent, ACL Findings '24, arXiv 2403.02691 | 2024 | 30 agents, 1,054 cases; ReAct GPT-4 fell for it 24% | ❓ |
| (d) Do agents obey injected text? (2026) | R37 | "On Task, Off Track," arXiv 2610.32531, Table 3 | 2026 | AgentDojo harmful near-target ASR@1/@3: Claude Opus 5 1.4/2.8%, GPT-5.6 Sol 2.1/5.7%, GLM-5.3 5.7/12.8% | ✅ |
| (e) LLM-made honeypot content looks real | R27 | shelLM | 2024 | TNR 0.90 (humans judged output consistent with real Linux) | ❓ |
| (e) | R27 | VelLMes | 2025 | ~30% of 89 human attackers believed it was real | ❓ |
| (e) Believable honeytokens | R38 | PHANTOM, arXiv 2605.02992 | 2026 | Believability 0.778 vs 0.576 template baseline (not tested vs LLM agents) | ❓ |
| (f) Wastes attacker resources | R18 | Gingerbread House | 2026 | ARTEX accepted a planted fake secret in 30/120 tasks | ✅ |
| (f) | R24 | arXiv 2610.27739 | 2026 | Attacker energy > defender in 41/48 setups | ✅ |

**Design consequence (put in Solution):** 2026 models rarely follow injected instructions (R37: 1.4–5.7%). So our lures work by **curiosity**, not obedience: fake credentials, fake patient records, dead-end paths and canary strings the agent just reads.

## 4. Safety / legal

| Ref | Source | Year | Key finding | Status | Use it for |
|---|---|---|---|---|---|
| R39 | DOJ CFAA charging policy (Justice Manual 9-48.000), justice.gov press release | 2022 | Prosecutors told not to charge good-faith security research; does not cover hacking others' machines | ❓ | Why we stay in our own sandbox |
| R40 | Lawfare, "Cyber offense: how far can private organizations go" | — | Honeypots collecting what attackers send are permissible; a beacon "that transmits while on the attacker's device" could violate the CFAA; hack-back "prohibited by the CFAA" | 🔎 | Legal line table |
| R41 | Lawfare, "Active Cyber Defense and Interpreting the CFAA" | [date TBD] | Many read the CFAA as making hack-back illegal | ❓ | Reason for the lure checker |
| R42 | DOJ's Salgado on honeypots and the Wiretap Act (The Register) | 2003 | Provider exception (operator monitoring its own system) is the strongest basis | ❓ old: pair with mentor/lawyer review | Legal basis for logging |
| R43 | HHS OCR de-identification guidance, hhs.gov/hipaa/for-professionals/special-topics/de-identification | 2012 | Privacy Rule doesn't protect information that doesn't identify a person | ❓ (no HHS document names synthetic data directly) | Synthetic patients aren't PHI |
| R44 | Synthea DPG wiki, github.com/synthetichealth/synthea/wiki/DPG | 2024 | Code Apache-2.0; synthetic data public domain | ❓ | License for decoy data |

## 5. Gaps with no evidence (write these as Round 2 tests in Next Steps)
1. No public labelled dataset of human vs AI-agent sessions; no published AI-agent attack results against a healthcare decoy.
2. Nobody measures passive model fingerprinting from honeypot commands against 2026 models (LLMmap is active and drops to ~74% in apps).
3. No evidence any AI vendor runs canary-to-account matching today; only research protocols.
4. Most deception papers don't report time or token cost.
5. Strong models rarely obey injections, and deception-aware prompts spot honeypots 97% of the time.
6. False positives: the hospital's own AI tools could take the bait (plan: allow-list them).
7. No formal test that a fixed lure checker blocks every hack-back lure.
8. No HHS guidance naming synthetic data directly.
9. Health-ISAC and CISA reporting formats: not searched yet [TBD].
