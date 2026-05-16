#!/usr/bin/env python3
"""Check that the installable runtime skill does not depend on repo-local files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


FORBIDDEN_PATTERNS = [
    r"\bresources/",
    r"\bhard_rules/",
    r"\brubrics/",
    r"\bcorpora/",
    r"\bdocs/",
    r"\bprompts/",
    r"\bsource_manifest\b",
    r"\bpaper_cards\b",
    r"\bpattern_synthesis\b",
    r"\b(read|load|consult|open)\s+(resources|hard_rules|rubrics|corpora|docs|prompts)\b",
]


def iter_text_files(root: Path) -> list[Path]:
    return [
        path
        for path in sorted(root.rglob("*"))
        if path.is_file() and path.suffix.lower() in {".md", ".yaml", ".yml", ".txt"}
    ]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify that a runtime skill package is self-contained."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default="dist/jhep-writing-director",
        help="Runtime skill directory to check.",
    )
    args = parser.parse_args()

    root = Path(args.target)
    if not root.exists() or not root.is_dir():
        print(f"Target is not a directory: {root}")
        return 2

    combined = re.compile("|".join(f"(?:{pat})" for pat in FORBIDDEN_PATTERNS), re.I)
    failures: list[str] = []

    for path in iter_text_files(root):
        for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if combined.search(line):
                failures.append(f"{path}:{line_no}: {line.strip()}")

    if failures:
        print("Runtime package is not self-contained:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Runtime package is self-contained: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
