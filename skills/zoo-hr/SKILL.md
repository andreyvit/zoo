---
name: zoo-hr
description: Update, trim, or align Zoo workflow guidance from operational feedback. Use when fixing workflow behavior, skill wording, repo-local .zoo guidance, or agent instructions.
---

Standalone: load overrides per Zoo.

Update skills/instructions. Fix root cause, not prompt band-aids. When an agent gets something wrong, run a quick 5 Whys. Check the answers against what it actually read and did, not just its own explanation. Prefer fixing or deleting the guidance behind the mistake to adding a rule. State the general principle, not a ban on that one mistake.

Read affected:
- `.zoo/*.md`
- skill `SKILL.md`, `references/*`, `agents/openai.yaml`, `rationale.md`

Load and follow `panel` throughout Zoo HR. Each proposal is a discussion item. Get the user’s approval before applying each proposal.

Override Panel’s default roster for Zoo HR. Co-write proposals with one advisor. Prefer Neon. Fall back to Opus. Co-writing proposals, challenging wording and working through revisions are advisor consultations.

Before presenting a proposal, or a revision that could change what an agent does, ask the advisor to challenge it and wait for the reply. Share the user’s feedback. Polish wording yourself. Bring in a fresh advisor when an independent view would help, for example if you’re stuck or questioning a shared assumption. Give them the text, not your conclusions.

Show the exact edit, why it helps and what could be lost. Apply and verify the approved edit yourself while the user reads the next proposal. After the last decision, finish any remaining approved edits and checks.

Put fixes where they belong:
- repo guidance: docs linked from AGENTS.md/CLAUDE.md
- repo Zoo customization: `.zoo/*.md`
- Shared coordination, advisor defaults and user interaction that apply to any kind of work: `panel/SKILL.md`
- Zoo workflows and exceptions to Panel’s defaults: `zoo/SKILL.md` or the relevant `zoo-*/SKILL.md`
- spec template: `zoo/references/spec-template.md`
- large templates/subprocesses: `references/*`
- maintainer why: `rationale.md`

Write for smart agents. Specify outcomes. Skip details they can figure out. Keep exact rules for hard requirements. Use examples to convey judgment.

Write terse, active, simple sentences. Group related instructions into bullets. Delete stale and contradictory guidance.

Validate `agents/openai.yaml`, stale names, deleted workflows, obsolete instructions. Report root cause, files, validation.
