# Logging Framework

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to format log records, route them to sinks, support levels, and avoid coupling application code to output mechanisms. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `Logger`
- `LogRecord`
- `LogLevel`
- `Formatter`
- `Sink`
- `ConsoleSink`

## Classes

```python
from dataclasses import dataclass
from enum import IntEnum
from typing import Protocol

class LogLevel(IntEnum):
    INFO = 1
    WARN = 2
    ERROR = 3

@dataclass
class LogRecord:
    level: LogLevel
    message: str
    fields: dict[str, str]

class Sink(Protocol):
    def write(self, record: LogRecord) -> None: ...

class ConsoleSink:
    def write(self, record: LogRecord) -> None:
        print(f"{record.level.name}: {record.message} {record.fields}")

class Logger:
    def __init__(self, minimum_level: LogLevel, sinks: list[Sink]):
        self.minimum_level = minimum_level
        self.sinks = sinks

    def log(self, record: LogRecord) -> None:
        if record.level < self.minimum_level:
            return
        for sink in self.sinks:
            sink.write(record)
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/logs
GET /v1/logs/search
PUT /v1/logging/config
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | Logger, LogEvent, Formatter, Appender, Sink, LevelFilter, AsyncDispatcher |
| Main invariant | Filtering must happen before expensive formatting when possible, and async logging must define behavior when the queue is full. |
| Pattern fit | Chain of responsibility for filters, Strategy for formatters, Adapter for sinks, Producer-consumer for async dispatch. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    Logger --> LevelFilter
    Logger --> LogEvent
    LogEvent --> Formatter
    Logger --> AsyncDispatcher
    AsyncDispatcher --> Appender
    Appender --> Sink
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

---
## Navigation

[⬅ Previous](07-cache-design.md) | [🏠 Home](../../README.md) | [➡ Next](../../ai-system-design/README.md)
