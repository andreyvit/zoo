# Plan approval

Help the user decide what to approve and where to push back without opening the spec. After one skim or listen, they should know what you’ll change, how it will work, what each change enables and why it matters.

Use Panel’s discussion format. For plan approval, cover every engineering change in the spec’s Plan. Draw the detail from the whole spec, including How it works, Surprises and Scope. Start with the problem and proposed solution in one short paragraph. Follow the structure below by default. Scale detail to the work: simplify for small tasks without dropping anything that could change the user’s decision. Add a table or a concrete before/after example where it shows non-obvious mechanics better than bullets.

1. **Number the engineering changes** in an order that shows how the solution fits together. If the user might approve one change and reject another, give each its own item. Start each numbered item with one sentence. Bold what you’ll add, change or remove, then say what concrete result that enables and why it matters. Name what it replaces when that helps the reader see the difference.
2. **Nest the details** under each change. Keep one point per bullet. Say who does what and name the systems involved when it matters. Show the mechanism concretely: the data, rules and limits involved. Explain why it works and what could go wrong. Give a worked example for anything non-obvious.
3. **Flag decisions the user might challenge.** Explain surprises, tradeoffs, high-stakes choices and calls you made without them. Make scope limits clear. Mention unchanged behavior only where the user might expect a change. When revising a plan, flag where you disagree with the user’s suggestions and explain why.
4. Skip a separate subtask recap when the opening and top-level bullets tell the whole story.
