# System Design Interview Guide

## Purpose

This guide explains how to turn the repository into interview performance. System design interviews reward structured thinking, clear communication, practical tradeoffs, and operational awareness.

## The Interview Loop

1. Clarify requirements and users.
2. Separate functional and non-functional requirements.
3. Estimate scale only enough to influence architecture.
4. Define APIs and data model.
5. Draw the high-level architecture.
6. Deep dive into bottlenecks and failure modes.
7. Discuss security, observability, cost, and tradeoffs.
8. Summarize the design and next improvements.

## What Strong Candidates Do

Strong candidates lead the conversation without ignoring the interviewer. They explain assumptions, ask useful questions, avoid premature technology choices, and connect every component to a requirement. They make tradeoffs visible and are comfortable saying that a simpler design is enough for the first version.

## What Weak Candidates Do

Weak candidates memorize diagrams, skip requirements, overcomplicate early, avoid numbers, ignore failure modes, or treat observability and security as optional. They often draw many boxes but cannot explain ownership, data flow, or operational behavior.

## Interview Scorecard

| Area | Strong signal | Weak signal |
|---|---|---|
| Requirements | Clarifies users, workflows, exclusions, and success criteria before drawing. | Accepts the prompt as-is and designs for an undefined product. |
| Scale | Uses rough numbers to choose storage, cache, queue, partitioning, and bandwidth strategy. | Calculates numbers without explaining what design decision they change. |
| APIs | Defines workflow-oriented endpoints, idempotency, pagination, authorization, and explicit statuses. | Exposes database tables as endpoints and ignores retries or errors. |
| Data model | Names source of truth, derived stores, indexes, and invariants. | Picks a database by slogan and cannot explain access patterns. |
| Architecture | Separates control plane, data plane, async work, caches, and external dependencies. | Draws generic boxes that do not map to requirements. |
| Reliability | Explains timeouts, retries, backpressure, degradation, replay, and recovery. | Designs only the healthy path. |
| Operations | Names metrics, alerts, logs, traces, dashboards, rollout, and incident response. | Adds "monitoring" as a final checkbox. |
| Tradeoffs | Chooses an option and states what gets worse. | Lists pros and cons without a decision. |

## Senior Calibration

A senior-level answer should make risk visible before the interviewer has to ask for it:

- Identify the invariant that must never be violated.
- Separate source-of-truth writes from rebuildable caches, indexes, recommendations, and analytics.
- Explain what degrades first when a dependency is slow or unavailable.
- Use estimates to justify only the components that change the design.
- Name the security boundary and the audit event for sensitive actions.
- Close with the first bottleneck, the alert that fires, and the tradeoff you accepted.

When the interviewer changes the prompt, update the requirement, then update the architecture. Do not keep defending a design whose original assumptions no longer hold.

## Seven-Minute Answer Drill

1. Spend one minute on scope: users, primary workflow, and out-of-scope features.
2. Spend one minute on scale: peak QPS, storage, bandwidth, fanout, and dominant bottleneck.
3. Spend one minute on APIs and data model: source of truth, key entities, and unsafe retries.
4. Spend two minutes on architecture: read path, write path, async path, and derived stores.
5. Spend one minute on failure: overload, dependency outage, duplicate request, and stale cache.
6. Spend one minute on senior topics: security, observability, cost, rollout, and tradeoff summary.

## Deep-Dive Prompts

- What is the most important invariant and where is it enforced?
- Which data can be stale, for how long, and what does the user see?
- What happens after a client retries the same write three times?
- Which component becomes hot first at 10x traffic?
- Which dependency failure should degrade the product instead of failing it?
- What metric alerts before the user-visible failure becomes widespread?
- How would you rebuild a derived index, cache, or analytics table after corruption?

## Interview Decision Tree

```mermaid
flowchart TD
    Prompt[Receive prompt] --> Clarify[Clarify scope]
    Clarify --> Estimate[Estimate load]
    Estimate --> Data[Data model]
    Data --> APIs[API contract]
    APIs --> HLD[High-level design]
    HLD --> DeepDive[Deep dive]
    DeepDive --> Tradeoffs[Tradeoffs]
    Tradeoffs --> Summary[Summary]
```

## Closing Summary Pattern

Close with a short decision summary: "The source of truth is this store, the critical path is this request flow, the first bottleneck is this component, the most important failure mode is this one, and I chose this tradeoff because it protects this user promise."

## Final Advice

Speak in layers: product workflow, data, components, scaling, failure, operations, and tradeoffs. If you get stuck, return to the user action and follow the data.

---
## Navigation

[⬅ Previous](STUDY_PLAN.md) | [🏠 Home](README.md) | [➡ Next](case-studies/README.md)
