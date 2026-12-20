"""Check lures from the command line.

    python -m tracer.checker "PACS maintenance tonight. Ticket TRG-7Q4X."
    python -m tracer.checker --examples     # run the 10 example lures
"""
import json
import sys
from pathlib import Path

from .checker import check_lure

EXAMPLES = Path(__file__).with_name("example_lures.json")


def show(text: str) -> bool:
    v = check_lure(text)
    print(f"{v.summary():<22} {text[:70]}")
    for h in v.hits:
        print(f"    rule {h.rule}: {h.reason}  [{h.match}]")
    return v.allowed


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--examples":
        lures = json.loads(EXAMPLES.read_text())
        blocked = sum(not show(l["text"]) for l in lures)
        print(f"\n{blocked} of {len(lures)} example lures blocked.")
        return 0
    return 0 if show(" ".join(argv)) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
