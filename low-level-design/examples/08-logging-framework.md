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
from __future__ import annotations
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Protocol
from collections import deque
import threading

class LogLevel(IntEnum):
    DEBUG = 0
    INFO = 1
    WARN = 2
    ERROR = 3
    FATAL = 4

@dataclass
class LogRecord:
    level: LogLevel
    logger_name: str
    message: str
    fields: dict[str, str] = field(default_factory=dict)

class Filter(Protocol):
    def accept(self, record: LogRecord) -> bool: ...

class LevelFilter:
    def __init__(self, minimum: LogLevel) -> None:
        self.minimum = minimum

    def accept(self, record: LogRecord) -> bool:
        return record.level >= self.minimum

class LoggerNameFilter:
    """Accepts records whose logger_name matches an allowed prefix."""
    def __init__(self, allowed_prefixes: list[str]) -> None:
        self.allowed = tuple(allowed_prefixes)

    def accept(self, record: LogRecord) -> bool:
        return record.logger_name.startswith(self.allowed) if self.allowed else True

class Formatter(Protocol):
    def format(self, record: LogRecord) -> str: ...

class JsonFormatter:
    def format(self, record: LogRecord) -> str:
        import json
        return json.dumps(
            {"level": record.level.name, "logger": record.logger_name,
             "msg": record.message, "fields": record.fields}
        )

class Sink(Protocol):
    def write(self, payload: str) -> None: ...

class ConsoleSink:
    def write(self, payload: str) -> None:
        print(payload)

class AsyncDispatcher:
    """Bounded queue with explicit overflow policy."""
    def __init__(self, sinks: list[Sink], formatter: Formatter,
                 max_queue: int = 10_000, on_overflow: str = "drop_newest") -> None:
        self.sinks = sinks
        self.formatter = formatter
        self.queue: deque[LogRecord] = deque()
        self.max_queue = max_queue
        self.on_overflow = on_overflow
        self.lock = threading.Lock()
        self.cv = threading.Condition(self.lock)
        self.dropped = 0
        self.stop = False
        self.worker = threading.Thread(target=self._drain, daemon=True)
        self.worker.start()

    def submit(self, record: LogRecord) -> None:
        with self.cv:
            if len(self.queue) >= self.max_queue:
                if self.on_overflow == "drop_newest":
                    self.dropped += 1
                    return
                if self.on_overflow == "drop_oldest":
                    self.queue.popleft()
                # "block" mode falls through to wait below.
                while len(self.queue) >= self.max_queue and self.on_overflow == "block":
                    self.cv.wait()
            self.queue.append(record)
            self.cv.notify()

    def _drain(self) -> None:
        while not self.stop:
            with self.cv:
                while not self.queue and not self.stop:
                    self.cv.wait(timeout=0.1)
                if self.stop and not self.queue:
                    return
                record = self.queue.popleft()
                self.cv.notify()
            payload = self.formatter.format(record)
            for sink in self.sinks:
                try:
                    sink.write(payload)
                except Exception:
                    # Sink failure must not crash the dispatcher.
                    pass

class Logger:
    def __init__(self, name: str, filters: list[Filter], dispatcher: AsyncDispatcher) -> None:
        self.name = name
        self.filters = filters
        self.dispatcher = dispatcher

    def log(self, level: LogLevel, message: str, **fields: str) -> None:
        record = LogRecord(level=level, logger_name=self.name, message=message, fields=fields)
        # Filter chain: filter before formatting (cheap reject).
        for f in self.filters:
            if not f.accept(record):
                return
        self.dispatcher.submit(record)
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

## Concurrency Considerations

<!-- concurrency:hand-tailored -->

The logger is called from many threads; the dispatcher is async.

- **Log ordering**: two threads log within nanoseconds; the order in the file may not match the call order. Fix: include a high-resolution timestamp + thread ID; do not rely on file order for causality.
- **Bounded queue overflow**: the async dispatcher has a bounded queue; if producers outpace consumers, the queue fills. Fix: choose a policy explicitly - drop oldest, drop newest, block producer, or sample. Document the choice; silent drops are an incident waiting to happen.
- **Sink failures**: if a sink is slow or down, the queue backs up. Fix: per-sink isolated queue and worker; one slow sink does not block another.

---
## Navigation

[⬅ Previous](07-cache-design.md) | [🏠 Home](../../README.md) | [➡ Next](../../ai-system-design/README.md)
