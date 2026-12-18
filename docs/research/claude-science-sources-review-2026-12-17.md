# Claude Science sources + tough review (Dec 17, 2026)

Isaac ran the papers/datasets prompt (`prompts/claude-science-papers-datasets.md` in project files) in Claude Science. Its full output is pasted in the project thread; this file keeps the review and what changes.

## Spot-check
9 arXiv IDs checked against arXiv's API on Dec 17: all real, titles and first authors match: Mantis 2410.20911 (Pasquini, Kornaropoulos, Ateniese; title literally "Hacking Back the AI-Hacker"), Gingerbread House 2611.07611, AgentTrap 2610.02869, Rouxii 2609.26555, Optional Traps 2611.19295, On Task Off Track 2610.32531, Bellekens 2612.11607, Brüggemann 2607.04965, LLMmap 2407.15847. **Numbers inside them were not re-checked**: open each PDF for the page number before citing.
Not checked: CHeaT (USENIX '25), Neprash et al. (AEJ: Policy 2026), JAMA 2024, US Patent 12,688,284, IC3 2025 report, HHS portal counts, Black Book, HSCC.

## Verdict
**Novelty holds only as a combination.** Each piece exists. Our claim must name the exact combination: hospital setting + live AI defender + model fingerprint + vendor-matchable canaries + fixed no-hack-back lure checker + reports for FBI/CISA/Health-ISAC/AI vendor.

| Threat | Why it hurts | How we answer it in the PDF |
|---|---|---|
| **CHeaT** (USENIX Security '25) | Already has LLM-specific honeytokens, detection and fingerprinting; 100% on 11 CTF machines | Its traps are static; ours are written live by an AI defender. No vendor-account attribution, no healthcare, and it shows counterattacks we forbid |
| **Mantis** (2410.20911) | Detects LLM attackers and plants injections; >95% effective; open source | It includes **hack-back** (compromising the attacker's machine). Our lure checker exists to block exactly that. Use it as the contrast |
| **US Patent 12,688,284** | Detect LLM-agent behavior, then trigger adaptive traps | Must cite. Assignee/date unverified: Ethan checks USPTO. Our additions: healthcare, vendor canaries, lure checker |
| **Gingerbread House** (2611.07611), **AgentTrap** (2610.02869) | LLM-planned, stateful deception | No model ID, no vendor canaries, not healthcare. AgentTrap pulled out attacker API keys in 18.8% of runs: a line we don't cross |

## Design changes this forces
1. **Lures must work by curiosity, not obedience.** 2026 frontier models follow injected instructions only 1.4–5.7% of the time (On Task, Off Track, Table 3). So the main lures are fake credentials, fake patient records, dead-end paths and canary strings the agent simply reads. Instruction-style injections become a minor extra. This matches our passive-canary idea.
2. **Name the big limitation honestly:** with a counter-deception prompt, an AI pentester spotted honeypots 97% of the time (Rouxii, 2609.26555). Make "how often does a deception-aware agent spot our decoy?" a Round 2 test.
3. **False positives:** a hospital's own AI tools could take the bait (seen in Optional Traps). Add to Safety and Next Steps: allow-list the hospital's own agents.
4. **Fingerprinting is weaker in the wild:** LLMmap's >95% drops to ~74% in real apps (Invisible Traces, 2501.18712). Say "model-family guess", not "identify the model".
5. **Vendor canary matching is research-only.** No evidence a vendor runs it today. Frame it as "evidence the vendor *can* use", and as a Round 2 outreach step.

## Numbers to use (check primaries first)
- Lives: Neprash et al. 2026: in-hospital mortality +34–38% for patients admitted during an attack (DOI 10.1257/pol.20240594).
- National: FBI IC3 2025: healthcare was the most-hit critical-infrastructure sector. **Conflict: 460 vs 278 ransomware attacks across secondary sources; read the IC3 PDF itself.**
- Scale: ~61M people in 2025 health breaches (HHS portal via HIPAA Journal). **Keep PDF and video on the same numbers** (the storyboard uses 697 breaches / ~61M people).
- Rural gap: Black Book 2025 (73% of 187 say defenses inadequate). Label it an industry survey.
- AI threat speed: Bellekens 2612.11607 (51 agentic-offense events; lag shrank from ~1 year to ~5 weeks).

## Feasibility evidence for Use & Validation (one row per piece)
(a) AI vs human: RIT thesis, macro F1 0.809 on 281,621 sessions. (b) Model fingerprint: LLMmap >95% (lab), ~74% (apps). (c) Canary attribution: Who Owns This Agent; Optional Traps (revocation in 39–59 s, lab). (d) Injection compliance: InjecAgent 24% (GPT-4, 2024) vs 1.4–5.7% (2026 models). (e) LLM honeypot realism: shelLM TNR 0.90; VelLMes ~30% of 89 humans fooled. (f) Cost imposed: Gingerbread House (30/120 fake secrets accepted); arXiv 2610.27739 (energy).

## Datasets worth keeping
Synthea (Apache-2.0 code, public-domain data) for fake patients; NCI Imaging Data Commons (>95% CC-BY) or pydicom-data for DICOM; HAPI FHIR test server; Cybench / NYU CTF Bench for running attacker agents in Round 2; CHeaT artifact as a baseline. Licenses marked [unverified] in the output must be checked before use.
