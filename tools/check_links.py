#!/usr/bin/env python3
"""Validate local Markdown links and anchors in this repository."""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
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


def strip_code_fences(text: str) -> str:
    return FENCE_RE.sub("", text)


def slugify_heading(heading: str) -> str:
    heading = re.sub(r"\[[^\]]+\]\([^)]+\)", "", heading)
    heading = re.sub(r"`([^`]+)`", r"\1", heading)
    heading = heading.strip().lower()
    heading = re.sub(r"[^\w\s-]", "", heading)
    heading = re.sub(r"\s+", "-", heading)
    return heading.strip("-")


def anchors_for(md_file: Path) -> set[str]:
    text = strip_code_fences(md_file.read_text(encoding="utf-8"))
    anchors: set[str] = set()
    seen: dict[str, int] = {}

    for match in HEADING_RE.finditer(text):
        base = slugify_heading(match.group(2))
        if not base:
            continue
        count = seen.get(base, 0)
        seen[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")

    return anchors


def validate_link(md_file: Path, raw_target: str, anchor_cache: dict[Path, set[str]]) -> str | None:
    target = normalize_target(raw_target)
    if is_ignored_target(target):
        return None

    file_part, _, anchor = target.partition("#")
    if not file_part:
        return None

    candidate = (md_file.parent / unquote(file_part)).resolve()
    try:
        candidate.relative_to(ROOT)
    except ValueError:
        return f"{md_file.relative_to(ROOT)} -> {target} escapes repository root"

    if not candidate.exists():
        return f"{md_file.relative_to(ROOT)} -> {target} is broken"

    if anchor and candidate.suffix == ".md":
        anchors = anchor_cache.setdefault(candidate, anchors_for(candidate))
        if unquote(anchor) not in anchors:
            return f"{md_file.relative_to(ROOT)} -> {target} has a missing anchor"

    return None


def main() -> int:
    broken: list[str] = []
    markdown_files = iter_markdown_files()
    anchor_cache: dict[Path, set[str]] = {}

    for md_file in markdown_files:
        text = strip_code_fences(md_file.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            error = validate_link(md_file, match.group(1), anchor_cache)
            if error:
                broken.append(error)

    if broken:
        print("Broken local Markdown links found:")
        for item in broken:
            print(f"- {item}")
        return 1

    print(f"Checked {len(markdown_files)} Markdown files. No broken local links or anchors found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
