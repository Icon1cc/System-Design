# Tools

## Overview

Repository maintenance scripts for generating indexes, checking links, and checking Markdown quality.

## Why This Folder Matters

This folder turns broad system design knowledge into concrete decisions. Study it by connecting each topic to a user workflow, a source of truth, a scaling limit, a failure mode, and an operational signal.

## How to Study

1. Read the files in numeric order.
2. Explain each topic out loud without looking at the notes.
3. Draw the main data flow or decision flow.
4. Complete the mini exercise in each file.
5. Revisit the common mistakes before practicing case studies or mocks.

## Interview Focus

- Start from requirements before naming components.
- Name the source of truth and any derived state.
- Explain latency, consistency, durability, cost, and operational tradeoffs.
- Cover failure handling, security, and observability.
- Close with the first bottleneck and the metric that would reveal it.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- Run validation after content edits.
- Treat generated files as generated and avoid manual edits to REPO_INDEX.md.
- Fix validation failures at the source, not by weakening checks.

## Practice Exercise

Pick one file from this folder and summarize it in five minutes. Include intuition, mechanism, why it matters, one example, one interview tradeoff, one common mistake, and one follow-up question.

## Mermaid Map

```mermaid
flowchart LR
    Read[Read in order] --> Explain[Explain out loud]
    Explain --> Draw[Draw the flow]
    Draw --> Exercise[Do the mini exercise]
    Exercise --> Review[Review mistakes]
    Review --> Practice[Use in cases or mocks]
```

## Recommended Reading Order

1. Review the maintenance scripts listed below.

## Files

- `check_links.py`
- `check_markdown_quality.py`
- `generate_repo_index.py`

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../diagrams/README.md) | [🏠 Home](../README.md) | [➡ Next](../README.md)
