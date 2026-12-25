# CHG-001 — Entity Placement Rule Applied to the Skills and Model 01

**Date**: 2026-12-23
**Source**: [EDPS skills feedback: entity placement](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement.md) and its patch
**Status**: Applied; owner decision on master data applied the same day

## What Changed

1. **Skills.** The feedback's patch was applied unchanged. `edps-hierarchy-management` gains [entity placement](../../../../../.github/skills/edps-hierarchy-management/references/entity-placement.md), the rule's authority. `edps-hierarchy-validation` replaces HE-3 Entity Carry-Down with HE-3 Single Home and adds HE-4 Justified Exposure and HE-5 Cross-Boundary Relationship. `edps-compliance` 1.3.0 and the gate accept the new rules.
2. **Model 01** (EDPS Skill Development Process) was moved to the rule. Models 02 and 03 already passed.
3. **Organization master data** (owner decision, 2026-12-23). The root's shared classes are organization master data: they set up the fundamental concepts, the organization owns them, and any model at any level references them directly. The rule, `build_metadata.py` (`master_data` in `domain_classes`), `metadata_schema.py`, the HE checks and the map builder support this: `Organization` in the process root's Owner column marks master data, and a relationship to it is stated in the model of the class that uses it.

## Model 01 Decisions

| Class or relationship | Decision | Why |
|---|---|---|
| RequirementsSet, DomainConcepts, TaskBreakdown, ProjectRecord, OrgModel, AIAgentSkill, SkillCategory | Organization master data at the root, owned by the Organization | Owner decision. Each is used by two or more stages; the root collaboration now shows those reads, which the child diagrams already had |
| CheckReport | Home moved to 07 | Only Compliance and Validation writes or reads it. Its root participant and message were replaced by the stage's reads of OrgModel and AIAgentSkill |
| ModelFolder, UIModel | Home is 05 | Used by both 05/01 or 05/02 and 05/03 |
| UIModelEntry | Home is 05/02 | Written there; 05/03 draws it by name only |
| UIPrototype | Home moved to 05/03, as the folder holding that stage's artifacts | Only UI Prototyping used it; its participant was removed from 05's collaboration |
| Copies of a class | Removed; attributes merged into the home | One definition per class (HE-3) |
| Relationships | Each stated once: a relationship to master data in the model of the class that uses it; any other in the lowest model containing both homes, with a line under Relationships to Other Models in the models it left | HE-5, and no duplicate relationships on the map |
| Classes shown above their home | Listed under Exposed from Sub-Domains with the reason | HE-4 |
| Carry-Down Exclusions tables | Removed | Replaced by the rule |

## Effects

- `check_decomposition_coverage.py` passes HC-1, HC-2 and HE-1 to HE-5 for processes 01, 02 and 03, in strict mode.
- The root domain model holds only the seven master data classes and their relationships to each other.
- The org model map has no duplicate relationships. CheckReport and UIPrototype are no longer collaboration participants, so the map shows them as related-class chips rather than entities. Master data entities show the Organization as owner and are drawn in the root's boundary rather than beneath a stage's icon.

## Phase 0 Fixes (2026-12-23)

| Task | Skill or model | Change |
|---|---|---|
| T01 | edps-documentation-automation 1.3.0 | Step 6 writes self-contained domain models: move classes, never copy; master data referenced by name |
| T02 | edps-hierarchy-management 2.1.0 | `place_classes.py` places a process's classes by the rule (preview and apply) |
| T03 | edps-hierarchy-management schema 1.5 | `domain_exposed`, `master_data`; carry-down exclusions dropped (D4) |
| T04 | edps-orgmodel-update 1.3.0 | New classes go into their home model, at any level |
| T05 | edps-domain-alignentities, edps-model-integration 1.2.0 | Proposed classes carry their home |
| T06 | edps-org-model-map 2.7.0, format 2.2 | `class_homes`; attributes from a class's definition; chip and master data labels |
| T07 | edps-model-validatealignment 1.1.0 | Master data and `<model folder>:<Class>` references resolve (D3) |
| T09 | edps-hierarchy-validation, edps-org-model-map tests | Pass without this repository's orgModel |
| T10 | INDEX.md, skill-creator | Relative link; packages skip compiled files |

