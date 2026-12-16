---
name: zoo-present-commits
description: "Prepare full commit messages and concise change outlines from Git diffs for review by voice or skimming. Invoke only when requested manually or by Zoo workflow."
---

Help the user understand each commit in one skim or listen and decide where to inspect the diff.

Describe actual Git diffs, not plans or commit messages alone. Read surrounding code where needed. Explain changes; do not review, implement, commit, or rewrite history.

## Prepare the series

- Resolve commits from user request or active Zoo task. Exclude unrelated commits. If scope is unclear, ask the coordinator. On manual runs, use Ask User or ask in chat if unavailable.
- Read each current commit’s diff against its parent, oldest first. Flag uncommitted changes separately.
- When preparing a presentation for `zoo-squash`, return it without posting. For a pending final commit that includes the spec, use its staged diff and exact message. Reuse prepared entries when only commit IDs change. Refresh entries whose messages or diffs change.
- On manual runs, present the full series inline in chat.
- At Zoo closeout, the spec’s `Code summary` stays useful after history rewrites. It contains the same messages and change outlines as chat, with plain commit subjects and no added commit IDs or commit links. Preserve the original message text and other links. On manual runs, update the spec only on request.

## Commit format

Use the exact subject as the heading. In chat, link it to the current diff. Keep the hash in the URL only. Show the rest of the message below the heading.

In chat, put the current commit’s per-file diff stats in one code block after the full message, before the outline. No heading or totals. Show one file per line with lines added, lines removed and its path. Show both paths for renames and mark binary files.

Give each commit its own subsection. Show the message verbatim as native Markdown text. Undo hard wrapping within paragraphs. Preserve paragraphs, lists and trailers. Never put the message in a code block.

In T3 Code chat, use the project’s repository identity (which may point upstream of a fork) and the full commit SHA, even for local commits. For GitHub, use `[subject](https://github.com/OWNER/REPO/commit/FULL_SHA)` without a fragment. Escape Markdown as needed so the subject displays exactly. If you can’t resolve the repository, keep the subject plain and say why.

After the commit message and any diff stats, summarize the changes in one bullet list without a heading.

Start with production code. Describe each change to the running system. Group related changes into an outline:

- 1–7 items per list, at most 3 bullet levels. Group further to fit; retain meaningful differences.
- Make the top level tell the story of the diff. Start each main bullet with the change in plain English. Bold just the change. Say what it does in practice. Nest the code details under it, uses before declarations.
- Explain repeated patterns once; use “same for” / “similar but” with exact differences.
- Skip mundane details only when unsurprising and matching prevailing precedents.
- Name exact symbols, types, defaults, conditions, and behavior needed to review the change. Include removals. When behavior changes, say what the code did before and what it does now. Give the exact old and new values, conditions or calls where they matter for review.

Then give each non-production category (tooling, docs, tests, etc.) one bullet. Omit empty categories.

Finish with the **Packages** heading. List each package or directory as added, changed or removed, with one sentence describing the changes.

Use Zoo’s postfix markers. Explain surprises in the spec’s `Surprises` section.

Classify by actual use, not directory names; split mixed files across categories. Keep prose easy to hear: plain language, short clauses, explicit relationships, no tables or long code dumps.

See references/example.md for grouping and repetition style; adapt to the diff.
