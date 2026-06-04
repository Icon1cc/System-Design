# Storage Selection Guide

## Intuition

Storage Selection Guide is useful when you need to make a concrete design decision about large-object storage, metadata ownership, durability, and cost. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace profile photos, video segments, thumbnails, audit logs, and restores. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

Storage Selection Guide focuses on matching workload shape to storage semantics. Start with access pattern, object size, consistency, durability, retention, recovery, and cost before naming a product.

In a design review, do not stop at the definition. State where this mechanism sits in the request or state-change path, which guarantee it provides, which state it owns or derives, and how the system behaves when the mechanism is slow, overloaded, stale, duplicated, or unavailable.

## Topic-Specific Deep Dive

<!-- deep-dive:hand-tailored -->

- Match shape to workload: KV store (sessions, configs), object (blobs, media), block (DB, VMs), file (shared user data), search index (full-text), time-series (metrics), data warehouse (analytics).
- Default: object storage for everything that fits the put/get pattern. It is the cheapest and most scalable.
- Add managed relational + Redis cache; that handles 90% of OLTP needs.
- Specialty: search, time-series, graph, vector store - only when access pattern justifies the operational cost.
- Multi-tier: hot (SSD, low latency, expensive) -> warm (HDD or standard object) -> cold (Glacier, tape). Lifecycle rules automate migration.
- The senior question: what is the access pattern, durability target, and cost budget per GB-month? The answer maps to a class.

## Why It Matters

Storage choices matter because metadata, retention, durability, compaction, and retrieval patterns often dominate cost and recovery time. Strong engineers connect the local mechanism to downstream effects: retries can amplify overload, stale derived data can violate user trust, and unclear ownership can slow recovery.

The teamwork value is just as important. Clear boundaries, contracts, metrics, and failure policies let teams change their part of the system without surprising everyone else.

## How It Works Step by Step

1. Start with profile photos, video segments, thumbnails, audit logs, and restores.
2. Identify where Storage Selection Guide changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

Store photos, logs, or videos, then compare byte layout, metadata lookup, lifecycle policy, checksum, and restore behavior. Then repeat the same flow under retry, overload, stale data, or partial dependency failure.

The design is not complete until the team explains what stale data, duplicate work, failed dependencies, or overloaded components would look like to users. That is what separates a real architecture discussion from a vocabulary answer.

## Common Mistakes

- Naming a technology without tying it to a requirement.
- Designing only the happy path and ignoring partial failure.
- Optimizing average latency while ignoring p95 or p99 latency.
- Forgetting data ownership, idempotency, and retry behavior.
- Adding distributed complexity before the simple design is understood.

## Interview Angle

Interviewers use Storage Selection Guide to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Storage Selection Guide to profile photos, video segments, thumbnails, audit logs, and restores. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
flowchart LR
    Need[Requirement] --> StorageSelectionGuide["Storage Selection Guide"]
    StorageSelectionGuide --> Data[Data and state]
    StorageSelectionGuide --> Scale[Scale behavior]
    StorageSelectionGuide --> Failure[Failure handling]
    Data --> Tradeoff[Tradeoff decision]
    Scale --> Tradeoff
    Failure --> Tradeoff
```

## Staff-Level Review Lens

- Separate metadata from large payloads.
- Explain durability, retention, tiering, and rebuild behavior.
- Watch storage growth, read amplification, and restore time.

## Applied Review Checklist

- Can you separate bytes, metadata, indexes, and logs?
- Can you choose object, file, block, or log storage from the access pattern?
- Can you explain lifecycle, retention, and restore behavior?
- Can you connect storage choice to CDN, compliance, and cost?

## Quick Check

You understand this topic when you can explain the problem it solves, the mechanism it uses, the tradeoff it introduces, and the production signal that shows whether it is working.

---
## Navigation

[⬅ Previous](09-storage-for-logs.md) | [🏠 Home](../README.md) | [➡ Next](../architecture-patterns/README.md)
