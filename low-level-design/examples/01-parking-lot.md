# Parking Lot

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to park vehicles, allocate compatible spots, issue tickets, calculate fees, and release spots on exit. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `ParkingLot`
- `ParkingFloor`
- `ParkingSpot`
- `Vehicle`
- `Ticket`
- `FeeCalculator`
- `Payment`

## Classes

```python
from dataclasses import dataclass
from enum import Enum

class SpotType(Enum):
    COMPACT = "compact"
    LARGE = "large"

@dataclass
class Vehicle:
    plate: str
    required_spot: SpotType

@dataclass
class ParkingSpot:
    spot_id: str
    spot_type: SpotType
    occupied: bool = False

    def can_fit(self, vehicle: Vehicle) -> bool:
        return not self.occupied and self.spot_type == vehicle.required_spot

@dataclass
class Ticket:
    ticket_id: str
    plate: str
    spot_id: str

class ParkingLot:
    def __init__(self, spots: list[ParkingSpot]):
        self.spots = {spot.spot_id: spot for spot in spots}

    def park(self, vehicle: Vehicle) -> Ticket:
        for spot in self.spots.values():
            if spot.can_fit(vehicle):
                spot.occupied = True
                return Ticket(f"ticket-{vehicle.plate}", vehicle.plate, spot.spot_id)
        raise ValueError("no compatible spot available")

    def exit(self, ticket: Ticket) -> None:
        self.spots[ticket.spot_id].occupied = False
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/parking/tickets
POST /v1/parking/tickets/{ticket_id}/checkout
GET /v1/parking/availability
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | ParkingLot, ParkingFloor, ParkingSpot, Vehicle, Ticket, PricingPolicy, PaymentService |
| Main invariant | A spot cannot be assigned to two active tickets, and a ticket cannot be closed before payment or a manual override. |
| Pattern fit | Strategy for pricing and spot assignment, Repository for persistence, State pattern for ticket lifecycle. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    ParkingLot --> ParkingFloor
    ParkingFloor --> ParkingSpot
    Ticket --> Vehicle
    Ticket --> ParkingSpot
    Ticket --> PricingPolicy
    Ticket --> PaymentService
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

The single-threaded model has two race conditions in production.

- **Spot allocation race**: two threads call `assign_spot` concurrently and both find the same spot free; both write the same spot to two different vehicles. Fix: lock the parking-lot or per-floor mutex around find-then-claim, OR use atomic compare-and-set on the spot's `occupied_by` field.
- **Ticket counter race**: two concurrent assignments produce duplicate ticket IDs if the counter increment is not atomic. Fix: an atomic counter or UUIDs.

For very high arrival rates, partition the lot by floor or zone and lock per-partition; allocations across partitions never contend.

---
## Navigation

[⬅ Previous](README.md) | [🏠 Home](../../README.md) | [➡ Next](02-elevator-system.md)
