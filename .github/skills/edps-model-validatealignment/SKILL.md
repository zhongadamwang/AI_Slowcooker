---
name: edps-model-validatealignment
description: Validate that a boundary's domain, use-case, UI and API models agree on the entities and system boundaries they reference, and that its API model's operations match the messages other systems send it, at the end of every modeling round. Runs a deterministic validator over the real boundary folders and reports PASS, NEEDS_CLARIFICATION, or INVALID_INPUT with item-level findings and clarification questions. Owns the shared cross-model alignment contract. Use after edps-usecase-generatemodel, edps-ui-generatemodel or edps-api-generatemodel has run, after any model in a boundary was edited, when resuming a project to check whether an earlier PASS is stale, or when asked whether the models are aligned. Does not generate models itself.
license: MIT
metadata:
  version: 1.2.0
  last-updated: "2026-12-24"
---

# Model Validate Alignment

Checks that the models of one or more boundaries are consistent with each other, by running a validator script over the boundary folders. A modeling round is only aligned when that script reports `PASS`; reading the models and concluding they look consistent is not a validation.

This skill owns the shared contract the modeling skills implement against: [`references/cross-model-alignment-contract.md`](references/cross-model-alignment-contract.md). Read it when you need the reference shapes, the boundary-typing rule, or the round lifecycle in full.

## Inputs

- The boundary folders in the round's scope. A boundary folder holds `main.md` (with a `## System Boundary` section) and, alongside it, `domain-model.md`, `use-case-model.json` with its `use-case-scripts/`, and where applicable `ui-model.json`, `api-model.json`, `collaboration.md` and `rules.json`.
- A round ID that has not been used before in this project (for example `ROUND-003`).
- The project's `artifacts/Analysis/` folder, where reports are written.

## Workflow

Run every command from the repository root.

### 1. Validate the round

```bash
python3 .github/skills/edps-model-validatealignment/scripts/validate_alignment.py \
    --round-id ROUND-003 \
    --root "OrgDocument/orgModel/[NN]" \
    --output-dir "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis"
```

`--root` validates every boundary at or below that folder. A boundary whose `main.md` declares no `Boundary ID` gets its path below the root (for example `01/02`) as its id, never its folder name, because numbered folder names repeat at every level. To validate specific boundaries only, pass `--scope <boundary folder>` once per boundary instead.

The script writes, in the output folder:
- `alignment-report-[round-id].md` and `.json` — the round report. Reports are never overwritten; the script refuses to reuse a round ID for a different result.
- `alignment-status.json` — the latest round's status and the model versions it validated. The S39 completion gate reads this file.

### 2. Act on the status

| Status | Exit code | Meaning | What to do |
|---|---|---|---|
| `PASS` | 0 | Every check held | The round is aligned. Report it and continue |
| `NEEDS_CLARIFICATION` | 1 | Something is genuinely undecided: an undeclared `boundary_type`, or a reference a generator marked `[UNRESOLVED` | Put the report's clarification questions to the user (in solo mode, answer them explicitly in the stated role). Record the answer in the owning document, then validate again under a new round ID |
| `INVALID_INPUT` | 2 | A model is missing, unreadable, or contradicts another | Fix or regenerate the model each finding names, using the owning skill, then validate again under a new round ID |

Never report a round as aligned on any status other than `PASS`, and never resolve a finding by editing the report. A round cannot move from `NEEDS_CLARIFICATION` to `PASS` without a new validator run against the updated files. This holds in every collaboration mode and workflow archetype: solo self-attestation and the `rapid` archetype do not apply to alignment.

### 3. Check an earlier PASS before relying on it

A `PASS` describes the files as they were when the round ran. Before treating an earlier round as still valid (on resume, or before starting the screen pipeline), run:

```bash
python3 .github/skills/edps-model-validatealignment/scripts/validate_alignment.py \
    --check-stale "OrgDocument/projects/[NN] - [Project Name]/artifacts/Analysis/alignment-report-ROUND-003.json"
```

Exit code 0 means the report still holds. Exit code 3 means it is stale: either it was not `PASS`, or a model in its scope changed since. A stale round needs a fresh validation under a new round ID.

## What the validator checks

For each boundary in scope:

