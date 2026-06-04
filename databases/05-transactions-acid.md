# Transactions and ACID

## Intuition

Transactions and ACID is useful when you need to make a concrete design decision about durable state, access patterns, and correctness guarantees. Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.

When studying it, trace an order workflow with users, inventory, payments, and audit events. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal.

## Explanation

A database transaction groups reads and writes into a unit of work. The database tracks the transaction, applies concurrency control, writes enough recovery information, and commits or rolls back the unit.

Atomicity is usually implemented with transaction logs and rollback behavior. Consistency is enforced through constraints, application invariants, and correct transaction boundaries. Isolation is implemented with locks, MVCC, timestamps, or serializable validation. Durability is implemented with write-ahead logs, fsync policies, replication, and recovery procedures.

## Why It Matters

Transactions are where business correctness meets infrastructure. A payment system, booking system, inventory system, bank ledger, subscription system, or marketplace payout system can lose trust quickly if a write partially succeeds.

Transactions also shape scale. Stronger transactional guarantees usually increase coordination, lock contention, and write latency. The engineering skill is to protect the invariants that must be protected while avoiding unnecessary global coordination.

## How It Works Step by Step

1. Start with an order workflow with users, inventory, payments, and audit events.
2. Identify where Transactions and ACID changes the design.
3. Name the source of truth, derived state, and external dependencies.
4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.
5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.
6. Define the metric, alert, trace, or audit event that proves the design is working.
7. State the tradeoff and the condition that would make you revisit it.

## Example

For hotel booking, the system may need to create a reservation, mark inventory unavailable, store a payment authorization, and record an audit event. If the reservation is created but inventory is not updated, two guests may book the same room. If inventory is updated but the reservation is missing, the room may disappear from sale.

A transaction lets the system commit those related changes together. If the payment authorization requires an external provider, the design may use a local transaction plus a saga, because the external provider cannot usually participate in the same database transaction.

## Common Mistakes

- Assuming ACID automatically protects business invariants that are not actually checked.
- Using weak isolation for workflows that have write races.
- Holding transactions open while waiting for slow network calls.
- Mixing external API calls into a database transaction and creating long lock times.
- Treating replicas as current when replication is asynchronous.

## Interview Angle

Interviewers use Transactions and ACID to test whether you can move from requirement to mechanism to tradeoff. A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.

Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal.

## Mini Exercise

Apply Transactions and ACID to an order workflow with users, inventory, payments, and audit events. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on.

## Mermaid Diagram

```mermaid
sequenceDiagram
    participant App
    participant DB
    App->>DB: BEGIN
    App->>DB: Read inventory and user state
    App->>DB: Write reservation and inventory update
    DB->>DB: Check constraints and isolation rules
    alt Valid
        DB-->>App: COMMIT succeeds
    else Conflict or failure
        DB-->>App: ROLLBACK
    end
```

## Applied Review Checklist

- Can you state the source of truth and the required indexes?
- Can you explain transaction and consistency needs from user impact?
- Can you separate primary data from derived indexes or caches?
- Can you describe backup, rebuild, or migration behavior?

## Quick Check

You understand transactions when you can name the invariant, choose the isolation level or constraint that protects it, and explain why the transaction should be short.

---
## Navigation

[⬅ Previous](04-indexes.md) | [🏠 Home](../README.md) | [➡ Next](06-isolation-levels.md)
