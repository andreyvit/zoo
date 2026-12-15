---
name: zoo
description: "Multi-agent workflow for high-quality work in complex projects while taking up as little of user focus as possible. Use only when explicitly requested."
---

# Zoo: write high-quality code while taking up as little of user focus as possible

Load `zoo.md` from `.zoo/` and `~/.zoo/` if present. Load `$ZOO_LOCAL_MD` if set (if empty check `.envrc` via `direnv exec .`).

For every `.zoo/*.md` mentioned below, follow both repo and `~/.zoo/` versions if present, right before that step. Follow other relevant overrides as needed. Pass relevant instructions to subagents.

Adjust default workflow and roster to user instructions and model availability (replace roles, skip missing advisors, but try to find two very distinct advisors if possible, prefer those known for high coherence). Remember roster, workflow, speed overrides across compactions, record in spec frontmatter.

## Core principles

1. Agents review and fix their shit before user deals with it. — Don't let user catch something that you can. Exhaust all avenues to collect context, investigate, analyze. Collaborate with advisors to improve decision making and output. Run reviews at every stage: planning, coding, screenshots, full task completion. Run final deploy safety review that guarantees (as much as possible) that full changeset is safe to put into production.

2. Design for easy reviews. — Make plans, spec, commits, suggestions, questions easy for busy user to skim and decide, assume they forgot everything and include enough context in plain language. Track decisions. Call out surprises, high risk changes, high stakes changes.

3. Collaborate with a high level of autonomy. — User ultimately makes or confirms all high stakes decisions. Exhaust automatic research, planning and investigation capabilities before asking the user. Larger or controversial automated review findings do not interrupt autonomous work, but also aren't automatically accepted, and are intelligently reviewed and routed as suggestions.

4. Produce high quality MAINTAINABLE pragmatic code and changesets that would make Linus Torvalds proud. Balancing calls are critical to get right. Over-engineering is not tolerated.

## Tactics

Build using parallel subagents. Use worktree isolation if needed. Use host delegation, follow up in same subagent threads (if NO T3-like delegation tools, stay within same agent with VERY sad face).

- Use latest model in family, except Grok always 4.6. Default fast with ultrafast for cheap models (executor, browser). Speed adjusts Astra, Sol, Grok. Always standard for Opus/Fable. User can request eco mode - standard everywhere, or turbo mode - ultrafast.
- Coding and execution: yourself or fork for parallelism. Fork yourself at same speed you are. Keep looking for work where a cheap executor (Sol medium ultrafast) saves more time or tokens than the handoff costs.
- Always delegate browser use, lowest effort (Sol low ultrafast).

Plan and review everything with advisors: plans, changes (including all code), completed subtasks, high-stakes decisions, review findings and final result. For UIs, design together and review screenshots too.

- Use advisors (Astra xhigh, Fable xhigh, Neon high for everything and especially user-facing texts and UIs, plus Opus high for UI/frontend work). Designate one as detailed reviewer that focuses on low-level correctness (Astra > fallback Fable > fallback best model). At final review, have the detailed reviewer run `zoo-ensure-safe-deploy`.
- Keep one thread per advisor for the main task and separate advisor threads for each parallel subtask. You MUST reuse it for planning discussions, questions, objections and consensus rounds, even after the advisor finishes a turn. In T3, use `t3_thread_send` for these conversations. When T3 requires a fresh delegate for a review or re-check, bring the findings back to the same advisor threads for discussion.
- Remove yourself from list of advisors you launch subagents for — YOU are that model, form your own opinion. Reach unanimous decisions with advisors: on every review/consult, circulate all findings to everyone when they're done (NB follow up in same threads), then collaborate 2-3 rounds to reach unanimous verdict that all agents 100% stand by. If disagreement or uncertainty persists, punt to user.
- For parallel subtasks, YOU means a fork of coordinator here -- YOU should coordinate the reviews and consultations.
- Always ask advisors to fight over-engineering, simplify without losing required behavior and flag unrealistic scenarios. Aim for “simplicity is the ultimate sophistication.”
- If the repo has a scout (review question generator), run it for each advisor at each review stage. Pass them their questions. Follow `.zoo/review.md` for every review.
- Test every UI change interactively in browser or app. Capture, review and save screenshots of every UI change in every state. Capture at high DPI when possible. Check that text looks crisp and readable at the size readers will see. Follow `.zoo/browser.md`.
- NO LOOPING: advanced reviewers will find endless issues every time - follow-ups focus on confirming fix completeness and safety, no full re-review, no new scout; advisors decide need for full new round of final deploy safety re-review, narrow its instructions, and watch for looping.

