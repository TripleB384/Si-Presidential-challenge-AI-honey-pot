# Team tool kit: what each person installs and uses

This is the **people** side of [`STACK.md`](STACK.md): what each teammate sets up for their job. Everything here is free. Jobs aren't assigned yet ([`JOBS.md`](JOBS.md)), so the kit is grouped by job. Take the section for whatever you end up owning.

## 1. Everyone (do this before Jan 3)

| Step | Tool | Why | Time |
|---|---|---|---|
| 1 | **GitHub account**, then apply for the **GitHub Student Developer Pack** (education.github.com/pack) with a school email or dated school ID | High schoolers 13+ qualify. Gives free **GitHub Copilot** (student plan) and more Codespaces hours (180 core-hours/month vs 120). | 10 min + approval wait |
| 2 | Ask Isaac to add you to the repo, then read [`README.md`](../README.md) and [`CONTRIBUTING.md`](../CONTRIBUTING.md) | How we branch, open pull requests, and never break `main` | 15 min |
| 3 | **Kaggle account** + **verify your phone** in account settings | Without phone verification, the notebook GPU and internet switches don't show up. Every test run happens on Kaggle. | 5 min |
| 4 | Pick where you write code: **VS Code** on your laptop, or **GitHub Codespaces** in the browser | Codespaces works on any computer, even a Chromebook or a school laptop, with Python already installed. Free: 60 h/month on a 2-core machine (90 h with the Student Pack). | 10 min |
| 5 | **GitHub Desktop** (optional) | Point-and-click git, if the command line is new to you | 5 min |
| 6 | Join the **GitHub Projects board** and the shared **Google Drive folder** (Slides + notes) | One place for tasks, one for slides | 2 min |

**AI helpers you may use:** GitHub Copilot, and the free tiers of Claude, ChatGPT or Gemini. **Rule:** write which AI tool you used, and for what, in every pull request description. The paper's AI-use list comes from those notes, and leaving a tool out can get us disqualified.

**Which computer can do what:**

| Your computer | Write code | Run small models (Ollama) | Run the real test |
|---|---|---|---|
| Mac (Apple chip) | ✅ | ✅ 4B models on 8 GB | Kaggle |
| Windows laptop | ✅ | ✅ (better with an NVIDIA card) | Kaggle |
| Chromebook / school laptop | ✅ in Codespaces | ❌ | Kaggle |

## 2. Fake hospital (decoy) builder

| Tool | What for | Learn it |
|---|---|---|
| Python 3 + **FastAPI** + Uvicorn | The website: sign-in, imaging worklist, IT notes, request log, add-a-lure API | FastAPI's official tutorial (fastapi.tiangolo.com/tutorial), first 6 pages |
| HTML/CSS from [`round-1/mockup/`](../round-1/mockup/) | Copy the look we already designed: light mode, "Not a real hospital" banner | Open `index.html` in a browser |
| **Synthea** | Fake patients. It needs Java 17+; or start from Synthea's downloadable sample data. | github.com/synthetichealth/synthea, "Basic Setup" |
| **pytest** + FastAPI's `TestClient` | Check every page loads and every request gets logged | FastAPI docs, "Testing" |
| Browser DevTools (Network tab) | See exactly what the bots request | Built into Chrome/Safari |
| Docker Desktop (optional) | Only for laptop work. Kaggle doesn't support Docker. | Skip unless you want it |

**Done looks like:** `uvicorn decoy.app:app` starts the site, `pytest decoy/` passes, and every request lands in the log file.

## 3. Attacker bots + test runner

| Tool | What for | Learn it |
|---|---|---|
| **Ollama** | Runs the free model on your laptop and on Kaggle | ollama.com, "Quickstart" |
| Python + `httpx` (or `requests`) | Our own simple bot: ask the model what to do → send the request to the decoy → log it | We write a 50-line starter together |
| **OpenCode** and **Goose** | The real agent programs for the final test, run headless | Each project's README, "local models / Ollama" section |
| **Kaggle notebook** (GPU T4 x2) | Where the 20+ test runs happen. Internet off before any bot starts. | See `STACK.md`, "Safety settings" |
| **pandas** + **matplotlib** | Turn run logs into `results/runs.csv` and one chart per metric | Kaggle's free "Pandas" and "Data Visualization" mini-courses |
| Google Sheets (optional) | Quick look at results with the team | — |

**Done looks like:** one command runs 10 sessions in a row unattended and writes one row per run to `round-2/results/runs.csv`.

## 4. AI defender + lure checker (Isaac)

| Tool | What for |
|---|---|
| Python + **pytest** | Lure checker: plain rules, test-first, with the 10 example lures from the Round 1 mockup |
| **scikit-learn** | Classifier: AI / human / script + model-family guess from log features |
| **Ollama** | Local model writes new lures; the checker approves or blocks each one |
| Jupyter on Kaggle | Train and score the classifier on the test runs |

## 5. Paper update, slides, judge Q&A, outreach

| Tool | What for | Notes |
|---|---|---|
| **Google Docs** | Paper update if Regionals asks for one | Start from [`round-1/submitted/`](../round-1/submitted/), not a blank page |
| **Zotero** (free) | Keep every citation in one library | Import from [`docs/research/references.md`](../docs/research/references.md) |
| **Google Slides** | The Regionals deck | One slide per rubric criterion is a good skeleton |
| **OBS Studio** (free) | Record a **backup demo video** in case the live demo fails during the online presentation | Record it after the Feb 14 code freeze |
| Google Docs "Q&A bank" | Every hard question a judge could ask, plus our answer (e.g. "Why free models?" "Is this legal?") | Practice it in 2 mock talks |
| Gmail drafts | Hospital IT outreach for Nationals | **The mentor reviews each email before it's sent.** Never use a real hospital's name in the product. |

## 6. Shared habits

- One task = one GitHub Issue on the board = one branch = one small pull request.
- Weekly 20-minute check-in: what got done, what's blocked, who needs help.
- Never commit passwords, API keys, real patient data, or big files (see `CONTRIBUTING.md`).
