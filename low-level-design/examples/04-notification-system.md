# Notification System

## Intuition

Notification System is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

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
from dataclasses import dataclass
from typing import Protocol

@dataclass
class Notification:
    notification_id: str
    user_id: str
    channel: str
    body: str

class ChannelSender(Protocol):
    def send(self, notification: Notification) -> None: ...

class EmailSender:
    def send(self, notification: Notification) -> None:
        print(f"email:{notification.user_id}:{notification.body}")

class NotificationDispatcher:
    def __init__(self, senders: dict[str, ChannelSender]):
        self.senders = senders

    def dispatch(self, notification: Notification) -> None:
        sender = self.senders[notification.channel]
        sender.send(notification)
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

[⬅ Previous](03-rate-limiter.md) | [🏠 Home](../../README.md) | [➡ Next](05-splitwise.md)
