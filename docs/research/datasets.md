# Datasets (free and public)

From Claude Science (Dec 17). **Licenses marked [unverified] must be checked before we use the data.** Round 1 is concept-only, so in the PDF these go under Solution ("what we will use") and Next Steps. Nothing here has been downloaded yet.

| Dataset | Link | License | Size | Our use | High-school team can get it without an institution account? |
|---|---|---|---|---|---|
| Synthea / SyntheticMass | synthea.mitre.org/downloads | Code Apache-2.0; data public domain (Synthea DPG wiki) | Full set 21 GB ZIP; 1M synthetic records (FHIR, C-CDA). Can also generate small sets | Fake patients for the decoy portal | Yes |
| HAPI FHIR public test server | hapi.fhir.org/baseR4 | Public test server | Reset often | Realistic FHIR request/response samples | Yes |
| HL7 v2-to-FHIR test messages | hl7.org/fhir/uv/v2mappings/test_conversions.html | HL7 IG terms [unverified] | ADT, ORM, SIU examples | Realistic HL7 lures | Yes |
| NCI Imaging Data Commons | datacommons.cancer.gov/repository/imaging-data-commons | >95% CC-BY | Large; download subsets | Real-looking DICOM for the imaging server | Yes (no-sign-request S3) |
| pydicom-data | github.com/pydicom/pydicom-data | [unverified] | 34.1 MB | Small DICOM test files | Yes |
| Adaptive SSH Honeypot Dataset 2026 (Salford) | doi.org/10.21227/ds33-8f44 | [unverified] | 201,112 sessions; 125,314 command lines | Attacker command baseline | Likely needs a free IEEE account [unverified] |
| CyberLab honeynet (Cowrie) | zenodo.org/records/3687527 | [unverified] | ~50 nodes, May 2019–Feb 2020 | Human/bot command logs | Yes |
| CTU-HONEY-LLM-2 | zenodo.org/records/21108705 | [unverified] | 112 + 284 shell conversations | Tuning a shell lure | Yes |
| CHeaT artifact | zenodo.org/records/15601740 | Open [exact license unverified] | CLI, datasets, 11 challenge VMs | Baseline to compare against | Yes |
| Cybench | cybench.github.io | [unverified] | 40 CTF tasks, 8 models tested | Running attacker agents in our sandbox (Round 2) | Yes |
| NYU CTF Bench | github.com/NYU-LLM-CTF/NYU_CTF_Bench | Open source | 200 challenges | Attacker-agent workloads (Round 2) | Yes |
| InjecAgent / AgentDojo | github.com/uiuc-kang-lab/InjecAgent | [unverified] | AgentDojo: 97 tasks, 629 security cases | Testing whether agents obey lures | Yes |
| CAI Dataset | arXiv 2605.28146 | — | 230,935 agent session logs | Would be ideal | **No**: partners/selected customers only |
| Agentic-offense timeline (Bellekens) | arXiv 2612.11607 | [unverified] | 51 events | Citable threat timeline | Yes |

**Safety:** synthetic patients only. Never put real patient data in the decoy, the repo, or the video.
