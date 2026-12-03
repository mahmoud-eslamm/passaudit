"""Static data: common passwords, dictionary words and keyboard sequences."""

from __future__ import annotations

COMMON_PASSWORDS: frozenset[str] = frozenset(
    """
    password password1 password123 123456 1234567 12345678 123456789 1234567890
    qwerty qwerty123 qwertyuiop abc123 111111 000000 123123 letmein welcome
    admin administrator login iloveyou monkey dragon master sunshine princess
    football baseball superman batman trustno1 passw0rd p@ssw0rd p@ssword
    zaq12wsx 1q2w3e4r 1qaz2wsx asdfgh asdfghjkl zxcvbnm changeme default
    secret hello hello123 freedom whatever shadow michael jordan hunter
    """.split()
)

DICTIONARY_WORDS: frozenset[str] = frozenset(
    """
    password admin login welcome secret master dragon monkey shadow summer
    winter spring autumn love hello house music world green blue black white
    football soccer hockey tiger eagle wolf lion cyber hacker computer
    internet server user guest test demo cloud river mountain ocean planet
    """.split()
)

KEYBOARD_ROWS: tuple[str, ...] = ("qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890")

# Common leetspeak substitutions used to disguise words.
LEET_MAP: dict[str, str] = {
    "0": "o", "1": "l", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s", "!": "i",
}
