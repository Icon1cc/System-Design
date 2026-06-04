# Full Big Tech Loop Mock Interview

## Round Format

- Timebox: 45 minutes.
- First 5 minutes: clarify requirements.
- Next 10 minutes: APIs, data model, and capacity estimate.
- Next 15 minutes: high-level architecture and data flow.
- Next 10 minutes: scaling, reliability, security, and observability.
- Final 5 minutes: tradeoffs and follow-up questions.

## Interviewer Prompt

"Design full big tech loop for a large-scale product company. Focus on correctness first, then scale and operational behavior. Please state assumptions as you go."

## Expected Clarification Questions

- Who are the primary users and what is the core action?
- What must be strongly consistent?
- What is the read/write ratio?
- What latency target matters to users?
- What data retention and privacy constraints apply?

## Expected Design

A strong design includes an API layer, core service, durable data store, cache for hot reads, queue or stream for asynchronous work, observability pipeline, and clear failure handling. The exact components depend on the case, but each component must have a reason.

```mermaid
flowchart LR
    Client[Client] --> API[API gateway]
    API --> Core[Core service]
    Core --> Store[(Primary store)]
    Core --> Cache[(Cache)]
    Core --> Events[(Event stream)]
    Events --> Workers[Workers]
    Workers --> Observability[Observability]
```

## Scoring Rubric

- Requirements and assumptions: 20 points.
- Capacity estimation and constraints: 15 points.
- API and data model: 15 points.
- Architecture and data flow: 20 points.
- Reliability, security, and observability: 20 points.
- Communication and tradeoffs: 10 points.

## Excellent Answer Markers

- Explains why each component exists.
- Mentions idempotency, retries, and failure modes where relevant.
- Uses numbers to justify scale choices.
- Keeps the first version simple before expanding.
- Summarizes tradeoffs clearly.

## Red Flags

- No clarification questions.
- No data model.
- No failure handling.
- Technology list without reasoning.
- Ignoring abuse, privacy, or operational visibility.

## Follow-Up Questions

- How would the design change for multi-region availability?
- What is the first bottleneck you expect?
- How would you backfill or reprocess data?
- How would you test this system before launch?

## Self-Review Checklist

- Did I define success and scale?
- Did I explain the write path and read path?
- Did I name the source of truth?
- Did I discuss stale data and duplicate work?
- Did I close with a clear tradeoff summary?

---
## Navigation

[⬅ Previous](11-llm-agent-platform-mock.md) | [🏠 Home](../README.md) | [➡ Next](../quizzes/01-fundamentals-quiz.md)
