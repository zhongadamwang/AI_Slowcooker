# Pending OrgModel Updates

**Folder**: `OrgDocument/orgModel/03 - Cementing Service Operations/01-EServiceExpressOperationsBoundary/`
**Generated**: 2026-11-19T18:30:00Z
**Last Updated**: 2026-11-28
**Source Analysis**: `domain-concepts.json`, `domain-alignment.json`, `model-integration.json`, `orgmodel-update-plan.md` and the answered [integration decision questionnaire](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Source%20Materials/integration-decision-questionnaire-answered.md) (PRJ-01)
**Guard Triggered By**: `hierarchy-metadata.json` found at `OrgDocument/orgModel/03 - Cementing Service Operations/01-EServiceExpressOperationsBoundary/hierarchy-metadata.json`

This folder is managed by an EDPS hierarchy, so `orgmodel-update` deferred `main.md`, `process.md`, and `domain-model.md` to `documentation-automation`. That skill has since applied the accepted additions, so the proposed content below is resolved. What remains are the cross-artifact discrepancies that need an owner decision.

## Proposed Additions — Status

| Item | Plan reference | Applied to | Status |
|------|----------------|------------|--------|
| Seven first-release entities (Job, RecipePackage, ProcedureStep, UnitAssignment, PressureProfile, WITSConfiguration, DeliveryVerification) | IP-001 to IP-007 | [domain-model.md](domain-model.md) | Applied |
| First-release relationships | IP-009 | [domain-model.md](domain-model.md) | Applied, cardinalities still need domain-owner validation |
| `ActualVolume` | IP-008 | None | Deferred to a later release |
| Canonical vocabulary | IP-010 | [vocabulary.md](vocabulary.md) | Applied |
| Outbound first-release workflow | IP-011 | [process.md](process.md) | Applied |
| `main.md` reconciliation | orgmodel-update-plan | [main.md](main.md) | Applied |
| Process-level test references | orgmodel-update-plan | [test-case-list.md](test-case-list.md) | Applied, all planned and not executed |

## Open Items Found While Applying

These cross-artifact discrepancies were not resolved silently. Route requirement changes through `change-management`:

1. **Reconnect assignment — resolved by [REQ-CHG-001](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-19-REQ-CHG-001-unit-reconnect-assignment.md)**: the assignment is restored automatically and the supervisor reviews the unit's targets. The review mechanism is still unspecified, and Operations has not confirmed.
2. **PLC cache — resolved by [REQ-CHG-002](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-19-REQ-CHG-002-recipe-cache-limit.md)**: R-038 now applies to the 40 KB SCMDC recipe receive cache. The I&C Developer must still confirm that the SCMDC-to-PLC leg does not constrain the recipe (task T08).
3. **High-test range**: Q3 confirms 8–15 MPa inclusive. R-060 still lists endpoint inclusion as open.
4. **Evidence gaps**: Q4 gives no authoritative mapping source or version. Q6 marks the WITS index collision resolved without citing the interface specification. Q7 gives no measured results.
5. **Release naming**: Q9 says "later release" for actuals and corrections. Earlier project documents say "second release".
6. **Owner answers (2026-11-25)**: applied through [REQ-CHG-003](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-25-REQ-CHG-003-shared-table-delivery.md), [REQ-CHG-004](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-25-REQ-CHG-004-baseline-answer-clarifications.md) and [REQ-ADD-001](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-25-REQ-ADD-001-job-status-confirmed-started.md). The process, collaboration, domain model, vocabulary, use cases (UC-003 and UC-006 rewritten, UC-011 added), test list and UI model changed. Still open: table names, who sets Started and the status flag numbers, and how the as-built Ready relates to Confirmed. (Later answers resolved the open items, see items 7 to 9.)
7. **Owner answers (2026-11-26)**: applied through [REQ-CHG-005](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-26-REQ-CHG-005-status-pending-limit-index.md). The pre-confirm status is Pending (the as-built Ready stays), Pumping Completed is added, the change-request prompt and the SCMDC notice are later phase, the 30-step limit (the steps after the 30th are dropped with a warning), the new Rate Source writes index 23 while index 22 stays. The process, collaboration, domain model, vocabulary, use cases (UC-006 renamed Check Saved Package), test list and UI model changed.
8. **Owner answers, round 3 (2026-11-26)**: applied through [REQ-CHG-006](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-26-REQ-CHG-006-step-drop-started-ready.md). A unit over 30 steps drops the steps after the 30th with a supervisor warning and confirmation stays allowed (this replaces the blocking assumption), Started is set on the HMI by the Field Operator, and Ready (5) is the last status before the server. The status order is Pending, Confirmed, Started, Pumping Completed, Ready, Transmitted. Still open: the place of InProgress in the order. (Later answers resolved this, see item 9 and item 10.)
9. **Owner answers, round 4 (2026-11-26)**: applied through [REQ-CHG-007](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-26-REQ-CHG-007-status-flags-read-only.md). Flag values Pending 11, Confirmed 12, Started 18 and Pumping Completed 19, and Job Set Up and the package are read-only from Pumping Completed on, including in Ready and Transmitted. The dropping of steps after 30 was restated, with no change. The process, domain model, vocabulary, test list, use cases and UI model changed.
10. **Owner answers, round 5 (2026-11-26)**: applied through [REQ-CHG-008](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-26-REQ-CHG-008-inprogress-deprecated-tables.md). InProgress is deprecated from this scope, SCMDC and Controls confirmed the status values (reported by the owner) and translate their events to them in notices, JobProcedure holds the confirmed package and JobProgress holds the notices from SCMDC and Controls. The process, collaboration, domain model, vocabulary, test list, use cases, UI model and child boundary changed.

