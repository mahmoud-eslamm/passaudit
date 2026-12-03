"""Password strength analysis: entropy estimate, weak patterns and a 0-100 score."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field

from .data import COMMON_PASSWORDS, DICTIONARY_WORDS, KEYBOARD_ROWS, LEET_MAP

LABELS = ((20, "very weak"), (40, "weak"), (60, "fair"), (80, "strong"), (101, "very strong"))


@dataclass(frozen=True)
class StrengthResult:
    """Outcome of analysing one password."""

    score: int
    label: str
    entropy_bits: float
    issues: list[str] = field(default_factory=list)

    @property
    def is_weak(self) -> bool:
        return self.score < 40


def charset_size(password: str) -> int:
    """Size of the character pool the password appears to draw from."""
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"\d", password):
        size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        size += 33
    return size


def estimate_entropy(password: str) -> float:
    """Naive entropy: length * log2(pool size). An upper bound, before penalties."""
    pool = charset_size(password)
    return len(password) * math.log2(pool) if pool else 0.0


def _has_sequence(password: str, run: int = 3) -> bool:
    """True if the password has `run`+ consecutive chars (abc, 321, qwe...)."""
    lowered = password.lower()
    for i in range(len(lowered) - run + 1):
        chunk = lowered[i : i + run]
        codes = [ord(c) for c in chunk]
        step = codes[1] - codes[0]
        if step in (1, -1) and all(codes[j + 1] - codes[j] == step for j in range(run - 1)):
            return True
        for row in KEYBOARD_ROWS:
            if chunk in row or chunk in row[::-1]:
                return True
    return False


def _has_repeats(password: str, run: int = 3) -> bool:
    return re.search(r"(.)\1{%d,}" % (run - 1), password) is not None


def _unleet(password: str) -> str:
    return "".join(LEET_MAP.get(c, c) for c in password.lower())


def find_issues(password: str) -> list[str]:
    """List human-readable reasons the password is weak."""
    issues: list[str] = []
    lowered = password.lower()
    plain = _unleet(password)
    if not password:
        return ["empty password"]
    if lowered in COMMON_PASSWORDS or plain in COMMON_PASSWORDS:
        issues.append("appears in common-password lists")
    if len(password) < 8:
        issues.append("shorter than 8 characters")
    elif len(password) < 12:
        issues.append("shorter than 12 characters")
    if any(w in lowered or w in plain for w in DICTIONARY_WORDS):
        issues.append("contains a dictionary word")
    if _has_sequence(password):
        issues.append("contains a sequence (abc, 123, qwe...)")
    if _has_repeats(password):
        issues.append("contains repeated characters (aaa)")
    if password.isdigit():
        issues.append("digits only")
    elif password.isalpha():
        issues.append("letters only")
    if re.fullmatch(r".*(19|20)\d{2}", password):
        issues.append("ends with a year")
    return issues


def check_strength(password: str) -> StrengthResult:
    """Score a password from 0 (terrible) to 100 (excellent)."""
    issues = find_issues(password)
    entropy = estimate_entropy(password)
    # Each weakness removes a share of the entropy; common passwords are capped hard.
    penalty = 0.0
    for issue in issues:
        if "common-password" in issue:
            penalty += 1.0
        elif issue.startswith("shorter than 8"):
            penalty += 0.3
        elif issue.startswith("shorter than 12"):
            penalty += 0.05
        else:
            penalty += 0.2
    effective = max(0.0, entropy * (1 - min(penalty, 1.0)))
    score = min(100, int(effective / 80 * 100))  # 80 effective bits == full marks
    label = next(name for limit, name in LABELS if score < limit)
    return StrengthResult(score, label, round(entropy, 1), issues)
