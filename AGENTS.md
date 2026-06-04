# Agent Instructions

## Repository Purpose

This repository is a GitHub-ready System Design Bible for self-study, interview preparation, and architecture discussion practice. It is documentation-first and should remain useful offline.

## Important Directories

- `fundamentals/` through `ai-system-design/`: ordered learning notes.
- `case-studies/`: detailed end-to-end architecture case studies.
- `interview-prep/`: interview frameworks, question sections, and checklists.
- `mocks/`: timed mock interview rounds.
- `quizzes/`: topic quizzes with answer explanations.
- `cheatsheets/`: fast revision material.
- `templates/`: reusable design templates.
- `diagrams/`: Mermaid diagram guidance.
- `tools/`: repository validation and index generation scripts.

## Commands

- Install command: none required.
- Dev command: none required.
- Test command: `python3 tools/check_links.py`.
- Targeted test command: `python3 tools/check_links.py path/to/file.md` is not currently supported; run the full link check.
- Lint command: none configured.
- Typecheck command: none configured.
- Build command: none configured.
- Format command: none configured.
- Codegen command: `python3 tools/generate_repo_index.py`.

## Files and Directories Agents Should Not Edit Casually

- Do not edit `.git/`.
- Do not hand-edit `REPO_INDEX.md` when adding or removing Markdown files; regenerate it with `python3 tools/generate_repo_index.py`.
- Do not add generated vendor directories, dependency folders, secrets, credentials, or machine-specific paths.
- Do not create a nested `System Design/` folder.

## Coding and Writing Conventions

- Use numeric prefixes for ordered learning files.
- Keep explanations beginner-friendly but not shallow.
- Include requirements, tradeoffs, failure modes, security, observability, and interview angles where relevant.
- Use Mermaid diagrams for architecture and flow explanations.
- Keep local Markdown links valid.
- Every Markdown file must end with the standard navigation block.

## Testing Expectations

Before editing, map relevant files, tests, entry points, and data flow. For framework or library behavior, check local package versions first, then use Context7 before guessing. For OpenAI API work, use OpenAI Developer Docs. For browser or UI bugs, use Playwright and Chrome DevTools.

For behavior changes, add or update tests when practical. Run the narrowest relevant verification first. For this repository, the required verification is link validation and index generation.

## Definition of Done

- Content is substantive and not a placeholder.
- All requested files exist.
- Local Markdown links pass validation.
- `REPO_INDEX.md` is regenerated after Markdown changes.
- The final response reports exact commands run and what passed or failed.

---
## Navigation

[⬅ Previous](CHANGELOG.md) | [🏠 Home](README.md) | [➡ Next](fundamentals/01-what-is-system-design.md)
