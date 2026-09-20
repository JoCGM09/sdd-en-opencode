---
description: Implements the next pending task group from plan.md of the current feature
agent: build
---

**User context and additional instructions:** `$ARGUMENTS` (Take this as the main directive).

1. Locate the latest feature folder in `specs/` (matching the current git branch).
2. Read `plan.md` and execute the FIRST task group not marked as done — do not run all at once.
3. Upon finishing that group, mark it as completed in `plan.md` and pause: summarize in 2-3 lines what was done and what comes next so the user can review before proceeding.
4. Follow context discipline from the `cost-guard` skill: do not read more code than necessary for this task group.
