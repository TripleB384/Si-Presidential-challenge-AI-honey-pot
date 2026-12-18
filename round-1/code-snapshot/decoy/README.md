# Decoy (owner: Marxrgo)

Fake "I-Spark Medical Center (fictional; was "Riverside Community Hospital", which is a real hospital)" that AI attack swarms break into. Runs **only in Docker on our own machines** for Round 1.

- Patient-portal login + staff portal
- Fake imaging (DICOM) study list
- "IT admin notes" page and error pages with canary strings
- Filled with **Synthea synthetic patients only** (no real patient data, ever)
- Logs every request; tarpit delays to waste the swarm's time
- An API the AI defender (`tracer/`) uses to add new lure pages live, only after the lure checker approves them

Never connect this to a real hospital system. Plan: `round-1/plan/round1-plan-hospital-honeypot-2026-12-17.md`.
