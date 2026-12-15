Illustrative output; summarize only changes present in the diff.

### abc1234 — Configure polling intervals

**Packages:**

- Change `wowzie/foo`: configure invoice and catalog polling intervals.
- Add `wowzie/footesting`: `MockFoo` helper with polling options.
- Add `internal/pollingintervals`: `Interval` enum and form options.

**Production code:**

- **Make invoice recovery polling configurable.** The default stays at 12 hours.
  - In `integration.Build`, `AddHook` now passes the resolved interval to `PullOrders1` as `RepeatInterval` instead of a fixed `12 * time.Hour`.
  - `integration.BuildConfigurationForm` adds a `forms.Select` using `pollingintervals.Options`.
  - Add `foo.Settings.InvoiceRecoveryInterval` of type `pollingintervals.Interval`. `Settings.invoiceRecoveryInterval` uses `cmp.Or` to fall back to `defaultInvoiceRecoveryInterval` (`pollingintervals.Hours12`).
- **Do the same for catalog polling.** `PullCatalog1` now uses `Settings.CatalogInterval` and defaults to `Hours24` (SURPRISE: without a setting, catalogs now refresh every 24 hours instead of 6).
- **Add a shared interval type** for both settings.
  - `pollingintervals.Interval` is an `int`. `Unconfigured = 0`. Choices range from `Seconds30` through `Hours24`.
  - `Interval.Duration()` returns the corresponding `time.Duration`.
  - `Interval.String()` returns labels like “24 hours” and “15 minutes” (SURPRISE: UI display strings instead of Go enum/duration names).
  - `pollingintervals.Options` defines `forms.Options`.

**Tests:**

- Add `TestInvoiceRecoveryInterval`: unset interval uses 12 hours; configured value overrides default.
- Add `MockFoo` helper: accepts polling options for integration tests.

**Tooling:**

- Change `cmd/poll-debug/main.go`: print resolved polling intervals.

**Docs:**

- Change `docs/polling.md`: explain interval settings and defaults.
