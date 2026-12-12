# Operations Variable Pay Domain Model

## Purpose
Describe the draft business entities and relationships in Operations Variable Pay. This is not a physical schema or approval of pay policy. Source: [PRJ-02 domain concepts](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/domain-concepts.md) and [business requirements](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/requirements.md).

## Domain Class Diagram

```mermaid
classDiagram
    class Employee:::entity {
        +employee_reference: Identifier
    }
    class WorkAssignment:::entity {
        +work_date: Date
        +employee_match_state: MatchState
    }
    class WorkActivity:::entity {
        +work_type: WorkType
        +work_facts: WorkFacts
    }
    class ServicePoint:::entity {
        +service_point_reference: Identifier
    }
    class PayPeriod:::entity {
        +period_number: Identifier
        +start_date: Date
        +end_date: Date
        +due_date: Date
        +pay_date: Date
    }
    class PayBatch:::entity {
        +name: String
        +review_state: ReviewState
    }
    class PayStatement:::entity {
        +category_totals: AmountSet
        +total_amount: Amount
        +approval_state: ApprovalState
    }
    class PayEntry:::entity {
        +work_or_allowance_date: Date
        +amount: Amount
        +entry_source: EntrySource
        +approval_state: ApprovalState
    }
    class PayType:::entity {
        +required_inputs: InputSet
        +summary_category: Category
    }
    class RateSchedule:::entity {
        +applicability: RuleDimensions
        +rate_values: RateSet
    }
    class PayrollSubmission:::entity {
        +submitted_at: DateTime
        +submitted_by: Person
    }

    PayPeriod "1" --> "0..*" PayBatch : period
    ServicePoint "1" --> "0..*" PayBatch : batch service point
    PayBatch "1" --> "0..*" PayStatement : contains
    Employee "1" --> "0..*" PayStatement : beneficiary
    PayStatement "1" --> "0..*" PayEntry : aggregates
    PayType "1" --> "0..*" PayEntry : classifies
    Employee --> WorkAssignment : matched to work
    WorkAssignment --> WorkActivity : may inform performed work
    WorkActivity --> PayEntry : may support generated entries
    Employee --> ServicePoint : home service point
    WorkAssignment --> ServicePoint : working service point
    PayEntry --> RateSchedule : may use applicable rates
    PayrollSubmission --> PayBatch : submits approved batch

    classDef actor fill:#e1f5fe
    classDef entity fill:#f3e5f5
    classDef enum fill:#fff3e0
    classDef ai fill:#e8f5e8
```

Only documented cardinalities are shown. Work may be unmatched, manual entries need not originate in a work activity, and the availability of rate history or exact relationship cardinalities has not been established. WorkActivity is a conceptual distinction, not a claim of a separate source record; WorkAssignment terminology differs across historical sources (CR-004).

## Actors

| Actor | Responsibilities | References |
|---|---|---|
| Coordinator | Prepare and correct entries and organize batches; identify unmatched work. | BR-001, BR-008, BR-014 |
| Manager | Review and approve records within assigned service-point authority. | BR-002, BR-036 |
| Administrator | Approve records across service points; other permissions require verification. | BR-003, BR-067 |
| Payroll administrator | Submit approved batches to Payroll. | BR-004, BR-038 |
| Operations employee | Beneficiary of pay entries and employee statements, not an identified OVPP operator. | BR-009, BR-012, BR-040 |
| Payroll | Receives approved earnings and confirms earning-code mappings and payroll-facing rules. | BR-038, BR-039 |

## Key Entities

| Entity | Definition and important attributes | References |
|---|---|---|
| Employee | Pay beneficiary identified on entries and statements; home service point is distinct from where work occurred. | BR-009, BR-010, BR-012 |
| Job | Work context that may supply ticket, customer, revenue and crew inputs; eligibility and source are unconfirmed. | BR-013, BR-017, BR-022 |
| WorkAssignment | Business abstraction for source work and its employee association; historical sources use this term for planned or performed work. Unmatched work needs follow-up. | BR-010, BR-013, BR-014, BR-068 |
| WorkActivity | Facts of work performed, including work type and applicable time, travel and other quantities. One activity can support multiple generated pay entries; its source representation requires confirmation. | BR-069–BR-072 |
| PayPeriod | Period number, start date, end date, due date and pay date. | BR-005 |
| PayBatch | Named group for one period and one service point; multiple batches can distinguish main and correction runs. | BR-006–BR-008 |
| PayStatement | An employee's batch-level aggregation and review state, with category and total amounts. At most one exists per employee per batch. | BR-012, BR-032–BR-034 |
| PayEntry | Employee-specific amount, pay type, work or allowance date, organizational context and applicable inputs. May be manual or generated. | BR-009, BR-013, BR-016–BR-018 |
| PayType | Classifies an entry, required inputs, statement category and payroll mapping. | BR-016, BR-017, BR-032, BR-039 |
| RateSchedule | Applicable rates or tiers used for calculations; current source, rates, dimensions and work-date history remain to be confirmed. | BR-020–BR-031 |
| ServicePoint | Organizational unit for batch scope, employee home grouping and approval authority; working and home contexts differ. | BR-002, BR-006, BR-010 |
| ServiceLine, Position, Area | Classifications used in pay context or applicable rate and payroll rules. Pay position can differ from held HR position, and historical area was described relative to work location. Rule-specific use and effective-date semantics require confirmation. | BR-009, BR-020, BR-021, BR-039, BR-073, BR-076 |
| PayApproval | Review decision associated with an entry, statement or batch, subject to authority; source-backed manual approval remains unresolved. | BR-034, BR-036, BR-037, BR-043 |
| PayrollSubmission | Submission of an approved batch to Payroll, retaining the responsible person and time. | BR-004, BR-038–BR-040 |
| JobCountIncentive | Monthly employee incentive based on qualifying job counts; eligibility, fractional counts, uplift and timing need policy confirmation. | BR-015, BR-059–BR-063 |

## Key Relationships and Boundaries

- Each batch belongs to one pay period and one service point; multiple batches can share that pair. Each employee has at most one statement per batch. A statement totals that employee's non-deleted entries. *(BR-006, BR-007, BR-012, BR-032, BR-033)*
- An entry identifies an employee and pay type and retains both home and working service-point context. Source-backed generation and manual entry are distinct paths. *(BR-009, BR-010, BR-013)*
- Approval can occur at entry, statement and batch levels. Submission is restricted to approved batches and closes their records for normal processing. *(BR-034, BR-037, BR-038)*
- Employee and customer master data are external dependencies. The technical boundaries and interfaces of the rebuild are not specified.

## Open Decisions

Infrastructure revenue basis, travel threshold equality and source-backed manual-entry approval remain disputed. Rates, rounding, rate history, payroll mappings, job-count incentive details, authorization and correction behavior also require owner review. See the [decision log](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/merge-conflicts.md) and [technical evidence](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/technical-evidence.md).