## Human Action Required

- [x] Reconcile the process, collaboration and domain models and their child boundaries with [REQ-CHG-009](../../../projects/01%20-%20Data%20Collector%20-%20eService%20Recipe%20data%20exchange/artifacts/Changes/2026-11-27-REQ-CHG-009-ui-review-release-one.md): no event notification to eService Express in release one; known post-start unlock issue; unequal allocation; pumping-stage-only scope; HMI operational fallback and external approval. Re-run documentation-automation for hierarchy-owned files. Done 2026-11-28 together with REQ-CHG-011 and SCOPE-CHG-001: process, collaboration, domain model, vocabulary, test list and main.md at this level, and the affected child-boundary files; the documentation-automation, hierarchy-validation, orgmodel-update and diagram gates pass, and alignment ROUND-008 passed.
- [x] Update affected use-case scripts and UI models through their owning skills, then run a fresh model alignment round. The existing PASS predates the changed requirements and does not establish requirements consistency.
  - [x] UI model revised to v2.0 on 2026-11-28 (REQ-CHG-011, SCOPE-CHG-001); `ui-generatemodel` gate passed. UC-009 was first marked `[DEFERRED]` in both entries, then removed from them in v2.1.
  - [x] Use-case model revised to v2.0 on 2026-11-28 (UC-001 to UC-009 and UC-011 updated, UC-009 status `deferred`), and the RecipeWorkflow child use-case model to v2.0; `usecase-generatemodel` gate passed for both boundaries.
  - [x] Fresh model alignment round run on 2026-11-28: ROUND-006 was INVALID_INPUT (the UI model cited the `UC-009 [DEFERRED]` placeholder); after UI model v2.1 removed it, ROUND-007 passed. The validator checks entity, actor, boundary and use-case references only; it does not check process content or requirement consistency. After the process, collaboration and domain models were reconciled, ROUND-008 passed.
- [x] Pressure source, displacement and split rules decided (REQ-CHG-011); unit-assignment changes stay deferred (SCOPE-CHG-001).
- [x] REQ-CHG-001 confirmation no longer needed: superseded by SCOPE-CHG-001 (reconnect behavior deferred, R-085).
- [ ] Get the I&C Developer to confirm the PLC leg for REQ-CHG-002 (T08)
- [ ] Review the applied domain model cardinalities and attribute lists with the domain owner
- [ ] Review the applied process flow, vocabulary, and test list with the process owner, Controls, and Operations
- [x] Get the application owner (Adam), SCMDC and Controls to confirm the open items listed in item 6 above (resolved by items 7 to 10)
- [ ] Delete this file once all items are resolved
