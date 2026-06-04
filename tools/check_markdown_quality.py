#!/usr/bin/env python3
"""Check Markdown structure, naming, navigation, and repository hygiene."""
from __future__ import annotations

import os
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIR_NAMES = {
    ".git",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    "node_modules",
}

EXPECTED_ROOT_PUBLIC_FILES = {
    "README.md",
    "ROADMAP.md",
    "STUDY_PLAN.md",
    "INTERVIEW_GUIDE.md",
    "GLOSSARY.md",
    "REPO_INDEX.md",
    "LICENSE",
}
EXPECTED_TOOL_FILES = {
    "check_links.py",
    "check_markdown_quality.py",
    "fix_markdown_formatting.py",
    "generate_folder_readmes.py",
    "generate_repo_index.py",
    "improve_learning_content.py",
}
FORBIDDEN_ROOT_FILES = {
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "FAQ.md",
    "AGENTS.md",
}
BLOCKED_TERMS = (
    "".join(("Bi", "ble")),
    "".join(("Ult", "imate", " Guide")),
    "".join(("Mast", "er", " Guide")),
    "".join(("Ho", "ly", " Grail")),
    "".join(("Comp", "lete", " Guide")),
    "".join(("Ult", "imate", " Roadmap")),
    "".join(("Comp", "lete mastery")),
    "".join(("Guar", "anteed success")),
)
FORBIDDEN_TEXT_PATTERNS = (
    "lorem",
    "placeholder",
)
FORBIDDEN_TASK_MARKERS = (
    "TODO",
    "FIXME",
)
GENERIC_README_PHRASES = (
    "This folder turns broad system design knowledge into concrete decisions.",
    "Pick one file from this folder and summarize it in five minutes.",
    "A concise interview sentence is:",
    "Design a tiny service where",
    "matters matters",
    "Name the mechanism, the guarantee",
)

NUMBERED_MARKDOWN_RE = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
NAVIGATION_RE = re.compile(
    r"---\n"
    r"## Navigation\n\n"
    r"\[⬅ Previous\]\(([^)]+)\) \| "
    r"\[🏠 Home\]\(([^)]+)\) \| "
    r"\[➡ Next\]\(([^)]+)\)\s*$"
)

ROOT_README_HEADINGS = (
    "## Purpose",
    "## Who This Is For",
    "## How to Use This Repository",
    "## Table of Contents",
    "## Start Here",
    "## Beginner Path",
    "## Deep Study Path",
    "## Interview Preparation Path",
    "## Case Study Path",
    "## Mock Interview Path",
    "## Mermaid Roadmap",
    "## Folder Navigation",
    "## Recommended Reading Order",
    "## Progress Checklist",
    "## Quality Promise",
)

FOLDER_README_HEADINGS = (
    "## Overview",
    "## Why This Folder Matters",
    "## Who Should Read This Section",
    "## What to Know Before Starting",
    "## How to Study",
    "## Interview Focus",
    "## Practice Exercise",
    "## Mermaid Map",
    "## Recommended Reading Order",
    "## Files",
    "## What You Should Know After Finishing",
    "## Back to Root",
)

