# SDD + SECDD + TDD + FDD Framework for Opencode

This package is a reusable starting point for any project built with Opencode. It provides the full workflow of "constitution → feature spec → implementation → tests → security → merge" following a strict token and cost discipline.

The folder names and syntax here are aligned with official documentation (https://opencode.ai/docs). If anything does not load properly, run `opencode --help` or check that URL.

## 0. Installation in Your Project

```bash
# Copy this to the root of your repository (or a new repository)
cp -r opencode-sdd-framework/. /path/to/your/project/
cd /path/to/your/project
git add . && git commit -m "chore: setup SDD/security/testing framework for opencode"
```

Directory Structure:

```
.
├── opencode.json              # Config: models, permissions, agents
├── AGENTS.md                  # Project rules (always loaded)
├── .opencode/
│   ├── agent/                 # Specialized subagents (.md)
│   │   ├── spec-writer.md
│   │   ├── test-writer.md
│   │   ├── security-reviewer.md
│   │   ├── code-reviewer.md
│   │   └── proof-of-concept.md
│   ├── skills/                # Reusable domain knowledge (SKILL.md)
│   │   ├── security-best-practices/SKILL.md
│   │   ├── test-strategy/SKILL.md
│   │   ├── skill-generator/SKILL.md
│   │   ├── brand-definition/SKILL.md
│   │   └── cost-guard/SKILL.md
│   └── commands/              # Reusable /slash commands
│       ├── constitution.md
│       ├── feature.md
│       ├── implement.md
│       ├── test.md
│       └── security-review.md
└── specs/
    ├── mission.md              # Template filled by /constitution
    ├── tech-stack.md           # Template filled by /constitution
    ├── roadmap.md              # Template filled by /constitution
    └── _template-feature/      # Reference scheme used by /feature
```

## 1. Customize Before Use

- Edit `AGENTS.md`: fill in the "Project Rules" and "Technical Conventions" sections with your actual stack (language, how to run tests, linters, etc.).
- Review `opencode.json`: adjust model strings to your available/preferred models. The underlying split principle remains: **Capable models for architectural decisions, economical models for mechanical tasks.**

## 2. Complete Step-by-Step Workflow

### Step 1 — Project Constitution (Run Once)
```
Agent: spec-writer - command: /constitution
```
Reads stakeholder documentation and asks required questions via `AskUserQuestions` / `question` tool to generate:
- `specs/mission.md`
- `specs/tech-stack.md`
- `specs/roadmap.md`

### Step 1.5 — Proof of Concept (Optional)
```
Agent: proof-of-concept - command: /poc <hypothesis or technology to validate>
```
The `proof-of-concept` agent evaluates tools or architectures before committing to them. It creates a small test in an isolated folder and determines a winner before formal feature development begins.

### Step 2 — New Feature (Per Roadmap Phase)
```
Agent: spec-writer - command: /feature short-feature-name
```
Reads `roadmap.md`, creates a branch and feature directory `specs/YYYY-MM-DD-feature-name/`, generating `requirements.md`, `plan.md`, and `validation.md`.

### Step 3 — Implement
```
Agent: build - command: /implement
```
Executes **one batch of tasks at a time** from `plan.md` and pauses for summary review before continuing.

Repeat `/implement` until `plan.md` is complete.

### Step 4 — Testing
```
Agent: test-writer - command: /test
```
The `test-writer` subagent writes and executes tests based strictly on `requirements.md` and `validation.md`.

### Step 5 — Security Review
```
Agent: security-reviewer - command: /security-review
```
The `security-reviewer` subagent (read-only) checks diffs against the `security-best-practices` checklist. Critical/high findings return to `/implement` for fixes.

### Step 6 — Merge
Verify `validation.md` checklist: tests passing, security clear, `plan.md` complete → merge to `main`.

IMPORTANT: If you need to clear the context window (recommended for usage over 15%), close the session, and when opening a new one, enter the following prompt:

'''
Read the constitution in @docs/specs to remember our architecture rules. Then, open the file @specs/2026-08-31-perfiles-y-gestion/plan.md. Review which tasks are already marked as completed, identify the next group of pending tasks, and execute them following your System Prompt instructions precisely. Use your AskUserQuestion tool if you have any doubts before writing code.
'''

## 3. What NOT to Automate with AI

- Regulatory compliance decisions (data privacy laws) — AI can suggest, but human/legal validation is mandatory.
- Ambiguous business rules — confirm with stakeholders before `/feature` codifies them into requirements.
- `security-review` is a first filter, not a replacement for professional penetration testing or pre-production audits.

## 4. Extending the Framework

- **New Subagent?** Follow `.opencode/agent/test-writer.md`: frontmatter with `mode: subagent`, explicit `tools`, and minimum required `permission`.
- **New Skill?** Add a folder in `.opencode/skills/<name>/SKILL.md` with frontmatter (`name` + concise `description`) and plain Markdown body.
- **New Command?** Add a file in `.opencode/commands/<name>.md` with frontmatter (`description` and optional `agent:`/`model:`), body prompt, and `$ARGUMENTS`.
