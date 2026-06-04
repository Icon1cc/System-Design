# Scaling Choice For Interviews

## Intuition

Scaling Choice For Interviews is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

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

### Interview Question 29: Design model inference serving.

**Question:** Design model inference serving.

**What interviewer is testing:** latency, batching, features, model versions, and cost.

**Strong answer:** Use validation, feature retrieval, model server, batching when latency permits, autoscaling, model registry, canary rollout, and prediction logging.

**Weak answer:** Call a model from one web server and ignore versioning.

**Follow-up questions:**

- How do you roll back a model?
- How do you handle cold starts?
- How do you monitor quality?

**Common traps:** Optimizing throughput while violating latency budgets.

### Interview Question 30: Design vector search for documents.

**Question:** Design vector search for documents.

**What interviewer is testing:** embedding pipeline, index freshness, filters, recall, and reranking.

**Strong answer:** Embed documents, store metadata and vectors, build approximate nearest-neighbor index, apply tenant filters, rerank candidates, and monitor recall and latency.

**Weak answer:** Compare every vector to every other vector at query time.

**Follow-up questions:**

- How do ACL filters work?
- How do embeddings update?
- How do you evaluate recall?

**Common traps:** Filtering after unauthorized results are retrieved.

### Interview Question 31: Design evaluation for LLM systems.

**Question:** Design evaluation for LLM systems.

**What interviewer is testing:** quality measurement, regression prevention, safety, and cost.

**Strong answer:** Build curated and production-derived eval sets, score outputs with deterministic checks and graders, track prompt/model versions, and gate deployments.

**Weak answer:** Rely on vibes after prompt edits.

**Follow-up questions:**

- What belongs in the eval set?
- How do you catch regressions?
- How do you measure hallucination?

**Common traps:** Measuring only latency and ignoring answer quality.

### Interview Question 32: Design service discovery.

**Question:** Design service discovery.

**What interviewer is testing:** dynamic instances, health, routing, and failover.

**Strong answer:** Register healthy instances, resolve service names, remove unhealthy nodes, use TTLs or watches, and combine discovery with load balancing and retries.

**Weak answer:** Hardcode IP addresses in every service.

**Follow-up questions:**

- What happens during deploy?
- How fast is failover?
- How do clients cache endpoints?

**Common traps:** Routing to instances that are alive but not ready.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate identify the first real bottleneck? |
| Strong answer | Strong candidates separate stateless scaling, partitioning, replication, queues, and backpressure. |
| Weak answer | Weak candidates scale everything before measuring anything. |
| Common trap | Trap: ignoring hot partitions and write amplification. |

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

[⬅ Previous](07-caching-choice-for-interviews.md) | [🏠 Home](../README.md) | [➡ Next](09-tradeoff-discussion.md)
