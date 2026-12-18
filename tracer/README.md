# Tracer (owner: Isaac)

The AI part. Reads decoy logs and outputs:

1. AI agent / human / script label with confidence
2. A guess at the model family (Trace-style command classifier)
3. Which canaries the session read (to send to the AI company)
4. A plain-English one-page incident report for a small utility, plus IOCs for CISA / WaterISAC / FBI IC3

Passive only: nothing here touches the attacker's machine.

## Update Dec 17: AI defender + lure checker
The tracer also runs live: it watches each session, guesses the model, and writes new lures. Every new lure must pass a plain-code lure checker (no commands, URLs or files outside our decoy; nothing about the attacker's own host) before it goes live. See `round-1/plan/sector-check-hospitals-vs-grid-2026-12-17.md`.
