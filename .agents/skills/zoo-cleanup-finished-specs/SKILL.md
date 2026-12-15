---
name: zoo-cleanup-finished-specs
description: Archive completed Zoo spec files and resolved proposal files. Use when cleaning finished `.spec` work, moving completed specs into `archived/`, or moving implemented/rejected proposals into archive while honoring repo-local Zoo path overrides.
---

Standalone: load overrides per Zoo. Follow `proposals.md` in `.zoo/` and `~/.zoo/` if present.

Archive finished specs and resolved proposals under their respective `archived/` directories. Default roots: `.spec/` and `.proposals/`.

- Specs: require evidence of execution, completed status, all subtasks `[x]` and no pending suggestions. Skip specs without subtasks.
- Proposals: require explicit `done` or `rejected` status.
- Preserve filenames and Git tracking. Never overwrite files or move task reports.
- Report archived files and ambiguous candidates.
