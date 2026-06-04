# Library Management

## Intuition

Library Management is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

## Requirements

Design a low-level model to catalog books, track physical copies, lend copies, accept returns, and prevent invalid loans. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `Book`
- `BookCopy`
- `Patron`
- `Loan`
- `Catalog`
- `LoanService`

## Classes

```python
from dataclasses import dataclass
from datetime import date, timedelta

@dataclass
class BookCopy:
    copy_id: str
    isbn: str
    available: bool = True

@dataclass
class Loan:
    loan_id: str
    copy_id: str
    patron_id: str
    due_date: date

class LoanService:
    def lend(self, copy: BookCopy, patron_id: str) -> Loan:
        if not copy.available:
            raise ValueError("copy is not available")
        copy.available = False
        return Loan(f"loan-{copy.copy_id}", copy.copy_id, patron_id, date.today() + timedelta(days=14))

    def return_copy(self, copy: BookCopy) -> None:
        copy.available = True
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
GET /v1/books/search
POST /v1/loans
POST /v1/loans/{id}/return
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | Catalog, BookTitle, BookCopy, Member, Loan, Reservation, FinePolicy |
| Main invariant | One physical copy can have at most one active loan, and a reservation can only be fulfilled by an available eligible copy. |
| Pattern fit | State pattern for copy availability, Strategy for fine policy, Repository for catalog lookup. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    Catalog --> BookTitle
    BookTitle --> BookCopy
    Member --> Loan
    Member --> Reservation
    Loan --> BookCopy
    Loan --> FinePolicy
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

[⬅ Previous](05-splitwise.md) | [🏠 Home](../../README.md) | [➡ Next](07-cache-design.md)
