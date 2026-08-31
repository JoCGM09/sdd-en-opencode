---
name: cost-guard
description: Discipline for context management, token usage, and model/agent selection to be applied proactively across ALL tasks in this project (code reading, testing, refactoring, specs, long sessions). Always apply proactively — use it even if the user does not explicitly mention "cost" or "tokens" whenever reading files, picking a subagent/model, or deciding to start a new session.
---

# Cost and Token Discipline

This skill is an operational checklist, not a passive reading document. Before executing any task in the project, review the sections in order and apply the corresponding rules. Detailed reference material (grep patterns, model decision trees, templates) lives in `references/` and `assets/`.

## 1. Context: Read the Minimum Necessary

- Prefer `grep -n` / `glob` over reading entire files when you only need to locate code, confirm existence, or extract a single function.
- Do not re-read files already present in the current session context.
- Do not list the entire repository (`ls -R`, `find .`) if you know the target directory. Use specific paths.
- If a task is purely mechanical (renaming, moving, formatting, find-and-replace), perform it directly via `bash`/`edit` tools without lengthy conversational explanations first.
- **Red Flag**: If you are about to paste a +300-line file into context just for background, stop and use `grep -n` for the relevant section. See `references/context-discipline.md` for patterns and `scripts/context_budget_check.sh` to automate this check before reading large files.

## 2. Right Model/Agent for the Task

Not every task requires the most capable model. Before delegating or executing, classify the task:

| Task Type | Agent / Model | Examples |
|---|---|---|
| Reading / Planning | `plan` or read-only review subagent (economical model, no write permissions) | Reading specs, mapping codebase, summarizing PRs |
| Bounded & Mechanical | Specialized skill or subagent, economical model | Writing tests, docs, small refactors, renaming |
| Architecture / Security / Specs | `build` agent, `spec-writer`, `security-reviewer` (capable model) | Design decisions, compliance reviews, new feature specs |

If in doubt, treat the task as mechanical and delegate to an economical subagent/skill first; scale up to a capable model only if ambiguity arises. The full decision tree is in `references/model-routing.md`. `scripts/pick_model.py` provides keyword suggestions.

## 3. Session Hygiene

- Start a fresh session per feature instead of carrying historical chat context from prior features — old history is paid context that adds no value.
- Use `AGENTS.md` and `specs/` for everything that must persist across sessions, not the chat history. Copy templates from `assets/AGENTS.md.template` and `assets/specs/feature-template.md`.
- Before ending a session, dump key decisions, conventions, or requirements into `specs/` or `AGENTS.md`. See `references/session-hygiene.md`.

## 4. Quick Pre-Task Checklist

1. Can I resolve this with `grep`/`glob` instead of reading the whole file?
2. Is this information already present in session context? If yes, do not re-read.
3. Is this task mechanical (economical subagent) or architectural/security/spec work (capable model)?
4. Should this decision live in `AGENTS.md`/`specs/` instead of chat history?
5. Is this a new feature? -> Consider starting a fresh session.

## References and Resources

- `references/context-discipline.md` — grep/glob patterns per use case, when reading full files is justified.
- `references/model-routing.md` — decision tree for agent and model routing.
- `references/session-hygiene.md` — persistence guidelines for `AGENTS.md` / `specs/`.
- `scripts/context_budget_check.sh` — checks file size and suggests grep usage before full reads.
- `scripts/pick_model.py` — classifies task descriptions and suggests agent/model.
- `assets/AGENTS.md.template` — template for project context files.
- `assets/specs/feature-template.md` — feature spec template for new sessions.
