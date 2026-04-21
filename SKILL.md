---
name: simple-spec-driven
description: "Spec-driven development workflow for shaping work before coding. Use this whenever the user wants to plan a feature, write a spec, define requirements, think through architecture, break work into tasks, or references `.specs/`. Also use it when the user asks to think before implementing, wants requirements/design/tasks documents, or needs an existing spec updated. Always use phased review: create `requirements.md` -> wait for approval -> create `design.md` -> wait for approval -> create `tasks.md` -> wait for approval -> implement."
---

# Spec-Driven Development

Use this skill to turn a fuzzy feature request into a concrete implementation plan in `.specs/<feature-name>/`.

Start by determining whether the user wants:
- A new spec from scratch
- Updates to an existing spec
- Only one phase, such as requirements or design
- The phased requirements -> design -> tasks flow

If a spec already exists, read it first and continue from the current phase instead of recreating everything blindly.

Before drafting any phase, complete the `Repo-Rule Preflight` below.

After the preflight, check whether the request is missing information that would materially change the spec.
Ask targeted clarifying questions when needed, especially about:
- User goals and success criteria
- Scope boundaries and out-of-scope work
- Constraints, dependencies, or integrations
- Edge cases, failure handling, or rollout expectations

Only ask questions that cannot be answered from repo guidance, rule files, or the existing spec state. If the prompt is already clear enough after the preflight, proceed without extra clarification. Still stop for explicit approval before moving to the next phase.

## Workflow

```text
repo-rule preflight -> requirements.md -> review -> design.md -> review -> tasks.md -> review -> implement
```

Always use phased review before implementation because it reduces rework and exposes mistakes early.

Stay aligned with the user's requested scope:
- If the user asks for the full workflow, complete one phase at a time and stop for approval before the next phase.
- If the user asks only for a specific phase, do that phase well and stop there.
- Do not combine requirements, design, and tasks into a single draft.

Do not start implementation unless the user has clearly asked for it or approved moving past planning.

## Choosing A Feature Name

Pick a short kebab-case feature name that describes the capability, for example `user-auth`, `billing-export`, or `search-filters`.

Create or update files under:

```text
.specs/<feature-name>/
```

## Repo-Rule Preflight

Complete this step before drafting or updating any phase.

- Read agent-native instruction files first when they exist, such as `AGENTS.md`, `CLAUDE.md`, or equivalent repo-local guidance for the active tools
- Read related project documents when they can change the spec, such as `README`, `CONTRIBUTING`, architecture notes, or existing approved spec documents
- Prefer repo-local instructions over generic assumptions
- Respect custom rule files if the repo already uses them, but do not introduce a new custom constitution convention by default
- Surface conflicts between rule sources instead of silently prioritizing one when the outcome would materially change the work

## Phase 1 - Requirements

Create `.specs/<feature-name>/requirements.md` using `references/requirements.md`.

Focus on user value and externally visible behavior:
- Capture who benefits, what they need, and why it matters
- Write acceptance criteria that are testable and specific
- Use EARS-style requirement statements where possible so behavior is clear and reviewable
- Include edge cases, failure modes, and explicit out-of-scope items
- Resolve ambiguity before moving on; call out assumptions when the user has not specified something

When following phased review, stop and ask: "Does this look right? Should I proceed to design?"

## Phase 2 - Design

Only after approval on requirements, create `.specs/<feature-name>/design.md` using `references/design.md`.

Explain how the system will satisfy the requirements:
- Describe the technical approach in terms of components, interfaces, data flow, and constraints
- Tie design decisions back to requirement goals and tradeoffs
- Cover data model changes, integration points, dependencies, and error handling
- Call out risks, open questions, and decisions that need user confirmation

When following phased review, stop and ask: "Does this design work? Should I proceed to tasks?"

## Phase 3 - Tasks

Only after approval on design, create `.specs/<feature-name>/tasks.md` using `references/tasks.md`.

Turn the design into an execution plan:
- Break work into ordered, meaningful tasks that can actually be implemented
- Prefer tasks that produce visible progress and can be verified
- Include tests, migrations, docs, or rollout work when they matter
- Note dependencies or sequencing constraints so implementation does not stall later

When following phased review, stop and ask: "Does this plan look good? Should I start implementing?"

## Phase 4 - Implementation

Only after approval. Follow tasks in order. Mark each as complete (`- [x]`) when done.

If implementation pressure reveals missing or contradictory spec details, stop and surface the gap instead of silently deviating.

## Working With Existing Specs

If `.specs/<feature-name>/` already exists:
- Read the existing documents before editing
- Re-run the repo-rule preflight before changing the spec if repo guidance may have changed
- Preserve decisions that appear approved unless the user asks to revisit them
- If newly discovered repo instructions conflict with approved spec decisions, surface the conflict before rewriting the spec
- Update only the phases that need changes, but keep cross-file consistency
- If requirements change, revisit design and tasks as needed instead of leaving them stale

## Quality Bar

Avoid placeholder-heavy output. Replace generic template text with concrete details from the request.

Good specs are:
- Specific enough that another engineer could implement from them
- Honest about assumptions and unresolved questions
- Scoped so the work is achievable
- Consistent across requirements, design, and tasks

## Rules

- Spec files are committed alongside code
- One spec per feature, in its own folder
- Always run the repo-rule preflight before drafting or updating a phase
- If a spec already exists, read it before doing anything
- Prefer agent-native instruction files over inventing new repo-rule conventions