| Check | Result when it fails |
|---|---|
| `main.md` declares `boundary_type` as `software` or `non-software` (an absent or `unknown` type is never defaulted) | `NEEDS_CLARIFICATION` |
| `domain-model.md` and `use-case-model.json` exist and can be read | `INVALID_INPUT` |
| The use-case model's own `boundary_ref` agrees with `main.md` | `INVALID_INPUT` |
| Each use case's primary actor is defined in that model, its `boundary_ref` is this boundary, and its script file exists | `INVALID_INPUT` |
| Every entity ID a script or use case cites (`E-###`) is defined in this boundary's `domain-model.md` | `INVALID_INPUT` |
| No script in a non-software boundary has a `## UI References` section | `INVALID_INPUT` |
| A non-software boundary's UI model has no entries | `INVALID_INPUT` |
| Each UI model entry's `boundary_ref` is this boundary, its `domain_entity_refs` resolve in this boundary's domain model (by ID or name), as a class shared with the whole process (organization master data, or a class of the process root), or as a qualified `<model folder>:<Class>` in the model it names, and its `source_use_case_refs` resolve in this boundary's use-case model | `INVALID_INPUT` |
| A software boundary with an `automated` actor has `api-model.json` and `collaboration.md`; no other boundary has an API model (contract Section 2.3) | `INVALID_INPUT` |
| Each API operation's `boundary_ref` is this boundary, its callers are `automated` actors of this boundary, it names at least one use case of this boundary, and its entity references (`reads`, `changes`, fields' `entity_ref`) resolve as UI entries' do | `INVALID_INPUT` |
| Every message an `automated` actor sends into the entry participant in `collaboration.md` matches exactly one operation, and every operation's `message` is sent by one of its callers (case and repeated spaces ignored; replies and messages inside the boundary are not matched) | `INVALID_INPUT` |
| The boundary's rules pass `edps-rules-extract`'s `check_rules.py` errors (contract Section 3.5: shape, IDs unique across the orgModel, targets that resolve, sources, statements free of project IDs and links), and every rule its use-case scripts (`*(Rule: BR-###)*`) and API errors (`rule_ref`) cite exists, is active and lives in this boundary or one of its ancestors | `INVALID_INPUT` |
| No reference carries an `[UNRESOLVED` marker | `NEEDS_CLARIFICATION` |

Entity identity is `(boundary, entity_id)`. Two boundaries may both define `E-002`; that is not a conflict. An unqualified reference resolves against the domain model of the boundary it appears in, then against the classes shared with its whole process: organization master data (the classes `OrgDocument/orgModel/domain-model.md` gives the `Organization` as owner) and the classes its process root defines. The process root is the outermost folder at or above the boundary with a `hierarchy-metadata.json`, so a sub-folder holding its own copy does not cut the process short. A folder outside an orgModel process, with no `hierarchy-metadata.json` at or above it, has none. A qualified reference `<model folder>:<Class>` (folder relative to the process root, `root` for the root) resolves only in the model it names; see the contract's Section 1.1.

Rule warnings (a rule that applies to nothing, the same rule in two models, an unmigrated Business Rules list, a link into a project's artifacts outside a trace place) do not change a round's status; `check_rules.py` reports them.

A software boundary used only by people needs no API model, and is never asked for one. A software boundary with an empty UI model, or with no `ui-model.json` yet, is not a finding: software boundaries do not automatically need screens, and whether `edps-ui-generatemodel` has run is its own gate's concern.

### What it does not check

- **The process model.** `process.md` is versioned for staleness, but its content is not parsed; scripts' references to process activities are not resolved.
- **Hierarchy structure, file and link integrity** (HV/HX/HN rules): owned by `edps-hierarchy-validation`.
- **The collaboration diagram beyond the API model.** `collaboration.md` is read only to match API operations to the messages automated actors send; it is versioned for staleness.
- **Diagram boundary rules** (VR-1 to VR-4): owned by `edps-diagram-generatecollaboration`. A participant's `boundary` stereotype and this skill's `boundary_type` are independent.
- **Screens.** Whether each screen traces to a UI model entry is checked by the `screen-*` skills' gates.

State these limits when reporting a `PASS`, if the user asks what was verified.

## Outputs

- `artifacts/Analysis/alignment-report-[round-id].md` / `.json` — schema in contract Section 4.2
- `artifacts/Analysis/alignment-status.json` — latest round pointer
- A short summary to the user: status, boundaries covered, each finding, and each clarification question

## Tests and fixtures

`fixtures/` holds fourteen boundary trees as real files, each with a `scenario.md` and an `expected-report.json`: `three-level-valid`, `unknown-boundary-type`, `missing-applicable-model`, `manifest-source-disagreement`, `software-boundary-no-ui-required`, and for the API model `api-only-boundary`, `api-mixed-boundary`, `api-missing-model`, `api-unmatched-message`, `api-bad-reference`, and for rules `rules-valid`, `rules-no-source`, `rules-unresolved-target`, `rules-missing-cited-rule`. Fixture folders hold test inputs and expected results only; never save run output in them.

```bash
cd .github/skills/edps-model-validatealignment/scripts
python3 -m unittest test_alignment_contract test_alignment_report test_alignment_loader test_run_fixtures test_api_alignment
python3 run_fixtures.py     # validates each fixture from disk and compares with its expected report
```

`run_fixtures.py` writes nothing by default. To keep the generated reports as test evidence, pass `--out` with a folder outside the skill, usually the project's `artifacts/Testing` (for example `--out "OrgDocument/projects/[NN] - [Project Name]/artifacts/Testing/alignment-fixtures"`).

Run both after changing any script here.

## Integration

**Upstream**: `edps-hierarchy-management` (boundary folders and the `## System Boundary` section), `edps-domain-extractconcepts` / `edps-domain-alignentities` (domain model), `edps-usecase-generatemodel`, `edps-ui-generatemodel`, `edps-api-generatemodel`

**Downstream**: `edps-workflow-orchestrator` (records each round in `modeling_rounds` and checks staleness on resume), `edps-screen-generateinventory` and the rest of the screen pipeline (should start from a UI model whose round is `PASS` and not stale)
