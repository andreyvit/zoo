# Epic Mode

Run the whole epic as one panel. Executors work on subtasks across Zoo specs in parallel. The coordinator keeps one queue of discussion items across all specs and presents them one at a time in the main chat. Build approved parts while the user shapes the rest. Keep track of every commitment so nothing falls through the cracks.

- **Keep one epic spec** alongside the individual Zoo specs. Share the epic’s guidance with every agent working on it.
- **Research and plan independent items in parallel from the start.** Keep upcoming recommendations ready while the user decides and approved work runs.
- **Create specs as you plan the work.** Group related items that make sense to build and review together. Keep the details in those specs.
- **Ask for approval one item at a time.** Record approvals in the epic spec. Answers to clarifying questions alone don’t authorize implementation.
- **Start approved work immediately.** Run independent items in parallel. Queue anything blocked by dependencies. Keep unapproved items out of specs in execution.
- **Keep the current decision in focus.** Lead with the item that needs the user’s attention. Keep routine updates brief.
- **Check for missed commitments as you go.** As you finish each feature or area, compare what you built with all its requirements. Repeat periodically during long stretches of work. Before closing the epic, check the whole project again.
  - Go back to the original requests, later discussions and epic spec. Track gaps as you find them. Explain what remains, what you deferred or dropped and why.
- **Close out each spec as it finishes.** Keep Zoo’s planning, testing and reviews for every item. Delegate Zoo closeout for that spec in the background while work continues on the others. Squash only that spec’s commits. Coordinate Git operations to protect concurrent work. Keep one draft update per ticket.
- **Queue the finished spec’s final report.** When it’s the spec’s turn in the main chat, name it, follow Zoo’s human review order and save the ticket draft for last, after commit review. Link the report from the epic spec.
- **Verify combined releases together.** Test how the parts work together. Have the detailed reviewer run `zoo-ensure-safe-deploy` across the release. Keep already reviewed series intact. Report integration results, refresh affected ticket drafts and present only new or changed commits.

## Epic spec template

```markdown
# <Epic title>

## Goal and scope
<What the user wants, why it matters, what counts as done and what’s out of scope.>

## Shared approach and decisions
<How the parts fit together. Record guidance, constraints and decisions that affect several items. Explain why. Link to the individual specs for details.>

## Items
<Give each item a stable number. Say what it delivers, what it depends on and where it stands. Link tickets and specs as they appear. Keep deferred work visible.>

## Open decisions
<What still needs a decision, what it affects and your recommendation. Put the next decision first.>
```
