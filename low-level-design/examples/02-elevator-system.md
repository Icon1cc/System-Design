# Elevator System

## Intuition

Use this LLD example to practice assigning behavior to the right objects while keeping persistence and external systems behind interfaces.

## Explanation

A strong low-level design names entities, invariants, APIs, sequence flow, concurrency risk, extension points, and tests. Class lists are not enough.

## Why It Matters

LLD examples matter because they reveal whether a design can change safely without scattering rules across controllers, repositories, or utility classes.

## Example

Trace one command through validation, domain behavior, persistence, events, and error handling. Then add one requirement and identify the smallest boundary that should change.

## Requirements

Design a low-level model to accept hall and car requests, assign elevators, move cars, open doors, and handle capacity or maintenance states. The design should keep domain rules close to the objects that enforce them, keep persistence behind interfaces, and make future extension possible without rewriting every class.

## Entities

- `Elevator`
- `Request`
- `Controller`
- `Scheduler`
- `Door`
- `Floor`

## Classes

```python
from dataclasses import dataclass, field
from enum import Enum

class Direction(Enum):
    UP = "up"
    DOWN = "down"
    IDLE = "idle"

@dataclass(order=True)
class Request:
    floor: int
    direction: Direction

@dataclass
class Elevator:
    elevator_id: str
    current_floor: int = 0
    direction: Direction = Direction.IDLE
    stops: list[int] = field(default_factory=list)

    def add_stop(self, floor: int) -> None:
        if floor not in self.stops:
            self.stops.append(floor)
            self.stops.sort()

class NearestCarScheduler:
    def choose(self, elevators: list[Elevator], request: Request) -> Elevator:
        return min(elevators, key=lambda e: abs(e.current_floor - request.floor))

class ElevatorController:
    def __init__(self, elevators: list[Elevator], scheduler: NearestCarScheduler):
        self.elevators = elevators
        self.scheduler = scheduler

    def submit(self, request: Request) -> str:
        elevator = self.scheduler.choose(self.elevators, request)
        elevator.add_stop(request.floor)
        return elevator.elevator_id
```

## Relationships

The API layer converts requests into commands. The service layer coordinates the workflow. Domain classes enforce invariants such as availability, capacity, status transitions, or policy decisions. Repositories and external integrations should remain behind interfaces so domain logic can be tested without real infrastructure.

## APIs

```text
POST /v1/elevators/hall-requests
POST /v1/elevators/{id}/car-requests
GET /v1/elevators/{id}/state
```

## Design Review Upgrade

| Review point | Strong design answer |
|---|---|
| Core classes | ElevatorController, Scheduler, ElevatorCar, Door, Request, FloorButton, CarButton, Sensor |
| Main invariant | An elevator car must not move with doors open, and scheduler decisions must preserve passenger safety before efficiency. |
| Pattern fit | Strategy for scheduling, State pattern for car movement, Observer for sensor events. |
| Test focus | Cover invalid state, duplicate commands, concurrent updates, and boundary failures before adding convenience methods. |

## Class Relationship Diagram

```mermaid
classDiagram
    ElevatorController --> Scheduler
    Scheduler --> ElevatorCar
    ElevatorCar --> Door
    ElevatorCar --> Sensor
    Request --> FloorButton
    Request --> CarButton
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

The single-threaded scheduler has races when called from multiple floors at once.

- **Concurrent request submission**: two riders press the call button on different floors at the same instant; the scheduler reads queue, picks an elevator, but a third request slips in between read and write. Fix: lock the request queue around enqueue + scheduler-pick.
- **Elevator state race**: the elevator's current floor and direction are mutated by both the motion thread and the scheduler thread. Fix: a mutex on elevator state, or message-passing with a single owning thread per elevator.
- **Multi-elevator coordination**: two schedulers (one per elevator car) might both pick the same request. Fix: a single dispatcher thread that owns the queue, fanning out to elevator workers.

---
## Navigation

[⬅ Previous](01-parking-lot.md) | [🏠 Home](../../README.md) | [➡ Next](03-rate-limiter.md)
