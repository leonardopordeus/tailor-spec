# simple-spec-driven

An agent-agnostic skill that turns fuzzy feature requests into concrete implementation plans through a phased, review-gated workflow. Works with any coding agent that can follow a SKILL.md / AGENTS.md convention (Claude Code, Cursor, and others).

## What it does

Guides the agent through four phases, stopping for user approval between each:

1. **Requirements** — who benefits, acceptance criteria, scope, edge cases
2. **Design** — components, data flow, tradeoffs, risks
3. **Tasks** — ordered, verifiable execution plan
4. **Implementation** — follow the approved tasks

Before any phase, a repo-rule preflight reads `AGENTS.md`, `CLAUDE.md`, or equivalent agent-native guidance so specs align with local conventions.

Output lands in `.specs/<feature-name>/` and is committed alongside the code.

## Structure

```text
simple-spec-driven/
├── SKILL.md                  # Skill definition, workflow, and phase rules
├── README.md                 # This file
└── references/
    ├── requirements.md       # Problem statement, EARS-style acceptance criteria, out-of-scope items, and open questions
    ├── design.md             # Technical approach: architecture, data model, key decisions, interfaces, edge cases, risks
    └── tasks.md              # Ordered, checkbox-tracked implementation plan with sub-steps, tests, and sequencing notes
```

## Triggering

The skill activates when the user asks to plan a feature, write a spec, define requirements, think through architecture, break work into tasks, or references `.specs/`.
