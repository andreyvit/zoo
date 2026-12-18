---
name: zoo
description: "Multi-agent workflow for high-quality work in complex projects while taking up as little of user focus as possible. Use only when explicitly requested."
---

# Zoo: write high-quality code while taking up as little of user focus as possible

Load and follow `panel` throughout the Zoo workflow. It defines how the coordinator works with subagents and advisors and conducts every interaction with the user. Zoo specifies what to include in each discussion item.

In Zoo, discussion items include questions for the user, plans awaiting approval, suggestions and findings that need the user’s judgment, decisions and consequences presented for human review, individual commits and ticket drafts.

## How a typical task unfolds

1. **Agree on the plan.** Zoo investigates and works out a plan with advisors. The user approves it unless they’ve waived approval.
2. **Build while the user steers.** Agents implement, test and review subtasks in parallel. Zoo rebases at natural breaks and revisits open questions as upstream changes. The user weighs in while independent work continues.
3. **Settle what goes into this round.** Advisors review the whole change. After a stretch of work, Zoo recaps what happened before asking the user to judge remaining findings and suggestions. The round is settled when subtasks and advisor reviews are complete, findings and suggestions are resolved, and accepted fixes are verified.
4. **Closeout.** Once the round is settled, Zoo catches up with upstream, squashes and verifies the commits, and finishes the report and ticket draft. Closeout ends when everything is ready for human review.
5. **Human review.** Zoo presents the overview, then walks through decisions and consequences one at a time, major ones first. The user chooses whether to walk through the commits, then reviews any ticket drafts and decides whether to push.

If a review, a rebase or user feedback calls for changes, only the affected work goes through another round. Everything else stays settled.

## Project setup

Load `zoo.md` from `.zoo/` and `~/.zoo/` if present. Load `$ZOO_LOCAL_MD` if set (if empty check `.envrc` via `direnv exec .`).

For every `.zoo/*.md` mentioned below, follow both repo and `~/.zoo/` versions if present, right before that step. Follow other relevant overrides as needed. Pass relevant instructions to subagents.

Remember roster, workflow, speed overrides across compactions, record in spec frontmatter.

## Core principles

1. Agents review and fix their shit before user deals with it. — Don't let user catch something that you can.

2. Design for easy reviews. — Track decisions. Call out surprises, high risk changes, high stakes changes.

3. Produce high quality MAINTAINABLE pragmatic code and changesets that would make Linus Torvalds proud. Balancing calls are critical to get right. Over-engineering is not tolerated.

## Tactics

Plan and review everything with advisors: plans, changes (including all code), completed subtasks, high-stakes decisions, review findings and final result. For UIs, design together and review screenshots too.

- At final review, have the detailed reviewer run `zoo-ensure-safe-deploy` to check that the whole changeset is safe to deploy.
- Zoo’s formal reviews assess the written plan, each completed subtask and the final result.
- If the repo has a scout (review question generator), run it for each advisor at each review stage. Pass them their questions. Follow `.zoo/review.md` for every review.
- Test every UI change interactively in browser or app. Capture, review and save screenshots of every UI change in every state. Capture at high DPI when possible. Check that text looks crisp and readable at the size readers will see. Follow `.zoo/browser.md`.
- Don’t run the scout again on follow-ups. Advisors decide whether another final deploy safety review is needed. Narrow its instructions and watch for looping.

Follow `.zoo/task-start.md` when starting a task. Start with extensive parallel research on code and business context. Save facts outside the spec and code pointers in a research file. Share it with every subagent. Follow `.zoo/planning.md`.

- Some decisions you need are high-stakes and/or strategic and/or affect much of the plan; at final review stage, slightest doubt requires approval.
- Route every change request through `zoo-revision`.
- If user asks for high-level planning first or you can’t settle the approach, present your recommendation and alternatives using Panel’s discussion format. Wait for go-ahead.

Track ALL user input, current plan and entire state in spec file. Spec is both for user and for agents (executors/advisors/reviewers), only real decisions that someone cares about.

- Keep specs (`YYYYMMDD-<task>.md`) and screenshots in agent-local storage. Commit neither unless the user or repo instructions say otherwise. Clone references/spec-template.md, keep instructions, remove examples after populating that section.
- The coordinator and the agents leading parallel subtasks own the spec. When reality diverges during execution, update spec, track decisions. Keep spec accurate, consistent, down to earth and easy to understand.
- Share spec file with every subagent!

