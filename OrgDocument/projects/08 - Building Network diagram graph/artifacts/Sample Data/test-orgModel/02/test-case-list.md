# Operations Variable Pay Test Case List

## Test Coverage Overview

Draft process-level test candidates traced to [PRJ-02 business requirements](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/requirements.md). All are **planned and not executed**. Cases involving open decisions are blocked from final expected results until the relevant owner confirms policy. Individual cases have not yet been authored in [test-cases](test-cases/main.md).

## Test Cases

| TC ID | Category | Scenario and expected outcome | Priority | Source |
|---|---|---|---|---|
| tc-02-001 | Functional | A batch identifies one period and service point; additional batches can distinguish correction runs. | High | BR-005–BR-008 |
| tc-02-002 | Functional | An employee has at most one statement per batch, containing that employee's entries. | High | BR-009, BR-012 |
| tc-02-003 | Functional | Statement category totals and total use non-deleted entries in the same batch. | High | BR-032, BR-033 |
| tc-02-004 | Functional | A pay entry retains distinct home and working service-point context. | High | BR-010 |
| tc-02-005 | Integration | Confirmed eligible approved work can generate entries; eligibility and source evidence must first be verified. | High | BR-013 |
| tc-02-006 | Exception | Work not matched to an employee is identifiable for follow-up and does not silently produce pay. | High | BR-014 |
| tc-02-007 | Functional | Entry validation uses confirmed pay-type-specific required inputs, including the Meal Allowance exception. | High | BR-016, BR-017, BR-030 |
| tc-02-008 | Authorization | A manager may approve records only within assigned service points; administrator approval is broader. | High | BR-002, BR-003, BR-036 |
| tc-02-009 | Functional | A cutoff batch rejects entry changes unless reopened by an authorized role; exact authority requires confirmation. | High | BR-035 |
| tc-02-010 | Functional | Batch approval requires all applicable employee statements approved; empty and deleted statement cases require a decision. | High | BR-037 |
| tc-02-011 | Integration | Only an approved batch is submitted by an authorized payroll role, and its records close for normal processing. | High | BR-004, BR-038 |
| tc-02-012 | Functional | A pay-affecting change recalculates the entry and reopens its statement and batch; unchanged entries retain approval. | High | BR-018, BR-041, BR-042 |
| tc-02-013 | Audit | Material changes, approvals, cutoff/reopening and submission retain actor and time. | High | BR-040 |
| tc-02-014 | Policy decision | Test Infrastructure calculation using approved multi-crew examples after the revenue basis is decided. | High | BR-020, BR-022 |
| tc-02-015 | Policy decision | Test Extended Travel below, at and above both thresholds after equality and exclusions are decided. | High | BR-023, BR-049, BR-050 |
| tc-02-016 | Policy decision | Test source-backed manual-entry approval and source reapproval only after the approval owner resolves the conflict. | High | BR-036, BR-043, BR-044 |
| tc-02-017 | Policy decision | Test rate selection, historical work dates, rounding and above-cap handling against approved policy and available history. | High | BR-019, BR-031, BR-064–BR-066 |
| tc-02-018 | Policy decision | Test monthly job-count incentive only after periods close and owners confirm eligibility, fractional counts, uplift and payment timing. | High | BR-015, BR-059–BR-063 |
| tc-02-019 | Policy decision | Test mismatched home service points, duplicates, out-of-period dates and cross-period corrections after business decisions. | High | BR-011, BR-033, BR-045–BR-047 |
| tc-02-020 | Integration | Verify earning-code grouping and service-line mapping with Payroll's approved current mappings. | High | BR-039 |
| tc-02-021 | Functional | Distinguish planned work from actual performed facts, including two separate occurrences of the same work type for one employee and job; verify source mapping first. | High | BR-068–BR-070 |
| tc-02-022 | Integration | An eligible activity can support multiple pay entries without losing the source reference; manual entries need not have an activity. Confirm generation rules first. | High | BR-072 |
| tc-02-023 | Policy decision | Confirm pay-position versus held-position selection, geographic pay area, engineer treatment and applicable standby exceptions with the policy owner. | High | BR-051, BR-073, BR-076 |
| tc-02-024 | Policy decision | Verify cutoff prerequisites, statement-approval order and payroll closure against the agreed lifecycle, including unapproved entries and reopened batches. | High | BR-034–BR-038, CR-005 |

## Validation Criteria

Each case needs a named owner, agreed inputs and expected results, and an observed result before it can pass. Decision-dependent cases are not implementation acceptance criteria until the relevant policy owners decide; no rates or thresholds are inferred from historical examples. This is an initial list, not a claim of complete requirement coverage.
