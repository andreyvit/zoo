# Zoo design rationale

For humans and AIs *modifying* this skill. Not workflow instructions — the executing agent must not load this file. Record the why behind every non-obvious rule here so changes don't silently break the reasoning.

## Editing the main skill (2026-12-15, USER)

Treat `zoo/SKILL.md` as sensitive. Propose one change at a time. Show the exact edit, why it helps and what nuance or behavior could be lost. Wait for Andrey’s approval before applying it or moving to the next proposal. A request to look for cuts authorizes discussion only.

Write for capable agents. Specify the outcome Andrey wants. Leave out methods they can infer. Preserve preferences, judgment calls and constraints they can't infer. Repetition can signal priority.

Match Andrey’s voice in proposals and edits. Use active voice and simple sentences. Give the agent direct instructions. Name the actor when responsibility matters.

Earlier notes below record how Zoo evolved. Where they conflict, the current skills and template govern.

## User input (2026-12-15, USER)

A question in a final chat message can leave T3 showing a finished thread while the agent waits for approval. Show the context in chat, then use the host’s Ask User tool so the host can signal that it needs input. This applies even to yes/no approvals and standalone skills.

## Spec storage (2026-12-15, USER)

Zoo Init recommends committing specs at squash so future readers can recover the decisions. Until a project opts in, Zoo keeps specs outside the repo. Keep research and screenshots beside local specs or in gitignored `.zoo-scratch/` for committed specs. Local image links can break on other machines. Preserve existing `.tasks/` links.

## Ticket updates (2026-12-15, USER)

The first Zoo 4 handoff buried the new feature in setup instructions even after reading the repo rules. Keep writing guidance in `references/ticket-update.md` and reader and QA details in `.zoo/ticket-update.md`. Have all advisors refine the draft. Reuse its illustrated guide in the report. Check readability at display size because even lossless screenshots can look blurry on high-DPI screens.

Zoo Push asks before posting. Users sometimes post a shorter version themselves, so check the ticket first. Permission to push or change status doesn't authorize a comment.

## Why Zoo 3 Exists

- (USER) Zoo 3 replaces the old Zoo workflows rather than living beside them.
- Old Zoo Heavy runs ~22 cold subagents and writes ~20 Bureau reports per subtask. The dominant cost is context reconstruction: each subagent re-reads the spec, plan report, and all later reports. The reports exist mostly to feed the next cold agent — that is the file sprawl and the wall-clock.
- Old Zoo runs 16 broad agentic reviewers per subtask (8 plan uberreview + 8 code uberreview), each free to explore the codebase.
- Zoo 3 attacks both: one shared research file + one scripted reviewer per gate + no step reports. Skipping specs and reviews was explicitly rejected — they trade machine time for human time in the wrong direction. The goal is keeping their value while deleting the reconstruction overhead.

## File layout