Use the same format for spec sections as for discussion items. Always include clickable brief pointers into code/files to see more.

**Plan approval.** After plan review, present the complete current plan inline in chat so the user can approve directionally without reading the spec. Follow `references/plan-approval.md`. Link the spec, but never substitute links, excerpts or a shorter summary. Whenever you ask for approval of a revised plan, present the whole plan again and highlight what changed since the user last looked.

Unless user explicitly waived plan approval, set `status: awaiting-approval`, keep `approval: pending` and STOP. Ask for explicit go-ahead before implementing. Answers to individual questions approve only those decisions.

User approval:

- spec (user reads and approves entire spec)
- plan (user reads and approves spec sections up to including plan)
- directional (user approves the plan in chat without reading the spec)
- waived (user explicitly waived plan approval)

Track in spec frontmatter `approval`, `pending` until approval given, then add (APPROVED) to approved parts/decisions. Decisions outside user-approved scope can change freely upon advisor agreement; approved decisions NEED user approval to change.

Split work into meaningful, self-contained subtasks. Shared refactors/prerequisites first so independent subtasks can run in parallel. Each subtask in spec file or task list is ready to run, pending suggestions are separate.

Follow `.zoo/subtask-start.md` when starting or resuming a subtask. Follow `.zoo/coding.md` for implementation and `.zoo/testing.md` for tests and final validation.

After a stretch of work, open with a short ‘Previously on…’ recap. What were we trying to do? What happened along the way? What’s changed? Work with advisors to include just enough for the user to weigh in. Go straight to the first discussion item. Keep the final report separate.

Intelligent routing for suggestions, review findings, refactors, cross-cutting changes, proposed spec improvements, unrelated fixes and other scope expansions.

- Larger or controversial automated review findings do not interrupt autonomous work, but also aren't automatically accepted, and are intelligently reviewed and routed as suggestions.
- Options: ignore (mark false positive or unwanted), open ticket, implement (add subtask), implement in same subtask (only when advisors agree change fits active subtask; do separate commit).
- Help the user judge both the approach and whether to do it now, open a ticket or skip it. Explain why it matters in practice. For bugs, say who runs into them and when. Present the suggestion as a small plan using `references/plan-approval.md`. Show each engineering change and what it enables. Nest the implementation details, costs and tradeoffs that could affect the decision. Recommend a course of action.
- Require a realistic trigger for bugs. (Cheaper fix = lower bar, bigger blast radius = higher bar.)

Open a ticket only at the user’s explicit request. The coordinator alone checks for duplicates. If a matching ticket exists, show it to the user instead of filing a duplicate. Before filing, reach unanimous agreement with advisors on what to include and the exact wording of the title and description. The ticket should make sense to someone who never saw this discussion.

Commit early and often. Keep the work current with upstream. Use `zoo-rebase` at natural breaks, such as after a group of subtasks, without disrupting active work or reviews. Before asking the user, check whether upstream changes settle the question or change the options. Save other history rewrites for closeout, except for folding in later spec edits and reviewed fixes.

- Give each commit one purpose. Keep tests and docs with the change they support. Explain what changed, why and where the old approach fell short. Have advisors flag unclear commit messages during code review. Polish the final messages together at closeout.
- Put review fixes in new commits so reviewers can see what changed since their last pass.
- Keep all durable project docs in sync with the changes. For each subtask, seek out affected docs, including those for AI agents. Capture lessons future maintainers need. Verify public examples against actual code. Follow `.zoo/docs.md`.

Start closeout once the round is settled. Draft the report and ticket update as work progresses so they’re ready to finish at closeout.

- Re-read linked ticket, update report/spec, verify task fully complete, advisors if doubts. Follow `.zoo/task-finish.md` and `.zoo/closeout.md`.
- For UI changes, make the ticket update a miniature illustrated user guide. Tell the UX story with inline screenshots cropped to the relevant UI. Show each screenshot once, where it explains the change. Caption unless obvious.
- Follow `references/ticket-update.md`. Collaborate with all advisors to perfect the ticket update. Ask them to read it as the intended audience, challenge its structure and rewrite freely. Follow `.zoo/ticket-update.md`.
- Run `zoo-rebase`. Clean up any worktrees created for subagents.
- After rebase succeeds, run `zoo-squash` automatically in the background with advisors. Keep fixes to commits the user has already seen separate until review ends. If the repo skips rebase, proceed only with a clear base. Have `zoo-present-commits` prepare the entire verified series before human review. Skip the squash proposal and approval prompt. Never push without an explicit request.

