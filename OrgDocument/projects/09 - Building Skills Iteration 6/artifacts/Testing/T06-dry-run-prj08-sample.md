# Model Folder Naming Conversion — T06 Dry Run on a Copy of PRJ-08's test-orgModel

> Run on a scratch copy of `OrgDocument` on 2026-12-11 to try the converter before T07. Nothing in the repository was changed. Paths are relative to the copy's root, which mirrors the repository.

**Tree**: `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel`  
**Mode**: apply  
**Links fixed in**: `OrgDocument`

## Summary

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

## Rename

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations`: → OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01  (01 - eService Express Operations)
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary`: → OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01/01  (01 - RecipeWorkflow Boundary)

## Json path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/hierarchy-index.json`: 01 - eService Express Operations/hierarchy-metadata.json → 01/hierarchy-metadata.json
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/hierarchy-index.json`: 01 - eService Express Operations → 01
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-metadata.json`: 01-RecipeWorkflowBoundary/collaboration.md → 01/collaboration.md
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-metadata.json`: 01-RecipeWorkflowBoundary → 01

## Link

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

## Decomposition

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/collaboration.md`: %% decomposed: RecipeWorkflow → 01-RecipeWorkflowBoundary/collaboration.md → %% Decomposition: RecipeWorkflow → 01/collaboration.md

## Link text

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/main.md`: [01-RecipeWorkflowBoundary] → [01 - RecipeWorkflow Boundary]

## Click path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/hierarchy-index.md`: 01-RecipeWorkflowBoundary/main.md → 01/main.md

## Hierarchy path

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/main.md`: 01-RecipeWorkflowBoundary → 01

## Heading

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01 - eService Express Operations/01-RecipeWorkflowBoundary/main.md`: '# RecipeWorkflow Boundary' → '# 01 - RecipeWorkflow Boundary'

## Rebuilt

- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel/01`: updated
- `OrgDocument/projects/08 - Building Network diagram graph/artifacts/Sample Data/test-orgModel`: index created

## Checks

- Every link that resolved before still resolves
- Every model name is still found
- The builder linked every sub-model
- A second run changes nothing
