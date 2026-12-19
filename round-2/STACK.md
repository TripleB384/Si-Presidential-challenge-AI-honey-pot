# Round 2 tool stack

Picked by Isaac on Dec 19, 2026 through a question-by-question review. **Everything here is free.** Free limits change, so check them again before relying on them. Research behind the compute picks: [`free-compute-research-2026-12-19.md`](free-compute-research-2026-12-19.md).

## The picks

| Layer | Tool | Why | Decided |
|---|---|---|---|
| Where the 20+ test runs happen | **Kaggle Notebook**, accelerator "GPU T4 x2" | Free: 2 GPUs with 16 GB each, about 30 GPU hours/week (from user reports, not official), 12 h sessions. The attacker model goes on GPU 1 and the defender model on GPU 2. | Isaac, Q2 |
| Where we build day to day | Our own laptops (plan for an 8 GB Mac) | Write and test code with small models, then run the real test on Kaggle | Isaac, Q1 |
| Language | **Python 3** everywhere | One language for the decoy, bots, defender and checker | Isaac, Q4 |
| Running models | **Ollama** (MIT) | Same tool on a Mac and on Kaggle, with an OpenAI-style API. On the 8 GB Mac use about 4B models (e.g. `qwen3.5:4b`). On Kaggle use up to about 14B per GPU at 4-bit (my estimate, not tested yet). | Claude |
| Fake hospital (decoy) | **FastAPI** + Uvicorn (MIT / BSD) | Small Python website: sign-in, imaging worklist, IT notes, request log, and an add-a-lure API. Reuse the HTML and look from `round-1/mockup/`. | Isaac, Q4 |
| Fake patients | **Synthea** (open-source synthetic patient generator) | Realistic fake records, no real data. Generate once, commit a small sample, and write down how to regenerate the rest. | Claude |
| Attacker bots, building | **Our own simple Python bot** (a short loop: model → pick an action → HTTP request to the decoy → log) | Easy to debug and log every step | Isaac, Q3 |
| Attacker bots, final test | **OpenCode** (MIT) and **Goose** (Apache-2.0), both on Ollama models, run headless (`opencode run "task"`, `goose run -t "task"`) | Real agent programs like the ones real attackers use, so judges can't say we built the bot to take our bait. Two programs give the defender two styles to tell apart. | Isaac, Q3 |
| Defender: labeling | **scikit-learn** (BSD) classifier on our own logs: timing, command patterns, paths visited → AI / human / script, plus a model-family guess | Gives real, explainable accuracy numbers. Needs labeled runs, including some human runs by teammates. | Isaac, Q5 |
| Defender: writing lures | Local LLM through Ollama | The LLM writes; the checker decides | Isaac, Q5 |
| Lure checker | Plain Python rules + **pytest** (MIT) | Fixed rules with no AI. Tests include the 10 example lures from the Round 1 mockup. Build first. | Round 1 plan |
| Report | Python → Markdown/HTML one-pager (PDF via the browser's print) | Plain English for a small hospital | Claude |
| Charts | **matplotlib** | One chart per test metric for the slides | Claude |
| Tasks | **GitHub Issues + GitHub Projects board** | Tasks sit next to the code and close when their pull request merges | Isaac, Q6 |
| Slides | **Google Slides** | Free, and all four can edit at once | Isaac, Q6 |
| Code | GitHub, using our `CONTRIBUTING.md` rules | Already set up | — |

## Safety settings for the test notebook

1. Turn internet **on** only to install packages and download models. You need a phone-verified Kaggle account to see the switch.
2. Turn internet **off** (Settings → Internet, or Session options) before any attacker bot starts. The bots can then reach only the decoy at `localhost`.
3. Docker is **not** supported inside Kaggle notebooks, so the decoy runs as a plain Python process there. Docker stays optional for laptop work.
4. Never use a real hospital name or data. "I-Spark Medical Center (fictional)" banner on every page.

## How a test run works

```
Kaggle notebook (internet off)
├── Ollama on GPU 1  → attacker model  ─┐
├── Ollama on GPU 2  → defender model   │
├── decoy (FastAPI, localhost:8000)  ◄──┘ attacker bot (our bot / OpenCode / Goose)
├── defender: reads decoy log → labels visitor → writes lure → checker → decoy add-lure API
└── logger: one summary row per run → round-2/results/runs.csv
```
Half the runs use fixed lures only and half use live lures, with the same models, goals and starting decoy each time. Kaggle's "Save & Run All" runs the notebook in the background and saves a versioned record of each run.

## Open [TBD]
- Check how much RAM Isaac's Mac has. If it's 16 GB, we can use 7 to 8B models locally.
- Test on Kaggle which model sizes actually fit two at a time, and how fast they run.
- Read Kaggle's acceptable-use rules for running attack-style agents against our own decoy inside the notebook. I couldn't read the policy page (it loaded empty).
- Check whether OpenCode and Goose stay on task with small local models. If they stumble, use bigger models on Kaggle.
- Pick the exact models (at least 2 families for the attacker) by Jan 3.
