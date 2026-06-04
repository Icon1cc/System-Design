# Contributing Guide

## Purpose

Contributions should make this repository clearer, deeper, and easier to study. Good changes explain ideas from first principles, connect them to real systems, and include interview-relevant tradeoffs.

## Content Standards

- Start with beginner intuition before formal terminology.
- Explain why the topic matters in real jobs.
- Include step-by-step mechanics, examples, mistakes, interview angles, and exercises.
- Add Mermaid diagrams when they clarify architecture or flow.
- Avoid fake citations, shallow notes, and unsupported claims.

## Link and Index Requirements

After changing Markdown files, run:

```bash
python3 tools/generate_repo_index.py
python3 tools/check_links.py
```

## Pull Request Checklist

- The file has a clear title.
- Local links are valid.
- The navigation block is present.
- The explanation is useful offline.
- The change does not add secrets, generated dependency folders, or unrelated cleanup.

## Contribution Flow

```mermaid
flowchart LR
    Draft[Draft content] --> Review[Review for depth]
    Review --> Index[Generate index]
    Index --> Links[Check links]
    Links --> PR[Open pull request]
```

---
## Navigation

[⬅ Previous](FAQ.md) | [🏠 Home](README.md) | [➡ Next](CODE_OF_CONDUCT.md)
