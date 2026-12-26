---
name: zoo-squash
description: Turn unpushed commits into clean, readable history. Reshape automatically at Zoo closeout. Ask for approval on standalone runs.
---

Standalone: load overrides per Zoo.

Standalone chat at boundaries (actual spec path): `Zoo squash start (.spec/example.md)`, then `Zoo squash finished (.spec/example.md)` or `Zoo squash failed (.spec/example.md): <reason>`. Standalone without a spec: `(no spec)`.

At Zoo closeout, reshape automatically before reporting. Proceed only after a successful rebase or when the repo skips rebase and the base is clear. Skip the proposal and approval prompt. Include only the selected tasks’ commits and any specs intended for Git. Preserve other uncommitted work.

Inspect unpushed commits and relevant uncommitted files. Exclude specs and screenshots unless the user or repo instructions say to commit them. Follow the repo’s commit skill if any. Work with advisors on grouping, subjects and bodies before proposing or rewriting.

On standalone runs, show the proposal in chat and wait for approval before rewriting. Use the host’s Ask User tool for approval or adjustments. Ask in chat only if the tool is unavailable. Show:
- Original commits with verbatim subjects linked per `zoo-present-commits`.
- Proposed commits with exact subjects, mapping original commits and uncommitted files to each. Flag an empty final commit.

Never rewrite pushed or shared commits. Rely on the reflog for recovery. Don’t create backup branches or tags.

Reshape only the selected tasks. Preserve unrelated commits and the work brought in by merges, including conflict resolutions. When the history is tangled, investigate with advisors and choose the safest way to present the task as a coherent series. If ownership remains unclear or the choice affects other work, explain the tradeoff, recommend a path and ask before rewriting.

Record HEAD. Save all uncommitted work so you can restore it exactly, including untracked files and which edits were staged. Identify the changes to include and isolate the rest. If you can’t do this safely, stop and ask.

Once Zoo commit review starts, keep fixes to commits the user has already seen there separate so each fix has its own clickable diff. Until then, including during the report, fold fixes in as usual. Once the user finishes or skips review, automatically fold only those fixes into their original commits. Keep changes with a purpose of their own separate. Update affected messages and `Code summary`, verify the result as below and return it to the coordinator without posting.

Grouping rules:

Keep history linear and easy to read at two levels. Skip the WIP commits and you should see one commit per task, as if each task had been squashed into a single commit. The WIP commits show how the changes fit together and why each was needed.

Make each commit small enough to review in one sitting. Give it one purpose the reviewer can judge without reading ahead.

- Show the finished version of that change. If you’d answer a review objection with ‘a later commit fixes that,’ move the fix here. Fold in rework and edge cases except for fixes kept separate as described above.
- Keep independently reviewable changes separate, even in the same file or function. Split mixed commits by intent.
- Keep a helper with its first use unless it makes sense to review on its own. Put shared prerequisites first.
- If multiple totally separate tasks (unrelated user requests) are in the unpushed set, apply these rules to each task separately.
- Separate commits for:
  - fixing a bug that existed before the unpushed commits
  - non-trivial refactors
  - updates from external data sources
- Separate mechanical changes when a reviewer would struggle to spot and judge the behavior change in the combined diff. Put large moves, renames or formatting passes that obscure it into an earlier commit that preserves behavior. Keep small helper extractions with the code they clarify.
- Keep tests, docs, instructions, harness changes and other supporting files with the change they support. An API and its documentation belong in the same commit, however many guides you update. Split out supporting work only if it serves an unrelated purpose, introduces a substantial change of its own (such as a new shared test harness), or adds enough mechanical noise to obscure the behavior change. Keep generated files with their source change if separating them would break the commit.
- Put leftovers and any spec intended for Git in the final commit. Keep `Code summary` free of added commit IDs and commit links. Leave commit IDs in `Status` and `Log` as recorded.
- If the task has one reviewable change, make one final commit without a WIP marker. Otherwise make one WIP commit per reviewable change using the repo’s conventions. Follow those commits with a separate final commit, even if its diff is empty.
- Only the final commit resolves a ticket, and only if fully fixed.

Commit messages:

- **Explain the purpose of each WIP commit.** Give the reviewer enough context to judge this commit from its message and diff alone. Briefly explain what the task needed from this commit, what was missing or wrong before, how this change addresses it and why you chose this approach. Leave routine implementation details to the diff.
- **Explain the whole task in the final message.** Write the subject and body as if you’d squashed the entire task into one commit. Explain the problem, the overall solution and why you chose it. Skip the commit-by-commit recap.

If a task’s spec belongs in Git, stage it with that task’s final changes. Have `zoo-present-commits` prepare the presentation from that task’s earlier commits and the staged diff and exact message for its final commit. Fill in `Code summary`. Check that only the summary changed, then stage the spec again and commit. Check the committed diff and message against the presentation. Refresh any affected summaries before verification.

Verification:

- Verify that the diff from the old HEAD to the new HEAD matches exactly the uncommitted changes selected for inclusion plus deliberate spec updates. Restore unrelated work and verify its contents and staged state. Keep the saved work until verification succeeds. If the rewrite or verification fails, restore the original state without discarding anyone’s work and report what went wrong.
- Do NOT verify that interim commits build or work — best effort without verification.
- The final state must work. No need to retest if the final tree is unchanged.

After verification and restoration, reuse the presentations prepared for committed specs. Have `zoo-present-commits` cover all remaining selected commits from the finished history. Update local specs where present.

At closeout, return the full verified series and prepared entries to the coordinator without posting. On standalone runs, present the full series once in chat with linked subjects, complete messages and change outlines.

Keep Git housekeeping out of the spec.

If user asked to push, run zoo-push skill next; otherwise do NOT push.
