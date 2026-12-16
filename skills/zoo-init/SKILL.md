---
name: zoo-init
description: Set up or upgrade Zoo for a repository.
---

Standalone: load overrides per Zoo.

Create concise repo-local Zoo guidance. No placeholders.

Remove legacy `zoo-*` subagent definitions from the repo’s `.codex/agents/` and `.claude/agents/`. Zoo delegates through the host.

Whenever you need user input or approval, ALWAYS use the host’s Ask User tool. When the context and proposal fit comfortably in the question as plain text, include them only there. Otherwise, show them in chat first and add ‘(see chat)’ to the question. Ask in chat only if the tool is unavailable. If unavailable in Codex, recommend enabling `default_mode_request_user_input = true` under `[features]` in `~/.codex/config.toml`.

When you have a clear recommendation, offer one approval option. Let the user explain objections in free text. Offer multiple choices only when you need the user to choose among genuinely viable options.

Research first: root agent instructions, docs dirs, layout, build/test/browser harness, commit/review/docs/ticket/release conventions.

After research, follow existing repo conventions and ask only about missing or conflicting preferences. Show full example paths (e.g. `.spec/YYYYMMDD-taskslug.md`, not `.spec/YYYYMMDD`) and include any existing repo choice alongside these defaults:

- Check each installed agent’s global instructions for writing guidance equivalent to `references/writing-style.md`. If any agents lack it, offer to install it for those agents only. Reuse the user’s existing writing guidance when available. Ask before changing anything.
- Offer Linus Torvalds voice separately unless the user already has it. Show a sample and explain that it applies across projects. If the user opts in, append `references/linus-voice.md` to their global instructions using the same shared-file rules. Never install it twice.
- Recommend saving specs in `.spec/YYYYMMDD-taskslug.md` and committing them at squash. Offer agent-local storage outside the repo instead.

The spec choice determines where to keep research and screenshots. Don’t ask separately.

- Committed specs: gitignore `/.zoo-scratch/`. Use `.zoo-scratch/YYYYMMDD-taskslug/research.md` and `.zoo-scratch/YYYYMMDD-taskslug/screenshots/`. Screenshot links in committed specs work only on the originating machine.
- Agent-local specs: keep `research.md` and `screenshots/` beside each spec in its own task directory. Leave the repo free of scratch files.

Use one shared global instructions file for all agents unless they have distinct instructions. With approval, symlink missing or empty global instruction paths to that file.

- Reuse an existing shared file. Otherwise ask where to keep it. Suggest the user’s dotfiles repo or `~/.config/agents/USER-LOCAL-AGENTS.md`. Use `references/writing-style.md` if the user has no writing guidance.
- Preserve distinct instructions. Never overwrite a nonempty file. Show it and ask whether to append the writing guidance or skip it. If agents share a file, name all affected agents and ask once.
- Global paths: Codex `$CODEX_HOME/AGENTS.md` (usually `~/.codex/AGENTS.md`), Claude Code `~/.claude/CLAUDE.md`, Grok `~/.grok/AGENTS.md`, Antigravity `~/.gemini/AGENTS.md`, OpenCode `~/.config/opencode/AGENTS.md`. Other agents: look up their global instructions path.
- Report paths linked and skipped. Loads in new sessions only.
- Repo CLAUDE.md / AGENTS.md: remove `Load terse skill` lines if any.

Create `.zoo/`, create new files under it; merge new research if files already exist;
- `.zoo/zoo.md`: storage and commit rules for specs, research and screenshots, format/lint and full-validation commands, ticket tools
- `.zoo/review.md`: review config every Zoo review reads: the scout command if the repo has one (label it `Scout:`; see zoo-tweak-reviews), review-wide rules (e.g. what to do when a scout check is wrong)
- `.zoo/planning.md`: pointers to planning docs if any (e.g. product, architecture info)
- `.zoo/testing.md`: pointers to test writing docs if any, relevant-test and full-validation commands
- `.zoo/coding.md`: pointers to coding/style docs if any
- `.zoo/browser.md`: pointers to harness info, how to run app for browser testing, tunnel/callback rules
- `.zoo/docs.md`: pointers to doc destinations, instructions, validation, terminology, audience
- `.zoo/ticket-update.md`: who reads ticket updates, who does QA and how they check acceptance and regressions. Move ticket guidance here from `.zoo/closeout.md`. Keep other closeout rules there.
- Create `task-start.md`, `subtask-start.md`, `task-finish.md` and `rebase.md` in `.zoo/` only when the repo has instructions for that step. Keep existing files.
- `.zoo/push.md`: repo publish instructions (use git push, open PR, etc) if any

Update `.gitignore` to ignore/unignore according to user choices.

If you find legacy review files, questions, configuration or scout CLI, run `zoo-tweak-reviews` to migrate them. List other unfamiliar files and ask whether to delete them.

Check if commit skill exists; if not, ask if they want to create it (recommended); if yes, run zoo-hr skill in a delegate.

Review questions live in the scout (a script that prints each review's questions). If you did not already run `zoo-tweak-reviews` above and the repo has no scout, ask if the user wants one (recommended); if yes, run `zoo-tweak-reviews` to mine review questions from the research above.
