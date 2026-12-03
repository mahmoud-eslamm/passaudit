from passaudit.cli import main


def test_check_weak_exit_code(capsys):
    assert main(["check", "123456"]) == 1
    assert "very weak" in capsys.readouterr().out


def test_check_strong(capsys):
    assert main(["check", "t7#Lq!9vXr@2mZb8"]) == 0


def test_audit_missing_file(capsys):
    assert main(["audit", "nope.txt"]) == 2


def test_audit_json(tmp_path, capsys):
    f = tmp_path / "p.txt"
    f.write_text("password\n")
    assert main(["audit", str(f), "--json"]) == 1
    assert '"weak"' in capsys.readouterr().out


def test_generate(capsys):
    assert main(["generate", "-n", "3"]) == 0
    assert len(capsys.readouterr().out.strip().splitlines()) == 3
