---
description: Creates or updates the project constitution (mission, tech-stack, roadmap) in specs/
agent: spec-writer
---

**User context and additional instructions:** `$ARGUMENTS` (Take this as the main directive).

Read the project's AGENTS.md (and any available stakeholder docs) and create/update in `specs/`:

- `mission.md` — what problem we solve, for whom, and what we will NOT do (explicit negative scope).
- `tech-stack.md` — chosen stack and rationale, with discarded alternatives and reasons.
- `roadmap.md` — implementation order in small phases (each phase = end-to-end demonstrable feature).

IMPORTANT: Before writing ANY file, you MUST strictly use the `question` tool (ask_question tool) grouping questions for all three documents in a single batch. DO NOT print the questions as plain text in the chat, use the tool interface obligatorily. Do not write to disk without having received a response from the user through the tool.
