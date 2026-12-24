# T07 Conversion Report — OrgDocument to Index-Only Model Folders

**Date**: 2026-12-11
**Tool**: `migration-tools/scripts/convert_naming.py` (T06), previewed and then applied
**Branch**: fix-model-hierarchy-naming

## Summary

| Tree | Renames | Other changes | Checks | Longest path (HN-5, 100-character clone folder) |
|---|---|---|---|---|
| `OrgDocument/orgModel` | 3 process folders | 18 JSON paths, 21 links (20 in projects, 1 in `.github/skills`) | All pass | 189 → 148 characters; 18 more levels fit |
| PRJ-08 `Sample Data/test-orgModel` | 1 process folder, 1 sub-model | 4 JSON paths, 10 links, 1 decomposition comment, 1 link text, 1 click path, 1 hierarchy path, 1 heading | All pass | 284 → 231 characters; HN-5 now passes |

## Acceptance Criteria

1. **Every model folder is named by index only.** Searching every directory under an `orgModel` or `test-orgModel` tree finds no `NN - Name` or `NN-NameBoundary` folder, and no folder anywhere in OrgDocument ends in `Boundary`.
2. **Every relative link resolves.** Every relative Markdown link in OrgDocument was checked before and after.
   - Before: 1085 links, 126 already broken.
   - After: 1100 links, 120 broken.
   - No link broke. The broken links that remain were all broken before the conversion, in records of earlier projects. Examples are links to files that were never added, and links in the PRJ-08 sample to the project it was copied from. They are out of scope.
   - Six are no longer broken: the made-up `orgModel/04 - Cementing Service Request/...` examples in `OrgDocument/instructions.md`, which are now plain text in the new form.
3. **Every model name is kept.** All 6 model names found before the conversion are found afterwards in `main.md` headings or metadata:
   - Network Diagram Graph Process
   - Recipe Package Workflow
   - RecipeWorkflow Boundary
   - Skill Development Process
   - UI Prototype Skill Development Process
   - eService Express Operations
4. **Project folders keep their names.** The 11 entries in `OrgDocument/projects` are the same before and after.

## Other Changes

- **Text the converter does not rewrite**, updated by hand:
  - `ui-generatemodel/SKILL.md` link text;
  - `screen-generateinventory/SKILL.md` lines 20 and 154;
  - `model-validatealignment/references/cross-model-alignment-contract.md` line 14;
  - `orgModel/02` `domain-model.md` and `vocabulary.md` (references to process 01);
  - PRJ-08 `main.md` link text and `artifacts/Documentation/map-data-format.md`.
- **`OrgDocument/instructions.md`** now describes index-only folders. This covers the folder tree, a naming rule under the key-files summary, and the examples.
- **PRJ-08 map pages** were rebuilt with `build_map_page.py`: `org-model-map.html` and `org-model-map-test.html`. Apart from the paths, only the timestamps changed. `org-model-map-sample.html` embeds sample data with no paths and was not rebuilt.
- **Left as written (DD-007):** mentions of old folder names in records of finished work, such as PRJ-08's `domain-alignment.md/.json` and earlier projects' reports. Their links were fixed; their wording was not.
- **Builder warnings:** `orgModel/02` and `/03` each warn about a template placeholder participant `Placeholder`. These warnings existed before the conversion.

## Converter Reports

### OrgDocument/orgModel

**Tree**: `OrgDocument/orgModel`  
**Mode**: apply  
**Links fixed in**: `OrgDocument`, `.github/skills`

### Summary

| Change | Count |
|---|---|
| rename | 3 |
| json path | 18 |
| link | 21 |

### Rename

- `OrgDocument/orgModel/01 - Skill Development Process`: → OrgDocument/orgModel/01  (01 - Skill Development Process)
- `OrgDocument/orgModel/02 - UI Prototype Skill Development Process`: → OrgDocument/orgModel/02  (02 - UI Prototype Skill Development Process)
- `OrgDocument/orgModel/03 - Network Diagram Graph Process`: → OrgDocument/orgModel/03  (03 - Network Diagram Graph Process)

