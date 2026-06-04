# Splitwise

## Intuition

Splitwise is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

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

[⬅ Previous](04-notification-system.md) | [🏠 Home](../../README.md) | [➡ Next](06-library-management.md)
