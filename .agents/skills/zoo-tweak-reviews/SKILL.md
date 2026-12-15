---
name: zoo-tweak-reviews
description: "Update the repo's Zoo review setup, including the scout (script that prints each review's questions); create a scout if missing. Use when explicitly asked or when Zoo Init calls it."
---

Standalone: load overrides per Zoo. Follow `review.md` in `.zoo/` and `~/.zoo/` if present.

Update project's Zoo review setup: `.zoo/review.md` and scout. No scout: create one. Reference design: `references/scout-design.md`, an example for Go; adapt to the repo's language.

While working on scout, skills, or review system:
- Do NOT call scout.
- Do NOT run broad project tests; scout's own tests only.
- Do NOT use Zoo workflow. Ask Zoo’s detailed reviewer to check the diff against `references/scout-design.md`. Commit after each change.

Questions:
- Every repo question: gated (file group or spot source) when possible; plain only if every review at that stage should ask it. Never restate a gated question as plain.
- Rule checkable in files → violation check with a spot source. Judgment call → question at a precise spot. Neither checkable nor spot-able → plain question, or leave in docs.
- Rule about agent command lines, editors, or other state outside the repo → not a check (false confidence). Record rejected ideas in the scout's rejected-checks list.

False positives:
- Sources: reviewer `OK` answers with why on `Violation?` items; recurring entries in specs' `False positive or rejected review findings`. Task-local rejections stay in specs.
- Fix recurring ones in check code, per the design's list. Add the case as a test.
- No suppression comments in code. Found some: remove support and markers; turn recurring reasons into check fixes.

New scout:
- Seed general review questions, e.g.:
  - Can we simplify without losing required behavior?
  - Is correctness obvious at a glance?
  - Can we concentrate scattered business rules?
  - Are we duplicating existing mechanisms or wasting resources?
  - What could go wrong in production?
  - For plans: missing requirements, contradictions, surprising scope, poor subtask split?
- Add repo-specific questions from agent instructions, docs and conventions.
- Add next to it: design doc (repo's copy of the reference design, with real names), agent instructions (rules above plus pointer to design doc), rejected-checks list.

Keep `.zoo/review.md` current: `Scout:` line with command and arguments (`stage`, `role`, `base`); what to do when a check is wrong. No questions there.

Legacy:
- Question sections in `.zoo/review.md`, `.zoo/planreview.md`, `.zoo/codereview.md`: move questions into scout per rules above; delete the sections and the other two files.
- `Scout:` line in `.zoo/zoo.md`: move to `.zoo/review.md`.
- `Scripted check command:`, `Review question generator`, or `Spotter:` line in `.zoo/zoo.md`: turn that tool into a scout per the design, put the line in `.zoo/review.md` as `Scout:`, drop its agent-running modes and zoo-check-* agents.
- Migrate legacy scout flags (`-plan`, `-highlevel-plan`, `-uber`, `-since`) to the current positional arguments. Update callers, tests and `.zoo/review.md`.
