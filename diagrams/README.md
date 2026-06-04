# Diagrams

## Overview

Diagram rules for communicating architecture, data ownership, async boundaries, failure paths, and operational signals clearly.

## Why This Folder Matters

A diagram is useful only when it makes the design easier to explain. Good diagrams show ownership, data flow, dependencies, and the one or two boundaries that matter most.

## Who Should Read This Section

Use this section when your architecture diagrams are too vague, too crowded, or disconnected from the text.

## What to Know Before Starting

Understand the system you are drawing and the user workflow it supports.

## How to Study

1. Draw the user workflow before infrastructure details.
2. Mark source-of-truth stores, derived systems, queues, caches, and external providers differently.
3. Keep the diagram small enough to explain in one minute.

## Interview Focus

- Use diagrams to guide the conversation, not to decorate the answer.
- Keep labels specific to ownership and responsibility.
- Ensure the diagram matches APIs, data model, and failure behavior.

## Quality Bar

A strong pass through this folder should satisfy these checks:

- The diagram has no generic service labels when a specific owner is known.
- Source-of-truth and derived state are distinguishable.
- Failure-relevant boundaries are visible.

## Practice Exercise

Redraw a case-study diagram with fewer boxes, clearer ownership labels, and one explicit failure or async path.

## Mermaid Map

```mermaid
flowchart LR
    N1[Workflow]
    N2[Ownership]
    N3[Data]
    N4[Async]
    N5[Failure]
    N6[Signal]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

## Recommended Reading Order

1. Use this README as the entry point for this support area.

## Files

| File | Purpose |
|---|---|
| This folder README | Diagram guidance and review checklist |

## Diagram Review Checklist

| Problem | Better fix |
|---|---|
| Too many generic boxes | Replace labels like service and database with ownership labels such as payment intent service, ledger, or idempotency store. |
| Missing data ownership | Mark the source of truth and derived systems explicitly. |
| No failure path | Add the queue, retry worker, fallback, or degradation path that matters most. |
| Unclear scale story | Show partitioning, fanout, cache placement, or regional boundary only where it changes the design. |
| Diagram contradicts text | Update the diagram or the explanation before practicing the answer. |

## Worked Examples

Two before-and-after pairs showing the checklist in practice.

### Example 1: URL Shortener

**Before - generic labels, no ownership, no async path:**

```mermaid
flowchart LR
    Client --> Service
    Service --> DB
    Service --> Cache
```

**After - named owners, source of truth explicit, async analytics path visible:**

```mermaid
flowchart LR
    Client --> ShortenerAPI[Shortener API]
    ShortenerAPI --> MappingStore[(Mapping store - source of truth)]
    ShortenerAPI --> RedirectCache[Hot redirect cache]
    ShortenerAPI --> AnalyticsQ[[Analytics queue - async]]
    AnalyticsQ --> ClickWorker[Click aggregation worker]
    ClickWorker --> ClickStore[(Click counts store)]
```

Upgrades: boxes have ownership names, the mapping store is marked as source of truth, the cache is identified as derived, and the analytics path is async with an explicit queue.

### Example 2: Chat System

**Before - vague labels, no async boundary, no failure path shown:**

```mermaid
flowchart LR
    UserA --> Service
    Service --> DB
    Service --> UserB
```

**After - connection layer, message store as source of truth, fanout queue for offline, presence service separate:**

```mermaid
flowchart LR
    UserA[User A device] --> Gateway[WebSocket gateway - stateless]
    Gateway --> MsgStore[(Message store - source of truth)]
    Gateway --> FanoutQ[[Fanout queue]]
    FanoutQ --> Delivery[Delivery worker]
    Delivery --> Gateway
    Delivery --> OfflineQ[[Offline queue - per recipient]]
    Gateway --> Presence[(Presence service)]
```

Upgrades: the gateway is stateless and named, the message store is the source of truth, delivery is async via a queue, the offline queue is explicit, and presence is a separate concern from messaging.

## What You Should Know After Finishing

- Create readable GitHub Mermaid diagrams.
- Use diagrams to explain tradeoffs.
- Avoid diagrams that contradict the written design.

## Back to Root

[Return to the root README](../README.md)

---
## Navigation

[⬅ Previous](../templates/README.md) | [🏠 Home](../README.md) | [➡ Next](../tools/README.md)
