# PassAudit

Small, dependency-free Python CLI for password security.
أداة Python خفيفة بدون مكتبات خارجية لفحص أمان الباسوردات.

- **check**: score a password 0-100 with reasons / تقييم قوة الباسورد مع الأسباب
- **audit**: scan a file (one password per line) for weak and duplicate entries / فحص ملف كامل وإظهار الضعيف والمكرر
- **generate**: secure passphrases using `secrets` / توليد passphrases قوية

## Install / التثبيت

```bash
git clone <repo-url> && cd passaudit
pip install .            # or: pip install -e ".[dev]"  for development
```

## Usage / الاستخدام

```bash
passaudit check                      # prompts, nothing saved in shell history
passaudit check 'P@ssw0rd'           # Score 0/100 (very weak): common password...
passaudit audit passwords.txt        # text report, duplicates masked
passaudit audit passwords.txt --json # JSON report
passaudit generate -w 5 -n 3 --capitalize --digit
```

Exit codes: `0` fine, `1` weak/duplicates found, `2` error (usable in CI/scripts).

## How scoring works / إزاي الـscore بيتحسب

1. Entropy estimate = `length x log2(character pool)`.
2. Penalties for: common-password lists (including leetspeak like `p@ssw0rd`), short length, dictionary words, sequences (`abc`, `123`, `qwe`), repeats (`aaa`), digits/letters only, trailing year.
3. Effective entropy of 80 bits = 100 points.

This is a heuristic estimate, not a guarantee. Tool bundled word lists are small on purpose; swap in a larger list (e.g. top-10k) in `data.py` for production use.
الـscore تقدير تقريبي مش ضمان، والقوائم المدمجة صغيرة عمدًا.

## Security notes / ملاحظات أمان

- Passphrases use `secrets` (CSPRNG), never `random`.
- Audit output masks passwords unless `--reveal` is passed.
- Nothing is sent over the network; everything runs locally.

## Project layout / هيكل المشروع

```
src/passaudit/
  strength.py    # entropy + weak-pattern analysis
  audit.py       # file audit, duplicate detection, reports
  passphrase.py  # secure passphrase generation
  wordlist.py    # word list
  data.py        # common passwords, dictionary, keyboard rows
  cli.py         # argparse interface
tests/           # pytest suite
```

## Tests

```bash
pip install -e ".[dev]" && pytest
```

## License

MIT
