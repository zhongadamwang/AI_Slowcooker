# 02 - Operations Variable Pay

**Level**: 0  
**Parent Process**: Root  
**Archetype**: hierarchical  
**Last Updated**: 2026-11-26
**Status**: Draft, based on PRJ-02 analysis; financial policy and process decisions remain open.

## System Boundary

- **Boundary ID**: `BND-00-OperationsVariablePay`
- **Boundary Type**: `software`
- **Rationale**: Declared by the project owner on 2026-11-26. The boundary is the Operations Variable Pay application being rebuilt under PRJ-02. Coordinators, managers, payroll administrators and administrators use it, and Payroll receives approved earnings from it. Its technical interfaces and internal design remain to be confirmed.
- **Hierarchy Path**: `.`
- **Parent Boundary ID**: none (root)

## Business Model Overview
Operations variable pay administers variable compensation for operations employees: preparation or generation of entries, employee statements, review, batch approval and payroll submission. The model describes business concepts and responsibilities, not a confirmed implementation or approved pay policy.

## Requirements Source
The [PRJ-02 business requirements](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/requirements.md) and [domain concepts](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/domain-concepts.md) synthesize the available source material. The [conflict and decision log](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/merge-conflicts.md) records decisions still needed from business and Payroll.

## Process Scope
The draft scope includes eligible source-work generation, manual entry and corrections, period and service-point batches, employee statements, approval and payroll submission. Employee and customer master-data ownership remains outside this process. Technical interfaces, system boundaries, correction handling and final release scope remain to be confirmed.

## Business Context
Service points and payroll use this workflow to manage variable pay for operations staff.

## Key Stakeholders
Coordinators prepare and correct entries; managers review records within their assigned service points; administrators have broader approval authority; payroll administrators submit approved batches. Employees are pay beneficiaries, while Payroll consumes earnings and confirms payroll-facing rules. Actual permissions and policy ownership remain to be verified.

## Process Flow
See [process.md](process.md).

## Collaborations
See [collaboration.md](collaboration.md).

## Domain Model
See [domain-model.md](domain-model.md).

## Sub-Processes
None have been decomposed yet. `PayAdmin` (Pay Administration Process) is the only control and an eligible candidate. See the [Process Hierarchy Index](hierarchy-index.md).

## Test Coverage
See [test-case-list.md](test-case-list.md).

## Folder Contents
- [Vocabulary](vocabulary.md) - Draft process terminology and open policy distinctions.
- [Test cases](test-cases/main.md) - Individual process verification cases, not yet authored.
- [Update summary](../../projects/02%20-%20OVPP%20Rebuild/artifacts/Analysis/orgmodel-update-summary.md) - Applied analysis, validation and follow-up.
