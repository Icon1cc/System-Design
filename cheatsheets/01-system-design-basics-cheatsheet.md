# System Design Basics Cheatsheet

## Purpose

Use this cheatsheet for fast revision after you have studied the detailed notes. It is intentionally compact, but every item should connect back to a real design decision.

## Core Ideas

| Decision Area | What to Ask | Common Choice | Risk |
| --- | --- | --- | --- |
| Requirements | What must the system do? | Clarify users and workflows | Building the wrong thing |
| Scale | How much traffic and data? | Estimate peak read/write load | Overbuilding or underbuilding |
| Data | What is the source of truth? | Choose model by access pattern | Wrong consistency model |
| Latency | What feels fast enough? | Budget each hop | Hidden tail latency |
| Failure | What breaks first? | Add retries and degradation | Retry storms |
| Operations | How will we know? | Metrics, logs, traces, alerts | Blind production behavior |

## System Design Basics Rules of Thumb

- Prefer a simple baseline design before adding distributed complexity.
- Name the source of truth and the owner of every important data field.
- Cache only when you can explain staleness and invalidation.
- Use queues for burst smoothing and async work, not as a substitute for clear state.
- Treat security and observability as first-class requirements.

## Interview Prompts

- What is the main bottleneck?
- What data can be stale and for how long?
- What happens if a dependency fails?
- How do you scale reads separately from writes?
- What would you remove for a minimum viable design?

## Mermaid Memory Map

```mermaid
mindmap
  root((System Design Basics))
    Requirements
    Data
    Scale
    Failure
    Operations
    Tradeoffs
```

## Mini Exercise

Take one case study and annotate it with this cheatsheet. Mark every place where a decision changes latency, consistency, cost, or reliability.

---
## Navigation

[⬅ Previous](../quizzes/20-final-review-quiz.md) | [🏠 Home](../README.md) | [➡ Next](02-networking-cheatsheet.md)
