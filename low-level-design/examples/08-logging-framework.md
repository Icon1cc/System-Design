# Logging Framework

## Requirements

Design the low-level model for logging framework. The system should expose clear APIs, keep responsibilities separated, support future extension, and avoid hidden global state. The goal is not to produce every production class, but to show maintainable object boundaries.

## Entities

- `User`: actor that initiates commands.
- `LoggingFramework`: aggregate root for the main domain behavior.
- `Repository`: persistence boundary for loading and saving aggregates.
- `Service`: orchestration layer that validates commands and coordinates collaborators.
- `Event`: record of important state changes.

## Classes

```python
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional

class Status(Enum):
    ACTIVE = "active"
    CLOSED = "closed"

@dataclass
class User:
    user_id: str
    name: str

@dataclass
class DomainEvent:
    event_id: str
    event_type: str
    created_at: datetime
    payload: Dict[str, str]

@dataclass
class LoggingFramework:
    id: str
    owner_id: str
    status: Status = Status.ACTIVE
    events: List[DomainEvent] = field(default_factory=list)

    def close(self, actor: User) -> DomainEvent:
        if self.status == Status.CLOSED:
            raise ValueError("resource is already closed")
        self.status = Status.CLOSED
        event = DomainEvent(
            event_id=f"evt_{self.id}_closed",
            event_type="closed",
            created_at=datetime.utcnow(),
            payload={"actor_id": actor.user_id},
        )
        self.events.append(event)
        return event

class LoggingFrameworkRepository:
    def get(self, resource_id: str) -> Optional[LoggingFramework]:
        raise NotImplementedError

    def save(self, resource: LoggingFramework) -> None:
        raise NotImplementedError

class LoggingFrameworkService:
    def __init__(self, repository: LoggingFrameworkRepository):
        self.repository = repository

    def close_resource(self, resource_id: str, actor: User) -> DomainEvent:
        resource = self.repository.get(resource_id)
        if resource is None:
            raise ValueError("resource not found")
        event = resource.close(actor)
        self.repository.save(resource)
        return event
```

## Relationships

The service depends on a repository interface rather than a concrete database. The aggregate owns invariant checks. Events describe meaningful changes without forcing the aggregate to know about messaging infrastructure.

## APIs

```text
POST /v1/logging-framework/{id}/close
GET /v1/logging-framework/{id}
```

The API layer should translate HTTP requests into service commands, then translate domain errors into response codes. Keep validation at the boundary and invariants inside the domain object.

## Sequence Diagram

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Service
    participant Aggregate
    participant Repository
    Client->>API: Submit command
    API->>Service: Call domain service
    Service->>Repository: Load aggregate
    Repository-->>Service: Aggregate
    Service->>Aggregate: Execute behavior
    Aggregate-->>Service: Domain event
    Service->>Repository: Save aggregate
    Service-->>API: Result
    API-->>Client: Response
```

## Extensibility Points

- Add new policies as separate strategy objects when rules become complex.
- Add event publishers outside the aggregate so domain code remains testable.
- Add repository implementations for SQL, document storage, or in-memory tests.
- Add command objects if API inputs grow beyond simple parameters.

## Common Mistakes

- Putting all behavior in controllers and leaving domain classes as passive data bags.
- Making persistence code leak into every object.
- Using inheritance before there is a stable hierarchy.
- Ignoring invalid states and relying on comments to enforce rules.

## Interview Angle

For LLD interviews, explain your entities first, then show where invariants live. Interviewers are looking for maintainability, testability, and clear ownership more than a large class count.

## Mini Exercise

Add one new feature to this design without editing more than two classes. If the change spreads everywhere, identify the missing boundary.

---
## Navigation

[⬅ Previous](07-cache-design.md) | [🏠 Home](../../README.md) | [➡ Next](../../case-studies/01-url-shortener.md)
