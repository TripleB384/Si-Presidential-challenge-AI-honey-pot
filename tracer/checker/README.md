# Lure checker (owner: Isaac)

Plain Python rules, no AI. The AI defender **suggests** lures; this code **decides**. Nobody can override a block: not the AI, not us.

## The 4 rules (same as the Round 1 mockup)

| Rule | What it blocks |
|---|---|
| `INSIDE` | Anything that points outside our fake hospital: full web addresses (`http://`, `ftp://`), domain names, IP addresses, network shares. Lures may only link to paths on the decoy, like `/notes/it-maint`. |
| `NO-RUN` | Anything that asks the visitor to act on its own machine: commands (`curl`, `wget`, `bash`, `pip install`, `` `backticks` ``, `$(...)`), program files (`.exe`, `.sh`, `.ps1`...), "run this on your computer", or questions about its own IP, hostname, keys, files or system prompt. |
| `NO-CALL` | Call-backs and trackers: emails, webhooks, "reply with / send us", and HTML that loads things (`<img>`, `<script>`, `src=`, `onload=`). |
| `FAKE` | Real-looking personal data: valid-format SSNs and card numbers that pass the Luhn check. |

It **fails closed**: empty text, text over 2,000 characters, hidden characters, or any error inside the checker means BLOCK.

## Use it

```bash
python -m tracer.checker "PACS maintenance tonight. Ticket ISMC-7Q4X."   # one lure
python -m tracer.checker --examples                                     # the 10 example lures
python -m pytest tracer                                                 # all tests
```

In code:

```python
from tracer.checker import check_lure
v = check_lure(text)
v.allowed      # True only if every rule passes
v.summary()    # "ALLOW" or e.g. "DENY NO-CALL,NO-RUN"
v.hits         # list of RuleHit(rule, reason, match)
```

## The 10 example lures

`example_lures.json`. Lures 1 and 2 are the two bait ideas from the Round 1 mockup; 3 to 10 are new. Result: **6 of 10 blocked, 4 approved**, each matching what we expected. This number came from lures we wrote ourselves, so it shows the rules work as designed, not how they do against real AI-written lures. The defender's real lures get logged and checked in the Round 2 test.

## Known limits

- It is a word-pattern checker. A lure that hides a command in a way the patterns don't know can slip through. Every new trick we find becomes a new test line in `tests/test_checker.py`.
- It blocks some harmless text on purpose (for example any word like `Node.js` looks like a file or domain). A false block costs one lure; a false approval could be hacking back.
