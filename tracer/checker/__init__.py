"""Plain-code lure checker. See checker.py for the rules."""
from .checker import RuleHit, Verdict, check_lure

__all__ = ["check_lure", "Verdict", "RuleHit"]
