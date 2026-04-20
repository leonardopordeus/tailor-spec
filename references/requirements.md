# Requirements: [Feature Name]

## Problem Statement

Describe the need in the format that best fits the work.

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

1. WHEN [trigger or condition]
   THE SYSTEM SHALL [expected behavior]

2. WHEN [trigger or condition]
   THE SYSTEM SHALL [expected behavior]

3. WHEN [invalid or edge case]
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
