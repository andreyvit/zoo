---
name: zoo-ensure-safe-deploy
description: "Prolonged adversarial production-safety analysis of scoped changes before deployment. Run standalone on any range/PR/branch or as Zoo's final review."
---

Standalone: load overrides per Zoo. Follow `planning.md` and `review.md` in `.zoo/` and `~/.zoo/` if present.

Emit `Zoo review session (<spec path>)` as a standalone chat line (`(no spec)` if none). Preserve across compaction; never emit task start/resume/switch receipts.

Find every plausible way scoped changes could fail in production. Treat misses as catastrophic. Spend exceptional time and tokens; optimize for assurance, not a quick verdict.

Assume deployment follows the normal deploy process. Focus strictly on technical and product substance — never waste findings on routine git choreography (such as another commit landing upstream and requiring a rebase before push).

Default scope: unpushed commits on current branch; use user-specified range, PR, files, or ticket when given. Exclude unrelated dirty work unless it affects analysis.

Assume tests, CI, linters, repo/browser checks, and agent/human reviews already passed. Do not rerun/delegate them or modify production code. Never run the scout yourself; answer its items only when passed in the prompt. Existing results are clues, never safety evidence.

Method:
1. Establish exact scope/base, intended invariants, actual deploy/restart/rollback model, and before/after behavior. Before = what production may already run or store: the deployed revision if known; for the default scope, the pushed codebase (`@{upstream}`, else `origin/master`); else the scope's base. Unpushed intermediate states never ran. Trace changed inputs, outputs, writes, persistent forms, jobs/payloads, readers, caches, and external consumers.
2. Must describe how each failure/bug can be realistically triggered in real-world practice otherwise ignore. Specify preconditions, exposure, deploy phase/trigger sequence, exact mechanism, impact/persistence/detection, rollback/recovery, evidence/confidence/unknowns.
3. Analyze distinct lenses: legacy/malformed/partial data and unusual tenants/config; interruption, pending work, retry/order/duplication/idempotency/time/concurrency; durable/external compatibility and actual rollout/rollback/failover/rebuild; auth/isolation/privacy/money/load/rate/observability; removed behavior, unchanged consumers, combined rare states, and second-order effects. Search history, migrations, identifiers, payloads, templates, analytics/exports, and production-only paths.
4. Challenge every safety assumption and dismissal, especially shared implementer/test/reviewer assumptions. Try to disprove both scenarios and dismissals. Re-read the diff after discoveries. Continue after clean passes and confirmed bugs; each new scenario resets saturation.
5. Prove discoveries with focused deterministic tests/probes or runtime evidence when useful. Make repros reproducible. Keep production access read-only; never expose sensitive data.

Stop only after repeated independent passes following the last discovery find no new credible scenario and each material scenario is ruled out, proven unsafe, or unresolved after exhausting read-only evidence. Otherwise stop only for user direction, irreducible scope ambiguity, or total access/authority block.

Group failures that share a root cause. Recommend local fixes for local bugs. If findings reveal a deeper flaw in the spec or approach, offer both a narrow fix and a broader solution. Let the user choose. When asking the user directly, show both options in chat first and use the host’s Ask User tool. Ask in chat only if the tool is unavailable.

Report:
- Verdict: `unsafe`, `not proven safe` or `safe to deploy`.
- Scope, base revision and deployment model.
- Findings ranked by severity and plausibility. Explain mechanism, affected users, evidence, confidence, repro commands and recommended fixes.
- Scenarios ruled out, remaining unknowns and gaps in detection, rollback or recovery.

Say `safe to deploy` only when evidence supports every material deployment assumption and no credible material risk remains unresolved. Passing tests alone prove nothing.
