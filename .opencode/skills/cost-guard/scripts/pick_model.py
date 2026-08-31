#!/usr/bin/env python3
"""
pick_model.py — suggests which agent/model to use for a task.

Usage:
    python3 pick_model.py "add unit tests for calculate_total"
    python3 pick_model.py "design the schema for appointments table"

Quick heuristic keyword classifier.
"""

import sys

ARCHITECTURE_KEYWORDS = [
    "architecture", "design", "design schema", "security",
    "compliance", "legal", "data retention", "spec", "specs",
    "decide whether", "decision", "migrate from", "choose between",
]

MECHANICAL_KEYWORDS = [
    "test", "tests", "rename", "format",
    "docs", "documentation", "changelog", "small refactor",
    "boilerplate", "translate", "translation", "move",
    "find and replace",
]

PLANNING_KEYWORDS = [
    "read", "summarize", "summary", "explain how",
    "explore", "map", "review (read-only)", "analyze",
]


def classify(task: str) -> tuple[str, str]:
    t = task.lower()

    if any(k in t for k in ARCHITECTURE_KEYWORDS):
        return (
            "Architecture / Security / Specs",
            "Agent `build`, `spec-writer`, or `security-reviewer` — capable model.",
        )
    if any(k in t for k in MECHANICAL_KEYWORDS):
        return (
            "Mechanical & Bounded",
            "Specialized subagent (e.g. `test-writer`) — economical model.",
        )
    if any(k in t for k in PLANNING_KEYWORDS):
        return (
            "Reading / Planning",
            "`plan` agent or review subagent — economical model, no write permissions.",
        )
    return (
        "Unclassified",
        "By default, treat as mechanical and delegate to an economical subagent; "
        "escalate only if ambiguity arises. See references/model-routing.md.",
    )


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    task = " ".join(sys.argv[1:])
    category, suggestion = classify(task)

    print(f"Task: {task}")
    print(f"Suggested Category: {category}")
    print(f"Recommendation: {suggestion}")


if __name__ == "__main__":
    main()
