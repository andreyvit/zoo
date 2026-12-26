# Commit review

After the final report, use Ask User to offer **Start review** or **Skip review**. Wait for the user’s choice. No commit review action authorizes a push.

- Offer or resume review only once `zoo-squash` has covered the current series and every entry is checked and ready to post. Rerun it for new or changed commits or if unsure. For ID changes or folded spec acknowledgments alone, just refresh affected entries.
- The coordinator presents each prepared commit in order as one Panel discussion item. Show its position (e.g. **Commit 2 of 7**) and full entry in chat. Link the subject to the current diff per `zoo-present-commits`.
- Keep the entry out of the question. Offer **Next** as the only button. On the last commit, offer **Finish review** instead. Wait for the user. Let them pause or skip the rest.
- For a question alone, answer it and offer the same button again. Route changes through `zoo-revision` and advance immediately unless the user wants an immediate fix or the change invalidates later commits.
- If the report prompts changes to the series, finish the revisions and refresh the report before offering review again. After revisions, show only what changed since the user’s last look. For each fix kept separate by `zoo-squash`, show its own diff stats and clickable diff. Show new work in full and resume where the user left off. Skip reviewed commits if only their IDs or spec acknowledgments changed.

Once the user finishes or skips review of the fixes, have `zoo-squash` fold them into their original commits, verify the result and refresh the `Code summary`. Don’t repeat review just because history changed.

After commit review and any revisions are settled, return to Zoo’s **Ticket update** step.
