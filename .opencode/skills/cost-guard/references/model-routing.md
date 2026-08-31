# Decision Tree: Agent and Model Routing

## Step 1 — Classify the Task

```
Is the task read-only/planning/summarizing (no code written)?
├── Yes → `plan` agent or review subagent, economical model
└── No, writes or edits code/files
    ├── Is it mechanical and bounded in scope?
    │     (tests, docs, small refactor, renaming, formatting,
    │      string translations, repetitive boilerplate)
    │   ├── Yes → specialized subagent, economical model
    │   └── No, requires non-trivial judgment
    │         (architecture, security, specs, product decisions,
    │          compliance/legal impacts)
    │       └── → `build`, `spec-writer`, or `security-reviewer`, capable model
```

## Worked Examples

| Task | Classification | Agent / Model |
|---|---|---|
| "Read payments module and describe structure" | Read/Plan | `plan` (economical) |
| "Add unit tests for `calculate_total`" | Bounded mechanical | `test-writer` (economical) |
| "Rename `getUser` to `fetchUser` across repo" | Bounded mechanical | Economical subagent + `bash`/`grep` |
| "Design schema for `appointments` table" | Architecture | `build` / `spec-writer` (capable) |
| "Audit if endpoint satisfies data retention" | Security / Compliance | `security-reviewer` (capable) |
| "Write release CHANGELOG" | Bounded mechanical | Economical subagent |

## Edge Cases

**An economical subagent gets stuck on a mechanical task:**
Retry once with targeted context (e.g., relevant `requirements.md`). Escalate to a capable model only if repeated failures occur.

**Unsure if a task is "architecture" or "mechanical":**
If an error has high recovery cost (security breach, legal compliance), use a capable model. If recovery cost is low (failing test), use an economical model.

**Task mixes both (e.g. implement endpoint AND write tests):**
Split the work: use capable model/`build` agent for endpoint logic, and delegate test creation to `test-writer` subagent (economical model).
