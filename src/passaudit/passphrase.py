"""Cryptographically secure passphrase generation."""

from __future__ import annotations

import math
import secrets

from .wordlist import WORDS


def entropy_bits(num_words: int, wordlist_size: int = len(WORDS), digit: bool = False) -> float:
    """Entropy of a passphrase: each word adds log2(list size) bits (+3.3 for a digit)."""
    bits = num_words * math.log2(wordlist_size)
    return bits + (math.log2(10) if digit else 0.0)


def generate_passphrase(
    num_words: int = 5,
    separator: str = "-",
    capitalize: bool = False,
    add_digit: bool = False,
) -> str:
    """Return a random passphrase using the `secrets` module (never `random`)."""
    if num_words < 3:
        raise ValueError("use at least 3 words")
    chosen = [secrets.choice(WORDS) for _ in range(num_words)]
    if capitalize:
        chosen = [w.capitalize() for w in chosen]
    if add_digit:
        chosen[secrets.randbelow(num_words)] += str(secrets.randbelow(10))
    return separator.join(chosen)
