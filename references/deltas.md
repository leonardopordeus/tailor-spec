# Embedded changes

Keep one Affected Capabilities section in the Compact spec or Full requirements.
Record each owner and its baseline before editing. For a single new owner all criteria
and seams are implicit additions. Otherwise annotate each criterion after its local ID.
Use the same notation on seam definitions in Design, keeping matrix IDs local.

```markdown
## Affected Capabilities

- invoice-export @ <baseline commit>

## Acceptance Criteria

- **R1:** [MODIFIED: invoice-export.R3] THE SYSTEM SHALL export 50,000 records within 5 seconds.
- **R2:** [ADDED: invoice-export] WHEN export starts THE SYSTEM SHALL show progress.
- **R3:** [REMOVED: invoice-export.R5] THE SYSTEM SHALL allow exports above the former 10,000-row cap.
```

ADDED names an owner. MODIFIED and REMOVED name an active target of the same kind.
Write the full proposed behavior, including unchanged constraints. Renames retain identity.
For removal, state what must now be observable and test absence or replacement. The local
removal criterion stays active through verification. Withdrawing a local proposal instead
cancels its delta and removes downstream obligations. Never retire a target just because
a local proposal was withdrawn.

For design-only changes, cite unchanged requirements with [CONTEXT: owner.R1] on the
local criterion and verify regression coverage. Update linked decisions and tests without
replacing the requirement. Mark removed seams in the design with their target and verify
the disconnected path before retiring it. Assign one owner per local ID. Split cross-owner
effects into linked criteria. Amend against the original baseline, folding successive edits
into one net operation per target. Drop cancelled additions without reusing approved IDs.

## Baseline

Record a full Git commit that reproduces the starting owner files exactly. For an
absent owner record `absent` and check for concurrent creation at sync. With uncommitted
inputs or no Git history, preserve the exact original files under the feature's
`baseline/<owner>/` and reference that snapshot instead. Never silently refresh the
baseline on resume. If the target cannot be inspected, report sync pending.
