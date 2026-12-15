---
status: planning
tickets: []
approval: pending
---

# <2–5 word title, no date/ticket/status>

<Write each explanatory section as one short, plain introductory paragraph followed by multi-level bullet points. Use 1–7 bullets per list, up to 3 levels deep. Bold only the key phrase in each main bullet. Make the top level tell the whole story. Nest details under the points they explain. Never interrupt the outline with paragraphs.>

## User request

<verbatim-ish user ask + ticket content; update when the user steers>

## Business context

<who requested/approved, overall picture, client context, urgency, etc>

## What happened

<bugs/investigations ONLY: undesirable behavior, why/how it happens, impact, regression vs always-broken, who/why/when introduced it if knowable; code bug vs config/human/usage error>

## How it works

<high-level technical approach — dev-facing explanation, the kind Joel Spolsky would give to Bill Gates; short intro plus the key choices, highlighting controversial, counter-intuitive, or unusual calls>

## Surprises

<everything a reader would not expect — even small surprises, product or code-level — relative to the request (pre-approval) or approved spec (post-approval): behavior, scope, design, code shape, breaks from codebase habits, deviations from plan. Plain words: what, why, what it means for the user. Tag post-approval items with origin e.g. `(subtask 3)`. Drop items no longer true.>

## Scope

### Scenarios that must work

- <realistic usage scenarios, edge cases, and variations we support>

### Out of scope

- <edge cases and complications we deliberately skip to keep code simple and avoid overengineering>

### Bonus scope

- <extra changes beyond the request, if any; omit if empty>

## Report

### Status

<human status: active lanes (worktree, base/head SHAs, delegate thread IDs), blockers, or `paused from <status>`>

### Screenshots

<real, cropped screenshots covering modified UI in all relevant states; embed local images inline using paths relative to the spec; omit if no UI>

### Remaining work

<what was not done, follow-up proposals, later cleanups and where recorded>

### Ticket update

<stakeholder-facing note: what changed vs expected, post-deploy steps if any, QA focus if non-obvious>

## Code summary

<filled via zoo-summarize-code after all commits>

## Pending suggestions

### Scope expansion

### Spec improvements

### Code changes

## Plan

<Follow Zoo’s plan-approval outline. Organize the plan by engineering change. Bold what you’ll add, change or remove, then say in the same sentence what concrete result that enables and why it matters. Nest mechanics, consequences and risks under the change they belong to.>

<Always cover key naming choices and high-stakes, public/client-facing, or hard-to-change-later decisions; omit empty topics. Write 'none' for Backwards-incompatible changes, Functionality regressions, and Performance regressions (verified claims).>

<!-- Check coverage of each applicable topic.
- Persisted data changes (on-disk / DB, migrations)
- Model changes (non-persisted domain models)
- Product changes (observable behavior contract, most visible first)
- UI changes (grouped by area/screen, exact texts and labels)
- Public API/endpoint changes (external systems, vendors, clients)
- Private API/endpoint changes (across separately deployed units/services)
- Naming (DX = UX: packages, domain concepts, stored fields, config/API keys, key exported names + non-obvious alternatives considered)
- Backwards-incompatible changes (broken contracts, affected consumers, migration; say `none` if verified none)
- Functionality regressions (existing UX/behavior degraded; tradeoffs/mitigations; say `none` if verified none)
- Performance regressions (slowdowns / resource growth vs today; say `none` if verified none)
- Dependency changes (external repos, added/upgraded packages)
- Risky changes (highest-risk areas to guide human code review)
- Deployment process and risks (rollout, migrations, legacy configs/data, mitigations, rollback)
-->

## Internals

<Explain the non-obvious implementation design here. Fill in each applicable subsection using Zoo’s multi-level outline. Remove unused subsections. Omit Internals only when the implementation is self-evident.>

### Responsibilities

<architecture: who owns what, who knows what, what details are hidden from whom>

### By package/dir

<code layout overview, largest changes first>

### Code API changes

<internal contracts within this deployment unit>

### Performance

<non-linear behavior, memory, algorithmic tradeoffs>

### Limits and validations

<numeric limits, validation rules across UI, API, internals>

### Error handling

<specific vs generic handling, what crashes, how failures report>

### Tests

<strategy, what is locked down vs hidden, tests that read like specs>

### Logging

<what situations log and key details>

### Metrics

<metrics, spans, alerts>

### Helpers and abstractions

<to introduce/modify, and existing ones to reuse>

### Tooling and harness

<build, scripts, harness>

### Docs

<doc files, instructions, resources to update>

### Details

<anything with no other home>

## Subtasks

<Plan each subtask as a self-contained commit. Bold the action, then say why. Nest details only where needed. Flag browser impact for UI changes. Keep code and progress reports out. Update Plan, Decisions and Surprises in place.>

<example>
1. [x] **Extract shared Foo validation** so the endpoint and UI enforce the same rules.
   - Move validation into `core/foo`.
2. [>] **Add a Foo endpoint** so API clients can create Foo records.
   - Add `POST /v1/foo` in `api/foo`. Use the shared validation and test the handler.
3. [ ] **Show Foo status on the tenant card** so backoffice users can spot problems.
   - Browser impact: verify normal, empty and error states.
</example>

## False positive or rejected review findings

<findings dismissed for this task so reviewers skip them>

## Decisions

<calls made after the request; product first, then technical; mark user calls `(USER)` and automatic post-approval plan adjustments `(subtask N)`>

## Log

<chronological one-line events, newest last; omit squash/rebase/push mechanics>

<example>
- User request recorded
- Research done: <link to research file>
- Advisor (fable): simplified approach to single gauge; adopted
- Spec review (astra): 2 fixes applied; delta clean
- User go to execute
- Subtask 1 committed (<sha>), review clean, landed
- Subtasks 2, 3 running in parallel
</example>
