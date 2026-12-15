---
name: zoo-push
description: Manually publish completed changes by reading repo push instructions, running Zoo Rebase first, and pushing or following repo PR/trunk workflow only when rebase says safe. Use only when explicitly asked to push, publish, open PR, or run Zoo Push.
---

Standalone: load overrides per Zoo. Follow `push.md` in `.zoo/` and `~/.zoo/` if present.

Standalone chat at boundaries (actual spec path): `Zoo push start (.spec/example.md)`, then `Zoo push finished (.spec/example.md)` or `Zoo push failed (.spec/example.md): <reason>`. Standalone without a spec: `(no spec)`.

Only when user explicitly asks to push/publish.

Whenever you need user input or approval, ALWAYS use the host’s Ask User tool. Show context and proposals in chat first. Ask in chat only if the tool is unavailable.

Keep Git housekeeping out of the spec.

1. If the spec or commit history suggests unfinished squash work, ask whether to squash first or push as-is. Neither 🚧 alone nor a missing squash receipt proves work is unfinished.
2. Run zoo-rebase inline with parent `push` (chat: `Zoo push rebase start (.spec/example.md)`, then `Zoo push rebase finished (.spec/example.md)`). Bail and follow zoo-rebase routing if outcome is Unsafe (an active `.spec/` intentionally left uncommitted on user-approved push-as-is does not block); continue if OK.
3. Push.
4. If remote moved, repeat zoo-rebase and retry until published or unsafe.
5. Report command, remote branch, PR URL if applicable, final git status, result - Pushed / Opened PR / Unsafe to push / Failed.
6. After a successful push, check each linked ticket. Skip updates already posted, even if shortened or reworded.
7. For each missing update, check the draft against the actual push and deployment status. Check that you can share the screenshots. Show or link the draft in chat. Request permission to post via Ask User.
8. Post only with explicit approval. Embed screenshots the readers can access. Verify the comment and link it to the user.
