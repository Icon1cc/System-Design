# Requirements Gathering

## Intuition

Requirements Gathering is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Purpose

This file turns system design knowledge into interview behavior. Use it to practice realistic prompts, not memorized diagrams.

## How to Practice

1. Read the question and answer out loud before looking at the strong answer.
2. State assumptions and requirements first.
3. Name the source of truth and the main data flow.
4. Explain one bottleneck, one failure mode, one security concern, and one observability signal.
5. Rewrite the weakest part of your answer.

## Interview Question Sections

### Interview Question 5: Design YouTube-style video streaming.

**Question:** Design YouTube-style video streaming.

**What interviewer is testing:** upload pipeline, transcoding, object storage, CDN playback, metadata, search, and analytics.

**Strong answer:** Separate upload, transcoding, metadata, object storage, CDN delivery, playback API, search, and watch events. Store multiple bitrates and use adaptive streaming.

**Weak answer:** Store videos in a database and serve them from app servers.

**Follow-up questions:**

- How do you handle viral videos?
- What happens before transcoding finishes?
- How do you reduce startup latency?

**Common traps:** Mixing byte delivery with control-plane APIs.

### Interview Question 6: Design a payment system.

**Question:** Design a payment system.

**What interviewer is testing:** correctness, idempotency, ledger design, external processors, webhooks, and reconciliation.

**Strong answer:** Use payment intents, idempotency keys, append-only ledger entries, processor integration, webhook handling, reconciliation jobs, and audit logs. Cache merchant configuration but not final payment state.

**Weak answer:** Use a mutable balance field and retry provider calls without idempotency.

**Follow-up questions:**

- How do you prevent double charge?
- How do you handle delayed webhooks?
- How do refunds affect the ledger?

**Common traps:** Assuming exactly-once delivery from networks or providers.

### Interview Question 7: Design Uber-style ride matching.

**Question:** Design Uber-style ride matching.

**What interviewer is testing:** geospatial indexing, location freshness, race conditions, dispatch, and trip state.

**Strong answer:** Use location streams partitioned by geohash, a nearby-driver index, matching service, trip state machine, notifications, and payment workflow. Handle driver accept races transactionally.

**Weak answer:** Pick the nearest driver once and assume acceptance.

**Follow-up questions:**

- How fresh must driver location be?
- How do you prevent assigning one driver twice?
- How does surge pricing fit?

**Common traps:** Ignoring races in driver assignment.

### Interview Question 8: Design a RAG assistant.

**Question:** Design a RAG assistant.

**What interviewer is testing:** document ingestion, embeddings, retrieval, permissions, generation, and evaluation.

**Strong answer:** Ingest documents asynchronously, chunk and embed them, store metadata and vectors with tenant ACLs, retrieve and rerank, call the model with citations, and evaluate answer quality.

**Weak answer:** Send all documents to the prompt and ignore permissions.

**Follow-up questions:**

- How do you enforce ACL filtering?
- How do you evaluate hallucination?
- How do you reindex changed documents?

**Common traps:** Forgetting that retrieval must obey authorization.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate separate product scope from system constraints? |
| Strong answer | Strong candidates ask who, what, scale, latency, correctness, privacy, and exclusions. |
| Weak answer | Weak candidates accept vague prompts and design for an imaginary product. |
| Common trap | Trap: asking many questions without turning answers into design choices. |

Use this rubric after each timed answer. If the answer does not include a requirement, source of truth, bottleneck, failure mode, and metric, it is not yet interview-ready.

## Practice Diagram

```mermaid
flowchart LR
    Prompt[Prompt] --> Clarify[Clarify]
    Clarify --> Data[Data model]
    Data --> Architecture[Architecture]
    Architecture --> DeepDive[Deep dive]
    DeepDive --> Tradeoffs[Tradeoffs]
    Tradeoffs --> Summary[Summary]
```

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Pick one question and answer it in seven minutes. Then write a three-sentence closing summary that names the tradeoff you accepted.

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

---
## Navigation

[⬅ Previous](01-system-design-interview-framework.md) | [🏠 Home](../README.md) | [➡ Next](03-capacity-estimation.md)
