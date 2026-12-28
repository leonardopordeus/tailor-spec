# Sync a verified delivery

Read the feature, its mappings and affected current records. Require Verified on the task
owner, Approved on other documents, completed tasks, closed matrix, no deferrals and green
standing gates for the integrated code. Stop on stale evidence or missing approval.
For legacy specs without mappings, reconstruct and review intended deltas first.
Use the normal amendment flow for new decisions. Mechanical sync adds no approval gate.

## Compare before writing

Resolve the original baseline from the recorded commit or snapshot. Compare it with
the latest integration target plus pending local work and the proposed result, per
obligation, decision and check. Missing history is a blocker, never assume an empty base.

| Current relative to baseline | Action |
|---|---|
| Unchanged | Apply proposed change |
| Already at proposed result | Reuse current identity and content |
| Independent edits | Preserve both and recheck dependencies |
| Conflicting edits, removal versus edit, or ambiguous identity | Stop the batch and present all three versions |

For example, if a timeout started at 30 minutes, current is 60 and proposed is 15,
ask which rule should hold. Never prefer the latest writer. Reconcile approved choices
against a fresh baseline, revisit dependent evidence even for unchanged criteria and
rerun affected tests. Recheck the target revision and working files immediately before
publishing. Recompute if either moved. On merge or rebase repeat against the new target.

## Prepare one candidate across all owners

1. Resolve each local R and S to a qualified permanent ID. For additions allocate above
   the highest current or retired number of that kind within the owner. Reserve distinct
   numbers across the batch. Record the mapping in the feature under Sync Map, e.g.
   `- R1 -> invoice-export.R6`. Reuse recorded allocations on retry only after checking
   identity. If an equivalent addition exists, reuse it instead of creating a duplicate.
2. Apply approved EARS text, preserving target IDs for modifications and leaving CONTEXT
   unchanged. Retire removed targets with tombstones. Preserve unrelated rules.
3. Translate local references throughout decisions, contracts, invariants and seams.
   Merge by meaning. Remove obsolete links and keep reasons for surviving decisions.
4. Reconcile durable checks with actual test code, manual procedures and thresholds.
   Keep removal regression checks under a surviving obligation or a named regression
   procedure without a dangling ID. Keep historical executions in the feature.
5. Check all owners and inbound references. Every active R needs design coverage and
   exactly one acceptance or integration row. Every active S needs a design definition
   and integration row. Verify means exist, manual steps are usable and no retired,
   duplicate or unresolved references remain. Resolve contradictory decisions first.

Publish the candidate and map together in one reviewed change with the implementation.
Never leave partial writes on failure. Preserve unrelated working edits. A replay with
identical mapped content makes no edits. Show added, revised and retired IDs per owner.
If review reveals changed obligations, reopen affected work and verify before retrying.
