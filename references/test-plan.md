# Test Plan: [Feature Name]

## Scope

[What this plan verifies, and what it deliberately leaves unverified. The out-of-scope items
in `requirements.md` are not criteria and have no IDs, so nothing here covers them — repeat
any that a reader might otherwise expect to find below.]

## Verification Levels

Match the level to what is being claimed. A requirement is a statement about externally
observable behavior, so it is closed by evidence at that same boundary.

- **Acceptance** — observable at the user or system boundary. The default for requirements.
- **Integration** — two or more components against a real contract. Use when the requirement
  is about a seam: storage, an external service, a queue.
- **Unit** — a single component in isolation. A passing unit test never closes a requirement
  row; it verifies the implementation, not the requirement. Unit tests get no matrix row.

Level and mode are independent axes. **Level** is the boundary being tested. **Mode** is who
runs it — `Automated` or `Manual`. A manually executed acceptance check is still
acceptance-scoped; recording it as "manual" alone throws that away and hides which boundary
was actually covered.

Manual is legitimate when automation is impractical, but the steps must be written down
below, not improvised.

Unit tests are still mandatory, and this plan is not where they are tracked. They belong to
the task that produces the code, in `tasks.md`. Nothing here reduces that obligation — the
matrix only records what closes a requirement.

## Requirement Verification Matrix

One row per active requirement ID from `requirements.md`. Every active ID appears exactly
once; withdrawn criteria get no row.

`Observable evidence` is the thing you can point at that proves the requirement holds —
a response, a stored record, a rendered state. Not the name of the code under test.

| ID | Level | Mode | Means | Observable evidence | Status |
|---|---|---|---|---|---|
| R1 | Acceptance | Automated | [Test name] | [What is observed] | [ ] |
| R2 | Integration | Automated | [Test name] | [What is observed] | [ ] |
| R3 | Acceptance | Automated | [Test name] | [What is observed] | [ ] |
| R4 | Acceptance | Manual | [Procedure ref below] | [What is observed] | [ ] |

Status is filled during implementation, not while planning. The same holds for the component
integration table below.

## Component Integration

Seams this design introduces that no requirement names directly — a queue, a cache, a client
wrapper, a storage boundary. The requirements describe the outer behavior; these are the
structure invented to deliver it, so the matrix above does not reach them.

Plan coverage where a break would otherwise surface as an acceptance failure that does not
say which component broke.

| Seam | What could break | Covered by | Status |
|---|---|---|---|
| [Component A ↔ Component B] | [Plausible failure mode] | [Test name] | [ ] |
| [Component B ↔ external service] | [Plausible failure mode] | [Test name] | [ ] |

Only seams where failure is plausible and an acceptance test would not localize it — not an
inventory of every boundary in the design. Delete this section when the design introduces no
seam that qualifies.

## Test Environment & Data

- **Fixtures / seed data:** [What state must exist before tests run]
- **External dependencies:** [Real, stubbed, or faked — and why]
- **Environment:** [Local, CI, staging, or a specific configuration]

## Manual Procedures

For every row with `Mode: Manual`, write steps someone else could follow without asking questions.

### [R4] — [Short name]

1. [Step]
2. [Step]

**Expected:** [Observable result that closes the requirement]

## Non-Functional Verification

[Only for requirements that state a performance, security, accessibility, or reliability expectation. Give the threshold and how it is measured — "fast" is not verifiable.]

- [Requirement ID]: [Threshold] measured by [method]

## Feature-Triggered Reviews

Standing gates — SAST, SCA, lint, coverage thresholds, mandatory code review — belong to the project, not to this feature. They come from the repo's rule files and run in CI. Do not restate them here, and do not record their results in this plan.

List only reviews this feature triggers that a routine change would not.

- [What about this feature triggers it] — [review needed, and who performs it]

## Regression Risk

[Existing behavior this feature could break, and what already covers it. Name the suites that must still pass.]

## Gaps & Deferrals

[Requirements or seams that cannot be verified as planned, and why — missing harness, unavailable environment, cost. Each needs the user's agreement and a follow-up owner.]

- [Requirement ID or seam]: [Blocker] — [proposed follow-up]
