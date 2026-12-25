<!-- Identifier: P-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Process Flow

**Hierarchy Level**: 2

```mermaid
flowchart TD
    A[Domain concepts ready] --> S1[1. Generate the collaboration diagram]
    S1 --> S2[2. Validate boundaries VR-1 to VR-4]
    S2 --> Q1{Errors?}
    Q1 -->|Yes| S1
    Q1 -->|No| Q2{A control needs its own model?}
    Q2 -->|Yes| S3[3. Decompose the participant]
    S3 --> S4[4. Write the level's documents]
    S4 --> Q2
    Q2 -->|No| Q3{Tree uses old folder names?}
    Q3 -->|Yes| S5[5. Convert the tree]
    S5 --> S6
    Q3 -->|No| S6[6. Build the org model map]
    S6 --> Z[Models ready for review]
```

## Process Description

### 1. Generate the collaboration diagram
Draw the level's collaboration diagram from the domain concepts: infer each participant's stereotype, group participants into box boundaries, and write the messages.

**Skill**: edps-diagram-generatecollaboration. **Test cases**: [tc-diagram-001](test-cases/tc-diagram-001.md), [tc-diagram-002](test-cases/tc-diagram-002.md), [tc-diagram-003](test-cases/tc-diagram-003.md), [tc-diagram-004](test-cases/tc-diagram-004.md), [tc-diagram-005](test-cases/tc-diagram-005.md), [tc-diagram-006](test-cases/tc-diagram-006.md), [tc-diagram-007](test-cases/tc-diagram-007.md), [tc-diagram-008](test-cases/tc-diagram-008.md)

### 2. Validate boundaries
Check VR-1 to VR-4 and write the boundary validation report. In strict mode an error blocks the diagram; in advisory mode it is written as a comment.

**Skill**: edps-diagram-generatecollaboration. **Test cases**: [tc-bv-001](test-cases/tc-bv-001.md), [tc-bv-002](test-cases/tc-bv-002.md), [tc-bv-003](test-cases/tc-bv-003.md), [tc-bv-004](test-cases/tc-bv-004.md), [tc-bv-005](test-cases/tc-bv-005.md), [tc-bv-006](test-cases/tc-bv-006.md), [tc-bv-007](test-cases/tc-bv-007.md), [tc-bv-008](test-cases/tc-bv-008.md), [tc-bv-009](test-cases/tc-bv-009.md), [tc-bv-010](test-cases/tc-bv-010.md), [tc-bv-011](test-cases/tc-bv-011.md), [tc-bv-012](test-cases/tc-bv-012.md), [tc-bv-013](test-cases/tc-bv-013.md), [tc-bv-014](test-cases/tc-bv-014.md)

### 3. Decompose a control participant
Create the numbered sub-model folder with stub files, link it from the parent, and record it in the hierarchy metadata.

**Skill**: edps-hierarchy-management. **Test cases**: [tc-hierarchy-001](test-cases/tc-hierarchy-001.md), [tc-hierarchy-002](test-cases/tc-hierarchy-002.md), [tc-hierarchy-003](test-cases/tc-hierarchy-003.md), [tc-hierarchy-004](test-cases/tc-hierarchy-004.md), [tc-hierarchy-005](test-cases/tc-hierarchy-005.md), [tc-hierarchy-006](test-cases/tc-hierarchy-006.md), [tc-hierarchy-007](test-cases/tc-hierarchy-007.md), [tc-hierarchy-008](test-cases/tc-hierarchy-008.md)

### 4. Write the level's documents
Replace the stubs with the level's main, process, collaboration and domain-model documents.

**Skill**: edps-documentation-automation. **Test cases**: [tc-docauto-001](test-cases/tc-docauto-001.md), [tc-docauto-002](test-cases/tc-docauto-002.md), [tc-docauto-003](test-cases/tc-docauto-003.md), [tc-docauto-004](test-cases/tc-docauto-004.md)

### 5. Convert a tree made with earlier skill versions
Preview, then apply, the rename to number-only folder names, rewriting every link.

**Skill**: edps-migration-tools. **Test cases**: [tc-migration-001](test-cases/tc-migration-001.md)

### 6. Build the org model map
Refresh the metadata and write the single-file map page.

**Skill**: edps-org-model-map. **Test cases**: [tc-map-001](test-cases/tc-map-001.md)
