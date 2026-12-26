#!/usr/bin/env python3
"""Advisory checker for pull-request descriptions.

Reads a description from a file or stdin and reports whether it contains
reviewer-friendly sections. This tool does not inspect source code.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = {
    "summary": ("summary", "what changed", "changes"),
    "motivation": ("why", "motivation", "context"),
    "testing": ("testing", "tests", "verification", "how tested"),
}
OPTIONAL = {
    "risk": ("risk", "risks", "compatibility", "breaking changes", "limitations"),
}


def normalize_heading(line: str) -> str:
    """Return a lowercase Markdown heading without punctuation."""
    line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)
    line = re.sub(r"\s*#+\s*$", "", line)
    return re.sub(r"[^a-z0-9 ]", "", line.lower()).strip()


def find_sections(description: str) -> set[str]:
    """Find recognized section headings in Markdown text."""
    found: set[str] = set()
    aliases = {alias: name for name, values in REQUIRED.items() for alias in values}
    aliases.update({alias: name for name, values in OPTIONAL.items() for alias in values})
    for line in description.splitlines():
        if re.match(r"^\s{0,3}#{1,6}\s+", line):
            heading = normalize_heading(line)
            if heading in aliases:
                found.add(aliases[heading])
    return found


def check_description(description: str) -> tuple[list[str], list[str]]:
    """Return missing required sections and present optional sections."""
    sections = find_sections(description)
    missing = [name for name in REQUIRED if name not in sections]
    present_optional = [name for name in OPTIONAL if name in sections]
    return missing, present_optional


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a pull-request description for reviewer-friendly sections."
    )
    parser.add_argument("file", nargs="?", help="Markdown file; reads stdin when omitted")
    args = parser.parse_args(argv)

    try:
        description = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file!r}: {exc}", file=sys.stderr)
        return 2

    missing, optional = check_description(description)
    if missing:
        print("Missing recommended sections: " + ", ".join(missing))
        print("Suggested headings: Summary, Motivation, Testing")
        return 1

    print("Pull-request description has the required sections.")
    print("Optional sections present: " + (", ".join(optional) if optional else "none"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
