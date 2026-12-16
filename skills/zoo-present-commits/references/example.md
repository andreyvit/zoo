Illustrative chat output; summarize only changes present in the diff.

### [Configure polling intervals](https://github.com/example/wowzie/commit/abc123456789abcdef0123456789abcdef012345)

Let operators adjust polling without a deploy. Keep invoice recovery at 12 hours by default and change the catalog default from 6 to 24 hours.

```
+18 −4  wowzie/foo/integration.go
+12 −0  wowzie/foo/settings.go
+24 −0  wowzie/foo/integration_test.go
+15 −0  wowzie/footesting/mock.go
+46 −0  internal/pollingintervals/interval.go
 +3 −1  cmd/poll-debug/main.go
 +7 −2  docs/polling.md
```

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
- **Tooling.** `cmd/poll-debug/main.go` prints the resolved polling intervals.
- **Docs.** `docs/polling.md` explains the interval settings and defaults.
- **Tests.** The new `TestInvoiceRecoveryInterval` checks that invoice recovery runs every 12 hours by default and uses the configured interval when set.

**Packages:**

- Change `wowzie/foo`: configure invoice and catalog polling intervals.
- Add `wowzie/footesting`: `MockFoo` helper with polling options.
- Add `internal/pollingintervals`: `Interval` enum and form options.
- Change `cmd/poll-debug` to show the resolved intervals.
- Change `docs` to cover polling settings and defaults.
