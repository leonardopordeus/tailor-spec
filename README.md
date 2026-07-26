# simple-spec-driven

An agent-agnostic skill that turns fuzzy feature requests into concrete implementation plans through a phased, review-gated workflow. Works with any coding agent that can follow a SKILL.md / AGENTS.md convention (Claude Code, Cursor, and others).

## What it does

Guides the agent through four phases, stopping for user approval between each:

1. **Requirements** — who benefits, acceptance criteria, scope, edge cases
2. **Design + test plan** — components, data flow, tradeoffs, risks, and how each requirement will be verified
3. **Tasks** — ordered, verifiable execution plan
4. **Implementation** — follow the approved tasks, then close the verification matrix

Four artifacts, three gates: the design and test plan are written and reviewed together.

Acceptance criteria carry stable `R<n>` IDs. Design decisions, test plan rows, and tasks all
reference those IDs, so a requirement change points straight at the work it affects.

Verification is planned before implementation starts, and each requirement is matched to the
level that can actually close it — acceptance or integration for externally observable
behavior.

Three things must hold before a feature is done:

- **Unit tests close a task.** Every code-producing task carries its own, as a sub-step of
  that task rather than a testing phase at the end. Not test-first — the order within a task
  is the implementer's choice — but not optional either.
- **The verification matrix closes a requirement.** A passing unit test is not evidence that
  a requirement holds at the system boundary.
- **The project's standing gates stay green.** These belong to the repo rather than the
  spec — see below.

Before any phase, a repo-rule preflight reads `AGENTS.md`, `CLAUDE.md`, or equivalent agent-native guidance so specs align with local conventions.

Output lands in `.specs/<feature-name>/` and is committed alongside the code.

## Structure

```text
simple-spec-driven/
├── SKILL.md                  # Skill definition, workflow, and phase rules
├── README.md                 # This file
└── references/
    ├── requirements.md       # Problem statement, EARS-style acceptance criteria with R<n> IDs, out-of-scope items, and open questions
    ├── design.md             # Technical approach: architecture, data model, key decisions, interfaces, edge cases, risks, requirements coverage, testability
    ├── test-plan.md          # Verification levels, per-requirement matrix, component integration, environment and data, manual procedures, non-functional thresholds, feature-triggered reviews, regression risk, gaps
    └── tasks.md              # Ordered, checkbox-tracked implementation plan with sub-steps, sequencing notes, and test work derived from the plan
```

## What belongs in your repo, not in a spec

Standing verification is a project decision, so the skill deliberately does not define it:

- SAST, SCA, dependency and license scanning
- Lint, coverage thresholds, complexity budgets
- Mandatory code review, branch protection, CI pipeline stages
- Branch naming, commit format, PR templates

Document these in your `AGENTS.md` / `CLAUDE.md` and enforce them in CI. The preflight reads
those files before any phase is drafted, so they are respected without the skill hardcoding
tools it cannot see or run.

The reason for the split is enforcement: a spec cannot make a scan happen. Listing gates it
does not control turns a spec into decoration that reads like authority — and an agent can
tick "SAST: passed" having run nothing. What a spec *can* own is the per-feature case: a
review this change triggers that a routine change would not, such as a new auth path needing
a threat model. That goes in the test plan.

## Triggering

The skill activates when the user asks to plan a feature, write a spec, define requirements, think through architecture, plan how a feature will be verified, write a test plan, break work into tasks, or references `.specs/`. It also activates on requests to think before implementing, for requirements/design/test-plan/tasks documents, on questions about how a requirement will be tested or accepted, and on updates to an existing spec.
