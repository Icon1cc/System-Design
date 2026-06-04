# Library Management

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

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
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date, timedelta
from collections import deque

@dataclass
class BookTitle:
    isbn: str
    title: str
    author: str

@dataclass
class BookCopy:
    copy_id: str
    isbn: str
    available: bool = True

@dataclass
class Patron:
    patron_id: str
    name: str
    active_loans: int = 0
    max_loans: int = 5

@dataclass
class Loan:
    loan_id: str
    copy_id: str
    patron_id: str
    due_date: date
    returned: bool = False

@dataclass
class Reservation:
    reservation_id: str
    isbn: str
    patron_id: str
    placed_at: date

class FinePolicy:
    def calculate(self, loan: Loan, return_date: date) -> int:
        days_late = (return_date - loan.due_date).days
        return max(0, days_late) * 50  # 50 cents per day late

class Catalog:
    def __init__(self) -> None:
        self.titles: dict[str, BookTitle] = {}
        self.copies: dict[str, BookCopy] = {}
        self.copies_by_isbn: dict[str, list[BookCopy]] = {}

    def add_copy(self, copy: BookCopy) -> None:
        self.copies[copy.copy_id] = copy
        self.copies_by_isbn.setdefault(copy.isbn, []).append(copy)

    def find_available(self, isbn: str) -> BookCopy | None:
        for copy in self.copies_by_isbn.get(isbn, []):
            if copy.available:
                return copy
        return None

class LoanService:
    LOAN_DAYS = 14

    def __init__(self, catalog: Catalog, fine_policy: FinePolicy) -> None:
        self.catalog = catalog
        self.fine_policy = fine_policy
        self.loans: dict[str, Loan] = {}
        self.reservations: dict[str, deque[Reservation]] = {}  # by isbn
        self._next_loan = 1

    def lend(self, isbn: str, patron: Patron) -> Loan:
        if patron.active_loans >= patron.max_loans:
            raise ValueError("patron at loan limit")
        copy = self.catalog.find_available(isbn)
        if copy is None:
            raise ValueError("no available copy")
        copy.available = False
        patron.active_loans += 1
        loan = Loan(
            loan_id=f"loan-{self._next_loan}",
            copy_id=copy.copy_id,
            patron_id=patron.patron_id,
            due_date=date.today() + timedelta(days=self.LOAN_DAYS),
        )
        self._next_loan += 1
        self.loans[loan.loan_id] = loan
        return loan

    def return_copy(self, loan_id: str, return_date: date, patron: Patron) -> int:
        loan = self.loans[loan_id]
        if loan.returned:
            return 0
        copy = self.catalog.copies[loan.copy_id]
        loan.returned = True
        patron.active_loans -= 1
        fine = self.fine_policy.calculate(loan, return_date)
        # If a reservation queue exists for this isbn, fulfill the head;
        # otherwise mark copy available.
        queue = self.reservations.get(copy.isbn)
        if queue:
            head = queue.popleft()
            # Caller would notify head.patron_id; copy stays unavailable
            # until they pick it up (with TTL on the held copy, omitted).
            copy.available = False
        else:
            copy.available = True
        return fine

    def reserve(self, isbn: str, patron: Patron) -> Reservation:
        if self.catalog.find_available(isbn) is not None:
            raise ValueError("copy is available; lend instead")
        rsv = Reservation(
            reservation_id=f"rsv-{patron.patron_id}-{isbn}",
            isbn=isbn,
            patron_id=patron.patron_id,
            placed_at=date.today(),
        )
        self.reservations.setdefault(isbn, deque()).append(rsv)
        return rsv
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

Reservation and lending are inherently contended.

- **Last-copy race**: two patrons request the last copy of a book at the same instant; both get a successful reservation. Fix: atomic CAS on copy state from `available` to `reserved`, with the other request getting a clear "not available" response.
- **Return race**: patron returns a copy while another patron is checking it out; the system must either hold the existing checkout or release the copy, never both. Fix: per-copy lock or a state machine with allowed transitions.
- **Reservation queue ordering**: when a copy returns, the reservation queue must select the next patron deterministically. Fix: persistent queue with monotonic position numbers; tie-breakers on submission time.

---
## Navigation

[⬅ Previous](05-splitwise.md) | [🏠 Home](../../README.md) | [➡ Next](07-cache-design.md)