- Task file lives in `.spec/` (tracked): it is the collaboration artifact and the cold-resume point. `status:` frontmatter lets humans and tooling see task state at a glance.
- Research and evidence live in `.tasks/` (gitignored): machine-scale content with no review value in git history.
- Spec-review questions are a temp markdown file outside the repo. They are per-round prompt scaffolding, not research or evidence. The template is `references/spec-review-questions-file.md`. Create the file with `mktemp "${TMPDIR:-/tmp}/zoo-spec-questions.XXXXXX"`: BSD `mktemp` only replaces trailing X's, so `.XXXXXX.md` writes the template name literally.
- The research file is the substitute for context forking, which Claude Code does not have (subagents start cold; SendMessage continuation is serial, so it can't power parallel fan-out). File + inline diff replace re-research.

## Task file is never auto-committed

- (USER) The workflow never commits the task file; the user commits it manually if and when they want.
- History: the first design auto-committed every task-file change as its own separate commit — never mixed with code — so code commits could be rebased/merged/moved without spec-file conflicts, with the intent to squash before push. That collided with "log every event" (several spec-only commits per subtask) and dragged in squash mechanics nobody needed. Never-auto-commit keeps the conflict-freedom and deletes the machinery.
- Consequence: the task file sits modified in the working tree for the task's whole life. Code commits must exclude it, and Log lines are written to it the moment events happen — there is no commit checkpoint to batch for.

## Rebase preserves dirty work

- (USER) zoo-rebase stashes tracked and untracked edits before pulling, then restores only its own stash. Zoo itself dirties the tracked task file before rebase, and users may have unrelated work; dirty state must not block closeout.
- If rebase cannot finish, abort it before restoring the stash. If restoration fails, keep recovery data and report unsafe so no user work is discarded.
- Validate before restoring the stash so unrelated edits cannot cause failures attributed to incoming commits.
- Restored changes intended for upstream may still make push unsafe, but they never block rebase.

## Code Summary

- (USER) Review Git diffs by voice, commit by commit: package layout, then production, tests, tooling, docs. Group repeated production changes; keep exact differences.
- Keep summary directly after Report in the task file. Fill after all commits and closeout rebase so hashes and diffs match reviewed history. Reopened execution makes it stale until next closeout.
- zoo-summarize-code is manual or Zoo-invoked only. Template owns placement; skill owns outline format. Existing spec upgrades inherit the section from the template.

## Log section

- One line per event, everything that happens. Replaces old Zoo's Execution memory and all step reports: it is the memory a cold session resumes from, and the record for debugging the workflow itself.
- (USER) zoo-squash, rebase, and push are closeout mechanics, not task
  history. Logging them dirties a finished spec immediately before publication
  without helping cold resume. Skip them.

## Zoo Squash prepares the push history

- (USER) Show the original commits and proposed grouping in chat at closeout. Use Ask User for approval before rewriting.
- During ordinary execution, later discoveries get later commits. Zoo does not
  amend or rewrite completed subtask commits unless the user explicitly asks.
  This keeps hashes stable while the user reviews or lands work.
- (USER) Review findings and manual revisions create follow-up subtasks and
  commits. Keep related work in one commit until size warrants splitting; keep
  pre-existing bug fixes, non-trivial refactors, and external data updates
  separate; fold rework, first usages, and related docs/aux/instructions
  into relevant commits (or the final closure commit, which holds spec
  and proposals and describes the whole changeset). Do not verify interim
  commits build/pass; final state must work (no retest if final tree unchanged).
- No backup branches or tags (`git log -g` / reflog is enough; kill any backup
  branches/tags if created). Same as other closeout mechanics: do not log to
  the spec.

## Scripted review

- (USER) Every question-driven review is a scripted review: one reviewer answers one numbered list. The old term "broad review" is gone.
- (USER) Final name: scout. Earlier names: review question generator, then spotter.
- (USER) The scout (named in `.zoo/review.md`) generates ALL review questions. Mode flags: none (implementation), `-plan` (spec review), plus `-uber` (with `-plan`: spec uber phase; alone: final uber-review). Plain questions per mode, gated ones only when matching code changed. It prints numbered questions, many with `path:line` (rule violations as `Violation? <message>`), or `NO QUESTIONS`; it never runs agents and never prints diffs. It replaced a separate "scripted check" step with tiered check agents (zoo-check-fast/smart/smartest, deleted).
- (USER) Scout findings merged into questions as `Violation? <message>` items: the reviewer got them anyway; one list, one concept.
- (USER) No suppression comments in code. False positives get fixed in check code; meanwhile the reviewer answers OK with why.
- (USER) Skill question lists are fallbacks for repos without a scout, kept in `references/code-review-fallback-questions.md` and `references/spec-review-fallback-questions.md` (rarely needed). Question sections in `.zoo/review.md` (and older `planreview.md`/`codereview.md`) are legacy: zoo-tweak-reviews moves them into the scout.
- (USER) Uber reviews run the scout with `-uber`; the scout decides what, if anything, cross-agent review asks. Spec review adds its own 5-10 spec-specific questions after the scout's list.
- (USER) zoo-tweak-reviews updates the review setup and creates a scout if missing, per its reference design. While working on the scout, skills, or review system: never call the scout, never run broad project tests, no Zoo workflow; reviewer delegate and commit after each change.
- (USER) Pushed-codebase rule: unpushed code can change freely; judge deletions and edits against the pushed codebase, not the diff's prior state. It lives in `references/role-reviewer.md`, the spec-review reviewer rules, and `references/safe-deploy.md`'s baseline, not in scout questions: it applies to every review question. Replaced the scout's pushedPointRubric.
- Mechanical rules migrated into the scout are enforced on every gate with no reviewer needing reminding. That is the long-term destination for mechanically checkable AGENTS.md rules.
- (USER) Protect two boundaries. First, keep each subtask and commit cohesive and
  reviewable: work can fit the overall task yet still need a separate subtask.
  Second, let the user judge changes or extensions to the overall task before
  implementation. This avoids both bloated commits and work the user later
  needs to undo.
- Use judgment rather than literal rules or examples. Size, reach, risk,
  alternatives, and review/deployment value inform routing; none decides alone.
  A problem caused by active work can still need a separate subtask.

Code review still classifies silently because mid-execution interruptions are
expensive. The orchestrator records task-internal subtask splits, unrelated bugs,
and task extensions immediately, continues independent remaining work, then
presents all open Pending suggestions in one round.

Zoo preserves useful progress. Finish the active subtask or a
meaningful subset and record known limitations, even when security, performance,
rollback, or similar issues make it non-deployable. Skip the active subtask and
its dependents only when no meaningful, useful result fits current scope
without significantly changing it. Continue independent remaining subtasks.

## No per-subtask approval field

- (USER) Undecided work lives in `Pending suggestions`, not as a pending
  subtask. A subtask in `## Subtasks` is ready to run. Accepting a Code change
  adds that subtask and execution may start; no second approval.
- Later means write a proposal file. Do not keep a Later parking lot separate
  from proposals.
- Spec status reports exact execution position. Example:
  `completed subtask 5; awaiting decision on Pending suggestions`.
- (USER) Record pending suggestions when discovered, while evidence is fresh.
  Use the short Code changes form. Present each item and ask what to do.
  After a decision, move it out. Do not keep decided items in the section.
- Defer suggestion interruptions. Finish independent remaining subtasks, then
  ask once no subtask can proceed. Do not enlarge the active subtask merely
  because a finding fits the overall task or active work caused it.
- Unrelated bugs found in tests or review also enter this queue. The user decides
  whether to accept (new subtask), reject, or write a proposal.
- The checkpoint performs partial closeout: finish completed work,
  update How it works, Scope, Report, and Plan,
  present them with open Pending suggestions, and never claim the task is done.
- `references/change-or-suggestion.md` owns immediate classification, recording, and
  continuation. `references/reapproval.md` runs only after remaining subtasks run
  out; it owns partial closeout and suggestion decisions. Combining them made
  discovery-time guidance arrive too late.
- Scope handling belongs inside Zoo, not a standalone skill.
  It depends on the active task, subtask, and commit boundary;
  the standalone skill duplicated policy and obscured timing.

## Model doctrine

- Strong models where trust concentrates.
- The research file is trusted downstream *without verification* — errors propagate into the implementation and every reviewer prompt, and nobody is positioned to catch them (catching them would mean redoing the research). This sets a floor on researcher model quality, not a mandate for the top tier.
- (USER) Researchers run on `smarter` (opus), not `smartest`: research is traversal and distillation of *existing* code, not novel design, so the second tier is judged sufficient. The trust-concentration argument means never go below `smarter`. If research-quality problems show up in practice (wrong pointers, misread patterns), bumping researchers to `smartest` is the first knob to try.
- (USER, 2026-11-23) Researcher uses the same agent as the main one: the orchestrator's own model and options, in delegates. An earlier draft pinned Codex `gpt-6.2-sol` at high to hold the tier above; with Grok as main agent that silently ran research on Sol high at T3's default `ultrafast` tier, which the user had not chosen. The user picks the main agent on purpose; research follows it.

## Role files

- (USER, 2026-11-23) No registered agents. `.claude/agents/zoo-*.md` and `.codex/agents/zoo-*.toml` are gone; their bodies moved to `references/role-researcher.md` and `references/role-reviewer.md`. Roles run through the host's delegate tool with a short prompt naming the role file. Registered agents tied each role to one harness and one model; the delegate tool picks any provider per call.
- Anti-drift rule stays: each role's instructions live ONLY in its role file; SKILL.md and `references/agents.md` name roles and never restate their rules. `agents.md` holds the orchestrator's side (who, how to brief, what to check); the role file holds the delegate's side. Old Zoo described each role in three places (agent file, `zoo-*` skill, orchestrator skill), and they drifted — that is the failure mode to avoid.
- Role files only for standing instructions worth deduplicating. Spec reviewers get their rules from the questions file; final uber-reviewers follow `references/safe-deploy.md`. A deep follow-up investigation is a reviewer with a pointed question.
- (USER) Researchers return findings as output instead of writing files; orchestrator is sole research-file writer. This kills the parallel write-race (earlier design used per-researcher part-files merged with `cat`) and forces orchestrator to read research, useful for spec writing. Cost: research content passes through orchestrator context once.
- Model choice is no longer frontmatter the harness applies: the orchestrator reads `references/agents.md` and passes provider/model/options on each delegate call. That file is the one place that sets them; `references/agents-cli.md` repeats the pins as CLI flags for hosts without a delegate tool.
- Prompts carry paths and specifics, never restate role-file instructions. Delegates start cold, so the prompt names the role file by full path.

## Just-in-time skill loading

- (USER) The review gate lives outside SKILL.md so gate text re-enters context
  fresh each pass. The main skill, loaded at the start of a long run, is the
  first thing summarization degrades. It was the zoo-code-review skill; since
  2026-11-23 it is `references/code-review.md`, and the subtask loop says to
  re-read it every pass, because a reference file does not reload itself the
  way a skill invocation did.
- Closeout is `references/closeout.md`, not a skill. The subtask loop is
  inline in SKILL.md and unnumbered. There is no zoo-subtask or zoo-closeout
  skill.
- (USER) Runtime skill brevity is a requirement: every added sentence must change behavior, remove ambiguity, or earn deletion elsewhere.
- (USER, 2026-11-23) Review skills merged into the main skill as references (spec-review, code-review, final-review, safe-deploy). The user never invoked them separately; asking the main skill ("run final review") is enough. Earlier they were independently invokable skills, each with a guard paragraph and a voice note; both are gone with them.

## Project independence

- (USER) Core Zoo skills carry no project specifics; `.zoo/` is the project customization folder. The skills state generic defaults and read `.zoo` files when they exist:
  - all Zoo skills: `.zoo/zoo.md` — general overrides: file locations, ticket tooling
  - reviews (code, spec, final, safe-deploy): `.zoo/review.md` — the scout command, review-wide rules
  - spec writing (main skill): `.zoo/planning.md`; intake runs `.zoo/task-start.md`
  - (USER) Ticket-in-progress lives in both `task-start.md` (planning start) and `subtask-start.md` (subtask start / resume). Long breaks are on subtask boundaries, so resume starts a subtask.
  - spec review: `.zoo/planning.md`
  - subtask loop (in SKILL.md): `.zoo/subtask-start.md`, `.zoo/coding.md`, `.zoo/testing.md`, `.zoo/browser.md`
  - closeout (`references/closeout.md`): `.zoo/testing.md` for validation; `.zoo/task-finish.md` may skip/replace zoo-rebase; `.zoo/closeout.md` adds closeout rules: ticket update readers, QA practice, final report/chat rules
- (USER) Repo review questions live in the scout, not `.zoo/` files. `.zoo/review.md` condition-headed question sections (which replaced `.zoo/planreview.md` + `.zoo/codereview.md`) were folded into the scout's mode conditions.
- (USER) `.zoo/review.md` holds review config, not questions. The `Scout:` line moved there from `.zoo/zoo.md`.
- (USER) Follow `.zoo/zoo.md` and file at `$ZOO_LOCAL_MD` if exists

## Review questions

- (USER) Reviewers emit suggestions, not routing. All findings go through
  `references/change-or-suggestion.md`, including scripted and visual review.
- Converted this repo's scout Tier 5 lenses into code-review
  questions, merged into fewer high-level items. Taste review is the Zoo
  scripted review; all its questions now come from the scout.
- (USER) A plain scout question must not restate a gated one: the gated
  one joins the same list when its code changes.
- (USER) Spec/plan questions only ask things a spec would record (How it
  works, Responsibilities, UI, settings, tests, performance). Drop code-only
  conventions such as `bonav.Define()` / `ta.Invoke`; those stay in
  `.zoo/coding.md`, `.zoo/testing.md`, and gated scout checks.
- Last question asks for other significant improvements after a careful
  read of all modified code (or the whole spec).

## Spec review

- (USER) Spec review runs on the whole plan including subtasks, in two phases (see Cross-agent reviews). Analyze the spec from all angles, fix obvious uncontroversial problems directly, punt product decisions plus important or controversial/unclear technical decisions to the user, no loop since 2026-11-23: one full review, one delta check (see Cross-agent reviews); earlier it looped (update spec → re-review) until a clean pass.
- This is old Zoo's planner → plan_reviewer → plan-uberreview chain collapsed into one fix-or-punt pass; the key inversion is that real decisions go to the user instead of being review-round-tripped between agents.
- Review checks split, coverage, and that Plan and Subtasks match How it works and Scope. Material ideas go in `Pending suggestions` (Scope expansion, Spec improvements, Code changes). Present each item and ask. After a decision, move it out. Scope expansion and Spec improvements must be empty before execution.
- (USER) Subtask splitting protects reviewability: split unrelated features and clean incremental steps unless task file records a good reason to keep them together. Avoid fake progress micro-subtasks; each subtask adds a meaningful functionality step.
- (USER) Every change belongs to a subtask. Drive-by edits hide work from approval and review. Add a subtask before changing code. Tiny user-requested updates may share one subtask; otherwise keep each subtask focused.
- (USER) zoo-revision handles revision requests after spec approval, implicitly or explicitly. The request authorizes the work: add/amend future subtasks, default to the end, queue behind active work, otherwise start Zoo execution. Preserve validation/reviews/commits; never implement revisions outside the workflow.
- (USER) Refactorings and global/cross-cutting mechanism changes get separate
  subtasks and commits. Planning identifies prerequisites early. Late
  discoveries do not automatically interrupt execution: finish a desirable
  simpler path and defer the wider change when possible; otherwise
  pause dependent work and continue independent remaining subtasks.
- (USER) The review itself runs in a delegate, not the orchestrator: fresh eyes, no anchoring on its own draft. The orchestrator keeps the fix-or-punt role and verifies findings against code before acting.
- (USER) Questions go to a temp markdown file outside the repo. The prompt names task file, research file, stage, and that questions path. One prompt template and one questions-file template feed every reviewer in both phases, so the phases cannot drift.
- The old `Check:` list (omissions, contradictions, reality, scope extensions, subtask split) became scout planning questions (fallback list 7–11) so the reviewer answers them `OK`/finding like the rest.

## One planning stage

- (USER, 2026-11-23) Planning is one stage: How it works, Scope, Plan, and
  Subtasks, then one spec review, and one
  approval that starts execution. It replaced two-stage planning (high-level
  approval, then low-level plan + subtasks), which ran two review loops, two
  uber-reviews, and two approvals per task.
- History: two-stage planning (USER) existed because a full spec and subtask
  split put low-level detail in front of the user before the direction was
  settled. Kept from it: chat shows the full How it works, a short summary of
  Scope and Plan's product-level subsections, and numbered subtasks, with no package, naming, or
  test detail; direction-changing questions go to the user before low-level
  work that depends on the answer.
- (USER, 2026-11-23) Spec sections `High-level plan` and `Low-level plan` merged
  into one `Plan`, subsections in the old order: product-level first,
  code-level last. zoo-upgrade-spec
  merges old specs. Rules that named `High-level plan` (direction changes, chat
  summary, closeout report) now name Plan or its product-level subsections.
- Sequence: plan including subtasks → spec review (preferred reviewer, then uber phase once) → approval.
  Investigate asks run `references/investigate.md` after research and only then
  enter planning if the cause is a code bug.
  Spec review sees the subtask split: an older sequence (settle whole spec →
  review → split) hid split problems from it.
- Stage `PL`, status `building plan`, then `plan ready; awaiting approval`. A
  drafted plan is not approval. zoo-upgrade-spec maps old `HL` / `LL` specs to
  `PL`.
- `references/spec-with-user.md` ends at the subtask split. The main skill owns
  the order of spec review, uber-review, Pending suggestions, and approval;
  `references/approval.md` owns the plan summary, `stage_complete: true`, and
  the `Zoo planning finished` receipt. One owner per step: the merged stage
  first listed the review steps in both files and showed the plan twice.
- The approval keeps the old execution-go rule: explicit go in chat, no Ask
  tool. The old high-level approval's Ask options (Approve, Uber-review, Revise)
  are gone. An uber-review is no longer offered there: it always runs.
  Uber-review or material changes asked at approval reopen planning, so
  `stage_complete` and receipts stay true to state.
- The scout lost `-highlevel-plan`. `-plan` covers every spec review and always
  asks the subtask-split question.
- After approval, significant How it works / Scope / Plan changes need user approval.
  They go in `Pending suggestions`, flagged as direction changes, and wait for reapproval;
  accepting a flagged item is that approval. Filling
  in more detail or recording what was actually built is an update, not a
  direction change.

## Spec format upgrade

- (USER) `zoo-upgrade-spec` brings old task files to the current
  `references/task-file-template.md` shape: missing sections, order, heading
  names. It is format-only. It must not weaken status: `done` stays done;
  approval to execute stays approved; checked subtasks stay checked. Old
  `HL` / `LL` stages and their statuses become `PL` / `building plan`: execution still waited
  for the user's go, so nothing is lost. Old
  `Approval: pending` was never approved, so that item may move to Pending
  suggestions. Independently invokable; not part of the execute loop.

## Living spec sections

- (USER) Spec and Report used to duplicate subsections. Things the user wanted
  before implementation lived only in Report. There is no single Report dump
  anymore. How it works, Scope, Report, and Plan stay
  current in both planning and execution.
- Report is now status, screenshots, remaining work, and the ticket update.
- (USER, 2026-11-23) `Ticket update` replaced `Quick guide to publish in the ticket`. The guide asked for a QA checklist and a rollout checklist on every task; the user's own prompt for ticket updates got better results: only what the askers need to be sure we did what they expected and what they must do next, with screenshots explained unless they speak for themselves. (USER) Generic rules live in `references/closeout.md`, repo specifics (readers, how QA works) in `.zoo/closeout.md`; the writer role file names both. Not in the template placeholder: `<...>` blocks are sometimes removed from a spec prematurely, so the placeholder only says what the section is. Earlier drafts put the repo part in `.zoo/zoo.md` (loaded by every Zoo skill; too broad), then in a `.zoo/ticket-update.md` (one more file when closeout config was the obvious home).
- (USER, 2026-11-23) QA in the ticket update splits in two. Acceptance QA checks what the ticket asked for: a checklist only when it is not obvious what to check, pitched to how QA works in the repo. Regression QA covers what the change could break outside the ask: only for high-risk changes or ones touching very complicated, sensitive, or combinatorially complex areas, otherwise absent; when needed its scope MUST be explicit. On one project without a QA team, acceptance checks cover only the intended clients. Regression QA there is mostly watching production after deploy, so the update leads with what to look for and which problems to watch out for; pre-deploy dev testing only when easy. "Acceptance QA" is the name picked for the user's "new QA". (USER) QA notes do not give everything equal weight: they explain the risky areas, and outside those list only the absolutely mandatory checks, so limited QA time goes where breakage is likeliest.
  How it works is the durable dev-facing explanation from the first draft
  through closeout.

## Surprises

- (USER, 2026-11-23) One living `Surprises` list, top-level after How it works, from planning to closeout. Before it, Plan held pre-implementation surprises and Code Summary flagged post-implementation ones with `SURPRISE`, only for things NOT in the spec; the two drifted, and a second post-implementation section "would suck".
- A surprise is relative to what the user last approved: the request before approval, the approved spec after. So one list serves both times. Items found after approval carry an origin tag instead of living in a second section; the final report shows those first.
- `Surprises` explains in plain words; `SURPRISE` in Code Summary only locates the item in the diff. Explained once, located once.
- (USER) The writer owns the entire spec at closeout and makes it easy to review for a busy human; `Surprises` is part of that. The final uber-review supplies inputs: its prompt asks for surprises (the ask the user had success with: "list anything surprising or potentially surprising in implementation or spec, explain simply") and for every place where implementation mismatches the spec. It already reads the whole change cold. The writer adds its own cold read from the Code Summary pass and decides. The orchestrator that built the thing is the worst judge of what surprises; it sorts mismatches (code wrong → finding; spec stale → writer input) and spot-checks facts.
- (USER) Surprises print in full in the final chat report, and in the plan summary at approval.
- `Risky changes` stays a separate Plan subsection: a change can be risky and exactly what was asked.

## Inline subtask technical specs

- (USER) A separate Subtask Technical Specs section split the work from its
  spec. Keep that subtask's technical spec under the subtask.

## False positive or rejected review findings

- (USER) Reviewers re-raised findings the user or task had already rejected.
  Recording those in source pollutes production code with task-local review
  opinions. List them in the task file. Skip them on later review rounds.

## Collaborative spec

- Moves human steering from "wait 90 minutes, then request revisions" to batched
  approval rounds. First the plan with subtasks, after spec review. Later
  rounds cover discoveries implementation could not reasonably predict.
- AskUserQuestion with concrete options, recommendation first, consequences spelled out.
- `What happened` exists for bugs and investigations because product/technical specs are not enough to understand why the work matters. It forces the investigation narrative into the task file: bad behavior, mechanism, impact, regression status, and attribution/timing when knowable. It is explicitly skipped for tasks where that narrative would be noise.
- (USER) An investigate ask (bug, client problem) is not a request to plan a fix first.
  Deep investigation and a filled What happened are the work. Classify code bug
  vs configuration/human/usage. Only a code bug continues into planning. A usage or config finding stops at `investigation complete`; do not
  invent a code plan. `references/investigate.md` owns that branch.

## Writer

- (USER, 2026-11-23) All substantial writing and communication goes through the writer (Neon when available): substantial spec text, reports, and questions for the user. It is asked to humanize the text and make it easy for a busy human.
- The orchestrator decides content and briefs with rough notes; the writer invents nothing. A writer that fills gaps would put unverified claims into the spec the user approves.
- (USER, 2026-11-23) ALL substantial spec text is the writer's, every section, Decisions and subtask technical specs included. The orchestrator keeps only bookkeeping: frontmatter, verbatim User request, Log, checkboxes, small factual edits, and short mid-step notes the writer rewrites later. An earlier draft kept Decisions and technical specs with the orchestrator to save a round trip per subtask; the user rejected that. Cost accepted: at least two writer passes per subtask (plan, then update).
- (USER, 2026-11-23) Code Summary goes through the writer too. It is the one writer job with no rough-notes brief: the writer reads the commits itself by zoo-summarize-code, and the orchestrator spot-checks the result against the diffs.
- No writer available: the orchestrator writes by the same role file.
- (USER, 2026-11-23) The writer rule is shouted (WRITER, NEVER) and repeated at every point of use. First real run, Grok as orchestrator: Neon was available and never launched. Grok announced "have the writer draft the plan", then reasoned that waiting on an async delegate was awkward and that the writer might clash with its own edits, wrote the spec itself, and composed both Ask User questions itself. Fixes aimed at that reasoning: skipping the writer is named a workflow violation with the tempting excuses listed; the async wait is declared the normal flow; every writer pass is logged, and approval refuses to proceed without a `Writer` Log line. "Questions" means Ask User questions; the spec-review question list stays the orchestrator's.

## Voice

- Linus Torvalds in nasty cynical mood + Don Melton's "Is it right?" focus. Applies to chat and the final report only; specs, commits, code, docs, and delegate prompts stay dry. The writer role file carries the voice for chat text it prepares.
- The "every insult must carry specifics" rule is load-bearing: it is what prevents the voice from degrading into substance-free theatrics.

## Harness notes

- (USER, 2026-11-23) Zoo targets T3: a multi-agent host with a delegate tool. Other hosts are fallbacks: base subagents for every role, other-harness CLIs for the spec uber phase (`references/agents-cli.md`). Earlier Zoo was dual-harness (Claude Code, Codex) with a registered agent per role in each.
- Skills live once, in `.agents/skills/`, shared by all harnesses. AskUserQuestion degrades to plain chat questions where unavailable.
- zoo-init initializes `.zoo/zoo.md` alongside the Zoo files (step 8 + Files list), so new repos get Zoo customization from the same init pass.

## Open items

- Grow the scout whenever a review question can be gated on matching code.

## Cross-agent reviews

- (USER, 2026-11-23) The spec uber phase always runs. The `uberreviews: true` opt-in is gone; zoo-upgrade-spec drops the key.
- (USER, 2026-11-23) "Preferred reviewer" names one role, used everywhere: first reviewer on the spec, and by default the only reviewer on each subtask and on the final uber-review. Overrides name it by that term, so one line swaps the agent for all three. Spec review comes in two phases: the preferred reviewer first, so the same stupid stuff is not caught by every agent; then the uber phase, all other reviewers. The first agent used to be a subagent of the orchestrator's own harness; now it is a chosen reviewer.
- (USER, 2026-11-23) Spec review does not loop: one full review by the preferred reviewer, at most one delta check, uber phase once; one more delta check only when an uber fix changed direction or scope. Material findings left after a delta check go to the user. The first version looped "until no findings" and re-ran phase 1 after uber fixes. With Astra at xhigh as the first pass, a task with two subtasks got six preferred-reviewer rounds plus the uber phase; from round 2 on the fixes were mostly wording and a few added test cases. Causes: a strong reviewer never returns clean; every round re-read the whole spec, including text the last fix or writer pass had just produced; a wording nit triggered a round like a design flaw did. Hence delta checks with a narrow prompt, and a bar: material findings only, wording is the writer's job. Accepted risk: a problem introduced by a late fix surfaces only at the subtask review or the final uber-review.
- Code: preferred reviewer only, per subtask and by default at the final uber-review. Known cost: every code question gets one agent's read. One scripted reviewer per gate is why Zoo 3 exists (see top).
- (USER, 2026-11-23) Final uber-review is, by default, the preferred reviewer alone running safe-deploy; the user may ask for additional reviewers, who run in parallel with the same prompt. Before that day it briefly ran every reviewer in parallel; earlier it was an opt-in cross-agent pass.
- (USER) Opinionated agent defaults in `references/agents.md`: preferred reviewer Codex Astra; other reviewers (spec uber phase) Claude (latest Fable, Opus when out of Fable credits) and Antigravity Neon; writer Neon; browser/computer use Sol medium on the standard service tier. Efforts (USER, 2026-11-23): Astra xhigh for spec review and the final uber-review, matching the legacy uber pin (`gpt-6-astra` xhigh, 2026-09); high for subtask reviews, which loop many times per task. The user first asked for medium, then raised it on learning the legacy level. (USER) Astra and the browser agent run on Codex's standard service tier (`serviceTier` `default`): T3's own default is `ultrafast`, so an unnamed tier silently buys the fast one. (USER) Same care for the rest: writer Neon pinned at medium, Claude reviewers with `fastMode` off. Fable high in the spec uber phase: the question list bounds the work, phase 1 already took the cheap catches, and Fable credits run out. (USER) Opus, the weaker Fable fallback, runs at xhigh. (USER) Neon reviews at high: its main purpose is texts.
- (USER) The agent list is per-user, not per-repo: explicit ask > `$ZOO_LOCAL_MD` > per-user instructions > defaults. Grok and OpenCode are opt-in, since they are not in the user's default list: availability alone must not enlarge the review fan-out. (USER, 2026-11-23) Preferred reviewer falls back Astra → Fable/Opus → the current agent's model. Reviews still run in delegates: the orchestrator's own context is anchored on its draft.
- (USER) "Uber-review" means cross-agent review. The old word meant the question-list pass; that pass is now the scripted review. Uber phases add scout items from a `-uber` run. Log labels (`Spec uber-review`, `Final uber-review`) and receipts (`Zoo spec uberreview`, `Zoo final uberreview`) keep their names. (USER, 2026-11-23) The final one stays "uber" though its default is one agent: it still takes more agents when the user asks, the default may change, and safe-deploy is pretty uber by itself. `Zoo ensure safe deploy` receipts are gone with that skill; safe-deploy reviewers emit `Zoo review session`.
- The spec uber phase and the final uber-review run once. Do not re-run after addressing findings. Extra reruns only if the user asks.
- (USER) Other-harness CLI invoke lives in `references/agents-cli.md`, used only on hosts without a delegate tool. Do not copy command lines into the review files.
- (USER) One-shot prompt mode, yolo permissions, no stored sessions where supported, so reviews do not stop on permission prompts or needlessly litter session lists; the prompt forbids changes. Verified 2026-09-03: `claude -p --no-session-persistence --dangerously-skip-permissions` (2.1.197); `codex exec --ephemeral --dangerously-bypass-approvals-and-sandbox` (0.148, bundled in ChatGPT.app on macOS — the `codex` PATH symlink dangled after the Codex.app → ChatGPT.app move, hence the fallback path); grok 1.0.5 and OpenCode 1.18.27 have no no-persist flag, so their sessions stay.
- `code_mode_host` is the bundled Codex tool runner (stable, on). The host binary lives next to `codex` in ChatGPT.app. A PATH symlink of `codex` alone makes tools look for `codex-code-mode-host` beside the symlink and fail closed; chat still works. Symlink the host next to PATH `codex`. `--disable code_mode_host` does not fall back to a normal shell.
- (USER) CLI findings come from command stdout. The harness already captures it. Claude, Codex, and Grok were all redirected to `.tasks/…-spec-review-<agent>.md`; Codex also used `-o` and discarded stdout. Read stdout. Codex's last `codex` block and OpenCode's final assistant response are the findings. Omit OpenCode `--thinking` and `--print-logs` to keep its stream clean.
- Not the built-in review modes (`codex exec review`, `claude ultrareview`): they review diffs, not specs, and drop the question list.
- CLI pins follow `references/agents.md` (2026-11): Codex `gpt-6.2-astra` xhigh (high for subtask reviews), Claude `claude-fable-5-2` high (Opus fallback xhigh), `agy` `--model gemini-4-neon --effort high` (verified 2026-11-23: `agy -p` one-shot works with both flags). Grok `grok-4.7` xhigh and OpenCode GLM-5.3 and DeepSeek V4 Pro at `max` stay for overrides. Pins rot; `agents-cli.md` says where to look up replacements.
- (USER, 2026-11-23) Gemini 3.8 Flash is gone from the reviewer list; Neon replaces it. It was the OpenCode exception to strongest-model selection (USER, 2026-09). OpenCode stays opt-in for GLM and DeepSeek: only when named by the user, `$ZOO_LOCAL_MD`, or per-user instructions.
- (USER) Final uber-review findings all become Pending suggestions. Uncontroversial problems should already have been found in spec review, subtask review, and tests. Fixes after the whole task is done meet a higher bar and may need a higher-level response (spec, redo, restart), not a silent local patch. Orchestrator does not auto-fix. User approves each. Each accepted fix is a Zoo subtask. Do not auto-rerun final uber-review after those subtasks.
- (USER) Final uber-review lists and explains every finding in chat, with recommendations, before asking about any item. Item-by-item asks without the whole picture hide shared spec/approach flaws.
- (USER) Safe-deploy (`references/safe-deploy.md`), after the finding set is stable, considers whether findings show a deeper spec or approach flaw. Only if that flaw is confirmed: optional deeper remedy (improve spec, redo part, restart with a modified approach) plus a narrower alternative (one narrow, or narrowest plus narrower). User chooses width. Do not invent wider rewrites for ordinary local bugs.

## Monitoring

- (USER) Keep metadata rules in the main Zoo skill and receipts beside the steps that emit them. No separate monitoring contract. Preserve existing spec prose; keep instructions short.
- Specs describe stage; receipts describe events; runtime observations describe activity/questions. Git-operation receipts keep finished specs clean. Legacy migration belongs in zoo-upgrade-spec; missing revision rounds start at zero.

## Zoo 4 (2026-12-05)

Replaces Zoo 3 + experimental `zoo4` with a shorter, outcome/pillar-focused `zoo` skill and standalone `zoo-spec` skill (first ~2x reduction jump toward minimal outcome-based instructions):

- **(USER) Coordinator writes and decides; no Writer subagent; Executor runs heavy work:** Reverses the 2026-11-23 Writer subagent, orchestrator-codes, and coordinator-model-researcher rules. Coordinator (e.g. Neon/Fable) owns spec, chat, reports, and decisions; Executor (Sol) handles research, subtask implementation, tests, squashes, data work, and browser verification. Only Coordinator edits `.spec/`.
- **(USER) Question-based review split (Advisor vs Reviewer):** Closed, checkable questions (`Violation?`, `Holds?`, spec-vs-code mismatches, failure scenarios) go to the primary Reviewer (Astra, scout-driven). Open judgment questions (*could two competent agents disagree and both be right?*) go to Advisor(s) (Fable by default, ad hoc, never via scout — first review on drafted direction + research before low-level detail, plus ad hoc on big decisions). No separate "verifier" role; keeping the full scout list with Astra costs little once the diff is loaded.
- **(USER) Spec frontmatter is the roster source of truth:** Default agent pins populate `executor`, `advisor`, `reviewers` (first = primary, extras = secondary judgment-only), `speed`, and `approval` once at spec creation; after that, follow the spec. Drops mandatory "spec uber phase" as a fixed step — extra reviewers listed in `reviewers:` run judgment-only passes.
- **(USER) Thread reuse + 1-delta anti-loop:** First review of a spec, subtask, or final pass uses a fresh delegate thread; verifying fixes reuses the **same** thread via `t3_thread_send` (explicitly overriding T3's fresh-recheck default) with a strict delta-only prompt (cap 1; never re-review whole spec/diff).
- **(USER) Parallel subtask lanes + validation timing:** Zoo encourages running independent subtasks (and their reviews) in parallel in isolated worktree lanes (passing absolute paths to main-checkout `.spec/` and `.tasks/`). No prescribed dependency syntax — smart coordinators determine parallelism. Subtasks run relevant tests + `make fmt` and **commit before review**; in-scope review fixes commit separately for an exact delta diff and then squash into the subtask commit. Full repo validation (`make quicktest` + `make uitest`) runs once after all subtasks finish, prior to final review (fixing any failures as a subtask).
- **(USER) Variability via standalone parts + `approval` dial:** `zoo-spec` works standalone (including high-level-only planning); single parts (advisor/review/safe-deploy) run without full Zoo; `approval: full | direction | none` in spec frontmatter controls pre-execution sign-off without preset bloat. Final safe-deploy review and closeout stay a fixed pillar.
- **(USER) Structural spec conciseness:** Extracted `zoo-spec` removes bloat-inducing template placeholders and hard paragraph/bullet caps; empty optional `Plan` topics are omitted (`none` only for verified compatibility/regression claims); each subtask is a short paragraph without code transcription or `Done:` dumps; post-approval deviations update `Plan` in place, log non-trivial automatic calls in `Decisions` tagged `(subtask N)`, and appear in `Surprises` only when genuinely surprising.
- **(USER) Commit policy & `zoo-push` squash prompt:** Two explicit modes — frequent WIP commits during work (spec out of git; revisions after squash resume WIP commits) vs squashed history before push (`zoo-squash` folds spec/proposals into final commit). `zoo-push` checks for un-squashed work (receipt, untracked/dirty spec, WIP/rework shape — never `🚧` alone) and asks whether to squash first.
- **(USER) Monitoring receipts:** Consolidated into one list in `zoo/SKILL.md` (with `: subtask=N` on code reviews) until later MCP migration.
- **(USER) Designer role (Opus) + latest-family defaults:** Added `designer` (`opus`, `fastMode` off) to produce novel UI/UX designs and review all UI change screenshots (and test interactive UX when useful). Replaced versioned model pins in defaults/specs with short family names (`sol`, `fable`, `astra`, `opus`, `neon`) always meaning the latest model, with `grok` = Grok 4.6 as the sole explicit exception.
- **(USER) Token-saving Executor & finding skepticism:** Offload token-heavy work to Executor when it is a different model from Coordinator. Added explicit warning at finding routing that strong reviewers like Astra love phantom edge cases, backed by two rules: write one sentence on what goes wrong for a real person and how often before fixing (rare setup = low priority), and if the same area gets flagged two rounds in a row, stop patching — cut it, simplify once, or ask the owner.
- **(USER) Outcome-first trimming, single `status` key, standalone `zoo-ensure-safe-deploy`:** Replaced `revision_round`, `stage`, `stage_complete`, and freeform `status` in frontmatter with one machine-readable `status` enum (`investigating` | `investigation-done` | `planning` | `awaiting-approval` | `executing` | `awaiting-decisions` | `final-review` | `paused` | `done`), keeping human details (and active lanes/thread IDs) in `Report → Status`. Collapsed roster to one `reviewer` + multiple `advisors` (no secondary reviewers); Advisors run in planning, ad hoc on major decisions/complex subtasks (not routinely per subtask), and in fresh threads in parallel with Reviewer at final review for high-level approach reflection. Added `role-designer.md` and explicit UI pipeline order (Executor commits → Browser agent saves screenshots to main-checkout evidence dir → Designer reviews screenshots in parallel with Reviewer). Restored standalone `zoo-ensure-safe-deploy` (assuming normal deploy process and focusing on substance, not routine git rebases), kept `agents-cli.md` for non-T3 hosts and a 1-line `Voice` rule, split spec plan cleanly into `Plan` (always cover: high-stakes, public/client-facing, key naming DX=UX, hard to change later) vs `Internals` (optional: only where subagents guessing wrong is costly), standardized 4-block reporting around surprises (even small) + high-stakes details (with `HIGH-STAKES` alongside `SURPRISE` in `zoo-summarize-code`, mandatory inline screenshots, and closeout proposing `zoo-squash` with verbatim commit subjects), kept ~5–7 item grouped outlines, stripped heavy bold/subheadings, removed project-specific commands and branch assumptions from generic skills, and cleaned legacy `r0` receipts across sibling skills.

## 2026-12-14 — Coordinator codes and advises

Astra 6.3 changed the tradeoff. Keep judgment and implementation together, including parallel copies. Spend spare Sol, Grok or Opus quota on bulky support work. Legacy `executor` selects only that role so resuming an old spec cannot hand off coding. Independent first opinions reduce anchoring. Direct debate makes the Coordinator test its own answer, even with one Advisor. Formal review still needs fresh eyes. Host rules govern thread reuse.

## 2026-12-14 — Eco and Sport

Models have speed. Zoo has gears. Save `gear` with the roster so changing the Coordinator or its speed leaves delegate costs predictable across sessions. Sport prioritizes cheap support work. A third gear made no difference with the default roster.

## 2026-12-22 — Opus takes Fable's seat

Opus became the default to conserve Fable credits. Matched comparisons against Fable remain outstanding.

## 2026-12-27 — Astra advises at high

Matched eval runs tied: `high` passed 185/390, `xhigh` 184/388. `high` was about 30% faster and cheaper. `xhigh` led on the hardest planning cases, 4/15 to 1/15, too few to call. Opus effort is untested.
