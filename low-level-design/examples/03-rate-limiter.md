# Rate Limiter

## Intuition

Rate Limiter is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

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

## Common Mistakes

- Putting business rules only in controllers.
- Creating many classes that do not own behavior.
- Letting database schemas dictate every domain boundary.
- Ignoring concurrency and duplicate commands.

## Interview Angle

Explain entities first, then invariants, then class relationships, then one sequence flow. A strong LLD answer shows that the design can change without turning into tangled code.

## Mini Exercise

Add one requirement to this design and identify the smallest class or interface that should change. If many unrelated classes must change, the boundary is too weak.

---
## Navigation

[⬅ Previous](02-elevator-system.md) | [🏠 Home](../../README.md) | [➡ Next](04-notification-system.md)
