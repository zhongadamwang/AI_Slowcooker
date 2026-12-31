# Change Summary — PRJ-16 Extract rules

**Project**: PRJ-16
**Sources**: [rules-description.md](../Source%20Materials/rules-description.md), [open-question-answers.md](../Source%20Materials/open-question-answers.md), [rules design](../Design/rules-design.md)
**Branch**: `extract-rules`, from `main` at a66aec8; pushed, not merged
**Prepared**: 2026-12-30, for the owner's sign-off in T14
**Signed off**: 2026-12-31 by the owner

## What the project built

The owner asked for the business rules and constraints to be saved in the orgModel with the other models, each traced to its original source, so that an AI agent can work from the orgModel without bringing source materials and analysis artifacts into its context unless allowed. Until now, the analysis skills kept rules only in project files, and 14 domain models held hand-written `## Business Rules` lists: 63 statements with no IDs, no sources and no checks. Use-case scripts and API errors restated conditions in their own words.

- **Where rules live.** Each model folder that has rules holds `rules.json` (for the checks) and `rules.md` (written from it, for people). A rule lives in the lowest model it governs and governs every model below it. The domain model keeps its `## Business Rules` heading with a one-line pointer to `rules.md`.
- **What a rule says.** A `BR-###` ID, unique across the orgModel and never reused; a title; a statement in plain business language, with no requirement IDs, project IDs or links; a kind (business rule, entity constraint, external constraint); a strength (*must* or *should*); what it applies to (the whole process, or the model's participants, entities, lifecycle transitions, use cases or operations); its sources; and its status. A retired rule stays in its file.
- **Sources are trace-only.** A source names a requirement, a document, an owner's decision, or says it is unknown and what was searched. A quote of up to 300 characters, copied exactly, can show the source's wording. No rule needs its source to be understood.
- **Cited, not restated.** Use-case scripts cite rules as `*(Rule: BR-###)*`, API errors as `rule_ref`, and lifecycles in a `**Transition rules**` line. A citation must name an active rule of its own model or an ancestor.
- **Checked.** `check_rules.py` checks every rules file and citation (RL-1 to RL-10): errors for a bad shape, a duplicate ID, a target not in the model, a missing source, a project reference in a statement and a bad citation; warnings for a rule that applies to nothing, the same statement in two models, an old-style Business Rules list and a link into a project's artifacts outside a trace place. The alignment round fails on its errors; `edps-orgmodel-update` runs it after applying rules; the lifecycle check runs it for transition citations (LC-9).
- **The context rule.** Stated once in the alignment contract (Section 3.6) and quoted in the orchestrator, the skill navigator and the orgModel's new README: work from the orgModel; open a project's source materials or analysis only to trace something, or when the user allows it. A test keeps the copies identical.
- **Extracted by a new skill.** `edps-rules-extract` proposes a project's rules from its sanitized requirements, requirements, goals, W5H analysis and domain concepts, with their homes, targets and sources, and the candidates judged not to be rules. The owner accepts; `edps-orgmodel-update` applies them with `apply_rules.py`, which writes nothing when any accepted proposal cannot be applied.

## Skill changes

| Skill | Version | Tasks | Change |
|---|---|---|---|
| `edps-rules-extract` | new, 1.0.0 (S47, Domain) | T03–T05, T11–T13 | SKILL.md (workflow 1–6); `rules_model.py` (`--check`, `--render`, `--next-id`); `apply_rules.py`; `check_rules.py` (RL-1 to RL-10); gate 1.0.0; 46 tests, including the context-rule copies and the gate |
| `edps-model-validatealignment` | 1.2.0 → 1.3.0 | T02, T05, T08, T12 | Contract 1.3.0 → 1.4.0 (Sections 3.5 rules and 3.6 trace references and the context rule; citations in the script template; `rules_model` in the report versions); the round reads rule findings, errors fail it; four rules fixtures (14 in all); 73 tests |
| `edps-orgmodel-update` | 1.6.0 → 1.7.0 | T04 | Rules section: apply accepted proposals, check, report; rules allowed in hierarchy-managed folders; summary rows |
| `edps-usecase-generatemodel` | 0.2.1 → 0.3.0 | T06 | Scripts cite rules instead of restating them |
| `edps-api-generatemodel` | 1.0.0 → 1.1.0 | T06 | Errors cite rules in `rule_ref`, checked and shown in a Rule column; the worked example has rules and citations; 19 tests |
| `edps-entity-lifecycle` | 1.0.0 → 1.1.0 | T07 | `**Transition rules**` line; LC-9 for its format and the cited rules; 69 tests |
| `edps-workflow-orchestrator` | 2.4.0 → 2.5.0 | T03, T08, T11 | S47 in the catalogue and the standard workflow after S06; the Context Rule section |
| `edps-skill-navigator` | 3.1.0 → 3.2.0 | T08 | The context rule |
| `edps-requirements-sanitize`, `-ingest`, `edps-goals-extract`, `edps-process-w5h`, `edps-domain-extractconcepts` | 1.1.0 → 1.1.1 | T11 | Hand their rules on to `edps-rules-extract` |
| `edps-integration-testing` | 2.0.0 → 2.0.1 | T11 | S47 in the standard archetype's list |
| Skills `INDEX.md`, `README.md` | INDEX 2.14.0 → 2.15.0 | T11 | Rows for `edps-rules-extract`; S00–S47 |

## orgModel changes

- **58 rules (BR-001 to BR-058) in 14 models**, from the 63 statements, classified with the owner (T09) and applied with `apply_rules.py` (T10): 43 kept as written, 15 restated to match their sources or stand on their own (two made *should*), and 5 left out (two duplicates, two design decisions, one covered by a parent rule). 55 rules have a found source; BR-019 and half of BR-044 are recorded as unknown, with what was searched.
- **The 14 Business Rules sections are pointers.** Nothing else in the domain models changed.
- **BR-048 revised** after the owner's review (T13), naming the model it relies on.
- **New `OrgDocument/orgModel/README.md`** stating the context rule for anyone, or any agent, opening the orgModel (T08).
- **Navigation rebuilt**: only the domain model text carried in each level changed.

Alignment, hierarchy validation and the lifecycle check give the same results as before the migration. The rules check has no errors and four warnings, links into project artifacts in `01/main.md`, `01/test-case-list.md` and `02/main.md` that predate the trace-only rule and stay as they are (OQ-4).

## Decisions along the way

| Decision | Where recorded |
|---|---|
| Rules per model folder with the domain section as a pointer; organizational rules only, project constraints stay in goals; trace-only sources with optional quotes; checked trace-only references and a stated context rule; migrate all 14 sections; scripts and API errors cite rules, lifecycles may; a new skill, applied by `edps-orgmodel-update` | [open-question-answers.md](../Source%20Materials/open-question-answers.md) (OQ-1 to OQ-7) |
| D-1 one ID sequence across the orgModel; D-2 keep the heading with a pointer; D-3 checks in `check_rules.py`, called by the round and the writer; D-4 the context rule in the orchestrator, the navigators and the orgModel's README; D-5 text checks only for trace-only references | [Rules design](../Design/rules-design.md) Section 12, T01 |
| The classification of the 63 statements, and ten decisions on doubtful ones, all as recommended | [rule-classification.md](../Analysis/rule-classification.md), T09 |
| The rules read correctly and an agent answers from the orgModel alone; BR-048 to name its model | [rules-review.md](../Testing/rules-review.md), T13 |

## Requirements and goals

All 24 requirements are covered by completed tasks ([task breakdown](../Analysis/task-breakdown.md)). The six success criteria are met:

| Goal | Evidence |
|---|---|
| SC-001 Each model's rules in `rules.md`/`rules.json` with ID, statement, kind, targets and source, in the lowest model | 14 pairs of rules files in the orgModel; RL-3 resolves every target in its model (T10) |
| SC-002 A generic skill extracts rules with sources and stable IDs; the writer applies them; gated, catalogued, in the suite | `edps-rules-extract` 1.0.0, S47; `apply_rules.py`; the gate passes on this project's proposal and fails on broken ones (T03, T04, T11) |
| SC-003 Scripts and API errors cite rules; the round checks rules and references; lifecycles may cite rules | Citations and RL-8 in the worked example and fixtures; LC-9 (T05–T07, T12) |
| SC-004 Trace-only references checked; a stated context rule | RL-5 and RL-10; contract Section 3.6 quoted in four places, kept equal by a test (T05, T08) |
| SC-005 All 14 sections migrated, sources traced or stated unknown, other models unchanged, suite passes | 63 statements accounted for; alignment, hierarchy and lifecycle results unchanged; suite passes with and without the orgModel (T10, T12) |
| SC-006 The owner confirms the rules read correctly and an agent answers from the orgModel alone | Five questions answered correctly from 17 orgModel files and no project file; the owner confirmed (T13) |

## Known limits

- **Two sources unknown.** BR-019 and half of BR-044 have no source in the skills or project records; they are kept as the practice they record.
- **Citations are optional and new.** No orgModel use-case script, API model or lifecycle cites a rule yet; this orgModel has no use-case or API models, and its lifecycles' transitions were written before rules had IDs.
- **The navigator does not show rules.** The process navigator shows a model's domain model, now with the pointer; the `rules.md` link opens the file itself. A Rules tab would be a later change.
- **Four old links remain.** The RL-10 warnings above stay until someone decides to move those links into trace places.

## Effort

| | |
|---|---|
| Estimated (PERT, T01–T14) | 20.14 person-days; about 3–9 hours at the recorded pace |
| Actual (T01–T14) | about 5½ hours on 2026-12-30, plus the owner's reviews |

## Checks at close

- `run_suite.py`: 141/141, also in a copy of `.github` with no orgModel; gate lint 48/48; the S47 gate passes on this project's proposal.
- Tests: `edps-rules-extract` 46, `edps-model-validatealignment` 73 (all 14 fixtures match), `edps-entity-lifecycle` 69, `edps-api-generatemodel` 19.
- Every rules command in the `edps-rules-extract`, `edps-orgmodel-update`, `edps-api-generatemodel` and `edps-entity-lifecycle` SKILL.md files runs; `rules-proposal.md` and the example's `api-model.md` match a fresh render.
