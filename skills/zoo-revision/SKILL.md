---
name: zoo-revision
description: "Plan and track user-requested changes throughout Zoo. Use for every change request during Zoo or when explicitly invoked."
---

Treat user-requested revisions as approved work. Follow Zoo.

Follow the **Revisions** guidance in `panel`. Save confirmations for a break between discussion items. During commit review, apply changes after the series unless the user asks for an immediate fix or the change invalidates later commits.

- Record the request in `User request` and `Log`. Update the spec. Preserve prior requests, completed work and subtask IDs.
- Amend upcoming subtasks or add new ones. Queue behind active work unless the revision invalidates it.
- When confirming a request that reopens a completed task, emit `Zoo revision recorded (<spec>)`.
- Keep fixes to work the user has already seen in separate commits during review. After revisions requested during human review, repeat closeout for the affected work without folding those fixes into the original commits. Resume per Zoo’s `references/commit-review.md`.
- Otherwise, resume execution unless the user asked to defer or pause. If the plan still needs approval, finish planning first.
