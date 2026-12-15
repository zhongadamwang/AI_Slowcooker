# Estimation Confidence — PRJ-11

## Basis

Estimates are PERT three-point figures made without historical data. The interval is widened by 1.5 because of that.

**Calibration note (not applied)**: PRJ-10's 10 tasks were estimated at 29.82 person-days, and its task files record all of them started and completed on 2026-12-13 and 2026-12-14, with AI assistance. That record gives calendar dates, not person-days of effort, so it cannot be used as an analogy. It does suggest that, with the same way of working, elapsed time may be far shorter than these person-day figures. Recording actual effort per task in this project would let later estimates be calibrated.

## Confidence by Task

| Task | Confidence | Level | Main uncertainty |
|---|---|---|---|
| T01 | 80% | high | Validator change ripples into build_metadata tests |
| T02 | 70% | medium | Parsing comments and the Owner column misses real-world variants |
| T03 | 70% | medium | Applying a confirmed preview edits diagrams in the wrong place |
| T04 | 80% | high | Instructions grow hard to follow |
| T05 | 70% | medium | The ownership rule for shared classes is unsettled |
| T06 | 80% | high | Could items are ruled out late |
| T07 | 65% | medium | Parser disagreements with build_metadata.py cause false findings |
| T08 | 75% | medium | The scoring change is hard to explain against older reports |
| T09 | 70% | medium | run_gate.py has no check type that runs a script |
| T10 | 70% | medium | Layout of placeholder and owned entities clutters the map |
| T11 | 80% | high | Counts differ from the baseline and need explaining |
| T12 | 60% | low | Owner decisions on 46 controls and the shared classes take several rounds |
| T13 | 55% | low | The owner chooses to decompose several controls now |
| T14 | 80% | high | Late findings send work back to T13 |
| T15 | 80% | high | Sign-off waits on the owner |

## Lowest-Confidence Tasks

- **T13 Apply the Remediation to the orgModel** (55%): Write dispositions, Sub-Processes rows, Owner columns and carry-down across 13 models; each agreed decomposition adds a full child model. Widest range in the project.
- **T12 Owner Decisions on Dispositions and Ownership** (60%): Prepare the preview and a decision list, then the owner's review. Effort depends on the owner's availability.
- **T07 Add the HC and HE Rules to hierarchy-validation** (65%): A new script applying five rules with strict and relaxed modes, pending allocation, fixtures (a) to (c), tests and the SKILL.md rules. The largest development task.

## What Would Raise Confidence

- The owner's answer on shared-class ownership (affects T05, T12, T13).
- An early indication of how many controls will be decomposed in this project (T13's range).
- Confirming whether run_gate.py can run a script check as it is (T09).

## Project Total

26.58 person-days expected; 80% interval 23.68–29.48, 95% interval 22.15–31.01.
