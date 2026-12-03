from passaudit.strength import check_strength, estimate_entropy


def test_common_password_is_very_weak():
    r = check_strength("password123")
    assert r.is_weak and r.score < 20
    assert any("common" in i for i in r.issues)


def test_leetspeak_is_caught():
    assert check_strength("P@ssw0rd").is_weak


def test_sequences_and_repeats_flagged():
    issues = check_strength("abc111zzz").issues
    assert any("sequence" in i for i in issues)
    assert any("repeated" in i for i in issues)


def test_digits_only_flagged():
    assert "digits only" in check_strength("90817263").issues


def test_strong_password_scores_high():
    r = check_strength("t7#Lq!9vXr@2mZb8")
    assert r.score >= 80 and not r.issues


def test_longer_is_stronger():
    assert check_strength("vK9#mQ2$xL7!pR4&wT").score > check_strength("vK9#mQ2$").score


def test_entropy_empty_is_zero():
    assert estimate_entropy("") == 0.0
