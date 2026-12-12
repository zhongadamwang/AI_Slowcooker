# Use-Case Scripts Index — eService Express Operations

| Script | Use Case | Summary |
|---|---|---|
| [UC-001-review-job-procedure-and-recipe.md](UC-001-review-job-procedure-and-recipe.md) | Review Job Procedure and Recipe | Supervisor reviews the ordered stages and values against the job program; missing required fields warn |
| [UC-002-validate-pressure-data.md](UC-002-validate-pressure-data.md) | Validate Pressure Data | Supervisor verifies the upstream pressures; missing high-test or job maximum, low ≥ high and job maximum > high block, ranges warn |
| [UC-003-review-unit-targets-and-step-counts.md](UC-003-review-unit-targets-and-step-counts.md) | Review Unit Targets and Step Counts | Supervisor sets whole-number target shares totalling 100% and sees warnings for units over three or steps over 30. No partial transfer |
| [UC-004-confirm-and-lock-recipe-package.md](UC-004-confirm-and-lock-recipe-package.md) | Confirm and Lock Recipe Package | Supervisor confirms, a new revision is locked, the job becomes Confirmed and SCMDC reads the highest confirmed revision from a table. Unlock returns it to Pending |
| [UC-005-select-wits-configuration.md](UC-005-select-wits-configuration.md) | Select WITS Configuration | Supervisor supplies per-job WITS selections that SCMDC keeps reading; Rate Source at index 23, index 22 never written |
| [UC-006-check-saved-package.md](UC-006-check-saved-package.md) | Check Saved Package | Supervisor sees when the package was saved with its revision, expected counts and completion marker. The SCMDC notice is a later phase |
| [UC-007-view-recipe-on-hmi.md](UC-007-view-recipe-on-hmi.md) | View Recipe on HMI | Field Operator views the confirmed recipe and confirms the procedure on the HMI before pumping |
| [UC-008-edit-permitted-values-before-pumping.md](UC-008-edit-permitted-values-before-pumping.md) | Edit Permitted Values Before Pumping | Field Operator edits permitted values on the HMI, or programs the whole job in Field Supervisor-authorized manual mode; no return in release one |
| [UC-009-review-targets-after-unit-reconnect.md](UC-009-review-targets-after-unit-reconnect.md) | Review Targets After Unit Reconnect | DEFERRED (SCOPE-CHG-001, R-085): supervisor reviews targets of a reconnected unit |
| [UC-010-receive-job-wits-data.md](UC-010-receive-job-wits-data.md) | Receive Job WITS Data | Pason / NOV receives WITS data configured from the job's eService selections |
| [UC-011-unlock-confirmed-package-before-start.md](UC-011-unlock-confirmed-package-before-start.md) | Unlock Confirmed Package Before Start | Supervisor reopens a Confirmed package before the job starts and confirms it again as a new revision; post-start unlock is a known issue |

Model: [use-case-model.md](../use-case-model.md)
