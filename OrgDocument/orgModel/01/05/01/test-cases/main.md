# Test Cases — 01 - Process Modeling and Hierarchy Boundary

## Purpose
One file per test case listed in [test-case-list.md](../test-case-list.md).

## Contents
- [`tc-diagram-001.md`](tc-diagram-001.md) — Automatic actor stereotype inference from participant name
- [`tc-diagram-002.md`](tc-diagram-002.md) — Automatic boundary stereotype inference (Gateway, Portal patterns)
- [`tc-diagram-003.md`](tc-diagram-003.md) — Automatic entity stereotype inference (DB, Repository patterns)
- [`tc-diagram-004.md`](tc-diagram-004.md) — Control stereotype as default fallback
- [`tc-diagram-005.md`](tc-diagram-005.md) — Manual stereotype override takes precedence over inferred type
- [`tc-diagram-006.md`](tc-diagram-006.md) — Box syntax generation with correct participant ordering (boundary first, entity last)
- [`tc-diagram-007.md`](tc-diagram-007.md) — Actor declarations emitted before all box blocks
- [`tc-diagram-008.md`](tc-diagram-008.md) — Multi-boundary diagram generation with distinct box blocks
- [`tc-bv-001.md`](tc-bv-001.md) — VR-3: Block decomposition of entity-type participant
- [`tc-bv-002.md`](tc-bv-002.md) — VR-3: Block decomposition of boundary-type participant
- [`tc-bv-003.md`](tc-bv-003.md) — VR-3: Block decomposition of actor-type participant
- [`tc-bv-004.md`](tc-bv-004.md) — VR-3: Allow decomposition of control-type participant
- [`tc-bv-005.md`](tc-bv-005.md) — VR-2: Fail when actor sends directly to control inside box (bypasses boundary)
- [`tc-bv-006.md`](tc-bv-006.md) — VR-2: Pass when actor sends to boundary-type participant inside box
- [`tc-bv-007.md`](tc-bv-007.md) — VR-1: Fail when two distinct external actors both send directly into same boundary
- [`tc-bv-008.md`](tc-bv-008.md) — VR-1: Pass when single external actor sends into boundary
- [`tc-bv-009.md`](tc-bv-009.md) — VR-4: Warning emitted when boundary cohesion score < 0.3 (mixed functional concerns)
- [`tc-bv-010.md`](tc-bv-010.md) — VR-4: No warning when boundary participants share related functional domain
- [`tc-bv-011.md`](tc-bv-011.md) — Strict mode blocks diagram generation on VR-1/VR-2/VR-3 error
- [`tc-bv-012.md`](tc-bv-012.md) — Advisory mode generates diagram and injects inline %% violation comments
- [`tc-bv-013.md`](tc-bv-013.md) — boundary_validation_report JSON includes overall_status and per-rule results
- [`tc-bv-014.md`](tc-bv-014.md) — Markdown validation summary table rendered in collaboration-diagrams.md
- [`tc-hierarchy-001.md`](tc-hierarchy-001.md) — Decompose control-type participant — sub-folder and stubs created at Level N+1
- [`tc-hierarchy-002.md`](tc-hierarchy-002.md) — Reject decomposition of non-control participant (actor, boundary, entity)
- [`tc-hierarchy-003.md`](tc-hierarchy-003.md) — Breadcrumb trail injected in child main.md with correct ancestor links
- [`tc-hierarchy-004.md`](tc-hierarchy-004.md) — Parent Sub-Processes table updated after successful decomposition
- [`tc-hierarchy-005.md`](tc-hierarchy-005.md) — hierarchy-index.md regenerated after decomposition
- [`tc-hierarchy-006.md`](tc-hierarchy-006.md) — hierarchy-metadata.json updated with new ProcessNode and complexity_metrics
- [`tc-hierarchy-007.md`](tc-hierarchy-007.md) — Advisory complexity warning emitted when interaction count exceeds 80% of Level 0 threshold (7)
- [`tc-hierarchy-008.md`](tc-hierarchy-008.md) — Rollback removes sub-folder, restores parent files, and removes ProcessNode from metadata
- [`tc-docauto-001.md`](tc-docauto-001.md) — main.md generated with breadcrumb, participant summary, VR compliance table, and decomposition status
- [`tc-docauto-002.md`](tc-docauto-002.md) — Content guard detects manually-authored stub (>10 lines) and prompts before overwrite
- [`tc-docauto-003.md`](tc-docauto-003.md) — Level 0 domain-model.md correctly omits "Relationships to Parent Domain" section
- [`tc-docauto-004.md`](tc-docauto-004.md) — Acronym-aware PascalCase expansion preserves consecutive uppercase (e.g., EDPS → EDPS, not Edps)
- [`tc-migration-001.md`](tc-migration-001.md) — A tree with old folder names is converted to number-only names and every link still resolves
- [`tc-map-001.md`](tc-map-001.md) — The org model map shows every model, and every entity with its class
