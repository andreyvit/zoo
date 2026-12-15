Use tickets for follow-up work.

Use `make quicktest` aka `go test -vet=off -short ./...` during development. Use `make uitest` for the Playwright/frontend UI suite. Before final validation, run both in parallel. go test: never pass `-timeout` or `-count=1` unless running one test.
