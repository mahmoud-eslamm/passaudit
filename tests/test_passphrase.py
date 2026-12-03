import pytest

from passaudit.passphrase import entropy_bits, generate_passphrase
from passaudit.wordlist import WORDS


def test_word_count_and_separator():
    assert len(generate_passphrase(6, ".").split(".")) == 6


def test_words_come_from_list():
    assert all(w in WORDS for w in generate_passphrase(5).split("-"))


def test_options():
    p = generate_passphrase(4, capitalize=True, add_digit=True)
    assert all(w[0].isupper() for w in p.split("-"))
    assert sum(c.isdigit() for c in p) == 1


def test_too_few_words():
    with pytest.raises(ValueError):
        generate_passphrase(2)


def test_unique_outputs():
    assert len({generate_passphrase(5) for _ in range(50)}) == 50


def test_entropy_grows():
    assert entropy_bits(6) > entropy_bits(5)