SECTION_PROFILES = {
    "concept": (
        ("intuition", ("## Intuition", "## Beginner-Friendly Intuition")),
        ("explanation", ("## Explanation", "## Formal Explanation")),
        ("why it matters", ("## Why It Matters", "## Why the Concept Matters in Real Jobs")),
        ("example", ("## Example", "## Real-World Example")),
        ("interview angle", ("## Interview Angle",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "case-study": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("functional requirements", ("## Functional Requirements",)),
        ("non-functional requirements", ("## Non-Functional Requirements",)),
        ("api design", ("## API Design",)),
        ("data model", ("## Data Model",)),
        ("architecture", ("## High-Level Architecture",)),
        ("scaling", ("## Scaling Strategy",)),
        ("reliability", ("## Reliability Strategy",)),
        ("security", ("## Security Considerations",)),
        ("observability", ("## Observability",)),
        ("tradeoffs", ("## Tradeoffs",)),
        ("interview section", ("## Interview Explanation Script",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "lld-example": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("requirements", ("## Requirements",)),
        ("entities", ("## Entities",)),
        ("classes", ("## Classes",)),
        ("relationships", ("## Relationships",)),
        ("apis", ("## APIs",)),
        ("sequence diagram", ("## Sequence Diagram",)),
        ("extensibility", ("## Extensibility Points",)),
        ("interview angle", ("## Interview Angle",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "mock": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("interviewer prompt", ("## Interviewer Prompt",)),
        ("expected design", ("## Expected Design",)),
        ("scoring rubric", ("## Scoring Rubric",)),
        ("interview angle", ("## Interview Angle",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "quiz": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("questions", ("## Questions",)),
        ("answer key", ("## Answer Key and Explanations",)),
        ("interview angle", ("## Interview Angle",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "cheatsheet": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("core rules", ("## Core Rules",)),
        ("interview angle", ("## Interview Angle", "## Interview Moves")),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
    "template": (
        ("intuition", ("## Intuition",)),
        ("explanation", ("## Explanation",)),
        ("why it matters", ("## Why It Matters",)),
        ("example", ("## Example",)),
        ("usage", ("## When to Use This Template",)),
        ("interview angle", ("## Interview Angle",)),
        ("common mistakes", ("## Common Mistakes",)),
        ("mini exercise", ("## Mini Exercise",)),
    ),
}


def iter_markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if not any(part in IGNORED_DIR_NAMES for part in path.parts)
    )


def iter_content_dirs() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_dir()
        and not any(part in IGNORED_DIR_NAMES for part in path.parts)
        and path != ROOT
    )


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def headings_in(text: str) -> set[str]:
    return {
        line.strip()
        for line in text.splitlines()
        if line.startswith("#")
    }


def has_any_heading(text: str, candidates: tuple[str, ...]) -> bool:
    headings = headings_in(text)
    return any(candidate in headings for candidate in candidates)


def expected_home_link(path: Path) -> str:
    target = os.path.relpath(ROOT / "README.md", path.parent)
    return target.replace(os.sep, "/")


def profile_for(path: Path) -> str | None:
    if path.parent == ROOT or path.name == "README.md":
        return None

    parts = path.relative_to(ROOT).parts
    first = parts[0]
    if first == "case-studies":
        return "case-study"
    if parts[:2] == ("low-level-design", "examples"):
        return "lld-example"
    if first == "mocks":
        return "mock"
    if first == "quizzes":
        return "quiz"
    if first == "cheatsheets":
        return "cheatsheet"
    if first == "templates":
        return "template"
    return "concept"


def check_root_files(errors: list[str]) -> None:
    public_root_files = {
        path.name
        for path in ROOT.iterdir()
        if path.is_file() and (path.suffix == ".md" or path.name == "LICENSE")
    }

    missing = sorted(EXPECTED_ROOT_PUBLIC_FILES - public_root_files)
    unexpected = sorted(public_root_files - EXPECTED_ROOT_PUBLIC_FILES)
    forbidden = sorted(path.name for path in ROOT.iterdir() if path.name in FORBIDDEN_ROOT_FILES)

    for name in missing:
        errors.append(f"Missing expected root file: {name}")
    for name in unexpected:
        errors.append(f"Unexpected root Markdown or license file: {name}")
    for name in forbidden:
        errors.append(f"Forbidden root file still exists: {name}")


def check_blocked_text(markdown_files: list[Path], errors: list[str]) -> None:
    blocked_lower = tuple(term.lower() for term in BLOCKED_TERMS)
    forbidden_lower = tuple(pattern.lower() for pattern in FORBIDDEN_TEXT_PATTERNS)
    dash = chr(8212)

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for term in blocked_lower:
            if term in lowered:
                errors.append(f"{rel(path)} contains a blocked phrase")
        if dash in text:
            errors.append(f"{rel(path)} contains an em dash character")
        for pattern in forbidden_lower:
            if pattern in lowered:
                errors.append(f"{rel(path)} contains forbidden placeholder or task text: {pattern}")
        for marker in FORBIDDEN_TASK_MARKERS:
            if marker in text:
                errors.append(f"{rel(path)} contains forbidden task marker: {marker}")
        for phrase in GENERIC_README_PHRASES:
            if phrase.lower() in lowered:
                errors.append(f"{rel(path)} contains repeated generic README wording")
        if text.count("```") % 2 != 0:
            errors.append(f"{rel(path)} has an unclosed code fence")


def check_root_readme(errors: list[str]) -> None:
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    first_line = text.splitlines()[0] if text.splitlines() else ""
    if first_line != "# System Design":
        errors.append("README.md title must be exactly '# System Design'")

    for heading in ROOT_README_HEADINGS:
        if heading not in text:
            errors.append(f"README.md is missing {heading}")

    if "```mermaid" not in text:
        errors.append("README.md is missing a Mermaid roadmap")

    if "[Repository Index](REPO_INDEX.md)" not in text:
        errors.append("README.md must link to REPO_INDEX.md")


def check_folder_readmes(errors: list[str]) -> None:
    for directory in iter_content_dirs():
        readme = directory / "README.md"
        if not readme.exists():
            errors.append(f"{rel(directory)} is missing README.md")
            continue

        text = readme.read_text(encoding="utf-8")
        for heading in FOLDER_README_HEADINGS:
            if heading not in text:
                errors.append(f"{rel(readme)} is missing {heading}")
        if "```mermaid" not in text:
            errors.append(f"{rel(readme)} is missing a Mermaid diagram")


def check_numbering(markdown_files: list[Path], errors: list[str]) -> None:
    numbered_by_dir: dict[Path, list[int]] = defaultdict(list)

    for path in markdown_files:
        if path.parent == ROOT or path.name == "README.md":
            continue

        if not NUMBERED_MARKDOWN_RE.fullmatch(path.name):
            errors.append(f"{rel(path)} does not match two-digit lowercase hyphenated naming")
            continue

        numbered_by_dir[path.parent].append(int(path.name[:2]))

    for directory, numbers in sorted(numbered_by_dir.items(), key=lambda item: rel(item[0])):
        counts = Counter(numbers)
        duplicates = sorted(number for number, count in counts.items() if count > 1)
        expected = list(range(1, len(numbers) + 1))
        actual = sorted(numbers)

        if duplicates:
            errors.append(f"{rel(directory)} has duplicate numbers: {duplicates}")
        if actual != expected:
            errors.append(f"{rel(directory)} has non-sequential numbering: expected {expected}, found {actual}")


def check_navigation(markdown_files: list[Path], errors: list[str]) -> None:
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        match = NAVIGATION_RE.search(text)
        if not match:
            errors.append(f"{rel(path)} must end with the standard navigation block")
            continue

        home = match.group(2).strip()
        if home != expected_home_link(path):
            errors.append(f"{rel(path)} has home link {home}, expected {expected_home_link(path)}")


def check_learning_sections(markdown_files: list[Path], errors: list[str]) -> None:
    for path in markdown_files:
        if path.parent == ROOT or path.name == "README.md":
            continue

        profile = profile_for(path)
        if profile is None:
            continue

        text = path.read_text(encoding="utf-8")
        for label, candidates in SECTION_PROFILES[profile]:
            if not has_any_heading(text, candidates):
                errors.append(f"{rel(path)} is missing {label}")


def check_tools(errors: list[str]) -> None:
    tools_dir = ROOT / "tools"
    missing = sorted(name for name in EXPECTED_TOOL_FILES if not (tools_dir / name).exists())
    for name in missing:
        errors.append(f"Missing expected tool: tools/{name}")


def main() -> int:
    errors: list[str] = []
    markdown_files = iter_markdown_files()

    check_root_files(errors)
    check_blocked_text(markdown_files, errors)
    check_root_readme(errors)
    check_folder_readmes(errors)
    check_numbering(markdown_files, errors)
    check_navigation(markdown_files, errors)
    check_learning_sections(markdown_files, errors)
    check_tools(errors)

    if errors:
        print("Markdown quality issues found:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Checked {len(markdown_files)} Markdown files. Markdown quality checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
