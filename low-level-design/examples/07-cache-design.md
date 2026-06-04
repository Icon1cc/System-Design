# Cache Design

## Intuition

Cache Design is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Requirements

Design a low-level model to store key-value entries with capacity limits, TTLs, and pluggable eviction policy. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `Cache`
- `CacheEntry`
- `EvictionPolicy`
- `LRUPolicy`
- `Clock`

## Classes

```python
from collections import OrderedDict
from dataclasses import dataclass
import time

@dataclass
class CacheEntry:
    value: str
    expires_at: float

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.items: OrderedDict[str, CacheEntry] = OrderedDict()

    def get(self, key: str) -> str | None:
        entry = self.items.get(key)
        if entry is None or entry.expires_at < time.time():
            self.items.pop(key, None)
            return None
        self.items.move_to_end(key)
        return entry.value

    def put(self, key: str, value: str, ttl_seconds: int) -> None:
        self.items[key] = CacheEntry(value, time.time() + ttl_seconds)
        self.items.move_to_end(key)
        while len(self.items) > self.capacity:
            self.items.popitem(last=False)
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
GET /v1/cache/{key}
PUT /v1/cache/{key}
DELETE /v1/cache/{key}
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | Cache, CacheEntry, Storage, EvictionPolicy, Loader, MetricsCollector |
| Main invariant | A get operation must not return an expired entry, and eviction must keep storage within capacity after writes. |
| Pattern fit | Strategy for eviction, Decorator for metrics, Adapter for storage backends. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    Cache --> Storage
    Cache --> EvictionPolicy
    Cache --> Loader
    Storage --> CacheEntry
    Cache --> MetricsCollector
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

[⬅ Previous](06-library-management.md) | [🏠 Home](../../README.md) | [➡ Next](08-logging-framework.md)
