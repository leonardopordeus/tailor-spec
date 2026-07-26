# Requirements: [Feature Name]

## Problem Statement

Describe the need in the format that best fits the work. Pick one of the two below, write it
out, and delete the other along with these instructions.

Option A: User story
As a [type of user]
I want [goal]
So that [reason / value]

Option B: Capability statement
The system needs to [capability]
So that [reason / operational value]

Add brief context if needed:
- Current pain point:
- Desired outcome:

## Acceptance Criteria

Write acceptance criteria in EARS style where possible:
- Use `WHEN ... THE SYSTEM SHALL ...` for event-driven behavior
- Use `IF ... THEN THE SYSTEM SHALL ...` for conditional behavior
- Use `WHILE ... THE SYSTEM SHALL ...` for ongoing states or modes
- Keep each criterion focused on one observable behavior

Give every criterion a stable `R<n>` ID. Design and tasks reference these IDs, so never
renumber an existing one — append new criteria at the end, and mark removed ones
`(withdrawn)` rather than deleting them.

A withdrawn criterion keeps its ID so numbering stays stable, but it is no longer active.
Design coverage, the verification matrix, and tasks all skip it — it needs no row and no
work. Rules about "every requirement ID" mean every active one.

- **R1:** WHEN [trigger or condition]
  THE SYSTEM SHALL [expected behavior]

- **R2:** WHEN [trigger or condition]
  THE SYSTEM SHALL [expected behavior]

- **R3:** WHEN [invalid or edge case]
  THE SYSTEM SHALL [how it handles the error]

Write enough criteria to cover:
- Core success path
- Validation or error handling
- Important edge cases
- Any non-functional expectation the user explicitly cares about

## Out of Scope

- [What this feature explicitly does NOT cover]

## Assumptions / Open Questions

- [Assumption or unanswered question that could affect implementation]
