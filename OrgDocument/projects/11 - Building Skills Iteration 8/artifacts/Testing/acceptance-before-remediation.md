# Acceptance Run Before Remediation

**Project**: PRJ-11 Building Skills Iteration 8
**Task**: [T11](../../tasks/T11-acceptance-run-before-remediation.md)
**Date**: 2026-12-15
**Commit**: `bf318ab` (branch `fix-decomposition-allocation`), with the orgModel unchanged since the baseline audit
**Baseline**: [requirements.md, Baseline](../Analysis/requirements.md#baseline-audit-of-orgdocumentorgmodel-at-db0cbcf-2026-12-14)

The new rules and tools from T01–T10 were run on this branch's orgModel before any remediation. Every result matches the baseline and the expected acceptance results in SKILL-REQ-001 section 4 (R3, R5). No count differs, so there is no difference to explain.

## Summary

| Check | Expected | Result | |
|---|---|---|---|
| HC-1 Control Disposition Coverage | 46 controls with no disposition | 46 (43 in 01, 3 in 03) | ✅ |
| HE-1 Entity Participant Resolves | No failure | PASS in 01, 02 and 03 (73 entity participants, all matched by name) | ✅ |
| HE-2 Entity Ownership | Every business class with no owner | 87 classes reported (82 in 01, 5 in 03) | ✅ |
| Compliance status | Not COMPLIANT | NON_COMPLIANT (strict); relaxed still not COMPLIANT | ✅ |
| Schema 1.3 metadata | Validates | 01, 02, 03 all `valid` | ✅ |
| Backfill preview | 11 decomposed, 46 planned, writes nothing | 11 decomposed, 46 proposed planned; `git status` unchanged | ✅ |
| Gate lint | Passes | 43/43 gates clean | ✅ |
| Integration suite | Passes | 104/104 checks passed | ✅ |

## Commands

```bash
python3 .github/skills/edps-hierarchy-validation/scripts/check_decomposition_coverage.py OrgDocument/orgModel/01 OrgDocument/orgModel/02 OrgDocument/orgModel/03
python3 .github/skills/edps-hierarchy-management/scripts/metadata_schema.py OrgDocument/orgModel/<NN>/hierarchy-metadata.json
python3 .github/skills/edps-hierarchy-management/scripts/backfill.py --plan <scratch>/plan.json OrgDocument/orgModel/01 OrgDocument/orgModel/03
python3 .github/skills/edps-workflow-orchestrator/scripts/run_gate.py --lint
python3 .github/skills/edps-integration-testing/scripts/run_suite.py
```

The backfill plan was saved to a scratch folder outside the repository; `git status --porcelain` was the same before and after the preview.

## hierarchy-validation: HC and HE Rules (strict mode)

| Process | HC-1 | HC-2 | HE-1 | HE-2 | HE-3 |
|---|---|---|---|---|---|
| 01 | FAIL, 43 errors | PASS | PASS | FAIL, 82 warnings | PASS |
| 02 | PASS | PASS | PASS | PASS, 1 info | PASS |
| 03 | FAIL, 3 errors | PASS | PASS | FAIL, 5 warnings | PASS |

Model 02 has no collaboration diagram of its own (it points to 01/05/03 and 01/05/02), so it has no controls to check. Its one HE-2 info says its 12 classes have no participants to own them, so ownership is not checked there.

### HC-1: controls with no disposition, by model

| Model | Controls with no disposition | Controls |
|---|---|---|
| 01/01 | 5 | ProjectSetup, PlanningTracking, StatusReporting, IssueCreateUpdate, IssueSync |
| 01/02 | 6 | Sanitize, Ingest, Merge, GoalsExtraction, W5HAnalysisStep, ScopeMinimization |
| 01/03 | 3 | ConceptExtraction, EntityAlignment, ConceptProposal |
| 01/04 | 3 | TaskDerivation, EffortEstimation, ScheduleBuilding |
| 01/05/01 | 5 | DiagramGeneration, HierarchyManagement, DocumentationAutomation, MigrationTools, OrgModelMapBuild |
| 01/05/02 | 3 | UseCaseModeling, UIModeling, AlignmentValidation |
| 01/05/03 | 6 | InventoryGeneration, LayoutGeneration, MockupGeneration, FlowGeneration, DocumentAssembly, FeedbackDiscussion |
| 01/06 | 6 | ChangeRecording, ImpactAnalysis, ProcessMergePlanning, TopRequirementsUpdate, IntegrationPlanning, OrgModelUpdate |
| 01/07 | 3 | HierarchyValidationCheck, ComplianceCheck, SuiteTesting |
| 01/08 | 3 | SkillNavigation, WorkflowOrchestration, SkillCreation |
| 03 | 3 | ModelUpdate, MetadataRefresh, MapBuild |
| **Total** | **46** | |

Models 01 and 01/05 have none: every control there is decomposed (8 and 3). This is the baseline's list: every control in 01/01–01/04, 01/05/01–01/05/03, 01/06–01/08 and 03.

### HE-2: business classes with no owner, by model

| Model | Classes | Model | Classes |
|---|---|---|---|
| 01 | 8 | 01/05/01 | 9 |
| 01/01 | 6 | 01/05/02 | 8 |
| 01/02 | 6 | 01/05/03 | 9 |
| 01/03 | 5 | 01/06 | 8 |
| 01/04 | 4 | 01/07 | 8 |
| 01/05 | 6 | 01/08 | 5 |
| | | 03 | 5 |

Total 87. No domain model has an Owner column yet (baseline: 0 classes with a recorded owner), so every business class is reported.

## edps-compliance (scoring 1.2.0)

Group D was imported from the results above, following the skill's Step 4b and status rules:

- **Strict mode**: HC-1 gives 46 errors. Errors > 3, so the status is **NON_COMPLIANT**.
- **Relaxed mode**: HC-1 becomes 46 warnings, but a failing HC-1 still prevents COMPLIANT; HE-2 is a failing warning too. The status cannot be COMPLIANT in either mode.

### EP-5 Decomposition Coverage

| Level | Controls | Decomposed | Other disposition | Disposition coverage | Depth coverage |
|---|---|---|---|---|---|
| 0 (01, 03) | 11 | 8 | 0 | 73 % (8/11) | 100 % (8/8) |
| 1 | 32 | 3 | 0 | 9 % (3/32) | 100 % (3/3) |
| 2 | 14 | 0 | 0 | 0 % | n/a |
| **All** | **57** | **11** | **0** | **19 % (11/57)** | **100 % (11/11)** |

Depth coverage is 100 % only because nothing is recorded as planned yet; disposition coverage shows the 46 undecided controls. Once T13 records the dispositions, disposition coverage becomes 100 % and depth coverage falls to reflect the planned controls.

## Backfill Preview

| Process | Controls | Decomposed | Proposed planned | Entity participants | Matched |
|---|---|---|---|---|---|
| 01 | 54 | 11 | 43 | 68 (23 re-declared from a model above) | 68 by name |
| 03 | 3 | 0 | 3 | 5 | 5 by name |
| **Total** | **57** | **11** | **46** | **73** | **73** |

The preview marks every proposal as unconfirmed. A proposed `planned` is a starting point for T12, where the model's owner decides each disposition and writes its rationale.

## Next

T12 (owner decisions on dispositions and ownership) starts from this preview and these HE-2 lists.
