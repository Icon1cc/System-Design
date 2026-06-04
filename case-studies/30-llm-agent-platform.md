# LLM Agent Platform

## Intuition

Use this case study as both an interview exercise and a production review. The useful question is whether the design protects a concrete user promise under scale, retries, stale data, partial failure, and abuse.

## Explanation

Work through the case from requirements to estimates, APIs, source-of-truth data, derived systems, architecture, bottlenecks, reliability, security, observability, and tradeoffs. Do not treat the diagram as complete until every critical component has an owner, failure behavior, and metric.

## Why It Matters

Case studies matter because they force separate topics to interact. Strong answers make the first version simple, then justify each added cache, queue, index, replica, or region with a specific pressure point.

## Example

Trace the main workflow on the happy path, then trace it again through a duplicate request, stale cache, overloaded dependency, regional spike, or corrupted derived store. The second trace reveals the real design work.

## Problem Statement

Design a production-grade system that can let users run tool-using model workflows safely. The system should support real users, high traffic, operational visibility, abuse resistance, and clear recovery behavior during partial failure.

## Functional Requirements

- Support the primary workflow: let users run tool-using model workflows safely.
- Provide APIs for clients and internal services.
- Persist durable state for LLM agent platform, ownership, status, and auditability.
- Support asynchronous work when processing is slow, bursty, or fanout-heavy.
- Provide operator visibility into important state transitions and failures.

## Non-Functional Requirements

- Keep common interactive requests within a few hundred milliseconds when dependencies are healthy.
- Preserve acknowledged user-visible writes and make retries safe.
- Scale stateless services horizontally.
- Avoid a single hot partition for the dominant read or write path.
- Enforce authentication, authorization, abuse protection, and data privacy.

## Assumptions

Assume a global product with uneven traffic, mobile and web clients, and a first version deployed in one primary region. Expand to multiple regions only after naming which data can be replicated asynchronously and which data needs stronger coordination.

## Capacity Estimation

Use numbers to shape the design:

- Start with 10 million daily active users unless the interviewer gives another number.
- Estimate average and peak reads, writes, storage growth, and bandwidth for LLM agent platform.
- Apply a 5x peak multiplier for traffic bursts.
- Estimate the size of one stored record and one response payload.
- Use the result to justify caches, partitions, queues, replicas, and retention limits.

## Capacity Sanity Check

Use estimates to decide the dominant pressure: reads, writes, fanout, storage growth, bandwidth, model or worker latency, or external quota. If a number does not change caches, partitions, queue depth, replicas, retention, or regional placement, state it quickly and move on.

## Capacity Math

Concrete numbers for the dominant pressures of an LLM agent platform:

- **Users**: 1M MAU; 10 sessions/user/day; 5 tool calls + 3 LLM steps per session.
- **Session QPS**: 1M x 10 / 86,400 = ~115 sessions/s; peak (5x) ~580 sessions/s.
- **Tool call rate**: 580 sessions/s x 5 tool calls = 2,900 tool calls/s peak; latency varies by tool (10 ms to 10 s).
- **LLM inference**: 580 sessions/s x 3 LLM steps = ~1,750 LLM calls/s; each ~3K tokens average; ~5M tokens/s peak.
- **Run state**: 100K concurrent active runs at peak; 10 KB run state each = 1 GB hot; durable storage for replay.
- **Trace storage**: full traces for audit ~100 GB/day across all sessions.
- **Dominant pressure**: token throughput, tool-call sandbox latency, and bounded loops to prevent runaway agents.
- **Design implication**: per-run budgets (tokens, dollars, tool calls, wall clock) enforced before each step, sandboxed tool execution with timeouts and resource limits, durable run state with checkpoint-and-resume, audit log of every tool call and LLM message.

## API Design

```text
POST /v1/agents/runs
GET /v1/agents/runs/{id}
POST /v1/tools/{id}/approve
```

Use idempotency keys for unsafe retryable operations. Use cursor pagination for large result sets. Return explicit status fields so clients can distinguish accepted, processing, failed, expired, and completed states.

## Data Model