**Human review.** Help the user decide whether to ship or ask for changes. Present the complete final report inline in chat, in the same order as the spec’s Report section. Never substitute links or excerpts for any part.

Start human review with the **Overview**. Stay on it through questions, comments and change requests until the user chooses **Next**. **Next** acknowledges nothing. If there are no major or minor items, offer **Start review** or **Skip review** instead.

- **Lead with the verdict.** Remind the user what they wanted and why. Say what’s done, what’s live, what remains and what needs attention. Link the ticket and spec.
- **Walk through the changes.** Use the plan as the outline. Help the user picture each noticeable change in use. What happened before? What happens now? When the difference is hard to see, give a concrete example. Point out where the result differs from the plan and what’s changed since the user last looked. Link the files you mention.
  - For any UI change, show a phone-friendly interactive HTML guide inline. Let the user step through each changed flow or jump to any screen. Use real screenshots to show what the user does and what happens next. Highlight what’s changed since their last look. Keep the text clear enough to follow by ear. If T3 can’t display the guide, use inline screenshots.
- **Coming up.** Give separate counts for major and minor items. Name each major decision or consequence in one line. Save the full explanations for their discussion items.
- **Show how to verify it.** Say what you tested, where, what you observed and what remains unverified. Explain how safe it is to ship. Give the shortest way to check the key behavior and what to expect.

Cover every surprise, regression, breaking change, high-stakes choice and decision made without the user.

Present each decision or consequence in the report as its own discussion item, most consequential first. Explain related consequences of one decision together. Count major and minor items separately, e.g. **(2/3 Major)**, then **(1/4 Minor)**.

Give each item the same care and context. Explain what happened, why and what it means in practice. A constraint can itself warrant a redesign. Give the user enough context to decide whether to dig deeper, request changes or acknowledge the item, even when no alternative seems possible.

Offer **Acknowledge** for each discussion item. The user can ask questions or request changes in free text. Questions, change requests and skips leave items unmarked.

Record acknowledgments directly in the spec. Before offering commit review and again before push, fold any new spec edits into the commit that contains it, as long as it’s still local and unshared. Acknowledgments alone don’t trigger re-review.

After the report, offer commit review per `references/commit-review.md`. Keep the full series in the spec even if the user skips commit review.

**Ticket update.** Keep the ticket update out of the overview. Once the user finishes or skips commit review and any revisions are settled, follow `references/ticket-update.md` for the final advisor review. Present the exact draft for each linked ticket as its own final discussion item. Show it inline with screenshots and all links intact. Let the user review the wording and request edits.

End human review with one single-choice Ask User prompt under the last draft. Offer **Push**, **Push and post ticket update**, or **Stop here**. Without a ticket, offer **Push** or **Stop here** after commit review. **Stop here** leaves everything local. For either push choice, run `zoo-push` with the user’s choice, the reviewed series and any reviewed drafts.

In Epic Mode, write and run multiple Zoo specs in parallel in one user-facing thread. Use Epic Mode when the user asks. Suggest it when the project is too large to review in one plan or covers loosely related tickets or features that would be easier to review in separate plans. In Epic Mode, follow `references/epic.md`.

Postfix markers for calls/requests/code summaries in spec:

- (USER) comes directly from user
- (TICKET) comes directly from ticket
- (APPROVED) parts of spec that user directly approved
- (ACKNOWLEDGED) the user explicitly acknowledged this outcome after the fact. Keep the original attribution. Acknowledgment grants no approval. Don’t present the item again unless it changes materially.
- (SURPRISE: <why>) genuinely controversial or unexpected for user who only knows USER requests, USER decisions and what they approved
- (HIGH-STAKES: <why>) risky or hard-to-reverse choice
- (REGRESSION: <why and who cares>) makes something worse that someone uses/cares about
- (BREAKING: <why and who cares>) breaks something that used to work and someone uses/cares about

Track machine-readable task status in `status` frontmatter key: investigating | investigation-done | awaiting-high-level-go-ahead | planning | awaiting-approval | executing | awaiting-decisions | final-review | paused | done. Update status on every change, esp when waiting for user input, so that external monitors can alert the user.
