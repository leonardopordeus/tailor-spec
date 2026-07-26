# Tasks: [Feature Name]

## Implementation Plan

Tag each task with the requirement IDs it serves, so a change to a requirement points
straight at the work that has to move.

Every task that produces or changes code carries its own unit tests. They are part of the
task, not a phase that comes later — a task is not complete until its tests pass. Write them
before, during, or after the code; that choice is the implementer's.

- [ ] 1. [First meaningful implementation task] _(R1)_
  - [Concrete sub-step]
  - [Concrete sub-step]
  - [ ] Unit tests for [component] — [behavior they pin down]

- [ ] 2. [Second task - core logic or workflow] _(R1, R2)_
  - [Concrete sub-step]
  - [ ] Unit tests for [component] — [behavior they pin down]

- [ ] 3. [Third task - integration, API, or UI wiring] _(R2)_
  - [Concrete sub-step]
  - [ ] Unit tests for [component] — [behavior they pin down]

- [ ] 4. [Verification work from `test-plan.md`] _(R1, R2, R3)_
  - [ ] [Acceptance test named in the matrix] _(R1)_
  - [ ] [Integration test named in the matrix] _(R2)_
  - [ ] [Test environment or fixture setup the plan requires]

- [ ] 5. [Docs, rollout, cleanup, or follow-up work if needed]

If a task genuinely has nothing unit-testable — a config change, a docs edit, a rename —
say so on the task instead of dropping the sub-step silently.

## Two Kinds of Done

Unit tests and the verification matrix answer different questions. Both are required.

- **Unit tests close a task.** They verify the component does what its author intended, and
  they belong to the task that built it. Independent of the test plan.
- **The matrix closes a requirement.** It verifies observable behavior at the system
  boundary. Planned in `test-plan.md`, recorded in that file's Status column.

Do not restate the matrix here. After the tasks above are done, work through it and close
each row with its observable evidence. The feature is done when every task's tests pass and
every requirement is verified or explicitly deferred with the user's agreement.

## Notes

- [Constraint, sequencing dependency, or reminder]

## Task Writing Guidance

- Order tasks so each one unlocks the next
- Keep tasks implementation-ready, not vague headings
- Give every code-producing task its own unit test sub-step, naming the behavior it pins
  down rather than writing "add tests"
- Derive the acceptance and integration work from `test-plan.md`; every matrix row with
  `Mode: Automated` and every component integration row needs a task that produces it
- Split oversized work into smaller tasks when completion would otherwise be hard to judge
- Make sure every active requirement ID appears against at least one task; withdrawn
  criteria need no work
