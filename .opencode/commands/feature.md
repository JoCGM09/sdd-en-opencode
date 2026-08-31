---
description: Starts a new feature - next roadmap phase, branch, and specs (requirements/plan/validation)
agent: spec-writer
---

1. Read `specs/roadmap.md` and locate the next unimplemented phase.
2. RUN `git checkout -b feature/$ARGUMENTS` (if no name was provided, suggest a short kebab-case name based on the phase).
3. Create the directory `specs/YYYY-MM-DD-<feature-name>/` (using today's date).
4. Inside, use templates from `specs/_template-feature` to create:
   - `requirements.md` — scope, decisions, context, and explicit non-goals.
   - `plan.md` — numbered task groups, each small and independently verifiable.
   - `validation.md` — concrete acceptance criteria before merging.

Refer to `specs/mission.md` and `specs/tech-stack.md` to maintain project consistency.

If feature requirements or plan require it, use the `skill-generator` skill to add skills needed during implementation. Read the relevant README.md first.

Initially, use the `brand-definition` skill to set design, visual, UX/UI, and layout guidelines.

IMPORTANT: Before writing ANY file, use the question tool grouping questions for all three documents in a single batch. Do not write to disk without user confirmation.