Model changes in this phase: orgModel 01's 05/02 domain model gained one `stated in` line, and the metadata of 01 and 03 moved to schema 1.5.

## Open for the Owner

- Process 01 has eight HE-3 warnings: 01/05 draws by name eight classes that only process 02 defines. Making them organization master data would clear them; the owner chose to keep them in process 02.

## Organization Master Data Across Processes (2026-12-23)

Owner decision: organization master data spans all processes regardless of level, and the classes a process root defines span all its sub-processes regardless of level. Choices: a new organization domain model, `OrgDocument/orgModel/domain-model.md`, holds organization master data; the classes shared by processes 01 and 03 are organization master data; a class defined in two processes is an HE-3 error.

- Nine classes moved to the organization's domain model: AIAgentSkill, DomainConcepts, HierarchyMetadata, OrgModel, OrgModelMapPage, ProjectRecord, RequirementsSet, SkillCategory, TaskBreakdown. Process 01's root now defines no classes; processes 01 and 03 reference them by name, and the organization's domain model states the relationships among them.
- Skills: the rule (Shared Classes), the checker (organization master data, process root classes, cross-process HE-3), metadata (no `Organization` owners inside a process), `place_classes.py --master` (moves classes to the organization's domain model), the map (the Organisation model shows the organization's domain model; master data owned by the Organization), the alignment validator (shared classes resolve from any boundary), and the text of the writing skills.
- UI prototype classes: process 02 keeps the nine classes it shares with 01/05; 01/05's copies were retired (owner decision). 01/05 draws by name only the ones its participants and its relationships to UIModel need.

## Sign-Off

The owner signed off Phase 0 on 2026-12-24 (T11).

## Feedback Round 2 (2026-12-24)

Source: [Feedback for the vendor, round 2](../Source%20Materials/Feedback%20for%20the%20vendor-round%202.md).

| # | Feedback | Fix |
|---|---|---|
| 1 | The placement tool drops text from the copies it removes | `place_classes.py` merges the entities-table row column by column: a fuller cell from another copy replaces the home's, requirement references of every copy are kept, and a wording it cannot merge is reported as `MANUAL` with the other copy quoted. Comments in class blocks are merged too (they were collapsed into one). The "Relationships to Other Models" heading gets a blank line before it when it is appended at the end of a file. |
| 2 | The alignment validator picks the wrong process root when a sub-folder has its own `hierarchy-metadata.json` | `alignment_loader.process_context` takes the outermost folder with a `hierarchy-metadata.json`, with a test. The owner's local fix can be replaced by this one. |
| 3 | A map test expects a process `01` | `RealSceneTest` checks every process in the index instead of looking up `01`; the map suite passes against an orgModel without process 01. |

## Feedback Round 3 (2026-12-24)

Source: [EDPS skills feedback, round 3](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement-round%203.md).

| # | Feedback | Fix |
|---|---|---|
| 1 | Text is lost when column headings differ | `place_classes.py` treats equivalent headings as one column (`Definition` and `What it is`; `Requirements`, `References` and `Source`; and others). Text under a heading the home's table lacks is reported as `MANUAL`, quoting the copy. |
| 2 | References are lost when the home's table has no reference column | A `Source` column is added to the home's table, with empty cells for the other rows. |
| 3 | Reference ranges are broken up; project ids are taken for references | A range (`R-010 to R-016`, `R-010–R-016`, `R-010..R-016`) is kept whole and covers the ids inside it; a project id stays with the reference it qualifies (`PRJ-01 R-003`), and a project id alone is not a reference. A cell takes another copy's text only when that copy adds wording, not only references. |
| 4 | A map test expects a process folder `01` | Already fixed in round 2 (commit 45ae661): the test checks every process in the index. Checked against an orgModel without folder 01 and with 03 renamed to 07: every map test passes. It now also skips, instead of failing, when the orgModel has no process. |

