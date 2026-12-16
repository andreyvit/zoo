# Ticket update

From the opening paragraph, the reader should understand who had what problem and how this change helps.

Write for busy product people. Help them understand what we delivered, judge whether it meets their needs and know what to do next.

Organize around the reader’s questions. Separate distinct subjects. Use short bold labels where helpful. Typical order:

- What changed? How does it work?
- Is it available yet?
- What do we need before we can use it?
- How do we set it up?
- Acceptance QA — does it work as requested?
- Regression QA — what works today that this release could break?

Explain concepts and non-obvious behavior before giving concrete examples. Keep explanations separate from instructions. Use short paragraphs. Number sequential steps. Use bullets for independent items.

- Make the ticket update self-contained, including the illustrated UX story for UI changes. Show it last in human review, after the user finishes or skips commit review.
- Make instructions actionable. Say who does what, where and why. When asking someone to check something, explain what to expect and what to do otherwise.
- Acceptance QA covers what the requester asked for. Include only non-obvious checks.
- Regression QA answers one question. What works today that this release could break? Check against actual usage, data and configuration where possible. Include only likely or serious risks with a realistic trigger. Keep hypothetical future scenarios in the technical review. Explain what could break and why, then how to spot it. Describe both normal and broken behavior.
- Omit anything irrelevant. A simple fix may need two sentences.

Before showing the draft, have all advisors review the exact text the user will see. Ask what a reader who missed the whole discussion would find confusing or have to guess.