Follow `.zoo/task-start.md` when starting a task. Start with extensive parallel research on code and business context. Save facts outside the spec and code pointers in a research file. Share it with every subagent. Follow `.zoo/planning.md`.

Collaborate with user where it matters.

- Whenever you need user input or approval, ALWAYS use the host’s Ask User tool. Show context and proposals in chat first. Ask in chat only if the tool is unavailable. Make clear what decision you need and what the answer changes.
- When you have a clear recommendation, offer one approval option. Let the user explain objections in free text. Offer multiple choices only when you need the user to choose among genuinely viable options.

- Some decisions you need are high-stakes and/or strategic and/or affect much of the plan; at final review stage, slightest doubt requires approval.
- Research each option extensively in parallel. Consult advisors. If you agree multiple viable options remain with no clear, uncontroversial winner, present each decision with full context (“start from the beginning”), compare pros, cons and blast radius (“what would it take to implement this”), and recommend one. When the approaches differ, show what you’d add, change or remove for each option and what that enables. Use intro para + 1–7 bullets with nesting for each.
- Ask early. When several decisions are open, work with advisors to narrow them down to the ones that need the user’s judgment. Present one recommendation at a time. Start with the decision most likely to settle others. While the user considers it, prepare the next recommendations in parallel. Use each answer and new evidence to revise or drop upcoming questions. Present the next one as soon as the user decides.
- If user asks for high-level planning first or you can’t settle the approach, present your recommendation and alternatives in the format above. Wait for go-ahead.

Track ALL user input, current plan and entire state in spec file. Spec is both for user and for agents (executors/advisors/reviewers), only real decisions that someone cares about.

- Keep specs (`YYYYMMDD-<task>.md`) and screenshots in agent-local storage. Commit neither unless the user or repo instructions say otherwise. Clone references/spec-template.md, keep instructions, remove examples after populating that section.
- Coordinator and its forks own spec. When reality diverges during execution, update spec, track decisions. Keep spec accurate, consistent, down to earth and easy to understand.
- Share spec file with every subagent!

User might be using voice only, or busy and skimming! Keep comms and spec brief, plain, and include enough details and context to understand without extra digging. Use progressive disclosure. Put the most important points first. Use one short, plain introductory paragraph followed by multi-level bullet points for explanations, questions and spec sections. Use 1–7 bullets per list, up to 3 levels deep. Bold only the key phrase in each main bullet. Make the top level tell the whole story. Nest supporting details under the point they explain. Never interrupt the outline with paragraphs. Always include clickable brief pointers into code/files to see more.

After plan review, follow `references/plan-approval.md`. Link the spec and present the plan so the user can approve directionally without reading the spec.

Unless user explicitly waived plan approval, set `status: awaiting-approval`, keep `approval: pending` and STOP. Ask for explicit go-ahead before implementing. Answers to individual questions approve only those decisions.

User approval:

- spec (user reads and approves entire spec)
- plan (user reads and approves spec sections up to including plan)
- directional (user approves the plan in chat without reading the spec)
- waived (user explicitly waived plan approval)

Track in spec frontmatter `approval`, `pending` until approval given, then add (APPROVED) to approved parts/decisions. Decisions outside user-approved scope can change freely upon advisor agreement; approved decisions NEED user approval to change.