## Feedback Round 4 (2026-12-24)

Source: [EDPS skills feedback, round 4](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement%20-%20round%204.md).

| # | Feedback | Fix |
|---|---|---|
| 1 | An id with a two-part prefix (`SCOPE-ABC-001`) is cut to `ABC-001` | `REF_ID` allows any number of prefix parts, and a reference never starts right after a hyphen. A project id alone (`PRJ-02`) is still not a reference; one followed by letters (`PRJ-ABC-004`) is an ordinary id. Test added for two-part prefixes, ranges of them and their coverage. |

## Feedback Round 5 (2026-12-24)

Source: [EDPS skills feedback, round 5](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement%20-%20round%205.md).

| # | Feedback | Fix |
|---|---|---|
| 1 | A merged reference cell can mix references with and without a project | In the reference column, `place_classes.py` gives a reference that names no project the project of its model's `**Source Requirements**:` lines, so `PRJ-02 R-005` and an `R-005` from a PRJ-02 model are one reference. When the merged cell cites more than one project, each reference is written with its project (the first of a list is enough); one whose model names no project, or several, is reported as `MANUAL`. A cell of one project is left as written. |
| 2 | Suggested rule: when a process draws on more than one project, every reference names its project | New `edps-hierarchy-validation` rule HT-1 Project-Named References (WARNING), in a new group HT (Traceability). It reads Source Requirements lines and entities-table reference columns; a reference names its project directly or through an earlier reference in the same list. edps-orgmodel-update runs it on what it writes; `run_gate.py` knows the rule. Not yet scored by edps-compliance. orgModel 01, 02 and 03 pass. |

The reference helpers (`REF`, `ref_parts`, `ref_projects`, `model_project`, `table_column`) moved to `build_metadata.py`, shared by the placement tool and the checker.

## edps-compliance 1.4.0 (2026-12-24)

Owner request: improve edps-compliance after HT-1 was added.

- HT-1 Project-Named References is scored in Group D (now HC, HE and HT: 8 rules, 18 in all); report `schema_version` 1.3.
- Strict mode applies what its table said: a failed WARNING rule prevents `COMPLIANT`, and EP-3, EP-4 and HR-6 count as errors.
- Stale text fixed: HR-2, EP-2 and EP-4 link a sub-folder to its participant by the `%% Decomposition:` comment (folders are numbered only; EP-4 named a `%% decomposed:` annotation); HR-6 accepts metadata schema 1.2 to 1.5; HE-3 is ERROR / WARNING; EP-1 accepts any reference id, not only `[R-`.
- The skills README gives the rule count (18) and the imported groups.

## Feedback Round 6 (2026-12-24)

Source: [EDPS skills feedback, round 6](../Source%20Materials/EDPS%20skills%20feedback%20entity%20placement%20-%20round%206.md).

| # | Feedback | Fix |
|---|---|---|
| 1 | HT-1 misreads bracketed references (`PRJ-01 [R-001]`, `[R-001]–[R-007]`) | `REF` in `build_metadata.py` accepts a bracketed id at either end of a range and after a project id; a bracketed and a bare id are the same reference. Tests for the placement merge and for HT-1. `edps-diagram-generatecollaboration`'s templates write `PRJ-01 [R-001], [R-003]`, with a note on why. |
| 2 | The `edps-hierarchy-validation` description is 1,115 characters (limit 1,024) | Shortened to 758 characters. The cause was the HT-1 wording added in round 5, checked with the unit tests but not with `edps-integration-testing`'s `run_suite.py`, whose structure check sets the limit. The full suite now passes, 105 of 105, and it is run before a round is reported as done. |
