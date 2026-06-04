# Ecommerce System, Amazon Style

## Problem Statement

Design ecommerce system, amazon style for a large-scale product company. The system must support real users, production traffic, operational visibility, and graceful behavior during partial failure. The goal is not to name every possible technology; the goal is to build a coherent architecture from requirements to tradeoffs.

## Functional Requirements

- Users can create, read, update, or trigger the main workflow for ecommerce system, amazon style.
- The system exposes clear APIs for clients and internal services.
- The system stores durable records needed for correctness and auditability.
- The system supports background processing for slow or high-volume work.
- Operators can inspect important events and recover from common failures.

## Non-Functional Requirements

- Availability target: the core read path should remain available during a single-node failure.
- Latency target: common interactive requests should complete within a few hundred milliseconds when dependencies are healthy.
- Scalability target: the design should support horizontal growth of stateless services.
- Durability target: user-visible committed data should not be lost after acknowledgement.
- Security target: authentication, authorization, encryption, and abuse controls must be explicit.

## Assumptions

Assume a public product with global users, uneven traffic, and read-heavy access unless the case naturally needs write-heavy behavior. Start with one region for clarity, then describe how to expand to multiple regions when availability, latency, or compliance requires it.

## Capacity Estimation

A simple interview estimate is enough: define daily active users, requests per user per day, peak multiplier, average payload size, and retention. Convert those into reads per second, writes per second, storage growth per day, and bandwidth. Use the numbers to justify partitions, caches, queues, and replicas.

Example estimate:

- 10 million daily active users.
- 20 reads per user per day and 2 writes per user per day.
- Peak traffic is 5 times average.
- Average response payload is 5 KB.
- Retain operational events for 30 to 90 days depending on risk.

## API Design

```text
POST /v1/resources
GET /v1/resources/{id}
GET /v1/resources?cursor={cursor}&limit={limit}
PUT /v1/resources/{id}
DELETE /v1/resources/{id}
```

Use idempotency keys for unsafe operations that clients may retry. Use cursor pagination for large lists. Return stable identifiers, explicit status fields, and timestamps so clients can reason about state transitions.

## Data Model

Core entities usually include:

- `users`: identity, status, and account metadata.
- `resources`: durable records for the main object in ecommerce system, amazon style.
- `events`: append-only operational or domain events.
- `idempotency_keys`: request keys, response hashes, and expiry.
- `audit_logs`: security-sensitive and business-critical changes.

Choose indexes from access patterns, not from entity names. If the common query is by owner and creation time, index `(owner_id, created_at)` before inventing secondary systems.

## High-Level Architecture

```mermaid
flowchart LR
    Client[Client] --> API[API layer]
    API --> Service[Core service for Ecommerce System, Amazon Style]
    Service --> Cache[(Cache)]
    Service --> Store[(Primary data store)]
    Service --> Events[(Event pipeline)]
    Events --> Analytics[Analytics and monitoring]
```

## Detailed Component Design

The API layer validates requests, authenticates callers, applies rate limits, and forwards accepted work to the core service. The core service owns business rules and writes the source of truth. Background workers handle slow tasks, fanout, aggregation, retries, and notification. A cache protects hot reads, while event streams decouple analytics and operational processing from the user request path.

## Database Choice

Start with a relational database when correctness, constraints, transactions, and clear relationships matter. Consider a document, key-value, wide-column, search, or vector store only when the access pattern demands it. For this case, the primary store should be chosen by the strongest consistency requirement and the dominant query pattern.

## Caching Strategy

Cache hot reads with explicit TTLs and invalidation on writes when correctness requires it. Avoid caching data whose stale value would cause financial loss, security exposure, or irreversible user confusion. Use cache-aside for simple read optimization and write-through only when the cache must stay closely aligned with writes.

## Scaling Strategy

Scale stateless API and service nodes horizontally behind load balancers. Add read replicas for read-heavy database traffic, partition data when a single primary cannot handle writes or storage, and use queues to smooth bursts. Watch for hot keys, celebrity users, large tenants, and uneven regional traffic.

## Reliability Strategy

Use timeouts, retries with backoff, circuit breakers, health checks, and graceful degradation. Keep critical writes durable before acknowledging success. Make background processing idempotent so retries do not duplicate user-visible effects.

## Security Considerations

Authenticate every caller, authorize every sensitive operation, encrypt traffic in transit, encrypt sensitive data at rest, and store secrets outside code. Add abuse protection through rate limits, anomaly detection, audit logs, and least-privilege service credentials.

## Observability

Track request rate, error rate, latency percentiles, queue depth, cache hit rate, database saturation, retry counts, and user-visible success. Use traces for cross-service debugging and structured logs for important state transitions.

## Bottlenecks

Likely bottlenecks include the primary write store, hot cache keys, fanout jobs, large queries, slow third-party dependencies, and overloaded background workers. Each bottleneck should have a metric and a planned mitigation.

## Tradeoffs

- Strong consistency improves correctness but can increase latency and reduce availability during partitions.
- Precomputing results improves read latency but makes writes and invalidation more complex.
- Multi-region designs improve latency and resilience but complicate data ownership and conflict resolution.
- Queues absorb bursts but introduce delayed processing and retry semantics.

## Interview Explanation Script

"I will start by clarifying the core user workflow and the scale. Then I will design the API, data model, and high-level components. I will keep the write path correct first, add caching for hot reads, use queues for slow work, and discuss reliability, security, and observability. I will call out tradeoffs instead of pretending one design is perfect."

## Follow-Up Questions

- What changes if traffic becomes write-heavy instead of read-heavy?
- What data must be strongly consistent?
- How would you support multiple regions?
- What metrics would trigger scaling or incident response?
- How would you prevent abuse or fraud?

## Common Mistakes

- Starting with a vendor product before requirements are clear.
- Drawing components without explaining data ownership.
- Ignoring retries, idempotency, and duplicate events.
- Forgetting operational metrics and alerting.
- Treating security as an afterthought.

## Mini Exercise

Redo this design with one changed constraint: either 10 times more traffic, strict multi-region availability, or a hard requirement for strong consistency. Write down which component changes first and why.

---
## Navigation

[⬅ Previous](18-payment-system-stripe-style.md) | [🏠 Home](../README.md) | [➡ Next](20-ticket-booking-system.md)
