# Transactions and ACID

## Beginner-Friendly Intuition

A transaction is a promise that a group of database changes behaves like one safe operation. If you transfer money, reserve the last hotel room, or confirm a payment, the system should not complete only half of the work.

ACID is the set of properties that makes that promise useful:

- **Atomicity:** all changes happen, or none of them happen.
- **Consistency:** business rules and constraints remain true.
- **Isolation:** concurrent transactions do not observe unsafe intermediate states.
- **Durability:** committed changes survive crashes.

## Formal Explanation

A database transaction groups reads and writes into a unit of work. The database tracks the transaction, applies concurrency control, writes enough recovery information, and commits or rolls back the unit.

Atomicity is usually implemented with transaction logs and rollback behavior. Consistency is enforced through constraints, application invariants, and correct transaction boundaries. Isolation is implemented with locks, MVCC, timestamps, or serializable validation. Durability is implemented with write-ahead logs, fsync policies, replication, and recovery procedures.

## Why the Concept Matters in Real Jobs

Transactions are where business correctness meets infrastructure. A payment system, booking system, inventory system, bank ledger, subscription system, or marketplace payout system can lose trust quickly if a write partially succeeds.

Transactions also shape scale. Stronger transactional guarantees usually increase coordination, lock contention, and write latency. The engineering skill is to protect the invariants that must be protected while avoiding unnecessary global coordination.

## How It Works Step by Step

1. The application starts a transaction.
2. The database gives the transaction a view of data according to the isolation level.
3. The application reads the current state needed for a decision.
4. The application writes all related changes inside the transaction.
5. Constraints and invariants are checked.
6. The database commits the transaction atomically or rolls it back.
7. The write-ahead log or equivalent recovery mechanism ensures committed data can be recovered after a crash.
8. Replication may copy the committed change to other nodes, synchronously or asynchronously.

## Real-World Example

For hotel booking, the system may need to create a reservation, mark inventory unavailable, store a payment authorization, and record an audit event. If the reservation is created but inventory is not updated, two guests may book the same room. If inventory is updated but the reservation is missing, the room may disappear from sale.

A transaction lets the system commit those related changes together. If the payment authorization requires an external provider, the design may use a local transaction plus a saga, because the external provider cannot usually participate in the same database transaction.

## Common Mistakes

- Assuming ACID automatically protects business invariants that are not actually checked.
- Using weak isolation for workflows that have write races.
- Holding transactions open while waiting for slow network calls.
- Mixing external API calls into a database transaction and creating long lock times.
- Treating replicas as current when replication is asynchronous.

## Interview Angle

Interviewers expect you to know where transactions are required and where they are too expensive. Good examples include inventory reservation, money movement, idempotency records, account updates, and seat booking.

A strong answer says: "This invariant must hold, so I would protect it with a transaction or a constraint. I would keep the transaction short and move slow external work into a saga or background workflow."

## Mini Exercise

Design the transaction boundary for buying the last ticket to a concert. Write which rows are read, which rows are written, which invariant must hold, and what happens if two users click buy at the same time.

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

## Quick Check

You understand transactions when you can name the invariant, choose the isolation level or constraint that protects it, and explain why the transaction should be short.

---
## Navigation

[⬅ Previous](04-indexes.md) | [🏠 Home](../README.md) | [➡ Next](06-isolation-levels.md)
