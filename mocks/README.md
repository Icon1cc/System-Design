# Mock Interviews

## Overview

Timed prompts, expected designs, scoring rubrics, follow-up questions, and self-review checklists.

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

- Every mock should be practiced with a timer and scored against the rubric.
- After each round, rewrite the weakest section instead of only rereading the solution.
- Track missed follow-ups, skipped estimates, vague APIs, missing failure modes, and weak summaries.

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

1. [URL Shortener Mock](01-url-shortener-mock.md)
2. [Chat System Mock](02-chat-system-mock.md)
3. [News Feed Mock](03-news-feed-mock.md)
4. [YouTube Mock](04-youtube-mock.md)
5. [Netflix Mock](05-netflix-mock.md)
6. [Google Search Mock](06-google-search-mock.md)
7. [Uber Mock](07-uber-mock.md)
8. [Payment System Mock](08-payment-system-mock.md)
9. [Distributed Cache Mock](09-distributed-cache-mock.md)
10. [RAG System Mock](10-rag-system-mock.md)
11. [LLM Agent Platform Mock](11-llm-agent-platform-mock.md)
12. [Full Big Tech Loop Mock](12-full-big-tech-loop-mock.md)

## Files

- [URL Shortener Mock](01-url-shortener-mock.md)
- [Chat System Mock](02-chat-system-mock.md)
- [News Feed Mock](03-news-feed-mock.md)
- [YouTube Mock](04-youtube-mock.md)
- [Netflix Mock](05-netflix-mock.md)
- [Google Search Mock](06-google-search-mock.md)
- [Uber Mock](07-uber-mock.md)
- [Payment System Mock](08-payment-system-mock.md)
- [Distributed Cache Mock](09-distributed-cache-mock.md)
- [RAG System Mock](10-rag-system-mock.md)
- [LLM Agent Platform Mock](11-llm-agent-platform-mock.md)
- [Full Big Tech Loop Mock](12-full-big-tech-loop-mock.md)

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../interview-prep/README.md) | [🏠 Home](../README.md) | [➡ Next](01-url-shortener-mock.md)
