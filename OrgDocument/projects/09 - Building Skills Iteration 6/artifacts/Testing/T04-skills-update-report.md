# T04 Skills Update Report

**Project**: PRJ-09  
**Task**: [T04](../../tasks/T04-update-other-skills-for-the-new-naming.md)  
**Date**: 2026-12-11  
**Branch**: `fix-model-hierarchy-naming`

## Inventory Checklist

Every skill item in the [T01 inventory](../Analysis/inventory.md), with what was done.

### Scripts and gates

| Item | Result |
|---|---|
| `hierarchy-management/scripts/build_metadata.py`, `gate.json` | Updated in T03 |
| `model-validatealignment/scripts/alignment_loader.py` | Updated: a boundary with no `Boundary ID` gets its path below the root (`01/02`) as its id, not its folder name (G-3); the leading `NN - ` of the heading is not part of the boundary name |
| `org-model-map/scripts/build_map_data.py` | No change: ids come from metadata, folders only through recorded paths |
| `hierarchy-validation/scripts/check_box_boundaries.py` | No change: takes the process folder as given |
| `edps-workflow-orchestrator/scripts/run_gate.py` | No change: patterns come from each gate.json |
| Gates of other skills | No change: they use `{process}`/`{boundary}` placeholders only |

### Tests

| Test | Result |
|---|---|
| `hierarchy-management/scripts/test_build_metadata.py` | Updated in T03 |
| `hierarchy-validation/scripts/test_check_box_boundaries.py`, `org-model-map/scripts/test_build_map_data.py` | Updated in T03 (index-only fixtures) |
| `org-model-map/scripts/test_map_page.py` | Finds the real Skill Development Process through `hierarchy-index.json` by name instead of by folder name, so it passes before and after T07 |
| `edps-workflow-orchestrator/scripts/test_run_gate.py` | `folder_pattern` test uses `[0-9][0-9]/` and checks that a non-numbered folder does not count |
| `model-validatealignment/scripts/test_alignment_*.py` | Paths updated to the renamed fixtures; new tests for the path fallback and the numbered heading |

### Documentation, examples and fixtures

| Skill | Result |
|---|---|
| `hierarchy-management` | Updated in T03 |
| `project-document-management` | Archetype layouts, Step 5 and 6, templates, structure validation and naming conventions use `[NN]` folders and `# [NN] - [Name]` headings; the duplicate Naming Conventions section was merged |
| `orgmodel-update` | Paths `OrgDocument/orgModel/[NN]/`; boundary-folder test for the guard; note on where names live |
| `change-impact-analysis` | Example paths; CI-1 and CI-3 rewritten: renaming a participant no longer renames its folder (MEDIUM: heading, link text, index), an alias change breaks the `%% Decomposition:` link (HIGH) |
| `documentation-automation` | Level from numbered folders; name from the `main.md` heading, never from the folder name; keeps the heading and refreshes the index |
| `hierarchy-validation` | HN-1 is now `^\d{2}$` with conversion by `migration-tools`; HV-1 links a folder to its participant through the `%% Decomposition:` comment; no depth limit stated |
| `edps-compliance` | EP-4 uses `%% Decomposition: [ParticipantId] → [NN]/collaboration.md` |
| `domain-alignentities` | Scope example `01/01/`; structure described as numbered folders |
| `model-validatealignment` | SKILL.md `--root` path and id fallback; contract layout and HN-1 note; 5 fixture trees renamed to `01`, `01/01`, `01/01/01` with `# 01 - Name` headings and `Hierarchy Path` values; example README links fixed (they were already broken, one `../` short) |
| `usecase-generatemodel`, `ui-generatemodel` | Worked example trees renamed to `01/01/01`; READMEs name each numbered folder |
| `diagram-generatecollaboration`, `screen-generatelayout`, `screen-generateinventory` | Template paths `orgModel/[NN]/` |
| `edps-workflow-orchestrator` | `references/gate-schema.md` `--process` example |
| `org-model-map` | `references/map-data-format.md` example paths |
| Skills `README.md` | orgModel layout and naming paragraph; `--root` example |
| `migration-tools` | No change here; gains the converter in T06 |

### Left for T07

These link to or name real orgModel folders, which keep their old names until T07 converts OrgDocument. Changing them now would break the links. The T07 converter rewrites them.

- `ui-generatemodel/SKILL.md:14`, `screen-generateinventory/SKILL.md:20` and `:154`, `model-validatealignment/references/cross-model-alignment-contract.md:14`: links to `OrgDocument/orgModel/02 - UI Prototype Skill Development Process/domain-model.md`

## Search for Old Patterns

The T01 inventory searches, run on `.github/skills` after the change (excluding the new `# [NN] - [Process Name]` heading form):

```bash
grep -rnE '[0-9]{2}-[A-Za-z]+Boundary|\[NN\]-\[[A-Za-z ]+\]Boundary|NN-[A-Za-z]+Boundary|\*-\*Boundary|\*Boundary/' .github/skills
grep -rnE '\[NN\] - \[Process Name\]/|orgModel/[0-9]{2} - |orgModel/\[NN\] - ' .github/skills
grep -rnE '(root|child-software|grandchild|billing|order-intake|batch-recon|unclassified)-boundary' .github/skills
```

| Hit | Why it remains |
|---|---|
| `hierarchy-management/SKILL.md:33`, `references/folder-naming.md:3, 42`, `references/build-refresh.md:20`, `references/navigation.md:73` | Describe the old names and how they are reported and converted |
| `hierarchy-management/scripts/build_metadata.py:7` | Docstring naming the old forms the script refuses |
| `hierarchy-management/scripts/test_build_metadata.py:311, 316` | Test that an old-named folder is reported |
| `hierarchy-validation/SKILL.md:60, 144` | HN-1 names the old forms that fail |
| `project-document-management/SKILL.md:510` | Structure validation names the old forms to report |
| `screen-generateinventory/SKILL.md:20, 154`, `ui-generatemodel/SKILL.md:14`, `model-validatealignment/references/cross-model-alignment-contract.md:14` | Links to real orgModel folders; T07 |

No kebab-case example folder names remain.

## Test Results

| Run | Result |
|---|---|
| `edps-workflow-orchestrator` unit tests | 30 OK |
| `hierarchy-management` unit tests | 33 OK |
| `hierarchy-validation` unit tests | 6 OK |
| `model-validatealignment` unit tests | 45 OK |
| `model-validatealignment/scripts/run_fixtures.py` | All 5 fixtures match their expected reports |
| `org-model-map` unit tests | 27 OK |
| `screen-generatemockup` unit tests | 7 OK |
| `integration-testing/scripts/run_suite.py` | 99/99 checks passed |
| `run_gate.py --lint` | 43/43 gates clean |

PRJ-08 risk: no map ids changed, because no model data changed; `org-model-map`'s tests, including the page tests on the real orgModel, pass.
