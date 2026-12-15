---
name: zoo-hr
description: Update, trim, or align Zoo workflow guidance from operational feedback. Use when fixing workflow behavior, skill wording, repo-local .zoo guidance, or agent instructions.
---

Standalone: load overrides per Zoo.

Update skills/instructions. Fix root cause, not prompt band-aids.

Read affected:
- `.zoo/*.md`
- skill `SKILL.md`, `references/*`, `agents/openai.yaml`, `rationale.md`

Whenever you need user input or approval, use the host’s Ask User tool. Show the context in chat first. Ask in chat only if the tool is unavailable. When you have a clear recommendation, offer one approval option. Let the user explain objections in free text. Offer multiple choices only when the user needs to choose among genuinely viable options.

For a series of changes, keep one advisor thread. Prefer Neon. Fall back to Fable or Opus.

- **Present one proposal at a time.** Show the exact edit, why it helps and what could be lost.
- **Prepare ahead.** While the user considers a proposal, draft and challenge upcoming proposals with the advisor. Revise them as you learn the user’s preferences.
- **Present the next proposal as soon as the user decides.** Then apply and verify the approved edit yourself while the user reads. After the last decision, finish any remaining approved edits and checks.

Put fixes where they belong:
- repo guidance: docs linked from AGENTS.md/CLAUDE.md
- repo Zoo customization: `.zoo/*.md`
- workflow, role behavior and agent choice: `zoo/SKILL.md` (or the relevant `zoo-*/SKILL.md`)
- spec template: `zoo/references/spec-template.md`
- large templates/subprocesses: `references/*`
- maintainer why: `rationale.md`

Write for smart agents. Specify outcomes. Skip details they can figure out. Keep exact rules for hard requirements. Use examples to convey judgment.

Write terse, active, simple sentences. Group related instructions into bullets. Delete stale and contradictory guidance.

Validate `agents/openai.yaml`, stale names, deleted workflows, obsolete instructions. Report root cause, files, validation.
