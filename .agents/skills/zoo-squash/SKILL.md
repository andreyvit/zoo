---
name: zoo-squash
description: Prepare unpushed commits for review. Propose a squash at Zoo closeout or on request. Rewrite only after user approval.
---

Standalone: load overrides per Zoo.

Standalone chat at boundaries (actual spec path): `Zoo squash start (.spec/example.md)`, then `Zoo squash finished (.spec/example.md)` or `Zoo squash failed (.spec/example.md): <reason>`. Standalone without a spec: `(no spec)`.

Run when user explicitly asks, or to present the proposal only at the end of Zoo closeout. Follow commit skill if any, including when rewriting commits/messages.

Inspect unpushed commits and relevant uncommitted files. Exclude specs and screenshots unless the user or repo instructions say to commit them. Propose a patchset using the grouping rules below.

Collaborate with advisors to perfect commit grouping, subjects and bodies before showing the proposal to the user.

In plain chat, show:
- Original commits with IDs and verbatim subjects.
- Proposed commits with exact subjects, mapping original commits and uncommitted files to each.

Use the host’s Ask User tool for approval or adjustments. Ask in chat only if the tool is unavailable. Rewrite only after approval. Never rewrite pushed or shared commits. Rely on the reflog for recovery. Don’t create backup branches or tags.

Grouping rules:

- If multiple totally separate tasks (unrelated user requests) are in the unpushed set, apply these rules to each task separately.
- Ideally keep related work in a single commit until it gets too large (measured by affected files, concepts, or meaningful changes).
- Separate commits for:
  - fixing a bug that existed before the unpushed commits
  - non-trivial refactors
  - updates from external data sources
- Squash together:
  - rework (fold into the commit introducing that code so history has no false takes; if rework depends on later changes, fold those together unless it mixes unrelated work), plus (even slightly) related doc and instruction updates
  - first usage of something introduced in another commit
- Put docs, instructions, data and auxiliary files in the relevant commit. Put leftovers and any spec intended for Git in the final commit. Refresh commit hashes in `Code summary`.
- Single commit: include all publishable changes. No WIP prefix.
- Multiple commits: mark earlier commits WIP. Describe the entire changeset in the final commit. Flag an empty final commit in the proposal.
- Only the final commit resolves a ticket, and only if fully fixed.

Verification:

- Do NOT verify that interim commits build or work — best effort without verification.
- The final state must work. No need to retest if the final tree is unchanged.

Keep Git housekeeping out of the spec.

If user asked to push, run zoo-push skill next; otherwise do NOT push.
