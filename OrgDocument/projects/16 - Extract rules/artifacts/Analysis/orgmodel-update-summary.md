# OrgModel Update Summary

**Project**: 16 - Extract rules  
**Generated**: 2026-12-30T00:00:00Z  
**Process Models**: 01 - EDPS Skill Development Process, 02 - UI Prototype Skill Development, 03 - Org Model Maintenance and Viewing (`OrgDocument/orgModel/`)  
**Source Analysis**: [rules-proposal.json](rules-proposal.json) ([rules-proposal.md](rules-proposal.md)), built from the approved [rule classification](rule-classification.md)  
**Accepted by**: the developer in solo mode, 2026-12-30, by accepting the classification and its ten decisions

## Changes Applied

### Structure Updates
- [x] No folders created; 14 existing model folders gained `rules.json` and `rules.md`
- [x] Every other model document preserved

### Document Updates
- [x] **rules.json / rules.md**: 58 rules (BR-001 to BR-058) in 14 models, written by `apply_rules.py` and rendered from the JSON
- [x] **domain-model.md**: the `## Business Rules` list in each of the 14 models replaced by the pointer to `rules.md`; nothing else in the file changed
- [ ] **main.md**, **process.md**, **collaboration.md**, **vocabulary.md**, **test-case-list.md**: not changed

### Validation Results
- [x] Entity references: 0 HE-1 errors; 1 HE-2 note and 8 HE-3 warnings, all as before this update
- [x] Entity lifecycles: 6 lifecycles, 0 LC errors, 0 LC warnings
- [x] Rules: 58 added, 0 revised, 0 retired; 0 RL errors, 4 RL warnings (details below)
- [x] Cross-model alignment: the round over the whole orgModel gives the same output as before this update
- [x] Navigation rebuilt (`build_navigation.py --refresh`): 14 levels; only the domain model text carried in each level changed

### Rules

| Model | Rules | Changelog note |
|---|---|---|
| 01 | BR-001 to BR-005 | BR-004 restated: the old wording was vague |
| 01/01 | BR-006 to BR-010 | BR-008 restated to match its source |
| 01/02 | BR-011 to BR-014 | BR-014 made *should*: sanitizing is an optional step |
| 01/03 | BR-015, BR-016 | The statement that this stage never edits the org model is left out: BR-005 in 01 governs it |
| 01/04 | BR-017 to BR-020 | BR-019 kept with no source found |
| 01/05 | BR-021 to BR-023 | |
| 01/05/01 | BR-024 to BR-029 | |
| 01/05/02 | BR-030 to BR-034 | BR-032 made *should*; BR-033 restated to allow classes shared with the process |
| 01/05/03 | BR-035 to BR-039 | |
| 01/06 | BR-040 to BR-044 | BR-040 to BR-043 restated to match their sources; half of BR-044 has no source |
| 01/07 | BR-045 to BR-048 | BR-047 and BR-048 restated to stand on their own |
| 01/08 | BR-049 to BR-052 | BR-049 restated to match the orchestrator |
| 02 | BR-053, BR-054 | Restated in plain words; four statements left out: two repeat rules of 01/05/03, two were design decisions |
| 03 | BR-055 to BR-058 | BR-055 restated to stand on its own |

All 63 statements are accounted for: 58 migrated, 5 left out and listed under `not_rules` in the proposal.

**Found while migrating.** The classification recorded BR-037 ("regenerate, don't flag") as having no source in the skills. Its source is the UI prototype project's requirement R-629a and decision D-11, and `rules.json` cites them. Two rules now have an unknown source, in full or in part: BR-019 and half of BR-044.

| Severity | Location | Finding | Fix |
|---|---|---|---|
| RL-10 warning | `01/main.md:71` | Link into a project's `artifacts/Changes/` outside a trace place | Leave for now: the change history link predates the trace-only rule |
| RL-10 warning | `01/main.md:75` | Link into a project's analysis (model inventory) | Same |
| RL-10 warning | `01/test-case-list.md:18` | Link into a project's analysis (model inventory) | Same |
| RL-10 warning | `02/main.md:24` | Link into a project's analysis (design decisions) | Same |

The four warnings were there before this update (T05). Moving them into trace places is not part of this project (OQ-4: existing source lines are not rewritten).

## Next Steps
- T11: the gate and the catalogue rows for `edps-rules-extract`
- T12: fixtures and tests across the skills
- T13: owner review, including an agent answering questions from the orgModel alone
