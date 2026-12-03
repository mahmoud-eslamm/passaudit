"""Command-line interface: `passaudit check | audit | generate`."""

from __future__ import annotations

import argparse
import getpass
import sys
from typing import Sequence

from . import __version__
from .audit import audit_file
from .passphrase import entropy_bits, generate_passphrase
from .strength import check_strength


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="passaudit", description="Password strength and audit toolkit.")
    parser.add_argument("--version", action="version", version=f"passaudit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check", help="score a single password")
    check.add_argument("password", nargs="?", help="omit to be prompted (safer: not saved in shell history)")

    audit = sub.add_parser("audit", help="audit a file with one password per line")
    audit.add_argument("file")
    audit.add_argument("--json", action="store_true", help="output JSON")
    audit.add_argument("--reveal", action="store_true", help="show full duplicate passwords (masked by default)")

    gen = sub.add_parser("generate", help="generate secure passphrases")
    gen.add_argument("-w", "--words", type=int, default=5)
    gen.add_argument("-n", "--count", type=int, default=1)
    gen.add_argument("-s", "--separator", default="-")
    gen.add_argument("--capitalize", action="store_true")
    gen.add_argument("--digit", action="store_true", help="add one random digit")
    return parser


def _cmd_check(args: argparse.Namespace) -> int:
    password = args.password if args.password is not None else getpass.getpass("Password: ")
    result = check_strength(password)
    print(f"Score  : {result.score}/100 ({result.label})")
    print(f"Entropy: {result.entropy_bits} bits (before penalties)")
    for issue in result.issues:
        print(f" - {issue}")
    return 1 if result.is_weak else 0


def _cmd_audit(args: argparse.Namespace) -> int:
    try:
        report = audit_file(args.file)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    print(report.to_json(args.reveal) if args.json else report.to_text(args.reveal))
    return 1 if report.weak or report.duplicates else 0


def _cmd_generate(args: argparse.Namespace) -> int:
    try:
        for _ in range(args.count):
            print(generate_passphrase(args.words, args.separator, args.capitalize, args.digit))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"(~{entropy_bits(args.words, digit=args.digit):.0f} bits of entropy)", file=sys.stderr)
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    handlers = {"check": _cmd_check, "audit": _cmd_audit, "generate": _cmd_generate}
    return handlers[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
