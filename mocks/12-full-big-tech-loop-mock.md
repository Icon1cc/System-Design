# Full Big-Tech Loop Mock Interview

## Intuition

Full Big-Tech Loop Mock Interview is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Round Format

- Timebox: 45 minutes.
- Minutes 0-5: clarify users, scope, and success metrics.
- Minutes 5-12: estimate reads, writes, storage, bandwidth, and peak traffic.
- Minutes 12-20: define APIs and the data model.
- Minutes 20-34: draw architecture and explain read and write paths.
- Minutes 34-42: deep dive into bottlenecks, failure handling, security, and observability.
- Minutes 42-45: summarize tradeoffs and version-one scope.

## Interviewer Prompt

"Run a full big-tech system design loop for a large-scale product prompt. Start with a simple correct design, then explain how it scales and fails."

## Expected Clarification Questions

- Who are the primary users and what is the core workflow?
- What scale should we assume for daily users, peak QPS, write volume, and storage?
- Which operations need strong consistency?
- What latency target matters most to users?
- What abuse, privacy, compliance, or safety constraints apply?

## Expected Design

A strong design includes requirements, capacity estimation, APIs, data model, architecture diagram, deep dive, reliability, security, observability, migration, and tradeoffs. The round is scored on structure, depth, and adaptation rather than one memorized system.

```mermaid
flowchart LR
    Client[Client] --> Edge[Edge or API gateway]
    Edge --> Core[Core service]
    Core --> Source[(Source of truth)]
    Core --> Cache[(Hot-path cache)]
    Core --> Events[(Queue or stream)]
    Events --> Workers[Background workers]
    Workers --> Derived[(Derived stores)]
    Core --> Obs[Metrics, logs, traces]
```

## Scoring Rubric

- Requirements and assumptions: 20 points.
- Capacity estimation and API shape: 15 points.
- Data model and source of truth: 15 points.
- Architecture and data flow: 20 points.
- Reliability, security, and observability: 20 points.
- Communication and tradeoff summary: 10 points.

## Excellent Answer Markers

- Names the source of truth and derived systems.
- Explains both read path and write path.
- Uses rough numbers to justify caches, queues, replicas, or partitions.
- Handles retries, idempotency, stale data, and partial failure.
- Makes one clear tradeoff instead of adding every possible component.

## Red Flags

- No clarification questions.
- No data model or source of truth.
- No explicit failure behavior.
- Technology names without ownership or tradeoffs.
- No security or observability discussion.

## Follow-Up Questions

- What is the first bottleneck at 10 times traffic?
- How would the design change for multi-region users?
- What would you build first and what would you postpone?
- How would you test correctness before launch?
- Which metric would page the on-call engineer?

## Self-Review Checklist

- Did I state assumptions before designing?
- Did I separate source-of-truth data from derived data?
- Did I explain stale data, duplicate work, and retries?
- Did I cover security and observability without waiting for a prompt?
- Did I close with a concise tradeoff summary?

## Interview Angle

Use this topic to show judgment under constraints. Start from requirements, explain the mechanism, name the tradeoff, and state the metric or failure mode you would watch.

## Common Mistakes

- Starting with tools before requirements.
- Skipping the source of truth or ownership boundary.
- Ignoring retries, stale data, overload, security, or observability.
- Failing to explain the tradeoff and the metric that would validate it.

## Mini Exercise

Write a five-minute answer for this topic. Include the user workflow, one data model choice, one failure mode, one tradeoff, and one metric.

---
## Navigation

[⬅ Previous](11-llm-agent-platform-mock.md) | [🏠 Home](../README.md) | [➡ Next](../quizzes/README.md)
