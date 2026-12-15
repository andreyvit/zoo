---
name: zoo-upgrade-spec
description: "Upgrade Zoo spec files to the current spec format. Use when asked to upgrade, modernize, or reformat a spec, to bring specs to the latest Zoo template, or when Zoo detects an older spec."
---

Standalone: load overrides per Zoo.

Upgrade spec format only. Do not start Zoo, implement, review, execute, or rewrite product or technical substance.

Read `zoo/SKILL.md` and `zoo/references/spec-template.md` as the source of truth.

Targets:
- Upgrade paths the user named; else dirty `.spec/*.md` (outside `archived/`), else the single obvious non-`done` spec, else show candidates in chat and use the host’s Ask User tool. Ask in chat only if the tool is unavailable.
- Skip `archived/` unless explicitly named.

Rules:
- Map sections and headings to the current template by meaning. Preserve all unique content and `Log` history.
- Unwrap legacy `## Spec` wrappers, move old `Report` sections (`How it works`, `Surprises`, `Bonus scope`, etc.) to their current homes, and split old `High-level` / `Low-level` plans into `Plan` (high-stakes, external, hard-to-change) and `Internals`.
- Omit empty optional `Plan` topics (keep `none` only for verified compatibility/regression claims) and remove leftover `<example>` blocks. Do not invent `Plan` content or `Subtasks` that were never there.
- Keep required frontmatter keys (`status`, `tickets`, `approval`), with one 2–5-word H1. Preserve existing workflow, roster and speed overrides; do not inject defaults. Drop obsolete `stage`, `stage_complete`, `revision_round` and `uberreviews`.
- Never downgrade progress, approval, completed `[x]` work, or ready subtasks. Fold legacy `stage` / `stage_complete` / `revision_round` and freeform status into `zoo/SKILL.md`'s `status` enum (including `awaiting-high-level-go-ahead` when waiting on high-level go-ahead) and move human details (active subtask, lanes, blockers) to `Report → Status`.
- Strip legacy `Approval:` labels from subtasks: keep ready/approved/`[x]` subtasks in `Subtasks`, move never-approved `Approval: pending` items to `Pending suggestions → Code changes`, and move `Approval: rejected` items to `Decisions`.
- Append one `Log` line recording the format upgrade. Do not rewrite `Log` history. Do not commit.

Report files touched, remaps, status kept, leftovers and asks.
