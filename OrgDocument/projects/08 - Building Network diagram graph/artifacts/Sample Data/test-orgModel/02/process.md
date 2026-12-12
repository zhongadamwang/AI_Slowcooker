# Operations Variable Pay Process

## Purpose
Describe the draft business workflow for preparing, reviewing and submitting variable-pay records. References are to [PRJ-02 requirements](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/requirements.md); unresolved rules are not approved acceptance criteria.

## Process Flow

```mermaid
flowchart TD
    Start([Pay work identified]) --> Source{Entry path}
    Source -- Eligible source work --> Match{Employee matched?}
    Match -- No --> Exception[Identify unmatched work for follow-up]
    Match -- Yes --> Generated[Generate eligible source-backed entry]
    Source -- Manual entry --> Manual[Coordinator prepares entry or allowance]
    Generated --> Check[Validate applicable inputs and calculate or enter amount]
    Manual --> Check
    Check --> Organize[Organize entries into period and service-point batch]
    Organize --> Statement[Aggregate non-deleted employee entries into statements]
    Statement --> Cutoff[Cut off batch for approval]
    Cutoff --> Review[Review entries and statements within authority]
    Review --> Change{Pay-affecting change needed?}
    Change -- Yes --> Reopen[Reopen cutoff batch with authorized role]
    Reopen --> Update[Correct entry and recalculate as applicable]
    Update --> Statement
    Change -- No --> Approved{All applicable statements approved?}
    Approved -- No --> Review
    Approved -- Yes --> Batch[Approve batch]
    Batch --> Submit[Authorized payroll role submits approved batch]
    Submit --> Close[Close batch and contained records for normal processing]
    Close --> End([Payroll submission])
```

The flow is a draft business view. The order and prerequisites of cutoff and statement approval are disputed (CR-005), as are the conditions for generated entries, manual-entry approval, authorized reopening, treatment of empty/deleted statements, source reapproval and changes after payroll submission. The diagram does not prescribe a technical interface or a hold/retry mechanism.

## Activities

1. **Identify work and enter pay**: Distinguish planned assignments from performed work facts; a performed activity may support multiple entries. Eligible approved work may produce entries; work that cannot be matched to an employee is identified for follow-up. Coordinators can also prepare manual entries and allowances. *(BR-001, BR-013, BR-014, BR-030, BR-068–BR-072)*
2. **Validate and calculate**: Required inputs depend on pay type; calculations use applicable business-approved rules and rates. Values, effective dates and rounding remain subject to policy confirmation. *(BR-016–BR-020, BR-031)*
3. **Organize and aggregate**: Group entries into a batch for one period and service point. A statement aggregates each employee's non-deleted entries into the specified summary categories. *(BR-006–BR-012, BR-032, BR-033)*
4. **Review and approve**: Cutoff restricts entry changes unless an authorized role reopens the batch. Managers approve within assigned service points; administrators have broader authority. All applicable statements require approval before batch approval. *(BR-002, BR-003, BR-035–BR-037)*
5. **Submit**: An authorized payroll role submits an approved batch, closing it and its records for normal processing. Retain who performed material changes, approvals, cutoff/reopening and submission, and when. *(BR-004, BR-038–BR-040)*
6. **Monthly incentive**: Calculate the job-count incentive after all overlapping periods have closed. Eligibility, fractional counts, uplift and payment timing need confirmation; this is a separate monthly activity, not an unconditional step in every batch. *(BR-015, BR-059–BR-063)*

## Decision Points and Exceptions

- **Unmatched work**: Do not silently produce pay when work cannot be associated with an employee; identify it for coordinator follow-up. *(BR-014)*
- **Changed entry**: Recalculate pay-affecting changes and reopen the affected statement and batch for review. Unchanged entries retain approval. The changed-entry approval path and source reapproval remain disputed. *(BR-018, BR-041–BR-044)*
- **Dates, duplicates and corrections**: Out-of-period warnings, duplicate overrides, cross-period moves and closed-batch exceptions need decisions before their exact treatment is specified. *(BR-011, BR-045–BR-047)*
- **Financial calculations**: Infrastructure revenue basis, travel threshold equality, current rates and earning-code mappings are not settled. Do not use the historical examples as approved policy. *(BR-022, BR-023, BR-031, BR-039)*
- **Source work review**: Historic sources describe manager preview and review, work reported from evidence and job eligibility context. Exact approval, job outcome and source-record treatment require confirmation. *(BR-074, BR-075, BR-077)*
