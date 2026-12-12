# Use-Case Scripts Index — eService Express Operations

| Script | Use Case | Summary |
|---|---|---|
| [UC-001.md](UC-001.md) | Review Job Procedure and Recipe | Supervisor reviews the ordered stages and values against the job program; missing required fields warn |
| [UC-002.md](UC-002.md) | Validate Pressure Data | Supervisor verifies the upstream pressures; missing high-test or job maximum, low ≥ high and job maximum > high block, ranges warn |
| [UC-003.md](UC-003.md) | Review Unit Targets and Step Counts | Supervisor sets whole-number target shares totalling 100% and sees warnings for units over three or steps over 30. No partial transfer |
| [UC-004.md](UC-004.md) | Confirm and Lock Recipe Package | Supervisor confirms, a new revision is locked, the job becomes Confirmed and SCMDC reads the highest confirmed revision from a table. Unlock returns it to Pending |
| [UC-005.md](UC-005.md) | Select WITS Configuration | Supervisor supplies per-job WITS selections that SCMDC keeps reading; Rate Source at index 23, index 22 never written |
| [UC-006.md](UC-006.md) | Check Saved Package | Supervisor sees when the package was saved with its revision, expected counts and completion marker. The SCMDC notice is a later phase |
| [UC-007.md](UC-007.md) | View Recipe on HMI | Field Operator views the confirmed recipe and confirms the procedure on the HMI before pumping |
| [UC-008.md](UC-008.md) | Edit Permitted Values Before Pumping | Field Operator edits permitted values on the HMI, or programs the whole job in Field Supervisor-authorized manual mode; no return in release one |
| [UC-009.md](UC-009.md) | Review Targets After Unit Reconnect | DEFERRED (SCOPE-CHG-001, R-085): supervisor reviews targets of a reconnected unit |
| [UC-010.md](UC-010.md) | Receive Job WITS Data | Pason / NOV receives WITS data configured from the job's eService selections |
| [UC-011.md](UC-011.md) | Unlock Confirmed Package Before Start | Supervisor reopens a Confirmed package before the job starts and confirms it again as a new revision; post-start unlock is a known issue |

Model: [use-case-model.md](../use-case-model.md)
