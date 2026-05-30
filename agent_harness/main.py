from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from .validator import ValidationError, validate_file

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates"


def cmd_validate(args: argparse.Namespace) -> int:
    try:
        warnings = validate_file(args.path)
    except ValidationError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"OK: {args.path}")
    for warning in warnings:
        print(f"WARN: {warning}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    target = Path(args.repo).resolve()
    if not target.exists():
        print(f"FAIL: target does not exist: {target}", file=sys.stderr)
        return 1
    if not target.is_dir():
        print(f"FAIL: target is not a directory: {target}", file=sys.stderr)
        return 1

    copied = []
    for src in TEMPLATE_DIR.rglob("*"):
        if src.is_dir():
            continue
        rel = src.relative_to(TEMPLATE_DIR)
        dst = target / rel
        if dst.exists() and not args.force:
            print(f"skip existing: {rel}")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append(str(rel))
    print(f"initialized harness in {target}")
    for rel in copied:
        print(f"copied: {rel}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-harness")
    sub = parser.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate", help="validate feature_list.json")
    v.add_argument("path", nargs="?", default="feature_list.json")
    v.set_defaults(func=cmd_validate)
    i = sub.add_parser("init", help="copy harness templates into a repo")
    i.add_argument("repo")
    i.add_argument("--force", action="store_true", help="overwrite existing files")
    i.set_defaults(func=cmd_init)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)
