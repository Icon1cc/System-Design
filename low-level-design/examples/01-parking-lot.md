# Parking Lot

## Intuition

Parking Lot is easiest to understand by tracing one real workflow or decision. Ask what user promise is being protected, where state lives, and what would break first if the design were wrong.

## Explanation

This topic connects requirements, data flow, ownership, scale, failure handling, and operational signals. Treat each section as a way to justify a design decision instead of naming technology by habit.

## Why It Matters

This matters because system design interviews and production reviews both reward clear tradeoff reasoning. A useful answer explains what improves, what gets worse, and how the system will be measured after launch.

## Example

Trace one request through the normal path, then trace the same request through a retry, cache miss, overloaded dependency, or partial failure. The second trace usually reveals the real design tradeoff.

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

[⬅ Previous](README.md) | [🏠 Home](../../README.md) | [➡ Next](02-elevator-system.md)
