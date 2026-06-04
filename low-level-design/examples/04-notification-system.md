# Notification System

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to create notifications, choose channels, render templates, respect preferences, and retry provider delivery safely. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `Notification`
- `Recipient`
- `Preference`
- `Template`
- `ChannelSender`
- `Dispatcher`

## Classes

```python
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Protocol
from collections import deque

@dataclass
class Notification:
    notification_id: str
    user_id: str
    channel: str
    template_id: str
    params: dict[str, str]
    attempts: int = 0

@dataclass
class Preference:
    user_id: str
    enabled_channels: set[str] = field(default_factory=set)

class TemplateRenderer:
    def __init__(self, templates: dict[str, str]):
        self.templates = templates

    def render(self, template_id: str, params: dict[str, str]) -> str:
        return self.templates[template_id].format(**params)

class PreferenceService(Protocol):
    def get(self, user_id: str) -> Preference: ...

class ChannelSender(Protocol):
    def send(self, user_id: str, body: str) -> None: ...

class EmailSender:
    def send(self, user_id: str, body: str) -> None:
        # Real implementation would call SMTP/SES.
        print(f"email:{user_id}:{body}")

@dataclass
class RetryPolicy:
    max_attempts: int = 5
    base_delay_ms: int = 100

    def should_retry(self, attempts: int) -> bool:
        return attempts < self.max_attempts

class NotificationDispatcher:
    def __init__(
        self,
        senders: dict[str, ChannelSender],
        renderer: TemplateRenderer,
        preferences: PreferenceService,
        retry_policy: RetryPolicy,
    ):
        self.senders = senders
        self.renderer = renderer
        self.preferences = preferences
        self.retry_policy = retry_policy
        self.retry_queue: deque[Notification] = deque()
        self.seen_ids: set[str] = set()  # idempotency

    def dispatch(self, n: Notification) -> None:
        # Idempotency: skip duplicates by notification_id.
        if n.notification_id in self.seen_ids:
            return
        # Re-check preference at send time, not at enqueue.
        pref = self.preferences.get(n.user_id)
        if n.channel not in pref.enabled_channels:
            return
        body = self.renderer.render(n.template_id, n.params)
        try:
            self.senders[n.channel].send(n.user_id, body)
            self.seen_ids.add(n.notification_id)
        except Exception:
            n.attempts += 1
            if self.retry_policy.should_retry(n.attempts):
                self.retry_queue.append(n)
            # Otherwise: surface to dead-letter queue (omitted).
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/notifications
GET /v1/notifications/{id}
PUT /v1/preferences/{user_id}
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | NotificationService, TemplateRenderer, PreferenceService, ChannelSender, DeliveryAttempt, RetryPolicy |
| Main invariant | A user must not receive a notification through a channel they disabled, and a retry must not duplicate a successful provider delivery. |
| Pattern fit | Strategy for channels, Template Method for rendering, Retry policy object, Provider adapters. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    NotificationService --> PreferenceService
    NotificationService --> TemplateRenderer
    NotificationService --> ChannelSender
    ChannelSender --> DeliveryAttempt
    DeliveryAttempt --> RetryPolicy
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

The dispatcher and the channel senders are concurrent.

- **Send-once guarantee**: the same notification can be enqueued twice (retry, duplicate event); without dedup, the user receives two emails. Fix: idempotency key on the notification record; sender checks the key before send.
- **Provider rate limits**: the dispatcher fans out to N providers, each with its own rate limit. Fix: per-provider thread pool with bounded queue and per-provider token bucket.
- **Preference change race**: user unsubscribes while a notification is in flight; the in-flight send must respect the latest preference. Fix: re-check preferences immediately before send, not at enqueue time.

---
## Navigation

[⬅ Previous](03-rate-limiter.md) | [🏠 Home](../../README.md) | [➡ Next](05-splitwise.md)
