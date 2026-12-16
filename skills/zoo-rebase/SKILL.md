---
name: zoo-rebase
description: Rebase work onto upstream while preserving dirty work, resolve conflicts, rerun validation when incoming changes could affect tests, and decide push safety. Use during execution, at closeout and before Zoo Push.
---

Standalone: load overrides per Zoo. Follow `rebase.md` in `.zoo/` and `~/.zoo/` if present.

Standalone chat at boundaries (actual spec path): `Zoo rebase start (.spec/example.md)`, then `Zoo rebase finished (.spec/example.md)` or `Zoo rebase failed (.spec/example.md): <reason>`. Standalone without a spec: `(no spec)`.

Use parent-qualified receipts when called from closeout or push; standalone calls use `rebase`. Emit finished only after rebase, required validation, and work-tree restoration succeed; include any remaining push-safety restriction in prose. Preserve finished spec metadata.

During execution, fetch and inspect upstream changes without disturbing active work or reviews. Rebase at a natural break when upstream has advanced. Revisit affected findings and questions.

At closeout, read `.zoo/task-finish.md` first; it may skip or replace `zoo-rebase`. Follow the commit skill if any when creating or rewriting commits during rebase. Dirty work never blocks rebase; uncommitted changes intended for upstream affect only final push safety. Never stage, force-add, commit, or push ignored task roots (`.zoo-scratch/`, `.tasks/`, `_tasks/`, alternates).

Keep Git housekeeping out of the spec.

1. Require upstream. If missing, stop with `Unsafe - No upstream`.
2. If dirty, snapshot existing stash OIDs, run `git stash push --include-untracked -m "zoo-rebase"`, and record any new OID. On stash failure, do not rebase; keep and report any created entry, then stop with `Unsafe - Cannot stash work tree`. If no new OID was created, restore none. Never apply or drop a pre-existing stash.
3. Run `git pull --rebase`. If a rebase stays active, resolve conflicts while preserving incoming and task intent, then continue; if unclear or impossible, abort. On abort failure, keep the stash, report its OID, and stop with `Unsafe - Cannot abort rebase`. Record any failure left once no rebase is active; do not return before step 5.
4. After a successful rebase, rerun validation on the clean rebased tree if incoming changes or conflict resolutions could affect tests (everything except non-executable docs, instructions, changelogs, skills, etc.; validate when uncertain). Record failures; do not return before step 5.
5. Once no rebase is active, resolve Zoo's OID to its current stash ref and run `git stash pop --index <resolved-ref>`. On nonzero exit or missing ref, keep any remaining entry, report the OID, and stop with `Unsafe - Cannot restore work tree`. Never return OK or continue while Zoo's stash remains unapplied.
6. Report: pull failed → `Unsafe - Cannot rebase`; unclear conflict after successful abort → `Unsafe - Cannot merge`; broken incoming commits → `Unsafe - Incoming commits broken`; breakage from our changes/merge → `Unsafe - Extra fixes required` (route into active workflow as a subtask); restored changes intended for upstream remain uncommitted (excluding an active `.spec/` waiting for `zoo-squash` during closeout or user-approved push-as-is) → `Unsafe - Uncommitted changes`; otherwise `OK, <no conflicts / conflicts resolved>, <no need to revalidate / validation passed>`.
