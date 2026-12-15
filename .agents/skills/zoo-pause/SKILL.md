---
name: zoo-pause
description: "Pause a running Zoo workflow at a safe handoff. Use only when explicitly asked to pause, stop, or leave work resumable."
---

Stop at the nearest safe pause point. Preserve useful work in progress. Don’t start new work or commit partial changes just to pause.

Set `status: paused`. Record the prior status and active subtasks in `Report → Status`. Add one Log entry covering progress, validation, reviews, uncommitted changes and exactly where to resume.

Give the user the same handoff with a link to the spec.
