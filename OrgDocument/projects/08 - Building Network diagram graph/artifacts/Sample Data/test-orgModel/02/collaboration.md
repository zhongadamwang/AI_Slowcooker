# Operations Variable Pay Collaboration

**Hierarchy Level**: 0<br>
**Source Requirements**: [BR-002]–[BR-004], [BR-006]–[BR-014], [BR-030], [BR-035]–[BR-044], [BR-068]–[BR-072]

## Purpose
Describe the draft interactions of the Operations Variable Pay software boundary at Level 0. The boundary type was confirmed as `software` by the project owner on 2026-11-26; the internal participants are conceptual, and no confirmed technical interface or deployment is implied. The source is [PRJ-02 requirements](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/requirements.md) and [project collaboration analysis](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/collaboration-diagrams.md).

## Collaborations

### Prepare, Review and Submit

The coordinator, manager, payroll administrator and administrator roles all enter the boundary through the same user-facing entry point, so they are shown as one external actor, Pay Administration User, to keep a single external interface (VR-1). Which role may perform which step is stated in the notes and the text below, not by separate actors.

```mermaid
sequenceDiagram
    %% Stereotypes: PayUser=actor, Payroll=actor | PayWorkspace=boundary, PayAdmin=control | PayEntry=entity, PayStatement=entity, PayBatch=entity
    participant PayUser as "Pay Administration User (Coordinator, Manager, Payroll administrator or administrator)"
    participant Payroll as "Payroll"

    %% Boundary: Operations Variable Pay
    box "Operations Variable Pay"
        participant PayWorkspace as "Pay Administration Entry Point"
        participant PayAdmin as "Pay Administration Process"
        participant PayEntry as "Pay Entry"
        participant PayStatement as "Pay Statement"
        participant PayBatch as "Pay Batch"
    end

    PayUser->>PayWorkspace: Prepare or correct entries, organize a batch and cut it off for approval
    PayWorkspace->>PayAdmin: Create entries, aggregate employee statements and apply cutoff
    PayAdmin->>PayEntry: Keep entries
    PayAdmin->>PayStatement: Keep employee statements
    PayAdmin->>PayBatch: Keep batch state
    PayWorkspace-->>PayUser: Present entries and employee statements
    PayUser->>PayWorkspace: Review within authority, approve statements and batch, then submit the approved batch
    PayWorkspace->>PayAdmin: Approve batch and submit
    PayAdmin->>Payroll: Submit earnings
    Note over PayUser,PayWorkspace: Coordinators prepare and cut off; managers review within assigned authority; a payroll administrator or administrator submits
    Note over PayUser,PayAdmin: After an authorized reopening, a corrected entry recalculates and reopens the affected statement and batch; reopening authority and changed-entry approval need confirmation
    Note over PayAdmin,Payroll: Submission closes the batch and its records for normal processing; acknowledgments, transport and retry behavior are not defined
```

After a change the affected statement and batch must be reviewed again; the approval of the changed entry itself remains subject to [CR-003](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/merge-conflicts.md#cr-003--approval-for-source-backed-manual-entries-original-q810). The cutoff and statement-approval sequence is provisional ([CR-005](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/merge-conflicts.md#cr-005--cutoff-and-approval-ordering)). An authorized administrator has broader approval authority; other administrator permissions remain unverified. A payroll administrator or administrator may submit the approved batch.

### Source Work and Exceptions

- Approved eligible work can generate entries, while manual entry is a separate path. The source application's eligibility rules and approved-source evidence require verification. *(BR-013, BR-043, BR-044)*
- Work unmatched to an employee is identified for coordinator follow-up, not silently turned into pay. *(BR-014)*
- Planned assignments and performed work facts have different meanings; the source record mapping and approval of separately reported activities require confirmation. One activity may support multiple entries. *(BR-068–BR-072, BR-077)*
- Payroll earning-code mappings, acknowledgments, transport and retry behavior are not defined by this business view. *(BR-038, BR-039)*

## Boundary Status

The Operations Variable Pay boundary is declared `software` (see [main.md](main.md)). It contains one boundary entry point, one control, and three entities (PayEntry, PayStatement and PayBatch, the entries, statements and batches the process keeps); none is decomposed yet, and `PayAdmin` remains a candidate when its internal interactions are modeled. The participants are conceptual and imply no technical deployment. The boundary rules hold in this diagram: only the Pay Administration User sends into the boundary (VR-1), it reaches the entry point first (VR-2), and no participant has been decomposed (VR-3).
