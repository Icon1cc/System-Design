# Rate Limiter

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to decide whether a subject may perform an action under a policy while supporting safe retries and fast decisions. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `RateLimitPolicy`
- `TokenBucket`
- `RateLimiter`
- `Decision`
- `Clock`

## Classes

```python
from dataclasses import dataclass
from typing import Protocol

@dataclass
class RateLimitPolicy:
    policy_id: str
    subject_key: str
    capacity: int
    refill_per_second: float
    version: int

@dataclass
class Decision:
    allowed: bool
    remaining: int
    retry_after_seconds: float
    policy_version: int

class Clock(Protocol):
    def now_seconds(self) -> float:
        ...

class PolicyRepository(Protocol):
    def policy_for(self, subject_id: str, action: str) -> RateLimitPolicy:
        ...

class CounterStore(Protocol):
    def consume_token_atomic(
        self,
        key: str,
        capacity: int,
        refill_per_second: float,
        now_seconds: float,
    ) -> tuple[bool, int, float]:
        ...

class RateLimiter:
    def __init__(self, policies: PolicyRepository, counters: CounterStore, clock: Clock):
        self.policies = policies
        self.counters = counters
        self.clock = clock

    def check(self, subject_id: str, action: str) -> Decision:
        policy = self.policies.policy_for(subject_id, action)
        allowed, remaining, retry_after = self.counters.consume_token_atomic(
            key=f"{policy.policy_id}:{policy.subject_key}",
            capacity=policy.capacity,
            refill_per_second=policy.refill_per_second,
            now_seconds=self.clock.now_seconds(),
        )
        return Decision(allowed, remaining, retry_after, policy.version)
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/rate-limits/check
PUT /v1/rate-limits/policies/{policy_id}
GET /v1/rate-limits/usage/{subject_id}
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | RateLimiter, RateLimitPolicy, Algorithm, CounterStore, Clock, Decision |
| Main invariant | A decision must be based on one policy version and one atomic counter update for the selected subject key. |
| Pattern fit | Strategy for algorithms, Repository for policies, Adapter for counter storage, Clock injection for tests. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    RateLimiter --> RateLimitPolicy
    RateLimiter --> Algorithm
    Algorithm --> CounterStore
    Algorithm --> Clock
    RateLimiter --> Decision
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Service
    participant Domain
    participant Store
    Client->>API: Submit command
    API->>Service: Validate and authorize
    Service->>Store: Load current state
    Store-->>Service: State
    Service->>Domain: Execute domain behavior
    Domain-->>Service: Result or domain event
    Service->>Store: Persist changed state
    Service-->>API: Response DTO
    API-->>Client: HTTP response
```

## Extensibility Points

- Add new policies or algorithms through interfaces instead of conditionals scattered across services.
- Keep persistence and provider integrations outside domain objects.
- Add events for workflows that need notifications, audit logs, or async processing.
- Add tests for invalid states, not only the happy path.

## Edge Cases and Tests

| Risk | Test or design response |
|---|---|
| Duplicate command | Make the service idempotent or reject the second command with a clear domain error. |
| Invalid transition | Keep state transitions inside domain methods and test forbidden moves. |
| Concurrent update | Use a lock, version check, or transaction boundary where the invariant is enforced. |
| External dependency failure | Keep provider calls behind interfaces and test timeout, retry, and compensation behavior. |

## Common Mistakes

- Putting business rules only in controllers.
- Creating many classes that do not own behavior.
- Letting database schemas dictate every domain boundary.
- Ignoring concurrency and duplicate commands.

## Interview Angle

Explain entities first, then invariants, then class relationships, then one sequence flow. A strong LLD answer shows that the design can change without turning into tangled code.

## Mini Exercise

Add one requirement to this design and identify the smallest class or interface that should change. If many unrelated classes must change, the boundary is too weak.

## Concurrency Considerations

<!-- concurrency:hand-tailored -->

The token-bucket counter is the contention point.

- **Read-modify-write race**: two requests check tokens, both see 1 available, both decrement to 0; one request was over-allowed. Fix: atomic `INCRBY -1` on Redis with a check-and-rollback, or a Lua script that runs the entire check-and-decrement atomically.
- **Time-source skew**: refill rate depends on wall clock; nodes with skewed clocks drift apart. Fix: pin to a logical clock or have the central store own the clock.
- **Hot tenant**: one tenant generates 90% of traffic; its bucket becomes the hot key. Fix: per-tenant sharding so the contention is localized, or local token-bucket caches with periodic reconciliation.

---
## Navigation

[⬅ Previous](02-elevator-system.md) | [🏠 Home](../../README.md) | [➡ Next](04-notification-system.md)
