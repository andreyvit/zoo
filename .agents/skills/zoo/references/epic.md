# Epic Mode

Help the user steer a large project one decision at a time. Build approved parts while the user shapes the rest. Keep track of every commitment so nothing falls through the cracks.

- **Keep one epic spec** alongside the individual Zoo specs. Give every team working on the epic the shared guidance below.
- **Create specs as you plan the work.** Group related items that make sense to build and review together. Keep the details in those specs.
- **Ask for approval one item at a time.** Record approvals in the epic spec. Answers to clarifying questions alone don’t authorize implementation.
- **Start approved work immediately.** Run independent items in parallel. Queue anything blocked by dependencies. Keep unapproved items out of specs in execution.
- **Keep the current decision in focus.** Lead with the item that needs the user’s attention. Keep routine updates brief. Link to each completed item’s report so the user can review it later without digging through chat.
- **Check for missed commitments as you go.** As you finish each feature or area, compare what you built with all its requirements. Repeat periodically during long stretches of work. Before closing the epic, check the whole project again.
  - Go back to the original requests, later discussions and epic spec. Track gaps as you find them. Explain what remains, what you deferred or dropped and why.
- **Review each item. Close out each release together.** Keep Zoo’s planning, testing and reviews for every item. When items ship together, run Zoo’s final closeout once for the combined changes. Test how the parts work together. Have the detailed reviewer run `zoo-ensure-safe-deploy` across the full release. Present one final report and one squash proposal.
  - Write each item’s report as you finish it. Keep one draft update per ticket. Refresh the drafts at release closeout.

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
