# Cache Design

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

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

LRU cache mutation is not thread-safe by default.

- **Concurrent get/put**: a `get` reads a node and moves it to the front; a `put` evicts the same node it was about to move. Fix: a mutex on the cache, or fine-grained locking with a striped lock array.
- **TTL eviction race**: a background reaper deletes a key just as a writer extends its TTL. Fix: serialize TTL writes through the same lock that the reaper holds.
- **Sharded cache for low contention**: split the cache into N shards, each with its own lock; contention drops by N for uniformly distributed keys. Hot keys still land on one shard; for those, add request coalescing (single-flight) so concurrent misses share one fetch.

---
## Navigation

[⬅ Previous](06-library-management.md) | [🏠 Home](../../README.md) | [➡ Next](08-logging-framework.md)
