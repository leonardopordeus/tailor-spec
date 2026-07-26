---
name: simple-spec-driven
description: "Spec-driven development workflow for shaping work before coding. Use this whenever the user wants to plan a feature, write a spec, define requirements, think through architecture, plan how a feature will be verified, write a test plan, break work into tasks, or references `.specs/`. Also use it when the user asks to think before implementing, wants requirements/design/test-plan/tasks documents, asks how a requirement will be tested or accepted, or needs an existing spec updated."
---

# Spec-Driven Development

Use this skill to turn a fuzzy feature request into a concrete implementation plan in `.specs/<feature-name>/`.

Start by determining whether the user wants:
- A new spec from scratch
- Updates to an existing spec
- Only one phase, such as requirements, design and test plan, or tasks
- The phased requirements -> design -> tasks flow

If a spec already exists, read it first and continue from the current phase instead of recreating everything blindly.

Before drafting any phase, complete the `Repo-Rule Preflight` below, then check whether the request is missing information that would materially change the spec. Ask targeted clarifying questions when needed, especially about:
- User goals and success criteria
- Scope boundaries and out-of-scope work
- Constraints, dependencies, or integrations
- Edge cases, failure handling, or rollout expectations

Only ask questions that cannot be answered from repo guidance, rule files, or the existing spec state. If the prompt is already clear enough after the preflight, proceed without extra clarification. Still stop for explicit approval before moving to the next phase.

## Workflow

```text
repo-rule preflight -> requirements.md -> review -> design.md + test-plan.md -> review -> tasks.md -> review -> implement -> verify
```

Always use phased review before implementation because it reduces rework and exposes mistakes early.

Stay aligned with the user's requested scope:
- If the user asks for the full workflow, complete one phase at a time and stop for approval before the next phase.
- If the user asks only for a specific phase, do that phase well and stop there.
- Do not combine requirements, design, and tasks into a single draft. The design and test
  plan are the one exception: they are written and reviewed together.

Do not start implementation unless the user has clearly asked for it or approved moving past planning.

## Choosing a Feature Name

Pick a short kebab-case feature name that describes the capability, for example `user-auth`, `billing-export`, or `search-filters`.

Create or update files under:

```text
.specs/<feature-name>/
```

## Repo-Rule Preflight

Complete this step before drafting or updating any phase.

- Read agent-native instruction files first when they exist, such as `AGENTS.md`, `CLAUDE.md`, or equivalent repo-local guidance for the active tools
- Note any standing verification the project requires — SAST, SCA, lint, coverage thresholds, mandatory review — and treat it as already in force rather than restating it in the spec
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
- Give every acceptance criterion a stable `R<n>` ID; later phases reference these IDs
- Include edge cases, failure modes, and explicit out-of-scope items
- Resolve ambiguity before moving on; call out assumptions when the user has not specified something

Never renumber an existing requirement ID once the phase is approved. Append new criteria
and mark withdrawn ones instead, so design and task references stay valid.

A withdrawn criterion keeps its ID so numbering stays stable, but it stops being active:
design coverage, the verification matrix, and tasks all skip it. Every later rule about
"every requirement ID" means every active one.

When following phased review, stop and ask: "Does this look right? Should I proceed to design?"

## Phase 2 - Design and Test Plan

Only after approval on requirements, create `.specs/<feature-name>/design.md` using `references/design.md`.

Explain how the system will satisfy the requirements:
- Describe the technical approach in terms of components, interfaces, data flow, and constraints
- Tie design decisions back to requirement IDs, and record the tradeoffs
- Fill in the requirements coverage table; every active ID must be addressed or explicitly excluded
- Cover data model changes, integration points, dependencies, and error handling
- Call out risks, open questions, and decisions that need user confirmation

Then create `.specs/<feature-name>/test-plan.md` using `references/test-plan.md`. It belongs
in this phase because verification is a design concern: deciding how a requirement will be
observed often changes the design that has to support it, and a requirement that cannot be
verified is a problem worth finding now rather than during implementation.

- Give every active requirement ID a row in the verification matrix
- Choose the level from the boundary the requirement claims, not from what is easy to write,
  and set the mode independently — a manual check is still acceptance or integration scoped
- Requirements describe externally observable behavior, so they close at the acceptance or
  integration level; a unit test is supporting evidence and never closes a requirement
