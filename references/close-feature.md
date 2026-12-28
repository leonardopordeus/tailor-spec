# Close a feature

Moves what stays true from a `Verified` feature into `.specs/system/`, then removes its folder.
Requires no open gaps and the user's agreement. If `overview.md` does not exist yet, create it
from its template.

1. **Check for concurrent changes.** Fetch and merge the latest target branch, usually `main`,
   into the feature branch. Compare each file listed in `Affects` at the recorded commit with its
   version on the target branch, and check for uncommitted edits. Keep independent changes. If
   the same rule, decision or check changed in both places, stop, show the original, current and
   proposed versions, and ask which should hold. Do the same if a file expected to be new already
   exists. If the recorded commit cannot be read, ask before continuing. If the merge brought in
   code or dependencies, reopen the matrix rows it could affect and meet the conditions for
   `Verified` again before continuing.
2. **Update the domain files.** Use the `domain.md` template for a new one. Changed criteria keep
   their system ID. New `R` and `S` IDs each take the next unused number of their kind, never a
   withdrawn one. Preserved ones stay as they are; update only their design and checks. Mark
   removed ones `(withdrawn)` and drop their design and verification entries. If the system must
   keep guaranteeing what replaced a removed rule, add that as a new requirement with its check.
   Translate the feature's local IDs everywhere they are cited, including test names or comments
   that use them.
3. **Update `overview.md`** if a domain was added or the architecture, a global rule, an
   end-to-end flow or the way to run the tests changed.
4. **Check the result.** Every active requirement has design coverage and one verification row,
   every named check exists, and no reference points to a missing or withdrawn ID.
5. **Remove the feature folder,** only after its `Verified` version is committed, so the branch
   history keeps the approvals and evidence. If it is not committed, leave the folder and say so.
   Commit the removal together with the system updates, so a folder that still exists means the
   feature is not closed. With squash merges, that history stays in the pull request, not on the
   main branch.
6. **Report** the added, changed and withdrawn IDs with their local origin, for example `R3 ->
   invoices.R8`. Include this in the change description, with the commit that holds the
   `Verified` spec.

If any step fails, restore the system files to how they were and keep the feature. Close it in
the same pull request as the implementation whenever possible.

## Until the pull request merges

- **The target branch changed:** repeat steps 1 to 4. A clean Git merge is not enough: two branches
  can each add an `R4` in different places without a conflict. The branch that has not merged yet
  renumbers its new ID.
- **Any new code arrived,** from the target branch or from review: rerun the regression suite and the
  checks of the affected domains, now in `.specs/system/`.
- **A rule has to change:** revert the closing commit and continue the feature.
