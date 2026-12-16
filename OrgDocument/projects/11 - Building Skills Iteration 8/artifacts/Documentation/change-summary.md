# Change Summary — PRJ-11 Building Skills Iteration 8

**Project**: PRJ-11
**Source**: [SKILL-REQ-001](../Source%20Materials/SKILL-REQ-001-decomposition-coverage-and-entity-allocation.md), decomposition coverage and entity allocation
**Branch**: `fix-decomposition-allocation` (T01–T14 committed and pushed; not merged to main)
**Prepared**: 2026-12-15, for the owner review in T15

## What the project fixed

Before this work, an orgModel could decompose one control and leave the others unexplained, and nothing recorded which participant owned each business class. The skills now ask for, store and check:

- **A disposition for every control**: `decomposed`, `planned`, `leaf-by-decision` or `out-of-scope`, with a rationale (SC-001, SC-002).
- **An owner for every business class**, with one business class per entity participant (SC-003).
- **Carry-down**: a class owned by a decomposed control appears in the child domain model, or the reason it doesn't is recorded (SC-004).

Validation, compliance scoring, the S10 gate, the navigator and the org model map all read the new records (SC-005 to SC-008).

## Skill changes

| Skill | Version | Task | Change |
|---|---|---|---|
| `hierarchy-management` | 2.0.0 (updated 2026-12-15) | T01–T04, T13 | Metadata schema 1.4: `disposition` and `rationale` per control, a top-level `domain_classes` map with each class's owner, and carry-down exclusions; schema 1.3 stays valid ([DD-001](../Analysis/design-decisions.md)–DD-003). `build_metadata.py` reads `%% Disposition:` comments, Owner columns and `## Carry-Down Exclusions`, keeps metadata-only dispositions, and reports STALE when diagram and metadata disagree (DD-004, DD-005). New `backfill.py` previews dispositions and class mappings and writes only with `--apply`. Decomposition asks for a disposition for every sibling control and lists every control in the parent's Sub-Processes table. `hierarchy-index.md` shows disposition counts and pending sub-models. S10 `gate.json` 1.3.0: the folder checks apply only when something is decomposed (DD-009) |
| `hierarchy-validation` | — (no version field) | T07 | New `check_decomposition_coverage.py` with rules HC-1 (every control has a disposition: ERROR strict, WARNING relaxed), HC-2 (disposition consistent with folders and links), HE-1 (each entity participant resolves to one class), HE-2 (each class has an owner) and HE-3 (carry-down). Classes of planned controls are reported as pending allocation |
| `edps-compliance` | 1.1.0 → 1.2.0 | T08 | The HC and HE rules count in the score (15 checks). COMPLIANT is withheld while HC-1, HE-1 or HE-3 fails. EP-5 reports disposition coverage and depth per model and level, as a metric only |
| `edps-workflow-orchestrator` | 2.0.0 | T09 | `run_gate.py` adds the `hierarchy_rules` check type. S10 needs HC-1 to pass (a warning under `rapid`). Tests for both added in `test_run_gate.py` |
| `edps-skill-navigator` | 3.0.0 → 3.1.0 | T09 | New "Pending decompositions" section: reads `hierarchy-index.md` and suggests decomposing planned controls, nothing for leaf-by-decision or out-of-scope |
| `documentation-automation` | 1.1.0 → 1.2.0 | T05 | Domain models carry an Owner column, carry down the classes of a decomposed control (or record an exclusion), and keep the class diagram separate from the participant summary |
| `orgmodel-update` | 1.1.0 → 1.2.0 | T06 | Applies the entity checks: entity references resolve to one class, new classes get an owner, aggregates are split into individual entities |
| `diagram-generatecollaboration` | 1.1.0 | T06 | Stereotype rules: Rule 5 (individual entities), and an advisory for a device or system typed `entity`; storage-named participants are named after the business class they hold |
| `org-model-map` | 2.5.0 → 2.6.0 | T10 | Map data format 2.1: planned controls drawn as placeholders, entities drawn under their owning sub-model, owners shown on entities |

Out of scope by decision 4: mapping one entity participant to a list of classes (R-043, R-048).

## orgModel changes

| Area | Change | Task |
|---|---|---|
| Dispositions | The 46 controls without one are recorded as `leaf-by-decision` ("one skill; not decomposed further (PRJ-10 DD-005)") by `%% Disposition:` comments; the 11 `%% Not decomposed:` lines are replaced; the 11 existing decompositions stay; nothing is planned (DD-006, DD-008) | T12, T13 |
| Sub-Processes tables | Rebuilt in 13 `main.md` files with Control, Sub-Process, Collaboration, Process Flow and Domain Model columns, so every control is listed | T13 |
| Class owners | Owner column on 87 classes in the domain models; a re-declared parent participant cannot own a class in the child, so the control that uses the class owns it (DD-007) | T12, T13 |
| Carry-down | `## Carry-Down Exclusions` for UIPrototype (01/05/03) and OrgModel (01/05/01) | T13 |
| Metadata | `hierarchy-metadata.json` for 01 and 03 at schema 1.4; `hierarchy-index.md` for 01, 02 and 03 and `hierarchy-index.json` refreshed | T13 |
| Map | `org-model-map.html` rebuilt (format 2.1): 50 entities, all owned, 0 placeholders | T14 |

## Results

| Check | Before (T11) | After (T14) |
|---|---|---|
| HC-1 (controls without a disposition) | 46 | 0 |
| HE-1 (unresolved entity participants) | pass | pass |
| HE-2 (classes without an owner) | 87 | 0 |
| HE-3 (carry-down gaps) | pass | pass |
| EP-5 disposition coverage | 19 % (11/57) | 100 % (57/57) |
| Compliance | NON_COMPLIANT | **COMPLIANT**, 15/15 with the PRJ-10 VR-1 exception carried forward (DD-010); 14/15 without it |
| S10 gate on 01, 02, 03 | not run | pass |
| Gate lint / test suite | 43/43, 104/104 | 43/43, 104/104; `test_run_gate.py` 39 OK; org-model-map tests 46 OK |

Reports: [acceptance before remediation](../Testing/acceptance-before-remediation.md), [hierarchy validation](../Testing/hierarchy-validation-report.md), [compliance](../Testing/compliance-report.md). Both T14 reports replace PRJ-10's as the latest.

## Owner decisions recorded

[disposition-decisions.md](../Analysis/disposition-decisions.md) (D1–D5) and [design-decisions.md](../Analysis/design-decisions.md) (DD-006 to DD-010): all remaining controls leaf-by-decision; owners as proposed; no new decompositions; S10 folder checks conditional; VR-1 exception carried forward.

## Open items

- `hierarchy-management` and `edps-workflow-orchestrator` kept version 2.0.0 although their behaviour changed; `hierarchy-validation` has no version field.
- The VR-1 exception (GitHub box in 01/01) remains open from PRJ-10.
- PR for `fix-decomposition-allocation` not yet opened; per the standing instruction, nothing is merged to main.
