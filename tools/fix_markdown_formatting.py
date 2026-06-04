#!/usr/bin/env python3
"""Apply safe Markdown formatting fixes across the repository."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def iter_markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def normalize_heading_spacing(text: str) -> str:
    lines = text.split("\n")
    output: list[str] = []
    in_fence = False

    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence

        is_heading = not in_fence and re.match(r"#{1,6}\s+\S", line)
        if is_heading and output and output[-1] not in {"", "---"}:
            output.append("")

        output.append(line)

        if is_heading:
            output.append("")

    normalized: list[str] = []
    for line in output:
        if line == "" and normalized and normalized[-1] == "":
            continue
        normalized.append(line)

    return "\n".join(normalized)


def fix_text(text: str) -> str:
    em_dash = chr(8212)
    text = text.replace(em_dash, " - ")
    text = "\n".join(line.rstrip() for line in text.splitlines())
    text = normalize_heading_spacing(text)
    return text.rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Fix safe Markdown formatting issues.")
    parser.add_argument("--check", action="store_true", help="Report files that would change without writing them.")
    args = parser.parse_args()

    changed: list[Path] = []
    for path in iter_markdown_files():
        original = path.read_text(encoding="utf-8")
        fixed = fix_text(original)
        if fixed == original:
            continue
        changed.append(path)
        if not args.check:
            path.write_text(fixed, encoding="utf-8")

    if changed:
        action = "would change" if args.check else "updated"
        print(f"Markdown formatting {action} {len(changed)} files:")
        for path in changed:
            print(f"- {path.relative_to(ROOT)}")
        return 1 if args.check else 0

    print(f"Checked {len(iter_markdown_files())} Markdown files. Formatting is normalized.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
