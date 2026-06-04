# Splitwise

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to record shared expenses, split amounts, maintain balances, and settle debts between users. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `User`
- `Group`
- `Expense`
- `Split`
- `BalanceSheet`
- `Settlement`

## Classes

```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Split:
    user_id: str
    amount: Decimal

@dataclass
class Expense:
    paid_by: str
    splits: list[Split]

class BalanceSheet:
    def __init__(self):
        self.balances: dict[tuple[str, str], Decimal] = {}

    def add_expense(self, expense: Expense) -> None:
        for split in expense.splits:
            if split.user_id == expense.paid_by:
                continue
            key = (split.user_id, expense.paid_by)
            self.balances[key] = self.balances.get(key, Decimal("0")) + split.amount

    def amount_owed(self, from_user: str, to_user: str) -> Decimal:
        return self.balances.get((from_user, to_user), Decimal("0"))
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/groups
POST /v1/groups/{id}/expenses
GET /v1/users/{id}/balances
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | Group, Member, Expense, SplitStrategy, Ledger, SettlementService |
| Main invariant | Every expense must balance: sum(debits) equals sum(credits), and settlements must reduce outstanding balances deterministically. |
| Pattern fit | Strategy for split calculation, Value objects for money, Repository for ledger persistence. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    Group --> Member
    Group --> Expense
    Expense --> SplitStrategy
    Expense --> Ledger
    Ledger --> SettlementService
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

Concurrent expense additions stress the balance ledger.

- **Concurrent updates to the same pair**: two users add expenses involving Alice and Bob simultaneously; both read the current balance, both write conflicting updates. Fix: optimistic concurrency on balance rows (version number), retry on conflict, or per-pair lock.
- **Settlement race**: while a settlement transaction is in flight, a new expense is added; the settlement should reflect either the pre-expense state or the post-expense state, not a mix. Fix: serializable isolation for the settlement transaction, or a saga that takes a balance snapshot.
- **Group join/leave**: a user leaves the group mid-expense-creation; the expense must either include them or not, atomically. Fix: lock the group membership during expense creation.

---
## Navigation

[⬅ Previous](04-notification-system.md) | [🏠 Home](../../README.md) | [➡ Next](06-library-management.md)
