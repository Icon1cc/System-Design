# Tools

## Overview

Repository maintenance scripts for link validation, index generation, Markdown quality checks, formatting fixes, and folder README refreshes.

## Why This Folder Matters

The tools keep this personal learning repository consistent as content grows. They catch broken links, weak structure, numbering mistakes, missing navigation, and formatting drift.

## Who Should Read This Section

Use this section when editing repository content or reviewing changes before committing.

## What to Know Before Starting

Python 3 is required for the maintenance scripts.

## How to Study

1. Run the formatter after large Markdown edits.
2. Regenerate the repository index after adding, removing, or renaming Markdown files.
3. Run link and quality checks before final review.

## Interview Focus

- This folder is not interview content, but it protects the study material from becoming hard to navigate.
- Use validation results as a cleanup checklist.
- Fix content at the source instead of weakening checks.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Scripts are deterministic and dependency-free.
- Failures are specific enough to act on.
- Generated content is documented as generated.

## Practice Exercise

Run the validation commands after one documentation edit and inspect the exact failure output if a check fails.

## Mermaid Map

```mermaid
flowchart LR
    N1[Format]
    N2[Index]
    N3[Links]
    N4[Quality]
    N5[Diff]
    N6[Review]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. [Check Links](check_links.py)
2. [Check Markdown Quality](check_markdown_quality.py)
3. [Fix Markdown Formatting](fix_markdown_formatting.py)
4. [Generate Folder READMEs](generate_folder_readmes.py)
5. [Generate Repo Index](generate_repo_index.py)
6. [Improve Learning Content](improve_learning_content.py)

## Files

| File | Purpose |
|---|---|
| [Check Links](check_links.py) | Maintenance script |
| [Check Markdown Quality](check_markdown_quality.py) | Maintenance script |
| [Fix Markdown Formatting](fix_markdown_formatting.py) | Maintenance script |
| [Generate Folder READMEs](generate_folder_readmes.py) | Maintenance script |
| [Generate Repo Index](generate_repo_index.py) | Maintenance script |
| [Improve Learning Content](improve_learning_content.py) | Maintenance script |

## Validation Workflow

Run these commands after content edits:

```bash
python tools/fix_markdown_formatting.py
python tools/generate_repo_index.py
python tools/check_links.py
python tools/check_markdown_quality.py
git diff --check
```

## What You Should Know After Finishing

- Maintain the repository without manual link audits.
- Keep navigation and numbering consistent.
- Catch formatting and quality issues early.

## Back to Root

[Return to the root README](../README.md)

## Start Here

Begin with [Check Links](check_links.py).

---
## Navigation

[⬅ Previous](../diagrams/README.md) | [🏠 Home](../README.md) | [➡ Next](../README.md)