### Json path

- `OrgDocument/orgModel/hierarchy-index.json`: 02 - UI Prototype Skill Development Process/hierarchy-metadata.json → 02/hierarchy-metadata.json
- `OrgDocument/orgModel/hierarchy-index.json`: 03 - Network Diagram Graph Process/hierarchy-metadata.json → 03/hierarchy-metadata.json
- `OrgDocument/orgModel/hierarchy-index.json`: 01 - Skill Development Process/hierarchy-metadata.json → 01/hierarchy-metadata.json
- `OrgDocument/orgModel/hierarchy-index.json`: 02 - UI Prototype Skill Development Process → 02
- `OrgDocument/orgModel/hierarchy-index.json`: 03 - Network Diagram Graph Process → 03
- `OrgDocument/orgModel/hierarchy-index.json`: 01 - Skill Development Process → 01
- `OrgDocument/projects/06 - Building UI Prototype skills/project-metadata.json`: OrgDocument/orgModel/02 - UI Prototype Skill Development Process → OrgDocument/orgModel/02
- `OrgDocument/projects/08 - Building Network diagram graph/project-metadata.json`: OrgDocument/orgModel/03 - Network Diagram Graph Process → OrgDocument/orgModel/03
- `OrgDocument/projects/07 - Building Skills Iteration 5/project-metadata.json`: OrgDocument/orgModel/01 - Skill Development Process → OrgDocument/orgModel/01
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/02 - UI Prototype Skill Development Process/hierarchy-metadata.json → OrgDocument/orgModel/02/hierarchy-metadata.json
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/02 - UI Prototype Skill Development Process/collaboration.md → OrgDocument/orgModel/02/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/02 - UI Prototype Skill Development Process/domain-model.md → OrgDocument/orgModel/02/domain-model.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/03 - Network Diagram Graph Process/hierarchy-metadata.json → OrgDocument/orgModel/03/hierarchy-metadata.json
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/01 - Skill Development Process/hierarchy-metadata.json → OrgDocument/orgModel/01/hierarchy-metadata.json
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/03 - Network Diagram Graph Process/collaboration.md → OrgDocument/orgModel/03/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/03 - Network Diagram Graph Process/domain-model.md → OrgDocument/orgModel/03/domain-model.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/01 - Skill Development Process/collaboration.md → OrgDocument/orgModel/01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Testing/org-model-map-data.json`: OrgDocument/orgModel/01 - Skill Development Process/domain-model.md → OrgDocument/orgModel/01/domain-model.md

### Link

- `OrgDocument/projects/01 - Building Skills/main.md`: ../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../orgModel/01/main.md
- `OrgDocument/projects/06 - Building UI Prototype skills/main.md`: ../../orgModel/02%20-%20UI%20Prototype%20Skill%20Development%20Process/main.md → ../../orgModel/02/main.md
- `OrgDocument/projects/06 - Building UI Prototype skills/README.md`: ../../orgModel/02%20-%20UI%20Prototype%20Skill%20Development%20Process/main.md → ../../orgModel/02/main.md
- `OrgDocument/projects/08 - Building Network diagram graph/main.md`: ../../orgModel/03%20-%20Network%20Diagram%20Graph%20Process/main.md → ../../orgModel/03/main.md
- `OrgDocument/projects/08 - Building Network diagram graph/README.md`: ../../orgModel/03%20-%20Network%20Diagram%20Graph%20Process/main.md → ../../orgModel/03/main.md
- `OrgDocument/projects/07 - Building Skills Iteration 5/main.md`: ../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../orgModel/01/main.md
- `OrgDocument/projects/07 - Building Skills Iteration 5/artifacts/Analysis/implementation-analysis.md`: ../../../../orgModel/02%20-%20UI%20Prototype%20Skill%20Development%20Process/domain-model.md → ../../../../orgModel/02/domain-model.md
- `OrgDocument/projects/08 - Building Network diagram graph/tasks/T12-build-entity-properties-and-cross-boundary-highlighting.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/domain-model.md → ../../../orgModel/01/domain-model.md
- `OrgDocument/projects/01 - Building Skills/artifacts/Changes/2026-02-08-SCOPE-CHG-002-add-change-management-skill.md`: ../../../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../../../orgModel/01/main.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../../orgModel/01/main.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/collaboration.md → ../../../orgModel/01/collaboration.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/domain-model.md → ../../../orgModel/01/domain-model.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/process.md → ../../../orgModel/01/process.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/test-case-list.md → ../../../orgModel/01/test-case-list.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../../orgModel/01/main.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/collaboration.md → ../../../orgModel/01/collaboration.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/domain-model.md → ../../../orgModel/01/domain-model.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/process.md → ../../../orgModel/01/process.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T15-orgmodel-enhancement.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../../orgModel/01/main.md
- `OrgDocument/projects/03 - Building Skills Iteration 2/tasks/T12-documentation-automation.md`: ../../../orgModel/01%20-%20Skill%20Development%20Process/main.md → ../../../orgModel/01/main.md
- `.github/skills/edps-ui-generatemodel/SKILL.md`: ../../../OrgDocument/orgModel/02%20-%20UI%20Prototype%20Skill%20Development%20Process/domain-model.md → ../../../OrgDocument/orgModel/02/domain-model.md