- `agents(agent_id, policy, tools)`
- `runs(run_id, user_id, status)`
- `tool_calls(call_id, run_id, tool, approval_status)`

Indexes should follow access patterns. If users fetch by owner and time, index `(owner_id, created_at)`. If the hot path is direct lookup by identifier, make that identifier the primary lookup key. Keep audit and event records append-only where possible.

## High-Level Architecture

```mermaid
%% production-audit-diagram
flowchart LR
    User[User goal] --> RunAPI[Run API]
    RunAPI --> State[(Run state and audit log)]
    State --> Planner[Planner]
    Planner --> Budget[Budget and policy guard]
    Budget --> ToolRouter[Tool router]
    ToolRouter --> Approval[Human approval gate]
    Approval --> Sandbox[Tool sandbox]
    Sandbox --> Tools[External tools]
    Tools --> State
    State --> Evaluator[Safety and success evaluator]
    Evaluator --> User
```

## Detailed Component Design

Split the LLM Agent Platform design into four surfaces: user-facing APIs, source-of-truth state, hot read paths, and asynchronous work. Name the exact owner of the primary workflow before adding caches, queues, indexes, analytics stores, or external providers. Treat every derived system as disposable unless you can explain its replay, rebuild, or backfill path.

## Database Choice

Run state store, tool-call ledger, memory store, and evaluation/safety logs. The key interview move is to explain which data is the source of truth and which data is derived. Derived stores can lag; source-of-truth state needs stronger correctness and clearer recovery.

## Caching Strategy

Cache tool schemas and safe static context; never cache authorization-sensitive tool results blindly. Define cache keys, TTLs, invalidation events, and what stale data means to users. If stale data can cause financial, privacy, or safety harm, validate against the source of truth before committing the action.

## Scaling Strategy

Isolate tool execution, limit budgets, and shard long-running runs by tenant. Scale the read path, write path, and background path independently. Choose partition keys from the access pattern, define queue depth and replay limits, and make multi-region serving a data-ownership decision rather than a checkbox. Watch for tenant skew, celebrity users, regional spikes, and write amplification.

## Reliability Strategy

Use timeouts, bounded retries with backoff and jitter, circuit breakers, health checks, bulkheads, and graceful degradation. Make background jobs idempotent. Store enough state to resume after crashes without duplicating user-visible effects.

## Security Considerations

Authenticate every caller, authorize every resource access, encrypt traffic, protect secrets, and record audit events for sensitive operations. Add abuse controls such as rate limits, anomaly detection, validation, and safe defaults for public content.

## Observability

Track request rate, error rate, p50/p95/p99 latency, saturation, queue depth, retry counts, cache hit rate, database load, and user-visible success. Add trace IDs across synchronous calls and event IDs across asynchronous workflows.

## Bottlenecks

The first bottleneck to watch is Runaway loops, tool permissions, and evaluation of success. Other common bottlenecks include hot keys, slow external dependencies, database write contention, large fanout, cache misses, and expensive queries.

## Domain-Specific Gotchas

- **Pre-step budget check across four dimensions**: before each agent step, verify all four budgets: tokens spent < max, tool calls < max, wall-clock < max, dollar spend < max. If any exceeds, halt with `status=budget_exhausted`. Checks happen pre-step to prevent the next call from blowing the budget.
- **Sandbox isolation per tool**: untrusted tool execution in a per-call container with strict limits: 0.5 CPU core, 256 MB RAM, no network egress except whitelisted hosts, 10 s wall-clock timeout. Tool stdout truncated to 1 MB. A misbehaving tool cannot affect another run.
- **Approval-gate timeout behavior**: high-stakes tools (payment, deletion, send-to-customer) require human approval. If approval not received within 5 min, run pauses with `status=approval_expired`. Resumable later, but no silent execution.
- **Hallucinated tool calls**: agent may invent a tool name not in the registry. Validate every tool call against the registered schema before execution. Log the attempt and fail the step with clear feedback to the agent's next reasoning round.
- **Compensation on partial completion**: agent succeeds at step 3, fails at step 4 with side effects already applied externally. Define per-tool compensation (refund, undo) where possible; otherwise mark the run for manual review and never silently retry forward.
- **Tool parameter validation**: an LLM can produce parameters like `amount="all_money"`. Validate every parameter against the tool's schema (numeric ranges, enums, length caps) before execution. Schema rejection is a soft fail; the agent gets a chance to retry.

