# Model Folder Naming Conversion — T06 Dry Run on a Copy of OrgDocument/orgModel

> Run on a scratch copy of `OrgDocument` on 2026-12-11 to try the converter before T07. Nothing in the repository was changed. Paths are relative to the copy's root, which mirrors the repository.

**Tree**: `OrgDocument/orgModel`  
**Mode**: apply  
**Links fixed in**: `OrgDocument`

## Summary

| Change | Count |
|---|---|
| rename | 3 |
| json path | 18 |
| link | 20 |

## Rename

- `OrgDocument/orgModel/01 - Skill Development Process`: → OrgDocument/orgModel/01  (01 - Skill Development Process)
- `OrgDocument/orgModel/02 - UI Prototype Skill Development Process`: → OrgDocument/orgModel/02  (02 - UI Prototype Skill Development Process)
- `OrgDocument/orgModel/03 - Network Diagram Graph Process`: → OrgDocument/orgModel/03  (03 - Network Diagram Graph Process)

## Json path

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

## Link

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

## Rebuilt

- `OrgDocument/orgModel/01`: updated
- `OrgDocument/orgModel/02`: updated (OrgDocument/orgModel/02/collaboration.md: skipped template placeholder participant 'Placeholder')
- `OrgDocument/orgModel/03`: updated (OrgDocument/orgModel/03/collaboration.md: skipped template placeholder participant 'Placeholder')
- `OrgDocument/orgModel`: index created

## Checks

- Every link that resolved before still resolves
- Every model name is still found
- The builder linked every sub-model
- A second run changes nothing
