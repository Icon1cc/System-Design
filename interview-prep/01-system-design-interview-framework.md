# System Design Interview Framework

## Intuition

System Design Interview Framework is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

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

### Interview Question 1: Design a URL shortener for global users.

**Question:** Design a URL shortener for global users.

**What interviewer is testing:** redirect latency, key generation, mapping storage, abuse prevention, and analytics separation.

**Strong answer:** Clarify custom aliases, expiry, traffic, and analytics. Use a creation API with idempotency, a key generator, durable mapping store, redirect service, hot-link cache, and async click analytics. Add abuse scanning and fast disable behavior.

**Weak answer:** Hash the URL and ignore collisions, expiration, abuse, and click volume.

**Follow-up questions:**

- What if one link becomes extremely hot?
- How do you disable malicious links quickly?
- How would custom aliases work?

**Common traps:** Putting click analytics on the redirect critical path.

### Interview Question 2: Design a rate limiter for a public API.

**Question:** Design a rate limiter for a public API.

**What interviewer is testing:** algorithm choice, shared counters, clock behavior, hot keys, and fail-open versus fail-closed policy.

**Strong answer:** Clarify the limit dimensions: token, user, IP, endpoint, and tenant. Choose token bucket or sliding window. Store counters atomically in a fast shared store, cache policies locally, and emit decision metrics.

**Weak answer:** Only say "use Redis" without explaining algorithm, atomicity, or failure behavior.

**Follow-up questions:**

- How would this work across regions?
- What happens if the counter store is down?
- How do you handle one hot API key?

**Common traps:** Ignoring atomic updates and clock skew.

### Interview Question 3: Design a chat system.

**Question:** Design a chat system.

**What interviewer is testing:** realtime transport, durability, ordering, fanout, presence, and offline delivery.

**Strong answer:** Use WebSocket gateways for online clients, a conversation-partitioned message store, fanout workers, offline queues, delivery receipts, and ephemeral presence. Define ordering per conversation and reconnect sync.

**Weak answer:** Focus only on WebSockets and forget durable storage or offline recipients.

**Follow-up questions:**

- How do large groups change the design?
- How do clients recover missed messages?
- What ordering guarantee do you provide?

**Common traps:** Assuming connection delivery means durable message delivery.

### Interview Question 4: Design a news feed.

**Question:** Design a news feed.

**What interviewer is testing:** fanout strategy, ranking, celebrity users, privacy filtering, and cache freshness.

**Strong answer:** Use post store, social graph, hybrid fanout, timeline cache, ranking service, and privacy checks. Push updates for normal users and pull for celebrity accounts.

**Weak answer:** Fan out every post to every follower synchronously.

**Follow-up questions:**

- How do celebrity users affect fanout?
- Where does ranking run?
- How do privacy changes invalidate cached feeds?

**Common traps:** Skipping privacy filtering in derived timelines.


## Answer Calibration Rubric

| Signal | Calibration |
|---|---|
| What interviewer is testing | Can the candidate drive the full loop without turning it into a memorized script? |
| Strong answer | Strong candidates keep a visible structure, adapt to follow-ups, and summarize tradeoffs. |
| Weak answer | Weak candidates jump to boxes, skip scope, and lose the interviewer. |
| Common trap | Trap: treating the framework as a checklist instead of a conversation. |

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

[⬅ Previous](README.md) | [🏠 Home](../README.md) | [➡ Next](02-requirements-gathering.md)
