<div align="center">

# Zoo 4.0 (beta 2)

Reliable AI engineering workflow for complex projects
for Codex, Claude & Grok.

[Guided human review](#guided-human-review) • Specs • Panel of Advisors • Scripted reviews • Subtasks

[![License: 0BSD](https://img.shields.io/badge/License-0BSD-blue.svg)](LICENSE)

Two skills: [Panel of Advisors](#panel-of-advisors) for general work • [Zoo](#zoo) for autonomous coding

[Installation](#installation) • [Changelog](#changelog)

</div>


<div align="center">

# Panel of Advisors

</div>

I think the Panel of Advisors pattern is the best way to work with AI agents these days, for pretty much anything.

You steer the whole thing from one conversation. Your main agent acts as your **chief of staff**. It puts together a **panel of advisors** — a handful of AI agents running on different models — and works out with them what to do, how to do it and which decisions need you.

* **You can always talk to your main agent.** It ships the slow, heavy work off to background agents instead of freezing your chat for ten minutes. And while it waits on your reply, everything that doesn’t depend on your answer keeps moving.
* **The advisors have to agree.** They compare notes and try to poke holes in each other’s ideas (and shoot down the over-engineering that every model loves to sneak in). Routine calls only go through when everybody agrees. If they can’t settle it, or it comes down to what you care about, you get the tradeoffs and a clear recommendation. High-stakes decisions always come to you.
* **One discussion item at a time**, aka guided human reviews. It's a magic trick that works best for both you and the agent. The agent gives each item enough attention to present it in the best possible way. And a human spends less mental effort when guided item by item — it's easier to follow up or dig in, and your feedback improves how future items get presented, so there's less frustration and fewer hurdles. (As a bonus, an early answer sometimes makes later questions disappear anyway.)

You’ll want an app like T3 Code that lets your agent delegate across different models. Without delegation, it’s one agent arguing with itself, with a very sad face.

You can absolutely use `/panel` for coding without the whole Zoo workflow. That’s pretty much how I built a bunch of complex projects lately.

[Install the skills](#installation) and try `/panel` on its own. Zoo and Zoo HR load it for you.


<div align="center">

# Zoo

</div>

Zoo puts the Panel of Advisors pattern to work on coding. It writes high-quality code autonomously while taking up as little of your focus as possible. You steer it the same way, one discussion item at a time, with a written spec, project-specific review checks, real tests and a tidy series of commits you can walk through right in chat.

Principle 1: **Agents review and fix their shit before you have to deal with it.**

* Automated reviews at every stage of coding: spec, code, screenshots, task completion.
* Reliable project-specific checks via a review question generator script.
* Advisors using different models review the plan, each completed subtask and the final result.

Principle 2: **Zoo guides you through reviewing its work.**

* You get a readable spec up front and a [guided human review](#guided-human-review) at the end.
* Builds a series of small commits designed for easy reviews, each explaining what it does, why that was needed, and why the prior state wasn't sufficient.
* Final report analyzes the change set from multiple angles, including surprises (compared to the initial request) and deployment risks.
* For UI changes, you get an interactive walkthrough with real screenshots.
* Code summaries recognize patterns, fold related changes and omit boilerplate; SURPRISE marks items that might seem controversial or unexpected given the spec.

Principle 3: **Collaborative with a high level of autonomy.**

* User ultimately makes or confirms all important decisions.
* Review system designed to exhaust automatic research, planning and investigation capabilities before asking the user.
* You decide what to do about larger or controversial review findings, one at a time. Zoo keeps working on anything that doesn’t depend on your answer.

Principle 4: **High quality at a reasonable cost.**

* Targets high quality; designed for complex projects and reasonably large AI budgets.
* A carefully balanced amount of reviews and ceremony to spend budget where it makes the most difference.
* Saves tokens where possible by tweaking reasoning efforts in specialized subagents.

## How Zoo works

1. Zoo digs into the codebase, hashes out a plan with its advisors and writes it down in a spec.
2. You sign off on the plan (unless you told it to skip approval).
3. Zoo builds, tests and commits each subtask while advisors pick apart the diffs and any UI screenshots.
4. When the subtasks wrap up, advisors inspect the whole changeset for regressions and deploy risks, and you decide what to do with any pending suggestions.
5. Zoo rebases, tidies the local commits and walks you through the result, including decisions it made without you and anything that might surprise you. You can step through the commits in chat and ask for changes. Zoo runs revisions as new subtasks.

Got a project too big for one spec? [Epic Mode](skills/zoo/references/epic.md) runs the whole pile of specs in one panel, so agents start building the parts you’ve approved while you’re still figuring out the rest.

Features:

1. Concise, readable specs suitable for quick human review, including via voice assistants.
2. Advisors using different models challenge each other’s findings.
3. Explicit subtasks result in reviewable commits with clear justifications.
4. Scripted reviews: a scout script generates relevant questions for the reviewer to answer.
5. Interactive walkthroughs of UI changes, with real screenshots.
6. Parks extra discoveries as Pending suggestions (for later user approval) instead of hijacking the current commit.
7. Guided human review, one discussion item at a time, right in chat.
8. Uses a research file to save tokens on re-researching the codebase.
9. Infused with pragmatic values of Linus Torvalds and Don Melton.
10. Spec metadata and consistent chat events let monitoring tools follow tasks, stages, revision rounds and reviews across agents.

See my posts for way more context on the idea:

* [Zoo 3.4 with code summaries](https://tarantsov.com/zoo-3-4/)
* [Zoo 3.3 has small tweaks](https://tarantsov.com/zoo-3-3/)
* [Zoo 3.2 asks better questions](https://tarantsov.com/zoo-3-2/)
* [Zoo 3.1 fights scope creep and runs on Grok](https://tarantsov.com/zoo-3-1/)
* [Zoo 3, lean and mean](https://tarantsov.com/zoo-3/)
* [Meet Zoo 2](https://tarantsov.com/meet-zoo-2/)
* [All Star Zoo](https://tarantsov.com/all-star-zoo/)

Zoo skills are project-independent; customization is via `.zoo/*.md`:

- shared Zoo paths and general instructions go into `.zoo/zoo.md`
- scout script cli and review rules go into `.zoo/review.md`
- review questions are defined by your scout script
- planning instructions go into `.zoo/planning.md`
- project-specific browser testing instructions go into `.zoo/browser.md`
- project-specific testing instructions go into `.zoo/testing.md`
- and more; see [example .zoo files](.zoo/)

These will be generated for your project during Zoo Init.

You can also point `$ZOO_LOCAL_MD` at a Markdown file with your personal local instructions.


## Which models?

For both Panel and Zoo, I’d put **Astra 6.3** in charge. It’s the best coordinator I’ve tried.

Give Astra **Neon and Opus** as advisors. Fable works too if you have the credits.

I’d use **Opus** or **Grok** for execution only if I had to.


## Quick start

### Installation

Just send this to your agent.

> Install https://github.com/andreyvit/zoo globally for me.

Ask the same way for updates. If you only want Zoo in one project, say so.

You can use `/panel` as soon as the skills are available. For Zoo, run `/zoo-init` once in each project. It figures out how to build, test and review your code and writes the instructions to `.zoo/`. Look them over. I’ve published our real-world [`.zoo/` files](.zoo/), but you definitely shouldn’t just blindly copy them.

**If you’re the agent**, copy each directory under [`skills/`](skills/) into the user’s global skills directories (e.g. `~/.agents/skills/` and `~/.claude/skills/`). Use project directories only if asked.

* Replace previous copies of `panel`, `zoo` and `zoo-*`. Remove old `zoo-*` skills from this repo that are no longer in `skills/`, along with Zoo’s retired agent definitions.
* Respect existing symlinks. If the user manages skills from a checkout, update them there. Ask before overwriting local edits. Leave unrelated skills alone.


### Running a task

1. **You:** Say `<task> with /zoo` or `<task>, do with Zoo`, or just `/zoo <task>`. For a bug fix, say `Investigate <problem> with Zoo`; “investigate” makes Zoo explore the problem deeply and not assume that a code fix is necessarily the right solution.
2. Agent records user request and researches the codebase first.
3. Zoo and its advisors work out the plan and bring you questions one at a time. If you ask for “high-level planning first” or they need your direction, they wait for your go-ahead on the approach before working out the details.
4. Zoo reviews the written plan with advisors and presents it in chat.
5. **You** can approve from the chat summary or read the linked spec first. Say `Go` or `Approved` to start implementation. Unless you explicitly waive plan approval, Zoo waits for your go-ahead.
6. Agent executes each subtask, captures UI evidence, runs tests and reviews, then commits.
7. Agent collects mid-task extras (scope expansions, extra code changes, unrelated bugs) under **Pending suggestions**.
8. Zoo and its advisors review the final result. One advisor checks the whole changeset for deployment risks. If there’s any doubt about a fix, Zoo asks for your approval. You consider those findings one at a time. Approved fixes become subtasks. Closeout starts once all subtasks and pending suggestions are resolved.
9. At closeout, Zoo rebases, reshapes the local commits with its advisors, and preps the final report plus every commit’s change outline in the background so you’re not stuck waiting between screens.
10. [Guided human review](#guided-human-review) starts in chat.
11. If you ask for changes, Zoo runs them as subtasks and repeats only the affected parts of the workflow.
12. **You:** Decide whether to push now or stop here. You can always run `/zoo-push` later.


### Guided human review

You come back to a task you last thought about three hours ago. What were we even doing? What changed? Would I ship this?

Zoo walks you through its work right in chat. You can stop anywhere to ask questions or request changes.

1. **The overview.** Zoo tells you what’s done, what’s live, what’s left and whether it’s safe to ship. It reminds you what you wanted and why, then walks you through the plan. You see what changed, before and after, where the result differs from the plan and what’s new since your last look.
   * For UI changes, you get a phone-friendly interactive guide built from real screenshots. Step through a flow or jump straight to the screen you care about.
   * You get the test results, what’s still unverified and the quickest way to check for yourself.
   * You’ll see how many major and minor items are coming up. Take your time. **Next** just moves on.
2. **Decisions and consequences**, one at a time, biggest risks and surprises first. What did the agents decide without you? What might break? What did you get stuck with because “there was no other way”? (Maybe you’d rather change the design.) Zoo explains what happened, why and what it means in practice.
   * Major items come first, then minor ones. Each gets its own turn. The question title tells you where you are, e.g. **(2/3 Major)** or **(1/4 Minor)**.
   * **Acknowledge** means “I’ve seen this.” It doesn’t mean you approved the decision. Zoo won’t bring it up again unless something important changes.
3. **The commits, if you want them.** Pick **Start review** or **Skip review**. Each commit gets its full message and a plain-English outline of the actual diff. Click the subject to inspect the diff yourself. Tap **Next**, pause or bail out whenever you’ve seen enough. The full series stays in the spec either way.
4. **The ticket update comes last.** Once you’ve finished or skipped the commits and Zoo has handled any revisions, you get the exact draft for each linked ticket, screenshots and all. You can edit the wording before anything gets posted.

If you ask for a fix to a commit you’ve already seen, you get a diff of just the fix. Zoo picks up where you left off and folds the fix into the original commit once you finish or skip review. Stepping through the review never authorizes a push.

At the end you get one choice. **Push** sends the commits. **Push and post ticket update** also posts the drafts you reviewed once the push succeeds. **Stop here** leaves everything local. No ticket? You’ll just see **Push** and **Stop here**.

If you want to reshape the series later, run `/zoo-squash`. Standalone runs ask for approval before rewriting history.


### Asking for revisions

To request a revision, just ask. The agent should pick up the Zoo Revision skill automatically (use `/zoo-revision` if it fails). Revision updates the same spec and adds or adjusts subtasks.

If a subtask is running, the revision queues behind it and resumes execution (unless your request invalidates the current work).


## Advanced use

* Zoo HR: update skills and customize Zoo workflows (instructions under `.zoo`)
* Zoo Ensure Safe Deploy: final task review that considers the entire changeset focusing on regressions and deployment safety; these days, proven to be the perfect final review approach.
* Zoo Tweak Reviews: create or improve the project's scout script — add/migrate/tweak review questions, fix recurring false positives.
* Zoo Undo Change: undo a completed change back to the exact prior code, preserving desirable remaining changes.
* Zoo Revision: turn requested revisions into subtasks and keep them inside the workflow, automatically or when invoked manually.
* Zoo Present Commits: show full commit messages and plain-English change outlines right in chat, with each subject linked straight to its diff. Zoo preps the series at closeout, or you can run `/zoo-present-commits` manually on any range you want to inspect.
* Zoo Cleanup Finished Specs: archive completed `.spec/*.md` files and resolved proposal files without deleting them
* Zoo Squash: squash and/or tidy up the unpushed commits.
* Zoo Rebase: `git pull --rebase`, resolve conflicts, retest; runs automatically at the end of each task
* Zoo Push: do Zoo Rebase then `git push` if safe
* Zoo Upgrade Spec: bring old `.spec/*.md` files to the current task-file format without changing meaning; runs automatically when Zoo detects an older spec

### Scripted reviews

The scout is a project script configured by the `Scout:` line in `.zoo/review.md`. It generates a numbered question list, including potential rule violations and questions tied to relevant changed code.

Scout is optional; if missing, Zoo will use a built-in list of generic review questions. It is highly recommended, though. We supply `/zoo-tweak-reviews` skill to create and update the scout script and the questions it contains.

Scout checks can be as simple as:

```go
if sc.IsPlanning() {
	sc.Ask("Is there a simpler end-to-end design that still meets the need?")
	sc.Ask("Is a business rule spread across many planned pieces as an emergent property? Can it be concentrated?")
	...
}
```

a bit more elaborate:

```go
if sc.IsModified(permissionDefFiles) {
	sc.Ask("Holds? A new permission is placed in the lowest semantically-correct macro per the placement decision tree (e.g. customer view -> MacroCustomerView) and belongs to at least one macro, not over-escalated into a broader macro than the capability warrants.")
}
```

or insanely specific like:


```go
sc.AskGo("no-debug-print", prodGoFiles,
	"Production code should not gain stray debug prints or stdout log spam. OK: user-visible CLI output, structured logging.",
	spotNodes(func(pass *analysis.Pass, file *ast.File, n ast.Node) bool {
		call, ok := n.(*ast.CallExpr)
		if !ok {
			return false
		}
		full := calleeFullName(pass, call)
		return full == "fmt.Print" || full == "fmt.Printf" || full == "fmt.Println"
	}),
	`<example input and expected output goes here>`,
)
```

Scout only prints the questions; Zoo skills run a reviewer subagent (or external agent) to answer them.


### Panel reviews

Zoo automatically reviews the written plan, each completed subtask and the final result. For UI changes, advisors also review screenshots.

Different models catch different problems. Advisors challenge each other’s findings and look for simpler fixes. If they can’t agree, Zoo explains the tradeoff and recommends a path. Only you can change a decision you approved.

One advisor, the detailed reviewer, focuses on low-level correctness. At final review, that advisor runs `zoo-ensure-safe-deploy` across the whole changeset. Follow-up checks focus on whether fixes are complete and safe.


### Pending suggestions

Zoo records discoveries outside the current task’s scope as pending suggestions. For each one, Zoo recommends whether to implement it now, open a ticket or skip it. You decide.


## Changelog

* Zoo 4.0 (beta 2) replaces Fable with Opus xhigh as a default advisor, alongside Astra and Neon. Advisors now read the original request before the draft and challenge its premise, coordinators always delegate execution, and Zoo presents complete plans inline before approval. Agents keep shareable notes on outside research in `~/.zoo/research/` and update them in place as findings age. Panel keeps independent decisions separate, holds drafts until dependent decisions settle, repeats open questions that got buried, moves on when an item is blocked and preps upcoming items (including commit review) before offering them. Report-stage fixes fold in before commit review starts, while fixes to commits you’ve already reviewed stay separate. Zoo HR adds a quick 5 Whys when an agent gets something wrong.
* Zoo 4.0 (beta 1) rebuilds Zoo on top of Panel (which you can use on its own for both coding and non-coding work), with cross-model advisors vetting the plan, every subtask and the final result. It adds Epic Mode for steering several specs in one conversation while agents build what’s already approved, plus automatic closeout that squashes and preps commits in the background before guided human review. You get an interactive walkthrough for UI changes, major and minor decisions and consequences one by one, and as many commits as you actually feel like inspecting.
* Zoo 3.4 adds code summaries and surprise detection pre-alpha — descriptions that recognize patterns, fold related changes, omit boilerplate and mark controversial or unexpected items — plus shorter specs suitable for voice-based reviews, Zoo Revision to keep simple revisions running through Zoo, more support for automated monitoring, and uber-reviews that no longer implicitly include the initiating agent.
* Zoo 3.3 tweaks the spec file format to enable automated monitoring and solve a few issues encountered in practice, and adds OpenCode uber-review command lines for GLM and DeepSeek in addition to Gemini.
* Zoo 3.2 replaces tiered check agents with scout-driven scripted reviews, adds Zoo Tweak Reviews, Zoo Final Uberreview and Zoo Undo Change, supports personal overrides through `$ZOO_LOCAL_MD`, makes uber-reviews sticky, adds OpenCode/Gemini support and failed-agent retries, improves review recommendations and compatibility checks, centralizes review configuration, shares skills between Claude and Codex, and improves terse writing, spec walkthroughs, screenshots and metadata preservation.
* Zoo 3.1 splits planning into high-level and low-level, adds cross-agent spec uberreviews, investigates bugs before planning a fix, queues mid-task discoveries/refactorings/bugs to put a stop to uncontrolled scope expansion, and adds Zoo Squash and Zoo Upgrade Spec skills
* Zoo 3 replaces Zoo Heavy/Lite/Zero with a single lighter workflow, introduces tiered reviews, drops bureau reports (for big token savings), and all steps share a single research file
* Zoo 2.3 adds Claude Code, proposals, final reports (Zoo Report skill invoked automatically when finishing tasks), Zoo Rebase, Zoo Push, and Zoo Ensure Safe Deploy skill (for manual invocation under `/goal` or `/loop`)
* Zoo 2.2 adds Uber Review to all Zoo flows.
* Zoo 2.1 refines Codex setup for GPT 5.5-xhigh, adds Zoo Lite and Zoo Zero workflows to reflect the preferred speed/accuracy balance of the smarter models, and is the first public release of Zoo 2.
* Zoo 2.0 is a reimagining of Zoo for Codex and the smarter GPT 5.4+ models. Introduces a spec file.
* Zoo 1.1 adds Bureau MCP for more consistent reporting.
* Zoo 1.0 is a Claude Code setup described in my blog post.


## License

Most of this is AI-generated and should be considered uncopyrightable. But just in case, whatever is copyrightable is © 2025-2026, Andrey Tarantsov, and is distributed under the [Zero Clause BSD](https://opensource.org/license/0bsd) license, which has no attribution requirements:

Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted.

THE SOFTWARE IS PROVIDED “AS IS” AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
