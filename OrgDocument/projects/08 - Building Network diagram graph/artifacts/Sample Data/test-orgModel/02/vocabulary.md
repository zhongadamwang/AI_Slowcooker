# Operations Variable Pay Vocabulary

## Canonical Terms

Draft working definitions from [PRJ-02 domain concepts](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/domain-concepts.md). They do not approve disputed rates or policy.

| Term | Definition | Context and source |
|---|---|---|
| Pay period | Interval identified by period number, start date, end date, due date and pay date. | One batch belongs to one period. BR-005, BR-006. |
| Pay batch | Named grouping of records for one pay period and one service point. | Multiple batches can distinguish correction runs. BR-006–BR-008. |
| Pay statement | Employee-level aggregation of non-deleted entries in one batch, grouped by statement category. | At most one per employee per batch. BR-012, BR-032, BR-033. |
| Pay entry | Employee-specific pay item with pay type, date, work or allowance context, inputs and amount. | Can be generated or manually entered. BR-009, BR-013, BR-016. |
| Pay type | Classification determining applicable inputs, calculation behavior, statement category and payroll mapping. | Current rules and mappings need validation. BR-016, BR-017, BR-039. |
| Planned assignment | Work assigned before performance; historical sources also use work assignment for performed-work records. | Terminology and source mapping require confirmation. BR-068, CR-004. |
| Work activity | Facts of work actually performed, including a work type and applicable quantities. | A conceptual distinction, not necessarily a separate source record. BR-069–BR-072. |
| Work type | Classification of work performed, distinct from the pay type determining a pay rule. | BR-071. |
| Pay position / held position | Position used by the pay rule versus the employee's HR position. | A rule may use either; standby treatment requires confirmation. BR-051, BR-073. |
| Home service point | Employee's home service point used for batch and statement grouping. | Distinct from the work location; mismatch handling is open. BR-010, BR-011, BR-033. |
| Working service point | Service point where the work was performed. | Retained separately from home service point. BR-010, BR-048. |
| Rate schedule | Rates or tiers used under an applicable pay rule. | Source, current rates and work-date history need confirmation. BR-020, BR-031. |
| Source-backed entry | Pay entry associated with work or source evidence. | Eligibility and manual-entry approval remain unresolved. BR-013, BR-043, BR-044. |
| Base Variable Pay | Base amount plus a revenue-based increment under position, area and tier rules. | Revenue basis and boundaries are disputed or unconfirmed. BR-020, BR-022, BR-064, BR-065. |
| Crew Efficiency | Bonus reported for qualifying crew configurations. | Eligibility, rates, exclusions and approvals require confirmation. BR-021, BR-053–BR-055. |
| JCIB | Label in the requirements for the monthly job-count incentive. | Count eligibility, fractions, uplift, rates and timing remain open. BR-015, BR-059–BR-063. |
| RTBA | Remedial Travel Bonus Adjustment in the original model. | Reported consolidation into Extended Travel requires confirmation. BR-026. |
| DSLM, DA | Role or assignment labels in stakeholder feedback. | Current authority and permissions must be verified; do not infer privileges. BR-067. |
| MBA | Acronym for source evidence referenced in stakeholder feedback. | Whether it supports automatic approval is unresolved. BR-043. |
| Payroll close | Closure of a submitted batch and its contained records for normal processing. | Corrections or reopening after submission require a decision. BR-038, BR-047. |

## Domain Alignment

These are project-derived working terms, not an enterprise-wide alignment or formal approval. Employee and customer master-data ownership remains outside the process. See the [decision log](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/merge-conflicts.md) and [historical technical evidence](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/technical-evidence.md).

## Consistency Rules

- Keep entry, employee-statement and batch approvals distinct; do not infer source-backed manual approval.
- Distinguish home and working service points, statement categories and payroll earning codes.
- Do not describe historical example rates or stakeholder proposals as approved current policy.
