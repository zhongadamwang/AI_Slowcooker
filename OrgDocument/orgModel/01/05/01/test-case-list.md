<!-- Identifier: T-05-01 -->

# 01 - Process Modeling and Hierarchy Boundary — Test Case List

At least one test case per process step ([process.md](process.md)). The tc-diagram, tc-bv, tc-hierarchy and tc-docauto cases were listed in model 01 before PRJ-10 and keep their ids and status; their files are new.

| Test Case ID | Title | Process step | Type | Status |
|---|---|---|---|---|
| [tc-diagram-001](test-cases/tc-diagram-001.md) | Automatic actor stereotype inference from participant name | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-002](test-cases/tc-diagram-002.md) | Automatic boundary stereotype inference (Gateway, Portal patterns) | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-003](test-cases/tc-diagram-003.md) | Automatic entity stereotype inference (DB, Repository patterns) | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-004](test-cases/tc-diagram-004.md) | Control stereotype as default fallback | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-005](test-cases/tc-diagram-005.md) | Manual stereotype override takes precedence over inferred type | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-006](test-cases/tc-diagram-006.md) | Box syntax generation with correct participant ordering (boundary first, entity last) | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-007](test-cases/tc-diagram-007.md) | Actor declarations emitted before all box blocks | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-diagram-008](test-cases/tc-diagram-008.md) | Multi-boundary diagram generation with distinct box blocks | 1. Generate the collaboration diagram | Functional | Passed |
| [tc-bv-001](test-cases/tc-bv-001.md) | VR-3: Block decomposition of entity-type participant | 2. Validate boundaries | Functional | Passed |
| [tc-bv-002](test-cases/tc-bv-002.md) | VR-3: Block decomposition of boundary-type participant | 2. Validate boundaries | Functional | Passed |
| [tc-bv-003](test-cases/tc-bv-003.md) | VR-3: Block decomposition of actor-type participant | 2. Validate boundaries | Functional | Passed |
| [tc-bv-004](test-cases/tc-bv-004.md) | VR-3: Allow decomposition of control-type participant | 2. Validate boundaries | Functional | Passed |
| [tc-bv-005](test-cases/tc-bv-005.md) | VR-2: Fail when actor sends directly to control inside box (bypasses boundary) | 2. Validate boundaries | Functional | Passed |
| [tc-bv-006](test-cases/tc-bv-006.md) | VR-2: Pass when actor sends to boundary-type participant inside box | 2. Validate boundaries | Functional | Passed |
| [tc-bv-007](test-cases/tc-bv-007.md) | VR-1: Fail when two distinct external actors both send directly into same boundary | 2. Validate boundaries | Functional | Passed |
| [tc-bv-008](test-cases/tc-bv-008.md) | VR-1: Pass when single external actor sends into boundary | 2. Validate boundaries | Functional | Passed |
| [tc-bv-009](test-cases/tc-bv-009.md) | VR-4: Warning emitted when boundary cohesion score < 0.3 (mixed functional concerns) | 2. Validate boundaries | Functional | Passed |
| [tc-bv-010](test-cases/tc-bv-010.md) | VR-4: No warning when boundary participants share related functional domain | 2. Validate boundaries | Functional | Passed |
| [tc-bv-011](test-cases/tc-bv-011.md) | Strict mode blocks diagram generation on VR-1/VR-2/VR-3 error | 2. Validate boundaries | Process | Passed |
| [tc-bv-012](test-cases/tc-bv-012.md) | Advisory mode generates diagram and injects inline %% violation comments | 2. Validate boundaries | Process | Passed |
| [tc-bv-013](test-cases/tc-bv-013.md) | boundary_validation_report JSON includes overall_status and per-rule results | 2. Validate boundaries | Data | Passed |
| [tc-bv-014](test-cases/tc-bv-014.md) | Markdown validation summary table rendered in collaboration-diagrams.md | 2. Validate boundaries | Data | Passed |
| [tc-hierarchy-001](test-cases/tc-hierarchy-001.md) | Decompose control-type participant — sub-folder and stubs created at Level N+1 | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-002](test-cases/tc-hierarchy-002.md) | Reject decomposition of non-control participant (actor, boundary, entity) | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-003](test-cases/tc-hierarchy-003.md) | Breadcrumb trail injected in child main.md with correct ancestor links | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-004](test-cases/tc-hierarchy-004.md) | Parent Sub-Processes table updated after successful decomposition | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-005](test-cases/tc-hierarchy-005.md) | hierarchy-index.md regenerated after decomposition | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-006](test-cases/tc-hierarchy-006.md) | hierarchy-metadata.json updated with new ProcessNode and complexity_metrics | 3. Decompose a control participant | Data | Planned |
| [tc-hierarchy-007](test-cases/tc-hierarchy-007.md) | Advisory complexity warning emitted when interaction count exceeds 80% of Level 0 threshold (7) | 3. Decompose a control participant | Functional | Planned |
| [tc-hierarchy-008](test-cases/tc-hierarchy-008.md) | Rollback removes sub-folder, restores parent files, and removes ProcessNode from metadata | 3. Decompose a control participant | Process | Planned |
| [tc-docauto-001](test-cases/tc-docauto-001.md) | main.md generated with breadcrumb, participant summary, VR compliance table, and decomposition status | 4. Write the level's documents | Functional | Planned |
| [tc-docauto-002](test-cases/tc-docauto-002.md) | Content guard detects manually-authored stub (>10 lines) and prompts before overwrite | 4. Write the level's documents | Functional | Planned |
| [tc-docauto-003](test-cases/tc-docauto-003.md) | Level 0 domain-model.md correctly omits "Relationships to Parent Domain" section | 4. Write the level's documents | Data | Planned |
| [tc-docauto-004](test-cases/tc-docauto-004.md) | Acronym-aware PascalCase expansion preserves consecutive uppercase (e.g., EDPS → EDPS, not Edps) | 4. Write the level's documents | Functional | Planned |
| [tc-migration-001](test-cases/tc-migration-001.md) | A tree with old folder names is converted to number-only names and every link still resolves | 5. Convert a tree made with earlier skill versions | Process | Planned |
| [tc-map-001](test-cases/tc-map-001.md) | The org model map shows every model, and every entity with its class | 6. Build the org model map | Functional | Planned |
