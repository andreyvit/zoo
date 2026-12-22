# Zoo repository rules

- **Public repo:** never commit usernames, passwords or other credentials, company or internal product names, client names, internal URLs or hostnames, private tickets, internal code, or private eval fixtures here — including in example `.zoo/` configs and `rationale.md`. Private real-world evals live in a separate local repo (`~/Developer/zoo-evals`).
- **Layout:** published skills live under `skills/` (symlinked into `~/.agents/skills/` and `~/.claude/skills/`). `.zoo/` holds published example configs for consuming projects, not instructions for this repo.
- **Skill edits:** get unanimous Panel advisor sign-off and explicit user approval (one proposal at a time via Ask User) before editing any skill file. After applying an approved edit, verify installed copies match.
- **Style:** keep skills terse — omit unnecessary words, preserve concrete details, fight over-engineering, and avoid duplicating rules across `panel` and `zoo`.
- **Evals:**
  - Always use **Astra standard tier** (`service_tier="default"`, never priority/fast/ultrafast) for all eval runs and judge calls.
  - Conserve **Fable** credits: use **Opus** to stand in for Fable during exploratory/routine evals and `astra-high` as default judge; reserve Fable for final confirmation of strong candidates.
  - Prevent leakage: strip post-correction notes, social proof, and post-ship report sections from fixtures.
