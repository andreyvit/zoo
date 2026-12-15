---
name: zoo-revision
description: "Turn user-requested revisions into Zoo subtasks after the spec is approved. Use automatically for revision requests during an approved Zoo workflow, or when explicitly invoked. Queue behind active work; otherwise resume execution."
---

Treat user-requested revisions as approved work. Follow Zoo.

- Record the request in `User request` and `Log`. Update the spec. Preserve prior requests, completed work and subtask IDs.
- Amend upcoming subtasks or add new ones. Queue behind active work unless the revision invalidates it.
- When reopening a completed task, emit `Zoo revision recorded (<spec>)`.
- Resume execution unless the user asked to defer or pause. If the plan still needs approval, finish planning first.
