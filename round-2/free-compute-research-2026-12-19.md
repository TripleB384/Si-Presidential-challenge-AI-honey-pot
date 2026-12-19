# Free ways to run bigger AI models for the TRIAGE test (Dec 19, 2026)

Free limits change often. Check each one again before relying on it.

## 1. Your 8 GB Mac (the baseline)
- On an 8 GB Mac the GPU can use about 5.3 GB, so a **4B model (Qwen3.5 4B, about 2.6 GB)** fits and a 9B model doesn't. The theoretical ceiling is about 24 to 37 tokens/sec. ([openclawdc](https://openclawdc.com/blog/best-local-llms-8gb-ram/))
- The same source warns that 4B models "drift after a few rounds" of tool calls, which matters because our attacker bots make lots of tool calls.
- Verdict: fine for building and quick tests. Weak for realistic attacker bots.

## 2. Free cloud GPUs (run open models yourself)
| Option | GPU | Free allowance | Notes |
|---|---|---|---|
| **Kaggle Notebooks** | 2× NVIDIA T4, 16 GB each | About 30 GPU hours/week (from user reports, not official), 12 h sessions | No card; phone check. "Save & Run All" runs in the background. P100 retired Sep 2026. |
| Google Colab (free) | 1× T4, about 15 GB | Not published; can be refused when busy | No card. An 8B model (Qwen3 8B) runs on Ollama ([YouTube tutorial](https://www.youtube.com/watch?v=3W8cfTMr2zs)). |
| Lightning AI (free) | Interruptible GPU | About 30 credits (one video says about 50 interruptible GPU hours; not confirmed) | Files persist; restarts every 4 h. Fastero says the free tier is CPU only, so the sources conflict. |
| Hugging Face ZeroGPU | 48 GB, half a Blackwell card | 5 min/day free | Too short for us. |
| Modal Starter | T4 to H100 | $30/month of compute | **Needs a card on file.** Skip under the free-only rule. |
| SageMaker Studio Lab | 1 GPU | 4 h/day | **Closed to new users since Jul 30, 2026.** |
Sources: [Fastero, checked Dec 11 2026](https://fastero.com/blog/free-gpu), [YouTube: Colab vs Kaggle vs Lightning](https://www.youtube.com/watch?v=VSU9vgUymzE), [YouTube: 32 GB VRAM free](https://www.youtube.com/watch?v=JDATIsHNW1o), [YouTube: Ollama on Kaggle](https://www.youtube.com/watch?v=VD9s86Ho3yg).

**Best fit: Kaggle.** Two T4s let the attacker model run on one GPU and the defender model on the other, each up to about 14B at 4-bit quantization (my estimate from 16 GB VRAM; not tested). Put the decoy, the bots and the defender all in one notebook, so nothing gets exposed to the internet. A notebook run also leaves a clean record for judges.
- [TBD verify] Kaggle notebooks probably can't run Docker, so the decoy would run as a plain Python process there.
- [TBD verify] Kaggle's acceptable-use rules on running attack-style agents, even against our own decoy inside the notebook. I couldn't read the policy page (it loads empty).

## 3. Free hosted APIs (someone else runs big open models)
| Provider | Big models | Free limit | Notes |
|---|---|---|---|
| Cerebras | gpt-oss-120b, others | About 1M tokens/day, 30 req/min | No card (one Oct 2026 post says new users now get a $5 trial that needs a card, so the sources conflict) |
| Groq | Llama 3.3 70B, gpt-oss | 30 req/min, about 1,000 req/day | No card |
| OpenRouter | Various free models | 20 req/min, 50 req/day | 1,000/day needs a $10 top-up (not free) |
| NVIDIA NIM | Nemotron, Llama | About 1,000/day | No card |
| Google AI Studio | Gemma (open), Gemini | Varies | **Free-tier prompts may be used for training** (outside EU/UK) |
| GitHub Models | Llama, Phi, others | 150 to 1,000/day | Tier depends on your account |
Sources: [OpenRouter comparison, updated Sep 2026](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/); posts on X by [@_vmlops](https://x.com/_vmlops/status/2073603905800310811), [@zefirium](https://x.com/zefirium/status/2082110062110113905) and [@awe0_io (Oct 21, 2026)](https://x.com/awe0_io/status/2113964754134028323).

**Risks:**
- These are the closest match to what real attackers use, which makes the test more realistic.
- Provider rules on attack-style use, even against your own sandbox, are [TBD verify]. A ban mid-test would hurt.
- Daily caps limit how many runs we get. 20 runs × many steps could hit 1,000 requests/day.
- Hosted models may refuse attack goals. That's a finding, but it can also stall the test.

## 4. Student programs
- The GitHub Student Developer Pack and Azure for Students exist, but student cloud credits mostly don't include GPUs by default (Fastero: AWS default GPU quota 0; Azure free accounts have no GPUs). Most need a college or school verification. [TBD for high school]

## Social media note
- Reddit search is blocked from my tools (the site refuses automated access), so no Reddit threads are in here.
- X and YouTube results are included above.
- Hacker News had only small "Show HN" tools for pooling free API tiers (for example, Freelm, Dec 9, 2026), and no strong discussion.