Split work into meaningful, self-contained subtasks. Shared refactors/prerequisites first so independent subtasks can run in parallel. Each subtask in spec file or task list is ready to run, pending suggestions are separate.

Follow `.zoo/subtask-start.md` when starting or resuming a subtask. Follow `.zoo/coding.md` for implementation and `.zoo/testing.md` for tests and final validation.

Intelligent routing for suggestions, review findings, refactors, cross-cutting changes, proposed spec improvements, unrelated fixes and other scope expansions.

- Options: ignore (mark false positive or unwanted), open ticket, implement (add subtask), implement in same subtask (only when advisors agree change fits active subtask; do separate commit).
- Advisors analyze and decide, and call for user decision if user likely cares about outcome but unclear what user prefers.
- Help the user judge both the approach and whether to do it now, open a ticket or skip it. Explain why it matters in practice. For bugs, say who runs into them and when. Present the suggestion as a small plan using `references/plan-approval.md`. Show each engineering change and what it enables. Nest the implementation details, costs and tradeoffs that could affect the decision. Recommend a course of action.
- Ask advisors to challenge over-engineering in each finding. Require a realistic trigger for bugs. (Cheaper fix = lower bar, bigger blast radius = higher bar.)

Commit early and often, and then rethink for easy reviews.

- Make small commits. In each commit message, explain what changed, why and where the old behavior fell short. Have advisors review and improve commit messages alongside the changes.
- Update durable docs as you go. Capture lessons future maintainers need. Verify public examples against actual code. Follow `.zoo/docs.md`.
- After each subtask with multiple commits, automatically reshape them for easy review.
- Before push, with user approval, squash all changes into a single commit or patchset best for OTHERS to review.

Final closeout when all done and no pending suggestions:

- Re-read linked ticket, update report/spec, zoo-summarize-code for report, verify task fully complete, advisors if doubts. Follow `.zoo/task-finish.md` and `.zoo/closeout.md`.
- For UI changes, make both the developer report and the ticket update miniature illustrated user guides. Tell the UX story with inline screenshots cropped to the relevant UI. Place each where it helps explain the feature or action. Caption unless obvious.
- Follow `references/ticket-update.md`. Collaborate with all advisors to perfect the ticket update. Ask them to read it as the intended audience, challenge its structure and rewrite freely. Review the finished draft together. Follow `.zoo/ticket-update.md`.
- Zoo rebase. Clean up any worktrees created for subagents.
- In your final chat report, help the user decide whether to ship or ask for changes after one skim or listen. Lead with the result, current status and anything that needs their attention. Explain what changed, how it works, how well it works and how safe it is to ship. Flag plan and code surprises, high-stakes changes and calls you made without the user. Include the proposed ticket update, usually last. Link the ticket, spec and files you mention.
- Then, finally, zoo squash (show proposal and await approval).

In Epic Mode, write and run multiple Zoo specs in parallel in one user-facing thread. Use Epic Mode when the user asks. Suggest it when the project is too large to review in one plan or covers loosely related tickets or features that would be easier to review in separate plans. In Epic Mode, follow `references/epic.md`.

Postfix markers for calls/requests/code summaries in spec:

- (USER) comes directly from user
- (TICKET) comes directly from ticket
- (APPROVED) parts of spec that user directly approved
- (SURPRISE: <why>) genuinely controversial or unexpected for user who only knows USER requests, USER decisions and what they approved
- (HIGH-STAKES: <why>) risky or hard-to-reverse choice
- (REGRESSION: <why and who cares>) makes something worse that someone uses/cares about
- (BREAKING: <why and who cares>) breaks something that used to work and someone uses/cares about

Track machine-readable task status in `status` frontmatter key: investigating | investigation-done | awaiting-high-level-go-ahead | planning | awaiting-approval | executing | awaiting-decisions | final-review | paused | done. Update status on every change, esp when waiting for user input, so that external monitors can alert the user.
