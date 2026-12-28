# Current capabilities

Use a stable kebab-case name for a cohesive business responsibility. Reuse an existing
owner before introducing a new one. A feature may touch several owners. Link to a shared
rule by qualified ID instead of copying it. Read only affected capabilities and dependencies.

Under `.specs/capabilities/<name>/`, keep a single `capability.md` by default.
When sections need independent review or become hard to navigate, split the same headings
across `requirements.md`, `design.md` and `verification.md`, respectively.
Move all three together, preserving IDs and links. Never maintain both shapes.
Feature weight does not dictate this choice.

## Example capability.md

```markdown
# Invoice export

## Requirements

- **R1:** WHEN Export is selected THE SYSTEM SHALL export only matching invoices.

## Design

- Apply the list predicate in the export query (R1).
- S1: Query adapter binds the tenant key before filters (R1).

## Verification

| ID | Level | Mode | Means | Observable evidence |
|---|---|---|---|---|
| R1 | Acceptance | Automated | tests/export.py::test_filter | CSV IDs equal filtered IDs |
| S1 | Integration | Automated | tests/query.py::test_tenant | Query binds the active tenant |
```

Use real test selectors or repeatable manual steps with expected results. Keep current
contracts, invariants, rationale, fixtures and thresholds. Omit progress, approvals,
temporary risks, discarded alternatives, task lists and run results. Qualify IDs outside
the owner, e.g. `invoice-export.R1`. Keep retired IDs as tombstones such as
`- **R2:** (withdrawn)` without active links or rows.

For an existing system without records, inspect code, tests and approved decisions.
Identify gaps explicitly. Agree on the observed scope before establishing a baseline.
Never infer a complete contract from a historical feature or publish unverified claims.
For a new capability, plan against absence and create its record only at sync.