- State the observable evidence, not the name of the code under test
- Cover the seams the design invents that no requirement names, so a break localizes to a
  component instead of surfacing as an acceptance failure with no cause
- Write real steps for anything verified manually
- Record thresholds and measurement methods for non-functional requirements
- Surface anything that cannot be verified, with the reason, instead of inventing a row

Feed anything that constrains verification back into the design's testability section.

Review both documents together. Stop and ask: "Does this design and test plan work? Should I proceed to tasks?"

## Phase 3 - Tasks

Only after approval on the design and test plan, create `.specs/<feature-name>/tasks.md` using `references/tasks.md`.

Turn the design into an execution plan:
- Break work into ordered, meaningful tasks that can actually be implemented
- Tag each task with the requirement IDs it serves; every active ID must appear at least once
- Prefer tasks that produce visible progress and can be verified
- Give every code-producing task its own unit test sub-step, naming the behavior it pins
  down; a task is not complete until its tests pass
- Derive the acceptance and integration work from `test-plan.md`; every matrix row with
  `Mode: Automated` and every component integration row needs a task that produces it, plus
  tasks for the fixtures or environment the plan depends on
- Include migrations, docs, or rollout work when they matter
- Note dependencies or sequencing constraints so implementation does not stall later

Unit tests are mandatory and belong to the task that produces the code. Do not defer them
into a single testing task at the end, and do not require them to be written first — the
order within a task is the implementer's choice.

Do not restate the verification matrix in `tasks.md`. It lives in `test-plan.md`.

When following phased review, stop and ask: "Does this plan look good? Should I start implementing?"

## Phase 4 - Implementation

Only after approval. Follow tasks in order. Mark each as complete (`- [x]`) when done.

If implementation pressure reveals missing or contradictory spec details, stop and surface the gap instead of silently deviating.

### Acceptance Verification

Each task closes when its own unit tests pass. That is not the finish line for the feature.
Before reporting it complete, work through the verification matrix in `test-plan.md` and
fill in its Status column:

- Check each requirement against what actually got built, not against the task list
- Run the means the plan names, at the level it names; do not substitute a lower level
  because it is passing and the real check is not written yet
- Record the observable evidence, and run the manual procedures rather than assuming them
- Close any component integration rows the plan lists; they are planned work, not optional
- Report failures plainly, with the output, instead of quietly widening the requirement
- If a requirement cannot be verified as planned, move it to the plan's gaps section and let
  the user decide whether to defer it or revise Phase 1

The project's standing gates still apply. Run whatever the rule files say to run locally,
and do not report a feature complete while its pipeline checks are failing. Their results
belong in the pipeline, not copied into the spec.

A feature is done when every task's unit tests pass, the project's standing gates are green,
and every requirement is verified or explicitly deferred with the user's agreement.

## Working with Existing Specs

If `.specs/<feature-name>/` already exists:
- Read the existing documents before editing
- Re-run the repo-rule preflight before changing the spec if repo guidance may have changed
- Preserve decisions that appear approved unless the user asks to revisit them
- If newly discovered repo instructions conflict with approved spec decisions, surface the conflict before rewriting the spec
- Update only the phases that need changes, but keep cross-file consistency
- If requirements change, follow the affected `R<n>` IDs into design, test plan, and tasks
  and update every place they appear instead of leaving them stale
- A new or reworded requirement needs a verification matrix row before tasks are touched

## Repo Integration

The spec is committed with the code it describes, and the change that implements it points
back at the spec so reviewers can read the intent behind the diff.

- Reference the spec path in the pull request or change description
- Record the tracker issue in the spec when the project uses one

Everything else about how changes land — branch naming, commit format, PR templates,
review requirements — belongs to the project, not to this skill. Take it from the rule
files found during the preflight, and do not invent a convention the repo has not chosen.

## Quality Bar

Avoid placeholder-heavy output. Replace generic template text with concrete details from the request.

Delete what does not apply. The templates carry instructions, alternative formats, and
sections that many features will not need — remove the guidance text once it has been
followed, drop the option you did not pick, and delete a section entirely rather than leaving
it holding its placeholder. An empty section reads as unfinished work and hides which parts
were genuinely considered.

Good specs are:
- Specific enough that another engineer could implement from them
- Honest about assumptions and unresolved questions
- Scoped so the work is achievable
- Consistent across requirements, design, test plan, and tasks

## Rules

- Spec files are committed alongside code
- One spec per feature, in its own folder
