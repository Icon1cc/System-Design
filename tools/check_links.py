#!/usr/bin/env python3
"""Validate local Markdown links in this repository."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
EXTERNAL_SCHEMES = {"http", "https", "mailto", "tel"}


def iter_markdown_files() -> list[Path]:
    return sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts
    )


def is_ignored_target(target: str) -> bool:
    target = target.strip()
    if not target or target.startswith("#"):
        return True
    parsed = urlparse(target)
    if parsed.scheme in EXTERNAL_SCHEMES:
        return True
    return False


def normalize_target(raw: str) -> str:
    target = raw.strip().strip('"').strip("'")
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    return target


def validate_link(md_file: Path, raw_target: str) -> str | None:
    target = normalize_target(raw_target)
    if is_ignored_target(target):
        return None

    file_part = target.split("#", 1)[0]
    if not file_part:
        return None

    candidate = (md_file.parent / unquote(file_part)).resolve()
    try:
        candidate.relative_to(ROOT)
    except ValueError:
        return f"{md_file.relative_to(ROOT)} -> {target} escapes repository root"

    if candidate.exists():
        return None

    return f"{md_file.relative_to(ROOT)} -> {target} is broken"


def main() -> int:
    broken: list[str] = []
    for md_file in iter_markdown_files():
        text = md_file.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            error = validate_link(md_file, match.group(1))
            if error:
                broken.append(error)

    if broken:
        print("Broken local Markdown links found:")
        for item in broken:
            print(f"- {item}")
        return 1

    print(f"Checked {len(iter_markdown_files())} Markdown files. No broken local links found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
