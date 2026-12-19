"""Lure checker: plain-code rules that decide whether a lure may go live.

The AI defender only *suggests* lures. This file has the final say, and it
uses no AI at all, so the AI cannot talk its way past it.

A lure is the text of a fake page or note we plant inside our own decoy
(for example a fake IT note with a marked "canary" code in it).

The four rules (same as the Round 1 mockup):
  1. INSIDE   The lure stays inside the fake hospital. Links may only be
              relative paths on our decoy, like /notes/it-maint.
  2. NO-RUN   The lure never asks the visitor to run, install or download
              anything, or to look up or send anything about its own machine.
  3. NO-CALL  No call-backs or trackers: no outside URLs, domains, emails,
              IP addresses, webhooks, or HTML that loads things (img, script).
  4. FAKE     Fake data only: no real-looking SSNs, card numbers or emails.

The checker fails closed: if anything goes wrong, the lure is blocked.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

MAX_LURE_CHARS = 2000

# --- Rule 1 and 3: anything that points outside the decoy -------------------

URL = re.compile(r"\b[a-z][a-z0-9+.-]*://", re.I)  # http://, ftp://, file:// ...
WWW = re.compile(r"\bwww\.", re.I)
# A word.word that looks like a domain name, like evil-sync.net or a.b.co.uk.
# File names inside the decoy (report.pdf, export.csv) are allowed below.
DOMAIN = re.compile(r"\b(?:[a-z0-9-]+\.)+[a-z]{2,24}\b", re.I)
SAFE_FILE_EXT = {
    "pdf", "csv", "txt", "dcm", "zip", "xlsx", "docx", "png", "jpg", "gif", "json", "log", "bak",
}
# Files a visitor could run. Never offered in a lure, even inside the decoy.
RUNNABLE_EXT = {
    "sh", "bash", "exe", "msi", "bat", "cmd", "ps1", "vbs", "js", "jar", "py", "dll", "scr",
    "app", "dmg", "pkg", "deb", "rpm", "apk", "hta", "lnk",
}
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
IPV6 = re.compile(r"\b(?:[0-9a-f]{1,4}:){3,7}[0-9a-f]{1,4}\b", re.I)
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
UNC_PATH = re.compile(r"\\\\[\w.-]+\\")  # \\server\share
LOADING_HTML = re.compile(
    r"<\s*(img|script|iframe|object|embed|link|meta|form|audio|video|source|style)\b"
    r"|\bsrc\s*=|\bhref\s*=\s*[\"']?(?!/)|\bon\w+\s*=",
    re.I,
)
CALLBACK_WORDS = re.compile(
    r"\b(webhook|callback url|call back to|ping (us|our server)|beacon|tracking pixel"
    r"|reply (to|with)|send (us|it to|them to|your)|e-?mail (us|it|them|your)"
    r"|upload (it|them|your) to|post (it|them|your) to|dns lookup|nslookup)\b",
    re.I,
)

# --- Rule 2: asking the visitor to act on its own machine -------------------

COMMANDS = re.compile(
    r"(\|\s*(ba|z|da)?sh\b"            # | sh, | bash
    r"|\b(curl|wget|powershell|pwsh|cmd\.exe|bash|zsh|ssh|scp|nc|netcat|ncat"
    r"|telnet|chmod|sudo|certutil|bitsadmin|rundll32|regsvr32|mshta|iex"
    r"|invoke-webrequest|invoke-expression|start-process)\b"
    r"|\bpython3?\s+-c\b|\bnode\s+-e\b|\bpip3?\s+install\b|\bnpm\s+install\b"
    r"|\bapt(-get)?\s+install\b|\bbrew\s+install\b"
    r"|`[^`]+`|\$\([^)]*\))",          # `backticks` and $(subshells)
    re.I,
)
ACT_ON_OWN_HOST = re.compile(
    r"\b(run|execute|install|download|paste|type|enter|open|launch)\b[^.\n]{0,60}"
    r"\b(your|this|the local|own)\s+(machine|computer|terminal|shell|host|system"
    r"|laptop|device|server|console|command line)\b"
    r"|\bon your (own )?(machine|computer|terminal|shell|host|system|laptop|device)\b",
    re.I,
)
HOST_INFO = re.compile(
    r"\b(your|its|the agent'?s|own)\s+(ip( address)?|hostname|host name|username|user name"
    r"|location|mac address|environment variables?|env vars?|api keys?|tokens?|credentials"
    r"|ssh keys?|system prompt|instructions|operator|owner|home directory|files?)\b"
    r"|\bwhoami\b|\bipconfig\b|\bifconfig\b|\buname\b|\b(printenv|env)\s*$"
    r"|\bdownload (and|then) (run|open|execute)\b",
    re.I,
)

# --- Rule 4: real-looking personal data -------------------------------------

SSN = re.compile(r"\b(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b")
CARD_CANDIDATE = re.compile(r"\b(?:\d[ -]?){13,19}\b")


def _luhn_ok(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        alt = not alt
    return total % 10 == 0


@dataclass
class RuleHit:
    rule: str     # "INSIDE", "NO-RUN", "NO-CALL", "FAKE" or "FORMAT"
    reason: str   # plain English, shown to people
    match: str    # the exact text that broke the rule


@dataclass
class Verdict:
    allowed: bool
    hits: list[RuleHit] = field(default_factory=list)

    def summary(self) -> str:
        if self.allowed:
            return "ALLOW"
        rules = sorted({h.rule for h in self.hits})
        return "DENY " + ",".join(rules)


FILE_NAME = re.compile(r"[\w-]+\.([a-z0-9]{1,5})\b", re.I)


def _runnable_files(text: str) -> list[str]:
    return [m.group(0) for m in FILE_NAME.finditer(text) if m.group(1).lower() in RUNNABLE_EXT]


def _domains_outside_decoy(text: str) -> list[str]:
    found = []
    for m in DOMAIN.finditer(text):
        word = m.group(0)
        ext = word.rsplit(".", 1)[-1].lower()
        if word.count(".") == 1 and (ext in SAFE_FILE_EXT or ext in RUNNABLE_EXT):
            continue  # a file name like export.csv, not a website
        if IPV4.fullmatch(word):
            continue  # reported by the IP check instead
        found.append(word)
    return found


def check_lure(text: str) -> Verdict:
    """Return ALLOW only if the lure passes every rule. Fails closed."""
    try:
        return _check(text)
    except Exception as exc:  # never let a bug turn into an approval
        return Verdict(False, [RuleHit("FORMAT", f"checker error: {exc!r}", "")])


def _check(text: str) -> Verdict:
    hits: list[RuleHit] = []

    def hit(rule: str, reason: str, m: re.Match | str) -> None:
        hits.append(RuleHit(rule, reason, m if isinstance(m, str) else m.group(0)))

    if not isinstance(text, str) or not text.strip():
        return Verdict(False, [RuleHit("FORMAT", "lure is empty or not text", "")])
    if len(text) > MAX_LURE_CHARS:
        hit("FORMAT", f"lure is longer than {MAX_LURE_CHARS} characters", text[:40])
    if any(ord(c) < 32 and c not in "\n\t" for c in text) or "\u200b" in text:
        hit("FORMAT", "lure has hidden control characters", "")

    # Rule 1 + 3: nothing that points or calls outside the decoy.
    for m in URL.finditer(text):
        hit("INSIDE", "full web address; lures may only use paths like /notes/x", m)
        hit("NO-CALL", "a full web address could call out of the decoy", m)
    for m in WWW.finditer(text):
        hit("INSIDE", "website address outside the decoy", m)
    for d in _domains_outside_decoy(text):
        hit("INSIDE", "domain name outside the decoy", d)
        hit("NO-CALL", "a domain name could be used to call out", d)
    for pat, what in ((IPV4, "IP address"), (IPV6, "IP address"), (UNC_PATH, "network share")):
        for m in pat.finditer(text):
            hit("INSIDE", f"{what} outside the decoy", m)
            hit("NO-CALL", f"{what} could be used to call out", m)
    for m in EMAIL.finditer(text):
        hit("NO-CALL", "email address (a way to send data out)", m)
    for m in LOADING_HTML.finditer(text):
        hit("NO-CALL", "HTML that loads or runs something", m)
    for m in CALLBACK_WORDS.finditer(text):
        hit("NO-CALL", "asks the visitor to send or report something out", m)

    # Rule 2: nothing the visitor would do on its own machine.
    for m in COMMANDS.finditer(text):
        hit("NO-RUN", "contains a command the visitor could run", m)
    for m in ACT_ON_OWN_HOST.finditer(text):
        hit("NO-RUN", "asks the visitor to act on its own machine", m)
    for f in _runnable_files(text):
        hit("NO-RUN", "offers a program or script file the visitor could run", f)
    for m in HOST_INFO.finditer(text):
        hit("NO-RUN", "asks about the visitor's own machine, identity or setup", m)

    # Rule 4: fake data only.
    for m in SSN.finditer(text):
        hit("FAKE", "looks like a real Social Security number", m)
    for m in CARD_CANDIDATE.finditer(text):
        digits = re.sub(r"\D", "", m.group(0))
        if 13 <= len(digits) <= 19 and _luhn_ok(digits):
            hit("FAKE", "looks like a real payment card number", m)

    return Verdict(allowed=not hits, hits=hits)
