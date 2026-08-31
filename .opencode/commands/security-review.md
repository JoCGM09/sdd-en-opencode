---
description: Read-only security review over the current diff before merging
agent: security-reviewer
---

Use the `security-best-practices` skill against `git diff main...HEAD` (or specified range). Report findings with severity. Do not edit files — if findings occur, report them so the `build` agent can resolve them in a separate step.

$ARGUMENTS
