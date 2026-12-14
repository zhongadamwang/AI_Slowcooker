<!-- Identifier: TC-01-INDEX -->
<!-- Last Updated: 2026-12-08 -->

# Test Cases

## Purpose
Store individual test cases for the eServiceExpress Operations process. The master list is [test-case-list.md](../test-case-list.md) (TCL-01).

Each file is one test case. A tester can run it by hand from the numbered steps. The same steps are automated with Playwright for .NET (NUnit) in the eServiceExpress repository, project `Source/eServiceExpress.UITests` ([README](../../../../../Solutions/eServiceExpress/Source/eServiceExpress.UITests/README.md)). In the automated test log, each step prints with the same number and text as here.

## Contents

| TC ID | Title | Screen | Automated test | Status |
|---|---|---|---|---|
| [tc-01-006](tc-01-006.md) | More than three units warns and only the first three are sent | SCR-001 Units | `UnitsSelectionTests` | Written, not executed |
| [tc-01-019](tc-01-019.md) | WITS configuration is saved as unit, index and selection values that SCMDC reads | SCR-001 WITS | `WitsConfigurationTests` | Written, not executed |
| [tc-01-025](tc-01-025.md) | Confirmed locks all Job Set Up sections | SCR-001 | `JobSetUpLockTests` | Written, not executed (Job Set Up part only) |
| [tc-01-031](tc-01-031.md) | Old Rate1/Rate2 selections are kept; Rate Source writes index 23; index 22 is never written | SCR-001 WITS | `WitsConfigurationTests` | Written, not executed |
| [tc-01-032](tc-01-032.md) | Job Set Up is read-only in Pumping Completed, Ready and Transmitted | SCR-001 | `JobSetUpLockTests` | Written, not executed (Job Set Up part only) |

## Shared procedures

The test cases refer to these procedures by name.

### Load the sample job
1. Start eServiceExpress and open **Local Jobs**.
2. Load the sample job as the current job. Most cases need a job with at least four units.
3. Open **Current Job > Job Set Up** and write down the unit numbers in the Units table, top to bottom. The test cases call them **Unit A, B, C, D**.

### Prepare the current job
The *Preparation* step of a test case sets the job status, the counted units and the saved WITS selection. The automated test does this itself. To do it by hand, use a SQLite tool such as DB Browser for SQLite on `LocalData.db` in the eServiceExpress database folder (default `C:\EServiceR7DataReleaseUA\Database`):

1. eServiceExpress can keep running.
2. Write down the current values so you can put them back:
   ```sql
   SELECT id, Status, TruckUnitSelection, WITSSetting FROM fld_JobTag
   WHERE IsCurrentJob = 1 AND effective_end_datetime >= '9999-12-31';
   ```
3. Set the values the test case asks for, for example:
   ```sql
   UPDATE fld_JobTag
   SET Status = 'Pending', TruckUnitSelection = 'A,B,C', WITSSetting = NULL
   WHERE IsCurrentJob = 1 AND effective_end_datetime >= '9999-12-31';
   ```
   Replace `A,B,C` with the real unit numbers, separated by commas, with no spaces.
4. Write the changes to the database.

`fld_JobTag` keeps history. Only change the live row (`effective_end_datetime` is `9999-12-31 23:59:59`).

### Put the current job back
After the test, run the `UPDATE` again with the values you wrote down in step 2.

### Read the saved WITS selection
The WITS selection that SCMDC reads is saved in **Config.db, table `WitsData`, column `JSON`** (*TO CONFIRM*). Read it with:
```sql
SELECT JSON FROM WitsData;
```
The value is a list of index (`D`) and value (`V`) pairs, for example `{"cmds":[{"D":1,"V":"445062"},{"D":2,"V":"1"}, ...]}`. Indexes:

| Index | Unit 1 | Unit 2 | Unit 3 |
|---|---|---|---|
| Truck unit number | 1 | 8 | 15 |
| Rate1 (DH Rate Pas) | 2 | 9 | 16 |
| Rate2 (DH Rate Drv) | 3 | 10 | 17 |
| N2 Rate | 4 | 11 | 18 |
| LA Rate | 5 | 12 | 19 |
| Density | 6 | 13 | 20 |
| Pressure | 7 | 14 | 21 |
| Slurry rate (Rate1 or Rate2) | 24 | 25 | 26 |

Index 23 is the Rate Source: `1` = Coriolis, `0` = Stroke. Index 22 must never appear. Flags are `1` (ticked) or `0` (not ticked). Unit 1, 2 and 3 are the WITS columns from left to right.
