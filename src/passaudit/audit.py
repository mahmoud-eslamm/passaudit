"""Audit a file of passwords (one per line): weak and duplicate detection."""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from .strength import StrengthResult, check_strength


@dataclass
class AuditReport:
    total: int = 0
    weak: list[tuple[int, StrengthResult]] = field(default_factory=list)
    duplicates: dict[str, list[int]] = field(default_factory=dict)
    average_score: float = 0.0

    def to_dict(self, reveal: bool = False) -> dict:
        """Serialisable report. Passwords are masked unless `reveal` is True."""
        return {
            "total": self.total,
            "average_score": round(self.average_score, 1),
            "weak": [
                {"line": n, "score": r.score, "label": r.label, "issues": r.issues}
                for n, r in self.weak
            ],
            "duplicates": [
                {"password": pw if reveal else mask(pw), "lines": lines}
                for pw, lines in self.duplicates.items()
            ],
        }

    def to_json(self, reveal: bool = False) -> str:
        return json.dumps(self.to_dict(reveal), indent=2, ensure_ascii=False)

    def to_text(self, reveal: bool = False) -> str:
        lines = [f"Passwords checked : {self.total}", f"Average score     : {self.average_score:.1f}/100"]
        lines.append(f"Weak passwords    : {len(self.weak)}")
        for n, r in self.weak:
            lines.append(f"  line {n}: {r.label} ({r.score}) - {'; '.join(r.issues) or 'low entropy'}")
        lines.append(f"Duplicate groups  : {len(self.duplicates)}")
        for pw, nums in self.duplicates.items():
            shown = pw if reveal else mask(pw)
            lines.append(f"  {shown} used on lines {', '.join(map(str, nums))}")
        return "\n".join(lines)


def mask(password: str) -> str:
    """Hide all but the first character, e.g. 'hunter2' -> 'h******'."""
    return password[:1] + "*" * max(len(password) - 1, 0)


def audit_passwords(passwords: Iterable[str]) -> AuditReport:
    """Audit an iterable of passwords. Blank lines are skipped, line numbers kept."""
    report = AuditReport()
    seen: dict[str, list[int]] = {}
    scores: list[int] = []
    for number, raw in enumerate(passwords, start=1):
        pw = raw.rstrip("\r\n")
        if not pw.strip():
            continue
        result = check_strength(pw)
        scores.append(result.score)
        seen.setdefault(pw, []).append(number)
        if result.is_weak:
            report.weak.append((number, result))
    report.total = len(scores)
    report.average_score = sum(scores) / len(scores) if scores else 0.0
    report.duplicates = {pw: nums for pw, nums in seen.items() if len(nums) > 1}
    return report


def audit_file(path: str | Path) -> AuditReport:
    """Read a UTF-8 text file (one password per line) and audit it."""
    with open(path, encoding="utf-8") as handle:
        return audit_passwords(handle)