### Rebuilt

- `OrgDocument/orgModel/01`: updated
- `OrgDocument/orgModel/02`: updated (OrgDocument/orgModel/02/collaboration.md: skipped template placeholder participant 'Placeholder')
- `OrgDocument/orgModel/03`: updated (OrgDocument/orgModel/03/collaboration.md: skipped template placeholder participant 'Placeholder')
- `OrgDocument/orgModel`: index created

### Checks

- Every link that resolved before still resolves
- Every model name is still found
- The builder linked every sub-model
- A second run changes nothing


### PRJ-08 test-orgModel

**Tree**: `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel`  
**Mode**: apply  
**Links fixed in**: `OrgDocument`, `.github/skills`

### Summary

| Change | Count |
|---|---|
| rename | 2 |
| json path | 4 |
| link | 10 |
| decomposition | 1 |
| link text | 1 |
| click path | 1 |
| hierarchy path | 1 |
| heading | 1 |

### Rename

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations`: → OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01  (01 - eService Express Operations)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary`: → OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01/01  (01 - RecipeWorkflow Boundary)

### Json path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/hierarchy-index.json`: 01 - eService Express Operations/hierarchy-metadata.json → 01/hierarchy-metadata.json
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/hierarchy-index.json`: 01 - eService Express Operations → 01
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-metadata.json`: 01-RecipeWorkflowBoundary/collaboration.md → 01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-metadata.json`: 01-RecipeWorkflowBoundary → 01

### Link

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/collaboration.md`: 01-RecipeWorkflowBoundary/collaboration.md → 01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/domain-model.md`: 01-RecipeWorkflowBoundary/main.md → 01/main.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: 01-RecipeWorkflowBoundary/main.md → 01/main.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: 01-RecipeWorkflowBoundary/collaboration.md → 01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: 01-RecipeWorkflowBoundary/process.md → 01/process.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: 01-RecipeWorkflowBoundary/domain-model.md → 01/domain-model.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/main.md → 01/main.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/collaboration.md → 01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/process.md → 01/process.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/domain-model.md → 01/domain-model.md

### Decomposition

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/collaboration.md`: %% decomposed: RecipeWorkflow → 01-RecipeWorkflowBoundary/collaboration.md → %% Decomposition: RecipeWorkflow → 01/collaboration.md

### Link text

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: [01-RecipeWorkflowBoundary] → [01 - RecipeWorkflow Boundary]

### Click path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/main.md → 01/main.md

### Hierarchy path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/main.md`: 01-RecipeWorkflowBoundary → 01

### Heading

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/main.md`: '# RecipeWorkflow Boundary' → '# 01 - RecipeWorkflow Boundary'

### Rebuilt

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01`: updated
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel`: index created

### Checks

- Every link that resolved before still resolves
- Every model name is still found
- The builder linked every sub-model
- A second run changes nothing

