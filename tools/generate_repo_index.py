#!/usr/bin/env python3
"""Generate a Markdown index of repository learning files."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "REPO_INDEX.md"
TITLE_OVERRIDES = {
    "README.md": "System Design",
    "ROADMAP.md": "Learning Path",
    "STUDY_PLAN.md": "Study Plan",
    "INTERVIEW_GUIDE.md": "Interview Guide",
    "GLOSSARY.md": "Glossary",
    "REPO_INDEX.md": "Repository Index",
}
ROOT_ORDER = {
    "README.md": 1,
    "ROADMAP.md": 2,
    "STUDY_PLAN.md": 3,
    "INTERVIEW_GUIDE.md": 4,
    "GLOSSARY.md": 5,
}
FOLDER_TITLES = {
    "ai-system-design": "AI System Design",
    "api-design": "API Design",
    "architecture-patterns": "Architecture Patterns",
    "caching": "Caching",
    "case-studies": "Case Studies",
    "cheatsheets": "Cheatsheets",
    "cloud-infrastructure": "Cloud Infrastructure",
    "databases": "Databases",
    "diagrams": "Diagrams",
    "distributed-systems": "Distributed Systems",
    "fundamentals": "Fundamentals",
    "high-level-design": "High-Level Design",
    "interview-prep": "Interview Preparation",
    "low-level-design": "Low-Level Design",
    "low-level-design/examples": "Low-Level Design Examples",
    "messaging-streaming": "Messaging and Streaming",
    "mocks": "Mock Interviews",
    "networking": "Networking",
    "observability": "Observability",
    "performance": "Performance",
    "quizzes": "Quizzes",
    "reliability": "Reliability",
    "scalability": "Scalability",
    "security": "Security",
    "storage-systems": "Storage Systems",
    "templates": "Templates",
    "tools": "Tools",
}
ACRONYMS = {
    "ai": "AI",
    "api": "API",
    "apis": "APIs",
    "ac": "AC",
    "acid": "ACID",
    "airbnb": "Airbnb",
    "amazon": "Amazon",
    "cdn": "CDN",
    "cdns": "CDNs",
    "cqrs": "CQRS",
    "ddos": "DDoS",
    "dns": "DNS",
    "ecommerce": "E-commerce",
    "faq": "FAQ",
    "facebook": "Facebook",
    "google": "Google",
    "grpc": "gRPC",
    "graphql": "GraphQL",
    "hld": "HLD",
    "http": "HTTP",
    "http1": "HTTP/1",
    "http2": "HTTP/2",
    "http3": "HTTP/3",
    "https": "HTTPS",
    "ip": "IP",
    "jwt": "JWT",
    "kafka": "Kafka",
    "linkedin": "LinkedIn",
    "lld": "LLD",
    "llm": "LLM",
    "ml": "ML",
    "netflix": "Netflix",
    "nosql": "NoSQL",
    "oauth": "OAuth",
    "rag": "RAG",
    "rest": "REST",
    "sla": "SLA",
    "slas": "SLAs",
    "sli": "SLI",
    "slis": "SLIs",
    "slo": "SLO",
    "slos": "SLOs",
    "ssl": "SSL",
    "stripe": "Stripe",
    "sql": "SQL",
    "tcp": "TCP",
    "tls": "TLS",
    "udp": "UDP",
    "uber": "Uber",
    "url": "URL",
    "whatsapp": "WhatsApp",
    "youtube": "YouTube",
}


def title_for(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[rel]
    if path.name == "README.md" and path.parent != ROOT:
        parent = path.parent.relative_to(ROOT).as_posix()
        return FOLDER_TITLES.get(parent, parent.replace("-", " ").title())
    stem = path.stem
    if len(stem) > 3 and stem[:2].isdigit() and stem[2] == "-":
        stem = stem[3:]
    words = stem.replace("_", "-").split("-")
    formatted: list[str] = []
    for index, word in enumerate(words):
        lower = word.lower()
        if lower in ACRONYMS:
            formatted.append(ACRONYMS[lower])
        elif lower in {"and", "or", "vs", "for", "to", "in", "of", "the", "at"} and index:
            formatted.append(lower)
        else:
            formatted.append(lower.capitalize())
    return " ".join(formatted)


def markdown_files() -> list[Path]:
    files = sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and path != OUTPUT
    )
    return files


def metrics_for(files: list[Path]) -> dict[str, int]:
    content = {
        path.relative_to(ROOT).as_posix(): path.read_text(encoding="utf-8")
        for path in files
    }

    def in_folder(path: Path, folder: str) -> bool:
        rel_parts = path.relative_to(ROOT).parts
        return bool(rel_parts) and rel_parts[0] == folder

    return {
        "Markdown files": len(files) + 1,
        "Major folders": len({path.parent.relative_to(ROOT).as_posix() for path in files if path.parent != ROOT}),
        "Case studies": sum(1 for path in files if in_folder(path, "case-studies") and path.name != "README.md"),
        "Mock interviews": sum(1 for path in files if in_folder(path, "mocks") and path.name != "README.md"),
        "Quizzes": sum(1 for path in files if in_folder(path, "quizzes") and path.name != "README.md"),
        "Cheatsheets": sum(1 for path in files if in_folder(path, "cheatsheets") and path.name != "README.md"),
        "Templates": sum(1 for path in files if in_folder(path, "templates") and path.name != "README.md"),
        "Mermaid diagrams": sum(text.count("```mermaid") for text in content.values()),
    }


def sort_key(path: Path) -> tuple[int, str]:
    if path.parent == ROOT:
        return (ROOT_ORDER.get(path.name, 99), path.name)
    return (0, path.relative_to(ROOT).as_posix())


def main() -> int:
    files = markdown_files()
    grouped: dict[str, list[Path]] = defaultdict(list)
    for path in files:
        group = "." if path.parent == ROOT else path.parent.relative_to(ROOT).as_posix()
        grouped[group].append(path)

    lines = [
        "# Repository Index",
        "",
        "This file is generated by `python tools/generate_repo_index.py`. It groups all Markdown files by directory for quick navigation.",
        "",
        "## Repository Metrics",
        "",
        "| Metric | Count |",
        "|---|---:|",
    ]

    for label, value in metrics_for(files).items():
        lines.append(f"| {label} | {value} |")
    lines.append("")

    for group in sorted(grouped):
        heading = "Root" if group == "." else group
        lines.append(f"## {heading}")
        lines.append("")
        lines.append(f"Files in this section: {len(grouped[group])}")
        lines.append("")
        for path in sorted(grouped[group], key=sort_key):
            rel = path.relative_to(ROOT).as_posix()
            lines.append(f"- [{title_for(path)}]({rel})")
        lines.append("")

    lines.extend([
        "---",
        "## Navigation",
        "",
        "[⬅ Previous](README.md) | [🏠 Home](README.md) | [➡ Next](ROADMAP.md)",
        "",
    ])

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} with {len(files)} Markdown links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
