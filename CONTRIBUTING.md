# How we work in this repo

Five people (4 students + mentor). These rules keep us from overwriting each other.

## Branches

- **`main` is always clean and working.** Nobody pushes to `main` directly. Everything gets there through a pull request (PR).
- **One short branch per piece of work.** Start it from the latest `main`. Name it `area/what-you-are-doing`:

  | Area | Example branch | Folder |
  |---|---|---|
  | `decoy` | `decoy/patient-portal` | `decoy/` |
  | `agents` | `agents/local-swarm-runner` | `agents/` |
  | `tracer` | `tracer/lure-checker` | `tracer/` |
  | `round2` | `round2/slides-v1` | `round-2/` |
  | `docs` | `docs/new-sources` | `docs/` |

- **Never edit `round-1/` or any `code-snapshot/` folder.** They are frozen records.

- **Small PRs.** One PR = one thing that works. Aim for under a day of work. Big PRs are hard to review and cause conflicts.
- **Stay in your folder.** If you need to change someone else's folder, tell them first.
- **No force pushes** (`git push --force`) and no rewriting history on a shared branch.
- **Delete your branch after its PR merges** (GitHub shows a button).

## The daily loop

```bash
git checkout main
git pull                                   # get everyone's latest work
git checkout -b decoy/patient-portal       # new branch for today's task
# ...work...
git add decoy/
git commit -m "Add patient portal login page"
git push -u origin decoy/patient-portal
```

Then open a PR on GitHub into `main`. One teammate reads it and approves. Then merge.

If `main` moved while you worked: `git pull origin main` on your branch, fix any conflicts, push again.

## Before you open a PR

- It runs. For Python: the script and its tests run without errors. For the decoy: `docker compose up` starts cleanly.
- The PR description says **what changed** and **how you checked it** (a test, a screenshot, a number).
- No secrets and no big files (see below).

## Never commit

- **Passwords, API keys, tokens, Wi-Fi passwords.** Put them in a `.env` file. `.env` is in `.gitignore`, so git skips it. If you commit a key by accident, tell the team right away and make a new key. Deleting the file is not enough, because git keeps history.
- **Big files** (full Synthea output, raw session logs, anything over ~5 MB). Write down how to regenerate them instead.
- **Real patient data or personal info** of any kind. Synthea synthetic patients only.
- **Anything that could attack a system we don't own.** Swarm targets must be our own decoy.

## Commit messages

Say what the change does, in plain words: `Add guard rate limit to Pi agent`, not `update` or `fix stuff`.

## AI tools

You can use Claude, ChatGPT, Copilot, etc. Write which one you used and for what in the PR description. We need this list for the PDF's AI-use disclosure, and skipping it can get us disqualified.
