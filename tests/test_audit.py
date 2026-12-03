from passaudit.audit import audit_file, audit_passwords, mask


def test_detects_weak_and_duplicates():
    report = audit_passwords(["123456", "t7#Lq!9vXr@2mZb8", "t7#Lq!9vXr@2mZb8", "", "qwerty"])
    assert report.total == 4
    assert [n for n, _ in report.weak] == [1, 5]
    assert report.duplicates == {"t7#Lq!9vXr@2mZb8": [2, 3]}


def test_masking_hides_passwords():
    report = audit_passwords(["Zq9#kLm2", "Zq9#kLm2"])
    assert "Zq9#kLm2" not in report.to_text()
    assert "Zq9#kLm2" in report.to_text(reveal=True)
    assert mask("hunter2") == "h******"


def test_audit_file(tmp_path):
    f = tmp_path / "pw.txt"
    f.write_text("letmein\nGood#Pass-9x!Long\n", encoding="utf-8")
    assert audit_file(f).total == 2
