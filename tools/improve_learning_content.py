#!/usr/bin/env python3
"""Improve repeated concept-note sections with folder-specific study guidance."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Profile:
    area: str
    scenario: str
    checklist: tuple[str, ...]


PROFILES = {
    "fundamentals": Profile(
        area="core system design reasoning",
        scenario="a notes app request from browser action to stored state and back",
        checklist=(
            "Can you name the user promise in plain language?",
            "Can you identify state that must be durable and state that can be derived?",
            "Can you explain one failure mode without naming vendor tools?",
            "Can you connect the topic to latency, scale, or reliability?",
        ),
    ),
    "networking": Profile(
        area="request flow, protocol behavior, and edge delivery",
        scenario="a web page load through DNS, TLS, proxies, APIs, and a CDN edge",
        checklist=(
            "Can you trace the request from client to service and back?",
            "Can you state where latency is added or reduced?",
            "Can you choose a protocol based on payload, streaming, and reliability needs?",
            "Can you explain timeout, retry, and connection behavior?",
        ),
    ),
    "api-design": Profile(
        area="service contracts and client-visible behavior",
        scenario="a booking API with create, confirm, cancel, list, and retry flows",
        checklist=(
            "Can you name the resource owner and allowed state transitions?",
            "Can you make unsafe writes idempotent?",
            "Can you define pagination, validation, and error behavior?",
            "Can you explain how the contract evolves without breaking old clients?",
        ),
    ),
    "databases": Profile(
        area="durable state, access patterns, and correctness guarantees",
        scenario="an order workflow with users, inventory, payments, and audit events",
        checklist=(
            "Can you state the source of truth and the required indexes?",
            "Can you explain transaction and consistency needs from user impact?",
            "Can you separate primary data from derived indexes or caches?",
            "Can you describe backup, rebuild, or migration behavior?",
        ),
    ),
    "caching": Profile(
        area="latency reduction, load reduction, and stale-data control",
        scenario="a product detail page with price, inventory, recommendations, and reviews",
        checklist=(
            "Can you define cache key, value, TTL, owner, and invalidation trigger?",
            "Can you state exactly what stale data means to the user?",
            "Can you handle misses, stampedes, hot keys, and backend overload?",
            "Can you explain why this cache is safer than a simpler database read?",
        ),
    ),
    "scalability": Profile(
        area="growth, overload, partitioning, and capacity planning",
        scenario="a flash-sale launch with read spikes, write contention, and tenant skew",
        checklist=(
            "Can you identify the first saturated resource with rough numbers?",
            "Can you scale reads, writes, and async work separately?",
            "Can you name the partition key and the hot-partition risk?",
            "Can you define backpressure or degradation before failure?",
        ),
    ),
    "distributed-systems": Profile(
        area="coordination, ordering, and partial failure",
        scenario="an order pipeline spanning inventory, payment, fulfillment, and notifications",
        checklist=(
            "Can you state the invariant that coordination protects?",
            "Can you handle duplicate, delayed, reordered, or lost messages?",
            "Can you explain partition behavior and recovery?",
            "Can you justify why simpler ownership is not enough?",
        ),
    ),
    "messaging-streaming": Profile(
        area="asynchronous delivery, fanout, replay, and lag",
        scenario="notification delivery across email, SMS, push, retries, and dead letters",
        checklist=(
            "Can you distinguish tasks, commands, events, and streams?",
            "Can you state delivery semantics and idempotency needs?",
            "Can you define retry, dead-letter, replay, and ordering behavior?",
            "Can you monitor lag, queue depth, poison messages, and duplicate work?",
        ),
    ),
    "storage-systems": Profile(
        area="large-object storage, metadata ownership, durability, and cost",
        scenario="profile photos, video segments, thumbnails, audit logs, and restores",
        checklist=(
            "Can you separate bytes, metadata, indexes, and logs?",
            "Can you choose object, file, block, or log storage from the access pattern?",
            "Can you explain lifecycle, retention, and restore behavior?",
            "Can you connect storage choice to CDN, compliance, and cost?",
        ),
    ),
    "architecture-patterns": Profile(
        area="service shape, team ownership, coupling, and migration",
        scenario="a marketplace evolving from one deployable service to multiple bounded services",
        checklist=(
            "Can you state the problem the pattern solves and the cost it adds?",
            "Can you explain data ownership and deployability?",
            "Can you avoid choosing microservices by default?",
            "Can you describe the migration or rollback path?",
        ),
    ),
    "reliability": Profile(
        area="failure handling, user promises, and recovery",
        scenario="checkout when payment, inventory, email, or a regional dependency degrades",
        checklist=(
            "Can you define the SLO or user-visible reliability target?",
            "Can you bound retries with timeout, backoff, jitter, and idempotency?",
            "Can you explain graceful degradation and disaster recovery?",
            "Can you name the alert and operator action?",
        ),
    ),
    "observability": Profile(
        area="production visibility, debugging, and actionable alerts",
        scenario="a chat message send path across services, queues, workers, and storage",
        checklist=(
            "Can you choose logs, metrics, traces, and events for the right job?",
            "Can you track latency, errors, saturation, and correctness?",
            "Can you connect traces across sync and async boundaries?",
            "Can you define an alert that points to a useful runbook action?",
        ),
    ),
    "security": Profile(
        area="trust boundaries, permissions, secrets, and abuse resistance",
        scenario="a file-sharing workflow with private documents, public links, admins, and abuse reports",
        checklist=(
            "Can you separate authentication from authorization?",
            "Can you identify trust boundaries and sensitive operations?",
            "Can you scope secrets, tokens, and audit logs?",
            "Can you explain fail-closed behavior and blast-radius limits?",
        ),
    ),
    "performance": Profile(
        area="latency, throughput, saturation, and measurement",
        scenario="search autocomplete with a strict p95 latency target and a slow dependency",
        checklist=(
            "Can you define the user-visible latency or throughput target?",
            "Can you break the request into a latency budget?",
            "Can you identify p95, p99, and saturation risks?",
            "Can you verify an optimization without harming correctness?",
        ),
    ),
    "cloud-infrastructure": Profile(
        area="deployable infrastructure, managed services, cost, and operations",
        scenario="a URL shortener mapped to compute, load balancers, databases, object storage, and queues",
        checklist=(
            "Can you map every architecture box to an infrastructure primitive?",
            "Can you state what the team operates and what is managed?",
            "Can you connect cost, scaling, reliability, and deployment behavior?",
            "Can you include rollback, monitoring, and infrastructure ownership?",
        ),
    ),
    "high-level-design": Profile(
        area="complete architecture presentation and tradeoff reasoning",
        scenario="a notification system with requirements, estimates, APIs, data, components, and failure handling",
        checklist=(
            "Can you connect every component to a requirement?",
            "Can you name source-of-truth and derived stores?",
            "Can you show read, write, async, and failure paths?",
            "Can you close with bottleneck, metric, security boundary, and tradeoff?",
        ),
    ),
    "low-level-design": Profile(
        area="object models, APIs, relationships, and extensibility",
        scenario="a parking lot or rate limiter design with entities, classes, APIs, and sequence flow",
        checklist=(
            "Can you derive entities from requirements before naming patterns?",
            "Can you keep class responsibilities cohesive?",
            "Can you explain sequence flow and error behavior?",
            "Can you add extensibility without speculative abstractions?",
        ),
    ),
    "ai-system-design": Profile(
        area="model-backed products, retrieval, evaluation, safety, and cost",
        scenario="a private-document RAG assistant with ingestion, ACL filtering, retrieval, generation, and evaluation",
        checklist=(
            "Can you separate source data, derived features, prompts, outputs, and audit logs?",
            "Can you define quality, latency, cost, safety, and freshness metrics?",
            "Can you enforce permissions before model output reaches the user?",
            "Can you version models, prompts, embeddings, and evaluation datasets?",
        ),
    ),
}

SKIP_DIRS = {
    "case-studies",
    "cheatsheets",
    "diagrams",
    "mocks",
    "quizzes",
    "templates",
    "tools",
}


def iter_concept_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*.md")):
        rel_parts = path.relative_to(ROOT).parts
        if not rel_parts or path.name == "README.md" or path.parent == ROOT:
            continue
        if rel_parts[0] in SKIP_DIRS:
            continue
        if rel_parts[:2] == ("low-level-design", "examples"):
            continue
        if rel_parts[0] in PROFILES:
            files.append(path)
    return files


def replace_section(text: str, heading: str, replacement_body: str, next_heading: str) -> str:
    pattern = re.compile(
        rf"{re.escape(heading)}\n\n.*?(?=\n{re.escape(next_heading)}\n\n)",
        re.DOTALL,
    )
    return pattern.sub(f"{heading}\n\n{replacement_body}\n", text)


def insert_before_quick_check(text: str, body: str) -> str:
    if "## Applied Review Checklist" in text:
        return text
    marker = "\n## Quick Check\n\n"
    if marker not in text:
        return text
    return text.replace(marker, f"\n{body}\n{marker}", 1)


def title_for(path: Path, text: str) -> str:
    first = text.splitlines()[0] if text.splitlines() else path.stem
    return first.removeprefix("# ").strip()


def improve_file(path: Path) -> bool:
    profile = PROFILES[path.relative_to(ROOT).parts[0]]
    original = path.read_text(encoding="utf-8")
    title = title_for(path, original)

    text = original
    text = replace_section(
        text,
        "## Intuition",
        (
            f"{title} is useful when you need to make a concrete design decision about {profile.area}. "
            "Start with the user workflow, then ask what state, dependency, constraint, or failure mode this topic changes.\n\n"
            f"When studying it, trace {profile.scenario}. Name the owner, source of truth, freshness tolerance, scaling limit, and operational signal."
        ),
        "## Explanation",
    )
    text = replace_section(
        text,
        "## How It Works Step by Step",
        (
            f"1. Start with {profile.scenario}.\n"
            f"2. Identify where {title} changes the design.\n"
            "3. Name the source of truth, derived state, and external dependencies.\n"
            "4. Walk the normal path, then the retry, stale-data, overload, and partial-failure paths.\n"
            "5. Choose the consistency, latency, durability, delivery, or safety guarantee that the user workflow needs.\n"
            "6. Define the metric, alert, trace, or audit event that proves the design is working.\n"
            "7. State the tradeoff and the condition that would make you revisit it."
        ),
        "## Example",
    )
    text = replace_section(
        text,
        "## Interview Angle",
        (
            f"Interviewers use {title} to test whether you can move from requirement to mechanism to tradeoff. "
            "A strong answer should include where it fits in the architecture, which user promise it protects, which cost or risk it adds, and which signal would prove the choice is wrong.\n\n"
            "Use this answer shape: requirement, design choice, tradeoff, failure mode, and validation signal."
        ),
        "## Mini Exercise",
    )
    text = replace_section(
        text,
        "## Mini Exercise",
        (
            f"Apply {title} to {profile.scenario}. Write the user workflow, source of truth, relevant API or state transition, failure path, tradeoff, and first metric you would alert on."
        ),
        "## Mermaid Diagram",
    )

    checklist = "\n".join(f"- {item}" for item in profile.checklist)
    text = insert_before_quick_check(
        text,
        f"## Applied Review Checklist\n\n{checklist}\n",
    )

    if text == original:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    changed = [path for path in iter_concept_files() if improve_file(path)]
    print(f"Improved {len(changed)} concept files.")
    for path in changed:
        print(f"- {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