<!-- gotchas:hand-tailored -->

## Tradeoffs

- Strong consistency protects correctness but can increase latency and reduce availability during partitions.
- Precomputation lowers read latency but increases write complexity and invalidation risk.
- Queues absorb bursts but introduce delayed completion and duplicate processing.
- Multi-region serving improves latency but complicates data ownership and conflict handling.

## Production Design Audit

| Dimension | Stronger design move |
|---|---|
| Product boundary | Treat this as a LLM agent platform problem, not a generic CRUD service. Name the user-visible promise first, then decide which workflows can lag. |
| Source of truth | Run state, agent configuration, tool permissions, tool-call ledger, approvals, budgets, and audit events. |
| Derived systems | Conversation memory, cached tool schemas, evaluation results, traces, and usage dashboards. Derived data must be rebuildable or explain why it cannot be. |
| Capacity driver | Long-running runs, tool latency, model throughput, and per-tenant budget enforcement dominate. Use estimates to choose partition keys, queue depth, and cache placement. |
| Cache policy | Cache static tool schemas and safe context. Do not cache tool results across users unless authorization and freshness are explicit. State what stale data means to the user. |
| Security boundary | Sandbox tool execution, scope credentials, require approval for sensitive actions, isolate tenants, and log every tool call. |

## Domain Deep Dive

- Persist run state, step events, tool calls, approvals, budget usage, and final outcomes as an audit log.
- Sandbox tools, scope credentials per tenant and run, and require explicit approval for sensitive side effects.
- Bound loops, retries, tokens, wall-clock time, and external calls so one task cannot exhaust shared capacity.

## Concrete Failure Scenarios

- Agents can loop, call unsafe tools, or leave partially completed external actions. Add budgets, approvals, cancellation, and compensating workflows.
- Watch for retry storms, queue buildup, thundering herds, hot partitions, and stale derived data. Each needs a mitigation, not only a metric.
- Decide which dependencies can fail without breaking the core user promise and which ones require fail-closed behavior.

## Operational Signals

- Track run duration, tool-call latency, loop stops, approval waits, budget exhaustion, unsafe action blocks, and success evaluations.
- Add an alert for the first user-visible symptom and a second alert for the internal saturation signal that usually precedes it.

## Senior Tradeoff

More autonomy improves task completion but increases safety, audit, and recovery complexity. Human approval reduces risk but adds latency.

## Staff-Level Interview Drills

- How do you stop runaway tool loops?
- Which tool calls require human approval?
- How do you resume or cancel a partially completed run?

## Interview Explanation Script

"I will frame this as a LLM Agent Platform design, clarify the user promise and scale, then choose APIs and a data model before adding infrastructure. I will separate source-of-truth state from derived systems, make retries idempotent, and call out the first bottleneck, failure mode, security boundary, observability signal, and tradeoff."

## Follow-Up Questions

- Which data must be strongly consistent and which data can lag?
- What changes if traffic is 10 times larger?
- How would this design work across multiple regions?
- What is the first metric that would alert you to a bad user experience?
- How would you backfill, reprocess, or rebuild derived data?

## Interview Angle

Use this file to show judgment under constraints. Start from the user promise, make ownership explicit, choose the simplest viable design, and close with the risk and metric you would watch.

## Common Mistakes

- Designing derived caches or indexes as if they were the source of truth.
- Ignoring duplicate requests, retries, and idempotency.
- Skipping access control and abuse prevention.
- Forgetting to explain why the database choice fits the access pattern.
- Drawing asynchronous components without explaining ordering and replay.

## Mini Exercise

Change one constraint: 10x traffic, strict multi-region availability, or strong consistency for the main write. Explain exactly which component changes first and which tradeoff becomes worse.

---
## Navigation

[⬅ Previous](29-rag-knowledge-assistant.md) | [🏠 Home](../README.md) | [➡ Next](../interview-prep/README.md)
